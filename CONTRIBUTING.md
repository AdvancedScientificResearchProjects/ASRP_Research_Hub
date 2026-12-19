**English | [Русский](CONTRIBUTING.ru.md)**

[ASRP_Research_Hub](README.md) › **Contributing**

# Contributing

The hub is a registry, so every change preserves provenance and never silently alters the meaning
of a source.

1. Work on a separate branch and open a pull request into `main`.
2. When adding or changing a study or publication, follow the rules in [`docs/agents/MAINTAINING.md`](docs/agents/MAINTAINING.md):
   the DOI is checked against the paper's page, the RG ID is reference-only, heavy repositories are
   connected as gitlink pointers.
3. Make the same change in both READMEs — [`README.md`](README.md) (English) and
   [`README.ru.md`](README.ru.md) (Russian) — and in [`metadata.yaml`](metadata.yaml).
4. A claim that a source cannot confirm is flagged ⚠ with a caveat, not presented as fact.
5. Commit messages follow Conventional Commits (`docs(registry): …`, `chore(studies): …`).
6. Never add secrets or personal data — see [`SECURITY.md`](SECURITY.md).
7. By contributing you agree that your contribution is licensed as the rest of the repository
   (CC BY 4.0 for text, MIT for code in `tools/` and `tests/`; see [`LICENSE`](LICENSE)).
