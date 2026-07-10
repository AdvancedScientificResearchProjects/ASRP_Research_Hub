# asrp.research-hub

Хаб научного знания ASRP. Сшивает **три параллельные поверхности**, на которых сегодня живёт знание
об одной и той же работе, в единый реестр:

1. **Поток 1 — собственные GitHub-исследования** (study-репозитории организации).
2. **Поток 2 — публикации на ResearchGate** (профили Banchenko/Kapustin/Grivtsova).
3. **Поток 3 — статьи журнала asrp.science** (рецензируемый журнал холдинга).

Подключается к `asrp.memory` субмодулем под `sources/research-hub/`. Видимость: **private**.

## О лаборатории

**ASRP (Advanced Scientific Research Projects)** — американская исследовательская группа, работающая на
переднем крае изучения сознания и передовых технологий: квантовые вычисления и энергетические интерфейсы,
древние цивилизации и криптонаука, образование и когнитивные модели, реверс-инжиниринг и кибернетика,
full-stack и embedded-системы, искусственный интеллект и робототехника, аэрокосмические системы и UAP,
наука и эпистемология, биомедицинская инженерия, кибербезопасность. ASRP сшивает разрозненные данные
в единое видение планетарной эволюции и глубинной реальности.

**Руководитель лаборатории — Денис Банченко** (Senior Management, Advanced Scientific Research Projects).
Научно-образовательная инициатива под его руководством специализируется на глубоком анализе сновидений
и их влияния на человека.

## Структура

```
asrp.research-hub/
├── README.md
├── reports/                         # исключение из правила "хаб не хранит PDF" — см. CLAUDE.md
│   ├── bci-systems-and-neural-interfaces-review/      (8.5 MB, без своего study-репо)
│   │   ├── bci-systems-and-neural-interfaces-review.pdf
│   │   ├── metadata.yaml
│   │   └── README.md
│   ├── gms-gfs-architectural-whitepaper/              (0.9 MB, без своего study-репо)
│   │   ├── gms-gfs-architectural-whitepaper.pdf
│   │   └── images/                                    # 5 рисунков из статьи, по одному на папку (image + meta.yaml)
│   ├── grivtsova-stress-diagnostics/                  (3.5 MB, без своего study-репо)
│   │   ├── grivtsova-stress-diagnostics.pdf
│   │   └── images/                                    # 4 рисунка из статьи, по одному на папку (image + metadata.yaml)
│   ├── forecasting-banchenko-technology/              (2.9 MB, без своего study-репо)
│   │   ├── forecasting-banchenko-technology.pdf
│   │   └── images/                                    # 3 рисунка из статьи, по одному на папку (image + meta.yaml)
│   ├── banchenko-dream-synchronization/               (2.4 MB, без своего study-репо)
│   │   ├── banchenko-dream-synchronization.pdf
│   │   └── images/                                    # 2 рисунка из статьи, по одному на папку (image + metadata.yaml)
│   ├── banchenko-market-nft-funding/                  (0.1 MB, без своего study-репо, PDF пока не сохранён)
│   │   └── images/                                    # 2 рисунка из статьи, по одному на папку (image + metadata.yaml)
│   └── banchenko-lucid-dreaming-induction/            (0.9 MB, курс lucid-dreams-course не подключён)
│       ├── banchenko-lucid-dreaming-induction.pdf
│       └── images/                                    # 2 рисунка из статьи, по одному на папку (image + metadata.yaml)
└── studies/                        # ПОТОК 1 — 14 study-репо как git submodules
    ├── hyperbolic-agricultural/    → Hyperbolic_Field_Agricultural_Study
    ├── hyperbolic-blood-plasma/    → Hyperbolic_Field_BloodPlasma_Study        (948 MB, gitlink, update=none)
    ├── hyperbolic-saccharomyces/   → Hyperbolic_Field_SaccharomycesCerevisiae_Study (2.4 GB, gitlink, update=none)
    ├── hyperbolic-daat-crystal/    → Hyperbolic_Field_DAAT_Crystal_Study
    ├── hyperbolic-emitter-programs/→ Hyperbolic_Field_Emitter_Programs         (private)
    ├── hyperbolic-platform/        → Hyperbolic_Field_Platform_Study            (private, flat + граф; теор-зонтик над семейством hyperbolic-*, НЕ дублирует реестр/данные под-study)
    ├── uap-reverse-engineering/    → UAP_Reverse_Engineering_Study
    ├── qtdsa/                      → ASRP_Quantum-Grade_Time_Deviation_Sensor_Array-QTDSA
    ├── axionetic-art/              → Axionetic_Sensing_Reactions_Platform_in_Art
    ├── global-forecasting-system/  → Global_Forecasting_System_Study            (private)
    ├── gms/                        → Global_Mental_System_Study                 (private, flat study)
    ├── inspira-x/                  → Inspira-X_Study                            (private, 2 трека)
    ├── banchenko-dream-research/   → Banchenko_Dream_Research_Study             (private, 3 трека + граф; фундамент GFS/GMS)
    └── asrp-drift/                 → ASRP_Drift_Study                           (private, flat + граф; центральная нейроинтеграция)
```

