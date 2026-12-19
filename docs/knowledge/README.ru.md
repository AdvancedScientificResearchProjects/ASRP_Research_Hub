**[English](README.md) | Русский**

[Исследования](../studies/README.ru.md) · [Семейства исследований](../families/README.ru.md) · [Публикации](../publications/README.ru.md) · [Патентные заявки](../patents/README.ru.md) · [Где публикуются исследования ASRP](../streams/README.ru.md) · **Представления знаний** · [Карта сайта](../README.ru.md)

[Научный хаб ASRP](../../README.ru.md) › **Хаб исследований — виды знаний**

# Хаб исследований — виды знаний

Сгенерировано `tools/build_knowledge_views.py` из уголков знаний (ADR-0006). Руками не править.

Видимость: хаб **публичный** — непубличное исследование показано только названием; его выводы, счётчики и утверждения хаба с его участием хранятся в закрытом модуле (ADR-0007 D9).

**Уголки:** 1 / 15 · выводов 344

**Интерактивный граф:** исследования, утверждения, посылки, выводы и источники в одном окне браузера. В git он не хранится: `python3 tools/build_knowledge_graph.py` собирает его в `build/site/knowledge/graph/` (см. [graph/README.ru.md](graph/README.ru.md)).

## 0. Реестр утверждений — одно утверждение, несколько исследований

Из `knowledge/claims.yaml` хаба (ADR-0007 D3).

| утверждение | формулировка | уголки | то же/поддерживают | подрывают | уточняют | лучший уровень | не прошли проверку |
|---|---|---|---|---|---|---|---|
| c-preregistration-did-not-fix-analysis-before-data | Там, где исследования ASRP ссылаются на пререгистрацию, она не показывает, что исходы и анализ были заданы до данных: даты позже данных, зарегистрированные исходы не измерены или отличаются от анализируемых, либо регистрации нет. | 4 | hyperbolic-agricultural, hyperbolic-blood-plasma, hyperbolic-saccharomyces, uap-reverse-engineering |  |  | — |  |
| c-blind-llm-panels-near-chance-on-field-images | Слепые панели LLM, различающие изображения под гиперболическим полем и контроль, дают результат на уровне случая; редкие результаты выше случая - единичные прогоны или один кадр. | 3 | hyperbolic-agricultural, hyperbolic-blood-plasma | hyperbolic-saccharomyces | hyperbolic-agricultural, hyperbolic-blood-plasma | — |  |
| c-blinded-llm-scoring-position-and-orientation-confound | Выше-случайные вердикты слепой vision-LLM по снимкам обработанных и контрольных образцов показывают действие поля. | 3 | hyperbolic-agricultural, hyperbolic-saccharomyces | hyperbolic-agricultural, hyperbolic-blood-plasma, hyperbolic-saccharomyces | hyperbolic-agricultural | — |  |
| c-nominal-p-values-in-pilots-are-uncorrected-or-descriptive | Номинальные p-значения в пилотах ASRP не скорректированы, описательны или посчитаны по зависимым единицам и не могут читаться как проверка гипотез. | 3 | hyperbolic-agricultural, hyperbolic-blood-plasma, hyperbolic-saccharomyces |  | hyperbolic-agricultural | — |  |
| c-smartphone-photo-capture-not-standardised | Фотографии со смартфона или через окуляр, используемые как данные об исходе, не стандартизированы (баланс белого, экспозиция, ракурс, масштаб, время), поэтому различия на снимках могут отражать съёмку, а не воздействие. | 3 | hyperbolic-agricultural, hyperbolic-blood-plasma, hyperbolic-saccharomyces |  |  | — |  |
| c-blind-llm-pick-above-chance-not-evidence-without-randomised-cues | Слепой прогон LLM, выбравший обработанный вариант чаще случайного, не доказывает эффект поля, пока позиция метки, ориентация кадра или текст промпта могут подсказывать ответ. | 2 | hyperbolic-agricultural, hyperbolic-blood-plasma |  | hyperbolic-agricultural, hyperbolic-blood-plasma | — |  |
| c-percipient-sessions-lack-blinding-and-baseline | Сессии с перципиентами (ECP) в исследованиях ASRP - единичные, частично не слепые, со скорингом после раскрытия и без базовой вероятности, поэтому годятся лишь для генерации гипотез. | 2 | hyperbolic-agricultural, uap-reverse-engineering |  |  | — |  |
| c-unblinded-llm-image-analysis-label-primed | Анализ изображений LLM при видимых метках или гипотезе смещается этой информацией в непредсказуемую сторону, поэтому вес имеют только слепые прогоны. | 2 | hyperbolic-agricultural, hyperbolic-blood-plasma |  |  | — |  |

Исследования, связанные общими утверждениями (число утверждений):

```mermaid
graph LR
  hyperbolic_agricultural[hyperbolic-agricultural] ---|7| hyperbolic_blood_plasma[hyperbolic-blood-plasma]
  hyperbolic_agricultural[hyperbolic-agricultural] ---|5| hyperbolic_saccharomyces[hyperbolic-saccharomyces]
  hyperbolic_agricultural[hyperbolic-agricultural] ---|2| uap_reverse_engineering[uap-reverse-engineering]
  hyperbolic_blood_plasma[hyperbolic-blood-plasma] ---|5| hyperbolic_saccharomyces[hyperbolic-saccharomyces]
  hyperbolic_blood_plasma[hyperbolic-blood-plasma] ---|1| uap_reverse_engineering[uap-reverse-engineering]
  hyperbolic_saccharomyces[hyperbolic-saccharomyces] ---|1| uap_reverse_engineering[uap-reverse-engineering]
```

