#!/usr/bin/env python3
"""Build the hub's knowledge views from the knowledge corners (ASRP knowledge standard 1.0, ADR-0006 D10, D13).

    python3 tools/build_knowledge_views.py            # write docs/knowledge/*, append the change feed
    python3 tools/build_knowledge_views.py --check    # exit 1 if any view or the state snapshot is stale
    python3 tools/build_knowledge_views.py --selftest # build two in-memory corners and check every view

Corners read: the hub itself (`knowledge/`, for `reports/`) and every `studies/<slug>/knowledge/`.
A corner without `knowledge/` is listed as "not started". Nothing here is written by hand.

Visibility (ADR-0006 D13, ADR-0007 D9): `.asrp/knowledge-views.yaml` → `hub_public: false|true`. While false,
all findings are shown. When true, a study whose `visibility` in metadata.yaml is not `public` is a stub: its name
and that it is private, nothing else — no finding text or ids, no counts, no premises, sources or theses; hub claims
with a member in such a study are left out, and so is the closed module's `private/knowledge/claims.yaml`.

Views (D10): graph · contradictions · blast radius · gaps · evidence map · weak critical supports ·
circular citations · change feed · stale · public brief.
"""
from __future__ import annotations

import argparse
import collections
import copy
import datetime as dt
import json
import re
import sys
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_pages  # noqa: E402  (page frame: language switch, section bar, breadcrumb, footer)

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "docs" / "knowledge"
CONFIG = ROOT / ".asrp" / "knowledge-views.yaml"
HUB = "research-hub"
LEVELS = ["E0", "E1", "E2", "E3", "E4"]
STALE_DAYS = 365


class Yaml12(yaml.SafeLoader):
    """Only true/false are booleans: yes/no stay strings, as the knowledge schemas expect."""


Yaml12.yaml_implicit_resolvers = {k: [(t, r) for t, r in v if t != "tag:yaml.org,2002:bool"]
                                  for k, v in yaml.SafeLoader.yaml_implicit_resolvers.items()}
Yaml12.add_implicit_resolver("tag:yaml.org,2002:bool", re.compile(r"^(?:true|True|TRUE|false|False|FALSE)$"),
                             list("tTfF"))


def _str_dates(x):
    if isinstance(x, dict):
        return {k: _str_dates(v) for k, v in x.items()}
    if isinstance(x, list):
        return [_str_dates(v) for v in x]
    return x.isoformat() if isinstance(x, (dt.date, dt.datetime)) else x


def read_yaml(p: Path):
    return _str_dates(yaml.load(p.read_text(encoding="utf-8"), Loader=Yaml12)) if p.exists() else None


# ---------------------------------------------------------------- model

class Corner:
    def __init__(self, slug: str, visibility: str, sources=None, findings=None, argument=None, started=True, claims=None,
                 stub=False):
        self.slug, self.visibility, self.started, self.stub = slug, visibility, started, stub
        self.claims = claims or []
        self.sources = {s["id"]: s for s in (sources or [])}
        self.findings = {f["id"]: f for f in (findings or [])}
        self.argument = argument or {}
        self.premises = self.argument.get("premises", []) or []

    @classmethod
    def load(cls, slug: str, repo: Path, visibility: str) -> "Corner":
        k = repo / "knowledge"
        files = ([k / "findings.yaml"] if (k / "findings.yaml").exists() else []) + \
            (sorted((k / "findings").glob("*.yaml")) if (k / "findings").is_dir() else [])   # ADR-0007 D4
        if not files:
            return cls(slug, visibility, started=False)
        findings = [f for fp in files for f in (read_yaml(fp) or {}).get("findings") or []]
        return cls(slug, visibility, (read_yaml(k / "sources.yaml") or {}).get("sources"), findings,
                   read_yaml(k / "argument.yaml"), claims=(read_yaml(k / "claims.yaml") or {}).get("claims"))


def gid(corner: str, ref: str) -> str:
    return ref if ":" in ref else f"{corner}:{ref}"


