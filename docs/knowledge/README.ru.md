**[English](README.md) | Русский**

[Исследования](../studies/README.ru.md) · [Семейства исследований](../families/README.ru.md) · [Публикации](../publications/README.ru.md) · [Патентные заявки](../patents/README.ru.md) · [Где публикуются исследования ASRP](../streams/README.ru.md) · **Представления знаний** · [Карта сайта](../README.ru.md)

[Научный хаб ASRP](../../README.ru.md) › **Хаб исследований — виды знаний**

# Хаб исследований — виды знаний

Сгенерировано `tools/build_knowledge_views.py` из уголков знаний (ADR-0006). Руками не править.

Видимость: хаб **публичный** — непубличное исследование показано только названием; его выводы, счётчики и утверждения хаба с его участием хранятся в закрытом модуле (ADR-0007 D9).

**Уголки:** 6 / 15 · выводов 1663

**Интерактивный граф:** исследования, утверждения, посылки, выводы и источники в одном окне браузера. В git он не хранится: `python3 tools/build_knowledge_graph.py` собирает его в `build/site/knowledge/graph/` (см. [graph/README.ru.md](graph/README.ru.md)).

## 0. Реестр утверждений — одно утверждение, несколько исследований

Из `knowledge/claims.yaml` хаба (ADR-0007 D3).

| утверждение | формулировка | уголки | то же/поддерживают | подрывают | уточняют | лучший уровень | не прошли проверку |
|---|---|---|---|---|---|---|---|
| c-preregistration-did-not-fix-analysis-before-data | Там, где исследования ASRP ссылаются на пререгистрацию, она не показывает, что исходы и анализ были заданы до данных: даты позже данных, зарегистрированные исходы не измерены или отличаются от анализируемых, либо регистрации нет. | 4 | hyperbolic-agricultural, hyperbolic-blood-plasma, hyperbolic-saccharomyces, uap-reverse-engineering |  |  | E1 |  |
| c-blind-llm-panels-near-chance-on-field-images | Слепые панели LLM, различающие изображения под гиперболическим полем и контроль, в основном дают результат на уровне случая или близко к нему. Результаты выше случая — это единичные прогоны, один кадр либо пакетная серия из отчёта по плазме крови (по 3 прогона на модель: канал 19 выбран в 7 из 15 вердиктов у GPT-5 и в 8 из 15 у Perplexity при базовом уровне 33 %); сам отчёт считает выборку слишком малой для проверки значимости, а канал 19 всегда был образцом B. | 3 | hyperbolic-agricultural, hyperbolic-blood-plasma |  | hyperbolic-agricultural, hyperbolic-blood-plasma, hyperbolic-saccharomyces | E2 | 1 |
| c-blinded-llm-scoring-position-and-orientation-confound | Вердикты слепой vision-LLM выше случайного по снимкам обработанных и контрольных образцов сами по себе не показывают действия поля: при постоянной разметке буквами, единственном семействе моделей или единственном кадре остаются возможны другие объяснения. | 3 | hyperbolic-agricultural, hyperbolic-blood-plasma, hyperbolic-saccharomyces |  | hyperbolic-agricultural | E2 | 1 |
| c-nominal-p-values-in-pilots-are-uncorrected-or-descriptive | Номинальные p-значения в пилотах ASRP не скорректированы, описательны или посчитаны по зависимым единицам и не могут читаться как проверка гипотез. | 3 | hyperbolic-agricultural, hyperbolic-blood-plasma, hyperbolic-saccharomyces |  | hyperbolic-agricultural | E2 |  |
| c-smartphone-photo-capture-not-standardised | Фотографии со смартфона или через окуляр, используемые как данные об исходе, не стандартизированы (баланс белого, экспозиция, ракурс, масштаб, время), поэтому различия на снимках могут отражать съёмку, а не воздействие. | 3 | hyperbolic-agricultural, hyperbolic-blood-plasma, hyperbolic-saccharomyces |  | hyperbolic-blood-plasma | E1 | 1 |
| c-blind-llm-pick-above-chance-not-evidence-without-randomised-cues | Слепой прогон LLM, выбравший обработанный вариант чаще случайного, не доказывает эффект поля, пока позиция метки, ориентация кадра или текст промпта могут подсказывать ответ. | 2 | hyperbolic-agricultural, hyperbolic-blood-plasma |  | hyperbolic-agricultural | E2 |  |
| c-percipient-sessions-lack-blinding-and-baseline | Сеансы с перципиентами (ECP) в исследовании UAP (2026-04-04: ослепление нарушено у двух из трёх перципиентов, скоринг после раскрытия, базовая вероятность не вычислена) и в исследовании растений (2026-06-30: слепой, но коды присвоены исследователем постфактум и объективной метрики нет) годятся лишь для генерации гипотез. Не охвачен слепой опрос из статьи ASRP 003 (DOI 10.66082/asrp-2026-003): у него был объективный ключ, а результат оказался на уровне случайности (6 верных из 10, один перципиент, p ≈ 0,38). | 2 | hyperbolic-agricultural, uap-reverse-engineering |  |  | E1 |  |
| c-unblinded-llm-image-analysis-label-primed | Анализ изображений LLM при видимых метках или гипотезе смещается этой информацией в непредсказуемую сторону, поэтому вес имеют только слепые прогоны. | 2 | hyperbolic-agricultural, hyperbolic-blood-plasma |  |  | E1 |  |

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

| уголок A | уголок B | общих DOI |
|---|---|---|
| hyperbolic-agricultural | hyperbolic-saccharomyces | 1 |
| hyperbolic-blood-plasma | hyperbolic-saccharomyces | 1 |

## 2. Противоречия

| вид | что | поддерживают | подрывают |
|---|---|---|---|
| premise | uap-reverse-engineering:f-dubna-element115-refs-kz-no-evidence | uap-reverse-engineering | uap-reverse-engineering |
| premise | uap-reverse-engineering:f-gershtein-osint-people-corporate-corp-fuel-loop-no-pipeline | uap-reverse-engineering | uap-reverse-engineering |
| source | 10.1016/j.paerosci.2025.101097 | uap-reverse-engineering:f-dubna-element115-refs-knuth-2025-ubatuba, uap-reverse-engineering:f-uap-publications-corpus-condon-paradox-summary-vs-cases, uap-reverse-engineering:f-uap-publications-corpus-condon-report-null-conclusion, uap-reverse-engineering:f-uap-publications-corpus-geipan-lineage-gepan-sepra-geipan, uap-reverse-engineering:f-uap-publications-corpus-hessdalen-lights-measurable-magnetic-radar, uap-reverse-engineering:f-uap-publications-corpus-knuth-2025-author-count-33-vs-34, uap-reverse-engineering:f-uap-publications-corpus-knuth-2025-preprint-status-vs-peer-review-claim, uap-reverse-engineering:f-uap-publications-corpus-knuth-2025-review-scope-not-american, uap-reverse-engineering:f-uap-publications-corpus-knuth-2025-uap-active-near-nuclear-sites, uap-reverse-engineering:f-uap-publications-corpus-knuth-2025-ubatuba-physical-evidence-terrestrial, uap-reverse-engineering:f-uap-publications-corpus-nolan-2022-council-bluffs-isotopes-terrestrial, uap-reverse-engineering:f-uap-publications-corpus-nolan-2022-ms-sims-legitimate-aerospace-forensics, uap-reverse-engineering:f-uap-publications-corpus-powell-2022-austin-lab-mg-error, uap-reverse-engineering:f-uap-publications-corpus-powell-2022-ubatuba-mg-isotopes-terrestrial | uap-reverse-engineering:f-uap-publications-corpus-hessdalen-project-start-1981-vs-1984, uap-reverse-engineering:f-uap-publications-corpus-knuth-2025-author-count-33-vs-34 |
| source | 10.1038/s41592-025-02595-5 | hyperbolic-saccharomyces:f-p5-notes-pseudorep-stringer2025cellpose3-oneclick, hyperbolic-saccharomyces:f-p6-methods-fulltext-cp3-conservative-quantify-raw, hyperbolic-saccharomyces:f-p6-methods-fulltext-cp3-cyto2-trained-on-cellpose-dataset-only, hyperbolic-saccharomyces:f-p6-methods-fulltext-cp3-denoiser-invention-risk, hyperbolic-saccharomyces:f-p6-methods-fulltext-cp3-diameter-30px-resize, hyperbolic-saccharomyces:f-p6-methods-fulltext-cp3-gain-measured-at-halved-ap, hyperbolic-saccharomyces:f-p6-methods-fulltext-cp3-liberal-needs-control-images, hyperbolic-saccharomyces:f-p6-methods-fulltext-cp3-no-hallucination-evidence, hyperbolic-saccharomyces:f-p6-methods-fulltext-cp3-ood-generalisation-limited, hyperbolic-saccharomyces:f-p6-methods-fulltext-cp3-optimises-segmentation-not-pixels, hyperbolic-saccharomyces:f-p6-methods-fulltext-cp3-training-collection-includes-yeast, hyperbolic-saccharomyces:f-p6-methods-fulltext-cp3-training-degradations-three-types | hyperbolic-saccharomyces:f-p5-notes-pseudorep-stringer2025cellpose3-study-overstated |
| source | 10.1038/s41598-025-21620-3 | uap-reverse-engineering:f-uap-publications-corpus-audit-pooled-124-tests-vs-at-least-124, uap-reverse-engineering:f-uap-publications-corpus-bruehl-bonferroni-critique-not-computed, uap-reverse-engineering:f-uap-publications-corpus-bruehl-no-causal-claim, uap-reverse-engineering:f-uap-publications-corpus-bruehl-nuclear-tests-pooled-no-spatial, uap-reverse-engineering:f-uap-publications-corpus-bruehl-nuclear-uap-count, uap-reverse-engineering:f-uap-publications-corpus-bruehl-prosaic-explanations-argued-against, uap-reverse-engineering:f-uap-publications-corpus-bruehl-transients-nuclear, uap-reverse-engineering:f-uap-publications-corpus-bruehl-transients-uap-count | uap-reverse-engineering:f-uap-publications-corpus-audit-pooled-124-tests-vs-at-least-124, uap-reverse-engineering:f-uap-publications-corpus-bruehl-prosaic-explanations-argued-against |
| source | 10.1088/1674-1137/abddae | uap-reverse-engineering:f-dubna-element115-refs-kz-no-natural-115, uap-reverse-engineering:f-dubna-element115-refs-nolan-2022-verdict, uap-reverse-engineering:f-dubna-element115-refs-nubase-2020-286nh-289fl, uap-reverse-engineering:f-dubna-element115-refs-nubase-2020-287mc, uap-reverse-engineering:f-dubna-element115-refs-nubase-2020-288mc, uap-reverse-engineering:f-dubna-element115-refs-nubase-2020-289mc, uap-reverse-engineering:f-dubna-element115-refs-nubase-2020-290mc, uap-reverse-engineering:f-dubna-element115-refs-nubase-2020-290nh-290fl, uap-reverse-engineering:f-dubna-element115-refs-oganessian-2010-220ms, uap-reverse-engineering:f-lazar-chernobrov-core-lazar-220ms-upper-bound-understated, uap-reverse-engineering:f-lazar-chernobrov-core-lazar-all-moscovium-isotopes-short-lived | uap-reverse-engineering:f-dubna-element115-refs-interview-lifetime-1s, uap-reverse-engineering:f-lazar-chernobrov-core-lazar-220ms-upper-bound-understated |
| source | 10.1103/physrevc.87.014302 | uap-reverse-engineering:f-dubna-element115-refs-oganessian-2013-rerun | uap-reverse-engineering:f-dubna-element115-refs-shef-first-dozens-claim |
| source | 10.1103/physrevlett.111.112502 | uap-reverse-engineering:f-dubna-element115-refs-rudolph-2013-replication | uap-reverse-engineering:f-dubna-element115-refs-shef-first-dozens-claim |
| source | 10.15252/msb.20145513 | hyperbolic-saccharomyces:f-p5-notes-pseudorep-schmidtglenewinkel2014-decoupling, hyperbolic-saccharomyces:f-p5-notes-pseudorep-schmidtglenewinkel2014-wildtype | hyperbolic-saccharomyces:f-p5-notes-pseudorep-schmidtglenewinkel2014-study-overstated |
| source | 10.15761/jbn.1000134 | research-hub:f-p2-lucid-stress-lucid-algae-methylmercury-neuroprotection, research-hub:f-p2-lucid-stress-lucid-biorhythm-theory-sleep-time-space, research-hub:f-p2-lucid-stress-lucid-blood-tests-did-not-reflect-results, research-hub:f-p2-lucid-stress-lucid-breathing-catecholamines, research-hub:f-p2-lucid-stress-lucid-breathing-pineal-dmt, research-hub:f-p2-lucid-stress-lucid-conclusion-breathing-self-report, research-hub:f-p2-lucid-stress-lucid-conclusion-diet-routine-sleep, research-hub:f-p2-lucid-stress-lucid-conclusion-high-efficiency-subjective, research-hub:f-p2-lucid-stress-lucid-conclusion-hypotheses-indirect-confirmation, research-hub:f-p2-lucid-stress-lucid-conclusion-negative-imagery-acetylcholine, research-hub:f-p2-lucid-stress-lucid-conclusion-prepare-subjects-for-equipment, research-hub:f-p2-lucid-stress-lucid-conclusion-theobromine-partially-proven, research-hub:f-p2-lucid-stress-lucid-december-peak, research-hub:f-p2-lucid-stress-lucid-definition-and-ps-equation, research-hub:f-p2-lucid-stress-lucid-definition-aware-asleep, research-hub:f-p2-lucid-stress-lucid-dropout-11-of-18, research-hub:f-p2-lucid-stress-lucid-exercise-improves-sleep-rem, research-hub:f-p2-lucid-stress-lucid-fluoride-calcification-ubiquitous, research-hub:f-p2-lucid-stress-lucid-hemisphere-sync-exercises, research-hub:f-p2-lucid-stress-lucid-hypothesis-i-pineal-calcification-ability, research-hub:f-p2-lucid-stress-lucid-hypothesis-iii-occipital-blood-flow, research-hub:f-p2-lucid-stress-lucid-hypothesis-ix-reality-checks, research-hub:f-p2-lucid-stress-lucid-hypothesis-v-left-hand-dream-recall, research-hub:f-p2-lucid-stress-lucid-hypothesis-viii-daylight-red-serotonin, research-hub:f-p2-lucid-stress-lucid-hypothesis-x-xi-walking, research-hub:f-p2-lucid-stress-lucid-hypothesis-xii-algorithm-induces-ld, research-hub:f-p2-lucid-stress-lucid-ld-subjective-rem-prolongation, research-hub:f-p2-lucid-stress-lucid-low-sugar-diet-dopamine-opioid, research-hub:f-p2-lucid-stress-lucid-main-group-completers-control-dropouts, research-hub:f-p2-lucid-stress-lucid-more-exercise-more-ld, research-hub:f-p2-lucid-stress-lucid-ninety-percent-better-sleep, research-hub:f-p2-lucid-stress-lucid-no-eeg-limitation, research-hub:f-p2-lucid-stress-lucid-nonparametric-stated, research-hub:f-p2-lucid-stress-lucid-ps-neuron-circuit, research-hub:f-p2-lucid-stress-lucid-pwb-coincidence-claim, research-hub:f-p2-lucid-stress-lucid-pwb-questionnaire-unreported, research-hub:f-p2-lucid-stress-lucid-rapid-preparation-no-training-claim, research-hub:f-p2-lucid-stress-lucid-reality-check-protocol, research-hub:f-p2-lucid-stress-lucid-red-light-melatonin-pineal, research-hub:f-p2-lucid-stress-lucid-sample-18-volunteers, research-hub:f-p2-lucid-stress-lucid-sandyk-pineal-calcification-hallucinations, research-hub:f-p2-lucid-stress-lucid-seven-of-eleven-completed-positive, research-hub:f-p2-lucid-stress-lucid-single-case-blood-test-improvement, research-hub:f-p2-lucid-stress-lucid-subjective-time-techniques, research-hub:f-p2-lucid-stress-lucid-table2-all-seven-reported-ld, research-hub:f-p2-lucid-stress-lucid-theobromine-pineal-restoration, research-hub:f-p2-lucid-stress-lucid-tholey-criteria-no-eeg, research-hub:f-p2-lucid-stress-lucid-two-ld-on-video-no-journal, research-hub:f-p2-lucid-stress-lucid-universal-effectiveness-claim | research-hub:f-p2-lucid-stress-griv-algorithm-validated-claim |
| source | 10.31275/20222415 | uap-reverse-engineering:f-dubna-element115-refs-powell-2022-ubatuba, uap-reverse-engineering:f-uap-publications-corpus-powell-2022-austin-lab-mg-error, uap-reverse-engineering:f-uap-publications-corpus-powell-2022-catalog-grey-literature-vs-journal, uap-reverse-engineering:f-uap-publications-corpus-powell-2022-colorado-26mg-erroneous, uap-reverse-engineering:f-uap-publications-corpus-powell-2022-custody-chain-breaks, uap-reverse-engineering:f-uap-publications-corpus-powell-2022-high-purity-mg-strontium, uap-reverse-engineering:f-uap-publications-corpus-powell-2022-isotope-ratio-cannot-prove-origin, uap-reverse-engineering:f-uap-publications-corpus-powell-2022-study-prior-analyses-terrestrial-crosscheck, uap-reverse-engineering:f-uap-publications-corpus-powell-2022-trace-elements-labs-disagree, uap-reverse-engineering:f-uap-publications-corpus-powell-2022-ubatuba-mg-isotopes-terrestrial | uap-reverse-engineering:f-uap-publications-corpus-powell-2022-catalog-grey-literature-vs-journal |
| source | 10.33425/2690-8077.1119 | research-hub:f-p3-forecasting-aladdin-description, research-hub:f-p3-forecasting-aladdin-human-free, research-hub:f-p3-forecasting-asrp-self-citation-16-of-57, research-hub:f-p3-forecasting-beacons-of-time, research-hub:f-p3-forecasting-blackrock-attribution, research-hub:f-p3-forecasting-claim-brain-processes-day-info, research-hub:f-p3-forecasting-claim-needs-verification, research-hub:f-p3-forecasting-cocoa-anecdote, research-hub:f-p3-forecasting-discussion-correlation-demonstrated, research-hub:f-p3-forecasting-dream-burst-jan-2018, research-hub:f-p3-forecasting-dream-bursts-calendar, research-hub:f-p3-forecasting-dream-sample-158, research-hub:f-p3-forecasting-event-intervals-fibonacci, research-hub:f-p3-forecasting-gfs-data-basis, research-hub:f-p3-forecasting-gfs-dominance, research-hub:f-p3-forecasting-gfs-module-designed, research-hub:f-p3-forecasting-hyp-corpora-arenacea, research-hub:f-p3-forecasting-hyp-h-field-antenna, research-hub:f-p3-forecasting-hyp-multidimensional-brain, research-hub:f-p3-forecasting-hyp-superorganism, research-hub:f-p3-forecasting-interval-counts, research-hub:f-p3-forecasting-method-manual-stock-linking, research-hub:f-p3-forecasting-method-matching, research-hub:f-p3-forecasting-method-self-verified-prophecy, research-hub:f-p3-forecasting-own-admit-coincidence, research-hub:f-p3-forecasting-prophecy-world-view, research-hub:f-p3-forecasting-purpose-hypothetical-asrp-basis, research-hub:f-p3-forecasting-reg-claim-direct-impact, research-hub:f-p3-forecasting-reg1-null, research-hub:f-p3-forecasting-reg2-interpretation, research-hub:f-p3-forecasting-reg2-null, research-hub:f-p3-forecasting-table1-n10, research-hub:f-p3-forecasting-vopson-infodynamics | research-hub:f-p3-forecasting-reg2-interpretation |
| source | 10.3390/s19040894 | hyperbolic-saccharomyces:f-p3-design-prereg-turbidity-r2-081-claim, hyperbolic-saccharomyces:f-p5-notes-pseudorep-august2019-r2, hyperbolic-saccharomyces:f-p6-methods-fulltext-au-18-flasks-340-measurements, hyperbolic-saccharomyces:f-p6-methods-fulltext-au-calibration-against-spectrophotometer, hyperbolic-saccharomyces:f-p6-methods-fulltext-au-flask-images-vary-despite-care, hyperbolic-saccharomyces:f-p6-methods-fulltext-au-proof-of-concept-only, hyperbolic-saccharomyces:f-p6-methods-fulltext-au-r2-081-leave-one-experiment-out, hyperbolic-saccharomyces:f-p6-methods-fulltext-au-r2-by-location | hyperbolic-saccharomyces:f-p5-notes-pseudorep-august2019-study-overstated |
| source | 10.3390/s25030783 | uap-reverse-engineering:f-dubna-element115-refs-domine-2025-commissioning, uap-reverse-engineering:f-uap-publications-corpus-domine-144-ambiguous-wording-crosscheck, uap-reverse-engineering:f-uap-publications-corpus-domine-allsky-ir-baseline, uap-reverse-engineering:f-uap-publications-corpus-domine-outlier-upper-limit | uap-reverse-engineering:f-uap-publications-corpus-domine-144-ambiguous-wording-crosscheck |
| source | 10.59661/001c.131854 | uap-reverse-engineering:f-dubna-element115-refs-grosvenor-2025-sample, uap-reverse-engineering:f-uap-publications-corpus-grosvenor-874-incidents-from-590-base, uap-reverse-engineering:f-uap-publications-corpus-grosvenor-atomic-site-activity-ceased-over-time, uap-reverse-engineering:f-uap-publications-corpus-grosvenor-atomic-sites-more-reports-than-controls, uap-reverse-engineering:f-uap-publications-corpus-grosvenor-atomic-weapons-survey-ranked-first, uap-reverse-engineering:f-uap-publications-corpus-grosvenor-reporting-bias-not-discounted, uap-reverse-engineering:f-uap-publications-corpus-grosvenor-scoring-is-expert-judgement, uap-reverse-engineering:f-uap-publications-corpus-limina-publisher-scu-vs-suaps | uap-reverse-engineering:f-uap-publications-corpus-limina-publisher-scu-vs-suaps |