## 1. Граф исследований через общие выводы

Посылки одного уголка, которые опираются на выводы другого.

Нет.

Уголки, которые ссылаются на один источник (DOI).

Нет.

## 2. Противоречия

| вид | что | поддерживают | подрывают |
|---|---|---|---|
| claim | c-blind-llm-panels-near-chance-on-field-images | hyperbolic-agricultural, hyperbolic-blood-plasma | hyperbolic-saccharomyces |
| claim | c-blinded-llm-scoring-position-and-orientation-confound | hyperbolic-agricultural, hyperbolic-saccharomyces | hyperbolic-agricultural, hyperbolic-blood-plasma, hyperbolic-saccharomyces |
| source | 10.15761/jbn.1000134 | research-hub:f-p2-lucid-stress-lucid-algae-methylmercury-neuroprotection, research-hub:f-p2-lucid-stress-lucid-biorhythm-theory-sleep-time-space, research-hub:f-p2-lucid-stress-lucid-blood-tests-did-not-reflect-results, research-hub:f-p2-lucid-stress-lucid-breathing-catecholamines, research-hub:f-p2-lucid-stress-lucid-breathing-pineal-dmt, research-hub:f-p2-lucid-stress-lucid-conclusion-breathing-self-report, research-hub:f-p2-lucid-stress-lucid-conclusion-diet-routine-sleep, research-hub:f-p2-lucid-stress-lucid-conclusion-high-efficiency-subjective, research-hub:f-p2-lucid-stress-lucid-conclusion-hypotheses-indirect-confirmation, research-hub:f-p2-lucid-stress-lucid-conclusion-negative-imagery-acetylcholine, research-hub:f-p2-lucid-stress-lucid-conclusion-prepare-subjects-for-equipment, research-hub:f-p2-lucid-stress-lucid-conclusion-theobromine-partially-proven, research-hub:f-p2-lucid-stress-lucid-december-peak, research-hub:f-p2-lucid-stress-lucid-definition-and-ps-equation, research-hub:f-p2-lucid-stress-lucid-definition-aware-asleep, research-hub:f-p2-lucid-stress-lucid-dropout-11-of-18, research-hub:f-p2-lucid-stress-lucid-exercise-improves-sleep-rem, research-hub:f-p2-lucid-stress-lucid-fluoride-calcification-ubiquitous, research-hub:f-p2-lucid-stress-lucid-hemisphere-sync-exercises, research-hub:f-p2-lucid-stress-lucid-hypothesis-i-pineal-calcification-ability, research-hub:f-p2-lucid-stress-lucid-hypothesis-iii-occipital-blood-flow, research-hub:f-p2-lucid-stress-lucid-hypothesis-ix-reality-checks, research-hub:f-p2-lucid-stress-lucid-hypothesis-v-left-hand-dream-recall, research-hub:f-p2-lucid-stress-lucid-hypothesis-viii-daylight-red-serotonin, research-hub:f-p2-lucid-stress-lucid-hypothesis-x-xi-walking, research-hub:f-p2-lucid-stress-lucid-hypothesis-xii-algorithm-induces-ld, research-hub:f-p2-lucid-stress-lucid-ld-subjective-rem-prolongation, research-hub:f-p2-lucid-stress-lucid-low-sugar-diet-dopamine-opioid, research-hub:f-p2-lucid-stress-lucid-main-group-completers-control-dropouts, research-hub:f-p2-lucid-stress-lucid-more-exercise-more-ld, research-hub:f-p2-lucid-stress-lucid-ninety-percent-better-sleep, research-hub:f-p2-lucid-stress-lucid-no-eeg-limitation, research-hub:f-p2-lucid-stress-lucid-nonparametric-stated, research-hub:f-p2-lucid-stress-lucid-ps-neuron-circuit, research-hub:f-p2-lucid-stress-lucid-pwb-coincidence-claim, research-hub:f-p2-lucid-stress-lucid-pwb-questionnaire-unreported, research-hub:f-p2-lucid-stress-lucid-rapid-preparation-no-training-claim, research-hub:f-p2-lucid-stress-lucid-reality-check-protocol, research-hub:f-p2-lucid-stress-lucid-red-light-melatonin-pineal, research-hub:f-p2-lucid-stress-lucid-sample-18-volunteers, research-hub:f-p2-lucid-stress-lucid-sandyk-pineal-calcification-hallucinations, research-hub:f-p2-lucid-stress-lucid-seven-of-eleven-completed-positive, research-hub:f-p2-lucid-stress-lucid-single-case-blood-test-improvement, research-hub:f-p2-lucid-stress-lucid-subjective-time-techniques, research-hub:f-p2-lucid-stress-lucid-table2-all-seven-reported-ld, research-hub:f-p2-lucid-stress-lucid-theobromine-pineal-restoration, research-hub:f-p2-lucid-stress-lucid-tholey-criteria-no-eeg, research-hub:f-p2-lucid-stress-lucid-two-ld-on-video-no-journal, research-hub:f-p2-lucid-stress-lucid-universal-effectiveness-claim | research-hub:f-p2-lucid-stress-griv-algorithm-validated-claim |
| source | 10.33425/2690-8077.1119 | research-hub:f-p3-forecasting-aladdin-description, research-hub:f-p3-forecasting-aladdin-human-free, research-hub:f-p3-forecasting-asrp-self-citation-16-of-57, research-hub:f-p3-forecasting-beacons-of-time, research-hub:f-p3-forecasting-blackrock-attribution, research-hub:f-p3-forecasting-claim-brain-processes-day-info, research-hub:f-p3-forecasting-claim-needs-verification, research-hub:f-p3-forecasting-cocoa-anecdote, research-hub:f-p3-forecasting-discussion-correlation-demonstrated, research-hub:f-p3-forecasting-dream-burst-jan-2018, research-hub:f-p3-forecasting-dream-bursts-calendar, research-hub:f-p3-forecasting-dream-sample-158, research-hub:f-p3-forecasting-event-intervals-fibonacci, research-hub:f-p3-forecasting-gfs-data-basis, research-hub:f-p3-forecasting-gfs-dominance, research-hub:f-p3-forecasting-gfs-module-designed, research-hub:f-p3-forecasting-hyp-corpora-arenacea, research-hub:f-p3-forecasting-hyp-h-field-antenna, research-hub:f-p3-forecasting-hyp-multidimensional-brain, research-hub:f-p3-forecasting-hyp-superorganism, research-hub:f-p3-forecasting-interval-counts, research-hub:f-p3-forecasting-method-manual-stock-linking, research-hub:f-p3-forecasting-method-matching, research-hub:f-p3-forecasting-method-self-verified-prophecy, research-hub:f-p3-forecasting-own-admit-coincidence, research-hub:f-p3-forecasting-prophecy-world-view, research-hub:f-p3-forecasting-purpose-hypothetical-asrp-basis, research-hub:f-p3-forecasting-reg-claim-direct-impact, research-hub:f-p3-forecasting-reg1-null, research-hub:f-p3-forecasting-reg2-interpretation, research-hub:f-p3-forecasting-reg2-null, research-hub:f-p3-forecasting-table1-n10, research-hub:f-p3-forecasting-vopson-infodynamics | research-hub:f-p3-forecasting-reg2-interpretation |