Все 14 подключены (2026-07-09/10/11), относительные URL `../<repo>.git`. Два тяжёлых — через gitlink-технику
(`git update-index --cacheinfo`, без клонирования байтов), байты не скачиваются ни при `git clone`,
ни при `git submodule update` без явного `--init` конкретного пути.

**Потоки 2 и 3 — не реализованы:** `researchgate/` (ручная выгрузка публикаций владельцем) и
`journal/documents/` (субмодуль на `asrp.science-documents` — тот сам пока заглушка, БД журнала
подтверждена тонкой) остаются нереализованными частями хаба.

## Реестр публикаций — DOI как первичный ключ

Ключ реестра — **DOI (Crossref)**, не RG ID (ResearchGate отдаёт 403 на автоматические запросы, RG ID
хранится только справочно). Итоговая таблица реестра (`Canonical work | DOI | RG ID | Поток 1 | Поток 3 | Статус`)
**не собрана** — ниже только верифицированный сид данных для будущей сборки.

**Инфраструктурный факт:** ASRP — собственный Crossref-издатель, DOI-префикс **10.66082** («ASRP Science»).

| # | Canonical work | DOI / журнал | RG ID | Дата | Поток 1 (репо) |
|---|---|---|---|---|---|
| 1 | Clinical Validation of Inspira-X | ASRP Science, `10.66082/asrp-2026-001` | 404163473 | 2026 | ↔ `breathing-practices-course` · [`studies/inspira-x`](studies/inspira-x/) |
| 2 | BCI Systems & Neural Interfaces review | без DOI (Technical Report) | 396126506 | Oct 2025 | study: [`studies/asrp-drift`](studies/asrp-drift/) (обзор рецензирует ASRP.drift) · PDF: [`reports/bci-systems-and-neural-interfaces-review/`](reports/bci-systems-and-neural-interfaces-review/bci-systems-and-neural-interfaces-review.pdf) |
| 3 | GMS/GFS architectural whitepaper | `10.33140/JIBF.03.01.03` · OSF `osf.io/yq5wt` | 388438082 | Jan 2025 | [`studies/global-forecasting-system`](studies/global-forecasting-system/) + [`studies/gms`](studies/gms/) (общий источник, два репо) · PDF: [`reports/gms-gfs-architectural-whitepaper/`](reports/gms-gfs-architectural-whitepaper/gms-gfs-architectural-whitepaper.pdf) |
| 4 | Grivtsova stress diagnostics | `10.58372/2835-6276.1206` · OSF `osf.io/trbq5` | 394039715 | Aug 2024 | PDF: [`reports/grivtsova-stress-diagnostics/`](reports/grivtsova-stress-diagnostics/grivtsova-stress-diagnostics.pdf) |
| 5 | Forecasting via Banchenko-Technology | `10.33425/2690-8077.1119` | 381995064 | Jul 2024 | [`studies/global-forecasting-system`](studies/global-forecasting-system/) · PDF: [`reports/forecasting-banchenko-technology/`](reports/forecasting-banchenko-technology/forecasting-banchenko-technology.pdf) |
| 6 | Dream-synchronisation methodology | `10.33140/iimj.02.01.06` · OSF `osf.io/mgpxn` | 378492219 | Jan 2024 | study: [`studies/banchenko-dream-research`](studies/banchenko-dream-research/) (трек dream-synchronization) · PDF: [`reports/banchenko-dream-synchronization/`](reports/banchenko-dream-synchronization/banchenko-dream-synchronization.pdf) |
| 7 | Banchenko-Market funding (blockchain/NFT) | `10.55186/2413046X_2023_8_8_414` | 378492156 | Aug 2023 | study: [`studies/banchenko-dream-research`](studies/banchenko-dream-research/) (трек banchenko-market-economics, PDF всё ещё не сохранён) · рисунки: [`reports/banchenko-market-nft-funding/images/`](reports/banchenko-market-nft-funding/images/) |
| 8 | Lucid dreaming induction (Banchenko Algorithm) | `10.15761/JBN.1000134` | 370913525 | Mar 2023 | study: [`studies/banchenko-dream-research`](studies/banchenko-dream-research/) (трек lucid-dreaming-induction) · ↔ `lucid-dreams-course` (не подключён) · PDF: [`reports/banchenko-lucid-dreaming-induction/`](reports/banchenko-lucid-dreaming-induction/banchenko-lucid-dreaming-induction.pdf) |
| 9 | Reincarnation as an Object of Interdisciplinary Research… | ASRP Science, `10.66082/asrp-2026-002` | — | 2026 | — |
| 10 | Banchenko Business Model (NFT-funding) | OSF `osf.io/3k7tn` | — | Jun 2024 | — |