class Hub:
    def __init__(self, corners: list[Corner], hub_public: bool, today: dt.date):
        self.hub_public, self.today = hub_public, today
        vis = {c.slug: c.visibility for c in corners}
        if hub_public:   # ADR-0007 D9: a non-public study contributes nothing but a name + "private" stub
            corners = copy.deepcopy(corners)
            corners = [c if c.visibility == "public" else Corner(c.slug, c.visibility, started=False, stub=True)
                       for c in corners]
            for c in corners:
                c.claims = [cl for cl in c.claims
                            if all(vis.get(m["finding"].split(":", 1)[0]) == "public" for m in cl.get("members") or [])]
                for p in c.premises:   # a public premise resting on a private finding keeps only the corner
                    for r in p.get("rests_on", []) or []:
                        if vis.get(gid(c.slug, r["finding"]).split(":", 1)[0], "private") != "public":
                            r["finding"] = gid(c.slug, r["finding"]).split(":", 1)[0] + ":(private)"
        self.corners = {c.slug: c for c in corners}
        self.findings = {gid(c.slug, fid): (c, f) for c in corners for fid, f in c.findings.items()}
        # who rests on what: finding gid → [(corner, premise, relation)]
        self.users = collections.defaultdict(list)
        self.claims = [cl for c in corners for cl in c.claims]   # ADR-0007 D3: hub claim registry
        for c in corners:
            for p in c.premises:
                for r in p.get("rests_on", []) or []:
                    self.users[gid(c.slug, r["finding"])].append((c, p, r.get("relation", "supports")))

    def hidden(self, corner: str) -> bool:
        c = self.corners.get(corner)
        return self.hub_public and (c is None or c.visibility != "public")

    def text(self, g: str, lang: str) -> str:
        corner = g.split(":", 1)[0]
        if self.hidden(corner):
            return "*(private study — link only)*" if lang == "en" else "*(закрытое исследование — только связь)*"
        cf = self.findings.get(g)
        if not cf:
            return "*(not found)*" if lang == "en" else "*(не найдено)*"
        f = cf[1]
        return esc(f.get("claim_ru") if lang == "ru" else f.get("claim_en"))

    def doi(self, corner: Corner, sid: str):
        s = corner.sources.get(sid) or {}
        d = (s.get("ids") or {}).get("doi")
        return d.lower() if d else None


def esc(s) -> str:
    return str(s or "").replace("|", "\\|").replace("\n", " ")


# ---------------------------------------------------------------- views (each returns rows of plain data)

def failed(f: dict) -> bool:
    return (f.get("verification") or {}).get("semantic") == "fail"


def v_claims(h: Hub):
    rows = []
    for cl in h.claims:
        rel = collections.defaultdict(set)
        lv, bad = [], []
        for m in cl.get("members") or []:
            g = m["finding"]
            rel[m.get("relation", "same")].add(g.split(":", 1)[0])
            cf = h.findings.get(g)
            if cf:
                lv.append(cf[1].get("evidence_level", "E0"))
                if failed(cf[1]) or cf[1].get("record_status") == "refuted":
                    bad.append(g)
        corners = sorted({m["finding"].split(":", 1)[0] for m in cl.get("members") or []})
        rows.append({"id": cl["id"], "en": cl.get("claim_en"), "ru": cl.get("claim_ru"), "corners": corners,
                     "rel": {k: sorted(v) for k, v in rel.items()},
                     "best": max(lv, key=LEVELS.index) if lv else "—", "bad": bad})
    return sorted(rows, key=lambda r: (-len(r["corners"]), r["id"]))


def v_claim_graph(h: Hub):
    edges = collections.Counter()
    for r in v_claims(h):
        cs = r["corners"]
        for i in range(len(cs)):
            for j in range(i + 1, len(cs)):
                edges[(cs[i], cs[j])] += 1
    return sorted(edges.items())


def v_graph(h: Hub):
    edges = collections.Counter()
    for g, uses in h.users.items():
        owner = g.split(":", 1)[0]
        for c, _p, rel in uses:
            if c.slug != owner:
                edges[(c.slug, owner, rel)] += 1
    by_doi = collections.defaultdict(set)
    for c in h.corners.values():
        for sid in c.sources:
            d = h.doi(c, sid)
            if d:
                by_doi[d].add(c.slug)
    shared = collections.Counter()
    for d, cs in by_doi.items():
        cs = sorted(cs)
        for i in range(len(cs)):
            for j in range(i + 1, len(cs)):
                shared[(cs[i], cs[j])] += 1
    return sorted(edges.items()), sorted(shared.items())


def v_contradictions(h: Hub):
    rows = []
    for g, uses in sorted(h.users.items()):
        rels = {(c.slug, rel) for c, _p, rel in uses}
        sup = sorted({c for c, r in rels if r == "supports"})
        und = sorted({c for c, r in rels if r == "undermines"})
        if sup and und:
            rows.append(("premise", g, sup, und))
    for r in v_claims(h):
        pro = sorted(set(r["rel"].get("same", [])) | set(r["rel"].get("supports", [])) | set(r["rel"].get("replicates", [])))
        con = r["rel"].get("undermines", [])
        if pro and con:
            rows.append(("claim", r["id"], pro, con))
    by_doi = collections.defaultdict(lambda: collections.defaultdict(set))
    for g, (c, f) in h.findings.items():
        for ev in f.get("evidence", []) or []:
            d = h.doi(c, ev.get("source", ""))
            if d:
                by_doi[d][ev.get("relation", "supports")].add(g)
    for d, rel in sorted(by_doi.items()):
        if rel.get("supports") and rel.get("undermines"):
            rows.append(("source", d, sorted(rel["supports"]), sorted(rel["undermines"])))
    return rows