## 3. Зона поражения

Опровергнутые или отсутствующие выводы, на которые ещё опираются:

| вывод | статус | критичные посылки | прочие посылки | тезисы под угрозой |
|---|---|---|---|---|
| research-hub:f-p1-dream-sync-nft-cell-seven-vs-eight | failed-check |  | research-hub:pr-internal-inconsistency |  |
| research-hub:f-p1-dream-sync-nft-citation-number-mismatch | failed-check |  | research-hub:pr-internal-inconsistency |  |

Выводы, на которые опираются больше всего (топ 25):

| вывод | статус | критичные посылки | прочие посылки | тезисы под угрозой |
|---|---|---|---|---|
| research-hub:f-p3-forecasting-purpose-hypothetical-asrp-basis | stated | research-hub:pr-self-published | research-hub:pr-conceptual-not-deployed, research-hub:pr-programme-claims | research-hub |
| research-hub:f-p1-dream-sync-nft-no-field-measurement | stated | research-hub:pr-no-data-above-e1 | research-hub:pr-mechanism-motivation | research-hub |
| research-hub:f-p1-dream-sync-nft-analysis-window-vs-periods | stated |  | research-hub:pr-internal-inconsistency |  |
| research-hub:f-p1-dream-sync-nft-banchenko-algorithm-effective | stated | research-hub:pr-programme-claims |  | research-hub |
| research-hub:f-p1-dream-sync-nft-caveat-recall-training | proven | research-hub:pr-no-data-above-e1 |  | research-hub |
| research-hub:f-p1-dream-sync-nft-cell-seven-vs-eight | failed-check |  | research-hub:pr-internal-inconsistency |  |
| research-hub:f-p1-dream-sync-nft-citation-number-mismatch | failed-check |  | research-hub:pr-internal-inconsistency |  |
| research-hub:f-p1-dream-sync-nft-claim-whole-group-100pct | stated |  | research-hub:pr-no-data-above-e1 |  |
| research-hub:f-p1-dream-sync-nft-conclusion-sync-affects-content | proven | research-hub:pr-programme-claims |  | research-hub |
| research-hub:f-p1-dream-sync-nft-dna-holographic-plate | proven |  | research-hub:pr-literature-adjacent |  |
| research-hub:f-p1-dream-sync-nft-dreaming-cell-concept | proven |  | research-hub:pr-mechanism-motivation |  |
| research-hub:f-p1-dream-sync-nft-duane-first-eeg | stated | research-hub:pr-literature-adjacent |  | research-hub |
| research-hub:f-p1-dream-sync-nft-em-hypothesis-lucid | proven |  | research-hub:pr-mechanism-motivation |  |
| research-hub:f-p1-dream-sync-nft-group-dreams-lucid-share-fell | stated | research-hub:pr-no-data-above-e1 |  | research-hub |
| research-hub:f-p1-dream-sync-nft-hive-seven-minimum | proven |  | research-hub:pr-mechanism-motivation |  |
| research-hub:f-p1-dream-sync-nft-kox-sympathetic-immune | stated | research-hub:pr-literature-adjacent |  | research-hub |
| research-hub:f-p1-dream-sync-nft-laberge-nagel-occipital | stated | research-hub:pr-literature-adjacent |  | research-hub |
| research-hub:f-p1-dream-sync-nft-ld-not-increased-vs-abstract | stated | research-hub:pr-no-data-above-e1 |  | research-hub |
| research-hub:f-p1-dream-sync-nft-ld-percent-mismatch | stated |  | research-hub:pr-internal-inconsistency |  |
| research-hub:f-p1-dream-sync-nft-limitation-subjects | proven | research-hub:pr-no-data-above-e1 |  | research-hub |
| research-hub:f-p1-dream-sync-nft-literature-gap-co-presence | stated | research-hub:pr-literature-adjacent |  | research-hub |
| research-hub:f-p1-dream-sync-nft-literature-pilots-synchrony | stated | research-hub:pr-literature-adjacent |  | research-hub |
| research-hub:f-p1-dream-sync-nft-literature-teacher-student | stated | research-hub:pr-literature-adjacent |  | research-hub |
| research-hub:f-p1-dream-sync-nft-nft-proposal-not-deployed | stated |  | research-hub:pr-conceptual-not-deployed |  |
| research-hub:f-p1-dream-sync-nft-result-dream-count | proven |  | research-hub:pr-no-data-above-e1 |  |

