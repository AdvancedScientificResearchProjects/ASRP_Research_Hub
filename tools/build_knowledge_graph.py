#!/usr/bin/env python3
"""Build the interactive graph of the research knowledge (ADR-0006, ADR-0007 D3) — studies, theses, premises,
findings, sources and the hub claims that join studies to each other.

    python3 tools/build_knowledge_graph.py          # → docs/knowledge/graph/knowledge-graph.html + knowledge_kumu.json
    python3 tools/build_knowledge_graph.py --check  # exit 1 if the graph is stale or an edge is dangling

Same viewer as the ASRP memory and ecosystem graphs: Cytoscape + fcose, data and libraries inlined into one HTML
file (open it by double-click, no server, no internet). Colour = study family, shape = layer, ring = status.
In the overview only studies, theses and hub claims are open; premises, findings and sources are folded into one
group per study. Nodes link to the exact line of the YAML in the study repository at the pinned commit.

Included: every finding that is a hub-claim member, rests under a premise, or is in the core tier; the sources those
findings cite. Visibility follows `.asrp/knowledge-views.yaml` exactly like the views: with `hub_public: true`
findings of non-public studies show only their id. The JSON is a Kumu blueprint (elements, connections, meta).
"""
from __future__ import annotations

import argparse
import collections
import json
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_knowledge_views import HUB, ROOT, failed, load_hub  # noqa: E402

import yaml  # noqa: E402

GDIR = ROOT / "docs" / "knowledge" / "graph"
LIBS = ["cytoscape.min.js", "layout-base.js", "cose-base.js", "cytoscape-fcose.js", "cytoscape-cose-bilkent.js"]
LAYERS = {
    "study":   {"shape": "hexagon", "en": "study", "ru": "исследование"},
    "thesis":  {"shape": "star", "en": "thesis", "ru": "тезис"},
    "claim":   {"shape": "diamond", "en": "hub claim (joins studies)", "ru": "утверждение хаба (связывает исследования)"},
    "premise": {"shape": "round-triangle", "en": "premise", "ru": "посылка"},
    "finding": {"shape": "ellipse", "en": "finding", "ru": "вывод"},
    "source":  {"shape": "rectangle", "en": "source", "ru": "источник"},
}
FAMILY_COLORS = ["#3B82F6", "#22D3EE", "#A78BFA", "#F472B6", "#FACC15", "#34D399", "#FB923C", "#94A3B8", "#E879F9", "#60A5FA"]
VERDICTS = {
    "supported":   {"color": "#22C55E", "en": "claim: studies agree", "ru": "утверждение: исследования согласны"},
    "contested":   {"color": "#EF4444", "en": "claim: studies disagree", "ru": "утверждение: исследования спорят"},
    "qualified":   {"color": "#F59E0B", "en": "claim: only qualified", "ru": "утверждение: только уточнено"},
    "proven":      {"color": "#16A34A", "en": "finding: proven", "ru": "вывод: доказано"},
    "failed":      {"color": "#A21CAF", "en": "finding: failed the strict check", "ru": "вывод: не прошёл строгую проверку"},
    "refuted":     {"color": "#7F1D1D", "en": "finding: refuted", "ru": "вывод: опровергнуто"},
    "matches":     {"color": "#22C55E", "en": "source: cited correctly", "ru": "источник: процитирован верно"},
    "overstated":  {"color": "#F97316", "en": "source: overstated", "ru": "источник: преувеличен"},
    "misreported": {"color": "#EF4444", "en": "source: misreported", "ru": "источник: искажён"},
    "undermines":  {"color": "#EF4444", "en": "link: undermines", "ru": "связь: подрывает"},
    "qualifies":   {"color": "#F59E0B", "en": "link: qualifies", "ru": "связь: уточняет"},
    "unchecked":   {"color": "#64748B", "en": "not checked / stated", "ru": "не проверено / заявлено"},
}
ID_LINE = re.compile(r"^\s*-?\s*id:\s*['\"]?([^'\"\s]+)['\"]?\s*$")


def short(s: str, n: int = 90) -> str:
    s = " ".join(str(s or "").split())
    return s if len(s) <= n else s[: n - 1].rstrip() + "…"