WORDS = {False: {'proven': 'documented'},
         True: {'proven': 'задокументировано', 'stated': 'заявлено', 'open': 'открыто', 'refuted': 'опровергнуто',
                'failed-check': 'не прошёл проверку', 'missing': 'отсутствует', 'private': 'закрыто'}}  # readers do not see `proven`


def v_blast(h: Hub):
    """For every finding something rests on: premises and theses that would fall with it."""
    rows = []
    for g, uses in sorted(h.users.items(), key=lambda kv: (-len(kv[1]), kv[0])):
        cf = h.findings.get(g)
        status = ("failed-check" if failed(cf[1]) else cf[1].get("record_status")) if cf else \
            ("private" if h.hidden(g.split(":", 1)[0]) else "missing")
        crit = sorted({f"{c.slug}:{p['id']}" for c, p, rel in uses if p.get("critical") and rel == "supports"})
        other = sorted({f"{c.slug}:{p['id']}" for c, p, _ in uses} - set(crit))
        theses = sorted({c.slug for c, p, rel in uses if p.get("critical") and rel == "supports"})
        rows.append((g, status, crit, other, theses))
    refuted = [r for r in rows if r[1] in ("refuted", "missing", "failed-check")]
    return refuted, rows[:25]


def v_gaps(h: Hub):
    rows = []
    for g, uses in h.users.items():
        cf = h.findings.get(g)
        sem = ((cf[1].get("verification") or {}).get("semantic") if cf else None) or \
            ("private" if h.hidden(g.split(":", 1)[0]) else "missing")
        if len(uses) >= 2 and sem != "pass":
            rows.append((g, len(uses), sem))
    return sorted(rows, key=lambda r: (-r[1], r[0]))


def v_evidence_map(h: Hub):
    rows = []
    for slug, c in sorted(h.corners.items()):
        cnt = collections.Counter(f.get("evidence_level", "E0") for f in c.findings.values())
        st = collections.Counter(f.get("record_status", "open") for f in c.findings.values())
        if c.stub:
            rows.append((slug, None, [], 0, 0, 0, 0, 0))
            continue
        rows.append((slug, c.started, [cnt[l] for l in LEVELS], len(c.findings), st["refuted"],
                     sum(1 for f in c.findings.values() if f.get("polarity") == "negative"),
                     sum(1 for f in c.findings.values() if f.get("tier") == "core"),
                     sum(1 for f in c.findings.values() if failed(f))))
    return rows


def v_weak_critical(h: Hub):
    rows = []
    for c in h.corners.values():
        for p in c.premises:
            if not p.get("critical"):
                continue
            for r in p.get("rests_on", []) or []:
                if r.get("relation") != "supports":
                    continue
                g = gid(c.slug, r["finding"])
                cf = h.findings.get(g)
                lvl = cf[1].get("evidence_level", "E0") if cf else \
                    ("private" if h.hidden(g.split(":", 1)[0]) else "missing")
                if lvl in ("E0", "E1", "missing"):
                    rows.append((c.slug, p["id"], g, lvl))
    return sorted(rows)


def v_circular(h: Hub):
    rows = []
    for g, (c, f) in sorted(h.findings.items()):
        ind = f.get("independence") or {}
        if ind.get("circular") == "yes" or ind.get("asrp_affiliated") == "yes":
            used = sorted({f"{u.slug}:{p['id']}" for u, p, _ in h.users.get(g, [])})
            rows.append((g, ind.get("asrp_affiliated", "unknown"), ind.get("circular", "unknown"),
                         ind.get("independent_sources", 0), used))
    return rows


def v_stale(h: Hub):
    rows = []
    for g, (c, f) in sorted(h.findings.items()):
        try:
            age = (h.today - dt.date.fromisoformat(str(f.get("checked")))).days
        except ValueError:
            age = None
        if age is None or age > STALE_DAYS:
            rows.append((g, f.get("checked"), age))
    return rows


def v_brief(h: Hub):
    rows = collections.defaultdict(list)
    for g, (c, f) in sorted(h.findings.items()):
        if f.get("external") in ("ok", "caveat"):
            rows[c.slug].append((g, f.get("external"), f.get("evidence_level"), f.get("record_status")))
    return rows


