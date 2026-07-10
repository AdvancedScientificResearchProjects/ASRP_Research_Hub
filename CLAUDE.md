# CLAUDE.md

Guidance for Claude Code when working in `asrp.research-hub`.

## What this repo is (and isn't)

This is a **registry**, not a content store. It cross-references the same body of ASRP work across
three parallel surfaces ("potoki"):

1. **Поток 1** — study repositories with actual code/data, connected as git submodules under `studies/`
2. **Поток 2** — ResearchGate profiles (Banchenko/Kapustin/Grivtsova) — manual snapshot only, RG blocks automated requests (403)
3. **Поток 3** — articles published in the asrp.science journal (DOI prefix `10.66082`, ASRP is its own Crossref publisher)

The hub does **not** store paper PDFs, full text, or duplicate a study's code. That content lives in
the study's own repo (Поток 1) or in `Kapustin2000/publications` (Kapustin's personal author copy —
a different repo, different convention, see its own CLAUDE.md). This hub only holds:

- `README.md` — the registry table + narrative sections (lab overview, glossary, open questions)
- `studies/<slug>/` — git submodules pointing at `../<RepoName>.git` (relative URL, sibling repo on the same host/org)
- `reports/` — **explicit exception**, user-requested. Standalone PDFs for works that have no dedicated
  study repo (Поток 1 = `—`) and no DOI yet. Precedent: `reports/bci-systems-and-neural-interfaces-review.pdf`
  (registry row 2). Don't add new files here speculatively — this is per-request, not a general pattern;
  if a study later gets its own repo, prefer that (submodule) over dropping more PDFs here.

**DOI is the primary key**, not RG ID — RG ID is reference-only since ResearchGate can't be queried automatically.

## Adding a new study/publication to the registry

First figure out what actually exists for this study — the two streams are independent and a study can have either, both, or neither yet:

1. **Does it have its own GitHub repo** (code, data, or a dedicated study repository)?
2. **Does it have a paper/DOI** (published on asrp.science, or elsewhere)?

### If a dedicated repo exists and isn't connected yet

```bash
git submodule add ../<RepoName>.git studies/<descriptive-kebab-slug>
```

- Use the **relative** URL form (`../<RepoName>.git`), matching every existing entry in `.gitmodules`
- Before adding, check the repo's size. If it's very large (existing precedent: `hyperbolic-saccharomyces` at 2.4GB, `hyperbolic-blood-plasma` at 948MB), use the gitlink-only technique instead of a normal submodule add — register the commit pointer without cloning bytes:
  ```bash
  git update-index --add --cacheinfo 160000,<commit-sha>,studies/<slug>
  ```
  and add `update = none` under that submodule's stanza in `.gitmodules`, matching the two existing heavy entries.
- Update the folder tree diagram in `README.md`'s `## Структура` section to list the new submodule, including its size/visibility annotation if notable (private, gitlink, etc.)

### Always: add/update the registry row

The registry table in `README.md` (`## Реестр публикаций`) has columns:
`# | Canonical work | DOI / журнал | RG ID | Дата | Поток 1 (репо)`

- **DOI**: verify it against the actual paper/journal page, not a citation aggregator's guess — this repo has a documented history of misattributed DOIs (see "Исправленные ошибки" note in the README). If two studies could plausibly share a similar DOI or title, double-check you're not duplicating or crossing wires with an existing row.
- **RG ID**: only fill in if the user gives it to you or it's already documented elsewhere (e.g. in `Kapustin2000/publications`) — don't try to fetch it from ResearchGate (it 403s bots).
- **Поток 1 (репо)**: link to the `studies/<slug>` folder name if connected, or the target repo name with a note like "не подключён" if it exists but isn't a submodule yet, or `—` if there's no dedicated repo at all.
- If the study has no DOI yet (e.g. a technical report), write `без DOI (<type>)` — see row 2 (BCI Systems review) as precedent.
- Keep the row's `Дата` in the same granularity the source paper uses (year, or year-month if known).

### Don't build out Поток 2 / Поток 3 infrastructure speculatively

`researchgate/` and `journal/documents/` are explicitly marked unimplemented in the README's "Открытые вопросы"
section. Don't create folders or submodules for them unless the user explicitly asks — a registry row with
just a DOI/RG ID reference is sufficient until those streams are actually built out.

### If the user wants to create a brand-new GitHub repo for a study

That's a shared/hard-to-reverse action (new remote repo, visibility settings, org placement) — confirm the
repo name, visibility, and org/owner with the user before running `gh repo create` or equivalent, per this
project's general safety rules. Don't create it silently as a side effect of registering a study.

## Validate before committing

- `git status --short` — confirm only intended files changed (README.md, `.gitmodules`, and/or a new
  `studies/<slug>` submodule entry)
- If you touched `.gitmodules`, run `git submodule status` to confirm the new entry resolves correctly
- Only commit when explicitly asked to
