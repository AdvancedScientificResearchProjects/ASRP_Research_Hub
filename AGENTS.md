# AGENTS.md — ASRP_Research_Hub

Entry point for every runtime that opens this repository (Claude Code, Codex, OpenCode, a human).
Runtime-specific bootstrap files ([`CLAUDE.md`](CLAUDE.md)) point here and never restate these rules.
ASRP ecosystem links (agent hierarchy, model vault, repository standard) are machine-readable in
[`.asrp/project.yaml`](.asrp/project.yaml).

## Two missions: read or work

Decide which one the task is, then open that page. Most questions are **read**; a task that changes a
file is **work**.

| Mission | When | Go to |
|---|---|---|
| **Read** | Answer a question from the registry: which studies exist, a DOI, a paper's caveats, a study's status or visibility, where a report lives | [`docs/agents/READING.md`](docs/agents/READING.md) |
| **Work** | Change the registry: add or update a study, a publication row, a report, a submodule; regenerate visuals; commit | [`docs/agents/MAINTAINING.md`](docs/agents/MAINTAINING.md) |

Reading changes no files. A mistake found while reading becomes a separate **work** task.

## What this repo is (and isn't)

This is a **registry**, not a content store. It cross-references the same body of ASRP work across
three parallel surfaces ("channels", earlier called "streams" / «каналы»):

1. **Channel 1** — study repositories with actual code/data, connected as git submodules under `studies/`.
2. **Channel 2** — ResearchGate profiles (Banchenko/Kapustin/Grivtsova) — manual snapshot only; RG
   blocks automated requests (403).
3. **Channel 3** — articles published in the asrp.science journal (DOI prefix `10.66082`, ASRP is its
   own Crossref publisher), connected as the `journal/documents` submodule.

By default the hub does **not** duplicate a study's code — that lives in the study's own repo
(Channel 1). This hub holds:

- `README.md` (English) and `README.ru.md` (Russian) — the landing page, and `docs/` — one page per study,
  family and publication; all generated from `metadata.yaml` by `tools/build_pages.py` (never edited by hand).
- `metadata.yaml` — machine-readable source of truth for the registry (schema v2).
- `studies/<slug>/` — git submodules pointing at `../<RepoName>.git` (relative URL, sibling repo on
  the same host/org).
- `reports/` — standalone PDFs for works that have **no dedicated study repo** (Channel 1 = `—`, or a
  repo that exists but isn't connected / is out of scope for this hub). Precedent:
  `reports/bci-systems-and-neural-interfaces-review/` (publications row 2) and
  `reports/gms-gfs-architectural-whitepaper/` (row 3). This is the established place for a work's own
  paper file when there's nowhere else in this hub for it to live — use it, don't invent a different
  location or punt the file to an unrelated repo.

**DOI is the primary key**, not RG ID — RG ID is reference-only since ResearchGate can't be queried
automatically.

## Rules for both missions

- **DOI is the key**, the RG ID is reference only; `metadata.yaml` is the source of truth.
- **Label, don't assert.** A ⚠ claim keeps its caveat wherever it is quoted or written.
- **No personal data.** Never add or repeat contact or other personal data ([`SECURITY.md`](SECURITY.md)).
- **What goes where** (public tree, closed module `private/`, nowhere): read
  [`docs/agents/PUBLISHING.md`](docs/agents/PUBLISHING.md) before adding or moving anything.
- **Private stays private.** Private studies stay private; the hub's own visibility is in `metadata.yaml` and
  `.asrp/` (it is going public soon). Content of private studies is not copied into anything meant for outside use.
