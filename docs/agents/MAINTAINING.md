**English | [Русский](MAINTAINING.ru.md)**

[ASRP Research Hub](../../README.md) › [Site map](../README.md) › **Working with the registry**

# Working with the registry — ASRP_Research_Hub

[↑ AGENTS.md](../../AGENTS.md) · the other mission: [Reading the registry](READING.md)

How to **change** this repository: add or update a study, a publication row, a report; keep the two
READMEs and `metadata.yaml` in step; validate and commit. Read [`AGENTS.md`](../../AGENTS.md) first
for what the repository is and where its data lives — this page assumes it.

## Adding a new study/publication to the registry

First figure out what actually exists for this study — the two channels are independent and a study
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
- Add the study to `metadata.yaml` → `studies:` (slug, repo, url, real visibility, status, family id,
  `title_en/ru`, `short_en/ru`, `gitlink_size` if heavy), then run `python3 tools/build_visuals.py` and
  `python3 tools/build_pages.py`: the README counts, the family lists, the study page and the indexes follow.

### Always: add/update the publications row

A publication is an entry of `metadata.yaml` → `publications:` (the order is the registry row order); its page,
the publications index and the README "Latest" list are generated. The rules below still apply to its fields.

To fit a phone screen, the stacked index tables (studies, families) are drawn in two cells per row: `#` on the
left, the other columns stacked in the right cell in the header's order (joined with `<br>` / `·`, labelled where a
value is bare). A new row keeps that form. A name or path that has no break point and would not fit a 390 px
column gets zero-width spaces written as `&#8203;` (after each `_` of a repository name in the link text, after each `/`
of a path inside `<code>…</code>`); the link URL stays untouched. Don't use `<wbr>`: GitHub's sanitizer strips it.
Every other table keeps its normal columns and may scroll inside its own box on a phone; a new wide table is declared
in `tests/test_mobile.py` (`SCROLLING_TABLES`). See [`docs/PHONE_CHECK.md`](../PHONE_CHECK.md).

- **DOI**: verify it against the actual paper/journal page, not a citation aggregator's guess — this
  repo has a documented history of misattributed DOIs (see the **DOI provenance note** under the
  table). If two studies could plausibly share a similar DOI or title, double-check you're not
  duplicating or crossing wires with an existing row.
- **RG ID**: only fill in if the user gives it to you or it's already documented elsewhere in this
  repo — don't try to fetch it from ResearchGate (it 403s bots).
- **Channel 1 · Report**: link to the `studies/<slug>` folder if connected, or the target repo name
  with a note like "not connected" if it exists but isn't a submodule yet, or `—` if there's no
  dedicated repo at all. Add the `reports/<slug>/` link when a PDF is stored here.
- If the study has no DOI yet (e.g. a technical report), write `no DOI (<type>)` in `README.md` and
  `без DOI (<тип>)` in `README.ru.md` — see row 2 (BCI Systems review) as precedent.
- Keep the row's date in the same granularity the source paper uses (year, or year-month if known).
- A row that needs a caveat gets ⚠ and a sentence in the **Caveats** / **Оговорки** note that names
  the row by its number; the same caveat goes into the entry's `caveat_en`/`caveat_ru` in `metadata.yaml` `publications[]`.
  Renumbering rows means re-checking every row number in that note.

### Don't build out Channel 2 infrastructure speculatively

Channel 2 (ResearchGate) exists (author profiles, papers, a lab page) but is **not linked yet** (README section **Where ASRP research is published**). Don't create a
`researchgate/` folder or submodule unless the user explicitly asks — a registry row with just a
DOI/RG ID reference is sufficient until that channel is actually built out.

### Publication channels: maintainer notes

Readers do not see these on `docs/streams/`, but they matter when working on the registry:

- ResearchGate blocks bots (HTTP 403); profile snapshots are taken manually by the owner, RG ID is reference-only.
- The asrp.science journal was connected 2026-07-19 as the submodule `journal/documents`; since 2026-12-22 it is the public repository `ASRP_ASRP.science_Documents`. Its documents
  database is genuinely thin; its active articles with DOI are the `kind: self-published` entries of
  `metadata.yaml` (the README count is generated from them), checked against the live site and the public GraphQL API
  (`asrp.science/public-graphql`). No extraction pipeline is needed.
- Two very large repositories (`hyperbolic-blood-plasma` 948 MB, `hyperbolic-saccharomyces` 2.4 GB) are linked
  by gitlink pointer only, nothing cloned.

### If the user wants to create a brand-new GitHub repo for a study

That's a shared/hard-to-reverse action (new remote repo, visibility settings, org placement) —
confirm the repo name, visibility, and org/owner with the user before running `gh repo create` or
equivalent. Don't create it silently as a side effect of registering a study.

## Registry data and generated pages

`metadata.yaml` (schema v2) holds every entity once: `families[]`, `studies[]` (with `title_*`, `short_*`,
`family` = a family id), `publications[]` (one list in README row order: `kind`, `title_*`, `caveat_en` +
`caveat_ru`, `studies`/`family`, `report` + `file`, `journal_document`) and `patents[]` (with `studies`). A new
study, publication or patent application is added there first; a caveat always comes in both languages.

