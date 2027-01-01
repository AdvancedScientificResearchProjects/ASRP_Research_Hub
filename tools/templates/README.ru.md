**[English](README.md) | Русский**

# Научный хаб ASRP

{{GEN}}

{{MISSION}}

**{{PROGRAMME}}** · Шесть направлений и примеры работ из реестра.

**Научный хаб ASRP — реестр исследований ПНИР (Перспективные научно-исследовательские разработки, ASRP).**<!-- /claim:s-hub-definition-registry --><!-- claim:s-hub-14-studies-5-public-8-families -->
В реестре {{N}} исследований, объединённых в {{NFAM}} семейств. Открытых репозиториев с материалами исследований — {{NPUB}}. Для остальных работ ({{NPRIV}}) доступны карточки с описанием и статусом.<!-- /claim:s-hub-14-studies-5-public-8-families -->
<!-- claim:s-hub-11-publications-6-applications -->В разделе публикаций собраны статьи и отчёты ({{NPUBS}}). В разделе заявок учтены национальные подачи в Казахстане ({{NPAT}}).<!-- /claim:s-hub-11-publications-6-applications -->

[Карточки исследований](docs/studies/README.ru.md) · [Статьи и отчёты](docs/publications/README.ru.md) · [Национальные заявки](docs/patents/README.ru.md)

<!-- claim:s-hub-holds-no-study-code -->Кода исследований в хабе нет: каждое исследование живёт в своём репозитории.<!-- /claim:s-hub-holds-no-study-code -->

Все результаты предварительные:<!-- /claim:s-hub-results-preliminary --> <!-- claim:s-journal-own-imprint-no-peer-review -->журнал asrp.science — собственный импринт ASRP, рецензирование не описано<!-- /claim:s-journal-own-imprint-no-peer-review -->;<!-- claim:s-patents-applications-not-grants -->
в реестре перечислены заявки, сведений о выдаче патентов нет<!-- /claim:s-patents-applications-not-grants -->; <!-- claim:s-no-clinical-validation-exists -->клинической валидации нет<!-- /claim:s-no-clinical-validation-exists -->.

<div align="center">
<a href="docs/studies/README.ru.md"><picture><source media="(max-width: 600px)" srcset="guide/covers/cover-mobile.ru.svg"><img src="guide/covers/cover.ru.svg" width="100%" alt="Рядом с ростком размещена измерительная шкала. Два увеличенных поля зрения условно показывают образцы без числовых результатов."></picture></a>
</div>

**Публикации и планы исследований учитываются отдельно.** В [статье об Inspira-X](docs/publications/inspira-x-clinical-validation.ru.md) описан пилот без контрольной группы. В [карточке исследования](docs/studies/inspira-x.ru.md) указан план дальнейшей работы. В [отчёте 003](docs/publications/chrono-regulatory-hyperbolic-field.ru.md) приведены предварительные наблюдения за растениями. Результатов [рандомизированного испытания](docs/studies/hyperbolic-agricultural.ru.md) пока нет.

<!-- asrp.memory:passport -->
> **Паспорт:** `ASRP_Research_Hub` · статус `{{HUB_STATUS}}` · видимость репозитория `{{HUB_VISIBILITY}}` · машиночитаемо: [`metadata.yaml`](metadata.yaml) · [`docs/data/registry.jsonld`](docs/data/registry.jsonld)

## С чего начать

<a id="навигация"></a>

|   | Раздел |
|:-:|---|
| <img src="docs/assets/visuals/icons/studies.svg" width="44" height="44" alt=""> | **[Исследования](docs/studies/README.ru.md)**<br>Все исследования: по семействам, статусу, видимости репозитория, А–Я |
| <img src="docs/assets/visuals/icons/families.svg" width="44" height="44" alt=""> | **[Семейства исследований](docs/families/README.ru.md)**<br>Страница каждого семейства: исследования, публикации, патентные заявки |
| <img src="docs/assets/visuals/icons/publications.svg" width="44" height="44" alt=""> | **[Публикации](docs/publications/README.ru.md)**<br>Публикации и отчёты по годам, ключ — DOI, с оговорками |
| <img src="docs/assets/visuals/icons/patent.svg" width="44" height="44" alt=""> | **[Патентные заявки](docs/patents/README.ru.md)**<br>Заявки (не выданные патенты) и исследования, на которые они опираются |
| <img src="docs/assets/visuals/icons/streams.svg" width="44" height="44" alt=""> | **[Где публикуются исследования ASRP](docs/streams/README.ru.md)**<br>Где выходят исследования ASRP: GitHub, ResearchGate, журнал asrp.science |
| <img src="docs/assets/visuals/icons/knowledge.svg" width="44" height="44" alt=""> | **[Представления знаний](docs/knowledge/README.ru.md)**<br>Находки, противоречия и уровни доказательности по всем исследованиям |
| <img src="docs/assets/visuals/icons/structure.svg" width="44" height="44" alt=""> | **[Карта сайта](docs/README.ru.md)**<br>Все страницы хаба; машиночитаемый реестр |
| <img src="docs/assets/visuals/icons/overview.svg" width="44" height="44" alt=""> | **[Для агентов и сопровождающих](docs/agents/READING.ru.md)**<br>Как читать реестр и как его менять; агенты начинают с <code>AGENTS.md</code> |