def id_lines(kdir: Path) -> dict[str, tuple[str, int]]:
    """id → (path inside the corner repo, line) for findings, premises and sources."""
    out: dict[str, tuple[str, int]] = {}
    files = [kdir / "argument.yaml", kdir / "sources.yaml", kdir / "findings.yaml"] + \
        (sorted((kdir / "findings").glob("*.yaml")) if (kdir / "findings").is_dir() else [])
    for fp in files:
        if not fp.exists():
            continue
        rel = fp.relative_to(kdir.parent).as_posix()
        for i, line in enumerate(fp.read_text(encoding="utf-8").splitlines(), 1):
            m = ID_LINE.match(line)
            if m:
                out.setdefault(f"{fp.name}:{m.group(1)}", (rel, i))
    return out


def pinned(slug: str) -> str | None:
    if slug == HUB:
        return None
    try:
        return subprocess.run(["git", "-C", str(ROOT / "studies" / slug), "rev-parse", "HEAD"],
                              capture_output=True, text=True, check=True).stdout.strip()
    except (subprocess.CalledProcessError, FileNotFoundError):
        return None


def build() -> dict:
    h = load_hub(__import__("datetime").date.today())
    meta_studies = {s["slug"]: s for s in yaml.safe_load((ROOT / "metadata.yaml").read_text(encoding="utf-8"))["studies"]}
    fam = {HUB: "Hub reports"} | {s: m.get("family") or "Other" for s, m in meta_studies.items()}
    fam_ru = {"Hub reports": "Отчёты хаба", "Other": "Прочее", "Cross-study": "Между исследованиями"}
    families = sorted(set(fam.values()))
    topics = {f: {"color": FAMILY_COLORS[i % len(FAMILY_COLORS)], "en": f, "ru": fam_ru.get(f, f)} for i, f in enumerate(families)}
    topics["Cross-study"] = {"color": "#F8FAFC", "en": "Cross-study", "ru": "Между исследованиями"}

    nodes: dict[str, dict] = {}
    edges: list[dict] = []

    def link(slug, kind_file, key, lines, sha):
        loc = lines.get(f"{kind_file}:{key}")
        if not loc:
            return None, None
        path, line = loc
        url = None
        if sha and slug in meta_studies:
            url = f"{meta_studies[slug]['url'].removesuffix('.git')}/blob/{sha}/{path}#L{line}"
        return (f"{path}:{line}" if slug == HUB else f"studies/{slug}/{path}:{line}"), url

    claim_members = collections.defaultdict(list)
    for cl in h.claims:
        for m in cl.get("members") or []:
            claim_members[m["finding"]].append((cl["id"], m.get("relation", "same")))

    for slug, c in sorted(h.corners.items()):
        if not c.started:
            continue
        kdir = (ROOT if slug == HUB else ROOT / "studies" / slug) / "knowledge"
        lines, sha, topic = id_lines(kdir), pinned(slug), fam[slug]
        hidden = h.hidden(slug)
        sid = f"study:{slug}"
        ms = meta_studies.get(slug, {})
        nodes[sid] = {"id": sid, "label": slug, "labelRu": slug, "layer": "study", "topic": topic, "anchor": True,
                      "type": "study", "status": ms.get("status") or "hub", "url": ms.get("url"),
                      "description": f"{len(c.findings)} findings, {len(c.sources)} sources, {len(c.premises)} premises.",
                      "descriptionRu": f"{len(c.findings)} выводов, {len(c.sources)} источников, {len(c.premises)} посылок.",
                      "source": "knowledge/" if slug == HUB else f"studies/{slug}/knowledge/"}
        th = (c.argument or {}).get("thesis") or {}
        if th:
            tid = f"thesis:{slug}"
            src, url = link(slug, "argument.yaml", th.get("id"), lines, sha)
            nodes[tid] = {"id": tid, "label": short(th.get("claim_en"), 70), "labelRu": short(th.get("claim_ru"), 70),
                          "layer": "thesis", "topic": topic, "anchor": True, "type": "thesis",
                          "status": th.get("record_status") or "stated", "description": th.get("claim_en"),
                          "descriptionRu": th.get("claim_ru"), "source": src, "url": url}
            edges.append({"from": sid, "to": tid, "type": "thesis"})
        keep = {fid for fid, f in c.findings.items() if f.get("tier") == "core" or f"{slug}:{fid}" in claim_members
                or (f"{slug}:{fid}") in h.users}
        for p in c.premises:
            pid = f"premise:{slug}:{p['id']}"
            src, url = link(slug, "argument.yaml", p["id"], lines, sha)
            nodes[pid] = {"id": pid, "label": short(p.get("claim_en"), 70), "labelRu": short(p.get("claim_ru"), 70),
                          "layer": "premise", "topic": topic, "cluster": f"cluster:{slug}|premise", "type": "premise",
                          "status": "critical" if p.get("critical") else (p.get("role") or "premise"),
                          "statusRu": "критичная" if p.get("critical") else (p.get("role") or "посылка"),
                          "description": p.get("claim_en"), "descriptionRu": p.get("claim_ru"), "source": src, "url": url}
            if th:
                edges.append({"from": f"thesis:{slug}", "to": pid, "type": "premise"})
            for r in p.get("rests_on") or []:
                ref = r["finding"] if ":" in r["finding"] else f"{slug}:{r['finding']}"
                rel = r.get("relation", "supports")
                edges.append({"from": f"finding:{ref}", "to": pid, "type": rel,
                              **({"verdict": rel} if rel in ("undermines", "qualifies") else {})})
        for fid in sorted(keep):
            f = c.findings[fid]
            g = f"{slug}:{fid}"
            src, url = link(slug, "findings.yaml", fid, lines, sha) if not hidden else (None, None)
            if src is None and not hidden:  # split findings files (ADR-0007 D4)
                hit = next(((k, v) for k, v in lines.items() if k.endswith(f":{fid}") and "findings" in v[0]), None)
                if hit:
                    path, line = hit[1]
                    src = f"{path}:{line}" if slug == HUB else f"studies/{slug}/{path}:{line}"
                    url = f"{meta_studies[slug]['url']}/blob/{sha}/{path}#L{line}" if sha and slug in meta_studies else None
            st = f.get("record_status") or "stated"
            verdict = "failed" if failed(f) else ("refuted" if st == "refuted" else ("proven" if st == "proven" else None))
            nodes[f"finding:{g}"] = {
                "id": f"finding:{g}", "label": fid if hidden else short(f.get("claim_en")),
                "labelRu": fid if hidden else short(f.get("claim_ru")), "layer": "finding", "topic": topic,
                "cluster": f"cluster:{slug}|finding", "type": f"{f.get('tier', 'raw')} · {f.get('type') or 'finding'}",
                "status": st + (" · failed strict check" if failed(f) else ""),
                "statusRu": st + (" · не прошёл строгую проверку" if failed(f) else ""),
                "level": f.get("evidence_level"), "description": None if hidden else f.get("claim_en"),
                "descriptionRu": None if hidden else f.get("claim_ru"), "source": src, "url": url,
                **({"verdict": verdict} if verdict else {})}
            edges.append({"from": sid, "to": f"finding:{g}", "type": "contains"})
            for ev in f.get("evidence") or []:
                s = c.sources.get(ev.get("source"))
                if not s:
                    continue
                xid = f"source:{slug}:{s['id']}"
                if xid not in nodes:
                    ap = s.get("appraisal") or {}
                    fidl = ap.get("citation_fidelity")
                    ssrc, surl = link(slug, "sources.yaml", s["id"], lines, sha)
                    doi = (s.get("ids") or {}).get("doi")
                    nodes[xid] = {"id": xid, "label": short(f"{(s.get('authors') or ['?'])[0].split(',')[0]} {s.get('year') or ''} — {s.get('title') or s['id']}", 80),
                                  "layer": "source", "topic": topic, "cluster": f"cluster:{slug}|source",
                                  "type": s.get("kind") or "source",
                                  "status": " · ".join(x for x in [s.get("publisher_affiliation"), ap.get("basis") and f"read: {ap['basis']}",
                                                                   ap.get("level") and f"source level {ap['level']}"] if x),
                                  "description": s.get("title"), "source": ssrc,
                                  "url": f"https://doi.org/{doi}" if doi else surl,
                                  **({"verdict": fidl} if fidl in ("matches", "overstated", "misreported") else {})}
                    nodes[xid]["labelRu"] = nodes[xid]["label"]
                edges.append({"from": f"finding:{g}", "to": xid, "type": "cites"})

    for cl in h.claims:
        rels = collections.Counter(m.get("relation", "same") for m in cl.get("members") or [])
        verdict = "contested" if rels["undermines"] else ("supported" if rels["same"] + rels["supports"] else "qualified")
        corners = sorted({m["finding"].split(":", 1)[0] for m in cl.get("members") or []})
        cid = f"claim:{cl['id']}"
        nodes[cid] = {"id": cid, "label": short(cl.get("claim_en"), 80), "labelRu": short(cl.get("claim_ru"), 80),
                      "layer": "claim", "topic": "Cross-study", "anchor": True, "type": f"{len(corners)} studies",
                      "status": ", ".join(f"{k} {v}" for k, v in sorted(rels.items())), "verdict": verdict,
                      "description": cl.get("claim_en"), "descriptionRu": cl.get("claim_ru"),
                      "studies": corners, "source": f"knowledge/claims.yaml · {cl['id']}"}
        for m in cl.get("members") or []:
            rel = m.get("relation", "same")
            edges.append({"from": f"finding:{m['finding']}", "to": cid, "type": rel,
                          **({"verdict": rel} if rel in ("undermines", "qualifies") else {})})

    edges = [e for e in edges if e["from"] in nodes and e["to"] in nodes]
    seen, uniq = set(), []
    for e in edges:
        k = (e["from"], e["to"], e["type"])
        if k not in seen:
            seen.add(k)
            uniq.append(e)
    edges = sorted(uniq, key=lambda e: (e["from"], e["to"], e["type"]))
    deg = collections.Counter([e["from"] for e in edges] + [e["to"] for e in edges])
    clusters = collections.Counter(n["cluster"] for n in nodes.values() if n.get("cluster"))
    for n in nodes.values():
        n["degree"] = deg[n["id"]]
        n["hub"] = f"study:{n['id'].split(':')[1]}" if n["layer"] in ("premise", "finding", "source") else None
    lay_ru = {k: v["ru"] for k, v in LAYERS.items()}
    meta = {
        "title": "ASRP research knowledge graph", "titleRu": "Граф знаний исследований ASRP",
        "built_by": "tools/build_knowledge_graph.py", "hub_public": h.hub_public,
        "layers": LAYERS, "topics": topics, "verdicts": VERDICTS,
        "clusters": [{"id": cid, "layer": cid.split("|")[1], "topic": fam[cid[8:].split("|")[0]], "count": n,
                      "label": f"{cid[8:].split('|')[0]} · {n} {LAYERS[cid.split('|')[1]]['en']}s",
                      "labelRu": f"{cid[8:].split('|')[0]} · {lay_ru[cid.split('|')[1]]}: {n}"}
                     for cid, n in sorted(clusters.items())],
        "counts": {"nodes": len(nodes), "edges": len(edges),
                   "nodes_by_layer": dict(sorted(collections.Counter(n["layer"] for n in nodes.values()).items())),
                   "nodes_by_topic": dict(sorted(collections.Counter(n["topic"] for n in nodes.values()).items())),
                   "edges_by_type": dict(sorted(collections.Counter(e["type"] for e in edges).items())),
                   "claims_by_verdict": dict(sorted(collections.Counter(n["verdict"] for n in nodes.values() if n["layer"] == "claim").items()))},
    }
    elements = [{k: v for k, v in n.items() if v is not None} for _, n in sorted(nodes.items())]
    return {"meta": meta, "elements": elements, "connections": edges}