## 3. Зона поражения

Опровергнутые или отсутствующие выводы, на которые ещё опираются:

| вывод | статус | критичные посылки | прочие посылки | тезисы под угрозой |
|---|---|---|---|---|
| hyperbolic-agricultural:f-channel17-series-article-own-limitations | не прошёл проверку |  | hyperbolic-agricultural:p-article |  |
| hyperbolic-agricultural:f-ecosystem-open-photos-percipient-photo-set-no-comparison-drawn | не прошёл проверку |  | hyperbolic-agricultural:p-photos |  |
| hyperbolic-agricultural:f-pattern-embedding-dinov2-classifier-balanced-accuracy | не прошёл проверку | hyperbolic-agricultural:p-pilot-preliminary |  | hyperbolic-agricultural |
| hyperbolic-agricultural:f-pattern-embedding-llm-panel-chance-classification | не прошёл проверку |  | hyperbolic-agricultural:p-pilot-preliminary |  |
| hyperbolic-agricultural:f-readme-plan-evidence-emitter-not-described | не прошёл проверку |  | hyperbolic-agricultural:p-design |  |
| hyperbolic-blood-plasma:f-blinded-llm-and-cv-ml-batch-amplifies-signal | не прошёл проверку |  | hyperbolic-blood-plasma:p-other-models-at-chance |  |
| hyperbolic-blood-plasma:f-blinded-llm-and-cv-ml-blinded-above-chance-claim | не прошёл проверку |  | hyperbolic-blood-plasma:p-other-models-at-chance |  |
| hyperbolic-blood-plasma:f-blinded-llm-and-cv-ml-cv-p05-anomaly | не прошёл проверку | hyperbolic-blood-plasma:p-other-models-at-chance |  | hyperbolic-blood-plasma |
| hyperbolic-blood-plasma:f-blinded-llm-and-cv-ml-dino-leave-patient-out-9-of-19 | не прошёл проверку |  | hyperbolic-blood-plasma:p-other-models-at-chance |  |
| hyperbolic-blood-plasma:f-blinded-llm-and-cv-ml-dino-signal-maybe-confound | не прошёл проверку |  | hyperbolic-blood-plasma:p-other-models-at-chance |  |
| hyperbolic-blood-plasma:f-blinded-llm-and-cv-ml-mistral-multitube-blinded-54-5 | не прошёл проверку |  | hyperbolic-blood-plasma:p-other-models-at-chance |  |
| hyperbolic-blood-plasma:f-blinded-llm-and-cv-ml-per-run-spread | не прошёл проверку | hyperbolic-blood-plasma:p-best-llm-run-confounded |  | hyperbolic-blood-plasma |
| hyperbolic-blood-plasma:f-blinded-llm-and-cv-ml-tier-1-gemini-mistral | не прошёл проверку |  | hyperbolic-blood-plasma:p-other-models-at-chance |  |
| hyperbolic-blood-plasma:f-claimed-vs-shown-and-ecosystem-readme-preregistered-before-data | не прошёл проверку |  | hyperbolic-blood-plasma:p-prereg-outcomes-unmeasured |  |
| hyperbolic-blood-plasma:f-claimed-vs-shown-and-ecosystem-readme-reproducible-signal | не прошёл проверку |  | hyperbolic-blood-plasma:p-other-models-at-chance |  |
| hyperbolic-blood-plasma:f-design-protocol-prereg-prereg-date-2026-01-25 | не прошёл проверку | hyperbolic-blood-plasma:p-prereg-outcomes-unmeasured |  | hyperbolic-blood-plasma |
| hyperbolic-blood-plasma:f-design-protocol-prereg-review-best-cv-result-inconclusive | не прошёл проверку | hyperbolic-blood-plasma:p-other-models-at-chance |  | hyperbolic-blood-plasma |
| hyperbolic-blood-plasma:f-design-protocol-prereg-review-issue8-significance-unsupported | не прошёл проверку | hyperbolic-blood-plasma:p-image-metrics-not-a-test |  | hyperbolic-blood-plasma |
| hyperbolic-blood-plasma:f-donor-sessions-hub-ch21-clot-count-null | не прошёл проверку |  | hyperbolic-blood-plasma:p-image-metrics-not-a-test |  |
| hyperbolic-blood-plasma:f-donor-sessions-hub-clot-area | не прошёл проверку |  | hyperbolic-blood-plasma:p-image-metrics-not-a-test |  |
| hyperbolic-blood-plasma:f-donor-sessions-i3-channel-time-claim | не прошёл проверку |  | hyperbolic-blood-plasma:p-hypothesis-and-motivation |  |
| hyperbolic-blood-plasma:f-donor-sessions-i3-coagulation-assays-planned | не прошёл проверку | hyperbolic-blood-plasma:p-direct-measurement-absent |  | hyperbolic-blood-plasma |
| hyperbolic-blood-plasma:f-donor-sessions-i3-timelapse-vs-stills | не прошёл проверку |  | hyperbolic-blood-plasma:p-planned-work-not-done |  |
| hyperbolic-blood-plasma:f-early-reports-and-planned-work-llm-vision-validated-primary-tool | не прошёл проверку |  | hyperbolic-blood-plasma:p-image-metrics-not-a-test |  |
| hyperbolic-blood-plasma:f-issues-protocol-and-publication-publication-claims-significant-findings-ready | не прошёл проверку |  | hyperbolic-blood-plasma:p-image-metrics-not-a-test |  |
| hyperbolic-saccharomyces:f-p2-density-results-ch21-matches-prediction | не прошёл проверку |  | hyperbolic-saccharomyces:p-hypothesis-origin |  |
| hyperbolic-saccharomyces:f-p2-density-results-order-all-methods | не прошёл проверку | hyperbolic-saccharomyces:p-density-order |  | hyperbolic-saccharomyces |
| hyperbolic-saccharomyces:f-p4-archive-fieldlit-ch17-no-a-priori-prediction | не прошёл проверку |  | hyperbolic-saccharomyces:p-hypothesis-origin |  |
| hyperbolic-saccharomyces:f-p5-notes-pseudorep-study-pilot-not-blind | не прошёл проверку |  | hyperbolic-saccharomyces:p-order-reflects-channel |  |
| qtdsa:f-guides-depends-on-external-references | не прошёл проверку |  | qtdsa:p-reference-system |  |
| qtdsa:f-guides-no-binary-files-in-history | не прошёл проверку | qtdsa:p-concept-stage |  | qtdsa |
| qtdsa:f-guides-purpose-no-hypothesis | не прошёл проверку |  | qtdsa:p-principle |  |
| qtdsa:f-guides-validation-by-identical-signal | не прошёл проверку | qtdsa:p-measurement-core |  | qtdsa |
| qtdsa:f-spec-channels-min8-target16-64 | не прошёл проверку | qtdsa:p-heterogeneous-array |  | qtdsa |
| qtdsa:f-spec-delay-comp-phase2 | не прошёл проверку |  | qtdsa:p-delay-compensation |  |
| qtdsa:f-spec-fpga-tdc-core | не прошёл проверку | qtdsa:p-measurement-core |  | qtdsa |
| qtdsa:f-spec-inconsistency-delay-sources-vs-terms | не прошёл проверку |  | qtdsa:p-delay-compensation |  |
| qtdsa:f-spec-inconsistency-resolution-wording | не прошёл проверку |  | qtdsa:p-measurement-core |  |
| qtdsa:f-spec-status-line-last-updated | не прошёл проверку |  | qtdsa:p-record-incomplete |  |
| research-hub:f-p1-dream-sync-nft-cell-seven-vs-eight | не прошёл проверку |  | research-hub:pr-internal-inconsistency |  |
| research-hub:f-p1-dream-sync-nft-citation-number-mismatch | не прошёл проверку |  | research-hub:pr-internal-inconsistency |  |
| uap-reverse-engineering:f-dubna-element115-refs-refs-base-counts | не прошёл проверку |  | uap-reverse-engineering:p-reference-base-quality |  |
| uap-reverse-engineering:f-dubna-element115-refs-refs-verdict-totals | не прошёл проверку |  | uap-reverse-engineering:p-reference-base-quality |  |
| uap-reverse-engineering:f-gershtein-osint-people-corporate-osint-element115-independent-repro-flag | не прошёл проверку |  | uap-reverse-engineering:p-method-layer-and-checks |  |
| uap-reverse-engineering:f-pursue-archive-r01-no-sensor-data-no-hardware | не прошёл проверку | uap-reverse-engineering:p-archives-record-not-validate |  | uap-reverse-engineering |
| uap-reverse-engineering:f-track1-experiment-ecp-divergent-details | не прошёл проверку |  | uap-reverse-engineering:p-ecp-matches-descriptive-detail |  |
| uap-reverse-engineering:f-track1-experiment-ecp-protocol-thresholds | не прошёл проверку |  | uap-reverse-engineering:p-no-validation-detail |  |
| uap-reverse-engineering:f-track1-experiment-ecp-radioactivity-not-detected | не прошёл проверку |  | uap-reverse-engineering:p-ecp-matches-descriptive-detail |  |
| uap-reverse-engineering:f-uap-publications-corpus-bruehl-bonferroni-critique-not-computed | не прошёл проверку |  | uap-reverse-engineering:p-literature-mixed |  |
| uap-reverse-engineering:f-uap-publications-corpus-limina-publisher-scu-vs-suaps | не прошёл проверку |  | uap-reverse-engineering:p-reference-base-quality |  |

