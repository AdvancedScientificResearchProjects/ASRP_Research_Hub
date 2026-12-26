**English | [Русский](READING.ru.md)**

[ASRP Research Hub](../../README.md) › [Site map](../README.md) › **Reading the registry**

# Reading the registry — ASRP_Research_Hub

[↑ AGENTS.md](../../AGENTS.md) · the other mission: [Working with the registry](MAINTAINING.md)

How to **answer a question** from this repository: find a study, a paper, a DOI, a report or a
status, and say it honestly. Reading changes no files. If you find an error while reading, report
it, and fix it only as a separate task under [MAINTAINING.md](MAINTAINING.md).

## Where to look, in this order

| Question | Read first | Then |
|---|---|---|
| Which studies exist, their repo, visibility, status, family | [`metadata.yaml`](../../metadata.yaml) → `studies:`, `families:` | [`docs/studies/`](../studies/README.md) (one page per study) and [`docs/families/`](../families/README.md) |
| A paper: DOI, date, which study it grounds, caveats | `metadata.yaml` → `publications:` | [`docs/publications/`](../publications/README.md): one page per work, the **Caveats** list and the **DOI provenance note** |
| The three publishing channels and what is built | `metadata.yaml` → `streams:` | [`docs/streams/`](../streams/README.md) |
| Patents linked to studies | `metadata.yaml` → `patents:` | [`docs/patents/`](../patents/README.md) |
| Who is on the team | README: [Research team](../../README.md#research-team) | per-paper author lists in `reports/<slug>/metadata.yaml` |
| What the studies' knowledge says: findings, evidence levels, contradictions, cross-study claims | [`docs/knowledge/README.md`](../knowledge/README.md) (generated views) | the corner files: hub `knowledge/*.yaml`, a study's `studies/<slug>/knowledge/`; the graph is built locally (`tools/build_knowledge_graph.py`) |
| The study's own data, code, results | the study repo itself (`studies/<slug>/`, see below) | — |
| Anything about ASRP beyond this hub (people, money, history, how the work connects) | the company memory, `ASRP_All_Memory` → `START.md` (this hub is mounted there as `sources/research-hub`) | — |

`metadata.yaml` is the machine-readable source of truth; [`README.md`](../../README.md) (English)
and [`README.ru.md`](../../README.ru.md) (Russian) are the landing page; the pages under `docs/` are generated from
it by `tools/build_pages.py`.
If the two disagree, `metadata.yaml` wins. Report the disagreement.

## How to find a work

- **By DOI.** The DOI is the primary key. Search `metadata.yaml` for it. The RG ID is
  reference-only and cannot be checked automatically (ResearchGate answers HTTP 403).
- **By study.** The slug is the folder name under `studies/`; the GitHub repo name is in the
  `repo:` / `url:` field of that study in `metadata.yaml`.
- **No dedicated repo.** A work that has no study repo has its PDF and `metadata.yaml` in
  `reports/<slug>/`.
- **Channel 3.** Articles of the asrp.science journal are in the `journal/documents` submodule.

## Reading inside a study

The `studies/*` and `journal/documents` folders are git submodules and are empty after a plain
clone.

- Fetch one study when you need its files: `git submodule update --init --depth 1 studies/<slug>`.
- Do **not** fetch `studies/hyperbolic-blood-plasma` (948 MB) or `studies/hyperbolic-saccharomyces`
  (2.4 GB): they are gitlink-only (`update = none`). Read single files from GitHub with `gh`
  instead.
- A study marked **Private — not yet published** needs access to its repo; without it, say that the
  content is not available rather than guessing it.

## Saying it honestly

- A row marked ⚠ carries a caveat. Quote the caveat with the claim, never the claim alone (the
  **Caveats** list in `docs/publications/`; `caveat_en`/`caveat_ru` in `metadata.yaml`).
- The asrp.science journal is **ASRP's own Crossref imprint** (`10.66082`): founder-affiliated and
  self-published, **not independent validation**. Peer review is not described.
- Proposed or conceptual systems in the papers (GMS/GFS architecture, the forecasting system, the
  NFT "Banchenko-Market") are **not deployed or revenue-generating**.
- Patents are **applications**, not granted patents, unless a source shows the grant.
- **Private** and **planned** studies are not available; say so.
- The ResearchGate figures are a dated snapshot (reference only), not live numbers.
- The full truth rules (documented / stated / open / refuted, wording that must not be used outside)
  are in `ASRP_All_Memory` → `START.md` and `rules/speech.yaml`. Before writing text for outside use,
  follow them.

## Privacy

Private studies stay private. The hub's own visibility and classification are in `metadata.yaml` and
[`.asrp/project.yaml`](../../.asrp/project.yaml) (the hub is public: anyone can read what is committed here). Do not copy
content of private studies into anything meant for outside use. Author lists in `reports/<slug>/metadata.yaml` are public bylines;
never add or repeat contact or other personal data (see [`SECURITY.md`](../../SECURITY.md)).
The knowledge views are built with `hub_public: true`: a non-public study appears there by name only. Its findings
and the cross-study claims it takes part in are in the closed module `private/` — do not reconstruct them.