def snapshot(h: Hub) -> dict:
    return {g: {"record_status": f.get("record_status"), "evidence_level": f.get("evidence_level"),
                "external": f.get("external"), "semantic": (f.get("verification") or {}).get("semantic")}
            for g, (_c, f) in sorted(h.findings.items())}


def diff(old: dict, new: dict) -> list[tuple]:
    out = []
    for g in sorted(set(old) | set(new)):
        a, b = old.get(g), new.get(g)
        if a == b:
            continue
        if a is None:
            out.append((g, "added", "", f"{b['record_status']}/{b['evidence_level']}"))
        elif b is None:
            out.append((g, "removed", f"{a['record_status']}/{a['evidence_level']}", ""))
        else:
            ch = [f"{k}: {a.get(k)} → {b.get(k)}" for k in b if a.get(k) != b.get(k)]
            out.append((g, "changed", "", "; ".join(ch)))
    return out


# ---------------------------------------------------------------- rendering

T = {
    "title": ("Research hub — knowledge views", "Хаб исследований — виды знаний"),
    "gen": ("Generated by `tools/build_knowledge_views.py` from the knowledge corners (ADR-0006). Do not edit by hand.",
            "Сгенерировано `tools/build_knowledge_views.py` из уголков знаний (ADR-0006). Руками не править."),
    "vis_priv": ("Visibility: hub **private** — all findings shown.", "Видимость: хаб **закрытый** — показаны все выводы."),
    "vis_pub": ("Visibility: hub **public** — a non-public study is shown by its name only; its findings, counts and "
                "the hub claims it takes part in are kept in the closed module (ADR-0007 D9).",
                "Видимость: хаб **публичный** — непубличное исследование показано только названием; его выводы, счётчики "
                "и утверждения хаба с его участием хранятся в закрытом модуле (ADR-0007 D9)."),
    "none": ("None.", "Нет."),
    "claims": ("0. Claim registry — one claim, several studies", "0. Реестр утверждений — одно утверждение, несколько исследований"),
    "claims_t": ("From `knowledge/claims.yaml` of the hub (ADR-0007 D3).", "Из `knowledge/claims.yaml` хаба (ADR-0007 D3)."),
    "claims_g": ("Studies linked through shared claims (number of claims):", "Исследования, связанные общими утверждениями (число утверждений):"),
    "graph": ("1. Graph of studies through shared findings", "1. Граф исследований через общие выводы"),
    "graph_f": ("Premises in one corner that rest on findings of another.", "Посылки одного уголка, которые опираются на выводы другого."),
    "graph_s": ("Corners citing the same source (DOI).", "Уголки, которые ссылаются на один источник (DOI)."),
    "contra": ("2. Contradictions", "2. Противоречия"),
    "blast": ("3. Blast radius", "3. Зона поражения"),
    "blast_r": ("Refuted or missing findings that something still rests on:", "Опровергнутые или отсутствующие выводы, на которые ещё опираются:"),
    "blast_t": ("Most depended-on findings (top 25):", "Выводы, на которые опираются больше всего (топ 25):"),
    "gaps": ("4. Gaps — relied on by several premises, not verified", "4. Пробелы — на это опираются несколько посылок, но не проверено"),
    "map": ("5. Evidence-strength map", "5. Карта силы доказательств"),
    "weak": ("6. Weak critical supports — thesis rests on E0–E1", "6. Слабые критичные опоры — тезис держится на E0–E1"),
    "circ": ("7. Circular citations — our findings on our own works", "7. Круговые цитирования — наши выводы на наших работах"),
    "circ_used": ("Of {all} such findings, {n} hold up a CRITICAL premise (full list: [views.json](views.json)):",
                  "Из {all} таких выводов {n} держат КРИТИЧНУЮ посылку (полный список: [views.json](views.json)):"),
    "feed": ("8. Change feed", "8. Лента изменений"),
    "feed_t": ("Status changes since the previous build: [changes.md](changes.md).", "Изменения статусов с прошлой сборки: [changes.md](changes.md)."),
    "stale": (f"9. Stale — not re-checked for more than {STALE_DAYS} days", f"9. Устаревшее — не перепроверено больше {STALE_DAYS} дней"),
    "brief": ("10. What may be said outside", "10. Что можно говорить вовне"),
    "legend": ("Evidence levels (knowledge standard §5) — how strongly a finding is shown, not whether it is true:",
               "Уровни доказательности (стандарт знаний, §5) — насколько сильно вывод показан, а не верен ли он:"),
    "lv_E0": ("claimed only; no document shows data.", "только заявлено; ни один документ не показывает данных."),
    "lv_E1": ("a document exists; data not shown or not reproducible.", "документ есть; данные не показаны или не воспроизводимы."),
    "lv_E2": ("shown on our or the source's data; analysis reproducible.", "показано на наших данных или данных источника; анализ воспроизводим."),
    "lv_E3": ("shown with pre-registration made before the data.", "показано с предрегистрацией, сделанной до данных."),
    "lv_E4": ("independent replication, or documented external peer review of the result.",
              "независимая репликация или документированная внешняя рецензия результата."),
    "legend_none": ("No finding shown here is at E3 or E4 yet.", "Ни один показанный здесь вывод пока не достиг E3 или E4."),
    "legend_note": ("E3 and E4 are rare; check each such finding's sources.", "E3 и E4 редки; проверяйте источники каждого такого вывода."),
    "not_started": ("not started", "не начат"),
    "private": ("private study — not shown", "закрытое исследование — не показано"),
}