Выводы, на которые опираются больше всего (топ 25):

| вывод | статус | критичные посылки | прочие посылки | тезисы под угрозой |
|---|---|---|---|---|
| research-hub:f-p3-forecasting-purpose-hypothetical-asrp-basis | заявлено | research-hub:pr-self-published | research-hub:pr-conceptual-not-deployed, research-hub:pr-programme-claims | research-hub |
| hyperbolic-agricultural:f-channel17-series-article-biomass-kale-radish | заявлено |  | hyperbolic-agricultural:p-article, hyperbolic-agricultural:p-no-rct-data |  |
| hyperbolic-agricultural:f-microscopy-exp29-exp29-setup-no-effect | заявлено | hyperbolic-agricultural:p-no-rct-data | hyperbolic-agricultural:p-exp29-setup | hyperbolic-agricultural |
| hyperbolic-blood-plasma:f-claimed-vs-shown-and-ecosystem-audit-dataset-is-101-stills | задокументировано | hyperbolic-blood-plasma:p-image-metrics-not-a-test | hyperbolic-blood-plasma:p-pilot-scale | hyperbolic-blood-plasma |
| hyperbolic-blood-plasma:f-donor-sessions-hub-totals-match-donor-logs | заявлено |  | hyperbolic-blood-plasma:p-pilot-scale, hyperbolic-blood-plasma:p-protocol-and-data-quality |  |
| hyperbolic-saccharomyces:f-p2-density-results-count-ch19-equals-control | заявлено | hyperbolic-saccharomyces:p-ch19-division-not-supported | hyperbolic-saccharomyces:p-density-order | hyperbolic-saccharomyces |
| hyperbolic-saccharomyces:f-p2-density-results-count-undercount | задокументировано |  | hyperbolic-saccharomyces:p-density-order, hyperbolic-saccharomyces:p-measurement-validity |  |
| qtdsa:f-spec-metrics-allan | задокументировано | qtdsa:p-measurement-core | qtdsa:p-metrics | qtdsa |
| research-hub:f-p1-dream-sync-nft-no-field-measurement | заявлено | research-hub:pr-no-data-above-e1 | research-hub:pr-mechanism-motivation | research-hub |
| uap-reverse-engineering:f-dubna-element115-refs-kz-no-evidence | открыто |  | uap-reverse-engineering:p-archives-record-not-validate-detail, uap-reverse-engineering:p-hypothesis-sources |  |
| uap-reverse-engineering:f-gershtein-osint-people-corporate-corp-fuel-loop-no-pipeline | заявлено |  | uap-reverse-engineering:p-archives-record-not-validate-detail, uap-reverse-engineering:p-hypothesis-sources |  |
| uap-reverse-engineering:f-lazar-chernobrov-core-lazar-fuel-chain-is-hypothesis-mapping | заявлено |  | uap-reverse-engineering:p-archives-record-not-validate-detail, uap-reverse-engineering:p-hypothesis-sources |  |
| uap-reverse-engineering:f-track1-experiment-ecp-hypothesis-generation-only | заявлено | uap-reverse-engineering:p-no-validation | uap-reverse-engineering:p-ecp-matches-descriptive-detail | uap-reverse-engineering |
| hyperbolic-agricultural:f-channel17-series-article-dinov2-metrics | заявлено |  | hyperbolic-agricultural:p-article |  |
| hyperbolic-agricultural:f-channel17-series-article-methods-agree-not-replication | заявлено |  | hyperbolic-agricultural:p-article |  |
| hyperbolic-agricultural:f-channel17-series-article-microscopy-52-frames | заявлено |  | hyperbolic-agricultural:p-article |  |
| hyperbolic-agricultural:f-channel17-series-article-own-limitations | не прошёл проверку |  | hyperbolic-agricultural:p-article |  |
| hyperbolic-agricultural:f-channel17-series-article-plant-conclusions-preliminary | заявлено |  | hyperbolic-agricultural:p-article |  |
| hyperbolic-agricultural:f-channel17-series-article-radish-swapped-hypothesis | заявлено |  | hyperbolic-agricultural:p-article |  |
| hyperbolic-agricultural:f-channel17-series-article-review-not-independent | заявлено |  | hyperbolic-agricultural:p-article |  |
| hyperbolic-agricultural:f-channel17-series-conclusion-attribution-only | заявлено |  | hyperbolic-agricultural:p-ch17-series |  |
| hyperbolic-agricultural:f-channel17-series-critique-patent-wording | заявлено |  | hyperbolic-agricultural:p-ip-context |  |
| hyperbolic-agricultural:f-channel17-series-critique-random-level-claim | заявлено |  | hyperbolic-agricultural:p-article |  |
| hyperbolic-agricultural:f-channel17-series-label-s17-photo2 | заявлено |  | hyperbolic-agricultural:p-ch17-series |  |
| hyperbolic-agricultural:f-channel17-series-no-dates-no-species | заявлено |  | hyperbolic-agricultural:p-ch17-series |  |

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
| hyperbolic-agricultural | 22 | 183 | 8 |  |  | 213 |  | 70 | 35 | 5 |
| hyperbolic-blood-plasma | 87 | 204 |  |  |  | 291 |  | 74 | 74 | 23 |
| hyperbolic-daat-crystal | закрытое исследование — не показано |  |  |  |  |  |  |  |  |  |
| hyperbolic-emitter-programs | закрытое исследование — не показано |  |  |  |  |  |  |  |  |  |
| hyperbolic-platform | закрытое исследование — не показано |  |  |  |  |  |  |  |  |  |
| hyperbolic-saccharomyces | 61 | 167 | 4 |  |  | 232 |  | 59 | 44 | 6 |
| inspira-x | закрытое исследование — не показано |  |  |  |  |  |  |  |  |  |
| qtdsa | 17 | 32 |  |  |  | 49 |  | 24 | 20 | 10 |
| research-hub | 179 | 165 |  |  |  | 344 |  | 42 | 57 | 4 |
| uap-reverse-engineering | 216 | 312 | 6 |  |  | 534 |  | 171 | 23 | 12 |

## 6. Слабые критичные опоры — тезис держится на E0–E1