Плюс все 8 study-репо из `studies/` без публикации в этом списке (кандидаты на строки со статусом
«нет статьи в журнале») и 2 запланированных исследования без репо — Hyperbolic Field Plants Study,
Hyperbolic Field Fish Caviar Study (pre-registration на OSF заявлена на 2026-04-22).

**Исправленные ошибки во внутренних докладах ASRP** (Conflict Rule в действии): DOI `10.17605/OSF.IO/P9KHU`
приписывался GMS/GFS-статье — это OSF-project-DOI, не статья (реальный DOI — `10.33140/JIBF.03.01.03`);
DOI `10.33425/2690-8077.1119` принадлежит Forecasting-статье, не Inspira-X.

**RG-статистика (снапшот, Wayback, 2026-07-07):** Banchenko — 14 публ. · 3859 reads · 10 цит.;
Kapustin — 12 публ. · 3321 reads · 6 цит.; Grivtsova — 6 публ. · 2297 reads.

**Детали строки 5 (Forecasting via Banchenko-Technology):** «Forecasting Social, Geopolitical, and
Economic Events Using the 'Banchenko-Technology'» — Japan Journal of Research, июль 2024, DOI
`10.33425/2690-8077.1119`, 14 авторов (Denis Banchenko, Vlada Bilovodenko, Tatyana Burilova, Olena
Mutsalkhanova-Yushchenko, Mykhailo Kapustin, Ivan Savelyev, Ilya Blokhin, Igor Nekhaev, Lev Shishkin,
Vadim Kazakov, Tatiana Krestianinova, Anna Budanova, Irina Grivtsova, Irina Bukach).

- **Тема:** взаимосвязь субъективного опыта осознанных сновидений и объективно наблюдаемых процессов,
  зависящих от коллективного сознания/бессознательного; концепция структур, использующих такие феномены
  для экономико-политических решений, управления инвестициями и социальных трансформаций.