def html(data: dict) -> str:
    tpl = (GDIR / "viewer_template.html").read_text(encoding="utf-8")
    libs = ""
    for name in LIBS:
        js = (GDIR / "libs" / name).read_text(encoding="utf-8").replace("</script", "<\\/script")
        libs += "<script>/* " + name + " (MIT) */\n" + js + "\n</script>\n"
    payload = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    return tpl.replace("<!--__LIBS__-->", libs).replace("__DATA_JSON__", payload)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    data = build()
    outs = {"knowledge_kumu.json": json.dumps(data, ensure_ascii=False, indent=1) + "\n", "knowledge-graph.html": html(data)}
    c = data["meta"]["counts"]
    if a.check:
        stale = [n for n, t in outs.items() if not (GDIR / n).exists() or (GDIR / n).read_text(encoding="utf-8") != t]
        if stale:
            print("stale knowledge graph:", ", ".join(stale), "— run python3 tools/build_knowledge_graph.py")
            return 1
        print("knowledge graph up to date")
        return 0
    for n, t in outs.items():
        (GDIR / n).write_text(t, encoding="utf-8")
    print(f"wrote {GDIR.relative_to(ROOT)}: {c['nodes']} nodes, {c['edges']} edges; layers {c['nodes_by_layer']}; "
          f"claims {c['claims_by_verdict']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
