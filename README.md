# asrp.research-hub — техническое задание

> Статус: **проектирование**. Этот файл — ТЗ на сборку хаба, не сам хаб. Реестр (раздел 4) —
> уже собранный сид данных, готовый к переносу в `README.md`-реестр после раскладки структуры.
>
> Источник: контекст-бриф `asrp.memory` (`context/07-research-hub.md`, `context/09-build-plan.md`),
> дата сбора 2026-07-07 → 2026-07-09.

---

## 1. Назначение

`asrp.research-hub` сшивает **три параллельные поверхности** научного знания ASRP в один реестр:

1. **Поток 1 — собственные GitHub-исследования** (study-репозитории организации).
2. **Поток 2 — публикации на ResearchGate** (профили Banchenko/Kapustin/Grivtsova).
3. **Поток 3 — статьи журнала asrp.science** (рецензируемый журнал холдинга).

Сегодня знание об одной и той же работе живёт в трёх разных местах без единого указателя между ними.
Хаб — это единый **реестр**, который отвечает на вопрос «где искать всё, что известно про работу X»,
плюс контейнер, куда подключаются потоки 1 и 3 субмодулями. Хаб подключается к `asrp.memory`
субмодулем под `research-hub/` (без вложенности).

Видимость репозитория: **private** (уже создан таким).

---

## 2. Целевая структура

```
asrp.research-hub/
├── README.md                       # единый реестр (раздел 4 этого ТЗ → сюда после наполнения)
├── studies/                        # ПОТОК 1: собственные study-репо, субмодули
│   ├── hyperbolic-agricultural/    → Hyperbolic_Field_Agricultural_Study
│   ├── hyperbolic-blood-plasma/    → Hyperbolic_Field_BloodPlasma_Study        (948 MB — см. §5)
│   ├── hyperbolic-saccharomyces/   → Hyperbolic_Field_SaccharomycesCerevisiae_Study (2.4 GB — см. §5)
│   ├── hyperbolic-daat-crystal/    → Hyperbolic_Field_DAAT_Crystal_Study
│   ├── hyperbolic-emitter-programs/→ Hyperbolic_Field_Emitter_Programs         (private)
│   ├── uap-reverse-engineering/    → UAP_Reverse_Engineering_Study
│   ├── qtdsa/                      → ASRP_Quantum-Grade_Time_Deviation_Sensor_Array-QTDSA
│   └── axionetic-art/              → Axionetic_Sensing_Reactions_Platform_in_Art
├── researchgate/                   # ПОТОК 2: метаданные + копии публикаций RG
│   └── <один каталог на canonical work, ключ = DOI, seed — раздел 4>
└── journal/                        # ПОТОК 3: статьи журнала asrp.science
    └── documents/                  → asrp.science-documents   (НОВЫЙ репо — см. §6)
```

**Правило ключа:** реестр индексируется по **DOI (Crossref)**, не по RG ID. ResearchGate отдаёт 403
на все автоматизированные запросы — RG ID хранится только как справочное поле, не как первичный ключ.

---

## 3. Формат реестра (README.md после наполнения)

Одна строка = одна каноническая работа. Три поверхности сшиваются в одной таблице:

| Canonical work | DOI / журнал | RG ID (справочно) | Поток 1: репо-исследование | Поток 3: статья asrp.science | Статус |
|---|---|---|---|---|---|

- «Статус» — свободный текст TODO: `нет репо` / `нет статьи в журнале` / `не выгружено с RG` / `полностью сшито`.
- Если работы нет ни в одном из потоков — не включать в реестр (это не работа ASRP, а справочный концепт).
- Глоссарий ключевых концепций/методов (Banchenko-Market, Mental Object, Neurointerface, GMS/GFS и т.д.) —
  отдельная секция `README.md` после таблицы, seed — раздел 4d этого ТЗ.

---

## 4. Сид реестра — верифицировано через Crossref/Wayback (2026-07-07)

⚠️ **Внутренние доки ASRP сами ошибаются в DOI** (см. раздел 4a) — при заполнении реестра доверять
этой таблице, а не `whitepaper/README.md` и подобным внутренним источникам без проверки.

**Инфраструктурный факт:** ASRP — собственный Crossref-издатель. DOI-префикс **10.66082**
(«ASRP Science», registrant: Advanced Scientific Research Projects LLC).