## 4. Пробелы — на это опираются несколько посылок, но не проверено

Нет.

## 5. Карта силы доказательств

Уровни доказательности (стандарт знаний, §5) — насколько сильно вывод показан, а не верен ли он:

- **E0** — только заявлено; ни один документ не показывает данных.
- **E1** — документ есть; данные не показаны или не воспроизводимы.
- **E2** — показано на наших данных или данных источника; анализ воспроизводим.
- **E3** — показано с предрегистрацией, сделанной до данных.
- **E4** — независимая репликация или документированная внешняя рецензия результата.

Ни один показанный здесь вывод пока не достиг E3 или E4.

| уголок | E0 | E1 | E2 | E3 | E4 | всего | опровергнуто | отрицательных | ядро | не прошли проверку |
|---|---|---|---|---|---|---|---|---|---|---|
| asrp-drift | закрытое исследование — не показано |  |  |  |  |  |  |  |  |  |
| axionetic-art | закрытое исследование — не показано |  |  |  |  |  |  |  |  |  |
| banchenko-dream-research | закрытое исследование — не показано |  |  |  |  |  |  |  |  |  |
| global-forecasting-system | закрытое исследование — не показано |  |  |  |  |  |  |  |  |  |
| gms | закрытое исследование — не показано |  |  |  |  |  |  |  |  |  |
| hyperbolic-agricultural | не начат |  |  |  |  |  |  |  |  |  |
| hyperbolic-blood-plasma | не начат |  |  |  |  |  |  |  |  |  |
| hyperbolic-daat-crystal | закрытое исследование — не показано |  |  |  |  |  |  |  |  |  |
| hyperbolic-emitter-programs | закрытое исследование — не показано |  |  |  |  |  |  |  |  |  |
| hyperbolic-platform | закрытое исследование — не показано |  |  |  |  |  |  |  |  |  |
| hyperbolic-saccharomyces | не начат |  |  |  |  |  |  |  |  |  |
| inspira-x | закрытое исследование — не показано |  |  |  |  |  |  |  |  |  |
| qtdsa | не начат |  |  |  |  |  |  |  |  |  |
| research-hub | 179 | 165 |  |  |  | 344 |  | 42 | 57 | 4 |
| uap-reverse-engineering | не начат |  |  |  |  |  |  |  |  |  |

## 6. Слабые критичные опоры — тезис держится на E0–E1