- **Кейс:** цифровая система прогнозирования рыночных трендов BlackRock — переоценённые компании,
  риски, влияние политических проектов на финансовый мир, потенциальные зоны будущих финансовых кризисов.
- **Иллюстрации:** Figure 1 (Distribution of Ordinary Dreams, окт–дек 2017), Figure 4 (Beacons of Time,
  янв–окт 2019), Figure 11 (получение биоданных и прогнозирование событий с помощью ИИ) — сохранены в
  [`reports/forecasting-banchenko-technology/images/`](reports/forecasting-banchenko-technology/images/).

**Детали строки 6 (Dream-synchronisation methodology):** «The Application of the "Banchenko's Mnemonic
Dream Synchronization Method" for the Joint Synchronization of Dream Elements (Including Lucid Dreams),
within the Framework of "Blokhin's Dreaming Cell Concept," and the Analysis of the Obtained Results Using
the "Kapustin's AI Dream Matching Model"» — International Internal Medicine Journal (Opast Group LLC,
ISSN 2837-4835), Vol. 2, Issue 1, pp. 1–18. Submitted 2023-12-20, accepted 2024-01-09, published 2024-01-29.
Авторы: Denis Banchenko (corresponding), Mykhailo Kapustin, Irina Bukach, Anna Budanova, Tatiana Burilova,
Olena Mutsalkhanova-Yushchenko, Ilya Blokhin, Lev Shishkin.

- **Дизайн:** 8 участников (2 муж./6 жен., 22–56 лет; Россия, Германия, Швейцария, Мексика, Великобритания,
  Кипр) вели дневники сновидений 30 дней до синхронизации, затем 16 дней синхронного просмотра сериала
  "The OA" с обсуждением в Telegram, затем 30 дней после начала синхронизации. Всего проанализировано
  366 снов (5 мая – 30 июля 2023; синхронный просмотр 4–24 июня 2023).
- **Метод анализа:** ИИ-модель Kapustin ("Arcanum12th" / Kapustin Markers Algorithm) с последующей ручной
  верификацией специалистами.
- **Результаты:** общее число снов выросло на 23% (164→202), число осознанных снов (LD) снизилось на 33%
  (62→48), доля LD от общего числа снов упала на 37% (0.378→0.238); число снов с участием группы/её членов
  выросло в 2.5 раза (21→55), доля сновидцев, видевших во сне всю группу, выросла с 1/6 до 8/30.
- **Вывод:** синхронизация в бодрствовании влияет на содержание снов (мемы/tag-мемы), но не увеличивает
  частоту осознанных сновидений без дополнительных практик их индукции; вычислительная модель хорошо
  справляется с идентификацией объектов, но для эмоций/действий пока нужна ручная проверка.

**Детали строки 7 (Banchenko-Market funding, blockchain/NFT):** «Funding for fundamental science research
based on blockchain technologies: "Banchenko market" (lucid dreams and other transcendental states of
consciousness market)» — Moscow Economic Journal, 8(8):599-620, август 2023, DOI
`10.55186/2413046X_2023_8_8_414`. Авторы: Denis Banchenko, Igor Nikolaevich Siberia Nekhaev, Olena
Mutsalkhanova-Yushchenko, Tatyana Viktorovna Burilova, Lev Konstantinovich Shishkin, Prokofieva Olga
Viktorovna.

- **Тема:** бизнес-модель финансирования фундаментальных научных исследований через NFT, криптовалюты и
  блокчейн-технологии, на примере создания «Banchenko Market» (рынка осознанных сновидений и других
  трансцендентальных состояний сознания).
- **Контекст:** рост научного интереса к осознанным сновидениям (+5,6% в год, по данным Daniele Pepe,
  KU Leuven); приток крупных инвесторов в исследования lucid dreaming. Кейс-пример — совместное
  исследование Research Institute of Sleep and Dreams (Москва) и Д.Ю. Банченко по техникам индукции
  осознанных сновидений (частично профинансировано через NFT).
