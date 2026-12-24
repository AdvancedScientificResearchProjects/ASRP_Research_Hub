#!/usr/bin/env python3
"""Check every relative link and #anchor of the reader-facing pages; guard against links to private repositories.

Pages: README.md, README.ru.md, docs/**/*.md (docs/knowledge is checked as a target only: its own generator owns it)
and reports/*/README.md. Rules:

  1. A relative link resolves to an existing file or folder. Paths inside a submodule (studies/*, journal/documents,
     private) are not followed: the submodule may be private or not checked out.
  2. A #anchor exists in the target page: GitHub heading slugs (with -1, -2 for repeats) or <a id="...">.
  3. Every page under docs/ (except docs/knowledge) and both READMEs have a language twin (X.md / X.ru.md) and a
     language switch in their first lines.
  4. Private-link guard: a hyperlink to a study repository whose metadata.yaml visibility is not public, to the
     journal repository while its visibility is not public, to the closed module or into one of their submodule
     folders. While metadata.yaml hub.visibility is private these are reported as warnings; once it is public (or with --strict) they are errors, because such a
     link is a 404 for readers and crawlers.

    python3 tools/check_links.py [--strict]       # exit 1 on any error
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path
from urllib.parse import unquote

import yaml

ROOT = Path(__file__).resolve().parents[1]
LINK = re.compile(r"(?<!!)\[[^\]]*\]\(([^)\s]+)\)|!\[[^\]]*\]\(([^)\s]+)\)|(?:src|href|srcset)=\"([^\"]+)\"")
HEAD = re.compile(r"^(#{1,6})\s+(.*?)\s*#*$")
AID = re.compile(r'<a id="([^"]+)"')
FENCE = re.compile(r"^\s*```")
SKIP_PAGES = ("docs/knowledge/",)


def gh_slug(h: str) -> str:
    h = re.sub(r"<[^>]+>", "", h)
    h = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", h).replace("`", "").replace("*", "")
    return re.sub(r"[^\w\- ]", "", h.strip().lower()).replace(" ", "-")


_anchors: dict[Path, set[str]] = {}


def anchors(path: Path) -> set[str]:
    if path not in _anchors:
        seen, out, fence = {}, {""}, False
        for line in path.read_text(encoding="utf-8").splitlines():
            if FENCE.match(line):
                fence = not fence
                continue
            if fence:
                continue
            m = HEAD.match(line)
            if m:
                s = gh_slug(m.group(2))
                n = seen.get(s, 0)
                out.add(s if n == 0 else f"{s}-{n}")
                seen[s] = n + 1
            out.update(AID.findall(line))
        _anchors[path] = out
    return _anchors[path]


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--strict", action="store_true", help="treat links to private repositories as errors")
    a = ap.parse_args()
    meta = yaml.safe_load((ROOT / "metadata.yaml").read_text(encoding="utf-8"))
    strict = a.strict or meta.get("hub", {}).get("visibility") == "public"
    private_repos = {s["repo"].lower() for s in meta["studies"] if s["visibility"] != "public"}
    private_repos |= {r[len("asrp_"):] for r in private_repos if r.startswith("asrp_")}
    journal = meta["streams"]["stream_3_journal"]
    journal_closed = journal["visibility"] != "public"
    private_repos |= {"asrp_research_hub_sensitive", "asrp.science-documents"} | ({journal["repo"].lower()} if journal_closed else set())
    gh_repo = re.compile(r"^https?://github\.com/AdvancedScientificResearchProjects/([^/#?]+)", re.I)
    private_paths = [f"studies/{s['slug']}" for s in meta["studies"] if s["visibility"] != "public"]
    private_paths += ["private"] + (["journal/documents"] if journal_closed else [])
    submodules = [f"studies/{s['slug']}" for s in meta["studies"]] + ["journal/documents", "private"]

    pages = [ROOT / "README.md", ROOT / "README.ru.md", *sorted((ROOT / "docs").rglob("*.md")),
             *sorted((ROOT / "reports").glob("*/README.md"))]
    pages = [p for p in pages if p.exists() and not p.relative_to(ROOT).as_posix().startswith(SKIP_PAGES)]
    errors, warnings, n_links = [], [], 0
    for page in pages:
        rp = page.relative_to(ROOT).as_posix()
        lines = page.read_text(encoding="utf-8").splitlines()
        if not rp.startswith("reports/"):
            twin = page.with_name(page.name[:-6] + ".md") if page.name.endswith(".ru.md") else page.with_name(page.name[:-3] + ".ru.md")
            if not twin.exists():
                errors.append(f"{rp}: no language twin {twin.name}")
            if not any("English" in ln and "Русск" in ln for ln in lines[:5]):
                errors.append(f"{rp}: no language switch in the first lines")
        fence = False
        for i, line in enumerate(lines, 1):
            if FENCE.match(line):
                fence = not fence
            if fence or line.lstrip().startswith("<!--"):
                continue
            for m in LINK.finditer(line):
                target = m.group(1) or m.group(2) or m.group(3)
                n_links += 1
                g = gh_repo.match(target)
                if g and g.group(1).lower().removesuffix(".git") in private_repos:
                    (errors if strict else warnings).append(f"{rp}:{i}: link to a private repository: {target}")
                    continue
                if re.match(r"^[a-z][a-z0-9+.-]*:", target, re.I):
                    continue
                path, _, anchor = target.partition("#")
                dest = (page.parent / unquote(path)).resolve() if path else page
                try:
                    drel = dest.relative_to(ROOT).as_posix()
                except ValueError:
                    errors.append(f"{rp}:{i}: link leaves the repository: {target}")
                    continue
                if any(drel == p or drel.startswith(p + "/") for p in private_paths):
                    (errors if strict else warnings).append(f"{rp}:{i}: link into a private submodule: {target}")
                    continue
                if any(drel == p or drel.startswith(p + "/") for p in submodules):
                    continue
                if not dest.exists():
                    errors.append(f"{rp}:{i}: missing target: {target}")
                elif anchor and dest.suffix == ".md" and anchor not in anchors(dest):
                    errors.append(f"{rp}:{i}: missing anchor #{anchor} in {drel}")
    for w in warnings:
        print("warning:", w)
    for e in errors:
        print(e)
    mode = "errors" if strict else "warnings while hub.visibility is private"
    print(f"checked {len(pages)} pages, {n_links} links: {len(errors)} problem(s); "
          f"{len(warnings)} private-link {mode if warnings else 'warnings'}")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
