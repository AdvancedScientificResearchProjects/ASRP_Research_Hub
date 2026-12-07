# ASRP Research Hub

**English | [Русская версия](README.ru.md)**

<div align="center">
<img src="docs/assets/visuals/hero-banner.en.svg" width="100%" alt="ASRP Research Hub: 14 studies, three streams, one registry">
</div>

<!-- asrp.memory:passport -->
> **Passport:** `asrp.research-hub` · status `active` · classification `INTERNAL` · mounted in [asrp.memory](https://github.com/AdvancedScientificResearchProjects/asrp.memory) at `sources/research-hub` · machine-readable: [`metadata.yaml`](./metadata.yaml)

**A registry hub that cross-references one body of ASRP scientific work across three parallel surfaces — a multi-stream research registry.**

---

<div align="center">

| Repository | Status |
|---|---|
| `asrp.research-hub` | ACTIVE |

**Organization:** Advanced Scientific Research Projects (ASRP)

[![ASRP](https://img.shields.io/badge/ASRP-Research-blue)](https://github.com/AdvancedScientificResearchProjects)
[![Language](https://img.shields.io/badge/Language-EN%20%7C%20RU-brightgreen)](README.ru.md)
[![Status](https://img.shields.io/badge/Status-Active-success)]()
[![Mode](https://img.shields.io/badge/Mode-Hub-informational)]()

**Part of the Advanced Scientific Research Projects (ASRP) ecosystem**

</div>

---

<div align="center">

[![💛 Support our work](https://img.shields.io/badge/💛%20Support%20our%20work-asrp.tech%2Fpatrons-FBBF24?style=for-the-badge)](https://asrp.tech/en/patrons)

> **If this work is valuable to you — support us.** 7 patron tiers from Principal Philanthropist to Individual Contributor.
>
> **Support:** <https://asrp.tech/en/patrons>
> **Investment inquiries:** _pending — URL added when available_

</div>

---

## Navigation

|   | Section | What is inside | Status |
|:-:|---|---|---|
| <img src="docs/assets/visuals/icons/overview.svg" width="28" alt=""> | **[Overview](#overview)** | What the hub is; the three streams; honest current state | Available |
| <img src="docs/assets/visuals/icons/studies.svg" width="28" alt=""> | **[Research registry — studies](#research-registry--studies)** | 14 study repos: 7 public, 7 private | Available |
| <img src="docs/assets/visuals/icons/publications.svg" width="28" alt=""> | **[Research registry — publications and reports](#research-registry--publications-and-reports)** | DOI-keyed seed of papers + standalone PDF reports | In progress |
| <img src="docs/assets/visuals/icons/families.svg" width="28" alt=""> | **[Study families](#study-families)** | Per-family sections linking each study | Available |
| <img src="docs/assets/visuals/icons/streams.svg" width="28" alt=""> | **[Streams (1 · 2 · 3)](#streams-1--2--3)** | Streams 1 & 3 active; Stream 2 planned | Mixed |
| <img src="docs/assets/visuals/icons/team.svg" width="28" alt=""> | **[Research team](#research-team)** | Program, science and technology leads | Available |
| <img src="docs/assets/visuals/icons/structure.svg" width="28" alt=""> | **[Structure](#structure)** | Folder tree, submodules, generated visuals | Available |
| <img src="docs/assets/visuals/icons/security.svg" width="28" alt=""> | **[Security](#security)** | 4-tier data classification; how to report a problem | Defined |
| <img src="docs/assets/visuals/icons/ecosystem.svg" width="28" alt=""> | **[ASRP ecosystem](#asrp-ecosystem)** | Related research repositories | Defined |
| <img src="docs/assets/visuals/icons/patent.svg" width="28" alt=""> | **[Patent connection](#patent-connection--patent-portfolio)** | Patent applications and the studies they rest on | Defined |
| <img src="docs/assets/visuals/icons/contact.svg" width="28" alt=""> | **[Contact information](#contact-information)** | Organization, website, e-mail | Available |
| <img src="docs/assets/visuals/icons/disclaimer.svg" width="28" alt=""> | **[Disclaimer](#disclaimer)** | What the hub is not; how to read ⚠ | Defined |

---

## Overview

This repository is a **registry hub**, not a content store. The same body of ASRP scientific work
lives on three parallel surfaces, and this hub cross-references them in one navigable place:

1. **Stream 1 — GitHub study repositories** (code and data), connected as git submodules under `studies/`.
2. **Stream 2 — ResearchGate profiles** — manual snapshot only; ResearchGate blocks automated requests (HTTP 403).
3. **Stream 3 — the self-published `asrp.science` journal** (DOI prefix `10.66082`; ASRP is its own Crossref publisher; peer review is not documented in its repository — `asrp.science-documents` README, line 9).

**Why a hub.** A flat single study cannot hold a topic this broad — the work spans field studies
(Hyperbolic Field family), dream research and its forecasting systems (GMS/GFS), respiratory clinical
work (Inspira-X), neurointegration (ASRP.drift), quantum-grade sensors (QTDSA), art & consciousness
(ASRP.art) and UAP reverse engineering. Each direction has (or will have) its **own repository**;
this hub is the **navigation index** that ties them together without duplicating their code.

This README is a **navigation hub**: the two registry tables (Studies, and Publications &
Reports) are the central entry points; each study links to its own repository for the full material.

**What is honest about the current state.** Of the 14 registered study repositories, **7 are public
and 7 are private (not yet published)** — the registry marks each one's real visibility, so a private
entry is never presented as available. **Stream 3 is connected** (`journal/documents` submodule,
2026-07-19) — the journal DB was confirmed genuinely thin (9 rows, 2 active/published/DOI-bearing) via
three independent cross-checks (direct DB export, the live site, and the public GraphQL API). Stream 2
remains **planned, not built**. The publications table is a verified seed, not a complete list.

---

## Research registry — studies

Stream 1 — the 14 GitHub study repositories, connected as git submodules under `studies/`.
**Visibility** is the real, current GitHub visibility of each repo (verified 2026-07-17). Entries
marked **Private — not yet published** cannot be opened by a public viewer; they are listed so the
scope of the program is visible, not to imply they are available. Heavy studies (`hyperbolic-blood-plasma`
~948 MB, `hyperbolic-saccharomyces` ~2.4 GB) are gitlink-only — their bytes are **not** cloned on `git clone`.

<img src="docs/assets/visuals/study-map.en.svg" width="100%" alt="Study map: 14 study repositories in 8 families, with visibility">

| # | Study | Stream 1 repo | Visibility | Status | Lead |
|---|---|---|---|---|---|
| 1 | Hyperbolic Field — Agricultural | [Hyperbolic_Field_Agricultural_Study](https://github.com/AdvancedScientificResearchProjects/Hyperbolic_Field_Agricultural_Study) | Public | Available | [`studies/hyperbolic-agricultural`](studies/hyperbolic-agricultural) |
| 2 | Hyperbolic Field — Blood Plasma | [Hyperbolic_Field_BloodPlasma_Study](https://github.com/AdvancedScientificResearchProjects/Hyperbolic_Field_BloodPlasma_Study) | Public (gitlink, 948 MB) | Available | [`studies/hyperbolic-blood-plasma`](studies/hyperbolic-blood-plasma) |
| 3 | Hyperbolic Field — *Saccharomyces cerevisiae* | [Hyperbolic_Field_SaccharomycesCerevisiae_Study](https://github.com/AdvancedScientificResearchProjects/Hyperbolic_Field_SaccharomycesCerevisiae_Study) | Public (gitlink, 2.4 GB) | Available | [`studies/hyperbolic-saccharomyces`](studies/hyperbolic-saccharomyces) |
| 4 | Hyperbolic Field — DAAT Crystal | [Hyperbolic_Field_DAAT_Crystal_Study](https://github.com/AdvancedScientificResearchProjects/Hyperbolic_Field_DAAT_Crystal_Study) | Public | Available | [`studies/hyperbolic-daat-crystal`](studies/hyperbolic-daat-crystal) |
| 5 | UAP Reverse Engineering | [UAP_Reverse_Engineering_Study](https://github.com/AdvancedScientificResearchProjects/UAP_Reverse_Engineering_Study) | Public | Available | [`studies/uap-reverse-engineering`](studies/uap-reverse-engineering) |
| 6 | Quantum-Grade Time Deviation Sensor Array (QTDSA) | [ASRP_Quantum-Grade_Time_Deviation_Sensor_Array-QTDSA](https://github.com/AdvancedScientificResearchProjects/ASRP_Quantum-Grade_Time_Deviation_Sensor_Array-QTDSA) | Public | Available | [`studies/qtdsa`](studies/qtdsa) |
| 7 | Axionetic Sensing Reactions Platform in Art (ASRP.art) | [Axionetic_Sensing_Reactions_Platform_in_Art](https://github.com/AdvancedScientificResearchProjects/Axionetic_Sensing_Reactions_Platform_in_Art) | Public | Available | [`studies/axionetic-art`](studies/axionetic-art) |
| 8 | Hyperbolic Field — Emitter Programs | [Hyperbolic_Field_Emitter_Programs](https://github.com/AdvancedScientificResearchProjects/Hyperbolic_Field_Emitter_Programs) | **Private — not yet published** | Planned | [`studies/hyperbolic-emitter-programs`](studies/hyperbolic-emitter-programs) |
| 9 | Hyperbolic Field — Platform (theoretical umbrella) | [Hyperbolic_Field_Platform_Study](https://github.com/AdvancedScientificResearchProjects/Hyperbolic_Field_Platform_Study) | **Private — not yet published** | Planned | [`studies/hyperbolic-platform`](studies/hyperbolic-platform) |
| 10 | Global Forecasting System (GFS) | [Global_Forecasting_System_Study](https://github.com/AdvancedScientificResearchProjects/Global_Forecasting_System_Study) | **Private — not yet published** | Planned | [`studies/global-forecasting-system`](studies/global-forecasting-system) |
| 11 | Global Mental System (GMS) | [Global_Mental_System_Study](https://github.com/AdvancedScientificResearchProjects/Global_Mental_System_Study) | **Private — not yet published** | Planned | [`studies/gms`](studies/gms) |
| 12 | Inspira-X (respiratory analysis) | [Inspira-X_Study](https://github.com/AdvancedScientificResearchProjects/Inspira-X_Study) | **Private — not yet published** | Planned | [`studies/inspira-x`](studies/inspira-x) |
| 13 | Banchenko Dream Research (foundation of GFS/GMS) | [Banchenko_Dream_Research_Study](https://github.com/AdvancedScientificResearchProjects/Banchenko_Dream_Research_Study) | **Private — not yet published** | Planned | [`studies/banchenko-dream-research`](studies/banchenko-dream-research) |
| 14 | ASRP.drift (neurointegration core) | [ASRP_Drift_Study](https://github.com/AdvancedScientificResearchProjects/ASRP_Drift_Study) | **Private — not yet published** | Planned | [`studies/asrp-drift`](studies/asrp-drift) |

7 public · 7 private (not yet published). Streams 2 (ResearchGate) and 3 (journal) reference these same works on the other surfaces.

---

## Research registry — publications and reports

The registry key is the **DOI (Crossref)**, not the ResearchGate ID — RG blocks automated
requests (HTTP 403), so RG IDs are kept **reference-only**. The table below is a **verified seed**
for a future complete list, not that complete list. `reports/` holds standalone PDFs for works that
have **no dedicated study repo** — the established exception to "the hub stores no PDF".

| # | Canonical work | DOI / journal | RG ID (ref.) | Date | Stream 1 · Report |
|---|---|---|---|---|---|
| 1 | Clinical Validation of Inspira-X | ASRP Science, `10.66082/asrp-2026-001` ⚠ | — | 2026 | ↔ `studies/inspira-x` (private) · Stream 3: [`journal/documents/documents/inspira-x`](journal/documents/documents/inspira-x) (private) |
| 2 | BCI Systems & Neural Interfaces — Technological Review | no DOI (Technical Report) | 396126506 | 2025-10 | [`studies/asrp-drift`](studies/asrp-drift) (private) · PDF: [`reports/bci-systems-and-neural-interfaces-review/`](reports/bci-systems-and-neural-interfaces-review/) |
| 3 | GMS/GFS architectural whitepaper | `10.33140/JIBF.03.01.03` · OSF `osf.io/yq5wt` ⚠ | 388438082 | 2025-01 | [`studies/global-forecasting-system`](studies/global-forecasting-system/) (private) + [`studies/gms`](studies/gms/) (private) · PDF: [`reports/gms-gfs-architectural-whitepaper/`](reports/gms-gfs-architectural-whitepaper/) |
| 4 | Grivtsova stress diagnostics | `10.58372/2835-6276.1206` · OSF `osf.io/trbq5` ⚠ | 394039715 | 2024-08 | PDF: [`reports/grivtsova-stress-diagnostics/`](reports/grivtsova-stress-diagnostics/) |
| 5 | Forecasting via Banchenko-Technology | `10.33425/2690-8077.1119` ⚠ | 381995064 | 2024-07 | [`studies/global-forecasting-system`](studies/global-forecasting-system/) (private) · PDF: [`reports/forecasting-banchenko-technology/`](reports/forecasting-banchenko-technology/) |
| 6 | Dream-synchronisation methodology | `10.33140/iimj.02.01.06` · OSF `osf.io/mgpxn` | 378492219 | 2024-01 | [`studies/banchenko-dream-research`](studies/banchenko-dream-research/) (private) · PDF: [`reports/banchenko-dream-synchronization/`](reports/banchenko-dream-synchronization/) |
| 7 | Banchenko-Market funding (blockchain/NFT) | `10.55186/2413046X_2023_8_8_414` ⚠ | 378492156 | 2023-08 | [`studies/banchenko-dream-research`](studies/banchenko-dream-research/) (private) · images: [`reports/banchenko-market-nft-funding/`](reports/banchenko-market-nft-funding/) (PDF not stored) |
| 8 | Lucid dreaming induction (Banchenko Algorithm) | `10.15761/JBN.1000134` | 370913525 | 2023-03 | [`studies/banchenko-dream-research`](studies/banchenko-dream-research/) (private) · PDF: [`reports/banchenko-lucid-dreaming-induction/`](reports/banchenko-lucid-dreaming-induction/) |
| 9 | Reincarnation as an Object of Interdisciplinary Research | ASRP Science, `10.66082/asrp-2026-002` ⚠ | — | 2026 | Stream 3: [`journal/documents/documents/reincarnation-interdisciplinary-research`](journal/documents/documents/reincarnation-interdisciplinary-research) (private) |
| 10 | Banchenko Business Model (NFT-funding) | OSF `osf.io/3k7tn` | — | 2024-06 | — |

> **⚠ Caveats (spec B2 — label, don't assert):** rows 1 and 9 are published via **ASRP's own
> Crossref imprint** (`10.66082`) — a founder-affiliated publisher, **not independent validation**;
> row 1's study repo is private. Rows 3, 5 and 7 describe **proposed/conceptual** systems (the GMS/GFS
> architecture, the BlackRock-attributed forecasting system, the NFT "Banchenko-Market") — they are as
> presented in the cited papers and are **not deployed or revenue-generating**. Row 4's clinical
> findings are as reported in the paper and were **not independently re-verified by ASRP**. RG IDs
> are unverified reference. Two further studies are pre-registered but not yet built: Hyperbolic Field
> Plants Study and Hyperbolic Field Fish Caviar Study (OSF pre-registration declared for 2026-04-22).

**DOI provenance note.** This repository has a documented history of misattributed DOIs in its
working notes; two corrections are recorded here for transparency. DOI `10.17605/OSF.IO/P9KHU` was
wrongly attached to the GMS/GFS paper — it is an OSF *project* DOI, not the paper (the real DOI is
`10.33140/JIBF.03.01.03`); DOI `10.33425/2690-8077.1119` belongs to the Forecasting paper, not to
Inspira-X.

**ResearchGate snapshot** (Wayback, 2026-07-07 — reference only):
Banchenko — 14 publications · 3859 reads · 10 citations; Kapustin — 12 publications · 3321 reads ·
6 citations; Grivtsova — 6 publications · 2297 reads.

---

## Study families

The studies group into thematic families. Each link opens the study's own repository for the full material; visibility is shown beside each.

### Hyperbolic Field family

Field studies of the "Hyperbolic Field" hypothesis across biological substrates — plant/seed growth, blood-plasma coagulation, yeast, crystal structure.

- [`studies/hyperbolic-agricultural`](studies/hyperbolic-agricultural) — Public
- [`studies/hyperbolic-blood-plasma`](studies/hyperbolic-blood-plasma) — Public, gitlink 948 MB
- [`studies/hyperbolic-saccharomyces`](studies/hyperbolic-saccharomyces) — Public, gitlink 2.4 GB
- [`studies/hyperbolic-daat-crystal`](studies/hyperbolic-daat-crystal) — Public
- [`studies/hyperbolic-emitter-programs`](studies/hyperbolic-emitter-programs) — **Private — not yet published**
- [`studies/hyperbolic-platform`](studies/hyperbolic-platform) — **Private — not yet published** (theoretical umbrella over the family)

### Dream research line (Banchenko)

Lucid-dream induction, mnemonic dream synchronisation, and the economics of transcendental-state markets — the empirical foundation beneath GFS/GMS.

- [`studies/banchenko-dream-research`](studies/banchenko-dream-research) — **Private — not yet published**
- Reports: [`banchenko-dream-synchronization`](reports/banchenko-dream-synchronization/), [`banchenko-lucid-dreaming-induction`](reports/banchenko-lucid-dreaming-induction/), [`banchenko-market-nft-funding`](reports/banchenko-market-nft-funding/), [`grivtsova-stress-diagnostics`](reports/grivtsova-stress-diagnostics/)

### GMS / GFS

Global Mental System and Global Forecasting System — a proposed architecture for "right-brain technologies" built on biological consciousness carriers, AI, quantum computing and blockchain (see the ⚠ caveat above: conceptual, not deployed).

- [`studies/global-forecasting-system`](studies/global-forecasting-system) — **Private — not yet published**
- [`studies/gms`](studies/gms) — **Private — not yet published**
- Report: [`gms-gfs-architectural-whitepaper`](reports/gms-gfs-architectural-whitepaper/)

### Inspira-X

Respiratory-analysis clinical work. ⚠ The "Clinical Validation" paper is published via ASRP's own imprint; the study repo is private.

- [`studies/inspira-x`](studies/inspira-x) — **Private — not yet published**

### ASRP.drift (neurointegration core)

Central neurointegration platform; the BCI/neural-interface technical review (report #1) is written around it.

- [`studies/asrp-drift`](studies/asrp-drift) — **Private — not yet published**
- Report: [`bci-systems-and-neural-interfaces-review`](reports/bci-systems-and-neural-interfaces-review/)

### Other public studies

- [`studies/uap-reverse-engineering`](studies/uap-reverse-engineering) — UAP reverse engineering — Public
- [`studies/qtdsa`](studies/qtdsa) — Quantum-Grade Time Deviation Sensor Array — Public
- [`studies/axionetic-art`](studies/axionetic-art) — ASRP.art, art & consciousness — Public
- [`reports/forecasting-banchenko-technology`](reports/forecasting-banchenko-technology/) — Forecasting via Banchenko-Technology (⚠ BlackRock attribution as in the paper, not independently verified)

### Planned, no repository yet

- Hyperbolic Field Plants Study — pre-registration on OSF declared for 2026-04-22
- Hyperbolic Field Fish Caviar Study — pre-registration on OSF declared for 2026-04-22

---

## Streams (1 · 2 · 3)

<img src="docs/assets/visuals/streams.en.svg" width="100%" alt="Three streams flowing into the registry hub">

| Stream | Surface | Status |
|---|---|---|
| **Stream 1** | GitHub study repositories (`studies/` submodules) | **Active** — 7 public, 7 private |
| **Stream 2** | ResearchGate profiles — manual snapshot, RG blocks bots (403) | **Planned — not built** |
| **Stream 3** | `asrp.science` journal (DOI prefix `10.66082`) | **Active — connected** (`journal/documents` submodule, 2 active DOI-bearing articles) |

Stream 3 is connected as of 2026-07-19: `journal/documents` is a submodule pointing at
`asrp.science-documents`. The journal DB was confirmed genuinely thin (9 rows, only 2
published/active/DOI-bearing) before building any extraction pipeline, then cross-checked twice more
(the live site, and the public GraphQL API at `asrp.science/public-graphql`) — all three sources
agree. Stream 2 remains **not yet built**; it is referenced in the publications registry via RG ID
only, and no `researchgate/` infrastructure exists in this repository yet.

---

## Research team

| Name | Role | Responsibilities |
|---|---|---|
| **Denis Banchenko** | Program Director, Author of Research Methodology & Technology | Project coordination, methodology design |
| **Ivan Savelyev** | Science Director & Editor-in-Chief of ASRP.science | Scientific methodology, peer review |
| **Mykhailo Kapustin** | CTO & Director of AI and IT Department | AI infrastructure, IT systems |

> Publication author lists (with patronymics) appear per paper in each `reports/<slug>/metadata.yaml`. They are public author bylines of record, not personal contact data.

---

## Structure

```
asrp.research-hub/
│
├── README.md                         # Hub entry point (English)
├── README.ru.md                      # Hub entry point (Russian)
├── AGENTS.md                         # Maintainer rules for any agent runtime (registry mechanics)
├── CLAUDE.md                         # Thin Claude Code bootstrap → AGENTS.md
├── CONTRIBUTING.md                   # How to propose a change
├── LICENSE                           # All rights reserved; third-party material keeps its own terms
├── SECURITY.md                       # How to report a problem; what never enters the repo
├── metadata.yaml                     # Machine-readable source of truth
├── .asrp/project.yaml                # ASRP ecosystem links (control plane, standard)
├── .gitmodules                       # Stream 1 & 3 submodule pointers
│
├── archive/                          # Byte-identical copies of files before a rewording pass
│
├── docs/assets/visuals/              # README visuals (EN/RU SVG), generated from metadata.yaml
├── tools/build_visuals.py            # Generator of the visuals; theme in tools/theme/asrp-dark.json
├── docs/knowledge/                   # Knowledge views (graph, contradictions, evidence map…), generated
├── tools/build_knowledge_views.py    # Generator of the knowledge views; visibility flag in .asrp/knowledge-views.yaml
│
├── journal/
│   └── documents/                    → asrp.science-documents (STREAM 3, PRIVATE; 2 active DOI-bearing articles)
│
├── studies/                          # STREAM 1 — 14 study repos as git submodules (gitlink pointers only)
│   ├── hyperbolic-agricultural/      → Hyperbolic_Field_Agricultural_Study            (PUBLIC)
│   ├── hyperbolic-blood-plasma/      → Hyperbolic_Field_BloodPlasma_Study             (PUBLIC, gitlink 948 MB, update=none)
│   ├── hyperbolic-saccharomyces/     → Hyperbolic_Field_SaccharomycesCerevisiae_Study (PUBLIC, gitlink 2.4 GB, update=none)
│   ├── hyperbolic-daat-crystal/      → Hyperbolic_Field_DAAT_Crystal_Study            (PUBLIC)
│   ├── uap-reverse-engineering/      → UAP_Reverse_Engineering_Study                  (PUBLIC)
│   ├── qtdsa/                        → ASRP_Quantum-Grade_Time_Deviation_Sensor_Array-QTDSA (PUBLIC)
│   ├── axionetic-art/                → Axionetic_Sensing_Reactions_Platform_in_Art    (PUBLIC)
│   ├── hyperbolic-emitter-programs/  → Hyperbolic_Field_Emitter_Programs              (PRIVATE — not yet published)
│   ├── hyperbolic-platform/          → Hyperbolic_Field_Platform_Study                (PRIVATE — not yet published)
│   ├── global-forecasting-system/    → Global_Forecasting_System_Study                (PRIVATE — not yet published)
│   ├── gms/                          → Global_Mental_System_Study                     (PRIVATE — not yet published)
│   ├── inspira-x/                    → Inspira-X_Study                                (PRIVATE — not yet published)
│   ├── banchenko-dream-research/     → Banchenko_Dream_Research_Study                 (PRIVATE — not yet published)
│   └── asrp-drift/                   → ASRP_Drift_Study                               (PRIVATE — not yet published)
│
└── reports/                          # Standalone PDFs for works with NO dedicated study repo
    ├── bci-systems-and-neural-interfaces-review/   (8.9 MB, technical report, no DOI)
    ├── gms-gfs-architectural-whitepaper/           (0.7 MB, PDF + 5 figures)
    ├── forecasting-banchenko-technology/           (2.7 MB, PDF + 3 figures)
    ├── banchenko-dream-synchronization/            (0.9 MB, PDF + 2 figures)
    ├── banchenko-market-nft-funding/               (figures only, PDF not stored)
    ├── banchenko-lucid-dreaming-induction/         (0.8 MB, PDF + 2 figures)
    └── grivtsova-stress-diagnostics/               (3.0 MB, PDF + 4 figures, CC BY 4.0 — see report README)
```

All 15 submodules (14 Stream-1 studies + 1 Stream-3 journal mirror) use relative URLs
`../<repo>.git`. The two heavy studies are registered gitlink-only (`git update-index --cacheinfo`,
with `update = none`) so their bytes are never fetched on `git clone` or `git submodule update`
without an explicit per-path `--init`.

---

## Security

How to report a problem and what never enters this repository: [`SECURITY.md`](SECURITY.md).

### Data classification

| Level | Access | Marking | Description |
|---|---|---|---|
| **PUBLIC** | Open | GREEN | General information |
| **RESEARCH** | Team only | YELLOW | Research data |
| **RESTRICTED** | Core team | RED | Sensitive analysis |
| **INTERNAL** | Director only | BLACK | Director-level review only |

> This hub is a PUBLIC projection; the full underlying data lives in the (private) study
> repositories. Reports containing a named individual's health/medical data are **not** published here
> without explicit owner sign-off and subject consent.

---

## ASRP ecosystem

<div align="center">

### Related research repositories

</div>

| Repository | Direction | Link |
|---|---|---|
| **Hyperbolic Field Agricultural Study** | Plant & seed growth | [View](https://github.com/AdvancedScientificResearchProjects/Hyperbolic_Field_Agricultural_Study) |
| **Hyperbolic Field Blood Plasma Study** | Blood plasma coagulation | [View](https://github.com/AdvancedScientificResearchProjects/Hyperbolic_Field_BloodPlasma_Study) |
| **UAP Reverse Engineering Study** | UAP / cybernetics | [View](https://github.com/AdvancedScientificResearchProjects/UAP_Reverse_Engineering_Study) |
| **ASRP.art** | Art & consciousness | [View](https://github.com/AdvancedScientificResearchProjects/Axionetic_Sensing_Reactions_Platform_in_Art) |

Machine-readable links to the ASRP control plane (agent hierarchy, model vault) and the repository standard: [`.asrp/project.yaml`](.asrp/project.yaml).

<div align="center">

### Patent connection · patent portfolio

</div>

| Patent | Application | Grounds study | Link |
|---|---|---|---|
| **ASRP.drift** | KZ 413554 | `studies/asrp-drift` | [View](https://github.com/denisbanchenko/Kazpatent_Advanced_Synchro_Resonance_Platform_For_Deep_Resonant_Patent) |
| **GFS** | KZ 2025/1096.1 | `studies/global-forecasting-system` | [View](https://github.com/denisbanchenko/Kazpatent_Global_Forecasting_System_Patent) |
| **ASRP.art** | KZ 2025/0592.1 + PCT | `studies/axionetic-art` | [View](https://github.com/denisbanchenko/Kazpatent_Axionetic_Sensing_Reactions_Platform_in_Art_Patent) |
| **Inspira-X** | KZ 2025/0914.1 | `studies/inspira-x` | [View](https://github.com/denisbanchenko/Kazpatent_Inspira-X_Respiratory_Analysis_Patent) |
| **Biophotonic Neurodiagnostic System** | KZ 2025/1097.1 | BCI / EEG diagnostics line | [View](https://github.com/denisbanchenko/Kazpatent_Biophotonic_Neurodiagnostic_System_Patent) |

> Application numbers with a `/.` suffix (e.g. `KZ 2025/1096.1`) are **provisional/pending**;
> for `KZ 413554` the grounding study says: "KZ 413554 is an application, not a granted patent; its examination status is **not confirmed**" (`studies/asrp-drift/README.md`; `studies/asrp-drift/metadata.yaml`, line 37, `exam_status: TO VERIFY`). Confirm current status in each linked Kazpatent repository. Studies not listed above are **not yet connected to a patent**.

---

> **Support:** if this work is valuable to you — https://asrp.tech/en/patrons

---

## Contact information

<div align="center">

### Corporate contact

</div>

| Field | Value |
|---|---|
| **Organization** | Advanced Scientific Research Projects LLP (ТОО «Перспективные Научно-Исследовательские Разработки») |
| **Country** | Republic of Kazakhstan |
| **Website** | [asrp.tech](https://asrp.tech) |
| **Email** | info@asrp.tech |

| Purpose | Contact |
|---|---|
| **General inquiries** | info@asrp.tech |
| **Research collaboration** | info@asrp.tech |
| **Security issues** | info@asrp.tech — see [`SECURITY.md`](SECURITY.md) |

---

<div align="center">

## Disclaimer

This repository is a **registry and navigation hub**, not a peer-reviewed publication in itself.
It indexes works that span the boundary of known science, experimental methodologies and non-standard
perception/consciousness studies. All findings in the linked works are preliminary and subject to
validation. Where a study or system is marked **private / not yet published** or **planned**, it is
not available; where a claim is marked ⚠ it is presented as in the cited source and is **not
independently verified or realised**.

---

**Version:** 1.1 (registry-hub structure; bilingual split into `README.md` / `README.ru.md`)
**Last updated:** December 2026
**Status:** The hub indexes 14 studies (7 public, 7 private), a verified publications seed, and the journal/documents Stream-3 mirror (2 active DOI-bearing articles); Stream 2 remains planned, not built.

---

**ASRP RESEARCH STANDARD v2.1**

</div>