def t(k, lang):
    return T[k][0 if lang == "en" else 1]


def table(head: list[str], rows: list[list], none: str) -> str:
    if not rows:
        return none + "\n"
    out = ["| " + " | ".join(head) + " |", "|" + "---|" * len(head)]
    out += ["| " + " | ".join(esc(x) if not str(x).startswith("*(") else str(x) for x in r) + " |" for r in rows]
    return "\n".join(out) + "\n"


def render(h: Hub, lang: str) -> str:
    ru = lang == "ru"
    no = t("none", lang)
    page = build_pages.Page(ROOT, "docs/knowledge/README", lang)      # same frame as every build_pages page
    head = page.head([("README", page.t["hub"])], t("title", lang))
    i = head.index(build_pages.GEN)                                     # the generator note below says who wrote it
    head = head[:i] + head[i + 2:]
    L = head + [t("gen", lang), "",
         t("vis_pub" if h.hub_public else "vis_priv", lang), "",
         ("**Corners:** " if not ru else "**Уголки:** ") +
         f"{sum(bool(c.started) for c in h.corners.values())} / {len(h.corners)} · " +
         ("findings " if not ru else "выводов ") + f"{len(h.findings)}", "",
         ("**Interactive graph:** studies, claims, premises, findings and sources in one browser view. It is not stored "
          "in git: `python3 tools/build_knowledge_graph.py` builds it into `build/site/knowledge/graph/` "
          "(see [graph/README.md](graph/README.md))." if not ru else
          "**Интерактивный граф:** исследования, утверждения, посылки, выводы и источники в одном окне браузера. В git "
          "он не хранится: `python3 tools/build_knowledge_graph.py` собирает его в `build/site/knowledge/graph/` "
          "(см. [graph/README.ru.md](graph/README.ru.md))."), ""]
    cr = v_claims(h)
    L += [f"## {t('claims', lang)}", "", t("claims_t", lang), "",
          table(["claim", "statement", "corners", "same/supports", "undermines", "qualifies", "best level", "failed members"]
                if not ru else ["утверждение", "формулировка", "уголки", "то же/поддерживают", "подрывают", "уточняют",
                                "лучший уровень", "не прошли проверку"],
                [[r["id"], esc(r["ru"] if ru else r["en"]), len(r["corners"]),
                  ", ".join(sorted(set(r["rel"].get("same", [])) | set(r["rel"].get("supports", [])))),
                  ", ".join(r["rel"].get("undermines", [])), ", ".join(r["rel"].get("qualifies", [])),
                  r["best"], len(r["bad"])] for r in cr], no)]
    cg = v_claim_graph(h)
    if cg:
        L += [t("claims_g", lang), "", "```mermaid", "graph LR"]
        L += [f"  {a.replace('-', '_')}[{a}] ---|{n}| {b.replace('-', '_')}[{b}]" for (a, b), n in cg]
        L += ["```", ""]
    fe, sh = v_graph(h)
    L += [f"## {t('graph', lang)}", "", t("graph_f", lang), ""]
    if fe:
        L += ["```mermaid", "graph LR"]
        L += [f"  {a.replace('-', '_')}[{a}] -->|{rel} ×{n}| {b.replace('-', '_')}[{b}]" for (a, b, rel), n in fe]
        L += ["```", ""]
    L += [table(["from", "to", "relation", "n"] if not ru else ["откуда", "куда", "связь", "n"],
                [[a, b, rel, n] for (a, b, rel), n in fe], no), t("graph_s", lang), "",
          table(["corner A", "corner B", "shared DOIs"] if not ru else ["уголок A", "уголок B", "общих DOI"],
                [[a, b, n] for (a, b), n in sh], no)]
    rows = v_contradictions(h)
    L += [f"## {t('contra', lang)}", "",
          table(["kind", "item", "supports", "undermines"] if not ru else ["вид", "что", "поддерживают", "подрывают"],
                [[k, i, ", ".join(s), ", ".join(u)] for k, i, s, u in rows], no)]
    refuted, top = v_blast(h)
    hb = ["finding", "status", "critical premises", "other premises", "theses at risk"] if not ru else \
        ["вывод", "статус", "критичные посылки", "прочие посылки", "тезисы под угрозой"]
    L += [f"## {t('blast', lang)}", "", t("blast_r", lang), "",
          table(hb, [[g, WORDS[bool(ru)].get(s, s), ", ".join(c), ", ".join(o), ", ".join(th)] for g, s, c, o, th in refuted], no),
          t("blast_t", lang), "",
          table(hb, [[g, WORDS[bool(ru)].get(s, s), ", ".join(c), ", ".join(o), ", ".join(th)] for g, s, c, o, th in top], no)]
    L += [f"## {t('gaps', lang)}", "",
          table(["finding", "claim", "used by", "semantic check"] if not ru else ["вывод", "формулировка", "опор", "смысловая проверка"],
                [[g, h.text(g, lang), n, s] for g, n, s in v_gaps(h)], no)]
    emap = v_evidence_map(h)
    high = sum(lv[3] + lv[4] for _s, st, lv, *_ in emap if st)
    L += [f"## {t('map', lang)}", "", t("legend", lang), ""] + [f"- **{k}** — {t('lv_' + k, lang)}" for k in LEVELS]
    L += ["", t("legend_none" if high == 0 else "legend_note", lang), "",
          table(["corner"] + LEVELS + ["total", "refuted", "negative", "core", "failed check"] if not ru else
                ["уголок"] + LEVELS + ["всего", "опровергнуто", "отрицательных", "ядро", "не прошли проверку"],
                [[s] + ([*lv, tot, rf, ng, co, fl] if st else [t("private" if st is None else "not_started", lang)] + [""] * 9)
                 for s, st, lv, tot, rf, ng, co, fl in emap], no)]
    L += [f"## {t('weak', lang)}", "",
          table(["corner", "premise", "finding", "level", "claim"] if not ru else ["уголок", "посылка", "вывод", "уровень", "формулировка"],
                [[c, p, g, l, h.text(g, lang)] for c, p, g, l in v_weak_critical(h)], no)]
    circ = v_circular(h)
    per = collections.Counter(g.split(":", 1)[0] for g, *_ in circ)
    tot = collections.Counter(g.split(":", 1)[0] for g in h.findings)
    crit = {g for g, us in h.users.items() if any(pp.get('critical') for _c, pp, _r in us)}
    used = [r for r in circ if r[0] in crit]
    L += [f"## {t('circ', lang)}", "",
          table(["corner", "ASRP-affiliated or circular", "of findings"] if not ru else
                ["уголок", "аффилировано с ASRP или круговое", "из выводов"],
                [[c, per[c], tot[c]] for c in sorted(per)], no),
          t("circ_used", lang).format(n=len(used), all=len(circ)), "",
          table(["finding", "ASRP-affiliated", "circular", "independent sources", "used by"] if not ru else
                ["вывод", "аффилировано с ASRP", "круговое", "независимых источников", "опираются"],
                [[g, a, c, n, ", ".join(u)] for g, a, c, n, u in used], no)]
    L += [f"## {t('feed', lang)}", "", t("feed_t", lang), ""]
    L += [f"## {t('stale', lang)}", "",
          table(["finding", "checked", "days"] if not ru else ["вывод", "проверено", "дней"],
                [[g, c, a if a is not None else "?"] for g, c, a in v_stale(h)], no)]
    L += [f"## {t('brief', lang)}", ""]
    brief = v_brief(h)
    if not brief:
        L += [no, ""]
    for slug, items in sorted(brief.items()):
        L += [f"### {slug}", ""]
        for g, ext, lvl, st in items:
            mark = "" if ext == "ok" else (" *(with caveat)*" if not ru else " *(с оговоркой)*")
            L += [f"- {h.text(g, lang)} — `{g}` · {WORDS[bool(ru)].get(st, st)}/{lvl}{mark}"]
        L += [""]
    L += page.foot(up=("docs/README", page.t["docs"]))
    return "\n".join(L).rstrip() + "\n"