| # | Canonical work | Журнал / DOI (верифицировано) | RG ID (справочно) | Дата | Поток 1 (репо) |
|---|---|---|---|---|---|
| 1 | **Clinical Validation of Inspira-X** | ASRP Science (self-published), **DOI 10.66082/asrp-2026-001** | 404163473 | 2026 | нет прямого репо; ↔ `breathing-practices-course` |
| 2 | **BCI Systems & Neural Interfaces review** | без DOI (Technical Report) | 396126506 | Oct 2025 | — |
| 3 | **GMS/GFS architectural whitepaper** | *J. of Investment, Banking and Finance* 3(1), **DOI 10.33140/JIBF.03.01.03** · OSF preprint 10.31219/osf.io/yq5wt | 388438082 (+384668260, 384706504) | Jan 2025 | ↔ `gfs-*` (код, вне памяти) |
| 4 | **Grivtsova stress diagnostics** | *AJMCRR*, **DOI 10.58372/2835-6276.1206** · OSF 10.31219/osf.io/trbq5 | 394039715 (+382592608, 383412731) | Aug 2024 | — |
| 5 | **Forecasting via Banchenko-Technology** | *Japan Journal of Research*, **DOI 10.33425/2690-8077.1119** | 381995064 (+381550885, 381675683) | Jul 2024 | — |
| 6 | **Dream-synchronisation methodology** | OSF preprint **10.31219/osf.io/mgpxn** | 378492219 (+377492383) | Jan 2024 | — |
| 7 | **Banchenko-Market funding (blockchain/NFT)** | *Moscow Economic Journal*, **DOI 10.55186/2413046X_2023_8_8_414** | 378492156 | Aug 2023 | — |
| 8 | **Lucid dreaming induction (Banchenko Algorithm)** | *Journal of Brain and Nerves* vol 8, **DOI 10.15761/JBN.1000134** | 370913525 | Mar 2023 | ↔ `lucid-dreams-course` |
| 9 | **Reincarnation as an Object of Interdisciplinary Research…** (Banchenko, Ovseannicova, Kapustin, Zmiienko, Khorev, Savelev, Semiletau) | ASRP Science, **DOI 10.66082/asrp-2026-002** (self-published) | — | 2026 | — |
| 10 | **Banchenko Business Model** (NFT-funding вариант) | OSF **10.31219/osf.io/3k7tn** | — | Jun 2024 | — |

Плюс study-репо потока 1 без публикации в таблице выше — включить как отдельные строки со статусом
«нет статьи в журнале» (полный список 8 репо из раздела 2, не только 2):
- `Hyperbolic_Field_BloodPlasma_Study` (Blood Plasma coagulation)
- `Hyperbolic_Field_Agricultural_Study`
- `Hyperbolic_Field_SaccharomycesCerevisiae_Study`
- `Hyperbolic_Field_DAAT_Crystal_Study`
- `Hyperbolic_Field_Emitter_Programs` (private)
- `UAP_Reverse_Engineering_Study` (UAP reverse engineering)
- `ASRP_Quantum-Grade_Time_Deviation_Sensor_Array-QTDSA`
- `Axionetic_Sensing_Reactions_Platform_in_Art`

Плюс 2 запланированных исследования без репо на дату брифа — включить со статусом «нет репо»
(pre-registration на OSF заявлена на 2026-04-22):
- **Hyperbolic Field Plants Study** — germination + growth kinetics.
- **Hyperbolic Field Fish Caviar Study** — aquaculture embryonic kinetics.

### 4a. Найденные и исправленные ошибки во внутренних докладах
- DOI `10.17605/OSF.IO/P9KHU` заявлен внутренними доками как DOI GMS/GFS-статьи — это **OSF-project-DOI**
  (резолвится на osf.io/p9khu, но не зарегистрирован в Crossref как статья). Реальный журнальный DOI — `10.33140/JIBF.03.01.03`. Хранить оба поля с корректными типами (`project-doi` / `article-doi`).
- DOI `10.33425/2690-8077.1119` принадлежит Forecasting-статье (Japan Journal of Research), **не** Inspira-X/AJMCRR.
- Урок: применять Conflict Rule — при заполнении реестра проверять DOI по Crossref REST API, а не
  переносить значения из внутренних README без сверки.

### 4b. RG-статистика (снапшот, Wayback)
Banchenko — 14 публикаций · 3859 reads · 10 цитирований (аффилиации: ASRP London UK с 2007,
Байконур с 12.2023, институт МАИ); Kapustin — 12 публ. · 3321 reads · 6 цит.; Grivtsova — 6 публ. ·
2297 reads. Lab-страница RG не извлекается автоматически (403, нет архивных снапшотов) — только
ручной экспорт.

### 4d. Глоссарий ключевых концепций/методов (seed для секции README после реестра)
- **Banchenko-Market** — глобальный рынок осознанных сновидений и трансцендентальных состояний сознания.
- **Mental Object** — устойчивый нейронный паттерн, извлечённый из состояния сознания, классифицированный
  AI и токенизированный на quantum-resistant ledger.
- **Neurointerface** (намеренно не «BCI») — перенос состояний сознания между биологическими субъектами.
- **GMS** (Global Mental System) / **GFS** (Global Forecasting System) — мета-кластер экономики сознания.
- Фундаментальные методы: Banchenko Dream Synchronization Mnemonics; Blokhin Dream Network Concept;
  Kapustin Dream Match Search AI Model; Grivtsova stress diagnostics; Banchenko-Technology Set.

---

## 5. Поток 1 — политика клонирования тяжёлых study-репо

Два репо в `studies/` — очень большие. **Решение владельца до сборки (см. §8 брифа):**
- `Hyperbolic_Field_SaccharomycesCerevisiae_Study` — **2.4 GB**
- `Hyperbolic_Field_BloodPlasma_Study` — **948 MB**