| уголок | посылка | вывод | уровень | формулировка |
|---|---|---|---|---|
| research-hub | pr-literature-adjacent | research-hub:f-p1-dream-sync-nft-duane-first-eeg | E0 | Статья утверждает, что Дуэйн и Бехрендт первыми одновременно записали ЭЭГ двух человек и нашли корреляции характеристик ЭЭГ двух людей во сне при совместной деятельности. |
| research-hub | pr-literature-adjacent | research-hub:f-p1-dream-sync-nft-kox-sympathetic-immune | E0 | Статья утверждает, что Кокс и др. (2014) анализируют произвольную активацию симпатической нервной системы и ослабление врождённого иммунного ответа у людей, а результаты Вима Хофа подтверждают, что особые методы могут стимулировать парасимпатическую нервную систему. |
| research-hub | pr-literature-adjacent | research-hub:f-p1-dream-sync-nft-laberge-nagel-occipital | E0 | Статья утверждает, что ЛаБерж и Нагель показали повышенную активацию затылочной коры при визуализации сна, способствовавшую осознанию во сне. |
| research-hub | pr-literature-adjacent | research-hub:f-p1-dream-sync-nft-literature-gap-co-presence | E0 | Статья утверждает, что ни одно исследование не изучало фазовую синхронизацию колебательной активности взаимодействующих людей в разных комнатах, поэтому неясно, зависит ли межмозговая фазовая синхронизация от физического присутствия; при этом она цитирует Викстрём (2022) о межмозговой синхронизации без физического присутствия. |
| research-hub | pr-literature-adjacent | research-hub:f-p1-dream-sync-nft-literature-pilots-synchrony | E0 | Статья утверждает, что меры межмозговой синхронизации у пилотов лётных экипажей информативнее для оценки сотрудничества, чем индивидуальные ЭЭГ-характеристики. |
| research-hub | pr-literature-adjacent | research-hub:f-p1-dream-sync-nft-literature-teacher-student | E0 | Статья утверждает, что синхронизация альфа-ЭЭГ между учителем и учениками позволяет предсказывать успешность запоминания учениками. |
| research-hub | pr-literature-adjacent | research-hub:f-p1-dream-sync-nft-voss-gamma-stimulation | E0 | Статья сообщает, что по Фоссу (2014) лобно-височная гамма-активность ЭЭГ связана с осознанным сном без установленной причинности, а стимуляция нижнего гамма-диапазона в REM-сне вызывает самоотражающее осознание во сне, тогда как другие частоты неэффективны. |
| research-hub | pr-literature-adjacent | research-hub:f-p3-forecasting-cardena-report | E1 | Исследование сообщает, что Cardeña (2018) делает вывод: свидетельства существования psi сопоставимы со свидетельствами установленных явлений в психологии и других дисциплинах, хотя консенсуса нет. |
| research-hub | pr-literature-adjacent | research-hub:f-p3-forecasting-mossbridge-report | E1 | Исследование сообщает, что Mossbridge и Radin приводят несколько классов эмпирических свидетельств, ставящих под сомнение допущение о невозможности влияний из будущего, и указывают, что при независимом воспроизведении по заранее зарегистрированным планам последствия были бы глубокими. |
| research-hub | pr-literature-adjacent | research-hub:f-p4-gms-gfs-autoencoders-gans-reconstruct | E1 | Whitepaper утверждает, что автокодировщики и GAN способны реконструировать и моделировать состояния сознания по нейронным паттернам, ссылаясь на обзор GAN в нейровизуализации [45]. |
| research-hub | pr-no-data-above-e1 | research-hub:f-p1-dream-sync-nft-caveat-recall-training | E1 | Сама статья говорит, что потенциальное влияние тренировки запоминания снов и роста дисциплины ведения дневника со временем нельзя исключать как объяснение роста содержания снов. |
| research-hub | pr-no-data-above-e1 | research-hub:f-p1-dream-sync-nft-group-dreams-lucid-share-fell | E1 | Среди снов с участием группы или её членов доля осознанных упала с 20 из 21 в периоде 1 до 10 из 55 в периоде 2, и статья делает вывод, что синхронизация не увеличивает число осознанных снов. |
| research-hub | pr-no-data-above-e1 | research-hub:f-p1-dream-sync-nft-ld-not-increased-vs-abstract | E1 | Статья утверждает, что число осознанных снов не выросло, а в аннотации частота осознанных снов «осталась стабильной», тогда как её собственные числа показывают падение с 62 до 48 и с 0,378 до 0,238 на сон. |
| research-hub | pr-no-data-above-e1 | research-hub:f-p1-dream-sync-nft-limitation-subjects | E1 | Статья указывает единственное ограничение: число испытуемых. |
| research-hub | pr-no-data-above-e1 | research-hub:f-p1-dream-sync-nft-no-field-measurement | E1 | Исследование не измеряло электромагнитных, оптических или ЭЭГ-сигналов; его данные - подсчёты элементов в дневниках снов, поэтому результаты не проверяют обсуждаемые полевые и оптические механизмы. |
| research-hub | pr-no-data-above-e1 | research-hub:f-p2-lucid-stress-lucid-blood-tests-did-not-reflect-results | E1 | Исследование сообщает, что анализы крови на гормоны и общий анализ не отразили последующие результаты исследования. |
| research-hub | pr-no-data-above-e1 | research-hub:f-p2-lucid-stress-lucid-dropout-11-of-18 | E1 | В исследовании сообщается, что 11 участников выбыли до середины эксперимента (нет обязательных анализов, нет контрольных измерений, отказ от практик и диеты, невыполненные задания, пустые дневники); сами авторы отмечают неточности в описании причин выбытия. |
| research-hub | pr-no-data-above-e1 | research-hub:f-p2-lucid-stress-lucid-no-eeg-limitation | E1 | Авторы заявляют, что фазу парадоксального сна регистрирует только ЭЭГ, что ЭЭГ не использовалась и что для подтверждения результатов нужна работа с ЭЭГ. |
| research-hub | pr-no-data-above-e1 | research-hub:f-p2-lucid-stress-lucid-pwb-questionnaire-unreported | E1 | Авторы указывают, что содержание опросника не описано и способ обработки данных не приведён. |
| research-hub | pr-no-data-above-e1 | research-hub:f-p3-forecasting-claim-needs-verification | E1 | Исследование признаёт, что концепция о снах и изменённых состояниях как промежуточной стадии обработки информации мозгом, полезной для ИИ в управлении активами, требует дальнейших исследований и проверки. |
| research-hub | pr-no-data-above-e1 | research-hub:f-p3-forecasting-own-admit-coincidence | E1 | Само исследование утверждает, что совпадения снов с событиями, скорее всего, - результат крайне маловероятных случайностей, которые привлекают внимание главным образом потому, что многие другие предсказания не сбываются и забываются. |
| research-hub | pr-no-data-above-e1 | research-hub:f-p3-forecasting-reg1-null | E1 | В первой регрессии (таблица 2) ни один коэффициент не значим на уровне 0,05: у «Price at the moment» p = 0,323, у признака экспортёр/внутренний рынок p = 0,527, у свободного члена p = 0,097. |
| research-hub | pr-no-data-above-e1 | research-hub:f-p3-forecasting-reg2-null | E1 | Во второй регрессии (таблица 3) ни один из пяти предикторов не значим для «потенциала» из сна: индекс биржи p = 0,788, инфляция p = 0,230, ключевая ставка p = 0,339, политические события p = 0,906, «чёрные лебеди» p = 0,928. |
| research-hub | pr-no-data-above-e1 | research-hub:f-p3-forecasting-table1-n10 | E1 | Таблица 1 исследования с подписью «Data to build a regression model» содержит 10 событий по акциям с датами от 21.12.2022 до 14.08.2023; для каждого указаны «потенциал» из сна (1 или 0) и процентное изменение. |
| research-hub | pr-no-data-above-e1 | research-hub:f-p4-gms-gfs-no-objective-mapping | E1 | Whitepaper признаёт, что сейчас невозможно точно сопоставить какой-либо объективный процесс работе сознания, поэтому исследователи вынуждены обращаться к субъективному отчёту испытуемого. |
| research-hub | pr-no-data-above-e1 | research-hub:f-p4-gms-gfs-no-theory-of-consciousness | E1 | Whitepaper признаёт, что нет чётко сформулированного понимания природы сознания и его связи с человеческим телом. |
| research-hub | pr-no-data-above-e1 | research-hub:f-p4-gms-gfs-raw-data-not-state | E1 | Whitepaper утверждает, что одни лишь сырые данные, собранные с тела человека, нельзя считать эквивалентом состояния сознания. |
| research-hub | pr-programme-claims | research-hub:f-p1-dream-sync-nft-banchenko-algorithm-effective | E0 | Статья утверждает, что алгоритм Банченко показал эффективность в индукции осознанных снов при пользе для здоровья и позволяет быстро подготовить малые и большие группы людей без склонности к осознанным снам. |
| research-hub | pr-programme-claims | research-hub:f-p1-dream-sync-nft-conclusion-sync-affects-content | E1 | Статья делает вывод, что анализ количества и содержания снов за два периода подтверждает влияние синхронизации в бодрствовании на сны, а мемы и тег-мемы, сформированные при синхронизации, проявились во снах. |
| research-hub | pr-programme-claims | research-hub:f-p2-lucid-stress-griv-alternative-to-medication-claim | E0 | Исследование утверждает, что результаты использования созданных записей показывают значимость метода как альтернативы лекарствам и другим терапевтическим процедурам, а система улучшает самоорганизацию, устойчивость к стрессу и сопротивляемость раздражителям. |
| research-hub | pr-programme-claims | research-hub:f-p2-lucid-stress-lucid-hypothesis-xii-algorithm-induces-ld | E0 | Гипотеза XII: систематическое выполнение всех описанных практик («Алгоритм Банченко») приводит к индукции осознанных снов «с очень высокой степенью вероятности», а совокупный эффект - значимый рост частоты осознанных снов в выборке. |
| research-hub | pr-programme-claims | research-hub:f-p2-lucid-stress-lucid-universal-effectiveness-claim | E0 | В аннотации утверждается, что алгоритм Банченко эффективен для людей любых профессий, из любых мест и независимо от состояния здоровья. |
| research-hub | pr-programme-claims | research-hub:f-p3-forecasting-gfs-dominance | E0 | Исследование предсказывает, что Global Forecasting System (GFS), основанная на биологических данных, включая анализ снов, способна превзойти платформу Aladdin компании BlackRock и радикально изменить возможность прогнозировать рыночные, социальные и политические события. |
| research-hub | pr-programme-claims | research-hub:f-p3-forecasting-reg-claim-direct-impact | E0 | Исследование утверждает, что по полученной модели потенциал изменений фондового рынка по сну напрямую влияет на процент фактических изменений (R² = 0,111). |
| research-hub | pr-programme-claims | research-hub:f-p4-gms-gfs-feasibility-demonstrated | E0 | Whitepaper утверждает, что разработанные модули «демонстрируют техническую осуществимость концепции». |
| research-hub | pr-programme-claims | research-hub:f-p4-gms-gfs-results-possibility-demonstrated | E0 | Whitepaper утверждает, что исследование «продемонстрировало и обосновало» возможность системы обмена состояниями сознания и определило подходы к оценке материальной ценности нематериальных состояний. |
| research-hub | pr-self-published | research-hub:f-p2-lucid-stress-griv-algorithm-validated-claim | E0 | Исследование утверждает, что алгоритм Банченко получил валидацию и распространение среди специалистов в стране и за рубежом (ссылка на статью 2023 года об осознанных снах), хотя в самой этой статье результаты названы возможно субъективными и требуются подтверждение по ЭЭГ. |
| research-hub | pr-self-published | research-hub:f-p3-forecasting-asrp-self-citation-16-of-57 | E1 | Из 57 ссылок исследования 16 принадлежат ASRP или написаны Banchenko: 10 интервью ASRP.media (ссылки 20-29), 4 работы Banchenko (ссылки 30-33), публикация Banchenko в прессе (ссылка 41) и фрагмент курса Arcanum 12th (ссылка 56). Подсчёт сделан уголком по списку литературы. |
| research-hub | pr-self-published | research-hub:f-p3-forecasting-purpose-hypothetical-asrp-basis | E1 | Исследование ссылается на предыдущие работы ASRP (алгоритм Banchenko, мнемоническая синхронизация, концепция Global Event Forecasting System, Dream Honeycombs, маркеры Kapustin) как на основу своей цели — определить гипотетическую возможность предсказания событий. |
| research-hub | pr-self-published | research-hub:f-p4-gms-gfs-existing-dream-exchanges | E0 | Whitepaper утверждает, что системы обмена и продажи сновидений уже существуют, и ссылается на собственный препринт [20]. |
| research-hub | pr-self-published | research-hub:f-p5-bci-review-self-independent-group | E0 | Обзор представляет себя как работу независимой научной группы Advanced Scientific Research Projects совместно с Association Sleep Research Projects и называет трёх руководителей проекта (CEO, CBO, CSO). |