Every page under `docs/studies/`, `docs/families/`, `docs/publications/`, `docs/patents/`, `docs/streams/`, the
site map `docs/README(.ru).md` and `docs/data/registry.jsonld` is written by `tools/build_pages.py` from
`metadata.yaml` (and `reports/<id>/metadata.yaml` for full title, venue and author byline). Never edit them by hand:
change the data or the wording table in the generator. A private study keeps a stub page (title, family, status;
no repository name or link); publishing it changes only its `visibility:`. Slugs and ids are permanent page URLs —
do not rename them. The page generator and the link checker never read `private/`. A figure for a page is added by
dropping `docs/assets/visuals/<slot>.<lang>.svg` (+ `-mobile` twin); the slots are marked `<!-- figure-slot: … -->` in
the pages. The page figures (`study-map`, `hub-overview`, `publications-timeline`, `evidence-strip`, `family-<id>`,
`study-<slug>`) are written by `tools/build_hub_figures.py`; the banner, the channels diagram and the navigation icons
by `tools/build_visuals.py`. `evidence-strip` draws public studies only and is not written while none has a finding.

## Closed module `private/`

`private/` is the git submodule `ASRP_Research_Hub_Sensitive` (private repository; access for ASRP members only)
(RESTRICTED, never published). It holds private-study knowledge, third-party full texts under NC or unclear
licenses, documents with unresolved image rights, and raw self-audit data. `.gitmodules` sets `update = none`,
so a public clone does not fetch it; people with access run `git submodule update --init private`. Public
generators (visuals, knowledge views, the Pages build) must not read `private/`; only an internal build may.
One home per item: move content there in a pair of PRs (add there, remove here). What goes where: [PUBLISHING.md](PUBLISHING.md).

## Language rule

Documentation follows the ASRP bilingual standard (language isolation): `README.md` is English only,
`README.ru.md` is Russian only, each opens with a link to the other. Don't mix languages inside a
sentence, heading or table cell. Every new page is a pair: `X.md` (English) and a complete twin `X.ru.md`
(Russian), each starting with a language-switch line; `SECURITY`, `CONTRIBUTING` and `CHANGELOG` follow the
same pair form. Reference:
`ASRP_Agents_Hierarchy/docs/style/BILINGUAL_STANDARD.md`.

## Validate before committing

- `git status --short` — confirm only intended files changed (both READMEs, `metadata.yaml`,
  `.gitmodules`, and/or a new `studies/<slug>` submodule entry).
- If you touched `.gitmodules`, run `git submodule status` to confirm the new entry resolves correctly.
- Check that every relative link in both READMEs resolves to an existing path.
- If you changed `metadata.yaml` (studies, channels, reports, journal papers, patents), regenerate the README
  visuals: `python3 tools/build_visuals.py`, then `python3 tools/build_visuals.py --check` must pass. Never edit
  the SVGs in `docs/assets/visuals/` by hand — fix the generator instead. The generator also writes the portrait
  phone twin `NAME-mobile.<lang>.svg` of each README figure. Then the page figures: `python3 tools/build_hub_figures.py`,
  `--check` must pass (it aborts the build if a label does not fit or a font is below the phone floor).
- If you changed `metadata.yaml` or `reports/*/metadata.yaml`, regenerate the pages: `python3 tools/build_pages.py`,
  then `python3 tools/build_pages.py --check` must pass (stale or orphaned page = failure), and
  `python3 tools/check_links.py` must report 0 problems (links to private repositories are warnings while
  `hub.visibility` is `private`, errors once it is `public`).
- After changing a figure or a README, run `python3 tools/mobile_pictures.py` (offers the phone twin through
  `<picture>` and writes the folded figure description), then `python3 -m unittest discover -s tests` must pass.
- Knowledge views (ADR-0006, knowledge standard `asrp-knowledge/1.4` in ASRP_All_Memory `rules/`): after a
  study's `knowledge/` changed (submodule bump) or the hub's own `knowledge/` changed, run
  `python3 tools/build_knowledge_views.py`, then `--check` must pass. Never edit `docs/knowledge/` by hand.
  The public studies must be checked out for the views and the graph, otherwise the build stops with exit code 2 and
  prints the command; `hyperbolic-saccharomyces` is 2.4 GB and `hyperbolic-blood-plasma` 948 MB (only `knowledge/` is read).
  Visibility is one flag, `.asrp/knowledge-views.yaml` → `hub_public`; it is `true` (ADR-0007 D9) and must stay
  `true` in every commit: a non-public study is then a name-only stub. Hub claims with a member in a non-public study
  go to the closed module (`private/knowledge/claims.yaml`), not to `knowledge/claims.yaml`. Full texts in
  `knowledge/files/` only for CC0/CC-BY sources (ADR-0007 D10); anything else goes to `private/`.
  Local query index (ADR-0007 D5): `python3 tools/build_knowledge_index.py` → `build/knowledge.sqlite` (git-ignored);
  search with `--q "<words>"`. Never commit the index.
  Knowledge graph: `python3 tools/build_knowledge_graph.py` builds the viewer into `build/site/knowledge/graph/`
  (git-ignored) and writes `docs/knowledge/graph/summary.json`; commit only the summary, then `--check` must pass.
  Edit the viewer only in `docs/knowledge/graph/viewer_template.html`; libraries are vendored once in
  `docs/knowledge/graph/libs/` with their MIT notices (`THIRD_PARTY_LICENSES.md`). Never commit the built HTML or a
  Kumu JSON. Before the graph or views are hosted, the owner decides the host, and they are checked for personal data
  of private individuals (names of participants, donors, percipients or private contacts must not appear).
- Commit messages follow Conventional Commits (`feat|fix|docs|chore|refactor|…(scope): subject`).
- Only commit when explicitly asked to.
