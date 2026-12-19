# Working with the registry — ASRP_Research_Hub

[↑ AGENTS.md](../../AGENTS.md) · the other mission: [Reading the registry](READING.md)

How to **change** this repository: add or update a study, a publication row, a report; keep the two
READMEs and `metadata.yaml` in step; validate and commit. Read [`AGENTS.md`](../../AGENTS.md) first
for what the repository is and where its data lives — this page assumes it.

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
  the SVGs in `docs/assets/visuals/` by hand — fix the generator instead.
- Commit messages follow Conventional Commits (`feat|fix|docs|chore|refactor|…(scope): subject`).
- Only commit when explicitly asked to.
