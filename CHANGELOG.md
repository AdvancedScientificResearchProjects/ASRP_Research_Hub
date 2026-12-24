**English | [Русский](CHANGELOG.ru.md)**

[ASRP_Research_Hub](README.md) › **Changelog**

# Changelog

All notable changes to this repository. Format: [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [Unreleased]

### Changed
- UAP Reverse Engineering: status "Planned, no results" replaced by "Descriptive results", in line with
  the summary of the study (one session, not a validation).

## [2026-12-19]

### Changed
- Repository renamed from `asrp.research-hub` to `ASRP_Research_Hub`.
- New structure: studies, families, publications, streams, data and agent guides under `docs/`;
  the registry (`metadata.yaml`) is the source of the generated pages.
- Navigation: section index with icons, breadcrumbs, phone-width figure twins.
- Restricted material moved to a closed module, `private/`, that a public clone does not fetch.
- Licensing: CC BY 4.0 for text, MIT for code in `tools/` and `tests/`, `NOTICE` for third-party
  material (replaces the proprietary notice).
- `SECURITY.md` and `CONTRIBUTING.md` split into English and Russian pages.

### Added
- GitHub Pages site generated from the registry.
- `CITATION.cff`, `llms.txt`, `CHANGELOG` pair.