Варианты: (a) стаб-репо «abstract + pointer/manifest» вместо полного клона, (b) обычный субмодуль
с `update = none` (регистрируется, но не клонируется без явного opt-in). До решения — подключать
как `update = none`, не тянуть байты по умолчанию.

---

## 6. Поток 3 — журнал asrp.science: репозиторий-заглушка `asrp.science-documents`

**Проблема:** у журнала нет контент-репо (в отличие от `asrp.media-documents` / `arcanum12th-documents`).
Статьи хранятся в БД, отдаются через `asrp.science-api` / `asrp.science-api-graphql`. Сайт
`asrp.science-website` содержит только UI-компоненты (`ArticleCard.vue` и т.п.), не сам контент.

**Статус:** репо `asrp.science-documents` уже создан (private) со своим ТЗ — см. его README.
Что осталось здесь:
1. ~~Создать репо~~ — сделано. Наполнить по образцу `asrp.media-documents`: на статью —
   `content.en.md` + `content.ru.md` + `metadata.yaml` + изображения.
2. Извлечь контент из БД журнала через `asrp.science-api`/GraphQL или прямой дамп.
3. Переиспользовать пайплайн из `asrp.science-llm` (`app/tools/pdf_tools.py`, `TRANSLATE-RESEARCH.md`,
   PDF в `assets/`) для извлечения/перевода — сам `asrp.science-llm` остаётся кодом, вне памяти.
4. Подключить как субмодуль `journal/documents/` в этом хабе.

⚠️ **Перед пайплайном** — проверить фактическое наполнение БД журнала (сколько статей реально
опубликовано); есть подозрение, что БД тонкая. Если пусто/почти пусто — создать репо-заглушку
и отложить полное извлечение до появления контента.

---

## 7. Порядок сборки (для исполнителя — человека или агента)

1. Разложить структуру из раздела 2 (создать папки/README-заглушки в `studies/`, `researchgate/`, `journal/`).
2. Подключить существующие study-репо из раздела 4 таблицы как git submodules в `studies/`
   (относительные URL `../<repo>.git`, `update = none` для тяжёлых — см. раздел 5).
3. Создать `asrp.science-documents` (раздел 6, шаг 1) — как заглушку, если БД пуста.
4. Наполнить `README.md` (этот файл будет заменён итоговым реестром) таблицей из раздела 3,
   используя сид раздела 4 как стартовые данные; для каждой строки проставить статус.
5. Ручная выгрузка публикаций с ResearchGate владельцем → `researchgate/<work>/` (PDF/CC BY-NC-ND 4.0).
6. Подключить `asrp.research-hub` к `asrp.memory` субмодулем под `research-hub/` (без вложенности).

---

## 8. Открытые вопросы (не блокируют старт, но нужно решение до финала)

- Хаб — отдельный репозиторий (текущее решение, зафиксировано владельцем) vs слой внутри `asrp.memory` —
  подтверждено: **отдельный репо**, не пересматривать без явного решения.
- Тяжёлые study-репо (раздел 5) — стаб vs `update=none`, решение не принято.
- Наполнение БД журнала asrp.science (раздел 6, шаг 0) — проверить перед пайплайном.

---

## 9. Статус: submodules потока 1 подключены (2026-07-09)

Раздел 7, шаг 2 выполнен. Все 8 study-репо из раздела 2/4 подключены как git submodules под
`studies/` (относительные URL `../<repo>.git`, наследуют auth от `origin`):

- `studies/hyperbolic-agricultural/` → `Hyperbolic_Field_Agricultural_Study`
- `studies/hyperbolic-blood-plasma/` → `Hyperbolic_Field_BloodPlasma_Study` (948 MB — подключён
  как gitlink без клонирования байтов, `update = none`)
- `studies/hyperbolic-saccharomyces/` → `Hyperbolic_Field_SaccharomycesCerevisiae_Study` (2.4 GB —
  подключён как gitlink без клонирования байтов, `update = none`)
- `studies/hyperbolic-daat-crystal/` → `Hyperbolic_Field_DAAT_Crystal_Study`
- `studies/hyperbolic-emitter-programs/` → `Hyperbolic_Field_Emitter_Programs` (private)
- `studies/uap-reverse-engineering/` → `UAP_Reverse_Engineering_Study`
- `studies/qtdsa/` → `ASRP_Quantum-Grade_Time_Deviation_Sensor_Array-QTDSA`
- `studies/axionetic-art/` → `Axionetic_Sensing_Reactions_Platform_in_Art`

Тем самым решение из раздела 5/8 принято: два тяжёлых репо подключены через gitlink
(`git update-index --cacheinfo 160000,<SHA>,<path>` + `.gitmodules` без клонирования) с
`update = none` — байты не скачиваются ни при `git clone`, ни при `git submodule update`
без явного `--init` этих двух путей. Остальные шаги раздела 7 (реестр, `researchgate/`,
`journal/documents/`) — по-прежнему не сделаны.