## 7. Круговые цитирования — наши выводы на наших работах

| уголок | аффилировано с ASRP или круговое | из выводов |
|---|---|---|
| research-hub | 344 | 344 |

Из 344 таких выводов 57 держат КРИТИЧНУЮ посылку (полный список: [views.json](views.json)):

| вывод | аффилировано с ASRP | круговое | независимых источников | опираются |
|---|---|---|---|---|
| research-hub:f-p1-dream-sync-nft-banchenko-algorithm-effective | yes | no |  | research-hub:pr-programme-claims |
| research-hub:f-p1-dream-sync-nft-caveat-recall-training | yes | no |  | research-hub:pr-no-data-above-e1 |
| research-hub:f-p1-dream-sync-nft-claim-whole-group-100pct | yes | no |  | research-hub:pr-no-data-above-e1 |
| research-hub:f-p1-dream-sync-nft-conclusion-sync-affects-content | yes | no |  | research-hub:pr-programme-claims |
| research-hub:f-p1-dream-sync-nft-dna-holographic-plate | yes | no |  | research-hub:pr-literature-adjacent |
| research-hub:f-p1-dream-sync-nft-duane-first-eeg | yes | no |  | research-hub:pr-literature-adjacent |
| research-hub:f-p1-dream-sync-nft-group-dreams-lucid-share-fell | yes | no |  | research-hub:pr-no-data-above-e1 |
| research-hub:f-p1-dream-sync-nft-kox-sympathetic-immune | yes | no |  | research-hub:pr-literature-adjacent |
| research-hub:f-p1-dream-sync-nft-laberge-nagel-occipital | yes | no |  | research-hub:pr-literature-adjacent |
| research-hub:f-p1-dream-sync-nft-ld-not-increased-vs-abstract | yes | no |  | research-hub:pr-no-data-above-e1 |
| research-hub:f-p1-dream-sync-nft-limitation-subjects | yes | no |  | research-hub:pr-no-data-above-e1 |
| research-hub:f-p1-dream-sync-nft-literature-gap-co-presence | yes | no |  | research-hub:pr-literature-adjacent |
| research-hub:f-p1-dream-sync-nft-literature-pilots-synchrony | yes | no |  | research-hub:pr-literature-adjacent |
| research-hub:f-p1-dream-sync-nft-literature-teacher-student | yes | no |  | research-hub:pr-literature-adjacent |
| research-hub:f-p1-dream-sync-nft-no-field-measurement | yes | no |  | research-hub:pr-mechanism-motivation, research-hub:pr-no-data-above-e1 |
| research-hub:f-p1-dream-sync-nft-result-dream-count | yes | no |  | research-hub:pr-no-data-above-e1 |
| research-hub:f-p1-dream-sync-nft-result-group-dreams | yes | no |  | research-hub:pr-no-data-above-e1 |
| research-hub:f-p1-dream-sync-nft-result-whole-group-ratio | yes | no |  | research-hub:pr-no-data-above-e1 |
| research-hub:f-p1-dream-sync-nft-voss-gamma-stimulation | yes | no |  | research-hub:pr-literature-adjacent |
| research-hub:f-p2-lucid-stress-griv-algorithm-validated-claim | yes | yes |  | research-hub:pr-self-published |
| research-hub:f-p2-lucid-stress-griv-alternative-to-medication-claim | yes | unknown |  | research-hub:pr-programme-claims |
| research-hub:f-p2-lucid-stress-griv-effect-normalised-after-one-month | yes | unknown |  | research-hub:pr-no-data-above-e1 |
| research-hub:f-p2-lucid-stress-griv-universality-of-method | yes | unknown |  | research-hub:pr-no-data-above-e1 |
| research-hub:f-p2-lucid-stress-lucid-blood-tests-did-not-reflect-results | yes | unknown |  | research-hub:pr-no-data-above-e1 |
| research-hub:f-p2-lucid-stress-lucid-dropout-11-of-18 | yes | unknown |  | research-hub:pr-no-data-above-e1 |
| research-hub:f-p2-lucid-stress-lucid-hypothesis-xii-algorithm-induces-ld | yes | unknown |  | research-hub:pr-programme-claims |
| research-hub:f-p2-lucid-stress-lucid-no-eeg-limitation | yes | unknown |  | research-hub:pr-no-data-above-e1 |
| research-hub:f-p2-lucid-stress-lucid-pwb-coincidence-claim | yes | unknown |  | research-hub:pr-no-data-above-e1 |
| research-hub:f-p2-lucid-stress-lucid-pwb-questionnaire-unreported | yes | unknown |  | research-hub:pr-no-data-above-e1 |
| research-hub:f-p2-lucid-stress-lucid-seven-of-eleven-completed-positive | yes | unknown |  | research-hub:pr-no-data-above-e1 |
| research-hub:f-p2-lucid-stress-lucid-universal-effectiveness-claim | yes | unknown |  | research-hub:pr-programme-claims |
| research-hub:f-p3-forecasting-asrp-self-citation-16-of-57 | yes | yes |  | research-hub:pr-self-published |
| research-hub:f-p3-forecasting-bem-meta-report | yes | no | 1 | research-hub:pr-literature-adjacent |
| research-hub:f-p3-forecasting-cardena-report | yes | no | 1 | research-hub:pr-literature-adjacent |
| research-hub:f-p3-forecasting-claim-needs-verification | yes | no | 1 | research-hub:pr-no-data-above-e1 |
| research-hub:f-p3-forecasting-discussion-correlation-demonstrated | yes | no | 1 | research-hub:pr-no-data-above-e1 |
| research-hub:f-p3-forecasting-gfs-dominance | yes | no | 1 | research-hub:pr-programme-claims |
| research-hub:f-p3-forecasting-hyp-multidimensional-brain | yes | no | 1 | research-hub:pr-literature-adjacent |
| research-hub:f-p3-forecasting-interval-counts | yes | no | 1 | research-hub:pr-no-data-above-e1 |
| research-hub:f-p3-forecasting-mossbridge-report | yes | no | 1 | research-hub:pr-literature-adjacent |
| research-hub:f-p3-forecasting-own-admit-coincidence | yes | no | 1 | research-hub:pr-no-data-above-e1 |
| research-hub:f-p3-forecasting-purpose-hypothetical-asrp-basis | yes | yes |  | research-hub:pr-conceptual-not-deployed, research-hub:pr-programme-claims, research-hub:pr-self-published |
| research-hub:f-p3-forecasting-reg-claim-direct-impact | yes | no | 1 | research-hub:pr-programme-claims |
| research-hub:f-p3-forecasting-reg1-null | yes | no | 1 | research-hub:pr-no-data-above-e1 |
| research-hub:f-p3-forecasting-reg2-null | yes | no | 1 | research-hub:pr-no-data-above-e1 |
| research-hub:f-p3-forecasting-table1-n10 | yes | no | 1 | research-hub:pr-no-data-above-e1 |
| research-hub:f-p3-forecasting-vopson-infodynamics | yes | no | 1 | research-hub:pr-literature-adjacent |
| research-hub:f-p4-gms-gfs-autoencoders-gans-reconstruct | yes | no |  | research-hub:pr-literature-adjacent |
| research-hub:f-p4-gms-gfs-existing-dream-exchanges | yes | yes |  | research-hub:pr-self-published |
| research-hub:f-p4-gms-gfs-feasibility-demonstrated | yes | yes |  | research-hub:pr-programme-claims |
| research-hub:f-p4-gms-gfs-no-objective-mapping | yes | no |  | research-hub:pr-no-data-above-e1 |
| research-hub:f-p4-gms-gfs-no-theory-of-consciousness | yes | no |  | research-hub:pr-no-data-above-e1 |
| research-hub:f-p4-gms-gfs-orch-or-premise | yes | no |  | research-hub:pr-literature-adjacent |
| research-hub:f-p4-gms-gfs-raw-data-not-state | yes | no |  | research-hub:pr-no-data-above-e1 |
| research-hub:f-p4-gms-gfs-results-possibility-demonstrated | yes | yes |  | research-hub:pr-programme-claims |
| research-hub:f-p4-gms-gfs-rnn-lucid-onset-prediction | yes | no |  | research-hub:pr-literature-adjacent |
| research-hub:f-p5-bci-review-self-independent-group | yes | no |  | research-hub:pr-self-published |

## 8. Лента изменений

Изменения статусов с прошлой сборки: [changes.md](changes.md).

## 9. Устаревшее — не перепроверено больше 365 дней

Нет.

## 10. Что можно говорить вовне

Нет.


---

↑ [Карта сайта](../README.ru.md)

[↑ Наверх](#) · [Научный хаб ASRP](../../README.ru.md) · [Карта сайта](../README.ru.md)
