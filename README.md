# ASRP RESEARCH HUB

<!-- asrp.memory:passport -->
> **Passport / Паспорт:** `asrp.research-hub` · status `active` · classification `INTERNAL` · mounted in [asrp.memory](https://github.com/AdvancedScientificResearchProjects/asrp.memory) at `sources/research-hub` · machine-readable: [`metadata.yaml`](./metadata.yaml)
# НАУЧНЫЙ ХАБ ASRP

**A registry hub that cross-references one body of ASRP scientific work across three parallel surfaces — Multi-stream research registry**
**Хаб-реестр, сшивающий одну совокупность научных работ ASRP на трёх параллельных поверхностях — многопоточный реестр исследований**

---

<div align="center">

| Repository / Репозиторий | Status / Статус |
|--------------------------|----------------|
| `asrp.research-hub` | ACTIVE / АКТИВЕН |

**Organization / Организация:** Advanced Scientific Research Projects (ASRP)

[![ASRP](https://img.shields.io/badge/ASRP-Research-blue)](https://github.com/AdvancedScientificResearchProjects)
[![Language](https://img.shields.io/badge/Language-EN%2F%2FRU-brightgreen)]()
[![Status](https://img.shields.io/badge/Status-Active-success)]()
[![Mode](https://img.shields.io/badge/Mode-Hub-informational)]()

**Part of Advanced Scientific Research Projects (ASRP) Ecosystem / Часть Экосистемы Advanced Scientific Research Projects (ASRP)**

</div>

---

<div align="center">

[![💛 Support our work / Поддержать](https://img.shields.io/badge/💛%20Support%20our%20work-asrp.tech%2Fpatrons-FBBF24?style=for-the-badge)](https://asrp.tech/en/patrons)

> **EN:** **If this work is valuable to you — support us.** 7 patron tiers from Principal Philanthropist to Individual Contributor.
> **RU:** **Если эта работа вам полезна — поддержите нас.** 7 уровней меценатства — от Главного Филантропа до Индивидуального Вкладчика.
>
> **Support / Поддержать:** <https://asrp.tech/en/patrons>
> **Investment inquiries / Инвестиционные запросы:** _pending — provide URL when available / в ожидании — добавляется при предоставлении_

</div>

---

## TABLE OF CONTENTS / СОДЕРЖАНИЕ

1. [Overview / Обзор](#overview--обзор)
2. [Quick Navigation / Быстрая навигация](#quick-navigation--быстрая-навигация)
3. [Research Registry — Studies / Реестр исследований](#research-registry--studies--реестр-исследований)
4. [Research Registry — Publications & Reports / Реестр публикаций и отчётов](#research-registry--publications--reports--реестр-публикаций-и-отчётов)
5. [Study Families / Семейства исследований](#study-families--семейства-исследований)
6. [Streams / Потоки (1 · 2 · 3)](#streams--потоки--1--2--3)
7. [Team / Команда](#research-team--исследовательская-команда)
8. [Structure / Структура](#structure--структура)
9. [Security / Безопасность](#security--безопасность)
10. [ASRP Ecosystem / Экосистема ASRP](#asrp-ecosystem--экосистема-asrp)
11. [Contact / Контакты](#contact-information--контактная-информация)
12. [Disclaimer / Отказ от ответственности](#disclaimer--отказ-от-ответственности)

---

## OVERVIEW / ОБЗОР

### ENGLISH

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

The README below is a **navigation hub**: the two registry tables (Studies, and Publications &
Reports) are the central entry points; each study links to its own repository for the full material.

**What is honest about the current state.** Of the 14 registered study repositories, **7 are public
and 7 are private (not yet published)** — the registry marks each one's real visibility, so a private
entry is never presented as available. **Stream 3 is now connected** (`journal/documents` submodule,
2026-07-19) — the journal DB was confirmed genuinely thin (9 rows, 2 active/published/DOI-bearing) via
three independent cross-checks (direct DB export, the live site, and the public GraphQL API). Stream 2
remains **planned, not built**. The publications table is a verified seed, not a complete list.

### РУССКИЙ

Этот репозиторий — **хаб-реестр**, а не хранилище контента. Одна и та же совокупность научных работ
ASRP живёт на трёх параллельных поверхностях, и этот хаб сшивает их в единое навигируемое целое:

1. **Поток 1 — GitHub-исследования** (код и данные), подключены как git-субмодули в `studies/`.
2. **Поток 2 — профили ResearchGate** — только ручной снапшот; ResearchGate блокирует автоматические запросы (HTTP 403).
3. **Поток 3 — самоизданный журнал `asrp.science`** (DOI-префикс `10.66082`; ASRP — собственный Crossref-издатель; рецензирование в репозитории журнала не документировано — README `asrp.science-documents`, строка 9).

**Почему хаб.** Одно плоское исследование не удерживает столь широкую тему — работа охватывает
полевые исследования (семейство Hyperbolic Field), исследования сновидений и их системы
прогнозирования (GMS/GFS), клиническую респираторную работу (Inspira-X), нейроинтеграцию (ASRP.drift),
квантовые сенсоры (QTDSA), искусство и сознание (ASRP.art) и реверс-инжиниринг UAP. У каждого
направления есть (или будет) **свой репозиторий**; этот хаб — **навигационный индекс**, связывающий их
без дублирования кода.

README ниже — **навигационный хаб**: две таблицы реестра (Исследования и Публикации и отчёты) —
центральные точки входа; каждое исследование ссылается на свой репозиторий с полным материалом.

**Честно о текущем состоянии.** Из 14 зарегистрированных репозиториев-исследований **7 публичные и 7
приватные (ещё не опубликованы)** — реестр отмечает реальную видимость каждого, поэтому приватная
запись никогда не подаётся как доступная. **Поток 3 теперь подключён** (субмодуль `journal/documents`,
2026-07-19) — БД журнала подтверждена действительно тонкой (9 строк, 2 активные/опубликованные, с DOI),
сверено тремя независимыми способами (прямой экспорт БД, живой сайт, публичный GraphQL API). Поток 2
остаётся **запланированным, не построенным**. Таблица
публикаций — верифицированный сид, а не полный список.

---

## QUICK NAVIGATION / БЫСТРАЯ НАВИГАЦИЯ

| Section / Раздел | Description / Описание | Status / Статус |
|---|---|---|
| [Research Registry — Studies / Реестр исследований](#research-registry--studies--реестр-исследований) | 14 study repos: 7 public, 7 private / 14 репо-исследований: 7 публичных, 7 приватных | Available / Доступно |
| [Research Registry — Publications & Reports / Реестр публикаций и отчётов](#research-registry--publications--reports--реестр-публикаций-и-отчётов) | DOI-keyed seed of papers + standalone PDF reports / DOI-сид статей + отдельные PDF-отчёты | In progress / В работе |
| [Study Families / Семейства исследований](#study-families--семейства-исследований) | Per-family sections linking each study / Секции по семействам со ссылками | Available / Доступно |
| [Streams / Потоки](#streams--потоки--1--2--3) | Streams 1 & 3 active; Stream 2 planned / Потоки 1 и 3 активны; Поток 2 запланирован | Mixed / Смешанный |
| [Structure / Структура](#structure--структура) | Folder tree / Дерево папок | Available / Доступно |
| [Security / Безопасность](#security--безопасность) | 4-tier data classification / 4-уровневая классификация данных | Defined / Определено |
| [ASRP Ecosystem / Экосистема ASRP](#asrp-ecosystem--экосистема-asrp) | Related repos + patent portfolio / Связанные репо + патентный портфель | Defined / Определено |

---

## RESEARCH REGISTRY — STUDIES / РЕЕСТР ИССЛЕДОВАНИЙ

**EN:** Stream 1 — the 14 GitHub study repositories, connected as git submodules under `studies/`.
**Visibility** is the real, current GitHub visibility of each repo (verified 2026-07-17). Entries
marked **Private — not yet published** cannot be opened by a public viewer; they are listed so the
scope of the program is visible, not to imply they are available. Heavy studies (`hyperbolic-blood-plasma`
~948 MB, `hyperbolic-saccharomyces` ~2.4 GB) are gitlink-only — their bytes are **not** cloned on `git clone`.

**RU:** Поток 1 — 14 репозиториев-исследований GitHub, подключены как git-субмодули в `studies/`.
**Видимость** — реальная текущая видимость каждого репо на GitHub (проверено 2026-07-17). Записи с
отметкой **Приватное — ещё не опубликовано** недоступны публичному читателю; они перечислены, чтобы
был виден охват программы, а не чтобы подразумевать их доступность. Тяжёлые исследования
(`hyperbolic-blood-plasma` ~948 МБ, `hyperbolic-saccharomyces` ~2.4 ГБ) подключены gitlink-указателем —
их байты **не** клонируются при `git clone`.

| # | Study / Исследование | Stream 1 repo / Репо Потока 1 | Visibility / Видимость | Status / Статус | Lead / Главный файл |
|---|---|---|---|---|---|
| 1 | Hyperbolic Field — Agricultural / Сельскохозяйственное | [Hyperbolic_Field_Agricultural_Study](https://github.com/AdvancedScientificResearchProjects/Hyperbolic_Field_Agricultural_Study) | Public / Публичное | Available / Доступно | [`studies/hyperbolic-agricultural`](studies/hyperbolic-agricultural) |
| 2 | Hyperbolic Field — Blood Plasma / Плазма крови | [Hyperbolic_Field_BloodPlasma_Study](https://github.com/AdvancedScientificResearchProjects/Hyperbolic_Field_BloodPlasma_Study) | Public (gitlink, 948 MB) / Публичное | Available / Доступно | [`studies/hyperbolic-blood-plasma`](studies/hyperbolic-blood-plasma) |
| 3 | Hyperbolic Field — *Saccharomyces cerevisiae* / Дрожжи | [Hyperbolic_Field_SaccharomycesCerevisiae_Study](https://github.com/AdvancedScientificResearchProjects/Hyperbolic_Field_SaccharomycesCerevisiae_Study) | Public (gitlink, 2.4 GB) / Публичное | Available / Доступно | [`studies/hyperbolic-saccharomyces`](studies/hyperbolic-saccharomyces) |
| 4 | Hyperbolic Field — DAAT Crystal / Кристалл DAAT | [Hyperbolic_Field_DAAT_Crystal_Study](https://github.com/AdvancedScientificResearchProjects/Hyperbolic_Field_DAAT_Crystal_Study) | Public / Публичное | Available / Доступно | [`studies/hyperbolic-daat-crystal`](studies/hyperbolic-daat-crystal) |
| 5 | UAP Reverse Engineering / Реверс-инжиниринг UAP | [UAP_Reverse_Engineering_Study](https://github.com/AdvancedScientificResearchProjects/UAP_Reverse_Engineering_Study) | Public / Публичное | Available / Доступно | [`studies/uap-reverse-engineering`](studies/uap-reverse-engineering) |
| 6 | Quantum-Grade Time Deviation Sensor Array (QTDSA) / Квантовый массив сенсоров | [ASRP_Quantum-Grade_Time_Deviation_Sensor_Array-QTDSA](https://github.com/AdvancedScientificResearchProjects/ASRP_Quantum-Grade_Time_Deviation_Sensor_Array-QTDSA) | Public / Публичное | Available / Доступно | [`studies/qtdsa`](studies/qtdsa) |
| 7 | Axionetic Sensing Reactions Platform in Art (ASRP.art) / Искусство и сознание | [Axionetic_Sensing_Reactions_Platform_in_Art](https://github.com/AdvancedScientificResearchProjects/Axionetic_Sensing_Reactions_Platform_in_Art) | Public / Публичное | Available / Доступно | [`studies/axionetic-art`](studies/axionetic-art) |
| 8 | Hyperbolic Field — Emitter Programs / Программы эмиттера | [Hyperbolic_Field_Emitter_Programs](https://github.com/AdvancedScientificResearchProjects/Hyperbolic_Field_Emitter_Programs) | **Private — not yet published / Приватное — ещё не опубликовано** | Planned / Запланирован | [`studies/hyperbolic-emitter-programs`](studies/hyperbolic-emitter-programs) |
| 9 | Hyperbolic Field — Platform (theoretical umbrella) / Платформа-зонтик | [Hyperbolic_Field_Platform_Study](https://github.com/AdvancedScientificResearchProjects/Hyperbolic_Field_Platform_Study) | **Private — not yet published / Приватное — ещё не опубликовано** | Planned / Запланирован | [`studies/hyperbolic-platform`](studies/hyperbolic-platform) |
| 10 | Global Forecasting System (GFS) / Глобальная система прогнозирования | [Global_Forecasting_System_Study](https://github.com/AdvancedScientificResearchProjects/Global_Forecasting_System_Study) | **Private — not yet published / Приватное — ещё не опубликовано** | Planned / Запланирован | [`studies/global-forecasting-system`](studies/global-forecasting-system) |
| 11 | Global Mental System (GMS) / Глобальная ментальная система | [Global_Mental_System_Study](https://github.com/AdvancedScientificResearchProjects/Global_Mental_System_Study) | **Private — not yet published / Приватное — ещё не опубликовано** | Planned / Запланирован | [`studies/gms`](studies/gms) |
| 12 | Inspira-X (respiratory analysis) / Респираторный анализ | [Inspira-X_Study](https://github.com/AdvancedScientificResearchProjects/Inspira-X_Study) | **Private — not yet published / Приватное — ещё не опубликовано** | Planned / Запланирован | [`studies/inspira-x`](studies/inspira-x) |
| 13 | Banchenko Dream Research (foundation of GFS/GMS) / Исследование сновидений | [Banchenko_Dream_Research_Study](https://github.com/AdvancedScientificResearchProjects/Banchenko_Dream_Research_Study) | **Private — not yet published / Приватное — ещё не опубликовано** | Planned / Запланирован | [`studies/banchenko-dream-research`](studies/banchenko-dream-research) |
| 14 | ASRP.drift (neurointegration core) / Ядро нейроинтеграции | [ASRP_Drift_Study](https://github.com/AdvancedScientificResearchProjects/ASRP_Drift_Study) | **Private — not yet published / Приватное — ещё не опубликовано** | Planned / Запланирован | [`studies/asrp-drift`](studies/asrp-drift) |

**EN:** 7 public · 7 private (not yet published). Streams 2 (ResearchGate) and 3 (journal) reference these same works on the other surfaces.
**RU:** 7 публичных · 7 приватных (ещё не опубликованы). Потоки 2 (ResearchGate) и 3 (журнал) ссылаются на те же работы на других поверхностях.

---

## RESEARCH REGISTRY — PUBLICATIONS & REPORTS / РЕЕСТР ПУБЛИКАЦИЙ И ОТЧЁТОВ

**EN:** The registry key is the **DOI (Crossref)**, not the ResearchGate ID — RG blocks automated
requests (HTTP 403), so RG IDs are kept **reference-only**. The table below is a **verified seed**
for a future complete list, not that complete list. `reports/` holds standalone PDFs for works that
have **no dedicated study repo** — the established exception to "the hub stores no PDF".

**RU:** Ключ реестра — **DOI (Crossref)**, а не ResearchGate ID — RG блокирует автоматические запросы
(HTTP 403), поэтому RG ID хранятся **только справочно**. Таблица ниже — **верифицированный сид** для
будущего полного списка, а не сам полный список. В `reports/` лежат отдельные PDF для работ, у которых
**нет профильного репозитория** — установленное исключение из правила «хаб не хранит PDF».

| # | Canonical work / Каноническая работа | DOI / журнал | RG ID (ref.) | Date / Дата | Stream 1 / Поток 1 · Report / Отчёт |
|---|---|---|---|---|---|
| 1 | Clinical Validation of Inspira-X / Клиническая валидация Inspira-X | ASRP Science, `10.66082/asrp-2026-001` ⚠ | — | 2026 | ↔ `studies/inspira-x` (private) · Stream 3: [`journal/documents/inspira-x`](journal/documents/inspira-x) (private) |
| 2 | BCI Systems & Neural Interfaces — Technological Review / Обзор BCI и нейроинтерфейсов | без DOI (Technical Report) / no DOI | 396126506 | 2025-10 | [`studies/asrp-drift`](studies/asrp-drift) (private) · PDF: [`reports/bci-systems-and-neural-interfaces-review/`](reports/bci-systems-and-neural-interfaces-review/) |
| 3 | GMS/GFS architectural whitepaper / Архитектурный_whitepaper GMS/GFS | `10.33140/JIBF.03.01.03` · OSF `osf.io/yq5wt` ⚠ | 388438082 | 2025-01 | [`studies/global-forecasting-system`](studies/global-forecasting-system/) (private) + [`studies/gms`](studies/gms/) (private) · PDF: [`reports/gms-gfs-architectural-whitepaper/`](reports/gms-gfs-architectural-whitepaper/) |
| 4 | Grivtsova stress diagnostics / Диагностика стресса по методу Гривцовой | `10.58372/2835-6276.1206` · OSF `osf.io/trbq5` ⚠ | 394039715 | 2024-08 | PDF: [`reports/grivtsova-stress-diagnostics/`](reports/grivtsova-stress-diagnostics/) |
| 5 | Forecasting via Banchenko-Technology / Прогнозирование по «Banchenko-Technology» | `10.33425/2690-8077.1119` ⚠ | 381995064 | 2024-07 | [`studies/global-forecasting-system`](studies/global-forecasting-system/) (private) · PDF: [`reports/forecasting-banchenko-technology/`](reports/forecasting-banchenko-technology/) |
| 6 | Dream-synchronisation methodology / Методология синхронизации сновидений | `10.33140/iimj.02.01.06` · OSF `osf.io/mgpxn` | 378492219 | 2024-01 | [`studies/banchenko-dream-research`](studies/banchenko-dream-research/) (private) · PDF: [`reports/banchenko-dream-synchronization/`](reports/banchenko-dream-synchronization/) |
| 7 | Banchenko-Market funding (blockchain/NFT) / Финансирование через NFT | `10.55186/2413046X_2023_8_8_414` ⚠ | 378492156 | 2023-08 | [`studies/banchenko-dream-research`](studies/banchenko-dream-research/) (private) · images: [`reports/banchenko-market-nft-funding/`](reports/banchenko-market-nft-funding/) (PDF not stored) |
| 8 | Lucid dreaming induction (Banchenko Algorithm) / Индукция осознанных сновидений | `10.15761/JBN.1000134` | 370913525 | 2023-03 | [`studies/banchenko-dream-research`](studies/banchenko-dream-research/) (private) · PDF: [`reports/banchenko-lucid-dreaming-induction/`](reports/banchenko-lucid-dreaming-induction/) |
| 9 | Reincarnation as an Object of Interdisciplinary Research / Реинкарнация | ASRP Science, `10.66082/asrp-2026-002` ⚠ | — | 2026 | Stream 3: [`journal/documents/reincarnation-interdisciplinary-research`](journal/documents/reincarnation-interdisciplinary-research) (private) |
| 10 | Banchenko Business Model (NFT-funding) / Бизнес-модель (NFT) | OSF `osf.io/3k7tn` | — | 2024-06 | — |

> **⚠ Caveats / Оговорки (spec B2 — label, don't assert):**
> **EN:** Rows marked ⚠ are flagged: rows 1, 8 are published via **ASRP's own Crossref imprint** (`10.66082`) — a founder-affiliated publisher, **not independent validation**; row 1's study repo is private. Rows 3, 4, 6 describe **proposed/conceptual** systems (GMS/GFS architecture, the BlackRock-attributed forecasting system, the NFT "Banchenko-Market") — they are as presented in the cited papers and are **not deployed or revenue-generating**. RG IDs are unverified reference. Two further studies are pre-registered but not yet built: Hyperbolic Field Plants Study and Hyperbolic Field Fish Caviar Study (OSF pre-registration declared for 2026-04-22).
> **RU:** Строки с ⚠ помечены: строки 1, 8 изданы через **собственный Crossref-импринт ASRP** (`10.66082`) — affiliated-издатель основателя, **не независимая валидация**; репо исследования строки 1 приватное. Строки 3, 4, 6 описывают **предлагаемые/концептуальные** системы (архитектура GMS/GFS, приписываемая BlackRock система прогнозирования, NFT-«Banchenko-Market») — они приведены в том виде, как в цитируемых статьях, и **не развёрнуты и не приносят дохода**. RG ID — непроверенная справка. Два исследования предварительно зарегистрированы, но ещё не построены: Hyperbolic Field Plants Study и Hyperbolic Field Fish Caviar Study (пререгистрация на OSF заявлена на 2026-04-22).

**DOI provenance note / О происхождении DOI.** This repository has a documented history of
misattributed DOIs in its working notes; two corrections are recorded here for transparency.
**EN/RU:** DOI `10.17605/OSF.IO/P9KHU` was wrongly attached to the GMS/GFS paper — it is an OSF
*project* DOI, not the paper (the real DOI is `10.33140/JIBF.03.01.03`); DOI `10.33425/2690-8077.1119`
belongs to the Forecasting paper, not to Inspira-X. / DOI `10.17605/OSF.IO/P9KHU` ошибочно
приписывался статье GMS/GFS — это OSF-*проект*-DOI, а не статья (реальный DOI —
`10.33140/JIBF.03.01.03`); DOI `10.33425/2690-8077.1119` принадлежит Forecasting-статье, а не Inspira-X.

**ResearchGate snapshot / Снапшот ResearchGate** (Wayback, 2026-07-07 — reference only / справочно):
Banchenko — 14 публ. · 3859 reads · 10 цит.; Kapustin — 12 публ. · 3321 reads · 6 цит.;
Grivtsova — 6 публ. · 2297 reads.

---

## STUDY FAMILIES / СЕМЕЙСТВА ИССЛЕДОВАНИЙ

**EN:** The studies group into thematic families. Each link opens the study's own repository for the full material; visibility is shown beside each.
**RU:** Исследования объединяются в тематические семейства. Каждая ссылка открывает репозиторий самого исследования с полным материалом; видимость указана рядом.

### Hyperbolic Field family / Семейство Hyperbolic Field
**EN:** Field studies of the "Hyperbolic Field" hypothesis across biological substrates — plant/seed growth, blood-plasma coagulation, yeast, crystal structure.
**RU:** Полевые исследования гипотезы «Hyperbolic Field» на биологических субстратах — рост растений/семян, свёртываемость плазмы крови, дрожжи, структура кристалла.
- [`studies/hyperbolic-agricultural`](studies/hyperbolic-agricultural) — Public / Публичное
- [`studies/hyperbolic-blood-plasma`](studies/hyperbolic-blood-plasma) — Public, gitlink 948 MB / Публичное
- [`studies/hyperbolic-saccharomyces`](studies/hyperbolic-saccharomyces) — Public, gitlink 2.4 GB / Публичное
- [`studies/hyperbolic-daat-crystal`](studies/hyperbolic-daat-crystal) — Public / Публичное
- [`studies/hyperbolic-emitter-programs`](studies/hyperbolic-emitter-programs) — **Private — not yet published / Приватное**
- [`studies/hyperbolic-platform`](studies/hyperbolic-platform) — **Private — not yet published / Приватное** (theoretical umbrella over the family / теоретический зонтик над семейством)

### Dream research line (Banchenko) / Линия исследований сновидений (Банченко)
**EN:** Lucid-dream induction, mnemonic dream synchronisation, and the economics of transcendental-state markets — the empirical foundation beneath GFS/GMS.
**RU:** Индукция осознанных сновидений, мнемоническая синхронизация сновидений и экономика рынков трансцендентальных состояний — эмпирический фундамент под GFS/GMS.
- [`studies/banchenko-dream-research`](studies/banchenko-dream-research) — **Private — not yet published / Приватное**
- Reports: [`banchenko-dream-synchronization`](reports/banchenko-dream-synchronization/), [`banchenko-lucid-dreaming-induction`](reports/banchenko-lucid-dreaming-induction/), [`banchenko-market-nft-funding`](reports/banchenko-market-nft-funding/), [`grivtsova-stress-diagnostics`](reports/grivtsova-stress-diagnostics/)

### GMS / GFS / GMS / ГСП
**EN:** Global Mental System and Global Forecasting System — a proposed architecture for "right-brain technologies" built on biological consciousness carriers, AI, quantum computing and blockchain (see the ⚠ caveat above: conceptual, not deployed).
**RU:** Глобальная ментальная система и Глобальная система прогнозирования — предлагаемая архитектура «правополушарных технологий» на биологических носителях сознания, ИИ, квантовых вычислениях и блокчейне (см. оговорку ⚠ выше: концептуально, не развёрнуто).
- [`studies/global-forecasting-system`](studies/global-forecasting-system) — **Private — not yet published / Приватное**
- [`studies/gms`](studies/gms) — **Private — not yet published / Приватное**
- Report: [`gms-gfs-architectural-whitepaper`](reports/gms-gfs-architectural-whitepaper/)

### Inspira-X / Inspira-X
**EN:** Respiratory-analysis clinical work. ⚠ The "Clinical Validation" paper is published via ASRP's own imprint; the study repo is private.
**RU:** Клиническая работа по анализу дыхания. ⚠ Статья «Clinical Validation» издана через собственный импринт ASRP; репо исследования приватное.
- [`studies/inspira-x`](studies/inspira-x) — **Private — not yet published / Приватное**

### ASRP.drift (neurointegration core) / ASRP.drift (ядро нейроинтеграции)
**EN:** Central neurointegration platform; the BCI/neural-interface technical review (report #1) is written around it.
**RU:** Центральная платформа нейроинтеграции; технический обзор BCI/нейроинтерфейсов (отчёт №1) написан вокруг неё.
- [`studies/asrp-drift`](studies/asrp-drift) — **Private — not yet published / Приватное**
- Report: [`bci-systems-and-neural-interfaces-review`](reports/bci-systems-and-neural-interfaces-review/)

### Other public studies / Другие публичные исследования
- [`studies/uap-reverse-engineering`](studies/uap-reverse-engineering) — UAP reverse engineering / Реверс-инжиниринг UAP — Public / Публичное
- [`studies/qtdsa`](studies/qtdsa) — Quantum-Grade Time Deviation Sensor Array / Квантовый массив сенсоров — Public / Публичное
- [`studies/axionetic-art`](studies/axionetic-art) — ASRP.art, art & consciousness / Искусство и сознание — Public / Публичное
- [`reports/forecasting-banchenko-technology`](reports/forecasting-banchenko-technology/) — Forecasting via Banchenko-Technology (⚠ BlackRock attribution as in the paper, not independently verified) / Прогнозирование по Banchenko-Technology

### Planned, no repository yet / Запланировано, репозитория пока нет
- Hyperbolic Field Plants Study / Исследование растений — pre-registration on OSF declared for 2026-04-22
- Hyperbolic Field Fish Caviar Study / Исользование рыбьей икры — pre-registration on OSF declared for 2026-04-22

---

## STREAMS / ПОТОКИ (1 · 2 · 3)

| Stream / Поток | Surface / Поверхность | Status / Статус |
|---|---|---|
| **Stream 1 / Поток 1** | GitHub study repositories (`studies/` submodules) / GitHub-исследования (субмодули `studies/`) | **Active / Активен** — 7 public, 7 private |
| **Stream 2 / Поток 2** | ResearchGate profiles — manual snapshot, RG blocks bots (403) / Профили ResearchGate — ручной снапшот, RG блокирует ботов (403) | **Planned — not built / Запланирован — не построен** |
| **Stream 3 / Поток 3** | `asrp.science` journal (DOI prefix `10.66082`) / Журнал `asrp.science` | **Active — connected / Активен — подключён** (`journal/documents` submodule, 2 active DOI-bearing articles / субмодуль `journal/documents`, 2 активные статьи с DOI) |

**EN:** Stream 3 is connected as of 2026-07-19: `journal/documents` is a submodule pointing at
`asrp.science-documents`. The journal DB was confirmed genuinely thin (9 rows, only 2
published/active/DOI-bearing) before building any extraction pipeline, then cross-checked twice more
(the live site, and the public GraphQL API at `asrp.science/public-graphql`) — all three sources
agree. Stream 2 remains **not-yet-built**; it is referenced in the publications registry via RG ID
only, and no `researchgate/` infrastructure exists in this repository yet.
**RU:** Поток 3 подключён по состоянию на 2026-07-19: `journal/documents` — субмодуль на
`asrp.science-documents`. БД журнала подтверждена действительно тонкой (9 строк, только 2
опубликованные/активные, с DOI) ещё до построения пайплайна извлечения, затем дважды дополнительно
сверена (живой сайт и публичный GraphQL API `asrp.science/public-graphql`) — все три источника
сходятся. Поток 2 остаётся **ещё не построенным**; он referenced в реестре публикаций только через
RG ID, инфраструктуры `researchgate/` в этом репозитории пока нет.

---

## RESEARCH TEAM / ИССЛЕДОВАТЕЛЬСКАЯ КОМАНДА

| Name / ФИО | Role / Роль | Responsibilities / Обязанности |
|-----------|------------|-------------------------------|
| **Banchenko Denis / Банченко Денис** | Program Director, Author of Research Methodology & Technology / Директор программы, автор методологии и технологии исследования | Project coordination, methodology design / Координация проекта, дизайн методологии |
| **Savelyev Ivan / Савельев Иван** | Science Director & Editor-in-Chief of ASRP.science / Директор по науке и главный редактор журнала ASRP.science | Scientific methodology, peer review / Научная методология, рецензирование |
| **Kapustin Mykhailo / Капустин Михайло** | CTO & Director of AI and IT Department / Технический директор и директор департамента ИИ и ИТ | AI infrastructure, IT systems / Инфраструктура ИИ, ИТ-системы |

> **EN:** Publication author lists (with patronymics) appear per-paper in each `reports/<slug>/metadata.yaml`. They are public author bylines of record, not personal contact data.
> **RU:** Списки авторов публикаций (с отчествами) приведены по каждой статье в `reports/<slug>/metadata.yaml`. Это публичные авторские подписи, а не персональные контактные данные.

---

## STRUCTURE / СТРУКТУРА

```
asrp.research-hub/
│
├── README.md                         # Hub entry point / Точка входа в хаб
├── CLAUDE.md                         # Maintainer guidance (registry mechanics) / Руководство для мейнтейнеров
├── metadata.yaml                     # Machine-readable source of truth / Машиночитаемый источник истины
├── .gitmodules                       # Stream 1 & 3 submodule pointers / Указатели субмодулей Потоков 1 и 3
│
├── journal/
│   └── documents/                    → asrp.science-documents (STREAM 3 / ПОТОК 3, PRIVATE; 2 active DOI-bearing articles)
│
├── studies/                          # STREAM 1 / ПОТОК 1 — 14 study repos as git submodules (gitlink pointers only)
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
└── reports/                          # Standalone PDFs for works with NO dedicated study repo / Отдельные PDF
    ├── bci-systems-and-neural-interfaces-review/   (8.9 MB, technical report, no DOI)
    ├── gms-gfs-architectural-whitepaper/           (0.7 MB, PDF + 5 figures)
    ├── forecasting-banchenko-technology/           (2.7 MB, PDF + 3 figures)
    ├── banchenko-dream-synchronization/            (0.9 MB, PDF + 2 figures)
    ├── banchenko-market-nft-funding/               (figures only, PDF not stored)
    ├── banchenko-lucid-dreaming-induction/         (0.8 MB, PDF + 2 figures)
    └── grivtsova-stress-diagnostics/               (3.0 MB, PDF + 4 figures, CC BY 4.0 — see report README)
```

**EN:** All 15 submodules (14 Stream-1 studies + 1 Stream-3 journal mirror) use relative URLs
`../<repo>.git`. The two heavy studies are registered gitlink-only (`git update-index --cacheinfo`,
with `update = none`) so their bytes are never fetched on `git clone` or `git submodule update`
without an explicit per-path `--init`.
**RU:** Все 15 субмодулей (14 исследований Потока 1 + 1 зеркало журнала Потока 3) используют
относительные URL `../<repo>.git`. Два тяжёлых исследования
зарегистрированы gitlink-указателем (`git update-index --cacheinfo`, с `update = none`), поэтому их
байты не скачиваются ни при `git clone`, ни при `git submodule update` без явного `--init` конкретного пути.

---

## SECURITY / БЕЗОПАСНОСТЬ

### Data Classification / Классификация данных

| Level / Уровень | Access / Доступ | Marking / Маркировка | Description / Описание |
|----------------|-----------------|---------------------|----------------------|
| **PUBLIC / ПУБЛИЧНЫЙ** | Open / Открытый | GREEN / ЗЕЛЁНЫЙ | General information / Общая информация |
| **RESEARCH / ИССЛЕДОВАТЕЛЬСКИЙ** | Team Only / Только команда | YELLOW / ЖЁЛТЫЙ | Research data / Исследовательские данные |
| **RESTRICTED / ОГРАНИЧЕННЫЙ** | Core Team / Основная команда | RED / КРАСНЫЙ | Sensitive analysis / Конфиденциальный анализ |
| **INTERNAL / ВНУТРЕННИЙ** | Director Only / Только директор | BLACK / ЧЁРНЫЙ | Director-level review only / Только обзор уровня директора |

> **EN:** This hub is a PUBLIC projection; the full underlying data lives in the (private) study
repositories. Reports containing a named individual's health/medical data are **not** published here
without explicit owner sign-off and subject consent.
> **RU:** Этот хаб — ПУБЛИЧНАЯ проекция; полные исходные данные находятся в (приватных)
репозиториях-исследованиях. Отчёты, содержащие медицинские/физиологические данные конкретного
человека, **не** публикуются здесь без явного согласия владельца и согласия субъекта.

---

## ASRP ECOSYSTEM / ЭКОСИСТЕМА ASRP

<div align="center">

### Related Research Repositories / Связанные исследовательские репозитории

</div>

| Repository / Репозиторий | Direction / Направление | Link / Ссылка |
|-------------------------|------------------------|---------------|
| **Hyperbolic Field Agricultural Study / Сельскохозяйственное исследование** | Plant & seed growth / Рост растений и семян | [View / Просмотр](https://github.com/AdvancedScientificResearchProjects/Hyperbolic_Field_Agricultural_Study) |
| **Hyperbolic Field Blood Plasma Study / Исследование плазмы крови** | Blood plasma coagulation / Свёртываемость плазмы | [View / Просмотр](https://github.com/AdvancedScientificResearchProjects/Hyperbolic_Field_BloodPlasma_Study) |
| **UAP Reverse Engineering Study / Реверс-инжиниринг UAP** | UAP / cybernetics / UAP / кибернетика | [View / Просмотр](https://github.com/AdvancedScientificResearchProjects/UAP_Reverse_Engineering_Study) |
| **ASRP.art** | Art & consciousness / Искусство и сознание | [View / Просмотр](https://github.com/AdvancedScientificResearchProjects/Axionetic_Sensing_Reactions_Platform_in_Art) |

<div align="center">

### Patent Connection / Патентная связь · Patent Portfolio / Патентный портфель

</div>

| Patent / Патент | Application / Заявка | Grounds study / Исследование-основание | Link / Ссылка |
|----------------|---------------------|------------------------|---------------|
| **ASRP.drift / ПНИР.дрифт** | KZ 413554 | `studies/asrp-drift` | [View / Просмотр](https://github.com/denisbanchenko/Kazpatent_Advanced_Synchro_Resonance_Platform_For_Deep_Resonant_Patent) |
| **GFS / ГСП** | KZ 2025/1096.1 | `studies/global-forecasting-system` | [View / Просмотр](https://github.com/denisbanchenko/Kazpatent_Global_Forecasting_System_Patent) |
| **ASRP.art / ПНИР.искусство** | KZ 2025/0592.1 + PCT | `studies/axionetic-art` | [View / Просмотр](https://github.com/denisbanchenko/Kazpatent_Axionetic_Sensing_Reactions_Platform_in_Art_Patent) |
| **Inspira-X** | KZ 2025/0914.1 | `studies/inspira-x` | [View / Просмотр](https://github.com/denisbanchenko/Kazpatent_Inspira-X_Respiratory_Analysis_Patent) |
| **Biophotonic Neurodiagnostic System / Биофотонная нейродиагностическая система** | KZ 2025/1097.1 | BCI / EEG diagnostics line / Линия BCI / ЭЭГ-диагностики | [View / Просмотр](https://github.com/denisbanchenko/Kazpatent_Biophotonic_Neurodiagnostic_System_Patent) |

> **EN:** Application numbers with a `/.` suffix (e.g. `KZ 2025/1096.1`) are **provisional/pending**;
for `KZ 413554` the grounding study says: "KZ 413554 is an application, not a granted patent; its examination status is **not confirmed**" (`studies/asrp-drift/README.md`; `studies/asrp-drift/metadata.yaml`, line 37, `exam_status: TO VERIFY`). Confirm current status in each linked Kazpatent repository. Studies not listed above are **not yet connected to a patent**.
> **RU:** Номера заявок с суффиксом `/.` (напр. `KZ 2025/1096.1`) — **предварительные/на рассмотрении**;
про `KZ 413554` исследование-основание пишет: «KZ 413554 is an application, not a granted patent; its examination status is **not confirmed**» — это заявка, а не выданный патент, статус экспертизы не подтверждён (`studies/asrp-drift/README.md`; `studies/asrp-drift/metadata.yaml`, строка 37, `exam_status: TO VERIFY`). Текущий статус уточняйте в соответствующем репозитории Kazpatent. Исследования, не перечисленные выше, **пока не связаны с патентом**.

---

> **Support / Поддержать:** if this work is valuable to you — https://asrp.tech/en/patrons

---

## CONTACT INFORMATION / КОНТАКТНАЯ ИНФОРМАЦИЯ

<div align="center">

### Corporate Contact / Корпоративные контакты

</div>

| Field / Поле | Value / Значение |
|--------------|------------------|
| **Organization / Организация** | ТОО "Перспективные Научно-Исследовательские Разработки" / Advanced Scientific Research Projects LLP |
| **Country / Страна** | Republic of Kazakhstan / Республика Казахстан |
| **Website / Веб-сайт** | [asrp.tech](https://asrp.tech) |
| **Email / Эл. почта** | info@asrp.tech |

| Purpose / Цель | Contact / Контакт |
|---------------|------------------|
| **General Inquiries / Общие вопросы** | info@asrp.tech |
| **Research Collaboration / Научное сотрудничество** | info@asrp.tech |
| **Security Issues / Безопасность** | info@asrp.tech |

---

<div align="center">

## DISCLAIMER / ОТКАЗ ОТ ОТВЕТСТВЕННОСТИ

### ENGLISH

This repository is a **registry and navigation hub**, not a peer-reviewed publication in itself.
It indexes works that span the boundary of known science, experimental methodologies and non-standard
perception/consciousness studies. All findings in the linked works are preliminary and subject to
validation. Where a study or system is marked **private / not yet published** or **planned**, it is
not available; where a claim is marked ⚠ it is presented as in the cited source and is **not
independently verified or realised**.

### РУССКИЙ

Этот репозиторий — **реестр и навигационный хаб**, а не рецензируемая публикация как таковая. Он
индексирует работы на границе известной науки, экспериментальных методологий и нестандартных
исследований восприятия/сознания. Все выводы в связанных работах предварительны и подлежат
валидации. Если исследование или система отмечены **приватное / ещё не опубликовано** или
**запланировано** — они недоступны; где утверждение отмечено ⚠, оно приведено по цитируемому
источнику и **не прошло независимую проверку и не реализовано**.

---

**Version / Версия:** 1.0 (Registry-hub structure / Структура хаба-реестра)
**Last Updated / Последнее обновление:** July 2026 / Июль 2026
**Status / Статус:** The hub indexes 14 studies (7 public, 7 private), a verified publications seed, and the journal/documents Stream-3 mirror (2 active DOI-bearing articles); Stream 2 remains planned, not built. / Хаб индексирует 14 исследований (7 публичных, 7 приватных), верифицированный сид публикаций и зеркало Потока 3 journal/documents (2 активные статьи с DOI); Поток 2 остаётся запланированным, не построенным.

---

**ASRP RESEARCH STANDARD v2.1**

</div>
