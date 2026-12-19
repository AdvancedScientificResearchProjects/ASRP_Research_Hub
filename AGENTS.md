# AGENTS.md — ASRP_Research_Hub

Maintainer rules for `ASRP_Research_Hub`. They apply to every runtime that opens this repository
(Claude Code, Codex, OpenCode, a human). Runtime-specific bootstrap files ([`CLAUDE.md`](CLAUDE.md))
point here and never restate these rules.

ASRP ecosystem links (agent hierarchy, model vault, repository standard) are machine-readable in
[`.asrp/project.yaml`](.asrp/project.yaml).

## What this repo is (and isn't)

This is a **registry**, not a content store. It cross-references the same body of ASRP work across
three parallel surfaces ("streams" / «потоки»):

1. **Stream 1** — study repositories with actual code/data, connected as git submodules under `studies/`.
2. **Stream 2** — ResearchGate profiles (Banchenko/Kapustin/Grivtsova) — manual snapshot only; RG
   blocks automated requests (403).
3. **Stream 3** — articles published in the asrp.science journal (DOI prefix `10.66082`, ASRP is its
   own Crossref publisher), connected as the `journal/documents` submodule.

By default the hub does **not** duplicate a study's code — that lives in the study's own repo
(Stream 1). This hub holds:

- `README.md` (English) and `README.ru.md` (Russian) — the registry tables and narrative sections.
  The two files carry the same content, one language each; **every change goes into both**.
- `metadata.yaml` — machine-readable source of truth for the registry; keep it in sync with both READMEs.
- `studies/<slug>/` — git submodules pointing at `../<RepoName>.git` (relative URL, sibling repo on
  the same host/org).
- `reports/` — standalone PDFs for works that have **no dedicated study repo** (Stream 1 = `—`, or a
  repo that exists but isn't connected / is out of scope for this hub). Precedent:
  `reports/bci-systems-and-neural-interfaces-review/` (publications row 2) and
  `reports/gms-gfs-architectural-whitepaper/` (row 3). This is the established place for a work's own
  paper file when there's nowhere else in this hub for it to live — use it, don't invent a different
  location or punt the file to an unrelated repo.
- `archive/` — byte-identical copies of files taken before a rewording pass. Never edit them.

**DOI is the primary key**, not RG ID — RG ID is reference-only since ResearchGate can't be queried
automatically.

## Adding a new study/publication to the registry

First figure out what actually exists for this study — the two streams are independent and a study
can have either, both, or neither yet:

1. **Does it have its own GitHub repo** (code, data, or a dedicated study repository)?
2. **Does it have a paper/DOI** (published on asrp.science, or elsewhere)?

### If a dedicated repo exists and isn't connected yet

```bash
git submodule add ../<RepoName>.git studies/<descriptive-kebab-slug>
```

- Use the **relative** URL form (`../<RepoName>.git`), matching every existing entry in `.gitmodules`.
- Before adding, check the repo's size. If it's very large (existing precedent:
  `hyperbolic-saccharomyces` at 2.4 GB, `hyperbolic-blood-plasma` at 948 MB), use the gitlink-only
  technique instead of a normal submodule add — register the commit pointer without cloning bytes:
  ```bash
  git update-index --add --cacheinfo 160000,<commit-sha>,studies/<slug>
  ```
  and add `update = none` under that submodule's stanza in `.gitmodules`, matching the two existing
  heavy entries.
- Add the study to the **Research registry — studies** table (`README.md`) and **Реестр
  исследований** (`README.ru.md`), to its family under **Study families** / **Семейства
  исследований**, and to the folder tree under **Structure** / **Структура** with its
  size/visibility annotation if notable (private, gitlink, etc.). Update the public/private counts
  wherever they appear (overview, quick navigation, streams, footer status) in both files.

### Always: add/update the publications row

The **Research registry — publications and reports** table (`README.md`) and **Реестр публикаций и
отчётов** (`README.ru.md`) have columns:
`# | Canonical work | DOI / journal | RG ID (ref.) | Date | Stream 1 · Report`

To fit a phone screen, the two registry tables (studies, publications) are drawn in two cells per row: `#` on the
left, the other columns stacked in the right cell in the header's order (joined with `<br>` / `·`, labelled where a
value is bare). A new row keeps that form. A name or path that has no break point and would not fit a 390 px
column gets zero-width spaces written as `&#8203;` (after each `_` of a repository name in the link text, after each `/`
of a path inside `<code>…</code>`); the link URL stays untouched. Don't use `<wbr>`: GitHub's sanitizer strips it.
Every other table keeps its normal columns and may scroll inside its own box on a phone; a new wide table is declared
in `tests/test_mobile.py` (`SCROLLING_TABLES`). See [`docs/PHONE_CHECK.md`](docs/PHONE_CHECK.md).