def render_feed(old_feed: str, changes: list[tuple], today: dt.date) -> str:
    head = "# Change feed — knowledge statuses / Лента изменений статусов\n\nGenerated; newest first.\n\n"
    body = old_feed[len(head):] if old_feed.startswith(head) else ""
    if not changes:
        return head + body
    if not body and all(k == "added" for _g, k, _a, _b in changes):
        corners = len({g.split(":", 1)[0] for g, *_ in changes})
        return head + f"## {today.isoformat()}\n\nInitial snapshot: {len(changes)} findings in {corners} corners " \
                      f"(see state.json). / Первый снимок: {len(changes)} выводов в {corners} уголках.\n\n"
    block = [f"## {today.isoformat()}", "", "| finding | change | from | to |", "|---|---|---|---|"]
    block += [f"| {esc(g)} | {k} | {esc(a)} | {esc(b)} |" for g, k, a, b in changes]
    return head + "\n".join(block) + "\n\n" + body


# ---------------------------------------------------------------- io

def not_fetched(meta: dict, root: Path = ROOT) -> list[str]:
    """Public studies whose submodule folder is empty: their findings cannot be read, which is not "no findings"."""
    return [s["slug"] for s in meta.get("studies", []) if s.get("visibility") == "public"
            and not any((root / "studies" / s["slug"]).glob("*"))]