**На этой странице:** [Обзор](#обзор) · [Семейства](#семейства-исследований) · [Исследования](#реестр-исследований) · [Публикации](#реестр-публикаций-и-отчётов) · [Где публикуются](#где-публикуются-исследования-asrp) · [Команда](#исследовательская-команда) · [Структура](#структура) · [Безопасность](#безопасность) · [Патентные заявки](#патентные-заявки) · [Контакты](#контактная-информация) · [Отказ от ответственности](#отказ-от-ответственности)

{{COUNTS}}

{{OVERVIEW_FIG}}

{{EVIDENCE_FIG}}

## Обзор

Этот репозиторий — **хаб-реестр**, а не хранилище содержимого. <!-- claim:s-hub-three-places-researchgate-unlinked -->Одна и та же совокупность работ ASRP публикуется в трёх
местах: GitHub-репозитории исследований, ResearchGate (пока не подключён) и журнал asrp.science (DOI-префикс `10.66082`).<!-- /claim:s-hub-three-places-researchgate-unlinked -->
Хаб связывает их и использует DOI как ключ. Подробно: [Где публикуются исследования ASRP](docs/streams/README.ru.md).

<details><summary>Как исследования распределены по семействам?</summary>

{{HERO}}

</details>

## Семейства исследований

<a id="семейство-hyperbolic-field"></a><a id="линия-исследований-сновидений-банченко"></a><a id="gms--гсп"></a><a id="inspira-x"></a><a id="asrpdrift-ядро-нейроинтеграции"></a><a id="другие-исследования"></a><a id="запланировано-репозитория-пока-нет"></a>

{{STUDY_MAP}}

{{GLANCE}}

Все семейства с исследованиями, статьями и запланированным: **[Семейства исследований](docs/families/README.ru.md)**.

## Реестр исследований

Полный реестр со страницей каждого исследования — **[Исследования](docs/studies/README.ru.md)**. Исследование,
репозиторий которого ещё не опубликован, сохраняет свою страницу; нет только ссылки на репозиторий.

<a href="docs/studies/hyperbolic-agricultural.ru.md"><picture><source media="(max-width: 600px)" srcset="assets/reading/feature-mobile.ru.svg"><img src="assets/reading/feature.ru.svg" width="100%" alt="От наблюдения к испытанию. По сельскохозяйственным культурам есть пилотные наблюдения и план испытания. Изучить план исследования."></picture></a>

## Реестр публикаций и отчётов

Реестр по DOI со страницей каждой работы, оговорками и примечанием о происхождении DOI —
**[Публикации](docs/publications/README.ru.md)**. Последние:

{{LATEST}}

<a id="потоки-1--2--3"></a>

## Где публикуются исследования ASRP

Исследования ASRP выходят в трёх каналах (раньше мы называли их «потоками»). Одна и та же работа может быть сразу
в нескольких; хаб связывает их и использует DOI как ключ.

{{STREAMS_FIG}}

- **1 · [GitHub-репозитории исследований](docs/studies/README.ru.md)** — код, данные и метод каждого исследования.
  *Активен:* публичных {{NPUB}} из {{N}}.
- **2 · ResearchGate** — <!-- claim:s-hub-researchgate-profiles-exist -->профили авторов, статьи и страница лаборатории существуют.<!-- /claim:s-hub-researchgate-profiles-exist --> *Пока не подключён:* хаб пока ничего из этого не перечисляет.
- **3 · [Журнал asrp.science](docs/streams/README.ru.md)** — собственный импринт ASRP, DOI-префикс `10.66082`. *Активен:* <!-- claim:s-hub-journal-3-articles-with-doi -->статей с DOI:
  {{NJOURNAL}}<!-- /claim:s-hub-journal-3-articles-with-doi -->; рецензирование не описано.

Подробнее: **[Где публикуются исследования ASRP](docs/streams/README.ru.md)**.

## Исследовательская команда

| ФИО | Роль | Обязанности |
|---|---|---|
| **Банченко Денис** | Основатель и генеральный директор (CEO); автор методологии и технологии исследования | Координация проекта, дизайн методологии |
| **Овсянникова Валерия** | Главный биомедицинский инженер (CBE), основатель ASRP | Биомедицинская инженерия |
| **Савельев Иван** | Директор по науке и главный редактор журнала ASRP.science | Научная методология, редакционная проверка |
| **Капустин Михайло** | Технический директор и директор департамента ИИ и ИТ | Инфраструктура ИИ, ИТ-системы |

> Списки авторов публикаций приведены на странице каждой публикации и в `reports/<slug>/metadata.yaml`. Это публичные авторские подписи, а не персональные контактные данные.

## Структура

<a id="связанные-исследовательские-репозитории"></a>

```
ASRP_Research_Hub/
├── README.md, README.ru.md   эта стартовая страница (генерируется из tools/templates/)
├── metadata.yaml             источник истины: семейства, исследования, публикации, патенты
├── docs/                     сгенерированные страницы: studies/, families/, publications/, patents/, streams/, data/
├── docs/agents/              как читать и как менять реестр
├── docs/knowledge/           виды знаний (генерируются); граф собирает tools/build_knowledge_graph.py
├── knowledge/                уголок знаний хаба: источники, выводы, аргумент, утверждения между исследованиями
├── studies/                  канал 1 — репозитории исследований как git-субмодули
├── reports/                  отдельные PDF работ без собственного репозитория исследования
├── journal/documents/        канал 3 — публичный репозиторий журнала (субмодуль)
├── private/                  закрытый модуль (приватный субмодуль; не публикуется)
└── tools/                    генераторы: build_pages.py, build_visuals.py, check_links.py …
```

Указатели и страницы исследований, семейств, публикаций, патентов и каналов в `docs/`, а также этот README генерирует `tools/build_pages.py` из `metadata.yaml`; вручную их не править. Страницы истории и `docs/agents/` написаны вручную.
Агенты начинают с [`AGENTS.md`](AGENTS.md).

## Безопасность

<a id="классификация-данных"></a>

Как сообщить о проблеме и что никогда не попадает в репозиторий: [`SECURITY.ru.md`](SECURITY.ru.md).

**Лицензия:** текст: CC BY 4.0 ([`LICENSE`](LICENSE)) · код в `tools/` и `tests/`: MIT ([`LICENSE-CODE`](LICENSE-CODE)) · материалы третьих лиц: [`NOTICE`](NOTICE).

## Экосистема ASRP

Каждое исследование ссылается на свой репозиторий со своей страницы ([Исследования](docs/studies/README.ru.md)).
Машиночитаемые ссылки на экосистему ASRP: [`.asrp/project.yaml`](.asrp/project.yaml).

Другие публичные репозитории ASRP:

{{ECOSYSTEM}}

## Патентные заявки

<a id="патентная-связь--патентный-портфель"></a>

Патентные заявки и исследования, на которые они опираются: **[Патентные заявки](docs/patents/README.ru.md)**. <!-- claim:s-hub-patents-6-national-plus-pct -->В хабе —
6 национальных заявок Казахстана (по одной на изобретение)<!-- /claim:s-hub-patents-6-national-plus-pct -->; <!-- claim:s-patents-7-filings-6-families -->полный реестр, [ASRP_Patents_Hub](https://github.com/AdvancedScientificResearchProjects/ASRP_Patents_Hub), учитывает и
заявку PCT/KZ2026/000010 (считается отозванной с 2026-05-12): 7 заявок по 6 изобретениям<!-- /claim:s-patents-7-filings-6-families -->. <!-- claim:s-hub-patents-filed-as-individuals-no-assignment -->Заявки поданы исследователями
ASRP как физическими лицами; передача прав компании не задокументирована.<!-- /claim:s-hub-patents-filed-as-individuals-no-assignment --> <!-- claim:s-hub-patents-no-grant-documented -->Заявка — не патент; выдача патента не
задокументирована.<!-- /claim:s-hub-patents-no-grant-documented -->

## Контактная информация

<a id="корпоративные-контакты"></a>

| Поле | Значение |
|---|---|
| **Организация** | <!-- claim:s-hub-organisation-llc-florida -->Advanced Scientific Research Projects LLC (ASRP LLC), Флорида, США<!-- /claim:s-hub-organisation-llc-florida --> |
| **В Казахстане** | ТОО «Перспективные Научно-Исследовательские Разработки» (ТОО ПНИР) |
| **Веб-сайт** | [asrp.tech](https://asrp.tech) |
| **Эл. почта** | info@asrp.tech — вопросы безопасности: см. [`SECURITY.ru.md`](SECURITY.ru.md) |

## Отказ от ответственности

Этот репозиторий — **реестр и навигационный хаб**, а не публикация: <!-- claim:s-hub-does-not-validate-listed-works -->он перечисляет работы, но не рецензирует и не
подтверждает их.<!-- /claim:s-hub-does-not-validate-listed-works --> Все выводы в связанных работах предварительные. Если исследование отмечено **ещё не опубликовано** или **запланировано**, оно недоступно;<!-- claim:s-hub-flagged-claims-not-independently-verified -->
где утверждение отмечено ⚠, оно приведено по цитируемому источнику и **не прошло независимую проверку**.<!-- /claim:s-hub-flagged-claims-not-independently-verified -->

---

**Поддержка:** если эта работа ценна для вас — [asrp.tech/en/patrons](https://asrp.tech/en/patrons)