| уголок | посылка | вывод | уровень | формулировка |
|---|---|---|---|---|
| hyperbolic-agricultural | p-design | hyperbolic-agricultural:f-microscopy-exp29-data-layout-13-bins | E1 | Каталог данных содержит 13 корзин по RCT-протоколу v8.3 (1 контроль + 4 режима × 3 канала: ch17, ch19, ch21, в каждом direct, water, crystal, combined); они пусты, пока руководитель не привяжет фото. |
| hyperbolic-agricultural | p-design | hyperbolic-agricultural:f-readme-plan-evidence-groups-13 | E0 | Планируемое испытание включает 13 групп: 1 контрольную и 12 групп воздействия (каналы 17, 19 и 21, каждый в четырёх режимах: прямое облучение, вода, кристалл, комбинированный). |
| hyperbolic-agricultural | p-design | hyperbolic-agricultural:f-readme-plan-evidence-measures-primary | E0 | План называет первичными измерениями время прорастания (T50), процент прорастания и однородность прорастания. |
| hyperbolic-agricultural | p-no-rct-data | hyperbolic-agricultural:f-microscopy-exp29-exp29-setup-no-effect | E1 | Отчёт о закладке exp29 сообщает, что на стадии закладки (замачивание 12 ч) видимого эффекта облучения семян или воды нет и быть не может; три vision-LLM-наблюдателя не увидели объективного преимущества «облучённых» групп, а мелкие различия числа корешков между лотками отчёт относит к естественному разбросу. |
| hyperbolic-agricultural | p-no-rct-data | hyperbolic-agricultural:f-readme-plan-evidence-measures-none-done | E1 | Исследование указывает, что ни одно из плановых первичных и вторичных измерений в репозитории не выполнено, а отчёты пилота используют вместо них производные от изображений показатели (доля зелени, площадь ядер, эмбеддинги). |
| hyperbolic-agricultural | p-no-rct-data | hyperbolic-agricultural:f-readme-plan-evidence-no-confirmatory-claim | E1 | Исследование заявляет, что ни одно утверждение в репозитории не является подтверждающим, статистически значимым, дозо-зависимым или основанным на завершённых испытаниях. |
| hyperbolic-agricultural | p-no-rct-data | hyperbolic-agricultural:f-readme-plan-evidence-no-rct-results | E1 | В репозитории нет количественных результатов РКИ: все 13 групповых папок в data/ - пустые заглушки (13 из 13), ни одно фото не отнесено к папке режима воздействия, а у каналов CH19 и CH21 нет ни одной фотографии. |
| hyperbolic-agricultural | p-no-rct-data | hyperbolic-agricultural:f-readme-plan-evidence-pilot-no-rct-data-six-parts | E1 | Путеводитель исследования указывает, что слой пилота, собранный с 2026-05-02 по 2026-07-08, состоит из шести частей (23 фото лотков, exp29, слепое сравнение моделью на одном кадре редиса, два микроскопических анализа, перцепиентный слой, входящая партия), что отчёты называют каждую часть предварительной и что ни одна не является контролируемым воспроизведённым результатом. |
| hyperbolic-agricultural | p-pilot-preliminary | hyperbolic-agricultural:f-pattern-embedding-dinov2-classifier-balanced-accuracy | E1 | Отчёт 07-03 сообщает, что логистическая регрессия на замороженных эмбеддингах DINOv2 ViT-S/14 различает контрольные и обработанные кадры со сбалансированной точностью 0,921 (permutation p=0,001; 1000 перестановок меток; 5-fold стратифицированная валидация по кадрам) и что обе цифры завышены утечкой на уровне образца. |
| hyperbolic-blood-plasma | p-best-llm-run-confounded | hyperbolic-blood-plasma:f-blinded-llm-and-cv-ml-blind-mapping-fixed | E1 | Слепой протокол жёстко сопоставляет control с Sample A, ch19 с Sample B, ch21 с Sample C, метки затем переводятся в реальные каналы; порядок меток не рандомизирован. |
| hyperbolic-blood-plasma | p-best-llm-run-confounded | hyperbolic-blood-plasma:f-blinded-llm-and-cv-ml-gemini-model-split | E1 | Результаты Gemini смешивают два варианта модели: неслепые прогоны на gemini-2.5-flash, слепые на gemini-2.5-flash-lite; CV/ML-отчёт называет цифру 57,9% "Gemini 2.5 Flash", а руководство - flash-lite. |
| hyperbolic-blood-plasma | p-best-llm-run-confounded | hyperbolic-blood-plasma:f-blinded-llm-and-cv-ml-per-run-spread | E1 | В трёх слепых сравнительных прогонах доля ch19 меняется по провайдерам: GPT-5 21,1-27,8%, Groq 31,6-36,8% (самый стабильный), Perplexity 22,2-41,7% (самый шумный); отчёт заключает, что одиночные прогоны могут вводить в заблуждение. |
| hyperbolic-blood-plasma | p-best-llm-run-confounded | hyperbolic-blood-plasma:f-blinded-llm-and-cv-ml-position-confounded-with-channel | E1 | Так как канал 19 всегда обозначен буквой B, провайдер, склонный выбирать вторую позицию, выглядит так, будто распознаёт канал 19; 11 выборов B у Gemini нельзя отличить от предпочтения позиции. |
| hyperbolic-blood-plasma | p-best-llm-run-confounded | hyperbolic-blood-plasma:f-claimed-vs-shown-and-ecosystem-audit-blinding-labels-fixed-order | E1 | Аудит исследования сообщает, что метки ослепления идут в фиксированном порядке (A контроль, B канал 19, C канал 21) и что нигде в коде анализа нет перемешивания. |
| hyperbolic-blood-plasma | p-best-llm-run-confounded | hyperbolic-blood-plasma:f-claimed-vs-shown-and-ecosystem-audit-gemini-11-of-19-position | E1 | Один слепой прогон Gemini выбрал канал 19 в 11 из 19 триплетов (B=11, A=5, C=3 по пересчёту сырых результатов); аудит указывает, что это нельзя отделить от предпочтения позиции. |
| hyperbolic-blood-plasma | p-best-llm-run-confounded | hyperbolic-blood-plasma:f-claimed-vs-shown-and-ecosystem-audit-gemini-p-exact-0024 | E1 | Аудит исследования указывает, что точное биномиальное p для прогона Gemini равно 0,024 (в README - 0,027), это один прогон из 19 вердиктов, односторонний, без поправок, с позицией буквы, смешанной с каналом. |
| hyperbolic-blood-plasma | p-best-llm-run-confounded | hyperbolic-blood-plasma:f-design-protocol-prereg-obs-blind-map-fixed-letter-b-is-ch19 | E1 | В ослеплённых промптах карта букв фиксирована (A контроль, B канал 19, C канал 21), ни один прогон её не перемешивает, поэтому предпочтение моделью буквы B смешивается с каналом 19. |
| hyperbolic-blood-plasma | p-best-llm-run-confounded | hyperbolic-blood-plasma:f-design-protocol-prereg-obs-p-value-0027-vs-exact-0024 | E1 | Исследование приводит p = 0,027 для лучшего ослеплённого прогона Gemini (11 из 19 триплетов с выбором канала 19) рядом с односторонним биномиальным тестом против 1/3, но точная односторонняя биномиальная вероятность для 11 из 19 при 1/3 равна 0,024; ни один исходный скрипт анализа не вычисляет 0,027. |
| hyperbolic-blood-plasma | p-direct-measurement-absent | hyperbolic-blood-plasma:f-claimed-vs-shown-and-ecosystem-audit-biochem-panel-not-done | E1 | Аудит исследования сообщает, что в репозитории нет ни данных биохимической панели (фибриноген, D-димер, ПВ, АЧТВ), ни данных о времени свёртывания — предрегистрированных первичных исходов. |
| hyperbolic-blood-plasma | p-direct-measurement-absent | hyperbolic-blood-plasma:f-claimed-vs-shown-and-ecosystem-audit-fibrinogen-r072-no-data | E1 | Issue 5 сообщает о фибриногене r = 0,72 и D-димере только в канале 19 как о предварительных результатах без данных, n и метода; папки данных помечены как плановые и отсутствуют. |
| hyperbolic-blood-plasma | p-direct-measurement-absent | hyperbolic-blood-plasma:f-design-protocol-prereg-null-no-coagulation-measurement | E1 | Исследование заявляет, что нигде в репозитории нет измерений времени свёртывания, фибриногена, D-димера, ПВ или АЧТВ, а всё, что ниже фотографий, вычислено по снимкам. |
| hyperbolic-blood-plasma | p-direct-measurement-absent | hyperbolic-blood-plasma:f-donor-sessions-i3-coagulation-assays-planned | E1 | Протокол перечисляет ПВ, АЧТВ, фибриноген, D-димер и число тромбоцитов как анализы, но задача 5 об интеграции биохимии в этом же файле всё ещё открыта, а в журналах доноров нет ни одного значения анализа. |
| hyperbolic-blood-plasma | p-direct-measurement-absent | hyperbolic-blood-plasma:f-early-reports-and-planned-work-no-biochemical-data-in-early-report | E1 | Ранний ИИ-анализ основан только на визуальных признаках фотографий и не содержит биохимических данных. |
| hyperbolic-blood-plasma | p-direct-measurement-absent | hyperbolic-blood-plasma:f-issues-protocol-and-publication-limitation-visual-only-no-biochem | E1 | Мастер-протокол указывает, что анализ основан только на визуальных признаках без биохимических данных, и рекомендует добавить как минимум базовую панель и фибриноген. |
| hyperbolic-blood-plasma | p-image-metrics-not-a-test | hyperbolic-blood-plasma:f-blinded-llm-and-cv-ml-llm-no-human-ground-truth | E1 | Ни в LLM-отчёте, ни в CV/ML-отчёте нет эталонной оценки человека: гематолог фото не оценивал, а метки CV взяты из протокола эксперимента, а не из независимой клинической оценки. |
| hyperbolic-blood-plasma | p-image-metrics-not-a-test | hyperbolic-blood-plasma:f-claimed-vs-shown-and-ecosystem-audit-cv-clot-detector-rejected | E1 | Аудит исследования сообщает, что репозиторий отвергает собственный CV-детектор сгустков: более 95 % ложных срабатываний, детектируются артефакты стекла. |
| hyperbolic-blood-plasma | p-image-metrics-not-a-test | hyperbolic-blood-plasma:f-claimed-vs-shown-and-ecosystem-audit-dataset-is-101-stills | E1 | Собственный аудит исследования указывает, что набор данных - 101 неподвижная фотография, а не покадровая серия. |
| hyperbolic-blood-plasma | p-image-metrics-not-a-test | hyperbolic-blood-plasma:f-claimed-vs-shown-and-ecosystem-audit-issue1-hypothesis-supported-no-test | E1 | Issue 1 объявляет "Hypothesis Supported"; аудит исследования находит, что за ним стоит неслепой CV- и LLM-анализ без проверки значимости. |
| hyperbolic-blood-plasma | p-image-metrics-not-a-test | hyperbolic-blood-plasma:f-claimed-vs-shown-and-ecosystem-audit-issue8-significant-no-test | E1 | Issue 8 говорит о "статистически значимых результатах, готовых к публикации"; аудит исследования не находит теста за цифрами -37 % и -42 %. |
| hyperbolic-blood-plasma | p-image-metrics-not-a-test | hyperbolic-blood-plasma:f-claimed-vs-shown-and-ecosystem-audit-one-lysis-photo-n1 | E1 | Аудит исследования сообщает, что ровно одна фотография из 101 показывает лизис (канал 19): наблюдение при n=1. |
| hyperbolic-blood-plasma | p-image-metrics-not-a-test | hyperbolic-blood-plasma:f-design-protocol-prereg-obs-independent-unit-is-donor | E1 | Путеводитель исследования указывает, что независимые единицы пилота — доноры (7), а не фотографии и не триплеты (19 от 5 доноров). |
| hyperbolic-blood-plasma | p-image-metrics-not-a-test | hyperbolic-blood-plasma:f-design-protocol-prereg-review-issue8-significance-unsupported | E1 | Путеводитель исследования указывает, что issue 8 называет числа CV-детектора (-37% числа сгустков, -42% площади сгустков) «statistically significant findings ready for publication», хотя теста за ними нет; в репозитории нет проверки этих двух цифр. |
| hyperbolic-blood-plasma | p-image-metrics-not-a-test | hyperbolic-blood-plasma:f-early-reports-and-planned-work-antibiotics-patients-artifact | E1 | Отчёт от 25.02.2026 называет двух пациентов на антибиотиках возможным источником артефакта ускоренного свёртывания, а отчёт от 26.02.2026 связывает быстрое свёртывание при заборе у пациента 03 с антибиотиками; протокол плазмы исключает доноров, принимавших антибиотики в последние 14 дней. |
| hyperbolic-blood-plasma | p-image-metrics-not-a-test | hyperbolic-blood-plasma:f-early-reports-and-planned-work-cv-segment-analysis-rejected-95-false-positive | E1 | Классический CV-анализ сегментов (SAM-2 и HSV) отвергнут поздним отчётом: 95 % и более ложных срабатываний, стенки стеклянных пробирок распознаны как плазма, IoU 48 %; его числа сгустков (контроль 8,9, канал 19 5,6, канал 21 8,7) названы контринтуитивными и вызванными артефактами стекла. |
| hyperbolic-blood-plasma | p-image-metrics-not-a-test | hyperbolic-blood-plasma:f-early-reports-and-planned-work-llm-not-blinded-context-given | E1 | LLM-оценщик получил контекст эксперимента (смысл каналов и ожидаемые эффекты), что, по словам самого исследования, может вносить смещение подтверждения. |
| hyperbolic-blood-plasma | p-image-metrics-not-a-test | hyperbolic-blood-plasma:f-early-reports-and-planned-work-llm-single-model-no-interrater | E1 | В отчёте LLM vision от 26.02.2026 фото оценивала только одна модель (Claude Opus 4.6), метрики согласия оценщиков нет; консенсус нескольких моделей указан как ожидаемый. |
| hyperbolic-blood-plasma | p-image-metrics-not-a-test | hyperbolic-blood-plasma:f-early-reports-and-planned-work-llm-small-sample-no-significance-test | E1 | Отчёт LLM vision сообщает, что при 7 донорах и 55 одноканальных фото проверка статистической значимости неприменима. |
| hyperbolic-blood-plasma | p-image-metrics-not-a-test | hyperbolic-blood-plasma:f-issues-protocol-and-publication-limitation-antibiotics-two-patients | E1 | Мастер-протокол отмечает, что двое из семи пациентов принимали антибиотики, указывает на возможные артефакты ускоренного свёртывания и рекомендует исключать таких пациентов; протокол плазмы уже исключает приём антибиотиков в последние 14 дней. |
| hyperbolic-blood-plasma | p-image-metrics-not-a-test | hyperbolic-blood-plasma:f-issues-protocol-and-publication-limitation-photo-angles-noise | E1 | Нестандартизированные углы съёмки добавляют шум в абсолютные метрики; исследование считает относительные сравнения допустимыми. |
| hyperbolic-blood-plasma | p-image-metrics-not-a-test | hyperbolic-blood-plasma:f-issues-protocol-and-publication-limitation-small-sample-significance | E1 | Мастер-протокол указывает, что для статистической значимости нужно не менее 30 пациентов, тогда как выборка — 7 пациентов и 40 одноканальных фото; его же рекомендация в том же разделе ставит цель не менее 20 пациентов. |
| hyperbolic-blood-plasma | p-other-models-at-chance | hyperbolic-blood-plasma:f-blinded-llm-and-cv-ml-cv-p05-anomaly | E1 | Все CV-модели дают 0% ch19 для P05 (3 набора), а DINOv2 - единственная CV-модель, где ch19 выигрывает большинство наборов хотя бы у одного пациента (P02 и P04); отчёт предполагает у P05 более слабые различия или искажающие факторы (освещение, время). |
| hyperbolic-blood-plasma | p-other-models-at-chance | hyperbolic-blood-plasma:f-blinded-llm-and-cv-ml-dino-probe-not-significant | E1 | Результат зонда DINOv2 (9/19, 47,4%) статистически не значим: односторонний биномиальный p = 0,1462 против 33,3%; ни одна CV-модель не достигает p < 0,05, авторы называют сигнал наводящим, но не окончательным. |
| hyperbolic-blood-plasma | p-other-models-at-chance | hyperbolic-blood-plasma:f-blinded-llm-and-cv-ml-gpt5-comp-blinded-ch21-bias | E1 | В слепом сравнительном анализе в полном разрешении (3 прогона, 55 вердиктов) GPT-5 выбрал ch19 лишь в 13 вердиктах (23,6%, ниже случая) и ch21 в 29 (52,7%); предпочтение ch21 сохраняется во всех трёх прогонах (50-61%). |
| hyperbolic-blood-plasma | p-other-models-at-chance | hyperbolic-blood-plasma:f-blinded-llm-and-cv-ml-groq-comp-blinded-chance | E1 | В слепом сравнительном анализе в полном разрешении (3 прогона, 57 вердиктов) Groq Llama 4 Scout выбрал ch19 в 19 вердиктах (33,3%, ровно случайный уровень), контроль в 26 (45,6%), ch21 в 12 - смещение к контролю, а не сигнал ch19. |
| hyperbolic-blood-plasma | p-other-models-at-chance | hyperbolic-blood-plasma:f-blinded-llm-and-cv-ml-multichain-sam2-degrades | E1 | Обрезка до плазмы перед DINOv2 ухудшила зонд: точность 5-fold CV 47,8% на полном фото, 34,3% на SAM-2 кропе и 32,8% на HSV кропе (случай 33,3%); SigLIP2-SO400M на кропе плазмы не различал каналы (оценки: контроль 0,31, ch19 0,28, ch21 0,34). |
| hyperbolic-blood-plasma | p-other-models-at-chance | hyperbolic-blood-plasma:f-blinded-llm-and-cv-ml-multitube-others-near-chance | E1 | В слепом multi-tube анализе в полном разрешении Groq (8/21, 38,1%), GPT-5 (8/22, 36,4%) и Perplexity (4/16, 25,0%) выбирали ch19 около или ниже случайных 33,3%; Gemini исключён (3/22 из-за квоты). |
| hyperbolic-blood-plasma | p-other-models-at-chance | hyperbolic-blood-plasma:f-blinded-llm-and-cv-ml-perplexity-comp-blinded-36-4 | E1 | В слепом сравнительном анализе в полном разрешении (3 прогона, 33 разобранных вердикта) Perplexity sonar-pro выбрал ch19 в 12 вердиктах (36,4%), контроль 8, ch21 13 - чуть выше случайных 33,3%. |
| hyperbolic-blood-plasma | p-other-models-at-chance | hyperbolic-blood-plasma:f-blinded-llm-and-cv-ml-providers-count-overstated | E1 | Прежний README считал "8 моделей LLM + CV" провайдерами ИИ; слепое сравнение фактически использовало 4 семейства провайдеров в 10 прогонах, а колонка статуса фиксирует завершение прогона, а не то, что результат - находка. |
| hyperbolic-blood-plasma | p-other-models-at-chance | hyperbolic-blood-plasma:f-blinded-llm-and-cv-ml-zero-shot-models-at-chance | E1 | Zero-shot CV-модели не различают экспериментальные каналы: доля побед ch19: SigLIP2-base 6/19 (31,6%), SigLIP2-SO400M 5/19 (26,3%), BiomedCLIP 7/19 (36,8%) при случайных 33,3%; увеличение модели в 5 раз и биомедицинское предобучение не помогли. |
| hyperbolic-blood-plasma | p-other-models-at-chance | hyperbolic-blood-plasma:f-claimed-vs-shown-and-ecosystem-audit-dino-signal-is-tube-context | E1 | Аудит исследования сообщает, что обрезка до плазмы убирает сигнал DINOv2 (47,8 % на полном фото, 34,3 % на кропе SAM-2), и делает вывод, что сигнал - контекст пробирки. |
| hyperbolic-blood-plasma | p-other-models-at-chance | hyperbolic-blood-plasma:f-claimed-vs-shown-and-ecosystem-audit-no-cv-model-significant | E1 | Аудит исследования сообщает, что ни одна модель компьютерного зрения не достигает p ниже 0,05 на 19 триплетах, а zero-shot модели на уровне случайности или ниже (26-37 %). |
| hyperbolic-blood-plasma | p-other-models-at-chance | hyperbolic-blood-plasma:f-design-protocol-prereg-review-best-cv-result-inconclusive | E1 | Собственный отчёт авторов по компьютерному зрению называет свой лучший результат — зонд DINOv2 (9 из 19 наборов, p=0,1462) — «наводящим, но не окончательным» («suggestive but inconclusive»). |
| hyperbolic-blood-plasma | p-other-models-at-chance | hyperbolic-blood-plasma:f-issues-protocol-and-publication-dinov2-linear-probe-47-4-not-significant | E1 | Исследование сообщает, что линейный зонд DINOv2 выбирает образец канала 19 в 47,4% наборов (9 из 19, односторонний биномиальный p=0,15), и называет это «наводящим»; на уровне 0,05 результат незначим. |
| hyperbolic-blood-plasma | p-other-models-at-chance | hyperbolic-blood-plasma:f-issues-protocol-and-publication-medical-models-at-chance | E1 | Исследование сообщает результаты на уровне случайности для BiomedCLIP (36,8%) и SigLIP2 zero-shot (26-37%; в таблице исследования это общая CV-модель) и называет MedSigLIP вне распределения. |
| hyperbolic-blood-plasma | p-prereg-outcomes-unmeasured | hyperbolic-blood-plasma:f-claimed-vs-shown-and-ecosystem-audit-prereg-after-first-session | E1 | Собственный аудит исследования указывает, что предрегистрация OSF датирована 25 января 2026, а в журналах доноров есть более ранняя сессия, поэтому "предрегистрация до сбора данных" заявлена, но не показана. |
| hyperbolic-blood-plasma | p-prereg-outcomes-unmeasured | hyperbolic-blood-plasma:f-design-protocol-prereg-null-registered-outcomes-not-measured | E1 | Зарегистрированные основные исходы (время образования сгустка, скорость деградации сгустка) никогда не измерялись; их заменяют фотографии. |
| hyperbolic-blood-plasma | p-prereg-outcomes-unmeasured | hyperbolic-blood-plasma:f-design-protocol-prereg-prereg-date-2026-01-25 | E1 | Предрегистрация OSF датирована 25 января 2026, DOI 10.17605/OSF.IO/GWA9E (проект osf.io/8q42f). |
| hyperbolic-blood-plasma | p-prereg-outcomes-unmeasured | hyperbolic-blood-plasma:f-design-protocol-prereg-prereg-primary-outcomes-clot-time-degradation | E1 | Зарегистрированные основные исходы — время образования фибринового сгустка и скорость деградации сгустка. |
| hyperbolic-blood-plasma | p-prereg-outcomes-unmeasured | hyperbolic-blood-plasma:f-design-protocol-prereg-prereg-statistical-criteria | E1 | Зарегистрированный анализ — ANOVA с двусторонним p < 0,05 и пост-хок сравнением Тьюки–Крамера. |
| hyperbolic-blood-plasma | p-prereg-outcomes-unmeasured | hyperbolic-blood-plasma:f-design-protocol-prereg-refuted-prereg-before-data-collection | E1 | Утверждение, что исследование зарегистрировано до сбора данных, не выполняется минимум для одного донора: сессия донора 01 датирована 24.01.2026, за день до даты регистрации. |
| hyperbolic-saccharomyces | p-ch19-division-not-supported | hyperbolic-saccharomyces:f-p2-density-results-area-all-channels-smaller | E1 | Все каналы с полем имеют меньшую среднюю площадь клеток, чем контроль (CH17 -12,7 %, CH19 -7,6 %, CH21 -6,1 %), поэтому уменьшение площади не специфично для CH19. |
| hyperbolic-saccharomyces | p-ch19-division-not-supported | hyperbolic-saccharomyces:f-p2-density-results-area-not-diagnostic | E1 | Исследование утверждает, что уменьшение площади CH19 на 7,6 % согласуется с более быстрым делением, но не диагностирует его, а доля почкования в один момент не отличает быстрое деление от остановки в G2/M. |
| hyperbolic-saccharomyces | p-ch19-division-not-supported | hyperbolic-saccharomyces:f-p2-density-results-ch19-budding-flat | E1 | Прокси скорости деления для CH19 плоский: оценка почкования слепой LLM отличается примерно на -0,01 по шкале 0-3 (n = 104), solidity cyto2 0,023 против 0,016. |
| hyperbolic-saccharomyces | p-ch19-division-not-supported | hyperbolic-saccharomyces:f-p2-density-results-ch19-not-elongated | E1 | Клетки CH19 не более вытянуты, чем контроль: эксцентриситет чуть ниже (0,544 против 0,560, p = 0,039), соотношение осей не отличается (1,246 против 1,256, не значимо), что противоположно предсказанию о более тонких клетках. |
| hyperbolic-saccharomyces | p-ch19-division-not-supported | hyperbolic-saccharomyces:f-p2-density-results-ch19-verdict-unsupported | E1 | На этих конечных данных для CH19 не поддержано ни предсказание о более тонких и вытянутых клетках, ни ускорение деления. |
| hyperbolic-saccharomyces | p-density-order | hyperbolic-saccharomyces:f-p2-density-results-agreement-100x | E1 | При 100x три метода сильно согласуются по полям: ρ Спирмена 0,88 (счёт cyto2 и занятость, n = 398), 0,89 (занятость и LLM, n = 376), 0,81 (счёт cyto2 и LLM, n = 376). |
| hyperbolic-saccharomyces | p-density-order | hyperbolic-saccharomyces:f-p2-density-results-count-order | E1 | По счёту cyto2 при 100x порядок каналов: CH17 > CH19 ~ CH0 > CH21: CH17 самый плотный, CH21 ниже контроля. |
| hyperbolic-saccharomyces | p-density-order | hyperbolic-saccharomyces:f-p2-density-results-llm-order | E1 | Отчёт по плотности указывает, что слепая оценка LLM, объединённая по циклам 1-3, ставит CH17 выше всех (медиана 500, +61 %), а CH21 ниже всех (200, -35 %) при контроле 310 (CH19 290, -6 %); LLM - отдельный от CV-методов способ оценки, но он смотрит те же фотографии, и порядок CH19 и контроля у него иной, чем по счёту. |
| hyperbolic-saccharomyces | p-density-order | hyperbolic-saccharomyces:f-p2-density-results-order-all-methods | E1 | Отчёт по плотности указывает, что в его сводных таблицах по методам CH17 первый, а CH21 последний в каждом методе (счёт cyto2 100x, занятость 100x, занятость 10x, слепая LLM); меняется лишь средний порядок CH19 и контроля. Таблицы счёта и занятости охватывают только поля с меткой увеличения (циклы 2-3); таблица LLM объединяет циклы 1-3. |
| hyperbolic-saccharomyces | p-order-reflects-channel | hyperbolic-saccharomyces:f-p1-thesis-readme-numbers-reproduce-report | E1 | Исследование заявляет, что числа на странице результатов (число полей по каналам 82, 112, 110, 94 и средний счёт при 100x), пересчитанные из results/cv_analysis/white_counts.csv с присоединением data/photos/journal-mapping.csv, совпадают с отчётом по плотности; это проверяет арифметику и соединение таблиц, но не саму съёмку. |
| hyperbolic-saccharomyces | p-order-reflects-channel | hyperbolic-saccharomyces:f-p2-density-results-journal-mapping-coverage | E1 | Канал, среда, цикл и увеличение полей взяты из переписанного рукописного лабораторного журнала, перекрёстно проверенного с покрытием 99,5 %; оригиналов в репозитории нет. |
| hyperbolic-saccharomyces | p-status-preliminary | hyperbolic-saccharomyces:f-p1-thesis-readme-analysed-data-single-batch | E1 | Исследование заявляет, что единственные проанализированные к настоящему времени данные - одна партия статических микроскопических снимков (3 цикла), дающая плотность клеток, а не ферментацию и не жизнеспособность. |
| hyperbolic-saccharomyces | p-status-preliminary | hyperbolic-saccharomyces:f-p1-thesis-readme-fermentation-viability-untested | E1 | Исследование заявляет, что кинетика брожения, жизнеспособность и гипотеза скорости деления для канала 19 не проверялись, а комбинированная группа CH17+CH19 не показана. |
| hyperbolic-saccharomyces | p-status-preliminary | hyperbolic-saccharomyces:f-p1-thesis-readme-only-density-signal-shown | E1 | Исследование заявляет, что его файлы подтверждают один предварительный сигнал по плотности, а всё остальное, включая зарегистрированную программу брожения, - план. |
| hyperbolic-saccharomyces | p-status-preliminary | hyperbolic-saccharomyces:f-p1-thesis-readme-results-do-not-establish-effect | E1 | Исследование заявляет, что его результаты получены из одной партии снимков и не устанавливают воспроизводимого эффекта. |
| hyperbolic-saccharomyces | p-status-preliminary | hyperbolic-saccharomyces:f-p2-density-results-combined-evidence-verdict | E1 | Собственный вывод исследования: результат по плотности - направленный сигнал в циклах 2-3, ещё не воспроизводимый эффект, так как опирается на 3 цикла (только 2 со счётом), один из которых противоречит. |
| hyperbolic-saccharomyces | p-status-preliminary | hyperbolic-saccharomyces:f-p2-density-results-confirmation-needs-5 | E1 | Исследование заявляет, что для подтверждения нужно не менее 5 циклов при едином протоколе съёмки; до этого сигнал направленный и предварительный, не подтверждающий. |
| hyperbolic-saccharomyces | p-status-preliminary | hyperbolic-saccharomyces:f-p2-density-results-no-fermentation-data | E1 | В репозитории нет данных о ферментации, газе, OD600 и кинетике, хотя README называет первичным исходом скорость ферментации, газообразование и начало (индексы FAI, FDI, FPI). |
| hyperbolic-saccharomyces | p-status-preliminary | hyperbolic-saccharomyces:f-p2-density-results-no-viability | E1 | В проанализированной партии нет витального красителя, поэтому доля живых и мёртвых не оценена; результат по плотности ничего не говорит о жизнеспособности. |
| qtdsa | p-concept-stage | qtdsa:f-guides-no-binary-files-in-history | E1 | Исследование сообщает, что на теге pre-showcase-2026-11 существовали только main и origin/main, а бинарных файлов в истории нет. |
| qtdsa | p-concept-stage | qtdsa:f-guides-not-a-measured-result | E1 | Исследование заявляет, что ничто на странице «заявлено против показано» не является измеренным результатом. |
| qtdsa | p-concept-stage | qtdsa:f-guides-roadmap-four-phases-plan | E1 | Исследование приводит дорожную карту из четырёх фаз с интеграцией атомных часов в конце и говорит, что это только план; ни одна фаза не начата. |
| qtdsa | p-concept-stage | qtdsa:f-spec-concept-stage-no-hardware | E1 | В архивном состоянии репозиторий содержал только спецификацию, архитектуру и дорожную карту: оборудование не построено, прошивка не написана, измерительные данные не собраны. |
| qtdsa | p-concept-stage | qtdsa:f-spec-no-validated-result | E1 | Исследование заявляет, что ничего в спецификации не следует воспринимать как подтверждённый результат; числа - проектные цели. |
| qtdsa | p-concept-stage | qtdsa:f-spec-roadmap-none-started | E1 | Ни одна из четырёх фаз дорожной карты не начата. |
| qtdsa | p-concept-stage | qtdsa:f-spec-structure-only-readme | E1 | В архивном состоянии репозиторий содержал только README.md; планируемое дерево (hardware, firmware, software, docs, metadata.yaml) не создано. |
| qtdsa | p-delay-compensation | qtdsa:f-spec-delay-model | E0 | Модель задержек корректирует измеренное время вычитанием задержек кабеля, аппаратуры и связи: T_corrected = T_measured - T_cable - T_hw - T_comm. |
| qtdsa | p-heterogeneous-array | qtdsa:f-spec-channels-min8-target16-64 | E0 | Топология каналов: минимум 8 каналов, цель 16-64 канала, с поддержкой распределённых датчиков. |
| qtdsa | p-heterogeneous-array | qtdsa:f-spec-heterogeneous-array | E0 | Планируемый массив объединяет независимые осцилляторы четырёх типов: кварц, TCXO, OCXO и экспериментальные MCU-часы. |
| qtdsa | p-heterogeneous-array | qtdsa:f-spec-quartz-range | E0 | Спецификация поддерживает кварцевые резонаторы от 32 кГц до 50 МГц. |
| qtdsa | p-measurement-core | qtdsa:f-guides-validation-by-identical-signal | E0 | Шаблон задачи исследования планирует валидацию измерительного ядра подачей идентичного сигнала и требует не менее 8 каналов, фазового разрешения 50 пс или лучше и синхронного сбора; это требования, не результаты. |
| qtdsa | p-measurement-core | qtdsa:f-spec-fpga-tdc-core | E0 | Измерительное ядро требует FPGA с преобразователем время-код (TDC) и синхронной многоканальной обработкой. |
| qtdsa | p-measurement-core | qtdsa:f-spec-metrics-allan | E0 | ПО должно выдавать относительное отклонение частоты (Δf/f), отклонение фазы Δφ(t) и девиацию Аллана σ_y(τ). |
| qtdsa | p-measurement-core | qtdsa:f-spec-resolution-10-50ps | E0 | Измерительное ядро нацелено на разрешение по времени 10-50 пс, записанное как «≤ 10-50 пс». |
| qtdsa | p-principle | qtdsa:f-spec-not-a-clock | E0 | Исследование заявляет, что система не является часами, а является детектором нестабильности. |
| qtdsa | p-principle | qtdsa:f-spec-principle-indirect | E0 | QTDSA определяет отклонение времени косвенно: измеряются фаза, частота и их флуктуации, а не время напрямую. |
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
| uap-reverse-engineering | p-archives-record-not-validate | uap-reverse-engineering:f-dubna-element115-refs-no-antigravity-observed | E0 | Исследование утверждает, что у элемента 115 не наблюдалось аномального гравитационного поведения, лишь стандартные признаки распада сверхтяжёлых ядер (альфа-цепочки, оканчивающиеся спонтанным делением), и что в статье 2004 г. и последующей литературе нет записей об антигравитационном поведении; его заметка о статье 2004 г. опирается лишь на аннотацию. |
| uap-reverse-engineering | p-archives-record-not-validate | uap-reverse-engineering:f-lazar-chernobrov-core-lazar-honest-assessment-consistency | E1 | Архив Лазара утверждает, что 37-летняя устойчивость формы основного заявления - «не доказательство истинности», но и «не поведение фабрикатора, свободно подгоняющего историю под каждого нового разоблачителя». |
| uap-reverse-engineering | p-archives-record-not-validate | uap-reverse-engineering:f-lazar-chernobrov-core-lazar-no-public-replication-of-mechanisms | E1 | Исследование утверждает, что независимая проверка механизмов (стабильный сверхтяжёлый изотоп, гравитационно-волновая тяга, антиматериальный реактор) требует физических экспериментов, которые пока не воспроизвело ни одно публичное учреждение. |
| uap-reverse-engineering | p-archives-record-not-validate | uap-reverse-engineering:f-lazar-chernobrov-core-lazar-unfalsifiable-with-public-evidence | E1 | Исследование относит к непроверяемому при текущих публичных данных: инопланетные аппараты на S-4, инструктажные документы пришельцев и их содержание, существование стабильного изотопа элемента 115, описанный механизм гравитационно-волновой тяги и любой прямой контакт с пришельцами. |
| uap-reverse-engineering | p-archives-record-not-validate | uap-reverse-engineering:f-pursue-archive-r01-no-sensor-data-no-hardware | E1 | Исследование заявляет, что Релиз 01 не даёт данных сенсоров и изображений для MISREP (помечено «not provided») и не содержит восстановленного оборудования, инженерных схем, файлов НИОКР, записей испытаний двигателей или анализа уровня научной статьи по какому-либо объекту; каждое утверждение о «тяге» — это описание свидетеля, поле формы оператора или таксономия отчётов 1949 года. |
| uap-reverse-engineering | p-ecp-matches-descriptive | uap-reverse-engineering:f-track1-experiment-ecp-counts-descriptive | E1 | Отчёт валидации насчитывает по десяти референсным параметрам 7 точных совпадений (70%), 2 частичных (20%) и 1 полный промах (10%, радиоактивность) и называет эти счёты только описательными. |
| uap-reverse-engineering | p-no-validation | uap-reverse-engineering:f-track1-experiment-ai-lab-analysis-not-done | E1 | Лабораторный анализ (SEM-EDS, XRF, гамма-спектроскопия во времени) рекомендован как критический и не проведён; такого отчёта в репозитории нет. |
| uap-reverse-engineering | p-no-validation | uap-reverse-engineering:f-track1-experiment-ecp-hypothesis-generation-only | E1 | Отчёт валидации заключает, что сеанс поддерживает КП как структурированный инструмент генерации гипотез в рамках ASRP, но не как самостоятельную валидацию. |
| uap-reverse-engineering | p-no-validation | uap-reverse-engineering:f-track1-experiment-no-patent-for-study | E0 | Исследование заявляет, что патентной заявки по нему нет; патенты, названные в репозитории, относятся к родственным исследованиям либо являются сторонними патентами под изучением. |
| uap-reverse-engineering | p-no-validation | uap-reverse-engineering:f-track1-experiment-prereg-none | E1 | Исследование не предрегистрировано: статус предрегистрации OSF — «To be determined», идентификатора регистрации в репозитории нет. |
| uap-reverse-engineering | p-vision-no-discrimination | uap-reverse-engineering:f-track1-experiment-ai-control-neither-confirms-nor-excludes | E1 | Контрольный тест заявляет, что он не подтверждает и не исключает аномальное происхождение: артефакт визуально совместим, но не идентичен известным окаменелостям эхиноидов. |
| uap-reverse-engineering | p-vision-no-discrimination | uap-reverse-engineering:f-track1-experiment-ai-control-within-fossil-range | E1 | Относительно пяти похожих окаменелостей эхиноидов (среднее 0.7320, СКО 0.1738) у артефакта Z = 0.916 (80-й процентиль), и он статистически неотличим от них; с шестой окаменелостью (миниатюра A6) Z = 0.617 (67-й процентиль). |
| uap-reverse-engineering | p-vision-no-discrimination | uap-reverse-engineering:f-track1-experiment-ai-siglip-full-photo-0-89 | E1 | На полной фотографии тот же балл по семейству материала равен 0.8912, а не 0.98; значит, заголовочное 0.98 — это балл кропа. |