- **Модель:** выделены 4 бизнес-модели NFT — (1) NFT-creator, (2) NFT-маркетплейс с авторскими токенами,
  (3) компания с proprietary NFT (fan tokens), (4) компьютерная игра с продажей NFT. В статье используется
  модель (2) — финансирование через продажу авторских NFT-токенов.
- **Поток 1:** нет отдельного репозитория/кода для этой работы — Поток 1 остаётся `—` до появления
  профильного репо (см. также строку 10 — родственная OSF-работа `osf.io/3k7tn` про Banchenko Business
  Model NFT-funding).
- **Иллюстрации:** Figure 1 (Value chain of NFT creation), Figure 2 (NFT business model) — сохранены в
  [`reports/banchenko-market-nft-funding/images/`](reports/banchenko-market-nft-funding/images/); PDF
  статьи пока не сохранён в этом репозитории.

**Детали строки 8 (Lucid dreaming induction, Banchenko Algorithm):** «Research on methods of inducing
lucid dreaming in the framework of "Banchenko Algorithm"» — Brain and Nerves (ISSN 2515-012X), Volume 8,
pp. 1–8. Received 2023-03-10, accepted 2023-03-21, published 2023-03-24, DOI `10.15761/JBN.1000134`.
Авторы: Denis Yurievich Banchenko (corresponding), Tatyana Viktorovna Burilova, L.V. Saveliev, Lev
Konstantinovich Shishkin.

- **Тема:** методологический алгоритм индукции осознанных сновидений (фаза REM), разрабатываемый
  Денисом Банченко на протяжении 20 лет («Banchenko Algorithm»), в сочетании с методиками Льва Шишкина
  для увеличения субъективной длительности и глубины осознанного сна. Определение осознанного сна — по
  7 критериям Tholey/Klartraum, без ЭЭГ.
- **Метод:** дневники сновидений участников на протяжении 2 месяцев, опросник психологического
  благополучия PWB (34+16+18 вопросов), дыхательные практики, диета (без сахара, спирулина/хлорелла,
  необработанный шоколад), red light-терапия эпифиза, синхронизация полушарий, техника «субъективной
  минуты», счёт шагов вперёд/назад.
- **Результаты:** метод эффективен независимо от географии, здоровья и исходной предрасположенности
  участников к осознанным снам; 90% отметили улучшение качества сна и более яркие сновидения (10% —
  рост тревожности из-за внешних факторов); состояния осознанного сна статистически значимо совпадают
  с самооценкой PWB выше среднего.
- **Иллюстрации:** Figure 1 (Passing testing to identify the state of participants), Figure 2 (Dynamics
  of PWB questionnaire indicators) — сохранены в
  [`reports/banchenko-lucid-dreaming-induction/images/`](reports/banchenko-lucid-dreaming-induction/images/).

## Глоссарий

- **Banchenko-Market** — рынок осознанных сновидений и трансцендентальных состояний сознания.
- **Mental Object** — нейронный паттерн, извлечённый из состояния сознания, токенизированный на quantum-resistant ledger.
- **Neurointerface** (не «BCI») — перенос состояний сознания между биологическими субъектами.
- **GMS/GFS** — Global Mental System / Global Forecasting System, мета-кластер экономики сознания.
- Методы: Banchenko Dream Synchronization Mnemonics, Blokhin Dream Network Concept, Kapustin Dream
  Match Search AI Model, Grivtsova stress diagnostics, Banchenko-Technology Set.

## Открытые вопросы

- Реестр публикаций (таблица выше) не собран — нужно свести сид с реальными потоками 1/3 построчно.
- `researchgate/` — требует ручной выгрузки владельцем (боты блокируются RG).
- `journal/documents/` — зависит от наполнения БД `asrp.science-documents` (пока заглушка).
- Хаб — отдельный репозиторий, не слой внутри `asrp.memory` (решение зафиксировано, не пересматривать).