def load_hub(today: dt.date) -> Hub:
    meta = yaml.safe_load((ROOT / "metadata.yaml").read_text(encoding="utf-8"))
    empty = not_fetched(meta)
    if empty:
        print("not built, public studies are not checked out: " + ", ".join(empty) +
              "\nrun: git submodule update --init --checkout --filter=blob:none -- " +
              " ".join(f"studies/{s}" for s in empty) + "   (only their knowledge/ folder is read)", file=sys.stderr)
        raise SystemExit(2)
    cfg = yaml.safe_load(CONFIG.read_text(encoding="utf-8")) if CONFIG.exists() else {}
    corners = [Corner.load(HUB, ROOT, "private" if not cfg.get("hub_public") else "public")]
    closed = read_yaml(ROOT / "private" / "knowledge" / "claims.yaml")   # closed module (ADR-0007 D9), if checked out
    if closed and not cfg.get("hub_public"):
        corners[0].claims += closed.get("claims") or []
    for s in meta.get("studies", []):
        corners.append(Corner.load(s["slug"], ROOT / "studies" / s["slug"], s.get("visibility", "private")))
    return Hub(corners, bool(cfg.get("hub_public")), today)


def outputs(h: Hub, prev_state: dict, old_feed: str) -> dict[str, str]:
    snap = snapshot(h)
    return {"README.md": render(h, "en"), "README.ru.md": render(h, "ru"),
            "state.json": json.dumps(snap, ensure_ascii=False, indent=1, sort_keys=True) + "\n",
            "changes.md": render_feed(old_feed, diff(prev_state, snap), h.today),
            "views.json": json.dumps(views_data(h), ensure_ascii=False, indent=1) + "\n"}


def views_data(h: Hub) -> dict:
    fe, sh = v_graph(h)
    refuted, top = v_blast(h)
    return {"hub_public": h.hub_public, "claims": v_claims(h), "claim_graph": [[a, b, n] for (a, b), n in v_claim_graph(h)],
            "graph_findings": [[a, b, r, n] for (a, b, r), n in fe], "graph_dois": [[a, b, n] for (a, b), n in sh],
            "contradictions": v_contradictions(h), "blast_refuted": refuted, "blast_top": top, "gaps": v_gaps(h),
            "evidence_map": v_evidence_map(h), "weak_critical": v_weak_critical(h),
            "circular": v_circular(h),
            "public_brief": v_brief(h)}