## 7. Круговые цитирования — наши выводы на наших работах

| уголок | аффилировано с ASRP или круговое | из выводов |
|---|---|---|
| hyperbolic-agricultural | 213 | 213 |
| hyperbolic-blood-plasma | 291 | 291 |
| hyperbolic-saccharomyces | 179 | 232 |
| qtdsa | 49 | 49 |
| research-hub | 344 | 344 |
| uap-reverse-engineering | 368 | 534 |

Из 1444 таких выводов 274 держат КРИТИЧНУЮ посылку (полный список: [views.json](views.json)):

| вывод | аффилировано с ASRP | круговое | независимых источников | опираются |
|---|---|---|---|---|
| hyperbolic-agricultural:f-channel17-series-article-biomass-kale-radish | yes | no |  | hyperbolic-agricultural:p-article, hyperbolic-agricultural:p-no-rct-data |
| hyperbolic-agricultural:f-ecosystem-open-photos-percipient-crystal-arm-unspecified | yes | no |  | hyperbolic-agricultural:p-design |
| hyperbolic-agricultural:f-ecosystem-open-photos-percipient-incoming-micro-no-reliable-eye-difference | yes | no |  | hyperbolic-agricultural:p-pilot-preliminary |
| hyperbolic-agricultural:f-ecosystem-open-photos-percipient-no-main-experiment-recorded | yes | no |  | hyperbolic-agricultural:p-no-rct-data |
| hyperbolic-agricultural:f-ecosystem-open-photos-percipient-photo-control-frame-mould-confound | yes | no |  | hyperbolic-agricultural:p-pilot-preliminary |
| hyperbolic-agricultural:f-ecosystem-open-photos-percipient-protocol-v83-text-missing | yes | no |  | hyperbolic-agricultural:p-design |
| hyperbolic-agricultural:f-microscopy-exp29-data-layout-13-bins | yes | no |  | hyperbolic-agricultural:p-design |
| hyperbolic-agricultural:f-microscopy-exp29-exp29-setup-no-effect | yes | no |  | hyperbolic-agricultural:p-exp29-setup, hyperbolic-agricultural:p-no-rct-data |
| hyperbolic-agricultural:f-microscopy-exp29-microscopy-prelim-status | yes | no |  | hyperbolic-agricultural:p-pilot-preliminary |
| hyperbolic-agricultural:f-microscopy-exp29-treated-greener | yes | no |  | hyperbolic-agricultural:p-pilot-preliminary |
| hyperbolic-agricultural:f-pattern-embedding-coherence-density-survive-bonferroni | yes | no |  | hyperbolic-agricultural:p-pilot-preliminary |
| hyperbolic-agricultural:f-pattern-embedding-conclusion-distinguishable-not-causal | yes | no |  | hyperbolic-agricultural:p-pilot-preliminary |
| hyperbolic-agricultural:f-pattern-embedding-dinov2-classifier-balanced-accuracy | yes | no |  | hyperbolic-agricultural:p-pilot-preliminary |
| hyperbolic-agricultural:f-pattern-embedding-frame-level-leakage-inflates-92pct | yes | no |  | hyperbolic-agricultural:p-pilot-preliminary |
| hyperbolic-agricultural:f-pattern-embedding-greener-lean-small-set-not-replicated | yes | no |  | hyperbolic-agricultural:p-pilot-preliminary |
| hyperbolic-agricultural:f-pattern-embedding-llm-panel-chance-classification | yes | no |  | hyperbolic-agricultural:p-pilot-preliminary |
| hyperbolic-agricultural:f-pattern-embedding-no-causal-claim-no-randomization | yes | no |  | hyperbolic-agricultural:p-pilot-preliminary |
| hyperbolic-agricultural:f-pattern-embedding-nuclear-area-fraction-higher-treated | yes | no |  | hyperbolic-agricultural:p-pilot-preliminary |
| hyperbolic-agricultural:f-pattern-embedding-pseudoreplication-first-order-limit | yes | no |  | hyperbolic-agricultural:p-pilot-preliminary |
| hyperbolic-agricultural:f-radish-blind-llm-pixel-metrics-disagree | yes | no |  | hyperbolic-agricultural:p-pilot-preliminary |
| hyperbolic-agricultural:f-radish-blind-llm-single-frame-no-replication | yes | no |  | hyperbolic-agricultural:p-pilot-preliminary |
| hyperbolic-agricultural:f-radish-blind-llm-ten-of-ten | yes | no |  | hyperbolic-agricultural:p-pilot-preliminary |
| hyperbolic-agricultural:f-radish-blind-llm-verdict-preliminary-not-effect | yes | no |  | hyperbolic-agricultural:p-pilot-preliminary |
| hyperbolic-agricultural:f-readme-plan-evidence-emitter-not-described | yes | no |  | hyperbolic-agricultural:p-design |
| hyperbolic-agricultural:f-readme-plan-evidence-frames-separable-not-effect | yes | no |  | hyperbolic-agricultural:p-pilot-preliminary |
| hyperbolic-agricultural:f-readme-plan-evidence-groups-13 | yes | no |  | hyperbolic-agricultural:p-design |
| hyperbolic-agricultural:f-readme-plan-evidence-measures-none-done | yes | no |  | hyperbolic-agricultural:p-no-rct-data |
| hyperbolic-agricultural:f-readme-plan-evidence-measures-primary | yes | no |  | hyperbolic-agricultural:p-design |
| hyperbolic-agricultural:f-readme-plan-evidence-no-confirmatory-claim | yes | no |  | hyperbolic-agricultural:p-no-rct-data |
| hyperbolic-agricultural:f-readme-plan-evidence-no-rct-results | yes | no |  | hyperbolic-agricultural:p-no-rct-data |
| hyperbolic-agricultural:f-readme-plan-evidence-pilot-data-no-effect-support | yes | no |  | hyperbolic-agricultural:p-pilot-preliminary |
| hyperbolic-agricultural:f-readme-plan-evidence-pilot-no-rct-data-six-parts | yes | no |  | hyperbolic-agricultural:p-no-rct-data |
| hyperbolic-agricultural:f-readme-plan-evidence-plan-schedule-open-issues | yes | no |  | hyperbolic-agricultural:p-design |
| hyperbolic-blood-plasma:f-blinded-llm-and-cv-ml-batch-amplifies-signal | yes | no |  | hyperbolic-blood-plasma:p-other-models-at-chance |
| hyperbolic-blood-plasma:f-blinded-llm-and-cv-ml-batch-blinded-gpt5-perplexity | yes | no |  | hyperbolic-blood-plasma:p-other-models-at-chance |
| hyperbolic-blood-plasma:f-blinded-llm-and-cv-ml-blind-mapping-fixed | yes | no |  | hyperbolic-blood-plasma:p-best-llm-run-confounded |
| hyperbolic-blood-plasma:f-blinded-llm-and-cv-ml-blinded-above-chance-claim | yes | no |  | hyperbolic-blood-plasma:p-other-models-at-chance |
| hyperbolic-blood-plasma:f-blinded-llm-and-cv-ml-cv-p05-anomaly | yes | no |  | hyperbolic-blood-plasma:p-other-models-at-chance |
| hyperbolic-blood-plasma:f-blinded-llm-and-cv-ml-dino-leave-patient-out-9-of-19 | yes | no |  | hyperbolic-blood-plasma:p-other-models-at-chance |
| hyperbolic-blood-plasma:f-blinded-llm-and-cv-ml-dino-probe-9-of-19 | yes | no |  | hyperbolic-blood-plasma:p-other-models-at-chance |
| hyperbolic-blood-plasma:f-blinded-llm-and-cv-ml-dino-probe-not-significant | yes | no |  | hyperbolic-blood-plasma:p-other-models-at-chance |
| hyperbolic-blood-plasma:f-blinded-llm-and-cv-ml-dino-signal-maybe-confound | yes | no |  | hyperbolic-blood-plasma:p-other-models-at-chance |
| hyperbolic-blood-plasma:f-blinded-llm-and-cv-ml-gemini-comp-blinded-57-9 | yes | no |  | hyperbolic-blood-plasma:p-best-llm-run-confounded |
| hyperbolic-blood-plasma:f-blinded-llm-and-cv-ml-gemini-model-split | yes | no |  | hyperbolic-blood-plasma:p-best-llm-run-confounded |
| hyperbolic-blood-plasma:f-blinded-llm-and-cv-ml-gemini-p-0027-reported | yes | no |  | hyperbolic-blood-plasma:p-best-llm-run-confounded |
| hyperbolic-blood-plasma:f-blinded-llm-and-cv-ml-gpt5-comp-blinded-ch21-bias | yes | no |  | hyperbolic-blood-plasma:p-other-models-at-chance |
| hyperbolic-blood-plasma:f-blinded-llm-and-cv-ml-groq-comp-blinded-chance | yes | no |  | hyperbolic-blood-plasma:p-other-models-at-chance |
| hyperbolic-blood-plasma:f-blinded-llm-and-cv-ml-llm-no-human-ground-truth | yes | no |  | hyperbolic-blood-plasma:p-image-metrics-not-a-test |
| hyperbolic-blood-plasma:f-blinded-llm-and-cv-ml-llm-small-sample-no-test | yes | no |  | hyperbolic-blood-plasma:p-best-llm-run-confounded |
| hyperbolic-blood-plasma:f-blinded-llm-and-cv-ml-mistral-comp-blinded-44-4 | yes | no |  | hyperbolic-blood-plasma:p-other-models-at-chance |
| hyperbolic-blood-plasma:f-blinded-llm-and-cv-ml-mistral-multitube-blinded-54-5 | yes | no |  | hyperbolic-blood-plasma:p-other-models-at-chance |
| hyperbolic-blood-plasma:f-blinded-llm-and-cv-ml-mistral-stays-512px | yes | no |  | hyperbolic-blood-plasma:p-other-models-at-chance |
| hyperbolic-blood-plasma:f-blinded-llm-and-cv-ml-multichain-sam2-degrades | yes | no |  | hyperbolic-blood-plasma:p-other-models-at-chance |
| hyperbolic-blood-plasma:f-blinded-llm-and-cv-ml-multitube-others-near-chance | yes | no |  | hyperbolic-blood-plasma:p-other-models-at-chance |
| hyperbolic-blood-plasma:f-blinded-llm-and-cv-ml-per-run-spread | yes | no |  | hyperbolic-blood-plasma:p-best-llm-run-confounded |
| hyperbolic-blood-plasma:f-blinded-llm-and-cv-ml-perplexity-comp-blinded-36-4 | yes | no |  | hyperbolic-blood-plasma:p-other-models-at-chance |
| hyperbolic-blood-plasma:f-blinded-llm-and-cv-ml-position-confounded-with-channel | yes | no |  | hyperbolic-blood-plasma:p-best-llm-run-confounded |
| hyperbolic-blood-plasma:f-blinded-llm-and-cv-ml-previous-readme-reproducible-signal | yes | no |  | hyperbolic-blood-plasma:p-other-models-at-chance |
| hyperbolic-blood-plasma:f-blinded-llm-and-cv-ml-providers-count-overstated | yes | no |  | hyperbolic-blood-plasma:p-other-models-at-chance |
| hyperbolic-blood-plasma:f-blinded-llm-and-cv-ml-resize-bug-512px | yes | no |  | hyperbolic-blood-plasma:p-other-models-at-chance |
| hyperbolic-blood-plasma:f-blinded-llm-and-cv-ml-resolution-changes-results | yes | no |  | hyperbolic-blood-plasma:p-other-models-at-chance |
| hyperbolic-blood-plasma:f-blinded-llm-and-cv-ml-tier-1-gemini-mistral | yes | no |  | hyperbolic-blood-plasma:p-other-models-at-chance |
| hyperbolic-blood-plasma:f-blinded-llm-and-cv-ml-zero-shot-models-at-chance | yes | no |  | hyperbolic-blood-plasma:p-other-models-at-chance |
| hyperbolic-blood-plasma:f-claimed-vs-shown-and-ecosystem-audit-biochem-panel-not-done | yes | no |  | hyperbolic-blood-plasma:p-direct-measurement-absent |
| hyperbolic-blood-plasma:f-claimed-vs-shown-and-ecosystem-audit-blinding-labels-fixed-order | yes | no |  | hyperbolic-blood-plasma:p-best-llm-run-confounded |
| hyperbolic-blood-plasma:f-claimed-vs-shown-and-ecosystem-audit-cv-clot-detector-rejected | yes | no |  | hyperbolic-blood-plasma:p-image-metrics-not-a-test |
| hyperbolic-blood-plasma:f-claimed-vs-shown-and-ecosystem-audit-dataset-is-101-stills | yes | no |  | hyperbolic-blood-plasma:p-image-metrics-not-a-test, hyperbolic-blood-plasma:p-pilot-scale |
| hyperbolic-blood-plasma:f-claimed-vs-shown-and-ecosystem-audit-dino-signal-is-tube-context | yes | no |  | hyperbolic-blood-plasma:p-other-models-at-chance |
| hyperbolic-blood-plasma:f-claimed-vs-shown-and-ecosystem-audit-fibrinogen-r072-no-data | yes | no |  | hyperbolic-blood-plasma:p-direct-measurement-absent |
| hyperbolic-blood-plasma:f-claimed-vs-shown-and-ecosystem-audit-gemini-11-of-19-position | yes | no |  | hyperbolic-blood-plasma:p-best-llm-run-confounded |
| hyperbolic-blood-plasma:f-claimed-vs-shown-and-ecosystem-audit-gemini-p-exact-0024 | yes | no |  | hyperbolic-blood-plasma:p-best-llm-run-confounded |
| hyperbolic-blood-plasma:f-claimed-vs-shown-and-ecosystem-audit-issue1-hypothesis-supported-no-test | yes | no |  | hyperbolic-blood-plasma:p-image-metrics-not-a-test |
| hyperbolic-blood-plasma:f-claimed-vs-shown-and-ecosystem-audit-issue8-significant-no-test | yes | no |  | hyperbolic-blood-plasma:p-image-metrics-not-a-test |
| hyperbolic-blood-plasma:f-claimed-vs-shown-and-ecosystem-audit-no-cv-model-significant | yes | no |  | hyperbolic-blood-plasma:p-other-models-at-chance |
| hyperbolic-blood-plasma:f-claimed-vs-shown-and-ecosystem-audit-one-lysis-photo-n1 | yes | no |  | hyperbolic-blood-plasma:p-image-metrics-not-a-test |
| hyperbolic-blood-plasma:f-claimed-vs-shown-and-ecosystem-audit-prereg-after-first-session | yes | no |  | hyperbolic-blood-plasma:p-prereg-outcomes-unmeasured |
| hyperbolic-blood-plasma:f-claimed-vs-shown-and-ecosystem-readme-clot-area-minus-42 | yes | no |  | hyperbolic-blood-plasma:p-image-metrics-not-a-test |
| hyperbolic-blood-plasma:f-claimed-vs-shown-and-ecosystem-readme-clot-count-minus-37 | yes | no |  | hyperbolic-blood-plasma:p-image-metrics-not-a-test |
| hyperbolic-blood-plasma:f-claimed-vs-shown-and-ecosystem-readme-p-0027-significant | yes | no |  | hyperbolic-blood-plasma:p-best-llm-run-confounded |
| hyperbolic-blood-plasma:f-claimed-vs-shown-and-ecosystem-readme-preregistered-before-data | yes | no |  | hyperbolic-blood-plasma:p-prereg-outcomes-unmeasured |
| hyperbolic-blood-plasma:f-claimed-vs-shown-and-ecosystem-readme-reproducible-signal | yes | no |  | hyperbolic-blood-plasma:p-other-models-at-chance |
| hyperbolic-blood-plasma:f-design-protocol-prereg-null-no-coagulation-measurement | yes | no |  | hyperbolic-blood-plasma:p-direct-measurement-absent |
| hyperbolic-blood-plasma:f-design-protocol-prereg-null-registered-outcomes-not-measured | yes | no |  | hyperbolic-blood-plasma:p-prereg-outcomes-unmeasured |
| hyperbolic-blood-plasma:f-design-protocol-prereg-obs-blind-map-fixed-letter-b-is-ch19 | yes | no |  | hyperbolic-blood-plasma:p-best-llm-run-confounded |
| hyperbolic-blood-plasma:f-design-protocol-prereg-obs-independent-unit-is-donor | yes | no |  | hyperbolic-blood-plasma:p-image-metrics-not-a-test |
| hyperbolic-blood-plasma:f-design-protocol-prereg-obs-p-value-0027-vs-exact-0024 | yes | no |  | hyperbolic-blood-plasma:p-best-llm-run-confounded |
| hyperbolic-blood-plasma:f-design-protocol-prereg-open-osf-contents-not-verified | yes | no |  | hyperbolic-blood-plasma:p-prereg-outcomes-unmeasured |
| hyperbolic-blood-plasma:f-design-protocol-prereg-prereg-date-2026-01-25 | yes | no |  | hyperbolic-blood-plasma:p-prereg-outcomes-unmeasured |
| hyperbolic-blood-plasma:f-design-protocol-prereg-prereg-primary-outcomes-clot-time-degradation | yes | no |  | hyperbolic-blood-plasma:p-prereg-outcomes-unmeasured |
| hyperbolic-blood-plasma:f-design-protocol-prereg-prereg-statistical-criteria | yes | no |  | hyperbolic-blood-plasma:p-prereg-outcomes-unmeasured |
| hyperbolic-blood-plasma:f-design-protocol-prereg-refuted-prereg-before-data-collection | yes | no |  | hyperbolic-blood-plasma:p-prereg-outcomes-unmeasured |
| hyperbolic-blood-plasma:f-design-protocol-prereg-review-best-cv-result-inconclusive | yes | no |  | hyperbolic-blood-plasma:p-other-models-at-chance |
| hyperbolic-blood-plasma:f-design-protocol-prereg-review-issue8-significance-unsupported | yes | no |  | hyperbolic-blood-plasma:p-image-metrics-not-a-test |
| hyperbolic-blood-plasma:f-design-protocol-prereg-review-prereg-title-general-theme | yes | no |  | hyperbolic-blood-plasma:p-prereg-outcomes-unmeasured |
| hyperbolic-blood-plasma:f-donor-sessions-hub-ch19-clot-count | yes | no |  | hyperbolic-blood-plasma:p-image-metrics-not-a-test |
| hyperbolic-blood-plasma:f-donor-sessions-hub-ch21-clot-count-null | yes | no |  | hyperbolic-blood-plasma:p-image-metrics-not-a-test |
| hyperbolic-blood-plasma:f-donor-sessions-hub-clot-area | yes | no |  | hyperbolic-blood-plasma:p-image-metrics-not-a-test |
| hyperbolic-blood-plasma:f-donor-sessions-hub-gemini-ch19-significant | yes | no |  | hyperbolic-blood-plasma:p-best-llm-run-confounded |
| hyperbolic-blood-plasma:f-donor-sessions-i3-coagulation-assays-planned | yes | no |  | hyperbolic-blood-plasma:p-direct-measurement-absent |
| hyperbolic-blood-plasma:f-early-reports-and-planned-work-antibiotics-patients-artifact | yes | no |  | hyperbolic-blood-plasma:p-image-metrics-not-a-test |
| hyperbolic-blood-plasma:f-early-reports-and-planned-work-claim-statistically-distinguishable | yes | no |  | hyperbolic-blood-plasma:p-image-metrics-not-a-test |
| hyperbolic-blood-plasma:f-early-reports-and-planned-work-cv-clot-count-ch19-minus-37 | yes | no |  | hyperbolic-blood-plasma:p-image-metrics-not-a-test |
| hyperbolic-blood-plasma:f-early-reports-and-planned-work-cv-segment-analysis-rejected-95-false-positive | yes | no |  | hyperbolic-blood-plasma:p-image-metrics-not-a-test |
| hyperbolic-blood-plasma:f-early-reports-and-planned-work-interp-fewer-clots-means-faster-lysis | yes | no |  | hyperbolic-blood-plasma:p-image-metrics-not-a-test |
| hyperbolic-blood-plasma:f-early-reports-and-planned-work-issue5-ddimer-only-ch19-elevated | yes | no |  | hyperbolic-blood-plasma:p-direct-measurement-absent |
| hyperbolic-blood-plasma:f-early-reports-and-planned-work-issue5-fibrinogen-clot-area-r-072 | yes | no |  | hyperbolic-blood-plasma:p-direct-measurement-absent |
| hyperbolic-blood-plasma:f-early-reports-and-planned-work-llm-not-blinded-context-given | yes | no |  | hyperbolic-blood-plasma:p-image-metrics-not-a-test |
| hyperbolic-blood-plasma:f-early-reports-and-planned-work-llm-single-model-no-interrater | yes | no |  | hyperbolic-blood-plasma:p-image-metrics-not-a-test |
| hyperbolic-blood-plasma:f-early-reports-and-planned-work-llm-small-sample-no-significance-test | yes | no |  | hyperbolic-blood-plasma:p-image-metrics-not-a-test |
| hyperbolic-blood-plasma:f-early-reports-and-planned-work-llm-vision-validated-primary-tool | yes | no |  | hyperbolic-blood-plasma:p-image-metrics-not-a-test |
| hyperbolic-blood-plasma:f-early-reports-and-planned-work-no-biochemical-data-in-early-report | yes | no |  | hyperbolic-blood-plasma:p-direct-measurement-absent |
| hyperbolic-blood-plasma:f-issues-protocol-and-publication-ch19-clot-area-minus-42 | yes | no |  | hyperbolic-blood-plasma:p-image-metrics-not-a-test |
| hyperbolic-blood-plasma:f-issues-protocol-and-publication-ch19-clot-count-minus-37 | yes | no |  | hyperbolic-blood-plasma:p-image-metrics-not-a-test |
| hyperbolic-blood-plasma:f-issues-protocol-and-publication-ch19-only-lysis-one-case | yes | no |  | hyperbolic-blood-plasma:p-image-metrics-not-a-test |
| hyperbolic-blood-plasma:f-issues-protocol-and-publication-ch21-clot-count-unchanged | yes | no |  | hyperbolic-blood-plasma:p-image-metrics-not-a-test |
| hyperbolic-blood-plasma:f-issues-protocol-and-publication-dinov2-linear-probe-47-4-not-significant | yes | no |  | hyperbolic-blood-plasma:p-other-models-at-chance |
| hyperbolic-blood-plasma:f-issues-protocol-and-publication-gemini-25-flash-accuracy-57-9 | yes | no |  | hyperbolic-blood-plasma:p-best-llm-run-confounded |
| hyperbolic-blood-plasma:f-issues-protocol-and-publication-hypothesis-supported | yes | no |  | hyperbolic-blood-plasma:p-image-metrics-not-a-test |
| hyperbolic-blood-plasma:f-issues-protocol-and-publication-limitation-antibiotics-two-patients | yes | no |  | hyperbolic-blood-plasma:p-image-metrics-not-a-test |
| hyperbolic-blood-plasma:f-issues-protocol-and-publication-limitation-photo-angles-noise | yes | no |  | hyperbolic-blood-plasma:p-image-metrics-not-a-test |
| hyperbolic-blood-plasma:f-issues-protocol-and-publication-limitation-small-sample-significance | yes | no |  | hyperbolic-blood-plasma:p-image-metrics-not-a-test |
| hyperbolic-blood-plasma:f-issues-protocol-and-publication-limitation-visual-only-no-biochem | yes | no |  | hyperbolic-blood-plasma:p-direct-measurement-absent |
| hyperbolic-blood-plasma:f-issues-protocol-and-publication-llm-signal-not-proof-of-effect | yes | no |  | hyperbolic-blood-plasma:p-other-models-at-chance |
| hyperbolic-blood-plasma:f-issues-protocol-and-publication-medical-models-at-chance | yes | no |  | hyperbolic-blood-plasma:p-other-models-at-chance |
| hyperbolic-blood-plasma:f-issues-protocol-and-publication-publication-claims-significant-findings-ready | yes | no |  | hyperbolic-blood-plasma:p-image-metrics-not-a-test |
| hyperbolic-saccharomyces:f-p1-thesis-readme-analysed-data-single-batch | yes | no |  | hyperbolic-saccharomyces:p-status-preliminary |
| hyperbolic-saccharomyces:f-p1-thesis-readme-blinding-at-scoring-only | yes | no |  | hyperbolic-saccharomyces:p-order-reflects-channel |
| hyperbolic-saccharomyces:f-p1-thesis-readme-caveat-two-of-three-cycles | yes | no |  | hyperbolic-saccharomyces:p-order-reflects-channel |
| hyperbolic-saccharomyces:f-p1-thesis-readme-channel-label-from-journal | yes | no |  | hyperbolic-saccharomyces:p-order-reflects-channel |
| hyperbolic-saccharomyces:f-p1-thesis-readme-fermentation-viability-untested | yes | no |  | hyperbolic-saccharomyces:p-status-preliminary |
| hyperbolic-saccharomyces:f-p1-thesis-readme-first-batch-no-viability-stain | yes | no |  | hyperbolic-saccharomyces:p-status-preliminary |
| hyperbolic-saccharomyces:f-p1-thesis-readme-numbers-reproduce-report | yes | no |  | hyperbolic-saccharomyces:p-order-reflects-channel |
| hyperbolic-saccharomyces:f-p1-thesis-readme-only-density-signal-shown | yes | no |  | hyperbolic-saccharomyces:p-status-preliminary |
| hyperbolic-saccharomyces:f-p1-thesis-readme-p-values-descriptive | yes | no |  | hyperbolic-saccharomyces:p-order-reflects-channel |
| hyperbolic-saccharomyces:f-p1-thesis-readme-readme-reproducible-vs-report | yes | no |  | hyperbolic-saccharomyces:p-status-preliminary |
| hyperbolic-saccharomyces:f-p1-thesis-readme-registered-programme-fermentation | yes | no |  | hyperbolic-saccharomyces:p-status-preliminary |
| hyperbolic-saccharomyces:f-p1-thesis-readme-results-do-not-establish-effect | yes | no |  | hyperbolic-saccharomyces:p-status-preliminary |
| hyperbolic-saccharomyces:f-p2-density-results-agreement-100x | yes | no |  | hyperbolic-saccharomyces:p-density-order |
| hyperbolic-saccharomyces:f-p2-density-results-agreement-10x | yes | no |  | hyperbolic-saccharomyces:p-density-order |
| hyperbolic-saccharomyces:f-p2-density-results-area-all-channels-smaller | yes | no |  | hyperbolic-saccharomyces:p-ch19-division-not-supported |
| hyperbolic-saccharomyces:f-p2-density-results-area-not-diagnostic | yes | no |  | hyperbolic-saccharomyces:p-ch19-division-not-supported |
| hyperbolic-saccharomyces:f-p2-density-results-ch19-area | yes | no |  | hyperbolic-saccharomyces:p-ch19-division-not-supported |
| hyperbolic-saccharomyces:f-p2-density-results-ch19-budding-flat | yes | no |  | hyperbolic-saccharomyces:p-ch19-division-not-supported |
| hyperbolic-saccharomyces:f-p2-density-results-ch19-count-expected | yes | no |  | hyperbolic-saccharomyces:p-ch19-division-not-supported |
| hyperbolic-saccharomyces:f-p2-density-results-ch19-kinetic-untestable | yes | no |  | hyperbolic-saccharomyces:p-ch19-division-not-supported |
| hyperbolic-saccharomyces:f-p2-density-results-ch19-not-elongated | yes | no |  | hyperbolic-saccharomyces:p-ch19-division-not-supported |
| hyperbolic-saccharomyces:f-p2-density-results-ch19-verdict-unsupported | yes | no |  | hyperbolic-saccharomyces:p-ch19-division-not-supported |
| hyperbolic-saccharomyces:f-p2-density-results-combined-evidence-verdict | yes | no |  | hyperbolic-saccharomyces:p-status-preliminary |
| hyperbolic-saccharomyces:f-p2-density-results-confirmation-needs-5 | yes | no |  | hyperbolic-saccharomyces:p-status-preliminary |
| hyperbolic-saccharomyces:f-p2-density-results-confound-not-excluded | yes | no |  | hyperbolic-saccharomyces:p-order-reflects-channel |
| hyperbolic-saccharomyces:f-p2-density-results-count-ch17-plus83 | yes | no |  | hyperbolic-saccharomyces:p-density-order |
| hyperbolic-saccharomyces:f-p2-density-results-count-ch19-equals-control | yes | no |  | hyperbolic-saccharomyces:p-ch19-division-not-supported, hyperbolic-saccharomyces:p-density-order |
| hyperbolic-saccharomyces:f-p2-density-results-count-ch21-minus21 | yes | no |  | hyperbolic-saccharomyces:p-density-order |
| hyperbolic-saccharomyces:f-p2-density-results-count-n2-cycles | yes | no |  | hyperbolic-saccharomyces:p-order-reflects-channel |
| hyperbolic-saccharomyces:f-p2-density-results-count-order | yes | no |  | hyperbolic-saccharomyces:p-density-order |
| hyperbolic-saccharomyces:f-p2-density-results-count-undercount | yes | no |  | hyperbolic-saccharomyces:p-density-order, hyperbolic-saccharomyces:p-measurement-validity |
| hyperbolic-saccharomyces:f-p2-density-results-cycle1-protocol | yes | no |  | hyperbolic-saccharomyces:p-order-reflects-channel |
| hyperbolic-saccharomyces:f-p2-density-results-cycle1-reversal | yes | no |  | hyperbolic-saccharomyces:p-density-order |
| hyperbolic-saccharomyces:f-p2-density-results-cycle1-robust | yes | no |  | hyperbolic-saccharomyces:p-density-order |
| hyperbolic-saccharomyces:f-p2-density-results-journal-mapping-coverage | yes | no |  | hyperbolic-saccharomyces:p-order-reflects-channel |
| hyperbolic-saccharomyces:f-p2-density-results-llm-order | yes | no |  | hyperbolic-saccharomyces:p-density-order |
| hyperbolic-saccharomyces:f-p2-density-results-methods-not-independent | yes | no |  | hyperbolic-saccharomyces:p-order-reflects-channel |
| hyperbolic-saccharomyces:f-p2-density-results-no-fermentation-data | yes | no |  | hyperbolic-saccharomyces:p-status-preliminary |
| hyperbolic-saccharomyces:f-p2-density-results-no-scale-bar | yes | no |  | hyperbolic-saccharomyces:p-order-reflects-channel |
| hyperbolic-saccharomyces:f-p2-density-results-no-viability | yes | no |  | hyperbolic-saccharomyces:p-status-preliminary |
| hyperbolic-saccharomyces:f-p2-density-results-order-all-methods | yes | no |  | hyperbolic-saccharomyces:p-density-order |
| hyperbolic-saccharomyces:f-p2-density-results-percycle-rank | yes | no |  | hyperbolic-saccharomyces:p-density-order |
| hyperbolic-saccharomyces:f-p2-density-results-pseudoreplication | yes | no |  | hyperbolic-saccharomyces:p-order-reflects-channel |
| hyperbolic-saccharomyces:f-p2-density-results-two-of-three | yes | no |  | hyperbolic-saccharomyces:p-density-order |
| hyperbolic-saccharomyces:f-p4-archive-fieldlit-reproducible-directional-effect | yes | no |  | hyperbolic-saccharomyces:p-status-preliminary |
| hyperbolic-saccharomyces:f-p5-notes-pseudorep-study-pilot-not-blind | yes | no |  | hyperbolic-saccharomyces:p-order-reflects-channel |
| qtdsa:f-guides-delay-model-unvalidated | yes | no |  | qtdsa:p-delay-compensation |
| qtdsa:f-guides-no-binary-files-in-history | yes | no |  | qtdsa:p-concept-stage |
| qtdsa:f-guides-not-a-measured-result | yes | no |  | qtdsa:p-concept-stage |
| qtdsa:f-guides-purpose-no-hypothesis | yes | no |  | qtdsa:p-principle |
| qtdsa:f-guides-quantum-grade-undefined | yes | no |  | qtdsa:p-principle |
| qtdsa:f-guides-roadmap-four-phases-plan | yes | no |  | qtdsa:p-concept-stage |
| qtdsa:f-guides-validation-by-identical-signal | yes | no |  | qtdsa:p-measurement-core |
| qtdsa:f-spec-channels-min8-target16-64 | yes | no |  | qtdsa:p-heterogeneous-array |
| qtdsa:f-spec-concept-stage-no-hardware | yes | no |  | qtdsa:p-concept-stage |
| qtdsa:f-spec-delay-comp-phase2 | yes | no |  | qtdsa:p-delay-compensation |
| qtdsa:f-spec-delay-model | yes | no |  | qtdsa:p-delay-compensation |
| qtdsa:f-spec-environmental-factors | yes | no |  | qtdsa:p-measurement-core |
| qtdsa:f-spec-fpga-tdc-core | yes | no |  | qtdsa:p-measurement-core |
| qtdsa:f-spec-heterogeneous-array | yes | no |  | qtdsa:p-heterogeneous-array |
| qtdsa:f-spec-inconsistency-delay-sources-vs-terms | yes | no |  | qtdsa:p-delay-compensation |
| qtdsa:f-spec-inconsistency-phase1-vs-min8 | yes | no |  | qtdsa:p-heterogeneous-array |
| qtdsa:f-spec-inconsistency-resolution-wording | yes | no |  | qtdsa:p-measurement-core |
| qtdsa:f-spec-mcu-auxiliary | yes | no |  | qtdsa:p-heterogeneous-array |
| qtdsa:f-spec-metrics-allan | yes | no |  | qtdsa:p-measurement-core, qtdsa:p-metrics |
| qtdsa:f-spec-no-validated-result | yes | no |  | qtdsa:p-concept-stage |
| qtdsa:f-spec-not-a-clock | yes | no |  | qtdsa:p-principle |
| qtdsa:f-spec-principle-indirect | yes | no |  | qtdsa:p-principle |
| qtdsa:f-spec-quartz-range | yes | no |  | qtdsa:p-heterogeneous-array |
| qtdsa:f-spec-quartz-wireless-limits | yes | no |  | qtdsa:p-heterogeneous-array |
| qtdsa:f-spec-resolution-10-50ps | yes | no |  | qtdsa:p-measurement-core |
| qtdsa:f-spec-roadmap-none-started | yes | no |  | qtdsa:p-concept-stage |
| qtdsa:f-spec-structure-only-readme | yes | no |  | qtdsa:p-concept-stage |
| qtdsa:f-spec-ui-scale-nanoseconds | yes | no |  | qtdsa:p-measurement-core |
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
| uap-reverse-engineering:f-dubna-element115-refs-no-antigravity-observed | yes | no |  | uap-reverse-engineering:p-archives-record-not-validate |
| uap-reverse-engineering:f-lazar-chernobrov-core-lazar-honest-assessment-consistency | yes | no |  | uap-reverse-engineering:p-archives-record-not-validate |
| uap-reverse-engineering:f-lazar-chernobrov-core-lazar-no-public-replication-of-mechanisms | yes | no |  | uap-reverse-engineering:p-archives-record-not-validate |
| uap-reverse-engineering:f-lazar-chernobrov-core-lazar-unfalsifiable-with-public-evidence | yes | no |  | uap-reverse-engineering:p-archives-record-not-validate |
| uap-reverse-engineering:f-pursue-archive-r01-no-sensor-data-no-hardware | yes | no |  | uap-reverse-engineering:p-archives-record-not-validate |
| uap-reverse-engineering:f-track1-experiment-ai-control-neither-confirms-nor-excludes | yes | no |  | uap-reverse-engineering:p-vision-no-discrimination |
| uap-reverse-engineering:f-track1-experiment-ai-control-within-fossil-range | yes | no |  | uap-reverse-engineering:p-vision-no-discrimination |
| uap-reverse-engineering:f-track1-experiment-ai-lab-analysis-not-done | yes | no |  | uap-reverse-engineering:p-no-validation |
| uap-reverse-engineering:f-track1-experiment-ai-siglip-crop-0-98 | yes | no |  | uap-reverse-engineering:p-vision-no-discrimination |
| uap-reverse-engineering:f-track1-experiment-ai-siglip-full-photo-0-89 | yes | no |  | uap-reverse-engineering:p-vision-no-discrimination |
| uap-reverse-engineering:f-track1-experiment-ecp-blinding-compromised | yes | no |  | uap-reverse-engineering:p-ecp-matches-descriptive |
| uap-reverse-engineering:f-track1-experiment-ecp-counts-descriptive | yes | no |  | uap-reverse-engineering:p-ecp-matches-descriptive |
| uap-reverse-engineering:f-track1-experiment-ecp-exact-without-reference-value | yes | no |  | uap-reverse-engineering:p-ecp-matches-descriptive |
| uap-reverse-engineering:f-track1-experiment-ecp-hypothesis-generation-only | yes | no |  | uap-reverse-engineering:p-ecp-matches-descriptive-detail, uap-reverse-engineering:p-no-validation |
| uap-reverse-engineering:f-track1-experiment-ecp-no-independent-convergence | yes | no |  | uap-reverse-engineering:p-ecp-matches-descriptive |
| uap-reverse-engineering:f-track1-experiment-ecp-scoring-post-hoc-no-baseline | yes | no |  | uap-reverse-engineering:p-ecp-matches-descriptive |
| uap-reverse-engineering:f-track1-experiment-no-patent-for-study | yes | no |  | uap-reverse-engineering:p-no-validation |
| uap-reverse-engineering:f-track1-experiment-prereg-none | yes | no |  | uap-reverse-engineering:p-no-validation |

## 8. Лента изменений

Изменения статусов с прошлой сборки: [changes.md](changes.md).

## 9. Устаревшее — не перепроверено больше 365 дней

Нет.

## 10. Что можно говорить вовне

### hyperbolic-agricultural

- Исследование заключает, что контрольный и обработанный наборы надёжно различимы на уровне кадров по нескольким пиксельным каналам, но результат предварительный и не подтверждающий и не отделяет биологию обработки от различий образцов или сессий; это не доказательство эффекта обработки. — `hyperbolic-agricultural:f-pattern-embedding-conclusion-distinguishable-not-causal` · задокументировано/E1 *(с оговоркой)*


---

↑ [Карта сайта](../README.ru.md)

[↑ Наверх](#) · [Научный хаб ASRP](../../README.ru.md) · [Карта сайта](../README.ru.md)