- **DOI**: verify it against the actual paper/journal page, not a citation aggregator's guess — this
  repo has a documented history of misattributed DOIs (see the **DOI provenance note** under the
  table). If two studies could plausibly share a similar DOI or title, double-check you're not
  duplicating or crossing wires with an existing row.
- **RG ID**: only fill in if the user gives it to you or it's already documented elsewhere in this
  repo — don't try to fetch it from ResearchGate (it 403s bots).
- **Stream 1 · Report**: link to the `studies/<slug>` folder if connected, or the target repo name
  with a note like "not connected" if it exists but isn't a submodule yet, or `—` if there's no
  dedicated repo at all. Add the `reports/<slug>/` link when a PDF is stored here.
- If the study has no DOI yet (e.g. a technical report), write `no DOI (<type>)` in `README.md` and
  `без DOI (<тип>)` in `README.ru.md` — see row 2 (BCI Systems review) as precedent.
- Keep the row's date in the same granularity the source paper uses (year, or year-month if known).
- A row that needs a caveat gets ⚠ and a sentence in the **Caveats** / **Оговорки** note that names
  the row by its number; the same caveat goes into the entry's `caveat:` in `metadata.yaml`.
  Renumbering rows means re-checking every row number in that note.

### Don't build out Stream 2 infrastructure speculatively

Stream 2 (ResearchGate) is **planned, not built** (README **Streams** section). Don't create a
`researchgate/` folder or submodule unless the user explicitly asks — a registry row with just a
DOI/RG ID reference is sufficient until that stream is actually built out.

### If the user wants to create a brand-new GitHub repo for a study

That's a shared/hard-to-reverse action (new remote repo, visibility settings, org placement) —
confirm the repo name, visibility, and org/owner with the user before running `gh repo create` or
equivalent. Don't create it silently as a side effect of registering a study.

## Language rule

Documentation follows the ASRP bilingual standard (language isolation): `README.md` is English only,
`README.ru.md` is Russian only, each opens with a link to the other. Don't mix languages inside a
sentence, heading or table cell. `SECURITY.md` and `CONTRIBUTING.md` are single files with a full
Russian part followed by a full English part. Reference:
`ASRP_Agents_Hierarchy/docs/style/BILINGUAL_STANDARD.md`.

## Validate before committing

- `git status --short` — confirm only intended files changed (both READMEs, `metadata.yaml`,
  `.gitmodules`, and/or a new `studies/<slug>` submodule entry).
- If you touched `.gitmodules`, run `git submodule status` to confirm the new entry resolves correctly.
- Check that every relative link in both READMEs resolves to an existing path.
- If you changed `metadata.yaml` (studies, streams, reports, journal papers, patents), regenerate the README
  visuals: `python3 tools/build_visuals.py`, then `python3 tools/build_visuals.py --check` must pass. Never edit
  the SVGs in `docs/assets/visuals/` by hand — fix the generator instead. The generator also writes the portrait
  phone twin `NAME-mobile.<lang>.svg` of each README figure.
- After changing a figure or a README, run `python3 tools/mobile_pictures.py` (offers the phone twin through
  `<picture>` and writes the folded figure description), then `python3 -m unittest discover -s tests` must pass.
- Knowledge views (ADR-0006, knowledge standard `asrp-knowledge/1.0` in ASRP_All_Memory `rules/`): after a
  study's `knowledge/` changed (submodule bump) or the hub's own `knowledge/` changed, run
  `python3 tools/build_knowledge_views.py`, then `--check` must pass. Never edit `docs/knowledge/` by hand.
  Visibility is one flag, `.asrp/knowledge-views.yaml` → `hub_public`; set it to `true` before the hub goes public.
- Commit messages follow Conventional Commits (`feat|fix|docs|chore|refactor|…(scope): subject`).
- Only commit when explicitly asked to.
