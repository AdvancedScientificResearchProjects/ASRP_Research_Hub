# Научный хаб ASRP

**[English version](README.md) | Русский**

<div align="center">
<picture><source media="(max-width: 600px)" srcset="docs/assets/visuals/hero-banner-mobile.ru.svg"><img src="docs/assets/visuals/hero-banner.ru.svg" width="100%" alt="Научный хаб ASRP: 14 исследований, три потока, один реестр"></picture>

<details><summary>Описание рисунка</summary>

ПЕРСПЕКТИВНЫЕ НАУЧНО-ИССЛЕДОВАТЕЛЬСКИЕ РАЗРАБОТКИ. ASRP Научный хаб. Одна совокупность исследований ASRP, связанная через три потока. 14 исследований; 5 публичных · 9 приватных; публикаций: 10; DOI журнала: 2.

</details>
</div>

<!-- asrp.memory:passport -->
> **Паспорт:** `ASRP_Research_Hub` · статус `active` · классификация `INTERNAL` · подключён в [ASRP_All_Memory](https://github.com/AdvancedScientificResearchProjects/ASRP_All_Memory) как `sources/research-hub` · машиночитаемый файл: [`metadata.yaml`](./metadata.yaml)

**Хаб-реестр, сшивающий одну совокупность научных работ ASRP на трёх параллельных поверхностях, — многопоточный реестр исследований.**

---

<div align="center">

| Репозиторий | Статус |
|---|---|
| `ASRP_Research_Hub` | АКТИВЕН |

**Организация:** Advanced Scientific Research Projects (ASRP)

[![ASRP](https://img.shields.io/badge/ASRP-Research-blue)](https://github.com/AdvancedScientificResearchProjects)
[![Language](https://img.shields.io/badge/Language-EN%20%7C%20RU-brightgreen)](README.md)
[![Status](https://img.shields.io/badge/Status-Active-success)]()
[![Mode](https://img.shields.io/badge/Mode-Hub-informational)]()

**Часть экосистемы Advanced Scientific Research Projects (ASRP)**

</div>

---

<div align="center">

[![💛 Поддержать нашу работу](https://img.shields.io/badge/💛%20Поддержать-asrp.tech%2Fpatrons-FBBF24?style=for-the-badge)](https://asrp.tech/en/patrons)

> **Если эта работа вам полезна — поддержите нас.** 7 уровней меценатства — от Главного Филантропа до Индивидуального Вкладчика.
>
> **Поддержать:** <https://asrp.tech/en/patrons>
> **Инвестиционные запросы:** _в ожидании — ссылка добавляется при предоставлении_

</div>

---

## Навигация

|   | Раздел | Что внутри | Статус |
|:-:|---|---|---|
| <img src="docs/assets/visuals/icons/overview.svg" width="28" alt=""> | **[Обзор](#обзор)** | Что такое хаб; три потока; честно о текущем состоянии | Доступно |
| <img src="docs/assets/visuals/icons/studies.svg" width="28" alt=""> | **[Реестр исследований](#реестр-исследований)** | 14 репо-исследований: 5 публичных, 9 приватных | Доступно |
| <img src="docs/assets/visuals/icons/publications.svg" width="28" alt=""> | **[Реестр публикаций и отчётов](#реестр-публикаций-и-отчётов)** | DOI-сид статей + отдельные PDF-отчёты | В работе |
| <img src="docs/assets/visuals/icons/families.svg" width="28" alt=""> | **[Семейства исследований](#семейства-исследований)** | Секции по семействам со ссылками на исследования | Доступно |
| <img src="docs/assets/visuals/icons/streams.svg" width="28" alt=""> | **[Потоки (1 · 2 · 3)](#потоки-1--2--3)** | Потоки 1 и 3 активны; Поток 2 запланирован | Смешанный |
| <img src="docs/assets/visuals/icons/team.svg" width="28" alt=""> | **[Исследовательская команда](#исследовательская-команда)** | Руководители программы, науки и технологий | Доступно |
| <img src="docs/assets/visuals/icons/structure.svg" width="28" alt=""> | **[Структура](#структура)** | Дерево папок, субмодули, генерируемые визуалы | Доступно |
| <img src="docs/assets/visuals/icons/security.svg" width="28" alt=""> | **[Безопасность](#безопасность)** | 4-уровневая классификация данных; как сообщить о проблеме | Определено |
| <img src="docs/assets/visuals/icons/ecosystem.svg" width="28" alt=""> | **[Экосистема ASRP](#экосистема-asrp)** | Связанные исследовательские репозитории | Определено |
| <img src="docs/assets/visuals/icons/patent.svg" width="28" alt=""> | **[Патентная связь](#патентная-связь--патентный-портфель)** | Патентные заявки и исследования-основания | Определено |
| <img src="docs/assets/visuals/icons/contact.svg" width="28" alt=""> | **[Контактная информация](#контактная-информация)** | Организация, сайт, эл. почта | Доступно |
| <img src="docs/assets/visuals/icons/disclaimer.svg" width="28" alt=""> | **[Отказ от ответственности](#отказ-от-ответственности)** | Чем хаб не является; как читать ⚠ | Определено |

---

## Обзор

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

Этот README — **навигационный хаб**: две таблицы реестра (Исследования и Публикации и отчёты) —
центральные точки входа; каждое исследование ссылается на свой репозиторий с полным материалом.

**Честно о текущем состоянии.** Из 14 зарегистрированных репозиториев-исследований **5 публичные и 9
приватные (ещё не опубликованы)** — реестр отмечает реальную видимость каждого, поэтому приватная
запись никогда не подаётся как доступная. **Поток 3 подключён** (субмодуль `journal/documents`,
2026-07-19) — БД журнала подтверждена действительно тонкой (9 строк, 2 активные/опубликованные, с DOI),
сверено тремя независимыми способами (прямой экспорт БД, живой сайт, публичный GraphQL API). Поток 2
остаётся **запланированным, не построенным**. Таблица публикаций — верифицированный сид, а не полный список.

---

## Реестр исследований

Поток 1 — 14 репозиториев-исследований GitHub, подключены как git-субмодули в `studies/`.
**Видимость** — реальная текущая видимость каждого репо на GitHub (проверено 2026-12-19). Записи с
отметкой **Приватное — ещё не опубликовано** недоступны публичному читателю; они перечислены, чтобы
был виден охват программы, а не чтобы подразумевать их доступность. Тяжёлые исследования
(`hyperbolic-blood-plasma` ~948 МБ, `hyperbolic-saccharomyces` ~2.4 ГБ) подключены gitlink-указателем —
их байты **не** клонируются при `git clone`.

<picture><source media="(max-width: 600px)" srcset="docs/assets/visuals/study-map-mobile.ru.svg"><img src="docs/assets/visuals/study-map.ru.svg" width="100%" alt="Карта исследований: 14 репозиториев в 8 семействах, с видимостью"></picture>

<details><summary>Описание рисунка</summary>

Карта исследований: 14 репозиториев в 8 семействах. Hyperbolic Field: Сельское хозяйство (публичное), Плазма крови (публичное), Дрожжи (S. cerevisiae) (публичное), Кристалл DAAT (приватное · ещё не опубликовано), Программы эмиттера (приватное · ещё не опубликовано), Платформа (зонтик) (приватное · ещё не опубликовано); UAP / кибернетика: Реверс-инжиниринг UAP (публичное); Квантовые сенсоры: Массив сенсоров QTDSA (публичное); Искусство и сознание: ASRP.art (приватное · ещё не опубликовано, патент KZ 2025/0592.1); GMS / GFS: Система прогнозирования (приватное · ещё не опубликовано, патент KZ 2025/1096.1), Ментальная система (приватное · ещё не опубликовано); Дыхание, клиника: Inspira-X (приватное · ещё не опубликовано, патент KZ 2025/0914.1); Сновидения: Исследование сновидений (приватное · ещё не опубликовано); Нейроинтеграция: ASRP.drift (приватное · ещё не опубликовано, патент KZ 2026/0347.1).

</details>

| # | Исследование · Репо Потока 1 · Видимость · Статус · Главный файл |
|---|---|
| 1 | Hyperbolic Field — сельскохозяйственное<br>[ASRP_&#8203;Hyperbolic_&#8203;Field_&#8203;Agricultural_&#8203;Study](https://github.com/AdvancedScientificResearchProjects/ASRP_Hyperbolic_Field_Agricultural_Study)<br>Публичное · Доступно<br>[`studies/hyperbolic-agricultural`](studies/hyperbolic-agricultural) |
| 2 | Hyperbolic Field — плазма крови<br>[ASRP_&#8203;Hyperbolic_&#8203;Field_&#8203;BloodPlasma_&#8203;Study](https://github.com/AdvancedScientificResearchProjects/ASRP_Hyperbolic_Field_BloodPlasma_Study)<br>Публичное (gitlink, 948 МБ) · Доступно<br>[`studies/hyperbolic-blood-plasma`](studies/hyperbolic-blood-plasma) |
| 3 | Hyperbolic Field — дрожжи *Saccharomyces cerevisiae*<br>[ASRP_&#8203;Hyperbolic_&#8203;Field_&#8203;SaccharomycesCerevisiae_&#8203;Study](https://github.com/AdvancedScientificResearchProjects/ASRP_Hyperbolic_Field_SaccharomycesCerevisiae_Study)<br>Публичное (gitlink, 2.4 ГБ) · Доступно<br>[`studies/hyperbolic-saccharomyces`](studies/hyperbolic-saccharomyces) |
| 4 | Hyperbolic Field — кристалл DAAT<br>[ASRP_&#8203;Hyperbolic_&#8203;Field_&#8203;DAAT_&#8203;Crystal_&#8203;Study](https://github.com/AdvancedScientificResearchProjects/ASRP_Hyperbolic_Field_DAAT_Crystal_Study)<br>**Приватное — ещё не опубликовано** · Доступно<br>[`studies/hyperbolic-daat-crystal`](studies/hyperbolic-daat-crystal) |
| 5 | Реверс-инжиниринг UAP<br>[ASRP_&#8203;UAP_&#8203;Reverse_&#8203;Engineering_&#8203;Study](https://github.com/AdvancedScientificResearchProjects/ASRP_UAP_Reverse_Engineering_Study)<br>Публичное · Доступно<br>[`studies/uap-reverse-engineering`](studies/uap-reverse-engineering) |
| 6 | Квантовый массив сенсоров отклонения времени (QTDSA)<br>[ASRP_&#8203;Quantum-Grade_&#8203;Time_&#8203;Deviation_&#8203;Sensor_&#8203;Array-QTDSA](https://github.com/AdvancedScientificResearchProjects/ASRP_Quantum-Grade_Time_Deviation_Sensor_Array-QTDSA)<br>Публичное · Доступно<br>[`studies/qtdsa`](studies/qtdsa) |
| 7 | Искусство и сознание (ASRP.art)<br>[ASRP_&#8203;Axionetic_&#8203;Sensing_&#8203;Reactions_&#8203;Platform_&#8203;in_&#8203;Art](https://github.com/AdvancedScientificResearchProjects/ASRP_Axionetic_Sensing_Reactions_Platform_in_Art)<br>**Приватное — ещё не опубликовано** · Доступно<br>[`studies/axionetic-art`](studies/axionetic-art) |
| 8 | Hyperbolic Field — программы эмиттера<br>[ASRP_&#8203;Hyperbolic_&#8203;Field_&#8203;Emitter_&#8203;Programs](https://github.com/AdvancedScientificResearchProjects/ASRP_Hyperbolic_Field_Emitter_Programs)<br>**Приватное — ещё не опубликовано** · Запланирован<br>[`studies/hyperbolic-emitter-programs`](studies/hyperbolic-emitter-programs) |
| 9 | Hyperbolic Field — платформа (теоретический зонтик)<br>[ASRP_&#8203;Hyperbolic_&#8203;Field_&#8203;Platform_&#8203;Study](https://github.com/AdvancedScientificResearchProjects/ASRP_Hyperbolic_Field_Platform_Study)<br>**Приватное — ещё не опубликовано** · Запланирован<br>[`studies/hyperbolic-platform`](studies/hyperbolic-platform) |
| 10 | Глобальная система прогнозирования (GFS)<br>[Global_&#8203;Forecasting_&#8203;System_&#8203;Study](https://github.com/AdvancedScientificResearchProjects/Global_Forecasting_System_Study)<br>**Приватное — ещё не опубликовано** · Запланирован<br>[`studies/global-forecasting-system`](studies/global-forecasting-system) |
| 11 | Глобальная ментальная система (GMS)<br>[Global_&#8203;Mental_&#8203;System_&#8203;Study](https://github.com/AdvancedScientificResearchProjects/Global_Mental_System_Study)<br>**Приватное — ещё не опубликовано** · Запланирован<br>[`studies/gms`](studies/gms) |
| 12 | Inspira-X (респираторный анализ)<br>[Inspira-X_&#8203;Study](https://github.com/AdvancedScientificResearchProjects/Inspira-X_Study)<br>**Приватное — ещё не опубликовано** · Запланирован<br>[`studies/inspira-x`](studies/inspira-x) |
| 13 | Исследование сновидений Банченко (фундамент GFS/GMS)<br>[Banchenko_&#8203;Dream_&#8203;Research_&#8203;Study](https://github.com/AdvancedScientificResearchProjects/Banchenko_Dream_Research_Study)<br>**Приватное — ещё не опубликовано** · Запланирован<br>[`studies/banchenko-dream-research`](studies/banchenko-dream-research) |
| 14 | ASRP.drift (ядро нейроинтеграции)<br>[ASRP_&#8203;Drift_&#8203;Study](https://github.com/AdvancedScientificResearchProjects/ASRP_Drift_Study)<br>**Приватное — ещё не опубликовано** · Запланирован<br>[`studies/asrp-drift`](studies/asrp-drift) |

5 публичных · 9 приватных (ещё не опубликованы). Потоки 2 (ResearchGate) и 3 (журнал) ссылаются на те же работы на других поверхностях.

---

## Реестр публикаций и отчётов

Ключ реестра — **DOI (Crossref)**, а не ResearchGate ID — RG блокирует автоматические запросы
(HTTP 403), поэтому RG ID хранятся **только справочно**. Таблица ниже — **верифицированный сид** для
будущего полного списка, а не сам полный список. В `reports/` лежат отдельные PDF для работ, у которых
**нет профильного репозитория** — установленное исключение из правила «хаб не хранит PDF».

| # | Каноническая работа · DOI / журнал · RG ID (справ.) · Дата · Поток 1 · Отчёт |
|---|---|
| 1 | Клиническая валидация Inspira-X (Clinical Validation of Inspira-X)<br>ASRP Science, `10.66082/asrp-2026-001` ⚠<br>*RG ID (справ.):* — · *Дата:* 2026<br>*Поток 1 · Отчёт:* ↔ `studies/inspira-x` (приватное) · Поток 3: <a href="journal/documents/documents/inspira-x"><code>journal/&#8203;documents/&#8203;documents/&#8203;inspira-x</code></a> (приватное) |
| 2 | Обзор BCI-систем и нейроинтерфейсов (технологический обзор)<br>без DOI (технический отчёт)<br>*RG ID (справ.):* 396126506 · *Дата:* 2025-10<br>*Поток 1 · Отчёт:* [`studies/asrp-drift`](studies/asrp-drift) (приватное) · PDF: [`reports/bci-systems-and-neural-interfaces-review/`](reports/bci-systems-and-neural-interfaces-review/) |
| 3 | Архитектурный whitepaper GMS/GFS<br>`10.33140/JIBF.03.01.03` · OSF `osf.io/yq5wt` ⚠<br>*RG ID (справ.):* 388438082 · *Дата:* 2025-01<br>*Поток 1 · Отчёт:* [`studies/global-forecasting-system`](studies/global-forecasting-system/) (приватное) + [`studies/gms`](studies/gms/) (приватное) · PDF: [`reports/gms-gfs-architectural-whitepaper/`](reports/gms-gfs-architectural-whitepaper/) |
| 4 | Диагностика стресса по методу Гривцовой<br>`10.58372/2835-6276.1206` · OSF `osf.io/trbq5` ⚠<br>*RG ID (справ.):* 394039715 · *Дата:* 2024-08<br>*Поток 1 · Отчёт:* PDF: [`reports/grivtsova-stress-diagnostics/`](reports/grivtsova-stress-diagnostics/) |
| 5 | Прогнозирование по «Banchenko-Technology»<br>`10.33425/2690-8077.1119` ⚠<br>*RG ID (справ.):* 381995064 · *Дата:* 2024-07<br>*Поток 1 · Отчёт:* [`studies/global-forecasting-system`](studies/global-forecasting-system/) (приватное) · PDF: [`reports/forecasting-banchenko-technology/`](reports/forecasting-banchenko-technology/) |
| 6 | Методология синхронизации сновидений<br>`10.33140/iimj.02.01.06` · OSF `osf.io/mgpxn`<br>*RG ID (справ.):* 378492219 · *Дата:* 2024-01<br>*Поток 1 · Отчёт:* [`studies/banchenko-dream-research`](studies/banchenko-dream-research/) (приватное) · PDF: [`reports/banchenko-dream-synchronization/`](reports/banchenko-dream-synchronization/) |
| 7 | Финансирование через блокчейн/NFT («Banchenko-Market»)<br>`10.55186/2413046X_2023_8_8_414` ⚠<br>*RG ID (справ.):* 378492156 · *Дата:* 2023-08<br>*Поток 1 · Отчёт:* [`studies/banchenko-dream-research`](studies/banchenko-dream-research/) (приватное) · изображения: [`reports/banchenko-market-nft-funding/`](reports/banchenko-market-nft-funding/) (PDF не хранится) |
| 8 | Индукция осознанных сновидений (алгоритм Банченко)<br>`10.15761/JBN.1000134`<br>*RG ID (справ.):* 370913525 · *Дата:* 2023-03<br>*Поток 1 · Отчёт:* [`studies/banchenko-dream-research`](studies/banchenko-dream-research/) (приватное) · PDF: [`reports/banchenko-lucid-dreaming-induction/`](reports/banchenko-lucid-dreaming-induction/) |
| 9 | Реинкарнация как объект междисциплинарного исследования<br>ASRP Science, `10.66082/asrp-2026-002` ⚠<br>*RG ID (справ.):* — · *Дата:* 2026<br>*Поток 1 · Отчёт:* Поток 3: <a href="journal/documents/documents/reincarnation-interdisciplinary-research"><code>journal/&#8203;documents/&#8203;documents/&#8203;reincarnation-interdisciplinary-research</code></a> (приватное) |
| 10 | Бизнес-модель Банченко (NFT-финансирование)<br>OSF `osf.io/3k7tn`<br>*RG ID (справ.):* — · *Дата:* 2024-06<br>*Поток 1 · Отчёт:* — |

> **⚠ Оговорки (спецификация B2 — помечать, а не утверждать):** строки 1 и 9 изданы через
> **собственный Crossref-импринт ASRP** (`10.66082`) — аффилированного с основателем издателя, это
> **не независимая валидация**; репо исследования строки 1 приватное. Строки 3, 5 и 7 описывают
> **предлагаемые/концептуальные** системы (архитектура GMS/GFS, приписываемая BlackRock система
> прогнозирования, NFT-«Banchenko-Market») — они приведены в том виде, как в цитируемых статьях, и
> **не развёрнуты и не приносят дохода**. Клинические выводы строки 4 приведены так, как в статье, и
> **не перепроверялись ASRP независимо**. RG ID — непроверенная справка. Два исследования
> предварительно зарегистрированы, но ещё не построены: Hyperbolic Field Plants Study и Hyperbolic
> Field Fish Caviar Study (пререгистрация на OSF заявлена на 2026-04-22).

**О происхождении DOI.** В рабочих заметках этого репозитория задокументированы случаи ошибочно
приписанных DOI; два исправления приведены здесь для прозрачности. DOI `10.17605/OSF.IO/P9KHU`
ошибочно приписывался статье GMS/GFS — это OSF-*проект*-DOI, а не статья (реальный DOI —
`10.33140/JIBF.03.01.03`); DOI `10.33425/2690-8077.1119` принадлежит статье о прогнозировании, а не
Inspira-X.

**Снапшот ResearchGate** (Wayback, 2026-07-07 — справочно):
Банченко — 14 публикаций · 3859 прочтений · 10 цитирований; Капустин — 12 публикаций · 3321
прочтение · 6 цитирований; Гривцова — 6 публикаций · 2297 прочтений.

---

## Семейства исследований

Исследования объединяются в тематические семейства. Каждая ссылка открывает репозиторий самого исследования с полным материалом; видимость указана рядом.

### Семейство Hyperbolic Field

Полевые исследования гипотезы «Hyperbolic Field» на биологических субстратах — рост растений/семян, свёртываемость плазмы крови, дрожжи, структура кристалла.

- [`studies/hyperbolic-agricultural`](studies/hyperbolic-agricultural) — публичное
- [`studies/hyperbolic-blood-plasma`](studies/hyperbolic-blood-plasma) — публичное, gitlink 948 МБ
- [`studies/hyperbolic-saccharomyces`](studies/hyperbolic-saccharomyces) — публичное, gitlink 2.4 ГБ
- [`studies/hyperbolic-daat-crystal`](studies/hyperbolic-daat-crystal) — **приватное — ещё не опубликовано**
- [`studies/hyperbolic-emitter-programs`](studies/hyperbolic-emitter-programs) — **приватное — ещё не опубликовано**
- [`studies/hyperbolic-platform`](studies/hyperbolic-platform) — **приватное — ещё не опубликовано** (теоретический зонтик над семейством)

### Линия исследований сновидений (Банченко)

Индукция осознанных сновидений, мнемоническая синхронизация сновидений и экономика рынков трансцендентальных состояний — эмпирический фундамент под GFS/GMS.

- [`studies/banchenko-dream-research`](studies/banchenko-dream-research) — **приватное — ещё не опубликовано**
- Отчёты: [`banchenko-dream-synchronization`](reports/banchenko-dream-synchronization/), [`banchenko-lucid-dreaming-induction`](reports/banchenko-lucid-dreaming-induction/), [`banchenko-market-nft-funding`](reports/banchenko-market-nft-funding/), [`grivtsova-stress-diagnostics`](reports/grivtsova-stress-diagnostics/)

### GMS / ГСП

Глобальная ментальная система и Глобальная система прогнозирования — предлагаемая архитектура «правополушарных технологий» на биологических носителях сознания, ИИ, квантовых вычислениях и блокчейне (см. оговорку ⚠ выше: концептуально, не развёрнуто).

- [`studies/global-forecasting-system`](studies/global-forecasting-system) — **приватное — ещё не опубликовано**
- [`studies/gms`](studies/gms) — **приватное — ещё не опубликовано**
- Отчёт: [`gms-gfs-architectural-whitepaper`](reports/gms-gfs-architectural-whitepaper/)

### Inspira-X

Клиническая работа по анализу дыхания. ⚠ Статья «Clinical Validation» издана через собственный импринт ASRP; репо исследования приватное.

- [`studies/inspira-x`](studies/inspira-x) — **приватное — ещё не опубликовано**

### ASRP.drift (ядро нейроинтеграции)

Центральная платформа нейроинтеграции; технический обзор BCI/нейроинтерфейсов (отчёт №1) написан вокруг неё.

- [`studies/asrp-drift`](studies/asrp-drift) — **приватное — ещё не опубликовано**
- Отчёт: [`bci-systems-and-neural-interfaces-review`](reports/bci-systems-and-neural-interfaces-review/)

### Другие исследования

- [`studies/uap-reverse-engineering`](studies/uap-reverse-engineering) — реверс-инжиниринг UAP — публичное
- [`studies/qtdsa`](studies/qtdsa) — квантовый массив сенсоров отклонения времени — публичное
- [`studies/axionetic-art`](studies/axionetic-art) — ASRP.art, искусство и сознание — **приватное — ещё не опубликовано**
- [`reports/forecasting-banchenko-technology`](reports/forecasting-banchenko-technology/) — прогнозирование по Banchenko-Technology (⚠ атрибуция BlackRock приведена как в статье, независимо не проверена)

### Запланировано, репозитория пока нет

- Исследование растений (Hyperbolic Field Plants Study) — пререгистрация на OSF заявлена на 2026-04-22
- Исследование рыбьей икры (Hyperbolic Field Fish Caviar Study) — пререгистрация на OSF заявлена на 2026-04-22

---

## Потоки (1 · 2 · 3)

<picture><source media="(max-width: 600px)" srcset="docs/assets/visuals/streams-mobile.ru.svg"><img src="docs/assets/visuals/streams.ru.svg" width="100%" alt="Три потока, входящие в хаб-реестр"></picture>

<details><summary>Описание рисунка</summary>

Три потока, один реестр. Хаб связывает одну и ту же работу на трёх поверхностях. Главный ключ — DOI. Поток 1, GitHub-исследования: 14 репо: 5 публичных, 9 приватных (активен); Поток 2, Профили ResearchGate: RG блокирует ботов (HTTP 403) (запланирован · не построен); Поток 3, Журнал asrp.science: 2 активные статьи с DOI (10.66082) (активен). Каждый поток направлен в хаб ASRP\_Research\_Hub (реестр, а не хранилище); хаб ведёт к: Реестр исследований (14 строк · studies/); Реестр публикаций (сид по DOI); Отчёты (7 работ · reports/).

</details>

| Поток | Поверхность | Статус |
|---|---|---|
| **Поток 1** | GitHub-исследования (субмодули `studies/`) | **Активен** — 5 публичных, 9 приватных |
| **Поток 2** | Профили ResearchGate — ручной снапшот, RG блокирует ботов (403) | **Запланирован — не построен** |
| **Поток 3** | Журнал `asrp.science` (DOI-префикс `10.66082`) | **Активен — подключён** (субмодуль `journal/documents`, 2 активные статьи с DOI) |

Поток 3 подключён по состоянию на 2026-07-19: `journal/documents` — субмодуль на
`asrp.science-documents`. БД журнала подтверждена действительно тонкой (9 строк, только 2
опубликованные/активные, с DOI) ещё до построения пайплайна извлечения, затем дважды дополнительно
сверена (живой сайт и публичный GraphQL API `asrp.science/public-graphql`) — все три источника
сходятся. Поток 2 остаётся **ещё не построенным**; в реестре публикаций на него ссылаются только
через RG ID, инфраструктуры `researchgate/` в этом репозитории пока нет.

---

## Исследовательская команда

| ФИО | Роль | Обязанности |
|---|---|---|
| **Банченко Денис** | Директор программы, автор методологии и технологии исследования | Координация проекта, дизайн методологии |
| **Овсянникова Валерия** | Главный биомедицинский инженер (CBE), основатель ASRP | Биомедицинская инженерия |
| **Савельев Иван** | Директор по науке и главный редактор журнала ASRP.science | Научная методология, рецензирование |
| **Капустин Михайло** | Технический директор и директор департамента ИИ и ИТ | Инфраструктура ИИ, ИТ-системы |

> Списки авторов публикаций (с отчествами) приведены по каждой статье в `reports/<slug>/metadata.yaml`. Это публичные авторские подписи, а не персональные контактные данные.

---

## Структура

```
ASRP_Research_Hub/
│
├── README.md                         # Точка входа в хаб (английский)
├── README.ru.md                      # Точка входа в хаб (русский)
├── AGENTS.md                         # Точка входа для агента: что такое хаб; чтение или работа → docs/agents/
├── CLAUDE.md                         # Тонкий загрузчик Claude Code → AGENTS.md
├── CONTRIBUTING.md                   # Как предложить изменение
├── LICENSE                           # Все права защищены; материалы третьих лиц — на своих условиях
├── SECURITY.md                       # Как сообщить о проблеме; что не попадает в репозиторий
├── metadata.yaml                     # Машиночитаемый источник истины
├── .asrp/project.yaml                # Связи с экосистемой ASRP (контур управления, стандарт)
├── .gitmodules                       # Указатели субмодулей Потоков 1 и 3
├── private/                          → ASRP_Research_Hub_Sensitive (закрытый модуль, PRIVATE; не публикуется)
│
├── archive/                          # Байт-в-байт копии файлов до правки формулировок
│
├── docs/agents/                      # READING.md (ответы по реестру) · MAINTAINING.md (изменения реестра)
├── docs/assets/visuals/              # Визуалы README (EN/RU SVG), генерируются из metadata.yaml
├── tools/build_visuals.py            # Генератор визуалов; тема в tools/theme/asrp-dark.json
├── docs/knowledge/                   # Виды знаний (граф, противоречия, карта доказательств…), генерируются
├── tools/build_knowledge_views.py    # Генератор видов знаний; флаг видимости в .asrp/knowledge-views.yaml
│
├── journal/
│   └── documents/                    → asrp.science-documents (ПОТОК 3, ПРИВАТНОЕ; 2 активные статьи с DOI)
│
├── studies/                          # ПОТОК 1 — 14 репо-исследований как git-субмодули (только gitlink-указатели)
│   ├── hyperbolic-agricultural/      → ASRP_Hyperbolic_Field_Agricultural_Study       (ПУБЛИЧНОЕ)
│   ├── hyperbolic-blood-plasma/      → ASRP_Hyperbolic_Field_BloodPlasma_Study        (ПУБЛИЧНОЕ, gitlink 948 МБ, update=none)
│   ├── hyperbolic-saccharomyces/     → ASRP_Hyperbolic_Field_SaccharomycesCerevisiae_Study (ПУБЛИЧНОЕ, gitlink 2.4 ГБ, update=none)
│   ├── hyperbolic-daat-crystal/      → ASRP_Hyperbolic_Field_DAAT_Crystal_Study       (ПРИВАТНОЕ — ещё не опубликовано)
│   ├── uap-reverse-engineering/      → ASRP_UAP_Reverse_Engineering_Study             (ПУБЛИЧНОЕ)
│   ├── qtdsa/                        → ASRP_Quantum-Grade_Time_Deviation_Sensor_Array-QTDSA (ПУБЛИЧНОЕ)
│   ├── axionetic-art/                → ASRP_Axionetic_Sensing_Reactions_Platform_in_Art    (ПРИВАТНОЕ — ещё не опубликовано)
│   ├── hyperbolic-emitter-programs/  → ASRP_Hyperbolic_Field_Emitter_Programs         (ПРИВАТНОЕ — ещё не опубликовано)
│   ├── hyperbolic-platform/          → ASRP_Hyperbolic_Field_Platform_Study           (ПРИВАТНОЕ — ещё не опубликовано)
│   ├── global-forecasting-system/    → Global_Forecasting_System_Study                (ПРИВАТНОЕ — ещё не опубликовано)
│   ├── gms/                          → Global_Mental_System_Study                     (ПРИВАТНОЕ — ещё не опубликовано)
│   ├── inspira-x/                    → Inspira-X_Study                                (ПРИВАТНОЕ — ещё не опубликовано)
│   ├── banchenko-dream-research/     → Banchenko_Dream_Research_Study                 (ПРИВАТНОЕ — ещё не опубликовано)
│   └── asrp-drift/                   → ASRP_Drift_Study                               (ПРИВАТНОЕ — ещё не опубликовано)
│
└── reports/                          # Отдельные PDF для работ БЕЗ профильного репо
    ├── bci-systems-and-neural-interfaces-review/   (8.9 МБ, технический отчёт, без DOI)
    ├── gms-gfs-architectural-whitepaper/           (0.7 МБ, PDF + 5 рисунков)
    ├── forecasting-banchenko-technology/           (2.7 МБ, PDF + 3 рисунка)
    ├── banchenko-dream-synchronization/            (0.9 МБ, PDF + 2 рисунка)
    ├── banchenko-market-nft-funding/               (только рисунки, PDF не хранится)
    ├── banchenko-lucid-dreaming-induction/         (0.8 МБ, PDF + 2 рисунка)
    └── grivtsova-stress-diagnostics/               (3.0 МБ, PDF + 4 рисунка, CC BY 4.0 — см. README отчёта)
```

Все 15 субмодулей (14 исследований Потока 1 + 1 зеркало журнала Потока 3) используют
относительные URL `../<repo>.git`. Два тяжёлых исследования зарегистрированы gitlink-указателем
(`git update-index --cacheinfo`, с `update = none`), поэтому их байты не скачиваются ни при
`git clone`, ни при `git submodule update` без явного `--init` конкретного пути.

---

## Безопасность

Как сообщить о проблеме и что никогда не попадает в репозиторий: [`SECURITY.md`](SECURITY.md).

### Классификация данных

| Уровень | Доступ | Маркировка | Описание |
|---|---|---|---|
| **ПУБЛИЧНЫЙ** | Открытый | ЗЕЛЁНЫЙ | Общая информация |
| **ИССЛЕДОВАТЕЛЬСКИЙ** | Только команда | ЖЁЛТЫЙ | Исследовательские данные |
| **ОГРАНИЧЕННЫЙ** | Основная команда | КРАСНЫЙ | Конфиденциальный анализ |
| **ВНУТРЕННИЙ** | Только директор | ЧЁРНЫЙ | Только обзор уровня директора |

> Этот хаб — ПУБЛИЧНАЯ проекция; полные исходные данные находятся в (приватных)
> репозиториях-исследованиях. Отчёты, содержащие медицинские/физиологические данные конкретного
> человека, **не** публикуются здесь без явного согласия владельца и согласия субъекта.

---

## Экосистема ASRP

<div align="center">

### Связанные исследовательские репозитории

</div>

| Репозиторий | Направление | Ссылка |
|---|---|---|
| **Сельскохозяйственное исследование Hyperbolic Field** | Рост растений и семян | [Просмотр](https://github.com/AdvancedScientificResearchProjects/ASRP_Hyperbolic_Field_Agricultural_Study) |
| **Исследование плазмы крови Hyperbolic Field** | Свёртываемость плазмы | [Просмотр](https://github.com/AdvancedScientificResearchProjects/ASRP_Hyperbolic_Field_BloodPlasma_Study) |
| **Реверс-инжиниринг UAP** | UAP / кибернетика | [Просмотр](https://github.com/AdvancedScientificResearchProjects/ASRP_UAP_Reverse_Engineering_Study) |
| **ASRP.art** | Искусство и сознание | Приватное — ещё не опубликовано |

Машиночитаемые связи с контуром управления ASRP (иерархия агентов, хранилище моделей) и стандартом репозиториев: [`.asrp/project.yaml`](.asrp/project.yaml).

<div align="center">

### Патентная связь · патентный портфель

</div>

| Патент | Заявка | Исследование-основание | Ссылка |
|---|---|---|---|
| **ПНИР.дрифт (ASRP.drift)** | KZ 2026/0347.1 (вх. KZ 413554) | `studies/asrp-drift` | [Просмотр](https://github.com/denisbanchenko/Kazpatent_Advanced_Synchro_Resonance_Platform_For_Deep_Resonant_Patent) |
| **ГСП (GFS)** | KZ 2025/1096.1 | `studies/global-forecasting-system` | [Просмотр](https://github.com/denisbanchenko/Kazpatent_Global_Forecasting_System_Patent) |
| **ПНИР.искусство (ASRP.art)** | KZ 2025/0592.1 | `studies/axionetic-art` | [Просмотр](https://github.com/denisbanchenko/Kazpatent_Axionetic_Sensing_Reactions_Platform_in_Art_Patent) |
| **Inspira-X** | KZ 2025/0914.1 | `studies/inspira-x` | [Просмотр](https://github.com/denisbanchenko/Kazpatent_Inspira-X_Respiratory_Analysis_Patent) |
| **Биофотонная нейродиагностическая система** | KZ 2025/1097.1 | Линия BCI / ЭЭГ-диагностики | [Просмотр](https://github.com/denisbanchenko/Kazpatent_Biophotonic_Neurodiagnostic_System_Patent) |

> Номера заявок с суффиксом `/.` (напр. `KZ 2025/1096.1`) — **предварительные/на рассмотрении**;
> про `KZ 413554` исследование-основание пишет: «KZ 413554 is an application, not a granted patent; its examination status is **not confirmed**» — это заявка, а не выданный патент, статус экспертизы не подтверждён (`studies/asrp-drift/README.md`; `studies/asrp-drift/metadata.yaml`, строка 37, `exam_status: TO VERIFY`). Текущий статус уточняйте в соответствующем репозитории Kazpatent. Исследования, не перечисленные выше, **пока не связаны с патентом**.

---

> **Поддержать:** если эта работа вам полезна — https://asrp.tech/en/patrons

---

## Контактная информация

<div align="center">

### Корпоративные контакты

</div>

| Поле | Значение |
|---|---|
| **Организация** | ТОО «Перспективные Научно-Исследовательские Разработки» (Advanced Scientific Research Projects LLP) |
| **Страна** | Республика Казахстан |
| **Веб-сайт** | [asrp.tech](https://asrp.tech) |
| **Эл. почта** | info@asrp.tech |

| Цель | Контакт |
|---|---|
| **Общие вопросы** | info@asrp.tech |
| **Научное сотрудничество** | info@asrp.tech |
| **Безопасность** | info@asrp.tech — см. [`SECURITY.md`](SECURITY.md) |

---

<div align="center">

## Отказ от ответственности

Этот репозиторий — **реестр и навигационный хаб**, а не рецензируемая публикация как таковая. Он
индексирует работы на границе известной науки, экспериментальных методологий и нестандартных
исследований восприятия/сознания. Все выводы в связанных работах предварительны и подлежат
валидации. Если исследование или система отмечены **приватное / ещё не опубликовано** или
**запланировано** — они недоступны; где утверждение отмечено ⚠, оно приведено по цитируемому
источнику и **не прошло независимую проверку и не реализовано**.

---

**Версия:** 1.1 (структура хаба-реестра; двуязычное разделение на `README.md` / `README.ru.md`)
**Последнее обновление:** декабрь 2026
**Статус:** хаб индексирует 14 исследований (5 публичных, 9 приватных), верифицированный сид публикаций и зеркало Потока 3 journal/documents (2 активные статьи с DOI); Поток 2 остаётся запланированным, не построенным.

---

**ASRP RESEARCH STANDARD v2.1**

</div>