def selftest() -> int:
    def f(i, lvl="E1", sem="pass", ext="no", status="stated", circ="no", aff="no", checked="2026-12-01", doi=None):
        return {"id": i, "claim_en": f"claim {i}", "claim_ru": f"вывод {i}", "record_status": status,
                "evidence_level": lvl, "polarity": "positive", "external": ext, "checked": checked,
                "evidence": [{"source": "s1", "relation": "supports", "quote": "q", "locator": "p. 1"}],
                "independence": {"circular": circ, "asrp_affiliated": aff, "independent_sources": 1},
                "verification": {"semantic": sem}}
    src = [{"id": "s1", "ids": {"doi": "10.1/x"}}]
    a = Corner("study-a", "public", src, [f("fa", ext="ok", lvl="E2"), f("fr", status="refuted"),
                                          f("fold", checked="2020-01-01", aff="yes")],
               {"premises": [{"id": "p1", "critical": True, "rests_on": [{"finding": "study-b:fb", "relation": "supports"}]},
                             {"id": "p2", "critical": False, "rests_on": [{"finding": "fr", "relation": "supports"}]}]})
    b = Corner("study-b", "private", [{"id": "s1", "ids": {"doi": "10.1/X"}}], [f("fb", lvl="E0", sem="pending")],
               {"premises": [{"id": "q1", "critical": True, "rests_on": [{"finding": "fb", "relation": "undermines"}]}]})
    c = Corner("study-c", "public", started=False,
               claims=[{"id": "c-x", "claim_en": "x", "claim_ru": "х",
                        "members": [{"finding": "study-a:fa", "relation": "supports"},
                                    {"finding": "study-b:fb", "relation": "undermines"}]}])
    today = dt.date(2026, 12, 7)
    h = Hub([a, b, c], False, today)
    fe, sh = v_graph(h)
    checks = {
        "graph": fe == [(("study-a", "study-b", "supports"), 1)] and sh == [(("study-a", "study-b"), 1)],
        "contradictions": [r[1] for r in v_contradictions(h) if r[0] == "premise"] == ["study-b:fb"],
        "blast": [r[0] for r in v_blast(h)[0]] == ["study-a:fr"],
        "gaps": [r[0] for r in v_gaps(h)] == ["study-b:fb"],
        "map": [r[2] for r in v_evidence_map(h) if r[0] == "study-a"] == [[0, 2, 1, 0, 0]],
        "weak": [r[2] for r in v_weak_critical(h)] == ["study-b:fb"],
        "circular": [r[0] for r in v_circular(h)] == ["study-a:fold"],
        "stale": [r[0] for r in v_stale(h)] == ["study-a:fold"],
        "brief": list(v_brief(h)) == ["study-a"],
        "feed": len(diff({}, snapshot(h))) == 4 and diff(snapshot(h), snapshot(h)) == [],
        "private-shown": "claim fb" in render(h, "en"),
        "public-hides": "claim fb" not in render(Hub([a, b, c], True, today), "en")
                        and "claim fa" in render(Hub([a, b, c], True, today), "en"),
        "ru": "вывод fb" in render(h, "ru"),
        "public-stub": (lambda hp: "fb" not in render(hp, "en") and "fb" not in json.dumps(views_data(hp))
                        and "fb" not in json.dumps(snapshot(hp)) and v_claims(hp) == []
                        and [r for r in v_evidence_map(hp) if r[0] == "study-b"] == [("study-b", None, [], 0, 0, 0, 0, 0)]
                        and "study-b:(private)" in json.dumps(views_data(hp)))(Hub([a, b, c], True, today)),
        "public-no-mutation": "claim fb" in render(Hub([a, b, c], False, today), "en"),
        "claims": [r["id"] for r in v_claims(h)] == ["c-x"] and v_claim_graph(h) == [(("study-a", "study-b"), 1)]
                  and any(r[0] == "claim" for r in v_contradictions(h)),
    }
    for k, ok in checks.items():
        print(f"{'PASS' if ok else 'FAIL'} {k}")
    return 0 if all(checks.values()) else 1


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--today", help="YYYY-MM-DD (default: today)")
    a = ap.parse_args()
    if a.selftest:
        return selftest()
    today = dt.date.fromisoformat(a.today) if a.today else dt.date.today()
    h = load_hub(today)
    prev = json.loads((OUT / "state.json").read_text(encoding="utf-8")) if (OUT / "state.json").exists() else {}
    old_feed = (OUT / "changes.md").read_text(encoding="utf-8") if (OUT / "changes.md").exists() else ""
    outs = outputs(h, prev, old_feed)
    if a.check:
        # The "stale" view depends on the date; --check compares against the snapshot, not the calendar.
        stale = [n for n in ("README.md", "README.ru.md", "state.json", "views.json")
                 if not (OUT / n).exists() or _strip_stale((OUT / n).read_text(encoding="utf-8")) != _strip_stale(outs[n])]
        if stale:
            print("stale knowledge views:", ", ".join(stale), "— run python3 tools/build_knowledge_views.py")
            return 1
        print("knowledge views up to date")
        return 0
    OUT.mkdir(parents=True, exist_ok=True)
    for n, text in outs.items():
        (OUT / n).write_text(text, encoding="utf-8")
    print(f"wrote {len(outs)} files to {OUT.relative_to(ROOT)} — corners {sum(c.started for c in h.corners.values())}"
          f"/{len(h.corners)}, findings {len(h.findings)}")
    return 0


def _strip_stale(text: str) -> str:
    return re.sub(r"(## 9\..*?)(?=\n## 10\.)", "", text, flags=re.S)


if __name__ == "__main__":
    raise SystemExit(main())
