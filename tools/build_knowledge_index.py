#!/usr/bin/env python3
"""Build a local SQLite index of all knowledge corners (ADR-0007 D5). The index is generated, never committed.

    python3 tools/build_knowledge_index.py                      # → build/knowledge.sqlite
    python3 tools/build_knowledge_index.py --q "lucid dream"    # full-text search over findings (EN + RU)
    sqlite3 build/knowledge.sqlite "select corner, evidence_level, count(*) from findings group by 1, 2"

Tables: corners, sources, findings (+ FTS5 findings_fts), evidence, premises, rests_on, claims, claim_members.
Every finding has its global id `<corner>:<id>`. YAML in the corners stays the canon.
"""
from __future__ import annotations

import argparse
import json
import sqlite3
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_knowledge_views import ROOT, load_hub  # noqa: E402

DB = ROOT / "build" / "knowledge.sqlite"
SCHEMA = """
create table corners(slug text primary key, visibility text, started int, thesis_en text, thesis_ru text);
create table sources(gid text primary key, corner text, id text, kind text, title text, year int, doi text,
  access text, license text, publisher_affiliation text, peer_review text, file text);
create table findings(gid text primary key, corner text, id text, claim_en text, claim_ru text, type text, polarity text,
  record_status text, evidence_level text, tier text, basis text, semantic text, external text, checked text,
  asrp_affiliated text, circular text);
create virtual table findings_fts using fts5(gid unindexed, claim_en, claim_ru, tokenize='unicode61');
create table evidence(gid text, source text, locator text, quote text, relation text);
create table premises(gid text primary key, corner text, id text, claim_en text, claim_ru text, role text, critical int);
create table rests_on(premise text, finding text, relation text);
create table claims(id text primary key, claim_en text, claim_ru text);
create table claim_members(claim text, finding text, relation text);
"""


def build(db: Path) -> dict:
    h = load_hub(__import__("datetime").date.today())
    db.parent.mkdir(parents=True, exist_ok=True)
    if db.exists():
        db.unlink()
    con = sqlite3.connect(db)
    con.executescript(SCHEMA)
    for c in h.corners.values():
        th = (c.argument or {}).get("thesis") or {}
        con.execute("insert into corners values (?,?,?,?,?)", (c.slug, c.visibility, int(c.started), th.get("claim_en"), th.get("claim_ru")))
        for sid, s in c.sources.items():
            con.execute("insert or replace into sources values (?,?,?,?,?,?,?,?,?,?,?,?)",
                        (f"{c.slug}:{sid}", c.slug, sid, s.get("kind"), s.get("title"), s.get("year") if isinstance(s.get("year"), int) else None,
                         (s.get("ids") or {}).get("doi"), s.get("access"), s.get("license"), s.get("publisher_affiliation"),
                         s.get("peer_review"), s.get("file")))
        for fid, f in c.findings.items():
            g, v, ind = f"{c.slug}:{fid}", f.get("verification") or {}, f.get("independence") or {}
            con.execute("insert or replace into findings values (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
                        (g, c.slug, fid, f.get("claim_en"), f.get("claim_ru"), f.get("type"), f.get("polarity"),
                         f.get("record_status"), f.get("evidence_level"), f.get("tier", "raw"), f.get("basis"),
                         v.get("semantic"), f.get("external"), str(f.get("checked")), ind.get("asrp_affiliated"), ind.get("circular")))
            con.execute("insert into findings_fts values (?,?,?)", (g, f.get("claim_en") or "", f.get("claim_ru") or ""))
            for ev in f.get("evidence") or []:
                con.execute("insert into evidence values (?,?,?,?,?)", (g, ev.get("source"), ev.get("locator"), ev.get("quote"), ev.get("relation")))
        for p in c.premises:
            pg = f"{c.slug}:{p.get('id')}"
            con.execute("insert or replace into premises values (?,?,?,?,?,?,?)",
                        (pg, c.slug, p.get("id"), p.get("claim_en"), p.get("claim_ru"), p.get("role"), int(bool(p.get("critical")))))
            for r in p.get("rests_on") or []:
                ref = r["finding"] if ":" in r["finding"] else f"{c.slug}:{r['finding']}"
                con.execute("insert into rests_on values (?,?,?)", (pg, ref, r.get("relation")))
    for cl in h.claims:
        con.execute("insert or replace into claims values (?,?,?)", (cl["id"], cl.get("claim_en"), cl.get("claim_ru")))
        for m in cl.get("members") or []:
            con.execute("insert into claim_members values (?,?,?)", (cl["id"], m["finding"], m.get("relation")))
    con.commit()
    counts = {t: con.execute(f"select count(*) from {t}").fetchone()[0]
              for t in ("corners", "sources", "findings", "evidence", "premises", "claims")}
    con.close()
    return counts


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--db", default=str(DB))
    ap.add_argument("--q", help="full-text query over findings (EN + RU)")
    ap.add_argument("--limit", type=int, default=20)
    a = ap.parse_args()
    db = Path(a.db)
    if a.q:
        if not db.exists():
            build(db)
        con = sqlite3.connect(db)
        rows = con.execute("""select f.gid, f.evidence_level, f.record_status, f.tier, coalesce(f.semantic,''), f.claim_en
                              from findings_fts x join findings f on f.gid = x.gid
                              where findings_fts match ? order by rank limit ?""", (a.q, a.limit)).fetchall()
        for r in rows:
            print(f"{r[1]} {r[2]:7} {r[3]:4} {r[4]:7} {r[0]}\n    {r[5]}")
        return 0
    print(json.dumps(build(db)), "→", db.relative_to(ROOT) if db.is_relative_to(ROOT) else db)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
