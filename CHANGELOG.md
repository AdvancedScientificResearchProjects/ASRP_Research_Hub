**English | [Русский](CHANGELOG.ru.md)**

[ASRP_Research_Hub](README.md) › **Changelog**

# Changelog

All notable changes to this repository. Format: [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [Unreleased]

### Added
- Three hand-written pages in both languages: `docs/families/idea-histories.md` (seven ideas: earliest text, claims, checks,
  present state), `docs/families/dream-synchronisation-dossier.md` and `docs/how-asrp-revised-its-conclusions.md`. The site
  map and the dream research page link to them.
- `knowledge/grounds.yaml`: what the sentences of the registry rest on, each link pinned to a commit and a text hash
  (ADR-0018 of ASRP_All_Memory). Invisible claim marks in the README templates; pins in `knowledge/claims.yaml`.

### Changed
- The asrp.science journal is shown as public: `journal/documents` now points to the public repository
  `ASRP_ASRP.science_Documents`, no longer to a private one.
- `knowledge/claims.yaml`: four relations corrected and two links removed after review; the claim that blinded LLM panels
  perform near chance is now shown as supported, no longer as contested.
- `knowledge/findings.yaml`: links to closed findings now stand in `knowledge/grounds.yaml` as `closed` with a random key.
- UAP Reverse Engineering: status "Planned, no results" replaced by "Descriptive results", in line with
  the summary of the study (one session, not a validation).
- Hyperbolic Field family: "blood-plasma coagulation" replaced by "photographed blood-plasma samples"; the study did not
  measure clotting parameters.
- Dream-synchronization summary: the fall in lucid dreams (62 to 48) is given as 23%, with the paper's printed 33% named as
  a mismatch; the authors' conclusion keeps their own caveats, limits are listed separately; the "share of dreamers" is
  corrected to the ratio the paper gives.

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
