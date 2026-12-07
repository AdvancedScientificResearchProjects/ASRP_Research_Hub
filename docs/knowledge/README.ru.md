# Хаб исследований — виды знаний

Сгенерировано `tools/build_knowledge_views.py` из уголков знаний (ADR-0006). Руками не править.

Видимость: хаб **закрытый** — показаны все выводы.

**Уголки:** 15 / 15 · выводов 4874

[English](README.md) · [Русский](README.ru.md)

## 0. Реестр утверждений — одно утверждение, несколько исследований

Из `knowledge/claims.yaml` хаба (ADR-0007 D3).

| утверждение | формулировка | уголки | то же/поддерживают | подрывают | уточняют | лучший уровень | не прошли проверку |
|---|---|---|---|---|---|---|---|
| c-patent-application-is-not-validation | Патентная заявка — это заявление прав, а не выданный патент и не научное подтверждение описанного эффекта. | 12 | asrp-drift, axionetic-art, banchenko-dream-research, gms, hyperbolic-agricultural, hyperbolic-blood-plasma, hyperbolic-daat-crystal, hyperbolic-emitter-programs, hyperbolic-platform, hyperbolic-saccharomyces, inspira-x, qtdsa | hyperbolic-blood-plasma | hyperbolic-platform, inspira-x | E1 | 1 |
| c-asrp-self-published-work-is-not-independent-validation | Собственные статьи, обзоры и отчёты ASRP (собственный префикс DOI, общие авторы, самоцитирование) не являются независимой валидацией её методов и устройств. | 8 | asrp-drift, axionetic-art, banchenko-dream-research, gms, hyperbolic-daat-crystal, inspira-x, research-hub, uap-reverse-engineering |  |  | E1 | 1 |
| c-ecosystem-patents-applications-not-granted | Все патентные позиции ASRP, учтённые в этих исследованиях (GFS, drift, Inspira-X, ASRP.art, биофотоника), — поданные или утратившие силу заявки, а не выданные патенты, поэтому ни одна не служит валидацией. | 8 | asrp-drift, axionetic-art, global-forecasting-system, gms, inspira-x, qtdsa |  | axionetic-art, banchenko-dream-research, global-forecasting-system, hyperbolic-agricultural | E1 | 1 |
| c-gfs-patent-applicants-individuals-not-llp | В заявке KZ 2025/1096.1 (GFS) заявителями названы три физических лица, а не ТОО ASRP; утверждения ASRP, что патентом владеет ТОО, и указания правообладателя по другим заявкам ASRP не проверены. | 8 | axionetic-art, global-forecasting-system | asrp-drift, gms, hyperbolic-platform, inspira-x | asrp-drift, gms, hyperbolic-agricultural, hyperbolic-platform, inspira-x, qtdsa | E1 | 3 |
| c-asrp-science-self-published-not-independent-validation | Статьи и отчёты ASRP Science (префикс DOI 10.66082, собственный префикс Crossref у ASRP) издаёт сам ASRP; они не проходят независимое рецензирование и не являются независимой проверкой, но несколько исследований используют их как опорное доказательство. | 7 | asrp-drift, banchenko-dream-research, global-forecasting-system, hyperbolic-daat-crystal, hyperbolic-platform, inspira-x |  | hyperbolic-blood-plasma | E1 |  |
| c-studies-are-specifications-without-experimental-data | Многие репозитории исследований ASRP содержат только спецификации, инвентари или планы, без экспериментов, измерений, наборов данных и результатов протоколов за заявленными утверждениями. | 7 | asrp-drift, axionetic-art, gms, hyperbolic-daat-crystal, hyperbolic-emitter-programs, hyperbolic-platform, qtdsa |  |  | E1 |  |
| c-uncontrolled-pilots-cannot-attribute-effect | Пилоты «до/после» без контрольной группы, рандомизации и ослепления (синхронизация снов, пилот дыхания на 77 человек, исследование альфа на 25 пациентах, сессия ECP) не позволяют приписать наблюдаемое изменение вмешательству. | 7 | asrp-drift, banchenko-dream-research, hyperbolic-agricultural, hyperbolic-daat-crystal, inspira-x, research-hub, uap-reverse-engineering |  | research-hub | E1 |  |
| c-asrp-doi-misattribution-recurring | В материалах ASRP неоднократно указан не тот DOI или проверка DOI ведётся непоследовательно (DOI IIMJ принадлежит статье о снах, а не GFS и не drift; DOI проекта OSF выдан за DOI белой книги; DOI Inspira-X и GFS перепутаны). | 6 | asrp-drift, banchenko-dream-research, global-forecasting-system, gms, hyperbolic-platform, inspira-x |  |  | E1 |  |
| c-channel-meaning-undefined | У номеров каналов (17, 19, 21) нет заявленной физической спецификации: это метки, направление эффекта которых взято из одного внутреннего источника, а не из документированного физического параметра. | 6 | hyperbolic-agricultural, hyperbolic-blood-plasma, hyperbolic-daat-crystal, hyperbolic-emitter-programs, hyperbolic-platform, hyperbolic-saccharomyces |  |  | E1 |  |
| c-no-direct-primary-endpoint-measured | Ни в одном из исследований гиперболического поля не измерена прямая первичная конечная точка под эмиттером (время свёртывания и фибриноген, брожение и жизнеспособность, рост и урожай в испытании, ВСР у людей); есть лишь косвенные сигналы по изображениям. | 6 | hyperbolic-agricultural, hyperbolic-blood-plasma, hyperbolic-daat-crystal, hyperbolic-emitter-programs, hyperbolic-platform, hyperbolic-saccharomyces |  |  | E1 |  |
| c-all-asrp-results-preliminary-not-confirmatory | Все результаты ASRP по гиперболическому полю (плазма, дрожжи, растения, человек) предварительные или поисковые (уровень C); подтверждающих нет. | 5 | hyperbolic-agricultural, hyperbolic-blood-plasma, hyperbolic-daat-crystal, hyperbolic-platform, hyperbolic-saccharomyces |  |  | E1 |  |
| c-asrp-ecosystem-cross-references-not-independent | Согласие репозиториев ASRP друг о друге (модуль, питает, общие слои, общий whitepaper) исходит из одного авторского конвейера с пересекающимися авторами; это перекрёстная согласованность, а не независимое подтверждение. | 5 | asrp-drift, banchenko-dream-research, hyperbolic-daat-crystal, hyperbolic-platform |  | global-forecasting-system | E1 |  |
| c-asrp-texts-misreport-or-overstate-cited-literature | Тексты ASRP часто искажают, преувеличивают или неверно атрибутируют цитируемые источники; независимые заметки о чтении относят заметную долю ссылок к преувеличенным или искажённым. | 5 | banchenko-dream-research, global-forecasting-system, hyperbolic-daat-crystal, hyperbolic-saccharomyces, inspira-x |  | hyperbolic-saccharomyces | E1 |  |
| c-banchenko-algorithm-induces-lucid-dreams | Алгоритм Банченко с высокой вероятностью вызывает осознанные сны и работает для всех: заявлено по 18 добровольцам, из которых 11 выбыли и 7 завершили, а успех оценён по самоотчётам. | 5 | asrp-drift, axionetic-art, banchenko-dream-research, global-forecasting-system, research-hub |  | banchenko-dream-research, research-hub | E1 |  |
| c-gfs-patent-row-is-template-boilerplate | Строка о патенте GFS (и таблица из четырёх патентных позиций) в README других исследований — скопированный шаблон, а не независимое свидетельство связи с GFS или собственной интеллектуальной собственности исследования. | 5 | asrp-drift, global-forecasting-system, hyperbolic-agricultural, hyperbolic-platform, qtdsa |  |  | E1 |  |
| c-hfield-shifts-kinetics-across-substrates | Одно и то же H-поле (гиперболический эмиттер) смещает кинетику несвязанных биологических систем (семена, плазма крови, дрожжи, вегетативное состояние человека), и такую сходимость трудно объяснить артефактами конкретного субстрата. | 5 | hyperbolic-platform, hyperbolic-saccharomyces | hyperbolic-agricultural, hyperbolic-blood-plasma, hyperbolic-daat-crystal, hyperbolic-platform, hyperbolic-saccharomyces | hyperbolic-platform, hyperbolic-saccharomyces | E2 | 3 |
| c-no-preregistration-or-ethics | Эксперименты программы не предзарегистрированы, подтверждённого одобрения этики и сырых данных нет, поэтому статус подтверждающих им недоступен. | 5 | axionetic-art, inspira-x, uap-reverse-engineering |  | asrp-drift, banchenko-dream-research | E1 |  |
| c-patent-exam-stage-substantive-examination | Заявка KZ 2025/1095.1 находится на стадии экспертизы по существу. | 5 | hyperbolic-daat-crystal, hyperbolic-saccharomyces | hyperbolic-agricultural, hyperbolic-platform | hyperbolic-blood-plasma, hyperbolic-platform | E1 |  |
| c-preregistration-before-data-not-established | Исследования гиперболического поля были предварительно зарегистрированы на OSF до сбора данных, и затем проверялись зарегистрированные первичные исходы. | 5 | hyperbolic-blood-plasma, hyperbolic-saccharomyces | hyperbolic-blood-plasma, hyperbolic-saccharomyces | hyperbolic-agricultural, hyperbolic-daat-crystal, hyperbolic-platform, hyperbolic-saccharomyces | E1 | 1 |
| c-anomalous-anticipation-psi-effects-contested | Эффекты аномального предвосхищения и ESP во сне реальны и кумулятивно подтверждены; данные предрегистрированных репликаций говорят обратное. | 4 | global-forecasting-system, research-hub | global-forecasting-system | axionetic-art, banchenko-dream-research, global-forecasting-system | E1 |  |
| c-asrp-papers-number-mismatches | В нескольких работах ASRP цифры не сходятся с собственными подсчётами, таблицами или аннотацией (158 снов делятся как 136; падение осознанных снов названо 33%, а на деле 22,6%; частота осознанных «осталась стабильной», хотя число упало; «100%» при росте доли с 1/6 до 8/30; проценты в таблицах не пересчитываются). | 4 | banchenko-dream-research, global-forecasting-system, inspira-x, research-hub |  |  | E1 | 1 |
| c-gfs-paper2-doi-and-attribution | DOI 10.33425/2690-8077.1119 принадлежит статье по прогнозированию GFS (Japan Journal of Research, 2024) и никакой другой статье ASRP; у ASRP есть задокументированная история неверно приписанных DOI. | 4 | banchenko-dream-research, global-forecasting-system, hyperbolic-platform, inspira-x |  |  | E1 |  |
| c-gms-rests-on-single-shared-whitepaper | GMS (токенизированные состояния сознания) подкреплена общим whitepaper GMS/GFS (DOI 10.33140/JIBF.03.01.03), который устанавливает рабочий механизм хранения и обмена ментальными объектами. | 4 | global-forecasting-system, gms, research-hub | research-hub | axionetic-art | E1 | 1 |
| c-pilot-sample-sizes-too-small-to-detect-hypothesised-effects | Размеры выборок в пилотах и зарегистрированных планах ASRP слишком малы, чтобы обнаружить или исключить предполагаемые эффекты. | 4 | hyperbolic-blood-plasma, hyperbolic-daat-crystal, hyperbolic-saccharomyces, research-hub |  |  | E2 | 1 |
| c-plasma-ch19-more-clotting | Плазма крови при канале 19 эмиттера сворачивается больше или быстрее контроля (78% против 65%), а при канале 21 - меньше (41%), что выявлено слепой классификацией изображений. | 4 | hyperbolic-blood-plasma, hyperbolic-daat-crystal, hyperbolic-platform | hyperbolic-agricultural, hyperbolic-blood-plasma, hyperbolic-daat-crystal, hyperbolic-platform |  | E1 |  |
| c-preregistration-did-not-fix-analysis-before-data | Там, где исследования ASRP ссылаются на пререгистрацию, она не показывает, что исходы и анализ были заданы до данных: даты позже данных, зарегистрированные исходы не измерены или отличаются от анализируемых, либо регистрации нет. | 4 | hyperbolic-agricultural, hyperbolic-blood-plasma, hyperbolic-saccharomyces, uap-reverse-engineering |  |  | E1 |  |
| c-pseudoreplication-inflates-pilot-statistics | Кадры, поля или триплеты одного образца или донора - псевдореплики, поэтому статистика по кадрам в пилотах ASRP завышает доказательность; независимая единица - растение, цикл или донор. | 4 | hyperbolic-agricultural, hyperbolic-blood-plasma, hyperbolic-daat-crystal, hyperbolic-saccharomyces |  |  | E1 |  |
| c-yeast-ch17-more-cells | При канале 17 эмиттера у S. cerevisiae примерно на 83% больше клеток, чем в контроле (205 против 112 на поле) в циклах 2-3, а при канале 21 - примерно на 21% меньше. | 4 | hyperbolic-agricultural, hyperbolic-daat-crystal, hyperbolic-platform, hyperbolic-saccharomyces | hyperbolic-daat-crystal, hyperbolic-saccharomyces | hyperbolic-saccharomyces | E2 | 1 |
| c-ai-agent-reviews-are-not-independent-review | Рецензии, аудиты и критика, выполненные ИИ-агентами или ассистентами того же проекта, не являются независимой проверкой и не заменяют живого скептика или внешнего эксперта. | 3 | axionetic-art, hyperbolic-agricultural, hyperbolic-emitter-programs |  |  | E1 | 1 |
| c-alpha-mechanism-no-unified-theory | Механизмы и функции альфа-ритма не сходятся в единую теорию, а гипотезы о «проигрывании» зрительных образов альфа-ритмом не доказаны, поэтому теоретическая база альфа-коррекции остаётся открытой. | 3 | asrp-drift, axionetic-art, research-hub |  |  | E1 |  |
| c-asrp-citations-misreport-sources | Ссылки в статьях ASRP не соответствуют источникам: списки литературы скопированы из других обзоров и в основном не цитируются, номера ссылок не совпадают, источники преувеличены (красный свет, хлорелла). | 3 | banchenko-dream-research, inspira-x, research-hub |  |  | E1 | 1 |
| c-asrp-names-reused-for-different-things | В исследованиях ASRP одни и те же названия обозначают разные вещи (Banchenko-Market — модель NFT-финансирования науки и рынок состояний сознания; Banchenko-Technology — пакет снов и метод прогнозирования; Foresight и Forecasting System), поэтому перекрёстные ссылки неоднозначны. | 3 | banchenko-dream-research, global-forecasting-system, gms |  | global-forecasting-system | E1 | 2 |
| c-bci-review-vendor-specs-not-measured | Технический обзор BCI от ASRP — это сводка заявленных производителями характеристик (с внутренними противоречиями), а не собственные измерения авторов; исследование drift его содержание не читало. | 3 | asrp-drift, axionetic-art, research-hub |  | asrp-drift | E1 | 1 |
| c-biosensor-input-to-gfs-not-implemented | Рассказ о том, что биосенсорные данные (ЭЭГ, КГР, ВНС, генетика) из drift или Arcanum12th питают GFS, ничем не реализован: GFS принимает только свободный текст, бот шлёт только текст снов, ни одно исследование не документирует поток данных со своей стороны. | 3 | asrp-drift, banchenko-dream-research, global-forecasting-system |  | asrp-drift, banchenko-dream-research | E1 |  |
| c-blind-llm-panels-near-chance-on-field-images | Слепые панели LLM, различающие изображения под гиперболическим полем и контроль, дают результат на уровне случая; редкие результаты выше случая - единичные прогоны или один кадр. | 3 | hyperbolic-agricultural, hyperbolic-blood-plasma | hyperbolic-saccharomyces | hyperbolic-agricultural, hyperbolic-blood-plasma | E2 | 1 |
| c-blinded-llm-scoring-position-and-orientation-confound | Выше-случайные вердикты слепой vision-LLM по снимкам обработанных и контрольных образцов показывают действие поля. | 3 | hyperbolic-agricultural, hyperbolic-saccharomyces | hyperbolic-agricultural, hyperbolic-blood-plasma, hyperbolic-saccharomyces | hyperbolic-agricultural | E2 | 1 |
| c-ch19-faster-ch21-slower-direction-transfers-across-studies | CH19 ускоряет, а CH21 замедляет скорость биологических процессов (знак программы +1 / -1); направление установлено на плазме и дрожжах и переносится на другие субстраты. | 3 | hyperbolic-daat-crystal, hyperbolic-saccharomyces | hyperbolic-blood-plasma, hyperbolic-saccharomyces | hyperbolic-blood-plasma | E1 | 3 |
| c-channel19-accelerates-channel21-decelerates | Канал 19 эмиттера ускоряет, а канал 21 замедляет время биологических процессов (быстрее при CH19, медленнее при CH21). | 3 | hyperbolic-blood-plasma, hyperbolic-daat-crystal, hyperbolic-saccharomyces | hyperbolic-saccharomyces | hyperbolic-blood-plasma | E2 |  |
| c-classifier-validation-leaks-or-lacks-holdout | Результаты машинного зрения и ML в исследованиях ASRP проверены на уровне кадров, на кропах или без отложенной выборки, поэтому заявленная точность завышает различающую способность. | 3 | banchenko-dream-research, hyperbolic-agricultural, uap-reverse-engineering |  |  | E1 |  |
| c-dream-forecasting-mechanism-hypotheses-untested | Механизмы из общего whitepaper и Paper 2 ASRP (Гайя-сверхорганизм, мозг как антенна H-поля, симуляция, 11+1 измерений, Orch-OR) объясняют прогностический сигнал снов и подкреплены цитируемой литературой. | 3 | research-hub | global-forecasting-system, research-hub | global-forecasting-system, gms | E1 |  |
| c-dream-market-not-deployed | Биржа снов и состояний сознания (Banchenko-Market, ASRP.exchange, GMS) — концептуальное предложение, а не работающий рынок, хотя белая книга утверждает, что такие биржи уже существуют. | 3 | banchenko-dream-research, gms, research-hub | research-hub |  | E1 | 1 |
| c-dreams-forecast-events-unproven | Сны несут пригодную для прогноза информацию о будущих событиях и рынках; показанные данные ничтожны, вторая регрессия нулевая, авторы сами допускают совпадения, а функция прогноза отключена. | 3 | asrp-drift, research-hub | banchenko-dream-research, research-hub | asrp-drift, banchenko-dream-research | E1 |  |
| c-ecosystem-dataflows-asserted-not-documented | Потоки данных между частями экосистемы ASRP (Arcanum12th в GMS, drift в GFS, исследование снов в GFS) заявлены только с одной стороны; принимающие исследования не документируют ни содержание, ни сам факт. | 3 | asrp-drift, banchenko-dream-research, gms |  |  | E1 |  |
| c-eeg-states-of-consciousness-measurable | Признаки ЭЭГ позволяют характеризовать и объективировать состояния сознания (осознанный сон, медитация, «духовное состояние»), так что их можно токенизировать и передавать; методическая литература говорит, что ЭЭГ сама по себе напрямую сознание не измеряет. | 3 | gms, research-hub | axionetic-art | gms | E1 |  |
| c-em-schumann-mechanism-is-hypothesis | Предложенный механизм синхронизации снов (общий электромагнитный канал или резонанс Шумана, оптическая сигнализация, «клетки сновидцев») — гипотеза из внешней литературы; ни одно исследование здесь его не проверяет, а построенная на нём теория белой книги (квантовые интеллекты) тоже не проверена. | 3 | banchenko-dream-research, gms, research-hub |  | research-hub | E1 |  |
| c-expectancy-and-placebo-explain-crystal-and-biofield-effects | Заявленные эффекты кристаллов, биополя и устройств на субъективные исходы следуют за верой и ожиданием, а отделить их от специфического действия можно только слепым дизайном. | 3 | hyperbolic-daat-crystal, inspira-x |  | axionetic-art | E1 |  |
| c-gfs-no-forecast-accuracy-shown | Для прогнозирования событий по снам в GFS нет ни одной итоговой метрики точности (доля попаданий, Brier, калибровка): способность прогнозировать по снам заявлена, но не показана. | 3 | banchenko-dream-research, global-forecasting-system, research-hub |  | global-forecasting-system | E1 |  |
| c-gfs-patent-depends-on-gms-without-gms-patent | Патент GFS защищает механизм «точность прогноза — кредит», зависящий от подложки GMS, но у GMS нет подтверждённого номера Казпатента, и не показано, что патент GFS покрывает GMS. | 3 | global-forecasting-system, gms |  | banchenko-dream-research | E1 |  |
| c-gms-design-only-no-code | GMS (рынок токенизированных состояний сознания, Mental Objects, реестр QRL) существует только как проект: кода, API, данных, работающего рынка и работающего механизма финансирования не найдено. | 3 | global-forecasting-system, gms, research-hub |  | global-forecasting-system | E1 |  |
| c-kapusta-rating-substrate-not-implemented | Kapusta как рейтинговая подложка (точность прогноза повышает или снижает кредит, защищено патентом GFS) только описана: в коде Kapusta — целочисленный баланс баллов 2021 года, не связанный с точностью, а источники дают три несогласованные спецификации. | 3 | global-forecasting-system, gms |  | axionetic-art, global-forecasting-system, gms | E1 |  |
| c-kapustin-matching-algorithm-unverifiable | Качество модели сопоставления снов Kapustin Markers / Arcanum12th заявлено (хорошо находит объекты, «обеспечивает точность», алгоритм прогнозирования «создан»), но проверить его нельзя: код, корпус и проверка на отложенной выборке не опубликованы, а повторное использование в GFS не показано. | 3 | banchenko-dream-research |  | banchenko-dream-research, global-forecasting-system, research-hub | E1 |  |
| c-no-independent-replication-all-in-house | Все свидетельства эффектов гиперболического эмиттера происходят из одной цепочки группы ASRP (пересекающиеся авторы, собственные DOI); ни одна независимая лаборатория не воспроизвела эффект. | 3 | hyperbolic-agricultural, hyperbolic-daat-crystal, hyperbolic-platform |  |  | E1 |  |
| c-nominal-p-values-in-pilots-are-uncorrected-or-descriptive | Номинальные p-значения в пилотах ASRP не скорректированы, описательны или посчитаны по зависимым единицам и не могут читаться как проверка гипотез. | 3 | hyperbolic-agricultural, hyperbolic-blood-plasma, hyperbolic-saccharomyces |  | hyperbolic-agricultural | E2 |  |
| c-percipient-and-psi-style-reports-unestablished | Отчёты перципиентов в духе удалённого наблюдения (сессии ECP, нейровизуализация ESP, ганцфельд, передача состояний) пригодны только для порождения гипотез: ослепление в сессии ECP нарушено, а внешняя литература неоднозначна или спорна. | 3 | axionetic-art, uap-reverse-engineering | research-hub |  | E1 |  |
| c-plasma-channel-precedent-carried-to-other-systems | Пилот по плазме крови используется как прецедент направления каналов (CH19 быстрее, CH21 медленнее) для дрожжей и модели кристалла, хотя само исследование плазмы эффект не показывает. | 3 | hyperbolic-blood-plasma, hyperbolic-daat-crystal, hyperbolic-saccharomyces |  |  | E1 |  |
| c-plasma-clotting-ch19-ch21-blinded-gemini | Плазма крови сворачивается сильнее под CH19 и слабее под CH21, чем в контроле (доля сгустков 78 / 65 / 41 процент), что подтверждено слепым прогоном Gemini (57,9 процента, p = 0,027). | 3 | hyperbolic-blood-plasma, hyperbolic-daat-crystal | hyperbolic-blood-plasma, hyperbolic-platform | hyperbolic-blood-plasma | E1 | 1 |
| c-smartphone-photo-capture-not-standardised | Фотографии со смартфона или через окуляр, используемые как данные об исходе, не стандартизированы (баланс белого, экспозиция, ракурс, масштаб, время), поэтому различия на снимках могут отражать съёмку, а не воздействие. | 3 | hyperbolic-agricultural, hyperbolic-blood-plasma, hyperbolic-saccharomyces |  |  | E1 | 1 |
| c-sync-pilot-measured-no-brain-signal | В пилоте синхронизации снов не измерялся ни мозговой, ни ЭМ, ни физиологический сигнал; «синхронизация» — это одновременное одинаковое действие, а результаты — подсчёты по дневникам, так что межмозговая синхронность не показана; и вообще синхронность между людьми не доказывает общего субъективного состояния. | 3 | axionetic-art, banchenko-dream-research, research-hub |  |  | E1 | 1 |
| c-whitepaper-implementation-claims-vs-no-code | Белая книга GMS/GFS утверждает, что её модули «уже частично реализованы» и доказывают техническую осуществимость, но аудиты не находят кода GMS-части: существует лишь движок анализа текста GFS. | 3 | global-forecasting-system, gms, research-hub |  | global-forecasting-system | E1 |  |
| c-ai-dream-matching-unpublished | ИИ-модель (маркеры Капустина / Arcanum12th), сопоставляющая элементы снов, по заявлениям работает хорошо, но её код, обучающие данные и проверка на отложенной выборке не опубликованы, поэтому точность не показана. | 2 | banchenko-dream-research, research-hub |  |  | E1 |  |
| c-alpha-eeg-audio-normalises-stress | Месячное прослушивание аудио, созданного из собственной ЭЭГ пациента, нормализует показатели ЭЭГ, снижает стресс и улучшает клиническое состояние (включая давление и содержание снов) — по данным Гривцовой. | 2 | asrp-drift, research-hub |  | asrp-drift, research-hub | E1 |  |
| c-banchenko-papers-misstate-duane-kline-kox | Дуэйн и Беренд (1965) записали ЭЭГ двух спящих при совместной деятельности; Клайн (2014) показал, что упражнения увеличивают фазу REM; Кокс (2014) подтверждает связь дыхательных техник с катехоламинами и ДМТ шишковидной железы; Колантуони (2001) обосновывает полный отказ от сахара. | 2 | banchenko-dream-research, research-hub | banchenko-dream-research | banchenko-dream-research | E1 |  |
| c-blind-llm-pick-above-chance-not-evidence-without-randomised-cues | Слепой прогон LLM, выбравший обработанный вариант чаще случайного, не доказывает эффект поля, пока позиция метки, ориентация кадра или текст промпта могут подсказывать ответ. | 2 | hyperbolic-agricultural, hyperbolic-blood-plasma |  | hyperbolic-agricultural, hyperbolic-blood-plasma | E2 |  |
| c-ch17-raises-plant-growth | Канал 17 (вместе с CH19) повышает показатели роста или структуры тканей у обработанных проростков и листьев по сравнению с контролем. | 2 | hyperbolic-agricultural, hyperbolic-daat-crystal | hyperbolic-agricultural | hyperbolic-agricultural, hyperbolic-daat-crystal | E2 | 1 |
| c-dream-event-forecasting-shown-by-asrp-paper | Прогнозирование по снам показано: сны предсказывают события фондового рынка и общественно-политические события (регрессия R-квадрат 0,111, названная 'проверенными прогнозами'). | 2 | global-forecasting-system, research-hub | global-forecasting-system, research-hub | global-forecasting-system | E1 |  |
| c-dream-event-intervals-few-cases | «Фибоначчиевые» интервалы между сном и событием (1, 3, 7, 21, 35 дней) опираются примерно на дюжину случаев и независимо не воспроизведены, но окна проверки в GFS построены на них. | 2 | global-forecasting-system, research-hub |  |  | E1 |  |
| c-dream-sync-changes-dream-content | В пилоте на 8 участников после синхронизации в бодрствовании (совместный просмотр сериала) выросло число снов с участием группы (с 21 до 55) и общее число записанных снов (со 164 до 202). | 2 | banchenko-dream-research, research-hub | banchenko-dream-research | banchenko-dream-research, research-hub | E1 |  |
| c-dream-sync-lucid-not-raised | В пилоте по синхронизации снов синхронизация не повысила осознанность: число осознанных снов упало с 62 до 48, а среди снов о группе — с 20 из 21 до 10 из 55 (по статье минус 33 процента, по подсчётам минус 22,6 процента); в аннотации частота названа стабильной. | 2 | banchenko-dream-research, research-hub |  | banchenko-dream-research | E1 | 2 |
| c-dream-sync-pilot-confounded-no-control | В пилоте синхронизации снов нет контрольной группы; тренировка запоминания снов, растущая дисциплина дневника и неполная посещаемость (5 из 8 ходили на просмотры, 4 регулярно вели дневник) могут объяснить рост числа и содержания снов, так что причинность синхронизации не показана. | 2 | banchenko-dream-research, research-hub |  | banchenko-dream-research, research-hub | E1 |  |
| c-forecasting-paper-conclusion-overstated | Статья о прогнозировании заключает, что корреляция снов и событий «продемонстрирована», хотя её собственные таблицы не показывают значимых предикторов; затем материалы ASRP ссылаются на неё как на доказательство. | 2 | global-forecasting-system, research-hub |  |  | E1 |  |
| c-forecasting-paper-regression-null | Единственная эмпирическая проверка в статье о прогнозировании 2024 года — регрессия на десяти строках (R2 = 0,111), где ни один предиктор не значим на уровне 0,05. | 2 | global-forecasting-system, research-hub |  |  | E1 |  |
| c-gms-gfs-single-shared-whitepaper | GMS и GFS опираются на одну общую белую книгу (DOI 10.33140/JIBF.03.01.03), написанную основателями и аффилированными лицами ASRP; ни одной отдельной или независимой публикации по GMS нет. | 2 | global-forecasting-system, gms |  |  | E1 | 4 |
| c-grivtsova-alpha-method-evidence-weak | Метод Гривцовой коррекции стресса через альфа-ритм подтверждён исследованием на 25 пациентах (показатели нормализовались за месяц) и служит надёжной основой для последующих слоёв платформы. | 2 | asrp-drift, research-hub | asrp-drift, research-hub | asrp-drift, research-hub | E1 | 2 |
| c-grivtsova-alpha-method-weak-design | Метод коррекции альфа-ритма Гривцовой (ЭЭГ в аудио) опирается на одно одноцентровое неконтролируемое исследование 25 разнородных пациентов с показанными подгруппами и выбыванием; сама статья говорит, что нужны большая группа и строгие лабораторные исследования. | 2 | asrp-drift, research-hub | research-hub | asrp-drift, research-hub | E1 | 1 |
| c-hyperbolic-field-theory-supports-biological-effect | Теория гиперболических полей Павлова-Кокарева даёт независимую физическую основу для действия эмиттера на живые системы. | 2 | hyperbolic-platform | hyperbolic-daat-crystal | hyperbolic-daat-crystal | E1 |  |
| c-kletetschka-3d-time-as-asrp-theoretical-support | Формализм трёхмерного времени (Клетечка 2025, DOI 10.1142/S2424942425500045, T+/T0/T-) служит теоретической опорой механизмов ASRP (временная подложка прогнозирования; сдвиг кинетики H-полем). | 2 | global-forecasting-system, hyperbolic-platform | global-forecasting-system | hyperbolic-platform | E1 |  |
| c-lucid-dreams-judged-without-eeg | Осознанные сны в исследованиях ASRP определяются по самоотчёту (критерии Толея, дневники) без ЭЭГ и иного физиологического подтверждения; сами авторы говорят, что для подтверждения нужна ЭЭГ. | 2 | banchenko-dream-research, research-hub |  |  | E1 |  |
| c-paper2-fibonacci-beacons-dream-patterns | Интервалы между сном и событием группируются около чисел Фибоначчи (1, 3, 7, 21, 35 дней), а люди воспринимают исторические эпохи на дискретных 'маяках' около 30, 70-80 и 100 лет. | 2 | global-forecasting-system, research-hub | global-forecasting-system | global-forecasting-system, research-hub | E1 |  |
| c-percipient-sessions-lack-blinding-and-baseline | Сессии с перципиентами (ECP) в исследованиях ASRP - единичные, частично не слепые, со скорингом после раскрытия и без базовой вероятности, поэтому годятся лишь для генерации гипотез. | 2 | hyperbolic-agricultural, uap-reverse-engineering |  |  | E1 |  |
| c-plant-classifier-92-percent-pseudoreplicated | Классификатор DINOv2 разделяет кадры эпидермиса брокколи обработанных и контрольных растений с точностью 92 процента (p = 0,001), что показывает действие поля на ткань растения. | 2 | hyperbolic-agricultural, hyperbolic-daat-crystal | hyperbolic-agricultural | hyperbolic-agricultural, hyperbolic-daat-crystal | E1 | 3 |
| c-precognition-literature-cited-one-sidedly | Литература по пси и предвидению подтверждает реальное влияние будущих событий на нынешние сны или физиологию (метаанализ Бема, Моссбридж, Карденья). | 2 | research-hub | global-forecasting-system | global-forecasting-system | E1 |  |
| c-precognition-literature-contested | Литература по антиципации и предвидению, на которую опираются работы ASRP о прогнозировании, спорна: положительные метаанализы соседствуют с крупными предрегистрированными репликациями на уровне случайности, и работы ASRP их не цитируют. | 2 | global-forecasting-system, research-hub |  | global-forecasting-system | E1 |  |
| c-red-light-restores-pineal-melatonin | Красный свет по вечерам восстанавливает функцию шишковидной железы и повышает мелатонин и серотонин, улучшая сон и помогая вызывать осознанные сны. | 2 | banchenko-dream-research, research-hub | banchenko-dream-research | banchenko-dream-research | E1 | 1 |
| c-stress-correction-prerequisite-for-lucid-dreaming | Стресс с высокобета-активностью мешает индукции осознанных снов, поэтому коррекция стресса и альфа-ритма должна ей предшествовать, а баланс альфа повышает вероятность осознанных снов. | 2 | asrp-drift, research-hub |  |  | E0 | 1 |
| c-unblinded-llm-image-analysis-label-primed | Анализ изображений LLM при видимых метках или гипотезе смещается этой информацией в непредсказуемую сторону, поэтому вес имеют только слепые прогоны. | 2 | hyperbolic-agricultural, hyperbolic-blood-plasma |  |  | E1 |  |

Исследования, связанные общими утверждениями (число утверждений):

```mermaid
graph LR
  asrp_drift[asrp-drift] ---|9| axionetic_art[axionetic-art]
  asrp_drift[asrp-drift] ---|12| banchenko_dream_research[banchenko-dream-research]
  asrp_drift[asrp-drift] ---|8| global_forecasting_system[global-forecasting-system]
  asrp_drift[asrp-drift] ---|7| gms[gms]
  asrp_drift[asrp-drift] ---|5| hyperbolic_agricultural[hyperbolic-agricultural]
  asrp_drift[asrp-drift] ---|2| hyperbolic_blood_plasma[hyperbolic-blood-plasma]
  asrp_drift[asrp-drift] ---|6| hyperbolic_daat_crystal[hyperbolic-daat-crystal]
  asrp_drift[asrp-drift] ---|2| hyperbolic_emitter_programs[hyperbolic-emitter-programs]
  asrp_drift[asrp-drift] ---|7| hyperbolic_platform[hyperbolic-platform]
  asrp_drift[asrp-drift] ---|1| hyperbolic_saccharomyces[hyperbolic-saccharomyces]
  asrp_drift[asrp-drift] ---|8| inspira_x[inspira-x]
  asrp_drift[asrp-drift] ---|5| qtdsa[qtdsa]
  asrp_drift[asrp-drift] ---|10| research_hub[research-hub]
  asrp_drift[asrp-drift] ---|3| uap_reverse_engineering[uap-reverse-engineering]
  axionetic_art[axionetic-art] ---|7| banchenko_dream_research[banchenko-dream-research]
  axionetic_art[axionetic-art] ---|6| global_forecasting_system[global-forecasting-system]
  axionetic_art[axionetic-art] ---|8| gms[gms]
  axionetic_art[axionetic-art] ---|4| hyperbolic_agricultural[hyperbolic-agricultural]
  axionetic_art[axionetic-art] ---|1| hyperbolic_blood_plasma[hyperbolic-blood-plasma]
  axionetic_art[axionetic-art] ---|4| hyperbolic_daat_crystal[hyperbolic-daat-crystal]
  axionetic_art[axionetic-art] ---|3| hyperbolic_emitter_programs[hyperbolic-emitter-programs]
  axionetic_art[axionetic-art] ---|3| hyperbolic_platform[hyperbolic-platform]
  axionetic_art[axionetic-art] ---|1| hyperbolic_saccharomyces[hyperbolic-saccharomyces]
  axionetic_art[axionetic-art] ---|6| inspira_x[inspira-x]
  axionetic_art[axionetic-art] ---|4| qtdsa[qtdsa]
  axionetic_art[axionetic-art] ---|9| research_hub[research-hub]
  axionetic_art[axionetic-art] ---|3| uap_reverse_engineering[uap-reverse-engineering]
  banchenko_dream_research[banchenko-dream-research] ---|14| global_forecasting_system[global-forecasting-system]
  banchenko_dream_research[banchenko-dream-research] ---|9| gms[gms]
  banchenko_dream_research[banchenko-dream-research] ---|4| hyperbolic_agricultural[hyperbolic-agricultural]
  banchenko_dream_research[banchenko-dream-research] ---|2| hyperbolic_blood_plasma[hyperbolic-blood-plasma]
  banchenko_dream_research[banchenko-dream-research] ---|6| hyperbolic_daat_crystal[hyperbolic-daat-crystal]
  banchenko_dream_research[banchenko-dream-research] ---|1| hyperbolic_emitter_programs[hyperbolic-emitter-programs]
  banchenko_dream_research[banchenko-dream-research] ---|5| hyperbolic_platform[hyperbolic-platform]
  banchenko_dream_research[banchenko-dream-research] ---|2| hyperbolic_saccharomyces[hyperbolic-saccharomyces]
  banchenko_dream_research[banchenko-dream-research] ---|11| inspira_x[inspira-x]
  banchenko_dream_research[banchenko-dream-research] ---|2| qtdsa[qtdsa]
  banchenko_dream_research[banchenko-dream-research] ---|19| research_hub[research-hub]
  banchenko_dream_research[banchenko-dream-research] ---|4| uap_reverse_engineering[uap-reverse-engineering]
  global_forecasting_system[global-forecasting-system] ---|11| gms[gms]
  global_forecasting_system[global-forecasting-system] ---|3| hyperbolic_agricultural[hyperbolic-agricultural]
  global_forecasting_system[global-forecasting-system] ---|1| hyperbolic_blood_plasma[hyperbolic-blood-plasma]
  global_forecasting_system[global-forecasting-system] ---|3| hyperbolic_daat_crystal[hyperbolic-daat-crystal]
  global_forecasting_system[global-forecasting-system] ---|7| hyperbolic_platform[hyperbolic-platform]
  global_forecasting_system[global-forecasting-system] ---|1| hyperbolic_saccharomyces[hyperbolic-saccharomyces]
  global_forecasting_system[global-forecasting-system] ---|7| inspira_x[inspira-x]
  global_forecasting_system[global-forecasting-system] ---|3| qtdsa[qtdsa]
  global_forecasting_system[global-forecasting-system] ---|16| research_hub[research-hub]
  gms[gms] ---|3| hyperbolic_agricultural[hyperbolic-agricultural]
  gms[gms] ---|1| hyperbolic_blood_plasma[hyperbolic-blood-plasma]
  gms[gms] ---|3| hyperbolic_daat_crystal[hyperbolic-daat-crystal]
  gms[gms] ---|2| hyperbolic_emitter_programs[hyperbolic-emitter-programs]
  gms[gms] ---|4| hyperbolic_platform[hyperbolic-platform]
  gms[gms] ---|1| hyperbolic_saccharomyces[hyperbolic-saccharomyces]
  gms[gms] ---|5| inspira_x[inspira-x]
  gms[gms] ---|4| qtdsa[qtdsa]
  gms[gms] ---|8| research_hub[research-hub]
  gms[gms] ---|1| uap_reverse_engineering[uap-reverse-engineering]
  hyperbolic_agricultural[hyperbolic-agricultural] ---|16| hyperbolic_blood_plasma[hyperbolic-blood-plasma]
  hyperbolic_agricultural[hyperbolic-agricultural] ---|14| hyperbolic_daat_crystal[hyperbolic-daat-crystal]
  hyperbolic_agricultural[hyperbolic-agricultural] ---|4| hyperbolic_emitter_programs[hyperbolic-emitter-programs]
  hyperbolic_agricultural[hyperbolic-agricultural] ---|12| hyperbolic_platform[hyperbolic-platform]
  hyperbolic_agricultural[hyperbolic-agricultural] ---|14| hyperbolic_saccharomyces[hyperbolic-saccharomyces]
  hyperbolic_agricultural[hyperbolic-agricultural] ---|4| inspira_x[inspira-x]
  hyperbolic_agricultural[hyperbolic-agricultural] ---|4| qtdsa[qtdsa]
  hyperbolic_agricultural[hyperbolic-agricultural] ---|1| research_hub[research-hub]
  hyperbolic_agricultural[hyperbolic-agricultural] ---|4| uap_reverse_engineering[uap-reverse-engineering]
  hyperbolic_blood_plasma[hyperbolic-blood-plasma] ---|15| hyperbolic_daat_crystal[hyperbolic-daat-crystal]
  hyperbolic_blood_plasma[hyperbolic-blood-plasma] ---|3| hyperbolic_emitter_programs[hyperbolic-emitter-programs]
  hyperbolic_blood_plasma[hyperbolic-blood-plasma] ---|10| hyperbolic_platform[hyperbolic-platform]
  hyperbolic_blood_plasma[hyperbolic-blood-plasma] ---|17| hyperbolic_saccharomyces[hyperbolic-saccharomyces]
  hyperbolic_blood_plasma[hyperbolic-blood-plasma] ---|2| inspira_x[inspira-x]
  hyperbolic_blood_plasma[hyperbolic-blood-plasma] ---|1| qtdsa[qtdsa]
  hyperbolic_blood_plasma[hyperbolic-blood-plasma] ---|1| research_hub[research-hub]
  hyperbolic_blood_plasma[hyperbolic-blood-plasma] ---|1| uap_reverse_engineering[uap-reverse-engineering]
  hyperbolic_daat_crystal[hyperbolic-daat-crystal] ---|4| hyperbolic_emitter_programs[hyperbolic-emitter-programs]
  hyperbolic_daat_crystal[hyperbolic-daat-crystal] ---|15| hyperbolic_platform[hyperbolic-platform]
  hyperbolic_daat_crystal[hyperbolic-daat-crystal] ---|14| hyperbolic_saccharomyces[hyperbolic-saccharomyces]
  hyperbolic_daat_crystal[hyperbolic-daat-crystal] ---|6| inspira_x[inspira-x]
  hyperbolic_daat_crystal[hyperbolic-daat-crystal] ---|2| qtdsa[qtdsa]
  hyperbolic_daat_crystal[hyperbolic-daat-crystal] ---|3| research_hub[research-hub]
  hyperbolic_daat_crystal[hyperbolic-daat-crystal] ---|2| uap_reverse_engineering[uap-reverse-engineering]
  hyperbolic_emitter_programs[hyperbolic-emitter-programs] ---|4| hyperbolic_platform[hyperbolic-platform]
  hyperbolic_emitter_programs[hyperbolic-emitter-programs] ---|3| hyperbolic_saccharomyces[hyperbolic-saccharomyces]
  hyperbolic_emitter_programs[hyperbolic-emitter-programs] ---|1| inspira_x[inspira-x]
  hyperbolic_emitter_programs[hyperbolic-emitter-programs] ---|2| qtdsa[qtdsa]
  hyperbolic_platform[hyperbolic-platform] ---|8| hyperbolic_saccharomyces[hyperbolic-saccharomyces]
  hyperbolic_platform[hyperbolic-platform] ---|5| inspira_x[inspira-x]
  hyperbolic_platform[hyperbolic-platform] ---|4| qtdsa[qtdsa]
  hyperbolic_saccharomyces[hyperbolic-saccharomyces] ---|2| inspira_x[inspira-x]
  hyperbolic_saccharomyces[hyperbolic-saccharomyces] ---|1| qtdsa[qtdsa]
  hyperbolic_saccharomyces[hyperbolic-saccharomyces] ---|1| research_hub[research-hub]
  hyperbolic_saccharomyces[hyperbolic-saccharomyces] ---|1| uap_reverse_engineering[uap-reverse-engineering]
  inspira_x[inspira-x] ---|3| qtdsa[qtdsa]
  inspira_x[inspira-x] ---|4| research_hub[research-hub]
  inspira_x[inspira-x] ---|3| uap_reverse_engineering[uap-reverse-engineering]
  research_hub[research-hub] ---|3| uap_reverse_engineering[uap-reverse-engineering]
```

## 1. Граф исследований через общие выводы

Посылки одного уголка, которые опираются на выводы другого.

Нет.

Уголки, которые ссылаются на один источник (DOI).

| уголок A | уголок B | общих DOI |
|---|---|---|
| asrp-drift | banchenko-dream-research | 1 |
| asrp-drift | research-hub | 2 |
| axionetic-art | banchenko-dream-research | 3 |
| axionetic-art | hyperbolic-daat-crystal | 2 |
| axionetic-art | research-hub | 2 |
| banchenko-dream-research | global-forecasting-system | 6 |
| banchenko-dream-research | hyperbolic-daat-crystal | 3 |
| banchenko-dream-research | inspira-x | 1 |
| banchenko-dream-research | research-hub | 52 |
| global-forecasting-system | gms | 1 |
| global-forecasting-system | hyperbolic-daat-crystal | 8 |
| global-forecasting-system | hyperbolic-platform | 1 |
| global-forecasting-system | hyperbolic-saccharomyces | 2 |
| global-forecasting-system | research-hub | 39 |
| gms | research-hub | 1 |
| hyperbolic-agricultural | hyperbolic-daat-crystal | 1 |
| hyperbolic-agricultural | hyperbolic-saccharomyces | 1 |
| hyperbolic-blood-plasma | hyperbolic-saccharomyces | 1 |
| hyperbolic-daat-crystal | hyperbolic-saccharomyces | 3 |
| hyperbolic-daat-crystal | inspira-x | 1 |
| hyperbolic-daat-crystal | research-hub | 4 |
| inspira-x | research-hub | 1 |

## 2. Противоречия

| вид | что | поддерживают | подрывают |
|---|---|---|---|
| premise | axionetic-art:f-science-no-data-no-ethics-no-prereg | axionetic-art | axionetic-art |
| premise | banchenko-dream-research:f-p3-readme-guide-t2-no-control-limit | banchenko-dream-research | banchenko-dream-research |
| premise | banchenko-dream-research:f-p5-notes-a-m-dorokhov2021-verdict-citation-mismatch | banchenko-dream-research | banchenko-dream-research |
| premise | banchenko-dream-research:f-p5-notes-a-m-duane1965-verdict-misreported | banchenko-dream-research | banchenko-dream-research |
| premise | banchenko-dream-research:f-p6-notes-m-z-voss2014-verdict-misreported | banchenko-dream-research | banchenko-dream-research |
| premise | hyperbolic-daat-crystal:f-p1-core-theory-audit-tier-c-classification | hyperbolic-daat-crystal | hyperbolic-daat-crystal |
| premise | uap-reverse-engineering:f-dubna-element115-refs-kz-no-evidence | uap-reverse-engineering | uap-reverse-engineering |
| premise | uap-reverse-engineering:f-gershtein-osint-people-corporate-corp-fuel-loop-no-pipeline | uap-reverse-engineering | uap-reverse-engineering |
| claim | c-patent-application-is-not-validation | asrp-drift, axionetic-art, banchenko-dream-research, gms, hyperbolic-agricultural, hyperbolic-blood-plasma, hyperbolic-daat-crystal, hyperbolic-emitter-programs, hyperbolic-platform, hyperbolic-saccharomyces, inspira-x, qtdsa | hyperbolic-blood-plasma |
| claim | c-gfs-patent-applicants-individuals-not-llp | axionetic-art, global-forecasting-system | asrp-drift, gms, hyperbolic-platform, inspira-x |
| claim | c-hfield-shifts-kinetics-across-substrates | hyperbolic-platform, hyperbolic-saccharomyces | hyperbolic-agricultural, hyperbolic-blood-plasma, hyperbolic-daat-crystal, hyperbolic-platform, hyperbolic-saccharomyces |
| claim | c-patent-exam-stage-substantive-examination | hyperbolic-daat-crystal, hyperbolic-saccharomyces | hyperbolic-agricultural, hyperbolic-platform |
| claim | c-preregistration-before-data-not-established | hyperbolic-blood-plasma, hyperbolic-saccharomyces | hyperbolic-blood-plasma, hyperbolic-saccharomyces |
| claim | c-anomalous-anticipation-psi-effects-contested | global-forecasting-system, research-hub | global-forecasting-system |
| claim | c-gms-rests-on-single-shared-whitepaper | global-forecasting-system, gms, research-hub | research-hub |
| claim | c-plasma-ch19-more-clotting | hyperbolic-blood-plasma, hyperbolic-daat-crystal, hyperbolic-platform | hyperbolic-agricultural, hyperbolic-blood-plasma, hyperbolic-daat-crystal, hyperbolic-platform |
| claim | c-yeast-ch17-more-cells | hyperbolic-agricultural, hyperbolic-daat-crystal, hyperbolic-platform, hyperbolic-saccharomyces | hyperbolic-daat-crystal, hyperbolic-saccharomyces |
| claim | c-blind-llm-panels-near-chance-on-field-images | hyperbolic-agricultural, hyperbolic-blood-plasma | hyperbolic-saccharomyces |
| claim | c-blinded-llm-scoring-position-and-orientation-confound | hyperbolic-agricultural, hyperbolic-saccharomyces | hyperbolic-agricultural, hyperbolic-blood-plasma, hyperbolic-saccharomyces |
| claim | c-ch19-faster-ch21-slower-direction-transfers-across-studies | hyperbolic-daat-crystal, hyperbolic-saccharomyces | hyperbolic-blood-plasma, hyperbolic-saccharomyces |
| claim | c-channel19-accelerates-channel21-decelerates | hyperbolic-blood-plasma, hyperbolic-daat-crystal, hyperbolic-saccharomyces | hyperbolic-saccharomyces |
| claim | c-dream-forecasting-mechanism-hypotheses-untested | research-hub | global-forecasting-system, research-hub |
| claim | c-dream-market-not-deployed | banchenko-dream-research, gms, research-hub | research-hub |
| claim | c-dreams-forecast-events-unproven | asrp-drift, research-hub | banchenko-dream-research, research-hub |
| claim | c-eeg-states-of-consciousness-measurable | gms, research-hub | axionetic-art |
| claim | c-percipient-and-psi-style-reports-unestablished | axionetic-art, uap-reverse-engineering | research-hub |
| claim | c-plasma-clotting-ch19-ch21-blinded-gemini | hyperbolic-blood-plasma, hyperbolic-daat-crystal | hyperbolic-blood-plasma, hyperbolic-platform |
| claim | c-banchenko-papers-misstate-duane-kline-kox | banchenko-dream-research, research-hub | banchenko-dream-research |
| claim | c-ch17-raises-plant-growth | hyperbolic-agricultural, hyperbolic-daat-crystal | hyperbolic-agricultural |
| claim | c-dream-event-forecasting-shown-by-asrp-paper | global-forecasting-system, research-hub | global-forecasting-system, research-hub |
| claim | c-dream-sync-changes-dream-content | banchenko-dream-research, research-hub | banchenko-dream-research |
| claim | c-grivtsova-alpha-method-evidence-weak | asrp-drift, research-hub | asrp-drift, research-hub |
| claim | c-grivtsova-alpha-method-weak-design | asrp-drift, research-hub | research-hub |
| claim | c-hyperbolic-field-theory-supports-biological-effect | hyperbolic-platform | hyperbolic-daat-crystal |
| claim | c-kletetschka-3d-time-as-asrp-theoretical-support | global-forecasting-system, hyperbolic-platform | global-forecasting-system |
| claim | c-paper2-fibonacci-beacons-dream-patterns | global-forecasting-system, research-hub | global-forecasting-system |
| claim | c-plant-classifier-92-percent-pseudoreplicated | hyperbolic-agricultural, hyperbolic-daat-crystal | hyperbolic-agricultural |
| claim | c-precognition-literature-cited-one-sidedly | research-hub | global-forecasting-system |
| claim | c-red-light-restores-pineal-melatonin | banchenko-dream-research, research-hub | banchenko-dream-research |
| source | 10.1001/jama.279.13.1005 | hyperbolic-daat-crystal:f-p3-model-catalog-literature-rosa1998-tt-44pct, hyperbolic-daat-crystal:f-p5-crystals-biofield-water-rosa1998, hyperbolic-daat-crystal:f-p5-crystals-biofield-water-rosa1998-3, hyperbolic-daat-crystal:f-p6-meridians-notes-qa-rosa1998-tt-chance | hyperbolic-daat-crystal:f-p4-assembly-chakra-penrose-rosa1998-therapeutic-touch |
| source | 10.1016/0022-5193(66)90178-0 | hyperbolic-daat-crystal:f-p4-assembly-chakra-penrose-cairnssmith1966-clay-genes | hyperbolic-daat-crystal:f-p4-assembly-chakra-penrose-cairnssmith1966-clay-genes |
| source | 10.1016/j.paerosci.2025.101097 | uap-reverse-engineering:f-dubna-element115-refs-knuth-2025-ubatuba, uap-reverse-engineering:f-uap-publications-corpus-condon-paradox-summary-vs-cases, uap-reverse-engineering:f-uap-publications-corpus-condon-report-null-conclusion, uap-reverse-engineering:f-uap-publications-corpus-geipan-lineage-gepan-sepra-geipan, uap-reverse-engineering:f-uap-publications-corpus-hessdalen-lights-measurable-magnetic-radar, uap-reverse-engineering:f-uap-publications-corpus-knuth-2025-author-count-33-vs-34, uap-reverse-engineering:f-uap-publications-corpus-knuth-2025-preprint-status-vs-peer-review-claim, uap-reverse-engineering:f-uap-publications-corpus-knuth-2025-review-scope-not-american, uap-reverse-engineering:f-uap-publications-corpus-knuth-2025-uap-active-near-nuclear-sites, uap-reverse-engineering:f-uap-publications-corpus-knuth-2025-ubatuba-physical-evidence-terrestrial, uap-reverse-engineering:f-uap-publications-corpus-nolan-2022-council-bluffs-isotopes-terrestrial, uap-reverse-engineering:f-uap-publications-corpus-nolan-2022-ms-sims-legitimate-aerospace-forensics, uap-reverse-engineering:f-uap-publications-corpus-powell-2022-austin-lab-mg-error, uap-reverse-engineering:f-uap-publications-corpus-powell-2022-ubatuba-mg-isotopes-terrestrial | uap-reverse-engineering:f-uap-publications-corpus-hessdalen-project-start-1981-vs-1984, uap-reverse-engineering:f-uap-publications-corpus-knuth-2025-author-count-33-vs-34 |
| source | 10.1016/j.pec.2014.10.017 | inspira-x:f-p5-regulation-evidence-borge-guided-breathing-rct, inspira-x:f-p5-regulation-evidence-borge-patent-overstated, inspira-x:f-p5-regulation-evidence-borge-sgrq-all-groups, inspira-x:f-p5-regulation-evidence-borge-uncontrolled-before-after-cannot-separate | inspira-x:f-p5-regulation-evidence-borge-patent-overstated |
| source | 10.1038/s41467-020-18591-6 | hyperbolic-daat-crystal:f-p4-assembly-chakra-penrose-lush2020-phenomenological-control | hyperbolic-daat-crystal:f-p4-assembly-chakra-penrose-lush2020-phenomenological-control |
| source | 10.1038/s41567-020-1008-4 | hyperbolic-daat-crystal:f-p4-assembly-chakra-penrose-donadi2021-dp-excluded | hyperbolic-daat-crystal:f-p4-assembly-chakra-penrose-donadi2021-dp-excluded |
| source | 10.1038/s41586-023-06397-7 | hyperbolic-daat-crystal:f-p4-assembly-chakra-penrose-bassetto2023-drosophila-null | hyperbolic-daat-crystal:f-p4-assembly-chakra-penrose-bassetto2023-drosophila-null |
| source | 10.1038/s41592-025-02595-5 | hyperbolic-saccharomyces:f-p5-notes-pseudorep-stringer2025cellpose3-oneclick, hyperbolic-saccharomyces:f-p6-methods-fulltext-cp3-conservative-quantify-raw, hyperbolic-saccharomyces:f-p6-methods-fulltext-cp3-cyto2-trained-on-cellpose-dataset-only, hyperbolic-saccharomyces:f-p6-methods-fulltext-cp3-denoiser-invention-risk, hyperbolic-saccharomyces:f-p6-methods-fulltext-cp3-diameter-30px-resize, hyperbolic-saccharomyces:f-p6-methods-fulltext-cp3-gain-measured-at-halved-ap, hyperbolic-saccharomyces:f-p6-methods-fulltext-cp3-liberal-needs-control-images, hyperbolic-saccharomyces:f-p6-methods-fulltext-cp3-no-hallucination-evidence, hyperbolic-saccharomyces:f-p6-methods-fulltext-cp3-ood-generalisation-limited, hyperbolic-saccharomyces:f-p6-methods-fulltext-cp3-optimises-segmentation-not-pixels, hyperbolic-saccharomyces:f-p6-methods-fulltext-cp3-training-collection-includes-yeast, hyperbolic-saccharomyces:f-p6-methods-fulltext-cp3-training-degradations-three-types | hyperbolic-saccharomyces:f-p5-notes-pseudorep-stringer2025cellpose3-study-overstated |
| source | 10.1038/s41598-025-21620-3 | uap-reverse-engineering:f-uap-publications-corpus-audit-pooled-124-tests-vs-at-least-124, uap-reverse-engineering:f-uap-publications-corpus-bruehl-bonferroni-critique-not-computed, uap-reverse-engineering:f-uap-publications-corpus-bruehl-no-causal-claim, uap-reverse-engineering:f-uap-publications-corpus-bruehl-nuclear-tests-pooled-no-spatial, uap-reverse-engineering:f-uap-publications-corpus-bruehl-nuclear-uap-count, uap-reverse-engineering:f-uap-publications-corpus-bruehl-prosaic-explanations-argued-against, uap-reverse-engineering:f-uap-publications-corpus-bruehl-transients-nuclear, uap-reverse-engineering:f-uap-publications-corpus-bruehl-transients-uap-count | uap-reverse-engineering:f-uap-publications-corpus-audit-pooled-124-tests-vs-at-least-124, uap-reverse-engineering:f-uap-publications-corpus-bruehl-prosaic-explanations-argued-against |
| source | 10.1073/pnas.1702261114 | hyperbolic-daat-crystal:f-p4-assembly-chakra-penrose-duan2017-no-long-electronic-coherence | hyperbolic-daat-crystal:f-p4-assembly-chakra-penrose-duan2017-no-long-electronic-coherence |
| source | 10.1088/1674-1137/abddae | uap-reverse-engineering:f-dubna-element115-refs-kz-no-natural-115, uap-reverse-engineering:f-dubna-element115-refs-nolan-2022-verdict, uap-reverse-engineering:f-dubna-element115-refs-nubase-2020-286nh-289fl, uap-reverse-engineering:f-dubna-element115-refs-nubase-2020-287mc, uap-reverse-engineering:f-dubna-element115-refs-nubase-2020-288mc, uap-reverse-engineering:f-dubna-element115-refs-nubase-2020-289mc, uap-reverse-engineering:f-dubna-element115-refs-nubase-2020-290mc, uap-reverse-engineering:f-dubna-element115-refs-nubase-2020-290nh-290fl, uap-reverse-engineering:f-dubna-element115-refs-oganessian-2010-220ms, uap-reverse-engineering:f-lazar-chernobrov-core-lazar-220ms-upper-bound-understated, uap-reverse-engineering:f-lazar-chernobrov-core-lazar-all-moscovium-isotopes-short-lived | uap-reverse-engineering:f-dubna-element115-refs-interview-lifetime-1s, uap-reverse-engineering:f-lazar-chernobrov-core-lazar-220ms-upper-bound-understated |
| source | 10.1103/physrevc.87.014302 | uap-reverse-engineering:f-dubna-element115-refs-oganessian-2013-rerun | uap-reverse-engineering:f-dubna-element115-refs-shef-first-dozens-claim |
| source | 10.1103/physreve.61.4194 | hyperbolic-daat-crystal:f-p5-crystals-biofield-water-tegmark2000 | hyperbolic-daat-crystal:f-p4-assembly-chakra-penrose-tegmark2000-decoherence |
| source | 10.1103/physrevlett.111.112502 | uap-reverse-engineering:f-dubna-element115-refs-rudolph-2013-replication | uap-reverse-engineering:f-dubna-element115-refs-shef-first-dozens-claim |
| source | 10.1126/science.968480 | hyperbolic-daat-crystal:f-p3-model-catalog-literature-gdv-corona-follows-moisture-pressure-voltage, hyperbolic-daat-crystal:f-p5-crystals-biofield-water-pehek1976 | hyperbolic-daat-crystal:f-p4-assembly-chakra-penrose-pehek1976-moisture |
| source | 10.1186/s13102-022-00451-z | inspira-x:f-p5-regulation-evidence-kader-data-lack, inspira-x:f-p5-regulation-evidence-kader-oxygen-improved-vs-control, inspira-x:f-p5-regulation-evidence-kader-preliminary, inspira-x:f-p5-regulation-evidence-kader-quasi-experimental-design | inspira-x:f-p5-regulation-evidence-kader-art17-rapid-growth-not-documented |
| source | 10.1371/journal.pone.0011907 | hyperbolic-daat-crystal:f-p3-model-catalog-literature-low-impedance-follows-collagen, hyperbolic-daat-crystal:f-p6-meridians-notes-qa-ahn2010-collagen-bands, hyperbolic-daat-crystal:f-p6-meridians-notes-qa-ahn2010-only-li-meridian | hyperbolic-daat-crystal:f-p6-meridians-notes-qa-ahn2010-only-li-meridian |
| source | 10.15252/msb.20145513 | hyperbolic-saccharomyces:f-p5-notes-pseudorep-schmidtglenewinkel2014-decoupling, hyperbolic-saccharomyces:f-p5-notes-pseudorep-schmidtglenewinkel2014-wildtype | hyperbolic-saccharomyces:f-p5-notes-pseudorep-schmidtglenewinkel2014-study-overstated |
| source | 10.15761/jbn.1000134 | axionetic-art:f-fulltext-b-db-banchenko-algorithm-5-participants, axionetic-art:f-fulltext-b-db-banchenko-algorithm-7of18, banchenko-dream-research:f-p2-lucid-market-t1-10000-steps-observed, banchenko-dream-research:f-p2-lucid-market-t1-90pct-sleep-10pct-anxiety, banchenko-dream-research:f-p2-lucid-market-t1-activity-peak-december, banchenko-dream-research:f-p2-lucid-market-t1-algae-methylmercury, banchenko-dream-research:f-p2-lucid-market-t1-blood-tests-no-link, banchenko-dream-research:f-p2-lucid-market-t1-breath-kox, banchenko-dream-research:f-p2-lucid-market-t1-breathing-high-effect, banchenko-dream-research:f-p2-lucid-market-t1-conclusion-subjective, banchenko-dream-research:f-p2-lucid-market-t1-control-is-dropouts, banchenko-dream-research:f-p2-lucid-market-t1-diary-pwb-method, banchenko-dream-research:f-p2-lucid-market-t1-dropout-11, banchenko-dream-research:f-p2-lucid-market-t1-efficacy-all-walks, banchenko-dream-research:f-p2-lucid-market-t1-exercises-subjective-rem, banchenko-dream-research:f-p2-lucid-market-t1-hand-squeeze-recall, banchenko-dream-research:f-p2-lucid-market-t1-hyp12-high-probability, banchenko-dream-research:f-p2-lucid-market-t1-needs-eeg, banchenko-dream-research:f-p2-lucid-market-t1-negative-imagery, banchenko-dream-research:f-p2-lucid-market-t1-no-eeg-tholey, banchenko-dream-research:f-p2-lucid-market-t1-no-prior-ld-needed, banchenko-dream-research:f-p2-lucid-market-t1-nonparametric-no-test, banchenko-dream-research:f-p2-lucid-market-t1-pineal-calcification-hyp, banchenko-dream-research:f-p2-lucid-market-t1-pineal-reticular-mechanism, banchenko-dream-research:f-p2-lucid-market-t1-prepare-subjects-for-equipment, banchenko-dream-research:f-p2-lucid-market-t1-protocol-components, banchenko-dream-research:f-p2-lucid-market-t1-pwb-ld-coincide, banchenko-dream-research:f-p2-lucid-market-t1-pwb-method-gap, banchenko-dream-research:f-p2-lucid-market-t1-reality-check-claim, banchenko-dream-research:f-p2-lucid-market-t1-reality-check-protocol, banchenko-dream-research:f-p2-lucid-market-t1-red-light-melatonin, banchenko-dream-research:f-p2-lucid-market-t1-sandyk-calcification, banchenko-dream-research:f-p2-lucid-market-t1-seven-completers, banchenko-dream-research:f-p2-lucid-market-t1-subjective-minute, banchenko-dream-research:f-p2-lucid-market-t1-sugar-hyp, banchenko-dream-research:f-p2-lucid-market-t1-table2-ld-counts, banchenko-dream-research:f-p2-lucid-market-t1-theobromine-bbb, banchenko-dream-research:f-p2-lucid-market-t1-theobromine-pineal, banchenko-dream-research:f-p2-lucid-market-t1-tholey-seven-criteria, banchenko-dream-research:f-p2-lucid-market-t1-time-techniques-effective, banchenko-dream-research:f-p2-lucid-market-t1-twenty-year-development, banchenko-dream-research:f-p2-lucid-market-t1-two-post-course-ld, banchenko-dream-research:f-p2-lucid-market-t1-volunteer-group, banchenko-dream-research:f-p3-readme-guide-t1-sample-funnel, banchenko-dream-research:f-p4-analysis-intake-coauthor-overlap-three-papers, banchenko-dream-research:f-p4-analysis-intake-t1-own-limits, banchenko-dream-research:f-p4-analysis-intake-t1-publication-dates, research-hub:f-p2-lucid-stress-lucid-algae-methylmercury-neuroprotection, research-hub:f-p2-lucid-stress-lucid-biorhythm-theory-sleep-time-space, research-hub:f-p2-lucid-stress-lucid-blood-tests-did-not-reflect-results, research-hub:f-p2-lucid-stress-lucid-breathing-catecholamines, research-hub:f-p2-lucid-stress-lucid-breathing-pineal-dmt, research-hub:f-p2-lucid-stress-lucid-conclusion-breathing-self-report, research-hub:f-p2-lucid-stress-lucid-conclusion-diet-routine-sleep, research-hub:f-p2-lucid-stress-lucid-conclusion-high-efficiency-subjective, research-hub:f-p2-lucid-stress-lucid-conclusion-hypotheses-indirect-confirmation, research-hub:f-p2-lucid-stress-lucid-conclusion-negative-imagery-acetylcholine, research-hub:f-p2-lucid-stress-lucid-conclusion-prepare-subjects-for-equipment, research-hub:f-p2-lucid-stress-lucid-conclusion-theobromine-partially-proven, research-hub:f-p2-lucid-stress-lucid-december-peak, research-hub:f-p2-lucid-stress-lucid-definition-and-ps-equation, research-hub:f-p2-lucid-stress-lucid-definition-aware-asleep, research-hub:f-p2-lucid-stress-lucid-dropout-11-of-18, research-hub:f-p2-lucid-stress-lucid-exercise-improves-sleep-rem, research-hub:f-p2-lucid-stress-lucid-fluoride-calcification-ubiquitous, research-hub:f-p2-lucid-stress-lucid-hemisphere-sync-exercises, research-hub:f-p2-lucid-stress-lucid-hypothesis-i-pineal-calcification-ability, research-hub:f-p2-lucid-stress-lucid-hypothesis-iii-occipital-blood-flow, research-hub:f-p2-lucid-stress-lucid-hypothesis-ix-reality-checks, research-hub:f-p2-lucid-stress-lucid-hypothesis-v-left-hand-dream-recall, research-hub:f-p2-lucid-stress-lucid-hypothesis-viii-daylight-red-serotonin, research-hub:f-p2-lucid-stress-lucid-hypothesis-x-xi-walking, research-hub:f-p2-lucid-stress-lucid-hypothesis-xii-algorithm-induces-ld, research-hub:f-p2-lucid-stress-lucid-ld-subjective-rem-prolongation, research-hub:f-p2-lucid-stress-lucid-low-sugar-diet-dopamine-opioid, research-hub:f-p2-lucid-stress-lucid-main-group-completers-control-dropouts, research-hub:f-p2-lucid-stress-lucid-more-exercise-more-ld, research-hub:f-p2-lucid-stress-lucid-ninety-percent-better-sleep, research-hub:f-p2-lucid-stress-lucid-no-eeg-limitation, research-hub:f-p2-lucid-stress-lucid-nonparametric-stated, research-hub:f-p2-lucid-stress-lucid-ps-neuron-circuit, research-hub:f-p2-lucid-stress-lucid-pwb-coincidence-claim, research-hub:f-p2-lucid-stress-lucid-pwb-questionnaire-unreported, research-hub:f-p2-lucid-stress-lucid-rapid-preparation-no-training-claim, research-hub:f-p2-lucid-stress-lucid-reality-check-protocol, research-hub:f-p2-lucid-stress-lucid-red-light-melatonin-pineal, research-hub:f-p2-lucid-stress-lucid-sample-18-volunteers, research-hub:f-p2-lucid-stress-lucid-sandyk-pineal-calcification-hallucinations, research-hub:f-p2-lucid-stress-lucid-seven-of-eleven-completed-positive, research-hub:f-p2-lucid-stress-lucid-single-case-blood-test-improvement, research-hub:f-p2-lucid-stress-lucid-subjective-time-techniques, research-hub:f-p2-lucid-stress-lucid-table2-all-seven-reported-ld, research-hub:f-p2-lucid-stress-lucid-theobromine-pineal-restoration, research-hub:f-p2-lucid-stress-lucid-tholey-criteria-no-eeg, research-hub:f-p2-lucid-stress-lucid-two-ld-on-video-no-journal, research-hub:f-p2-lucid-stress-lucid-universal-effectiveness-claim | research-hub:f-p2-lucid-stress-griv-algorithm-validated-claim |
| source | 10.2147/cia.s145688 | inspira-x:f-p5-regulation-evidence-mehani-imt-emt-conclusion, inspira-x:f-p5-regulation-evidence-mehani-not-about-diaphragmatic | inspira-x:f-p5-regulation-evidence-mehani-not-about-diaphragmatic |
| source | 10.23793/zfa.2024.120 | hyperbolic-daat-crystal:f-p3-model-catalog-literature-gdv-low-repeat-reliability | hyperbolic-daat-crystal:f-p4-assembly-chakra-penrose-miraglia2024b-gdv-unreliable |
| source | 10.31275/20222415 | uap-reverse-engineering:f-dubna-element115-refs-powell-2022-ubatuba, uap-reverse-engineering:f-uap-publications-corpus-powell-2022-austin-lab-mg-error, uap-reverse-engineering:f-uap-publications-corpus-powell-2022-catalog-grey-literature-vs-journal, uap-reverse-engineering:f-uap-publications-corpus-powell-2022-colorado-26mg-erroneous, uap-reverse-engineering:f-uap-publications-corpus-powell-2022-custody-chain-breaks, uap-reverse-engineering:f-uap-publications-corpus-powell-2022-high-purity-mg-strontium, uap-reverse-engineering:f-uap-publications-corpus-powell-2022-isotope-ratio-cannot-prove-origin, uap-reverse-engineering:f-uap-publications-corpus-powell-2022-study-prior-analyses-terrestrial-crosscheck, uap-reverse-engineering:f-uap-publications-corpus-powell-2022-trace-elements-labs-disagree, uap-reverse-engineering:f-uap-publications-corpus-powell-2022-ubatuba-mg-isotopes-terrestrial | uap-reverse-engineering:f-uap-publications-corpus-powell-2022-catalog-grey-literature-vs-journal |
| source | 10.33140/iimj.02.01.06 | asrp-drift:f-p1-master-cards-iimj-citation-is-dream-paper, asrp-drift:f-p1-master-cards-layer2-dream-sync-method, asrp-drift:f-p4-spec-catalog-dream-sync-paper-identifiers, asrp-drift:f-p5-intake-guide-dream-sync-borrowed, banchenko-dream-research:f-p1-dream-sync-abstract-ld-stable-vs-data, banchenko-dream-research:f-p1-dream-sync-attendance-diary-regularity, banchenko-dream-research:f-p1-dream-sync-claim-journaling-affects-dreams, banchenko-dream-research:f-p1-dream-sync-claim-whole-group-100-percent, banchenko-dream-research:f-p1-dream-sync-conclusion-sync-affects-dream-content, banchenko-dream-research:f-p1-dream-sync-corpus-366, banchenko-dream-research:f-p1-dream-sync-definition-synchronization, banchenko-dream-research:f-p1-dream-sync-definition-tag-meme, banchenko-dream-research:f-p1-dream-sync-dreaming-cell-concept, banchenko-dream-research:f-p1-dream-sync-duane-first-simultaneous-eeg, banchenko-dream-research:f-p1-dream-sync-em-hypothesis-lucid, banchenko-dream-research:f-p1-dream-sync-gap-no-separate-room-phase-sync, banchenko-dream-research:f-p1-dream-sync-group-selection, banchenko-dream-research:f-p1-dream-sync-hive-seven-minimum, banchenko-dream-research:f-p1-dream-sync-hypothesis-1-brain-emission, banchenko-dream-research:f-p1-dream-sync-hypothesis-2-dream-content, banchenko-dream-research:f-p1-dream-sync-indirect-engagement-detail-tagmemes, banchenko-dream-research:f-p1-dream-sync-intervention-discussion, banchenko-dream-research:f-p1-dream-sync-intervention-sync-viewing, banchenko-dream-research:f-p1-dream-sync-kapustin-markers-attract, banchenko-dream-research:f-p1-dream-sync-ld-conclusion-induction-needed, banchenko-dream-research:f-p1-dream-sync-ld-operational-definition, banchenko-dream-research:f-p1-dream-sync-model-detects-objects, banchenko-dream-research:f-p1-dream-sync-optical-intercellular, banchenko-dream-research:f-p1-dream-sync-parameters-seven, banchenko-dream-research:f-p1-dream-sync-participants, banchenko-dream-research:f-p1-dream-sync-periods, banchenko-dream-research:f-p1-dream-sync-pipeline, banchenko-dream-research:f-p1-dream-sync-prediction-team-cohesion, banchenko-dream-research:f-p1-dream-sync-result-dream-count, banchenko-dream-research:f-p1-dream-sync-result-group-dreams, banchenko-dream-research:f-p1-dream-sync-result-group-dreams-lucid-drop, banchenko-dream-research:f-p1-dream-sync-result-ld-count, banchenko-dream-research:f-p1-dream-sync-result-ld-not-increased, banchenko-dream-research:f-p1-dream-sync-result-ld-share, banchenko-dream-research:f-p1-dream-sync-result-ld-whole-group-unchanged, banchenko-dream-research:f-p1-dream-sync-result-whole-group-ratio, banchenko-dream-research:f-p1-dream-sync-schumann-channel, banchenko-dream-research:f-p1-dream-sync-table-activity-null, banchenko-dream-research:f-p1-dream-sync-table-body-parts-null, banchenko-dream-research:f-p1-dream-sync-table-devices, banchenko-dream-research:f-p1-dream-sync-table-door-trees-train, banchenko-dream-research:f-p1-dream-sync-table-emotions, banchenko-dream-research:f-p1-dream-sync-table-energy-flows, banchenko-dream-research:f-p1-dream-sync-table-interior-detail, banchenko-dream-research:f-p1-dream-sync-table-landscape-trees-sea, banchenko-dream-research:f-p1-dream-sync-table-locations, banchenko-dream-research:f-p1-dream-sync-table-people-children, banchenko-dream-research:f-p1-dream-sync-table-sea-not-discussed, banchenko-dream-research:f-p1-dream-sync-table-spaces, banchenko-dream-research:f-p1-dream-sync-table-tag-meme-conclusion, banchenko-dream-research:f-p1-dream-sync-table-train-posthoc-tagmeme, banchenko-dream-research:f-p1-dream-sync-voss-gamma-induction, banchenko-dream-research:f-p3-readme-guide-t2-content-vs-lucid-summary, banchenko-dream-research:f-p3-readme-guide-t2-no-funding, research-hub:f-p1-dream-sync-nft-analysis-pipeline, research-hub:f-p1-dream-sync-nft-banchenko-algorithm-effective, research-hub:f-p1-dream-sync-nft-biological-medium-claim, research-hub:f-p1-dream-sync-nft-children-people, research-hub:f-p1-dream-sync-nft-claim-journaling-affects-dreams, research-hub:f-p1-dream-sync-nft-conclusion-sync-affects-content, research-hub:f-p1-dream-sync-nft-corpus-366, research-hub:f-p1-dream-sync-nft-definition-meme-tag-meme, research-hub:f-p1-dream-sync-nft-design-two-periods, research-hub:f-p1-dream-sync-nft-dna-coherent-emission, research-hub:f-p1-dream-sync-nft-dna-holographic-plate, research-hub:f-p1-dream-sync-nft-dreaming-cell-concept, research-hub:f-p1-dream-sync-nft-duane-first-eeg, research-hub:f-p1-dream-sync-nft-em-hypothesis-lucid, research-hub:f-p1-dream-sync-nft-emotions-less-described, research-hub:f-p1-dream-sync-nft-group-adherence, research-hub:f-p1-dream-sync-nft-group-composition, research-hub:f-p1-dream-sync-nft-group-dreams-lucid-share-fell, research-hub:f-p1-dream-sync-nft-group-selection-rationale, research-hub:f-p1-dream-sync-nft-hive-seven-minimum, research-hub:f-p1-dream-sync-nft-hypotheses-h1-h2, research-hub:f-p1-dream-sync-nft-indirect-engagement-detail, research-hub:f-p1-dream-sync-nft-intervention-protocol, research-hub:f-p1-dream-sync-nft-kapustin-markers-attract, research-hub:f-p1-dream-sync-nft-kapustin-quality-control-claim, research-hub:f-p1-dream-sync-nft-kox-sympathetic-immune, research-hub:f-p1-dream-sync-nft-laberge-nagel-occipital, research-hub:f-p1-dream-sync-nft-ld-not-increased-vs-abstract, research-hub:f-p1-dream-sync-nft-limitation-subjects, research-hub:f-p1-dream-sync-nft-literature-pilots-synchrony, research-hub:f-p1-dream-sync-nft-literature-teacher-student, research-hub:f-p1-dream-sync-nft-model-detects-objects, research-hub:f-p1-dream-sync-nft-no-funding-statement, research-hub:f-p1-dream-sync-nft-novelty-em-mediators, research-hub:f-p1-dream-sync-nft-null-activity, research-hub:f-p1-dream-sync-nft-null-body-parts, research-hub:f-p1-dream-sync-nft-prediction-team-cohesion, research-hub:f-p1-dream-sync-nft-result-dream-count, research-hub:f-p1-dream-sync-nft-result-group-dreams, research-hub:f-p1-dream-sync-nft-result-ld-count, research-hub:f-p1-dream-sync-nft-result-ld-share, research-hub:f-p1-dream-sync-nft-result-whole-group-ratio, research-hub:f-p1-dream-sync-nft-schumann-resonance, research-hub:f-p1-dream-sync-nft-sea-not-tag-meme, research-hub:f-p1-dream-sync-nft-seven-parameters, research-hub:f-p1-dream-sync-nft-spirulina-health, research-hub:f-p1-dream-sync-nft-table-interior-all-dreamers, research-hub:f-p1-dream-sync-nft-table-locations-spaces-interior, research-hub:f-p1-dream-sync-nft-table-locations-two-times, research-hub:f-p1-dream-sync-nft-table-tag-meme-counts, research-hub:f-p1-dream-sync-nft-voss-gamma-stimulation, research-hub:f-p1-dream-sync-nft-wim-hof-algorithm-claim | banchenko-dream-research:f-p1-dream-sync-abstract-ld-stable-vs-data |
| source | 10.33140/jibf.03.01.03 | global-forecasting-system:f-p1-hub-guide-tracks-paper1-describes-gms-gfs-and-qrl-tokenization, global-forecasting-system:f-p1-hub-guide-tracks-paper1-doi-and-dates, global-forecasting-system:f-p1-hub-guide-tracks-whitepaper-asserts-quantum-intelligence-mechanism, gms:f-p1-whitepaper-fig4-bundles-not-enumerated, gms:f-p1-whitepaper-fig4-gms-mints-identifier, gms:f-p1-whitepaper-fig4-store-branch-no-rights, gms:f-p1-whitepaper-fig4-system-assigns-to-creator, gms:f-p1-whitepaper-fig5-buyer-receives-account-entry, gms:f-p1-whitepaper-fig5-exchange-initiates-transfer, gms:f-p1-whitepaper-fig5-exchange-own-database, gms:f-p1-whitepaper-fig5-no-secondary-transfer, gms:f-p2-ecosystem-banchenko-market-collision, gms:f-p2-ecosystem-kapusta-on-qrl-unsupported, gms:f-p3-front-guide-en-banchenko-market-definition, gms:f-p3-front-guide-en-design-omits-rights-terms, gms:f-p3-front-guide-en-exchange-user-flow-and-rental, gms:f-p3-front-guide-en-figure6-theory-not-tested, gms:f-p3-front-guide-en-gms-and-gfs-share-one-whitepaper, gms:f-p3-front-guide-en-market-figures-conceptual, gms:f-p3-front-guide-en-no-gms-only-publication, gms:f-p3-front-guide-en-whitepaper-ethics-risks, gms:f-p3-front-guide-en-whitepaper-publication-card, research-hub:f-p3-forecasting-gfs-module-designed, research-hub:f-p4-gms-gfs-acetylcholine-rem, research-hub:f-p4-gms-gfs-antennas-dream-images, research-hub:f-p4-gms-gfs-autoencoders-gans-reconstruct, research-hub:f-p4-gms-gfs-blockchain-prevents-leaks, research-hub:f-p4-gms-gfs-brookings-inequality, research-hub:f-p4-gms-gfs-cnn-conscious-unconscious, research-hub:f-p4-gms-gfs-cnn-meditation-alpha-theta, research-hub:f-p4-gms-gfs-crypto-growth-2024, research-hub:f-p4-gms-gfs-crypto-marketcap-1tn, research-hub:f-p4-gms-gfs-dream-brain-areas-transmitters, research-hub:f-p4-gms-gfs-dream-control-by-others, research-hub:f-p4-gms-gfs-dream-event-matching-algorithm, research-hub:f-p4-gms-gfs-dream-exchange-not-yet-operating, research-hub:f-p4-gms-gfs-dream-prophetic-force, research-hub:f-p4-gms-gfs-dream-value-predictive-power, research-hub:f-p4-gms-gfs-eeg-bands-characterise-states, research-hub:f-p4-gms-gfs-eeg-resolution, research-hub:f-p4-gms-gfs-embodied-dependency, research-hub:f-p4-gms-gfs-emf-altered-states, research-hub:f-p4-gms-gfs-ethics-risks-listed, research-hub:f-p4-gms-gfs-existing-dream-exchanges, research-hub:f-p4-gms-gfs-feasibility-demonstrated, research-hub:f-p4-gms-gfs-fmri-resolution, research-hub:f-p4-gms-gfs-four-regions-claim, research-hub:f-p4-gms-gfs-induction-techniques, research-hub:f-p4-gms-gfs-inglehart-postmaterialism, research-hub:f-p4-gms-gfs-lofty-148, research-hub:f-p4-gms-gfs-lucid-cognitive-effects, research-hub:f-p4-gms-gfs-lucid-dream-objectifiable, research-hub:f-p4-gms-gfs-lucid-mostly-rem, research-hub:f-p4-gms-gfs-lucid-states-unattainable-awake, research-hub:f-p4-gms-gfs-mckinsey-skill-shift, research-hub:f-p4-gms-gfs-meg-fnirs, research-hub:f-p4-gms-gfs-mental-object-definition, research-hub:f-p4-gms-gfs-method-intuitive-insights, research-hub:f-p4-gms-gfs-mobius-intersection, research-hub:f-p4-gms-gfs-no-objective-mapping, research-hub:f-p4-gms-gfs-no-theory-of-consciousness, research-hub:f-p4-gms-gfs-noninvasive-only, research-hub:f-p4-gms-gfs-nonlocal-consciousness, research-hub:f-p4-gms-gfs-orch-or-premise, research-hub:f-p4-gms-gfs-pca-nmf-patterns, research-hub:f-p4-gms-gfs-physics-laws-reading-possible, research-hub:f-p4-gms-gfs-prefrontal-activation-lucid, research-hub:f-p4-gms-gfs-prefrontal-limbic-interaction, research-hub:f-p4-gms-gfs-qrl-xmss, research-hub:f-p4-gms-gfs-quantum-computers-devalue-crypto, research-hub:f-p4-gms-gfs-quantum-consciousness-needs-qrl, research-hub:f-p4-gms-gfs-quantum-implies-transmissible, research-hub:f-p4-gms-gfs-quantum-intelligence-particle, research-hub:f-p4-gms-gfs-raw-data-not-state, research-hub:f-p4-gms-gfs-real-estate-analogy, research-hub:f-p4-gms-gfs-results-modules-developed-tested, research-hub:f-p4-gms-gfs-results-possibility-demonstrated, research-hub:f-p4-gms-gfs-rnn-lucid-onset-prediction, research-hub:f-p4-gms-gfs-search-purchase-flow, research-hub:f-p4-gms-gfs-shared-mental-object, research-hub:f-p4-gms-gfs-sleep-mask-devices, research-hub:f-p4-gms-gfs-state-exchange-flow, research-hub:f-p4-gms-gfs-token-value-criteria, research-hub:f-p4-gms-gfs-tokenization-feasible, research-hub:f-p4-gms-gfs-transfer-scheme, research-hub:f-p4-gms-gfs-within-scientific-paradigm, research-hub:f-p4-gms-gfs-xenon-dreams | gms:f-p2-ecosystem-kapusta-on-qrl-unsupported |
| source | 10.33425/2690-8077.1119 | global-forecasting-system:f-p1-hub-guide-tracks-paper2-158-dreams-split, global-forecasting-system:f-p1-hub-guide-tracks-paper2-all-p-nonsignificant, global-forecasting-system:f-p1-hub-guide-tracks-paper2-beacons-of-time, global-forecasting-system:f-p1-hub-guide-tracks-paper2-doi-and-dates, global-forecasting-system:f-p1-hub-guide-tracks-paper2-fibonacci-intervals, global-forecasting-system:f-p1-hub-guide-tracks-paper2-four-mechanism-hypotheses-speculative, global-forecasting-system:f-p1-hub-guide-tracks-paper2-regression-models-from-dream-factors, global-forecasting-system:f-p1-hub-guide-tracks-paper2-second-mechanism-superorganism, global-forecasting-system:f-p1-hub-guide-tracks-paper2-stage4-kapustin-markers-method, global-forecasting-system:f-p1-hub-guide-tracks-paper2-states-demonstrated-despite-null, global-forecasting-system:f-p1-hub-guide-tracks-paper2-synchronous-dream-peaks, global-forecasting-system:f-p1-hub-guide-tracks-paper2-ten-row-regression, global-forecasting-system:f-p1-hub-guide-tracks-paper2-verification-windows-origin, global-forecasting-system:f-p2-literature-notes-and-bem-precognition-mossbridge2018-not-checked, global-forecasting-system:f-p2-literature-notes-and-bem-precognition-pa-bem2011-first-person-leftover, global-forecasting-system:f-p2-literature-notes-and-bem-precognition-pa-cardena-matches-no-reply-cited, global-forecasting-system:f-p2-literature-notes-and-bem-precognition-pa-cites-no-failed-replications, global-forecasting-system:f-p2-literature-notes-and-bem-precognition-pa-reproduces-bem2015-numbers-match, global-forecasting-system:f-p2-literature-notes-and-bem-precognition-pa-three-sources-abstracts-reproduced, global-forecasting-system:f-p2-literature-notes-and-bem-precognition-references-readme-no-scoring-literature, global-forecasting-system:f-p2-literature-notes-and-bem-precognition-references-readme-verdict-tally, research-hub:f-p3-forecasting-aladdin-description, research-hub:f-p3-forecasting-aladdin-human-free, research-hub:f-p3-forecasting-asrp-self-citation-16-of-57, research-hub:f-p3-forecasting-beacons-of-time, research-hub:f-p3-forecasting-blackrock-attribution, research-hub:f-p3-forecasting-claim-brain-processes-day-info, research-hub:f-p3-forecasting-claim-needs-verification, research-hub:f-p3-forecasting-cocoa-anecdote, research-hub:f-p3-forecasting-discussion-correlation-demonstrated, research-hub:f-p3-forecasting-dream-burst-jan-2018, research-hub:f-p3-forecasting-dream-bursts-calendar, research-hub:f-p3-forecasting-dream-sample-158, research-hub:f-p3-forecasting-event-intervals-fibonacci, research-hub:f-p3-forecasting-gfs-data-basis, research-hub:f-p3-forecasting-gfs-dominance, research-hub:f-p3-forecasting-gfs-module-designed, research-hub:f-p3-forecasting-hyp-corpora-arenacea, research-hub:f-p3-forecasting-hyp-h-field-antenna, research-hub:f-p3-forecasting-hyp-multidimensional-brain, research-hub:f-p3-forecasting-hyp-superorganism, research-hub:f-p3-forecasting-interval-counts, research-hub:f-p3-forecasting-method-manual-stock-linking, research-hub:f-p3-forecasting-method-matching, research-hub:f-p3-forecasting-method-self-verified-prophecy, research-hub:f-p3-forecasting-own-admit-coincidence, research-hub:f-p3-forecasting-prophecy-world-view, research-hub:f-p3-forecasting-purpose-hypothetical-asrp-basis, research-hub:f-p3-forecasting-reg-claim-direct-impact, research-hub:f-p3-forecasting-reg1-null, research-hub:f-p3-forecasting-reg2-interpretation, research-hub:f-p3-forecasting-reg2-null, research-hub:f-p3-forecasting-table1-n10, research-hub:f-p3-forecasting-vopson-infodynamics | research-hub:f-p3-forecasting-reg2-interpretation |
| source | 10.3389/fncom.2017.00048 | global-forecasting-system:f-p2-literature-notes-and-bem-precognition-reimann2017-simplices-not-dimensions, global-forecasting-system:f-p3-forecasting-and-dream-papers-reimann-active-cliques-exceed-edge-expectation, global-forecasting-system:f-p3-forecasting-and-dream-papers-reimann-celegans-many-high-dimensional-simplices, global-forecasting-system:f-p3-forecasting-and-dream-papers-reimann-complexity-depends-on-morphology, global-forecasting-system:f-p3-forecasting-and-dream-papers-reimann-conjecture-stimulus-processing-by-cliques, global-forecasting-system:f-p3-forecasting-and-dream-papers-reimann-high-dimensional-directed-simplices-in-reconstruction, global-forecasting-system:f-p3-forecasting-and-dream-papers-reimann-in-vitro-simplices-up-to-dimension-4, global-forecasting-system:f-p3-forecasting-and-dream-papers-reimann-model-omits-extrinsic-connections, global-forecasting-system:f-p3-forecasting-and-dream-papers-reimann-null-models-far-fewer-simplices, global-forecasting-system:f-p3-forecasting-and-dream-papers-reimann-null-models-no-high-dimensional-cavities, global-forecasting-system:f-p3-forecasting-and-dream-papers-reimann-reconstruction-validated-and-reproduces-behaviors, global-forecasting-system:f-p3-forecasting-and-dream-papers-reimann-shared-input-drives-pair-correlation, global-forecasting-system:f-p3-forecasting-and-dream-papers-reimann-spike-correlation-increases-with-clique-membership, global-forecasting-system:f-p3-forecasting-and-dream-papers-reimann-stereotypical-cavity-evolution, global-forecasting-system:f-p3-forecasting-and-dream-papers-reimann-tissue-simplex-counts-exceed-model | research-hub:f-p3-forecasting-hyp-multidimensional-brain |
| source | 10.3389/fpubh.2023.1284632 | inspira-x:f-p5-regulation-evidence-gonzalezmartin-student-interest | inspira-x:f-p5-regulation-evidence-art19-widened-from-gonzalezmartin |
| source | 10.3390/s19040894 | hyperbolic-saccharomyces:f-p3-design-prereg-turbidity-r2-081-claim, hyperbolic-saccharomyces:f-p5-notes-pseudorep-august2019-r2, hyperbolic-saccharomyces:f-p6-methods-fulltext-au-18-flasks-340-measurements, hyperbolic-saccharomyces:f-p6-methods-fulltext-au-calibration-against-spectrophotometer, hyperbolic-saccharomyces:f-p6-methods-fulltext-au-flask-images-vary-despite-care, hyperbolic-saccharomyces:f-p6-methods-fulltext-au-proof-of-concept-only, hyperbolic-saccharomyces:f-p6-methods-fulltext-au-r2-081-leave-one-experiment-out, hyperbolic-saccharomyces:f-p6-methods-fulltext-au-r2-by-location | hyperbolic-saccharomyces:f-p5-notes-pseudorep-august2019-study-overstated |
| source | 10.3390/s25030783 | uap-reverse-engineering:f-dubna-element115-refs-domine-2025-commissioning, uap-reverse-engineering:f-uap-publications-corpus-domine-144-ambiguous-wording-crosscheck, uap-reverse-engineering:f-uap-publications-corpus-domine-allsky-ir-baseline, uap-reverse-engineering:f-uap-publications-corpus-domine-outlier-upper-limit | uap-reverse-engineering:f-uap-publications-corpus-domine-144-ambiguous-wording-crosscheck |
| source | 10.59661/001c.131854 | uap-reverse-engineering:f-dubna-element115-refs-grosvenor-2025-sample, uap-reverse-engineering:f-uap-publications-corpus-grosvenor-874-incidents-from-590-base, uap-reverse-engineering:f-uap-publications-corpus-grosvenor-atomic-site-activity-ceased-over-time, uap-reverse-engineering:f-uap-publications-corpus-grosvenor-atomic-sites-more-reports-than-controls, uap-reverse-engineering:f-uap-publications-corpus-grosvenor-atomic-weapons-survey-ranked-first, uap-reverse-engineering:f-uap-publications-corpus-grosvenor-reporting-bias-not-discounted, uap-reverse-engineering:f-uap-publications-corpus-grosvenor-scoring-is-expert-judgement, uap-reverse-engineering:f-uap-publications-corpus-limina-publisher-scu-vs-suaps | uap-reverse-engineering:f-uap-publications-corpus-limina-publisher-scu-vs-suaps |

## 3. Зона поражения

Опровергнутые или отсутствующие выводы, на которые ещё опираются:

| вывод | статус | критичные посылки | прочие посылки | тезисы под угрозой |
|---|---|---|---|---|
| banchenko-dream-research:f-p5-notes-a-m-fogli2020-verdict-benchmark | failed-check |  | banchenko-dream-research:p-ai-matching, banchenko-dream-research:p-ai-precedent |  |
| banchenko-dream-research:f-p6-notes-m-z-wikstrom2022-verdict-matches | failed-check |  | banchenko-dream-research:p-citations-overstated, banchenko-dream-research:p-mechanism |  |
| global-forecasting-system:f-p1-hub-guide-tracks-paper1-doi-and-dates | failed-check |  | global-forecasting-system:p-no-replication, global-forecasting-system:p-publication-record |  |
| asrp-drift:f-p1-master-cards-drift-bci-integration-no-evidence-in-corpus | failed-check | asrp-drift:p-nothing-shown |  | asrp-drift |
| asrp-drift:f-p1-master-cards-layer1-grivtsova-alpha | failed-check | asrp-drift:p-borrows-three-methods |  | asrp-drift |
| asrp-drift:f-p1-master-cards-phase4-partner-targets | failed-check |  | asrp-drift:p-context-own-disclaimers |  |
| asrp-drift:f-p2-ecosystem-relations-graph-three-node-ids | failed-check |  | asrp-drift:p-borrows-three-methods |  |
| asrp-drift:f-p2-ecosystem-relations-inspira-x-handoff-undocumented | failed-check |  | asrp-drift:p-feeds-five-subsystems |  |
| asrp-drift:f-p2-ecosystem-relations-kma-three-way-drift-only | failed-check |  | asrp-drift:p-borrows-three-methods |  |
| axionetic-art:f-platform-oq005-artwork-specific-response-unknown | failed-check |  | axionetic-art:p-3 |  |
| axionetic-art:f-science-hasson-shared-input-core-alternative | failed-check |  | axionetic-art:p-2 |  |
| axionetic-art:f-science-human-research-blocked | failed-check |  | axionetic-art:p-8 |  |
| axionetic-art:f-science-similarity-not-reproduction | failed-check | axionetic-art:p-6 |  | axionetic-art |
| banchenko-dream-research:f-p1-dream-sync-abstract-ld-stable-vs-data | failed-check |  | banchenko-dream-research:p-lucid-not-raised |  |
| banchenko-dream-research:f-p1-dream-sync-table-people-children | failed-check |  | banchenko-dream-research:p-tag-meme-detail |  |
| banchenko-dream-research:f-p2-lucid-market-t1-nonparametric-no-test | failed-check |  | banchenko-dream-research:p-track1-precondition |  |
| banchenko-dream-research:f-p3-readme-guide-hub-all-preliminary | failed-check |  | banchenko-dream-research:p-publication-independence |  |
| banchenko-dream-research:f-p3-readme-guide-t3-model-no-operation | failed-check |  | banchenko-dream-research:p-track3-model |  |
| banchenko-dream-research:f-p6-notes-m-z-stumbrys2012-verdict-matches | failed-check |  | banchenko-dream-research:p-citations-overstated |  |
| global-forecasting-system:f-p1-hub-guide-tracks-patent-held-by-asrp-llp-claim-refuted | failed-check |  | global-forecasting-system:p-publication-record |  |
| global-forecasting-system:f-p1-hub-guide-tracks-study-repo-null-quotation-withdrawn | refuted |  | global-forecasting-system:p-adversarial-narrowing |  |
| global-forecasting-system:f-p4-theory-and-sensor-papers-hameroff-xenon-only-example | failed-check |  | global-forecasting-system:p-mechanisms-speculative |  |
| global-forecasting-system:f-p6-track4-raw-design-adv1-live-openapi-33-operations | failed-check | global-forecasting-system:p-engine-no-route |  | global-forecasting-system |
| gms:f-p1-whitepaper-card-authors-asrp-founders | failed-check | gms:p-4-single-shared-source |  | gms |
| gms:f-p1-whitepaper-data-pack-status-vs-later-correction | failed-check |  | gms:p-7-study-reliability |  |
| gms:f-p1-whitepaper-gfs-kazpatent-application-number | failed-check |  | gms:p-5-claimed-vs-proven |  |
| gms:f-p3-front-guide-en-gfs-live-api-claim-unchecked | failed-check |  | gms:p-1-not-built |  |
| gms:f-p3-front-guide-en-gms-and-gfs-share-one-whitepaper | failed-check | gms:p-4-single-shared-source |  | gms |
| gms:f-p3-front-guide-en-no-gms-only-publication | failed-check | gms:p-4-single-shared-source |  | gms |
| gms:f-p3-front-guide-en-product-status-label-conflict | failed-check |  | gms:p-2-substrate-layer |  |
| hyperbolic-agricultural:f-channel17-series-article-own-limitations | failed-check |  | hyperbolic-agricultural:p-article |  |
| hyperbolic-agricultural:f-ecosystem-open-photos-percipient-photo-set-no-comparison-drawn | failed-check |  | hyperbolic-agricultural:p-photos |  |
| hyperbolic-agricultural:f-pattern-embedding-dinov2-classifier-balanced-accuracy | failed-check | hyperbolic-agricultural:p-pilot-preliminary |  | hyperbolic-agricultural |
| hyperbolic-agricultural:f-pattern-embedding-llm-panel-chance-classification | failed-check |  | hyperbolic-agricultural:p-pilot-preliminary |  |
| hyperbolic-agricultural:f-readme-plan-evidence-emitter-not-described | failed-check |  | hyperbolic-agricultural:p-design |  |
| hyperbolic-blood-plasma:f-blinded-llm-and-cv-ml-batch-amplifies-signal | failed-check |  | hyperbolic-blood-plasma:p-other-models-at-chance |  |
| hyperbolic-blood-plasma:f-blinded-llm-and-cv-ml-blinded-above-chance-claim | failed-check |  | hyperbolic-blood-plasma:p-other-models-at-chance |  |
| hyperbolic-blood-plasma:f-blinded-llm-and-cv-ml-cv-p05-anomaly | failed-check | hyperbolic-blood-plasma:p-other-models-at-chance |  | hyperbolic-blood-plasma |
| hyperbolic-blood-plasma:f-blinded-llm-and-cv-ml-dino-leave-patient-out-9-of-19 | failed-check |  | hyperbolic-blood-plasma:p-other-models-at-chance |  |
| hyperbolic-blood-plasma:f-blinded-llm-and-cv-ml-dino-signal-maybe-confound | failed-check |  | hyperbolic-blood-plasma:p-other-models-at-chance |  |
| hyperbolic-blood-plasma:f-blinded-llm-and-cv-ml-mistral-multitube-blinded-54-5 | failed-check |  | hyperbolic-blood-plasma:p-other-models-at-chance |  |
| hyperbolic-blood-plasma:f-blinded-llm-and-cv-ml-per-run-spread | failed-check | hyperbolic-blood-plasma:p-best-llm-run-confounded |  | hyperbolic-blood-plasma |
| hyperbolic-blood-plasma:f-blinded-llm-and-cv-ml-tier-1-gemini-mistral | failed-check |  | hyperbolic-blood-plasma:p-other-models-at-chance |  |
| hyperbolic-blood-plasma:f-claimed-vs-shown-and-ecosystem-readme-preregistered-before-data | failed-check |  | hyperbolic-blood-plasma:p-prereg-outcomes-unmeasured |  |
| hyperbolic-blood-plasma:f-claimed-vs-shown-and-ecosystem-readme-reproducible-signal | failed-check |  | hyperbolic-blood-plasma:p-other-models-at-chance |  |
| hyperbolic-blood-plasma:f-design-protocol-prereg-prereg-date-2026-01-25 | failed-check | hyperbolic-blood-plasma:p-prereg-outcomes-unmeasured |  | hyperbolic-blood-plasma |
| hyperbolic-blood-plasma:f-design-protocol-prereg-review-best-cv-result-inconclusive | failed-check | hyperbolic-blood-plasma:p-other-models-at-chance |  | hyperbolic-blood-plasma |
| hyperbolic-blood-plasma:f-design-protocol-prereg-review-issue8-significance-unsupported | failed-check | hyperbolic-blood-plasma:p-image-metrics-not-a-test |  | hyperbolic-blood-plasma |
| hyperbolic-blood-plasma:f-donor-sessions-hub-ch21-clot-count-null | failed-check |  | hyperbolic-blood-plasma:p-image-metrics-not-a-test |  |
| hyperbolic-blood-plasma:f-donor-sessions-hub-clot-area | failed-check |  | hyperbolic-blood-plasma:p-image-metrics-not-a-test |  |
| hyperbolic-blood-plasma:f-donor-sessions-i3-channel-time-claim | failed-check |  | hyperbolic-blood-plasma:p-hypothesis-and-motivation |  |
| hyperbolic-blood-plasma:f-donor-sessions-i3-coagulation-assays-planned | failed-check | hyperbolic-blood-plasma:p-direct-measurement-absent |  | hyperbolic-blood-plasma |
| hyperbolic-blood-plasma:f-donor-sessions-i3-timelapse-vs-stills | failed-check |  | hyperbolic-blood-plasma:p-planned-work-not-done |  |
| hyperbolic-blood-plasma:f-early-reports-and-planned-work-llm-vision-validated-primary-tool | failed-check |  | hyperbolic-blood-plasma:p-image-metrics-not-a-test |  |
| hyperbolic-blood-plasma:f-issues-protocol-and-publication-publication-claims-significant-findings-ready | failed-check |  | hyperbolic-blood-plasma:p-image-metrics-not-a-test |  |
| hyperbolic-daat-crystal:f-p1-core-theory-ev-no-study-tested-crystal-changes-body-fields | failed-check |  | hyperbolic-daat-crystal:p-2-crystal-acts-on-body |  |
| hyperbolic-daat-crystal:f-p2-design-protocols-cuso4-identity-unconfirmed | failed-check |  | hyperbolic-daat-crystal:p-8-material-identity |  |
| hyperbolic-daat-crystal:f-p2-design-protocols-power-at-sesoi-inconclusive | failed-check |  | hyperbolic-daat-crystal:p-6-design-can-discriminate |  |
| hyperbolic-daat-crystal:f-p3-model-catalog-literature-no-crystal-effect-on-channels-shown | failed-check |  | hyperbolic-daat-crystal:p-2-crystal-acts-on-body |  |
| hyperbolic-daat-crystal:f-p4-assembly-chakra-penrose-lenggenhager2007-drift-inconsistent | failed-check |  | hyperbolic-daat-crystal:p-5-centre-to-assembly-point |  |
| hyperbolic-daat-crystal:f-p4-assembly-chakra-penrose-orch-or-no-measured-superposition | failed-check |  | hyperbolic-daat-crystal:p-5-centre-to-assembly-point |  |
| hyperbolic-emitter-programs:f-part-2-evidence-open-adam-kadmon-normalises-all-programs-no-procedure | failed-check |  | hyperbolic-emitter-programs:p-tree-convention |  |
| hyperbolic-emitter-programs:f-part-2-evidence-open-planet-correspondences-avvadon-cross-check-not-recorded | failed-check |  | hyperbolic-emitter-programs:p-tree-convention |  |
| hyperbolic-emitter-programs:f-part-2-evidence-open-pyramid-recordings-no-source-no-licence | failed-check |  | hyperbolic-emitter-programs:p-raw-archive |  |
| hyperbolic-emitter-programs:f-part-4-raw-data-missions-voyager-licence-status | failed-check |  | hyperbolic-emitter-programs:p-raw-archive |  |
| hyperbolic-emitter-programs:f-part-5-docs-reference-ak-totals-consistent | failed-check |  | hyperbolic-emitter-programs:p-count-consistency |  |
| hyperbolic-emitter-programs:f-part-5-docs-reference-catalog-raw-total-mismatch | failed-check |  | hyperbolic-emitter-programs:p-raw-archive |  |
| hyperbolic-emitter-programs:f-part-5-docs-reference-catalog-total-runtime-size | failed-check |  | hyperbolic-emitter-programs:p-count-consistency |  |
| hyperbolic-emitter-programs:f-part-5-docs-reference-playback-raw-data-pipeline | failed-check |  | hyperbolic-emitter-programs:p-transform-pending |  |
| hyperbolic-emitter-programs:f-part-5-docs-reference-tree-pillars-worlds | failed-check |  | hyperbolic-emitter-programs:p-tree-convention |  |
| hyperbolic-emitter-programs:f-part-5-docs-reference-ux-critics-are-agents | failed-check |  | hyperbolic-emitter-programs:p-own-agents |  |
| hyperbolic-emitter-programs:f-part-6-program-folders-channel-17-row-sum-mismatch | failed-check |  | hyperbolic-emitter-programs:p-count-consistency |  |
| hyperbolic-emitter-programs:f-part-6-program-folders-muladhara-row-sum-mismatch | failed-check |  | hyperbolic-emitter-programs:p-count-consistency |  |
| hyperbolic-platform:f-core-thesis-convergence-hard-to-explain-by-artefacts | failed-check | hyperbolic-platform:p-2 |  | hyperbolic-platform |
| hyperbolic-platform:f-core-thesis-convergence-is-claim-not-meta-analysis | failed-check |  | hyperbolic-platform:p-2 |  |
| hyperbolic-platform:f-guide-rest-applicants-not-named | failed-check |  | hyperbolic-platform:p-9 |  |
| hyperbolic-saccharomyces:f-p2-density-results-ch21-matches-prediction | failed-check |  | hyperbolic-saccharomyces:p-hypothesis-origin |  |
| hyperbolic-saccharomyces:f-p2-density-results-order-all-methods | failed-check | hyperbolic-saccharomyces:p-density-order |  | hyperbolic-saccharomyces |
| hyperbolic-saccharomyces:f-p4-archive-fieldlit-ch17-no-a-priori-prediction | failed-check |  | hyperbolic-saccharomyces:p-hypothesis-origin |  |
| hyperbolic-saccharomyces:f-p5-notes-pseudorep-study-pilot-not-blind | failed-check |  | hyperbolic-saccharomyces:p-order-reflects-channel |  |
| inspira-x:f-p2-product-data-pack-sole-provenance | failed-check | inspira-x:p-1 |  | inspira-x |
| inspira-x:f-p2-product-patents-not-granted | failed-check | inspira-x:p-4 |  | inspira-x |
| inspira-x:f-p3-ecosystem-guide-device-design-described | failed-check |  | inspira-x:p-9 |  |
| inspira-x:f-p4-overview-references-device-no-airflow-literature-not-applicable | failed-check | inspira-x:p-5 |  | inspira-x |
| inspira-x:f-p5-regulation-evidence-borge-guided-breathing-rct | failed-check |  | inspira-x:p-5 |  |
| qtdsa:f-guides-depends-on-external-references | failed-check |  | qtdsa:p-reference-system |  |
| qtdsa:f-guides-no-binary-files-in-history | failed-check | qtdsa:p-concept-stage |  | qtdsa |
| qtdsa:f-guides-purpose-no-hypothesis | failed-check |  | qtdsa:p-principle |  |
| qtdsa:f-guides-validation-by-identical-signal | failed-check | qtdsa:p-measurement-core |  | qtdsa |
| qtdsa:f-spec-channels-min8-target16-64 | failed-check | qtdsa:p-heterogeneous-array |  | qtdsa |
| qtdsa:f-spec-delay-comp-phase2 | failed-check |  | qtdsa:p-delay-compensation |  |
| qtdsa:f-spec-fpga-tdc-core | failed-check | qtdsa:p-measurement-core |  | qtdsa |
| qtdsa:f-spec-inconsistency-delay-sources-vs-terms | failed-check |  | qtdsa:p-delay-compensation |  |
| qtdsa:f-spec-inconsistency-resolution-wording | failed-check |  | qtdsa:p-measurement-core |  |
| qtdsa:f-spec-status-line-last-updated | failed-check |  | qtdsa:p-record-incomplete |  |
| research-hub:f-p1-dream-sync-nft-cell-seven-vs-eight | failed-check |  | research-hub:pr-internal-inconsistency |  |
| research-hub:f-p1-dream-sync-nft-citation-number-mismatch | failed-check |  | research-hub:pr-internal-inconsistency |  |
| uap-reverse-engineering:f-dubna-element115-refs-refs-base-counts | failed-check |  | uap-reverse-engineering:p-reference-base-quality |  |
| uap-reverse-engineering:f-dubna-element115-refs-refs-verdict-totals | failed-check |  | uap-reverse-engineering:p-reference-base-quality |  |
| uap-reverse-engineering:f-gershtein-osint-people-corporate-osint-element115-independent-repro-flag | failed-check |  | uap-reverse-engineering:p-method-layer-and-checks |  |
| uap-reverse-engineering:f-pursue-archive-r01-no-sensor-data-no-hardware | failed-check | uap-reverse-engineering:p-archives-record-not-validate |  | uap-reverse-engineering |
| uap-reverse-engineering:f-track1-experiment-ecp-divergent-details | failed-check |  | uap-reverse-engineering:p-ecp-matches-descriptive-detail |  |
| uap-reverse-engineering:f-track1-experiment-ecp-protocol-thresholds | failed-check |  | uap-reverse-engineering:p-no-validation-detail |  |
| uap-reverse-engineering:f-track1-experiment-ecp-radioactivity-not-detected | failed-check |  | uap-reverse-engineering:p-ecp-matches-descriptive-detail |  |
| uap-reverse-engineering:f-uap-publications-corpus-bruehl-bonferroni-critique-not-computed | failed-check |  | uap-reverse-engineering:p-literature-mixed |  |
| uap-reverse-engineering:f-uap-publications-corpus-limina-publisher-scu-vs-suaps | failed-check |  | uap-reverse-engineering:p-reference-base-quality |  |

Выводы, на которые опираются больше всего (топ 25):

| вывод | статус | критичные посылки | прочие посылки | тезисы под угрозой |
|---|---|---|---|---|
| asrp-drift:f-p3-readme-layers-capabilities-not-evidenced | stated | asrp-drift:p-nothing-shown | asrp-drift:p-capabilities-listed, asrp-drift:p-central-role | asrp-drift |
| research-hub:f-p3-forecasting-purpose-hypothetical-asrp-basis | stated | research-hub:pr-self-published | research-hub:pr-conceptual-not-deployed, research-hub:pr-programme-claims | research-hub |
| axionetic-art:f-science-no-data-no-ethics-no-prereg | stated |  | axionetic-art:p-3, axionetic-art:p-8 |  |
| banchenko-dream-research:f-p3-readme-guide-t2-cell-seven-vs-eight | stated |  | banchenko-dream-research:p-mechanism, banchenko-dream-research:p-track1-precondition |  |
| banchenko-dream-research:f-p3-readme-guide-t2-no-control-limit | stated | banchenko-dream-research:p-pilot-small-uncontrolled | banchenko-dream-research:p-content-change | banchenko-dream-research |
| banchenko-dream-research:f-p5-notes-a-m-dorokhov2021-verdict-citation-mismatch | stated |  | banchenko-dream-research:p-citations-overstated, banchenko-dream-research:p-mechanism |  |
| banchenko-dream-research:f-p5-notes-a-m-duane1965-verdict-misreported | stated |  | banchenko-dream-research:p-citations-overstated, banchenko-dream-research:p-mechanism |  |
| banchenko-dream-research:f-p5-notes-a-m-fogli2020-verdict-benchmark | failed-check |  | banchenko-dream-research:p-ai-matching, banchenko-dream-research:p-ai-precedent |  |
| banchenko-dream-research:f-p5-notes-a-m-montague2002-verdict-matches | stated |  | banchenko-dream-research:p-citations-overstated, banchenko-dream-research:p-mechanism |  |
| banchenko-dream-research:f-p6-notes-m-z-pepe2020-citation-journal-error | stated |  | banchenko-dream-research:p-citations-overstated, banchenko-dream-research:p-track3-model |  |
| banchenko-dream-research:f-p6-notes-m-z-pepe2020-verdict-matches | stated |  | banchenko-dream-research:p-citations-overstated, banchenko-dream-research:p-track3-model |  |
| banchenko-dream-research:f-p6-notes-m-z-voss2014-verdict-misreported | stated |  | banchenko-dream-research:p-citations-overstated, banchenko-dream-research:p-mechanism |  |
| banchenko-dream-research:f-p6-notes-m-z-wikstrom2022-verdict-matches | failed-check |  | banchenko-dream-research:p-citations-overstated, banchenko-dream-research:p-mechanism |  |
| global-forecasting-system:f-p1-hub-guide-tracks-paper1-doi-and-dates | failed-check |  | global-forecasting-system:p-no-replication, global-forecasting-system:p-publication-record |  |
| global-forecasting-system:f-p1-hub-guide-tracks-paper2-158-dreams-split | proven | global-forecasting-system:p-no-replication | global-forecasting-system:p-only-test-null | global-forecasting-system |
| global-forecasting-system:f-p1-hub-guide-tracks-paper2-beacons-of-time | proven | global-forecasting-system:p-no-replication | global-forecasting-system:p-only-test-null | global-forecasting-system |
| global-forecasting-system:f-p1-hub-guide-tracks-paper2-doi-and-dates | stated |  | global-forecasting-system:p-no-replication, global-forecasting-system:p-publication-record |  |
| global-forecasting-system:f-p1-hub-guide-tracks-paper2-fibonacci-intervals | proven | global-forecasting-system:p-no-replication | global-forecasting-system:p-only-test-null | global-forecasting-system |
| global-forecasting-system:f-p1-hub-guide-tracks-paper2-synchronous-dream-peaks | proven | global-forecasting-system:p-no-replication | global-forecasting-system:p-only-test-null | global-forecasting-system |
| global-forecasting-system:f-p2-literature-notes-and-bem-precognition-pa-cites-no-failed-replications | stated |  | global-forecasting-system:p-anticipation-literature, global-forecasting-system:p-no-replication |  |
| global-forecasting-system:f-p5-track4-analysis-external-five-dois-resolve | stated |  | global-forecasting-system:p-no-replication, global-forecasting-system:p-publication-record |  |
| global-forecasting-system:f-p6-track4-raw-design-adv1-verdict-claim1-partially-refuted | stated |  | global-forecasting-system:p-adversarial-narrowing, global-forecasting-system:p-engine-no-route |  |
| global-forecasting-system:f-p6-track4-raw-design-cs-no-server-access | stated |  | global-forecasting-system:p-engine-no-route, global-forecasting-system:p-survey-scope |  |
| global-forecasting-system:f-p6-track4-raw-design-e-homepage-claims-r2-111-and-39pct-lucid | stated |  | global-forecasting-system:p-no-accuracy, global-forecasting-system:p-only-test-null |  |
| hyperbolic-agricultural:f-channel17-series-article-biomass-kale-radish | stated |  | hyperbolic-agricultural:p-article, hyperbolic-agricultural:p-no-rct-data |  |

## 4. Пробелы — на это опираются несколько посылок, но не проверено

| вывод | формулировка | опор | смысловая проверка |
|---|---|---|---|
| banchenko-dream-research:f-p5-notes-a-m-fogli2020-verdict-benchmark | Заметка чтения фиксирует, что у модели сопоставления ASRP 2023 года нет опубликованного кода, проверочного набора и значения ошибки, в отличие от открытого оценщика Фогли и др. (2020), а DreamBank — готовый источник для базового уровня случайности, обещанного на странице. | 2 | fail |
| banchenko-dream-research:f-p6-notes-m-z-wikstrom2022-verdict-matches | Заметка хаба считает, что фраза статьи по треку 2 о Wikstrom 2022 соответствует аннотации, но синхронность относится к людям, выполняющим одну задачу в один момент, и ничего не говорит о снах или о людях, спящих в разных странах. | 2 | fail |
| global-forecasting-system:f-p1-hub-guide-tracks-paper1-doi-and-dates | Статья 1, архитектурный whitepaper GMS/GFS, имеет DOI 10.33140/JIBF.03.01.03 в Journal of Investment Banking and Finance (20 страниц, 7 авторов), подана 2024-12-11, принята 2025-01-13, опубликована 2025-01-23; её нельзя путать с DOI проекта OSF 10.17605/OSF.IO/P9KHU. | 2 | fail |

## 5. Карта силы доказательств

| уголок | E0 | E1 | E2 | E3 | E4 | всего | опровергнуто | отрицательных | ядро | не прошли проверку |
|---|---|---|---|---|---|---|---|---|---|---|
| asrp-drift | 109 | 39 |  |  |  | 148 |  | 37 | 24 | 10 |
| axionetic-art | 96 | 440 |  |  |  | 536 |  | 134 | 30 | 4 |
| banchenko-dream-research | 64 | 199 |  |  |  | 263 |  | 82 | 19 | 9 |
| global-forecasting-system | 26 | 676 |  |  |  | 702 | 1 | 213 | 71 | 5 |
| gms | 13 | 86 |  |  |  | 99 |  | 33 | 54 | 8 |
| hyperbolic-agricultural | 22 | 183 | 8 |  |  | 213 |  | 70 | 35 | 5 |
| hyperbolic-blood-plasma | 87 | 204 |  |  |  | 291 |  | 74 | 74 | 23 |
| hyperbolic-daat-crystal | 135 | 776 | 10 |  |  | 921 |  | 258 | 50 | 7 |
| hyperbolic-emitter-programs | 63 | 153 |  |  |  | 216 |  | 49 | 22 | 16 |
| hyperbolic-platform | 40 | 79 |  |  |  | 119 |  | 35 | 9 | 3 |
| hyperbolic-saccharomyces | 61 | 167 | 4 |  |  | 232 |  | 59 | 44 | 6 |
| inspira-x | 46 | 161 |  |  |  | 207 |  | 77 | 22 | 6 |
| qtdsa | 17 | 32 |  |  |  | 49 |  | 24 | 20 | 10 |
| research-hub | 179 | 165 |  |  |  | 344 |  | 42 | 57 | 4 |
| uap-reverse-engineering | 216 | 312 | 6 |  |  | 534 |  | 171 | 23 | 12 |

## 6. Слабые критичные опоры — тезис держится на E0–E1

| уголок | посылка | вывод | уровень | формулировка |
|---|---|---|---|---|
| asrp-drift | p-borrows-three-methods | asrp-drift:f-p1-master-cards-layer1-grivtsova-alpha | E0 | Слой 1 (захват сигнала) drift использует EEG-мониторинг и анализ альфа-ритма по немедикаментозному методу коррекции стресса Grivtsova; сама статья Grivtsova сообщает данные, позволяющие предположить, что восстановление альфа-ритма нейротренингом имеет высокий потенциал для коррекции стресса. |
| asrp-drift | p-borrows-three-methods | asrp-drift:f-p1-master-cards-layer2-dream-sync-method | E0 | Слой 2 (синхронизация снов) drift заимствует метод мнемонической синхронизации снов Banchenko и AI-модель Arcanum12th; первичный материал - статья Banchenko о снах (DOI 10.33140/iimj.02.01.06). |
| asrp-drift | p-borrows-three-methods | asrp-drift:f-p1-master-cards-layers-not-independent-corpus | E0 | Ни один из трёх слоёв drift не является независимым корпусом этого исследования: каждый заимствует метод, первичный материал которого находится в соседнем репозитории. |
| asrp-drift | p-borrows-three-methods | asrp-drift:f-p4-spec-catalog-ai-prediction-layer-kapustin | E0 | По SPEC.md слой AI Prediction - это алгоритм маркеров Капустина / Arcanum12th, общий аналитический слой (исследование снов Banchenko и GFS). |
| asrp-drift | p-central-role | asrp-drift:f-p1-master-cards-identity-core-platform | E0 | Страница продукта ASRP.drift называет drift «центральной нейроинтеграционной платформой экосистемы ASRP». |
| asrp-drift | p-central-role | asrp-drift:f-p1-master-cards-identity-eeg-ai-purpose | E0 | Исследование описывает ASRP.drift как EEG-нейрофидбек в связке с AI-аналитикой для управления стрессом, когнитивного улучшения и мульти-человеческой нейросинхронизации. |
| asrp-drift | p-feeds-five-subsystems | asrp-drift:f-p1-master-cards-hub-feeds-five-subsystems | E0 | Исследование утверждает, что drift - организующий слой, питающий пять подсистем и заимствующий три метода у соседей. |
| asrp-drift | p-feeds-five-subsystems | asrp-drift:f-p2-ecosystem-relations-drift-claims-feeds-gfs | E0 | README drift заявляет, что drift питает пять подсистем, включая GFS. |
| asrp-drift | p-feeds-five-subsystems | asrp-drift:f-p2-ecosystem-relations-inspira-x-module-of | E0 | Исследование сообщает, что собственные файлы drift последовательно утверждают, что Inspira-X — респираторный модуль ASRP.drift. |
| asrp-drift | p-nothing-shown | asrp-drift:f-p1-master-cards-drift-bci-integration-no-evidence-in-corpus | E0 | Карточки исследования для двух первичных документов drift не содержат данных о BCI-интеграции: у карточки обзора BCI нет резюме содержания, а формула патента не прочитана; поэтому «подготовка к BCI-интеграции» опирается только на страницу продукта. |
| asrp-drift | p-nothing-shown | asrp-drift:f-p1-master-cards-hardware-eeg-models-unpublished | E0 | Конкретные модели EEG-оборудования drift не опубликованы (статус TO VERIFY). |
| asrp-drift | p-nothing-shown | asrp-drift:f-p1-master-cards-software-status-api-roadmap-unpublished | E0 | Статус, API, дорожная карта, код и демо drift не опубликованы, как у GMS и Inspira-X и в отличие от GFS. |
| asrp-drift | p-nothing-shown | asrp-drift:f-p3-readme-layers-capabilities-not-evidenced | E0 | Заявленные возможности продукта (снижение стресса в реальном времени без фармакологии, мульти-человеческая нейро-координация, распознавание паттернов сновидений с корреляцией событий, подготовка к BCI-интеграции) взяты со страницы продукта и не подтверждены в этом репозитории. |
| asrp-drift | p-nothing-shown | asrp-drift:f-p3-readme-layers-repo-no-data-no-code | E0 | Репозиторий не содержит экспериментов, измерений, данных и кода платформы; только структуру, проверенный набор связей, граф и два первичных документа. |
| asrp-drift | p-two-primary-documents | asrp-drift:f-p1-master-cards-corpus-two-primary-documents | E0 | Исследование заявляет, что его собственный корпус намеренно узок: два первичных документа - патент и один крупный технический обзор. |
| asrp-drift | p-two-primary-documents | asrp-drift:f-p1-master-cards-patent-application-number | E0 | Заявка на патент drift записана как KZ 413554, «Нейроинтеграция ASRP.drift (платформа продвинутой синхро-резонансной глубокой синхронизации)», предмет - глубокая резонансная синхронизация. |
| axionetic-art | p-6 | axionetic-art:f-platform-viewer-no-transfer-claims | E1 | Протокол зрителя не допускает утверждений о передаче или воспроизведении состояния сознания и диагнозов. |
| axionetic-art | p-6 | axionetic-art:f-science-interpretation-boundary-association-only | E0 | Исследование заявляет, что даже воспроизведённая ассоциация подтверждает лишь узкую связь в изученной популяции и протоколе и не устанавливает причинность, передачу или хранение сознания, универсальный ответ, художественную ценность или рыночную стоимость. |
| axionetic-art | p-6 | axionetic-art:f-science-similarity-not-reproduction | E0 | Исследование заявляет, что сходство ответов не является свидетельством воспроизведения состояния сознания; проверяемая гипотеза касается только соответствия измеримых параметров. |
| banchenko-dream-research | p-ai-matching | banchenko-dream-research:f-p1-dream-sync-model-detects-objects | E0 | Статья 2024 года о синхронизации сообщает, что вычислительная модель, созданная для исследования (проверка алгоритмом Капустина и вручную), показала высокую эффективность в поиске и подсчёте физических объектов во снах, а оценку эмоций и действий пока лучше выполняют люди. |
| banchenko-dream-research | p-content-change | banchenko-dream-research:f-p1-dream-sync-conclusion-sync-affects-dream-content | E1 | В статье делается вывод, что синхронизация в бодрствовании влияет на содержание снов и что мемы и тег-мемы, сформированные при синхронизации, проявились в снах. |
| banchenko-dream-research | p-content-change | banchenko-dream-research:f-p1-dream-sync-result-dream-count | E1 | Общее число записанных снов выросло со 164 в периоде 1 до 202 в периоде 2; в статье это указано как рост на 23%. |
| banchenko-dream-research | p-content-change | banchenko-dream-research:f-p1-dream-sync-result-group-dreams | E1 | Сны с участием группы целиком или отдельных её членов выросли с 21 (из них 20 осознанных) в периоде 1 до 55 (10 осознанных) в периоде 2; в статье это описано как рост в 2,5 раза. |
| banchenko-dream-research | p-lucid-not-raised | banchenko-dream-research:f-p1-dream-sync-result-group-dreams-lucid-drop | E1 | Среди снов с участием группы осознанных стало меньше: с 20 из 21 в периоде 1 до 10 из 55 в периоде 2. |
| banchenko-dream-research | p-lucid-not-raised | banchenko-dream-research:f-p1-dream-sync-result-ld-count | E1 | Число осознанных снов снизилось с 62 в периоде 1 до 48 в периоде 2. |
| banchenko-dream-research | p-lucid-not-raised | banchenko-dream-research:f-p1-dream-sync-result-ld-not-increased | E1 | В статье сообщается, что число осознанных снов после синхронизации не выросло, и делается вывод, что синхронизация не увеличивает число осознанных снов. |
| banchenko-dream-research | p-pilot-small-uncontrolled | banchenko-dream-research:f-p1-dream-sync-limitation-subjects | E1 | В статье указано ограничение исследования из-за числа участников. |
| banchenko-dream-research | p-pilot-small-uncontrolled | banchenko-dream-research:f-p1-dream-sync-participants | E1 | Статья 2024 года о синхронизации описывает исследовательскую группу из 8 человек: 2 мужчины и 6 женщин в возрасте 22-56 лет, живущих в России, Германии, Швейцарии, Мексике, Великобритании и на Кипре. |
| banchenko-dream-research | p-pilot-small-uncontrolled | banchenko-dream-research:f-p3-readme-guide-t2-causal-not-shown | E0 | Что синхронизация в бодрствовании вызвала изменение содержания сновидений, не показано: нет контрольной группы, и статья допускает, что это объясняют дневник и тренировка припоминания. |
| banchenko-dream-research | p-pilot-small-uncontrolled | banchenko-dream-research:f-p3-readme-guide-t2-no-control-limit | E1 | В пилоте трека 2 нет контрольной группы, поэтому часть изменения содержания сновидений может объясняться самим ведением дневника; статья указывает ограничение малой выборки. |
| global-forecasting-system | p-engine-no-route | global-forecasting-system:f-p1-hub-guide-tracks-gfs-engine-real-four-stage-core | E1 | У GFS есть реальный движок прогнозирования (gfs-model, около 407 коммитов) с четырёхстадийным ядром: извлечение событий, классификация сфер, отображение в таксономии, верификация по новостям, плюс необязательные стадии. |
| global-forecasting-system | p-engine-no-route | global-forecasting-system:f-p1-hub-guide-tracks-no-route-that-runs-an-analysis | E1 | На 2026-08-11 работающий API продуктового домена GFS сообщает о 33 операциях и ни об одном маршруте analyze, forecast или predict. |
| global-forecasting-system | p-engine-no-route | global-forecasting-system:f-p5-track4-analysis-gfs-api-live-33-operations-no-analyze | E1 | Аудит Трека 4 сообщает, что работающий процесс gfs-api-nest сам заявляет 24 пути и 33 операции в /api/docs-json, и ни одна из них не является маршрутом analyze, forecast или predict. |
| global-forecasting-system | p-engine-no-route | global-forecasting-system:f-p5-track4-analysis-gfs-api-model-client-health-only | E1 | Аудит Трека 4 сообщает, что GfsModelClientImpl в gfs-api точно соответствует контракту модели, но подключён только к проверке health. |
| global-forecasting-system | p-engine-no-route | global-forecasting-system:f-p5-track4-analysis-gfs-api-path-410-gone | E1 | Аудит Трека 4 сообщает, что /gfs-api, /gfs-api/analyze, /gfs-api/docs, /gfs-api/predictions и /gfs-api/betting на живом хосте возвращают 410 Gone. |
| global-forecasting-system | p-engine-no-route | global-forecasting-system:f-p5-track4-analysis-gfs-api-unbuilt-specs | E1 | Аудит Трека 4 сообщает, что gfs-api реализует users, api-keys, organizations, plans, subscriptions, auth и health, тогда как для спецификаций forecast-requests и published-forecasts кода нет. |
| global-forecasting-system | p-engine-no-route | global-forecasting-system:f-p5-track4-analysis-live-analyze-paths-404-not-401 | E1 | Аудит Трека 4 сообщает, что каждый проверенный путь analyze на globalforecastingsystem.store отвечает 404, а не 401 или 403, то есть закрытого маршрута analyze тоже нет. |
| global-forecasting-system | p-engine-no-route | global-forecasting-system:f-p6-track4-raw-design-adv1-live-openapi-33-operations | E1 | Проход ADV1 сообщает, что живой документ OpenAPI production-API на NestJS (/api/docs-json, 2026-08-11) содержит 24 пути и 33 операции - все административные, пользовательские, тарифные, подписочные, организационные или относящиеся к API-ключам. |
| global-forecasting-system | p-engine-no-route | global-forecasting-system:f-p6-track4-raw-design-adv1-no-analyze-route-on-store-domain | E1 | Проход ADV1 сообщает, что 2026-08-11 globalforecastingsystem.store не открывает ни одного маршрута, способного выполнить анализ, прогноз или предсказание GFS: в живом документе OpenAPI их нет, а все проверенные пути вернули 404, а не 401 или 403. |
| global-forecasting-system | p-engine-no-route | global-forecasting-system:f-p6-track4-raw-design-b-no-live-public-endpoint-can-run-analysis | E1 | Заметка Track 4 по потребителям делает вывод, что на 2026-08-11 нигде нет живого публичного эндпоинта, способного выполнить анализ текста или сна GFS: старый путь закрыт ответом 410, а новый API занимается только биллингом и организациями. |
| global-forecasting-system | p-mechanisms-speculative | global-forecasting-system:f-p1-hub-guide-tracks-no-code-implements-or-tests-mechanism-hypotheses | E1 | Ничто в коде GFS не реализует, не упоминает и не проверяет предложенные механизмы (четыре гипотезы статьи 2 и довод whitepaper про квантовый интеллект); инженерная документация GFS нигде не объясняет, почему нарративы снов несут прогнозный сигнал. |
| global-forecasting-system | p-mechanisms-speculative | global-forecasting-system:f-p1-hub-guide-tracks-paper2-four-mechanism-hypotheses-speculative | E0 | Статья 2 предлагает четыре гипотезы механизма прогнозного сигнала из снов (Земля как суперорганизм, мозг как антенна H-поля, теория симуляции, 11+1-мерность сознания); исследование относит все четыре к спекулятивным предложениям, ни одна не подтверждена независимо. |
| global-forecasting-system | p-mechanisms-speculative | global-forecasting-system:f-p5-track4-analysis-to-h-field-whitepaper-not-found-in-gfs-model | E1 | Теория работы GFS сообщает, что утверждение «теория H-поля Павлова/Кокарева живёт в whitepaper GFS» не найдено нигде в дереве документации gfs-model и существует лишь как межисследовательская ссылка из исследования Hyperbolic Field. |
| global-forecasting-system | p-mechanisms-speculative | global-forecasting-system:f-p5-track4-analysis-to-mechanism-not-implemented-or-tested | E1 | Теория работы GFS сообщает, что механизм из whitepaper не делает предпосылку фальсифицируемой, проверенной или связанной с конвейером: в gfs-model нет ни одной ссылки на квантовый интеллект, обмен сигналами по ЭМ-полям или нелокальность, и ни один путь кода их не реализует и не тестирует. |
| global-forecasting-system | p-mechanisms-speculative | global-forecasting-system:f-p5-track4-analysis-to-no-stated-mechanism-in-gfs-model-docs | E1 | Теория работы GFS сообщает, что исчерпывающий grep по дереву документации gfs-model по словам hypothesis, mechanism, precognition, collective unconscious и telepathy не нашёл ни одного случая, обосновывающего, почему нарратив сна несёт предсказательный сигнал о реальном событии, поэтому основная предпосылка в документации продукта принята как допущение, а не обоснована. |
| global-forecasting-system | p-no-accuracy | global-forecasting-system:f-p1-hub-guide-tracks-accuracy-aggregation-formula-not-specified | E1 | Ни один источник не определяет, как отдельные вердикты по прогнозам агрегируются в оценку человека; формулы агрегации, горизонта окончательной оценки прогноза и калибровки нет нигде. |
| global-forecasting-system | p-no-accuracy | global-forecasting-system:f-p1-hub-guide-tracks-no-aggregate-accuracy | E1 | Ни в одном файле репозитория Global Forecasting System Study не приведена агрегированная точность прогнозов. |
| global-forecasting-system | p-no-accuracy | global-forecasting-system:f-p5-track4-analysis-gt-accuracy-scoring-never-specified | E1 | Теория работы GMS сообщает, что ни один прочитанный источник не определяет функцию оценки точности прогноза в петле «точность — кредит» (ни оценки Брайера, ни доли попаданий, ни метрики калибровки), ни горизонт оценки, ни того, кто признаёт прогноз исполнившимся, ни проценты выплат. |
| global-forecasting-system | p-no-accuracy | global-forecasting-system:f-p6-track4-raw-design-adv3-no-balance-to-forecast-accuracy-link | E1 | Проход ADV3 сообщает, что dreamForecast в asrp.tech-api сохраняет результат прогноза, не затрагивая баланс пользователя, и нигде в asrp.tech-api не найдено связи между балансом и точностью прогноза. |
| global-forecasting-system | p-no-accuracy | global-forecasting-system:f-p6-track4-raw-design-c-kapusta-league-ranks-by-balance-not-accuracy | E1 | Заметка Track 4 по GMS сообщает, что единственный найденный в коде рейтинг - таблица лидеров в Telegram по балансу «Капусты», которая отражает число постов о снах, а не точность прогнозов. |
| global-forecasting-system | p-no-accuracy | global-forecasting-system:f-p6-track4-raw-design-dec-calibration-tracker-never-fed | E1 | Документ решений утверждает, что трекер калибровки не получает данных, потому что DecisionEngine вызывает record_prediction, а метод называется record, и ошибка попадает лишь в предупреждение уровня debug. |
| global-forecasting-system | p-no-accuracy | global-forecasting-system:f-p6-track4-raw-design-dec-no-stated-probability-to-score | E1 | Документ решений утверждает, что GFS выдаёт категориальный вердикт со счётчиками свидетельств без заявленной вероятности, поэтому Брайеру и ECE нечего оценивать, пока не выбран источник вероятности. |
| global-forecasting-system | p-no-accuracy | global-forecasting-system:f-p6-track4-raw-design-g-techstars-deck-13-forecasts-no-aggregate-accuracy | E1 | Заметка Track 4 по канону памяти сообщает, что в презентации Techstars Founder Catalyst 2026 указаны 13 опубликованных прогнозов на asrp.tech со статусами (реализован, частично, открыт, не подтверждён) и не заявлена агрегированная точность. |
| global-forecasting-system | p-no-replication | global-forecasting-system:f-p1-hub-guide-tracks-paper-claims-not-independently-replicated | E1 | Исследование заявляет, что эмпирические утверждения статьи 2 (интервалы Фибоначчи, Beacons of Time, синхронные пики снов, 158 проанализированных снов) опубликованы, но не реплицированы независимо. |
| global-forecasting-system | p-no-replication | global-forecasting-system:f-p1-hub-guide-tracks-paper2-158-dreams-split | E1 | Статья 2 сообщает анализ 158 снов с разбивкой 86 настоящее, 34 недавнее прошлое и 16 ближайшее будущее; три указанные части дают 136, а не 158. |
| global-forecasting-system | p-no-replication | global-forecasting-system:f-p1-hub-guide-tracks-paper2-beacons-of-time | E1 | Статья 2 сообщает, что люди воспринимают исторические эпохи на дискретных дистанциях примерно 30, 70-80 (Вторая мировая) и 100 лет ('Beacons of Time'). |
| global-forecasting-system | p-no-replication | global-forecasting-system:f-p1-hub-guide-tracks-paper2-fibonacci-intervals | E1 | Статья 2 сообщает, что интервалы между сном и событием группируются около чисел Фибоначчи (1, 3, 7, 21 и 35 дней). |
| global-forecasting-system | p-no-replication | global-forecasting-system:f-p1-hub-guide-tracks-paper2-synchronous-dream-peaks | E1 | Статья 2 сообщает, что пики активности снов у разных людей совпадают по календарным датам (2018-2020), и предполагает внешний 'сигнал' как объяснение. |
| global-forecasting-system | p-only-test-null | global-forecasting-system:f-p1-hub-guide-tracks-paper2-all-p-nonsignificant | E1 | В обеих регрессионных таблицах статьи 2 все p-значения незначимы, а все 95-процентные доверительные интервалы включают ноль (по source note исследования). |
| global-forecasting-system | p-only-test-null | global-forecasting-system:f-p1-hub-guide-tracks-paper2-states-demonstrated-despite-null | E1 | Статья 2 тем не менее утверждает, что корреляция сон-событие 'была продемонстрирована', хотя её собственные таблицы не показывают значимого предиктора. |
| global-forecasting-system | p-only-test-null | global-forecasting-system:f-p1-hub-guide-tracks-paper2-ten-row-regression | E1 | Статья 2 (Japan Journal of Research, 2024) сообщает регрессию на десяти строках с R-квадрат = 0,111; исследование фиксирует её как единственный документ корпуса с эмпирической проверкой посылки. |
| global-forecasting-system | p-only-test-null | global-forecasting-system:f-p6-track4-raw-design-sn-conclusion-not-supported-by-own-tables | E1 | Заметка Track 4 об источнике заключает, что главный вывод статьи 2024 года (корреляции доказаны) не поддержан её собственными таблицами, так как все коэффициенты незначимы, а статья интерпретирует лишь знаки коэффициентов, неотличимых от нуля. |
| global-forecasting-system | p-only-test-null | global-forecasting-system:f-p6-track4-raw-design-sn-no-predictor-significant-ci-spans-zero | E1 | Заметка Track 4 об источнике сообщает, что в таблицах 2 и 3 статьи 2024 года все p-значения незначимы (от 0,097 до 0,928), все 95 % доверительные интервалы накрывают ноль, у трёх предикторов нет статистики теста, и ни один коэффициент не получает звезды значимости. |
| global-forecasting-system | p-only-test-null | global-forecasting-system:f-p6-track4-raw-design-sn-only-document-with-empirical-test | E1 | Заметка Track 4 об источнике сообщает, что статья 2024 года в Japan Journal of Research (asrp2024forecasting) - единственный документ корпуса с эмпирической проверкой предпосылки и место, где GFS впервые проектируется как модуль. |
| global-forecasting-system | p-only-test-null | global-forecasting-system:f-p6-track4-raw-design-sn-paper-cited-as-evidence-contradicted-by-own-tables | E1 | Заметка Track 4 об источнике сообщает, что статья 2024 года опубликована после рецензирования, цитируется материалами самой экосистемы как доказательство, а её главный вывод противоречит её собственным таблицам, поэтому каждый, кто проводит due diligence, её откроет. |
| global-forecasting-system | p-only-test-null | global-forecasting-system:f-p6-track4-raw-design-sn-paper-concludes-correlation-demonstrated | E1 | Заметка Track 4 об источнике сообщает, что в Discussion статьи 2024 года сказано, что наличие корреляций между снами и поведением сложных систем, таких как фондовые рынки, «has been demonstrated». |
| global-forecasting-system | p-only-test-null | global-forecasting-system:f-p6-track4-raw-design-sn-regression-dataset-ten-rows | E1 | Заметка Track 4 об источнике сообщает, что набор данных регрессии в статье 2024 года (табл. 1) состоит из десяти строк с датами с 21.12.2022 по 14.08.2023, а графики остатков показывают Obs 1 - Obs 10, то есть N = 10. |
| global-forecasting-system | p-only-test-null | global-forecasting-system:f-p6-track4-raw-design-sn-reported-r2-0111-on-n10 | E1 | Заметка Track 4 об источнике сообщает, что заявленное качество подгонки в статье 2024 года - R-квадрат 0,111 при N = 10. |
| gms | p-1-not-built | gms:f-p1-whitepaper-gms-code-api-not-published | E1 | Исследование сообщает, что код и API GMS не опубликованы, в отличие от родственного GFS с версионированным живым API; GMS выглядит как экосистемный и рыночный слой, а не отдельный технический продукт. |
| gms | p-1-not-built | gms:f-p2-ecosystem-exchange-no-api-pricing | E1 | Исследование утверждает, что для ASRP.exchange не опубликованы ни API, ни код, а на странице продукта ASRP.exchange нет данных о ценах и roadmap. |
| gms | p-1-not-built | gms:f-p2-ecosystem-gms-status-code-unpublished | E1 | Исследование утверждает, что GMS активна (2023–2026), код и демо не опубликованы, roadmap не раскрыт, а отдельной статьи только про GMS нет. |
| gms | p-1-not-built | gms:f-p3-front-guide-en-marketplace-not-deployed | E1 | Исследование заявляет, что рынок GMS и ASRP.exchange - концептуальные предложения, а не развёрнутые продукты. |
| gms | p-1-not-built | gms:f-p3-front-guide-en-no-code-or-api | E1 | Исследование указывает, что в репозитории исследования GMS нет ни кода, ни API для GMS; файлы по базовому тегу оно описывает как только Markdown, Mermaid, YAML и PNG. |
| gms | p-1-not-built | gms:f-p3-front-guide-en-no-dataset-or-measurement | E1 | Исследование указывает, что в репозитории исследования GMS нет ни набора данных, ни измерений. |
| gms | p-2-substrate-layer | gms:f-p1-whitepaper-gms-substrate-gfs-analytics | E1 | Исследование фиксирует по графу памяти, что GMS является субстратом и рынком, а GFS аналитикой поверх него, и что у GMS нет исходящей связи «публикует прогнозы». |
| gms | p-2-substrate-layer | gms:f-p1-whitepaper-product-page-gms-active-children | E1 | Исследование сообщает, что живая страница продукта GMS описывает GMS как экосистему, объединяющую GFS, Arcanum12th, ASRP.science, ASRP.dance, ASRP.art и ASRP.Exchange, со статусом Active (2023-2026). |
| gms | p-2-substrate-layer | gms:f-p2-ecosystem-asrp-art-data-in | E1 | Исследование утверждает, что ASRP.art объективирует SPR-сертифицированные состояния как Mental Objects в GMS и сертифицирует арт-объекты из изменённых состояний до входа в GMS или на биржу. |
| gms | p-2-substrate-layer | gms:f-p2-ecosystem-ecosystem-map-umbrella | E1 | Исследование цитирует внутреннюю карту экосистемы ASRP, где GMS описана как зонтичная экосистема, связывающая GFS, Arcanum12th, ASRP.Exchange, ASRP.art и Kapusta.money в единый слой экономики сознания. |
| gms | p-2-substrate-layer | gms:f-p2-ecosystem-exchange-product-face | E1 | Исследование утверждает, что ASRP.exchange — биржа состояний сознания, являющаяся продуктовым лицом GMS. |
| gms | p-2-substrate-layer | gms:f-p2-ecosystem-gms-meta-cluster | E1 | Исследование утверждает, что GMS — мета-кластер ASRP, объединяющий научные, образовательные и творческие проекты через токенизацию состояний сознания («Mental Objects»). |
| gms | p-2-substrate-layer | gms:f-p2-ecosystem-gms-page-quote | E1 | Исследование цитирует живую страницу продукта, где GMS описана как «комплексная экосистема, объединяющая передовые научные, образовательные и технологические проекты». |
| gms | p-2-substrate-layer | gms:f-p2-ecosystem-gms-substrate-gfs-forecast | E1 | Исследование утверждает, что GMS — слой-субстрат и рынок (токенизированные состояния, биржа, реестр владения), а GFS — прогнозная надстройка над ним. |
| gms | p-3-whitepaper-mechanism | gms:f-p1-whitepaper-fig4-gms-mints-identifier | E1 | Исследование цитирует шаг III Рисунка 4 whitepaper как пост-обработку, включающую категоризацию и генерацию уникального идентификатора, и выводит из этого, что идентичность объекта создаётся внутри GMS при приёме, до любого решения о правах. |
| gms | p-3-whitepaper-mechanism | gms:f-p1-whitepaper-fig4-order-token-rights-ownership | E1 | Whitepaper сообщает порядок: генерация токена (VI), затем назначение типа прав (VII), затем учёт владения (VIII); «продать или хранить» является развилкой в середине потока. |
| gms | p-3-whitepaper-mechanism | gms:f-p1-whitepaper-fig4-sale-vs-licence-token | E1 | Whitepaper сообщает о двух вариантах продажи, полные права или лицензия на использование, и о том, что каждый вариант порождает свой токен (Рисунок 4, шаги V-VI). |
| gms | p-3-whitepaper-mechanism | gms:f-p1-whitepaper-fig4-system-assigns-to-creator | E1 | Исследование сообщает, что Рисунок 4 whitepaper указывает акторов на шагах прав (пользователь решает продать и выбирает тип прав; выбранный тип прав назначается создателю и учитывается в его аккаунте), и отзывает прежнее утверждение, что у шага «назначить права» нет актора; при этом цитируемый им текст шага VII сам не называет, кто назначает. |
| gms | p-3-whitepaper-mechanism | gms:f-p1-whitepaper-fig4-user-decides-sell-or-store | E1 | Whitepaper сообщает, что после пост-обработки пользователь сам решает, хранить ментальную структуру в базе или продать её (Рисунок 4, шаг IV). |
| gms | p-3-whitepaper-mechanism | gms:f-p1-whitepaper-fig5-buyer-flow-sequence | E1 | Whitepaper сообщает поток покупателя: покупатель отправляет запрос в ASRP.exchange, биржа запрашивает GMS, GMS фильтрует и отбирает подходящие структуры, биржа запускает передачу, права записываются в аккаунт покупателя. |
| gms | p-3-whitepaper-mechanism | gms:f-p1-whitepaper-fig5-buyer-receives-account-entry | E1 | Исследование сообщает, что Рисунок 5 whitepaper заканчивается передачей прав или лицензий и их записью в аккаунте покупателя, а в тексте нет заявления о том, что покупатель может делать с объектом. |
| gms | p-3-whitepaper-mechanism | gms:f-p1-whitepaper-fig5-exchange-initiates-transfer | E1 | По прочтению исследования, Рисунок 5 whitepaper показывает, что после отбора подходящих структур в GMS ASRP.exchange инициирует передачу прав или лицензий от создателя (или владельца) к покупателю. |
| gms | p-3-whitepaper-mechanism | gms:f-p1-whitepaper-fig5-exchange-own-database | E1 | Исследование читает Рисунок 5 whitepaper так, что на нём два разных хранилища — база ASRP.exchange, куда сначала попадает запрос покупателя, и база GMS, к которой ASRP.exchange обращается за фильтрацией, — и заключает, что биржа держит собственное состояние. |
| gms | p-4-single-shared-source | gms:f-p1-whitepaper-card-authors-asrp-founders | E1 | Исследование фиксирует семь авторов whitepaper, среди них Banchenko и Kapustin, основатели ASRP; whitepaper поэтому является источником, связанным с ASRP, с пересечением авторов с этим исследованием. |
| gms | p-4-single-shared-source | gms:f-p1-whitepaper-whitepaper-covers-both-gms-and-gfs | E1 | Исследование сообщает, что whitepaper описывает GMS и GFS совместно, и отмечает, что отдельной научной статьи только про GMS не нашло. |
| gms | p-4-single-shared-source | gms:f-p2-ecosystem-gms-gfs-one-whitepaper | E1 | Исследование утверждает, что GMS и GFS описаны в одной и той же статье-whitepaper (DOI 10.33140/JIBF.03.01.03) и имеют одного патентодержателя — ASRP ТОО ПНИР. |
| gms | p-4-single-shared-source | gms:f-p2-ecosystem-whitepaper-seven-authors | E1 | Исследование утверждает, что у whitepaper семь авторов (Banchenko, Kapustin, Bilovodenko, Ovseannicova, Savelev, Sepehri, Grivtsova), а не шесть. |
| gms | p-4-single-shared-source | gms:f-p3-front-guide-en-gms-and-gfs-share-one-whitepaper | E1 | Исследование утверждает, что GMS и GFS описаны в одном и том же whitepaper (общий источник, общая команда); GMS - слой-субстрат и рынок, GFS - слой прогнозов над ним. |
| gms | p-4-single-shared-source | gms:f-p3-front-guide-en-no-gms-only-publication | E1 | Исследование не знает публикации только про GMS; GMS опирается на whitepaper, общий с GFS. |
| gms | p-4-single-shared-source | gms:f-p3-front-guide-en-whitepaper-publication-card | E1 | Исследование фиксирует общий whitepaper как опубликованный в Journal of Investment Banking & Finance, 20 страниц, подан 2024-12-11, принят 2025-01-13, опубликован 2025-01-23, DOI 10.33140/JIBF.03.01.03, семь авторов. |
| gms | p-5-claimed-vs-proven | gms:f-p2-ecosystem-asrp-art-patent-number-mismatch | E1 | Исследование сообщает, что внешний медиа-документ указывает патент № 327274 от 18.11.2024 для, предположительно, заявки ASRP.art, и что ни один просмотренный им источник не связывает этот номер с идентификатором ASRP.art KZ 2025/0592.1 + PCT 412362. |
| gms | p-5-claimed-vs-proven | gms:f-p2-ecosystem-gfs-patent-not-gms | E1 | Исследование утверждает, что не показано, покрывает ли патент GFS (KZ 2025/1096.1) рыночный субстрат GMS, от которого зависит GFS: у GMS нет собственного подтверждённого номера Kazpatent. |
| gms | p-5-claimed-vs-proven | gms:f-p2-ecosystem-gms-no-patent-number | E1 | Исследование утверждает, что номер заявки Kazpatent для GMS не подтверждён во внутреннем реестре идентификаторов ASRP и ни один номер в репозитории не утверждается. |
| gms | p-5-claimed-vs-proven | gms:f-p2-ecosystem-kapusta-on-qrl-unsupported | E1 | Исследование утверждает, что тезис «Kapusta работает на QRL» не подкреплён: ни один просмотренный им источник не говорит, что Kapusta.money работает на блокчейне Quantum Resistant Ledger; QRL и «Kapusta» лишь соседствуют в одном семействе whitepaper. |
| gms | p-5-claimed-vs-proven | gms:f-p3-front-guide-en-application-not-granted-patent | E1 | Исследование подчёркивает: заявка на патент - это не выданный патент; отдельных заявителей оно не называет. |
| gms | p-5-claimed-vs-proven | gms:f-p3-front-guide-en-kapusta-rating-substrate-claim-unproven | E1 | Утверждение, что Kapusta.money - субстрат рейтинговой системы, лишь заявлено: его источник - карта экосистемы, которой нет в этом репозитории. |
| gms | p-5-claimed-vs-proven | gms:f-p3-front-guide-en-market-figures-conceptual | E1 | Исследование считает цифры рыночной капитализации и выручки, связанные с рынком GMS и ASRP.exchange, концептуальными предложениями основателей, а не реализованной выручкой. |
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
| hyperbolic-daat-crystal | p-3-centre-feeding-is-autonomic-shift | hyperbolic-daat-crystal:f-p2-design-protocols-primary-endpoint-choice-lnrmssd | E1 | Исследование заявляет: ln RMSSD выбран первичной точкой, так как вагусный контроль сердца — самый прямой физиологический показатель модели сердечного сплетения, он слабо поддаётся произвольному влиянию, имеет стандарты (Task Force 1996) и хорошую надёжность при усреднении по дням. |
| hyperbolic-daat-crystal | p-3-centre-feeding-is-autonomic-shift | hyperbolic-daat-crystal:f-p2-design-protocols-rmssd-reflects-vagal-tone | E1 | Laborde и соавт. (2017) сообщают, что RMSSD отражает вагусный тонус и тесно коррелирует с высокочастотной (HF) ВСР; Shaffer и Ginsberg (2017) сообщают, что RMSSD — основной временной показатель для оценки вагусно опосредованных изменений ВСР. |
| hyperbolic-daat-crystal | p-3-centre-feeding-is-autonomic-shift | hyperbolic-daat-crystal:f-p6-meridians-notes-qa-shaffer2014-little-brain | E1 | Shaffer, McCraty и Zerr 2014 обзорно описывают внутреннюю нервную систему сердца и утверждают, что её сеть достаточно обширна, чтобы считаться собственным «маленьким мозгом» сердца, с афферентными путями в мозг. |
| hyperbolic-emitter-programs | p-emitter-intent | hyperbolic-emitter-programs:f-part-1-overview-ip-programs-intended-for-emitters | E1 | Исследование заявляет, что программы описаны как предназначенные для гиперболических полевых излучателей, названных в заявке на патент KZ 2025/1095.1. |
| hyperbolic-emitter-programs | p-emitter-intent | hyperbolic-emitter-programs:f-part-5-docs-reference-playback-signal-chain | E0 | Руководство по воспроизведению задаёт цепочку сигнала: файл программы (.mp3/.m4a) → устройство воспроизведения → гиперболический полевой излучатель (KZ 2025/1095.1) → модулированное поле → оператор. |
| hyperbolic-emitter-programs | p-inventory | hyperbolic-emitter-programs:f-part-1-overview-ip-catalogue-not-experiment | E1 | Исследование описывает репозиторий как закрытый каталог аудиопрограмм: инвентарь содержимого и стандарт раскладки, а не эксперимент. |
| hyperbolic-emitter-programs | p-inventory | hyperbolic-emitter-programs:f-part-1-overview-ip-inventory-138-files | E1 | Исследование сообщает о 138 аудиофайлах (MP3 и M4A, 7 ч 16 мин 27 с, 302,14 МиБ), разложенных по Древу Сефирот. |
| hyperbolic-emitter-programs | p-inventory | hyperbolic-emitter-programs:f-part-2-evidence-open-inventory-138-files-8-of-43-slots | E1 | Исследование утверждает, что в программной части 138 аудиофайлов в 8 из 43 слотов (35 зарезервировано); число получено подсчётом по дереву файлов. |
| hyperbolic-emitter-programs | p-no-experiment | hyperbolic-emitter-programs:f-part-1-overview-ip-no-protocol-no-results | E1 | Исследование заявляет, что в репозитории нет протокола, описания излучателя, параметров сигнала, кода, журналов сессий и результатов. |
| hyperbolic-emitter-programs | p-no-experiment | hyperbolic-emitter-programs:f-part-1-overview-ip-no-run-records | E1 | Исследование заявляет, что ни один файл не фиксирует, какая программа воспроизводилась, когда, на каком устройстве и с каким исходом. |
| hyperbolic-emitter-programs | p-no-experiment | hyperbolic-emitter-programs:f-part-2-evidence-open-emitter-not-described-no-hardware-interface-firmware | E1 | Исследование утверждает, что цепочка воспроизведения (программный файл, устройство воспроизведения, гиперболический полевой эмиттер, модулированное поле, оператор) описана в руководстве, но кроме аудиофайлов в репозитории ничего из неё нет: у эмиттера нет описания железа, интерфейса или прошивки. |
| hyperbolic-emitter-programs | p-no-experiment | hyperbolic-emitter-programs:f-part-2-evidence-open-no-result-of-use-shown-nothing-about-effect | E1 | Исследование утверждает, что репозиторий не показывает никаких результатов об эффекте использования программ; в нём только инвентарь и сторонние входные данные. |
| hyperbolic-emitter-programs | p-no-experiment | hyperbolic-emitter-programs:f-part-2-evidence-open-session-protocol-log-not-in-repository | E1 | Исследование утверждает, что протокол исследования и любые журналы сессий, на которые ссылается руководство воспроизведения (дата, программа, номера файлов, наблюдения), в репозитории отсутствуют. |
| hyperbolic-emitter-programs | p-transform-pending | hyperbolic-emitter-programs:f-part-2-evidence-open-program-origin-undocumented | E1 | Исследование утверждает, что происхождение программных файлов, например исходных файлов audiotarot014.mp3 и 19channel.mp3, не документировано. |
| hyperbolic-emitter-programs | p-transform-pending | hyperbolic-emitter-programs:f-part-2-evidence-open-solar-pmode-band-solar-genius-channel-not-shown | E1 | Исследование утверждает, что страница Sun называет полосу p-мод Солнца «входным артефактом для канала solar-genius», а набор Stanford — «рабочим спектральным алфавитом», и что ни канал на их основе, ни эксперимент, ни анализ не показаны. |
| hyperbolic-emitter-programs | p-transform-pending | hyperbolic-emitter-programs:f-part-2-evidence-open-transform-not-shown-no-code-parameters-output | E1 | Исследование утверждает, что в репозитории нет ни кода, ни параметров, ни результатов математического преобразования. |
| hyperbolic-emitter-programs | p-transform-pending | hyperbolic-emitter-programs:f-part-2-evidence-open-transform-pending-yet-programs-exist | E1 | Исследование утверждает, что в журнале RAW_DATA преобразование помечено как ожидающее (спектральный анализ, затем синтез каналов, ждёт команды математики ASRP), при этом 138 программных файлов в 8 программах уже существуют. |
| hyperbolic-emitter-programs | p-transform-pending | hyperbolic-emitter-programs:f-part-3-raw-data-sun-raw-data-no-transform-pipeline-yet | E1 | Исследование фиксирует как следующий шаг работ с RAW_DATA (сессия 2026-11-10) конвейер математического преобразования (спектральный анализ → синтез каналов), который ожидает команды математиков ASRP. |
| hyperbolic-platform | p-1 | hyperbolic-platform:f-core-thesis-platform-hypothesis-hfield-shifts-kinetics | E0 | Исследование формулирует платформенную гипотезу: воздействие гиперболическим полем (H-полем), описанное в формализме трёхмерного времени T+/T0/T-, смещает кинетику биологических процессов. |
| hyperbolic-platform | p-2 | hyperbolic-platform:f-core-thesis-convergence-hard-to-explain-by-artefacts | E0 | Исследование приводит довод: схождение результатов на столь разных системах — центральный аргумент платформы, и его трудно объяснить субстрат-специфическими артефактами. |
| hyperbolic-platform | p-2 | hyperbolic-platform:f-core-thesis-single-mechanism-covers-unrelated-domains | E0 | Исследование утверждает, что единый механизм, влияние H-поля на кинетику процессов, и есть то, что патент FBHFS покрывает в несвязанных доменах: семена, плазма крови, дрожжи и когниция. |
| hyperbolic-platform | p-2 | hyperbolic-platform:f-core-thesis-sub-studies-target-cross-substrate-kinetic-shift | E0 | Исследование заявляет, что под-исследования, прочитанные вместе, пытаются показать: один и тот же механизм H-поля или временной кинетики даёт измеримый кинетический сдвиг в семенах растений, плазме крови человека, дрожжах и автономно-когнитивном состоянии человека. |
| hyperbolic-platform | p-2 | hyperbolic-platform:f-core-thesis-substudies-are-independent-tests-of-one-mechanism | E0 | Исследование утверждает, что под-исследования — независимые проверки этого одного механизма H-поля на разных субстратах. |
| hyperbolic-platform | p-2 | hyperbolic-platform:f-guide-evidence-convergence-central-argument-theory | E0 | Исследование называет схождение результатов на биологически разных системах центральным аргументом платформы и помечает его как заявление платформы. |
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
| inspira-x | p-1 | inspira-x:f-p2-product-data-pack-sole-provenance | E0 | Каталог источников и мастер-заметка продуктового трека сообщают, что их записи взяты из одного курируемого дата-пака (вместе с живой продуктовой страницей, которую он пересказывает); независимого первичного документа (текста патента, технического файла, измерений) у исследования нет. |
| inspira-x | p-1 | inspira-x:f-p2-product-no-code-demo-api | E0 | Код, демо и API Inspira-X нигде не опубликованы; сегодня это продукт «железо плюс внутренний софт» без внешнего интерфейса. |
| inspira-x | p-1 | inspira-x:f-p2-product-no-raw-data | E0 | Провенанс-заметка исследования сообщает, что raw-дампов инструментов, кода и API-экспортов для Inspira-X нет; папка raw содержит только указатель провенанса, поэтому из репозитория нельзя проверить ни данные сигнала, ни выход устройства. |
| inspira-x | p-2 | inspira-x:f-p1-clinical-article-identifiers-self-published | E1 | Статья ASRP идентифицируется по DOI 10.66082/asrp-2026-001 и самоиздана в ASRP Science под собственным префиксом Crossref ASRP 10.66082. |
| inspira-x | p-2 | inspira-x:f-p1-clinical-hub-claims-paper-validates-device-and-daat | E1 | Хаб утверждает, что статья ASRP валидирует две вещи: само устройство Inspira-X и респираторный биосенсор в составе DAAT Crystal stack; собственная читательская заметка хаба оценивает это как преувеличение. |
| inspira-x | p-2 | inspira-x:f-p3-ecosystem-guide-doi-single-external-validation | E0 | Исследование утверждает, что DOI 10.66082/asrp-2026-001 - единственная точка внешней валидации хаба и общий доказательный якорь и для устройства, и для связи с DAAT Crystal. |
| inspira-x | p-3 | inspira-x:f-p1-clinical-no-control-no-randomisation-no-blinding | E1 | В статье ASRP нет контрольной группы, рандомизации и ослепления (по записи в читательской заметке хаба). |
| inspira-x | p-3 | inspira-x:f-p1-clinical-no-device-output-reported | E1 | Статья ASRP не приводит данных самого устройства Inspira-X: ни записи пояса, ни соотношения грудь/живот, ни журнала сессий (по записи в читательской заметке хаба). |
| inspira-x | p-3 | inspira-x:f-p1-clinical-no-statistical-test-yet-significance-claimed | E1 | Статья ASRP не приводит статистического теста и p-значения, но в выводе утверждает статистически значимое положительное влияние на параметры дыхания (по записи в читательской заметке хаба). |
| inspira-x | p-3 | inspira-x:f-p1-clinical-sample-77-age-groups | E1 | Статья ASRP сообщает о выборке N = 77: 44 взрослых, 28 пожилых и «ограниченная группа» из 5 детей (по записи в читательской заметке хаба). |
| inspira-x | p-3 | inspira-x:f-p4-overview-references-verdict-article-validates-device-overstated | E1 | Исследование литературы выносит вердикт «преувеличено» утверждению ASRP, что статья валидирует устройство: в статье нет выходных данных устройства, сравнения с эталоном и контрольной группы. |
| inspira-x | p-4 | inspira-x:f-p2-product-patent-complementary-application | E0 | Вторая, комплементарная заявка KZ 2025/1097.1 «Biophotonic Neurodiagnostic System» описана как нейродиагностическое дополнение к Inspira-X. Она находится на формальной экспертизе с переходом к экспертизе по существу. Патент не выдан. |
| inspira-x | p-4 | inspira-x:f-p2-product-patent-status-unverified | E0 | Исследование помечает статус основного патента как предварительный: он не сверён с аутентифицированным кабинетом Kazpatent, официальные материалы ещё ожидаются. |
| inspira-x | p-4 | inspira-x:f-p2-product-patents-not-granted | E0 | Оба патента в этом треке — заявки на стадии экспертизы; в прочитанных файлах нет ни выданного патента, ни результата экспертизы. |
| inspira-x | p-5 | inspira-x:f-p1-clinical-none-of-29-studies-belt-or-spirometry | E1 | Ни один из 29 источников не изучает дыхательный пояс, спирометрию, пульсоксиметрию или исходы респираторных заболеваний в изучаемых статьёй группах; раздел результатов статьи не опирается ни на один цитируемый источник (по записи в читательской заметке хаба). |
| inspira-x | p-5 | inspira-x:f-p1-clinical-reference-list-identical-to-mitsea2024 | E1 | 29-пунктный список литературы статьи ASRP совпадает пункт в пункт и по порядку со ссылками 1-29 обзора Mitsea et al. 2024 (Electronics 13(12):2253) (по записи в читательской заметке хаба). |
| inspira-x | p-5 | inspira-x:f-p4-overview-references-device-no-airflow-literature-not-applicable | E1 | Исследование литературы утверждает: устройство регистрирует движение груди и живота двумя поясами, не имеет микрофона и не измеряет поток воздуха, поэтому литература по детекции кашля и хрипов, дыхательным шумам и пиковому потоку к нему не применима. |
| inspira-x | p-5 | inspira-x:f-p4-overview-references-no-source-supports-medical-number | E1 | Исследование литературы утверждает: ни один внешний источник и ни один файл ASRP не подтверждает ни одной медицинской цифры об Inspira-X. |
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
| asrp-drift | 148 | 148 |
| axionetic-art | 309 | 536 |
| banchenko-dream-research | 210 | 263 |
| global-forecasting-system | 552 | 702 |
| gms | 99 | 99 |
| hyperbolic-agricultural | 213 | 213 |
| hyperbolic-blood-plasma | 291 | 291 |
| hyperbolic-daat-crystal | 392 | 921 |
| hyperbolic-emitter-programs | 163 | 216 |
| hyperbolic-platform | 116 | 119 |
| hyperbolic-saccharomyces | 179 | 232 |
| inspira-x | 170 | 207 |
| qtdsa | 49 | 49 |
| research-hub | 344 | 344 |
| uap-reverse-engineering | 368 | 534 |

Из 3603 таких выводов 568 держат КРИТИЧНУЮ посылку (полный список: [views.json](views.json)):

| вывод | аффилировано с ASRP | круговое | независимых источников | опираются |
|---|---|---|---|---|
| asrp-drift:f-p1-master-cards-bci-review-content-not-summarized | yes | no |  | asrp-drift:p-two-primary-documents |
| asrp-drift:f-p1-master-cards-bci-review-self-published-no-doi | yes | no |  | asrp-drift:p-two-primary-documents |
| asrp-drift:f-p1-master-cards-corpus-two-primary-documents | yes | no |  | asrp-drift:p-two-primary-documents |
| asrp-drift:f-p1-master-cards-drift-bci-integration-no-evidence-in-corpus | yes | no |  | asrp-drift:p-nothing-shown |
| asrp-drift:f-p1-master-cards-hardware-eeg-models-unpublished | yes | no |  | asrp-drift:p-nothing-shown |
| asrp-drift:f-p1-master-cards-hub-feeds-five-subsystems | yes | no |  | asrp-drift:p-feeds-five-subsystems |
| asrp-drift:f-p1-master-cards-identity-core-platform | yes | no |  | asrp-drift:p-central-role |
| asrp-drift:f-p1-master-cards-identity-eeg-ai-purpose | yes | no |  | asrp-drift:p-central-role |
| asrp-drift:f-p1-master-cards-iimj-citation-is-dream-paper | yes | no |  | asrp-drift:p-two-primary-documents |
| asrp-drift:f-p1-master-cards-iimj-peer-review-claim | yes | no |  | asrp-drift:p-nothing-shown |
| asrp-drift:f-p1-master-cards-layer1-grivtsova-alpha | yes | no |  | asrp-drift:p-borrows-three-methods |
| asrp-drift:f-p1-master-cards-layer2-dream-sync-method | yes | no |  | asrp-drift:p-borrows-three-methods |
| asrp-drift:f-p1-master-cards-layers-not-independent-corpus | yes | no |  | asrp-drift:p-borrows-three-methods |
| asrp-drift:f-p1-master-cards-patent-application-number | yes | no |  | asrp-drift:p-two-primary-documents |
| asrp-drift:f-p1-master-cards-patent-examination-status-undocumented | yes | no |  | asrp-drift:p-two-primary-documents |
| asrp-drift:f-p1-master-cards-software-status-api-roadmap-unpublished | yes | no |  | asrp-drift:p-nothing-shown |
| asrp-drift:f-p2-ecosystem-relations-drift-claims-feeds-gfs | yes | unknown |  | asrp-drift:p-feeds-five-subsystems |
| asrp-drift:f-p2-ecosystem-relations-feed-content-undocumented | yes | unknown |  | asrp-drift:p-feeds-five-subsystems |
| asrp-drift:f-p2-ecosystem-relations-gfs-no-fed-by-drift | yes | unknown |  | asrp-drift:p-feeds-five-subsystems |
| asrp-drift:f-p2-ecosystem-relations-graph-three-node-ids | yes | unknown |  | asrp-drift:p-borrows-three-methods |
| asrp-drift:f-p2-ecosystem-relations-inspira-x-handoff-undocumented | yes | unknown |  | asrp-drift:p-feeds-five-subsystems |
| asrp-drift:f-p2-ecosystem-relations-inspira-x-module-of | yes | unknown |  | asrp-drift:p-feeds-five-subsystems |
| asrp-drift:f-p2-ecosystem-relations-inspira-x-not-independent | yes | unknown |  | asrp-drift:p-feeds-five-subsystems |
| asrp-drift:f-p2-ecosystem-relations-kma-three-way-drift-only | yes | unknown |  | asrp-drift:p-borrows-three-methods |
| asrp-drift:f-p3-readme-layers-capabilities-not-evidenced | yes | no |  | asrp-drift:p-capabilities-listed, asrp-drift:p-central-role, asrp-drift:p-nothing-shown |
| asrp-drift:f-p3-readme-layers-patent-application-not-confirmed | yes | no |  | asrp-drift:p-two-primary-documents |
| asrp-drift:f-p3-readme-layers-repo-no-data-no-code | yes | no |  | asrp-drift:p-nothing-shown |
| asrp-drift:f-p4-spec-catalog-ai-prediction-layer-kapustin | yes | no |  | asrp-drift:p-borrows-three-methods |
| asrp-drift:f-p5-intake-guide-daat-ai-layer | yes | unknown | 1 | asrp-drift:p-feeds-five-subsystems |
| axionetic-art:f-platform-evidence-l2-l3-partial | yes | no |  | axionetic-art:p-3 |
| axionetic-art:f-platform-evidence-l6-speculative | yes | no |  | axionetic-art:p-6 |
| axionetic-art:f-platform-exp001-mean-near-zero | yes | no |  | axionetic-art:p-3 |
| axionetic-art:f-platform-exp001-question-a-first | yes | no |  | axionetic-art:p-3 |
| axionetic-art:f-platform-oq005-artwork-specific-response-unknown | yes | no |  | axionetic-art:p-3 |
| axionetic-art:f-platform-oq024-association-content-confounded | yes | no |  | axionetic-art:p-5 |
| axionetic-art:f-platform-terms-imprinting-not-established | yes | no |  | axionetic-art:p-6 |
| axionetic-art:f-platform-terms-quantum-carrier-no-protocol | yes | no |  | axionetic-art:p-6 |
| axionetic-art:f-platform-viewer-no-transfer-claims | yes | no |  | axionetic-art:p-6 |
| axionetic-art:f-science-adjustment-cannot-repair-confounded-design | yes | no |  | axionetic-art:p-5 |
| axionetic-art:f-science-artwork-specific-response-unvalidated | yes | no |  | axionetic-art:p-3 |
| axionetic-art:f-science-confound-list-major | yes | no |  | axionetic-art:p-5 |
| axionetic-art:f-science-consciousness-imprint-not-established | yes | no |  | axionetic-art:p-6 |
| axionetic-art:f-science-content-confounded-creator-state | yes | no |  | axionetic-art:p-5 |
| axionetic-art:f-science-funnel-creator-viewer-stage-empty | yes | no |  | axionetic-art:p-5 |
| axionetic-art:f-science-identification-options-content-fixed | yes | no |  | axionetic-art:p-5 |
| axionetic-art:f-science-interpretation-boundary-association-only | yes | no |  | axionetic-art:p-6 |
| axionetic-art:f-science-layers-l4-l6-not-established | yes | no |  | axionetic-art:p-5 |
| axionetic-art:f-science-no-data-no-ethics-no-prereg | yes | no |  | axionetic-art:p-3, axionetic-art:p-8 |
| axionetic-art:f-science-no-layer2-registry-entry | yes | no |  | axionetic-art:p-3 |
| axionetic-art:f-science-no-registry-study-tests-creator-viewer | yes | no |  | axionetic-art:p-5 |
| axionetic-art:f-science-no-s-level-reached | yes | no |  | axionetic-art:p-6 |
| axionetic-art:f-science-question-b-after-a | yes | no |  | axionetic-art:p-5 |
| axionetic-art:f-science-search-cutoff-pre-2020 | yes | no |  | axionetic-art:p-3 |
| axionetic-art:f-science-similarity-not-reproduction | yes | no |  | axionetic-art:p-6 |
| axionetic-art:f-science-stress-expectation-context-effects | yes | no |  | axionetic-art:p-5 |
| axionetic-art:f-science-stress-single-artwork-no-law | yes | no |  | axionetic-art:p-5 |
| axionetic-art:f-science-stress-stimulus-driven-similarity | yes | no |  | axionetic-art:p-3 |
| axionetic-art:f-science-unit-of-analysis-artwork-session | yes | no |  | axionetic-art:p-5 |
| axionetic-art:f-science-vessel-2012-idiosyncratic-not-specificity-null | yes | no | 1 | axionetic-art:p-3 |
| axionetic-art:f-science-vessel-2012-low-inter-observer-agreement | yes | no | 1 | axionetic-art:p-3 |
| banchenko-dream-research:f-p1-dream-sync-abstract-ld-stable-vs-data | yes | no |  | banchenko-dream-research:p-lucid-not-raised |
| banchenko-dream-research:f-p1-dream-sync-attendance-diary-regularity | yes | no |  | banchenko-dream-research:p-content-change |
| banchenko-dream-research:f-p1-dream-sync-caveat-recall-training | yes | no |  | banchenko-dream-research:p-content-change |
| banchenko-dream-research:f-p1-dream-sync-conclusion-sync-affects-dream-content | yes | no |  | banchenko-dream-research:p-content-change |
| banchenko-dream-research:f-p1-dream-sync-hub-code-unpublished | yes | no |  | banchenko-dream-research:p-ai-matching |
| banchenko-dream-research:f-p1-dream-sync-ld-conclusion-induction-needed | yes | no |  | banchenko-dream-research:p-lucid-not-raised |
| banchenko-dream-research:f-p1-dream-sync-limitation-subjects | yes | no |  | banchenko-dream-research:p-pilot-small-uncontrolled |
| banchenko-dream-research:f-p1-dream-sync-model-detects-objects | yes | no |  | banchenko-dream-research:p-ai-matching |
| banchenko-dream-research:f-p1-dream-sync-participants | yes | no |  | banchenko-dream-research:p-pilot-small-uncontrolled |
| banchenko-dream-research:f-p1-dream-sync-result-dream-count | yes | no |  | banchenko-dream-research:p-content-change |
| banchenko-dream-research:f-p1-dream-sync-result-group-dreams | yes | no |  | banchenko-dream-research:p-content-change |
| banchenko-dream-research:f-p1-dream-sync-result-group-dreams-lucid-drop | yes | no |  | banchenko-dream-research:p-lucid-not-raised |
| banchenko-dream-research:f-p1-dream-sync-result-ld-count | yes | no |  | banchenko-dream-research:p-lucid-not-raised |
| banchenko-dream-research:f-p1-dream-sync-result-ld-not-increased | yes | no |  | banchenko-dream-research:p-lucid-not-raised |
| banchenko-dream-research:f-p3-readme-guide-t2-ai-matching-not-shown | yes | unknown |  | banchenko-dream-research:p-ai-matching |
| banchenko-dream-research:f-p3-readme-guide-t2-causal-not-shown | yes | unknown |  | banchenko-dream-research:p-pilot-small-uncontrolled |
| banchenko-dream-research:f-p3-readme-guide-t2-model-training-no-holdout | yes | unknown |  | banchenko-dream-research:p-ai-matching |
| banchenko-dream-research:f-p3-readme-guide-t2-no-control-limit | yes | unknown |  | banchenko-dream-research:p-content-change, banchenko-dream-research:p-pilot-small-uncontrolled |
| banchenko-dream-research:f-p3-readme-guide-t2-period2-definition | yes | unknown |  | banchenko-dream-research:p-content-change |
| banchenko-dream-research:f-p5-notes-a-m-fogli2020-verdict-benchmark | yes | no |  | banchenko-dream-research:p-ai-matching, banchenko-dream-research:p-ai-precedent |
| global-forecasting-system:f-p1-hub-guide-tracks-accuracy-aggregation-formula-not-specified | yes | no |  | global-forecasting-system:p-no-accuracy |
| global-forecasting-system:f-p1-hub-guide-tracks-gfs-engine-real-four-stage-core | yes | no |  | global-forecasting-system:p-engine-no-route |
| global-forecasting-system:f-p1-hub-guide-tracks-no-aggregate-accuracy | yes | no |  | global-forecasting-system:p-no-accuracy |
| global-forecasting-system:f-p1-hub-guide-tracks-no-code-implements-or-tests-mechanism-hypotheses | yes | no |  | global-forecasting-system:p-mechanisms-speculative |
| global-forecasting-system:f-p1-hub-guide-tracks-no-route-that-runs-an-analysis | yes | no |  | global-forecasting-system:p-engine-no-route |
| global-forecasting-system:f-p1-hub-guide-tracks-paper-claims-not-independently-replicated | yes | no |  | global-forecasting-system:p-no-replication |
| global-forecasting-system:f-p1-hub-guide-tracks-paper1-doi-and-dates | yes | no |  | global-forecasting-system:p-no-replication, global-forecasting-system:p-publication-record |
| global-forecasting-system:f-p1-hub-guide-tracks-paper2-158-dreams-split | yes | no |  | global-forecasting-system:p-no-replication, global-forecasting-system:p-only-test-null |
| global-forecasting-system:f-p1-hub-guide-tracks-paper2-all-p-nonsignificant | yes | no |  | global-forecasting-system:p-only-test-null |
| global-forecasting-system:f-p1-hub-guide-tracks-paper2-beacons-of-time | yes | no |  | global-forecasting-system:p-no-replication, global-forecasting-system:p-only-test-null |
| global-forecasting-system:f-p1-hub-guide-tracks-paper2-doi-and-dates | yes | no |  | global-forecasting-system:p-no-replication, global-forecasting-system:p-publication-record |
| global-forecasting-system:f-p1-hub-guide-tracks-paper2-fibonacci-intervals | yes | no |  | global-forecasting-system:p-no-replication, global-forecasting-system:p-only-test-null |
| global-forecasting-system:f-p1-hub-guide-tracks-paper2-four-mechanism-hypotheses-speculative | yes | no |  | global-forecasting-system:p-mechanisms-speculative |
| global-forecasting-system:f-p1-hub-guide-tracks-paper2-regression-models-from-dream-factors | yes | no |  | global-forecasting-system:p-only-test-null |
| global-forecasting-system:f-p1-hub-guide-tracks-paper2-second-mechanism-superorganism | yes | no |  | global-forecasting-system:p-mechanisms-speculative |
| global-forecasting-system:f-p1-hub-guide-tracks-paper2-stage4-kapustin-markers-method | yes | no |  | global-forecasting-system:p-only-test-null |
| global-forecasting-system:f-p1-hub-guide-tracks-paper2-states-demonstrated-despite-null | yes | no |  | global-forecasting-system:p-only-test-null |
| global-forecasting-system:f-p1-hub-guide-tracks-paper2-synchronous-dream-peaks | yes | no |  | global-forecasting-system:p-no-replication, global-forecasting-system:p-only-test-null |
| global-forecasting-system:f-p1-hub-guide-tracks-paper2-ten-row-regression | yes | no |  | global-forecasting-system:p-only-test-null |
| global-forecasting-system:f-p1-hub-guide-tracks-public-path-retired-410-security-fix | yes | no |  | global-forecasting-system:p-engine-no-route |
| global-forecasting-system:f-p1-hub-guide-tracks-whitepaper-asserts-quantum-intelligence-mechanism | yes | no |  | global-forecasting-system:p-mechanisms-speculative |
| global-forecasting-system:f-p2-literature-notes-and-bem-precognition-grinde2023-no-dimension-text | yes | no | 1 | global-forecasting-system:p-mechanisms-speculative |
| global-forecasting-system:f-p2-literature-notes-and-bem-precognition-hameroff2022-xenon-not-supported | yes | no | 1 | global-forecasting-system:p-mechanisms-speculative |
| global-forecasting-system:f-p2-literature-notes-and-bem-precognition-kletetschka2025-particle-physics-not-forecasting | yes | no | 1 | global-forecasting-system:p-mechanisms-speculative |
| global-forecasting-system:f-p2-literature-notes-and-bem-precognition-lovelock1989-gaia-not-intelligent | yes | no | 1 | global-forecasting-system:p-mechanisms-speculative |
| global-forecasting-system:f-p2-literature-notes-and-bem-precognition-pa-cites-no-failed-replications | yes | no | 1 | global-forecasting-system:p-anticipation-literature, global-forecasting-system:p-no-replication |
| global-forecasting-system:f-p2-literature-notes-and-bem-precognition-seth2022-no-extra-dimensions | yes | no | 1 | global-forecasting-system:p-mechanisms-speculative |
| global-forecasting-system:f-p2-literature-notes-and-bem-precognition-vopson2023-evidence-wording | yes | no | 1 | global-forecasting-system:p-mechanisms-speculative |
| global-forecasting-system:f-p5-track4-analysis-adv-no-live-endpoint-anywhere-refuted | yes | no |  | global-forecasting-system:p-engine-no-route |
| global-forecasting-system:f-p5-track4-analysis-adv-plans-purchasable-withdrawn | yes | no |  | global-forecasting-system:p-engine-no-route |
| global-forecasting-system:f-p5-track4-analysis-asrp-tech-api-front-door-undetermined | yes | no |  | global-forecasting-system:p-engine-no-route |
| global-forecasting-system:f-p5-track4-analysis-cg-gfs-api-client-wired-not-reachable | yes | no |  | global-forecasting-system:p-engine-no-route |
| global-forecasting-system:f-p5-track4-analysis-cg-gfs-api-path-retired-security-fix | yes | no |  | global-forecasting-system:p-engine-no-route |
| global-forecasting-system:f-p5-track4-analysis-external-five-dois-resolve | yes | no |  | global-forecasting-system:p-no-replication, global-forecasting-system:p-publication-record |
| global-forecasting-system:f-p5-track4-analysis-gfs-api-live-33-operations-no-analyze | yes | no |  | global-forecasting-system:p-engine-no-route |
| global-forecasting-system:f-p5-track4-analysis-gfs-api-model-client-health-only | yes | no |  | global-forecasting-system:p-engine-no-route |
| global-forecasting-system:f-p5-track4-analysis-gfs-api-path-410-gone | yes | no |  | global-forecasting-system:p-engine-no-route |
| global-forecasting-system:f-p5-track4-analysis-gfs-api-unbuilt-specs | yes | no |  | global-forecasting-system:p-engine-no-route |
| global-forecasting-system:f-p5-track4-analysis-gfs-model-zero-inbound-auth | yes | no |  | global-forecasting-system:p-engine-no-route |
| global-forecasting-system:f-p5-track4-analysis-gt-accuracy-scoring-never-specified | yes | no |  | global-forecasting-system:p-no-accuracy |
| global-forecasting-system:f-p5-track4-analysis-live-analyze-paths-404-not-401 | yes | no |  | global-forecasting-system:p-engine-no-route |
| global-forecasting-system:f-p5-track4-analysis-to-h-field-whitepaper-not-found-in-gfs-model | yes | no |  | global-forecasting-system:p-mechanisms-speculative |
| global-forecasting-system:f-p5-track4-analysis-to-mechanism-not-implemented-or-tested | yes | no |  | global-forecasting-system:p-mechanisms-speculative |
| global-forecasting-system:f-p5-track4-analysis-to-no-stated-mechanism-in-gfs-model-docs | yes | no |  | global-forecasting-system:p-mechanisms-speculative |
| global-forecasting-system:f-p5-track4-analysis-to-whitepaper-states-mechanism-in-discussion | yes | no |  | global-forecasting-system:p-mechanisms-speculative |
| global-forecasting-system:f-p6-track4-raw-design-adv1-live-openapi-33-operations | yes | no |  | global-forecasting-system:p-engine-no-route |
| global-forecasting-system:f-p6-track4-raw-design-adv1-no-analyze-route-on-store-domain | yes | no |  | global-forecasting-system:p-engine-no-route |
| global-forecasting-system:f-p6-track4-raw-design-adv1-verdict-claim1-partially-refuted | yes | no |  | global-forecasting-system:p-adversarial-narrowing, global-forecasting-system:p-engine-no-route |
| global-forecasting-system:f-p6-track4-raw-design-adv1b-front-door-undetermined-leaning-dead | yes | no |  | global-forecasting-system:p-engine-no-route |
| global-forecasting-system:f-p6-track4-raw-design-adv3-no-balance-to-forecast-accuracy-link | yes | no |  | global-forecasting-system:p-no-accuracy |
| global-forecasting-system:f-p6-track4-raw-design-b-no-live-public-endpoint-can-run-analysis | yes | no |  | global-forecasting-system:p-engine-no-route |
| global-forecasting-system:f-p6-track4-raw-design-c-kapusta-league-ranks-by-balance-not-accuracy | yes | no |  | global-forecasting-system:p-no-accuracy |
| global-forecasting-system:f-p6-track4-raw-design-cs-no-server-access | yes | no |  | global-forecasting-system:p-engine-no-route, global-forecasting-system:p-survey-scope |
| global-forecasting-system:f-p6-track4-raw-design-dec-calibration-tracker-has-brier-ece | yes | no |  | global-forecasting-system:p-no-accuracy |
| global-forecasting-system:f-p6-track4-raw-design-dec-calibration-tracker-never-fed | yes | no |  | global-forecasting-system:p-no-accuracy |
| global-forecasting-system:f-p6-track4-raw-design-dec-no-stated-probability-to-score | yes | no |  | global-forecasting-system:p-no-accuracy |
| global-forecasting-system:f-p6-track4-raw-design-dec-tracker-memory-only-deque | yes | no |  | global-forecasting-system:p-no-accuracy |
| global-forecasting-system:f-p6-track4-raw-design-e-homepage-claims-r2-111-and-39pct-lucid | yes | no |  | global-forecasting-system:p-no-accuracy, global-forecasting-system:p-only-test-null |
| global-forecasting-system:f-p6-track4-raw-design-g-techstars-deck-13-forecasts-no-aggregate-accuracy | yes | no |  | global-forecasting-system:p-no-accuracy |
| global-forecasting-system:f-p6-track4-raw-design-sn-conclusion-not-supported-by-own-tables | yes | no |  | global-forecasting-system:p-only-test-null |
| global-forecasting-system:f-p6-track4-raw-design-sn-no-predictor-significant-ci-spans-zero | yes | no |  | global-forecasting-system:p-only-test-null |
| global-forecasting-system:f-p6-track4-raw-design-sn-only-document-with-empirical-test | yes | no |  | global-forecasting-system:p-only-test-null |
| global-forecasting-system:f-p6-track4-raw-design-sn-paper-cited-as-evidence-contradicted-by-own-tables | yes | no |  | global-forecasting-system:p-only-test-null |
| global-forecasting-system:f-p6-track4-raw-design-sn-paper-concludes-correlation-demonstrated | yes | no |  | global-forecasting-system:p-only-test-null |
| global-forecasting-system:f-p6-track4-raw-design-sn-paper-states-survivorship-critique-itself | yes | no |  | global-forecasting-system:p-only-test-null |
| global-forecasting-system:f-p6-track4-raw-design-sn-regression-dataset-ten-rows | yes | no |  | global-forecasting-system:p-only-test-null |
| global-forecasting-system:f-p6-track4-raw-design-sn-reported-r2-0111-on-n10 | yes | no |  | global-forecasting-system:p-only-test-null |
| global-forecasting-system:f-p6-track4-raw-design-sn-second-mechanism-planetary-superorganism | yes | no |  | global-forecasting-system:p-mechanisms-speculative |
| global-forecasting-system:f-p6-track4-raw-design-sn-temporal-windows-from-twelve-cases | yes | no |  | global-forecasting-system:p-only-test-null |
| gms:f-p1-whitepaper-absent-derivative-objects | yes | no |  | gms:p-3-whitepaper-mechanism |
| gms:f-p1-whitepaper-absent-standing-grants-exclusivity-sublicensing | yes | no |  | gms:p-3-whitepaper-mechanism |
| gms:f-p1-whitepaper-absent-term-revocation | yes | no |  | gms:p-3-whitepaper-mechanism |
| gms:f-p1-whitepaper-card-authors-asrp-founders | yes | no |  | gms:p-4-single-shared-source |
| gms:f-p1-whitepaper-doi-not-verified-on-journal-page | yes | no |  | gms:p-4-single-shared-source |
| gms:f-p1-whitepaper-fig4-bundles-not-enumerated | yes | no |  | gms:p-3-whitepaper-mechanism |
| gms:f-p1-whitepaper-fig4-gms-mints-identifier | yes | no |  | gms:p-3-whitepaper-mechanism |
| gms:f-p1-whitepaper-fig4-never-sold-no-rights-inference | yes | no |  | gms:p-3-whitepaper-mechanism |
| gms:f-p1-whitepaper-fig4-no-authorship-adjudication | yes | no |  | gms:p-3-whitepaper-mechanism |
| gms:f-p1-whitepaper-fig4-order-token-rights-ownership | yes | no |  | gms:p-3-whitepaper-mechanism |
| gms:f-p1-whitepaper-fig4-own-diagram-order-wrong | yes | no |  | gms:p-3-whitepaper-mechanism |
| gms:f-p1-whitepaper-fig4-sale-vs-licence-token | yes | no |  | gms:p-3-whitepaper-mechanism |
| gms:f-p1-whitepaper-fig4-store-branch-no-rights | yes | no |  | gms:p-3-whitepaper-mechanism |
| gms:f-p1-whitepaper-fig4-system-assigns-to-creator | yes | no |  | gms:p-3-whitepaper-mechanism |
| gms:f-p1-whitepaper-fig4-user-decides-sell-or-store | yes | no |  | gms:p-3-whitepaper-mechanism |
| gms:f-p1-whitepaper-fig5-buyer-flow-sequence | yes | no |  | gms:p-3-whitepaper-mechanism |
| gms:f-p1-whitepaper-fig5-buyer-receives-account-entry | yes | no |  | gms:p-3-whitepaper-mechanism |
| gms:f-p1-whitepaper-fig5-exchange-initiates-transfer | yes | no |  | gms:p-3-whitepaper-mechanism |
| gms:f-p1-whitepaper-fig5-exchange-own-database | yes | no |  | gms:p-3-whitepaper-mechanism |
| gms:f-p1-whitepaper-fig5-no-secondary-transfer | yes | no |  | gms:p-3-whitepaper-mechanism |
| gms:f-p1-whitepaper-gfs-kazpatent-application-number | yes | no |  | gms:p-5-claimed-vs-proven |
| gms:f-p1-whitepaper-gms-code-api-not-published | yes | no |  | gms:p-1-not-built |
| gms:f-p1-whitepaper-gms-substrate-gfs-analytics | yes | no |  | gms:p-2-substrate-layer |
| gms:f-p1-whitepaper-osf-doi-different-from-whitepaper-doi | yes | no |  | gms:p-4-single-shared-source |
| gms:f-p1-whitepaper-product-page-gms-active-children | yes | no |  | gms:p-2-substrate-layer |
| gms:f-p1-whitepaper-rental-only-on-product-page | yes | no |  | gms:p-3-whitepaper-mechanism |
| gms:f-p1-whitepaper-whitepaper-covers-both-gms-and-gfs | yes | no |  | gms:p-4-single-shared-source |
| gms:f-p2-ecosystem-arcanum-data-composition-undocumented | yes | no |  | gms:p-2-substrate-layer |
| gms:f-p2-ecosystem-arcanum-data-in | yes | no |  | gms:p-2-substrate-layer |
| gms:f-p2-ecosystem-asrp-art-data-in | yes | no |  | gms:p-2-substrate-layer |
| gms:f-p2-ecosystem-asrp-art-patent-number-mismatch | yes | no |  | gms:p-5-claimed-vs-proven |
| gms:f-p2-ecosystem-ecosystem-map-umbrella | yes | no |  | gms:p-2-substrate-layer |
| gms:f-p2-ecosystem-exchange-no-api-pricing | yes | no |  | gms:p-1-not-built |
| gms:f-p2-ecosystem-exchange-product-face | yes | no |  | gms:p-2-substrate-layer |
| gms:f-p2-ecosystem-gfs-patent-not-gms | yes | no |  | gms:p-5-claimed-vs-proven |
| gms:f-p2-ecosystem-gms-gfs-one-whitepaper | yes | no |  | gms:p-4-single-shared-source |
| gms:f-p2-ecosystem-gms-meta-cluster | yes | no |  | gms:p-2-substrate-layer |
| gms:f-p2-ecosystem-gms-no-patent-number | yes | no |  | gms:p-5-claimed-vs-proven |
| gms:f-p2-ecosystem-gms-page-quote | yes | no |  | gms:p-2-substrate-layer |
| gms:f-p2-ecosystem-gms-status-code-unpublished | yes | no |  | gms:p-1-not-built |
| gms:f-p2-ecosystem-gms-substrate-gfs-forecast | yes | no |  | gms:p-2-substrate-layer |
| gms:f-p2-ecosystem-kapusta-on-qrl-unsupported | yes | no |  | gms:p-5-claimed-vs-proven |
| gms:f-p2-ecosystem-kapusta-rating-substrate | yes | no |  | gms:p-5-claimed-vs-proven |
| gms:f-p2-ecosystem-rebis-thematic-partner | yes | no |  | gms:p-2-substrate-layer |
| gms:f-p2-ecosystem-whitepaper-seven-authors | yes | no |  | gms:p-4-single-shared-source |
| gms:f-p3-front-guide-en-application-not-granted-patent | yes | no |  | gms:p-5-claimed-vs-proven |
| gms:f-p3-front-guide-en-ecosystem-data-flows-claimed-only | yes | no |  | gms:p-2-substrate-layer |
| gms:f-p3-front-guide-en-gfs-live-api-claim-unchecked | yes | no |  | gms:p-1-not-built |
| gms:f-p3-front-guide-en-gms-and-gfs-share-one-whitepaper | yes | no |  | gms:p-4-single-shared-source |
| gms:f-p3-front-guide-en-kapusta-rating-substrate-claim-unproven | yes | no |  | gms:p-5-claimed-vs-proven |
| gms:f-p3-front-guide-en-market-figures-conceptual | yes | no |  | gms:p-5-claimed-vs-proven |
| gms:f-p3-front-guide-en-marketplace-not-deployed | yes | no |  | gms:p-1-not-built |
| gms:f-p3-front-guide-en-no-code-or-api | yes | no |  | gms:p-1-not-built |
| gms:f-p3-front-guide-en-no-dataset-or-measurement | yes | no |  | gms:p-1-not-built |
| gms:f-p3-front-guide-en-no-gms-only-publication | yes | no |  | gms:p-4-single-shared-source |
| gms:f-p3-front-guide-en-no-participant-data-held | yes | no |  | gms:p-1-not-built |
| gms:f-p3-front-guide-en-product-status-label-conflict | yes | no |  | gms:p-2-substrate-layer |
| gms:f-p3-front-guide-en-whitepaper-doi-verification-conflict | yes | no |  | gms:p-4-single-shared-source |
| gms:f-p3-front-guide-en-whitepaper-publication-card | yes | no |  | gms:p-4-single-shared-source |
| gms:f-p4-ru-archive-shared-patent-holder | yes | no |  | gms:p-5-claimed-vs-proven |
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
| hyperbolic-daat-crystal:f-p1-core-theory-audit-plants-session-confound | yes | unknown |  | hyperbolic-daat-crystal:p-1-emitter-changes-crystal |
| hyperbolic-daat-crystal:f-p1-core-theory-audit-plasma-chance-55-164 | yes | unknown |  | hyperbolic-daat-crystal:p-1-emitter-changes-crystal |
| hyperbolic-daat-crystal:f-p1-core-theory-audit-tier-c-classification | yes | unknown |  | hyperbolic-daat-crystal:p-1-emitter-changes-crystal, hyperbolic-daat-crystal:p-7-no-human-data |
| hyperbolic-daat-crystal:f-p1-core-theory-audit-yeast-not-confirmed | yes | unknown |  | hyperbolic-daat-crystal:p-1-emitter-changes-crystal |
| hyperbolic-daat-crystal:f-p1-core-theory-chain-link1-emitter-crystal | yes | no |  | hyperbolic-daat-crystal:p-1-emitter-changes-crystal |
| hyperbolic-daat-crystal:f-p1-core-theory-chain-link2-crystal-body | yes | no |  | hyperbolic-daat-crystal:p-2-crystal-acts-on-body |
| hyperbolic-daat-crystal:f-p1-core-theory-chain-link3-body-centre | yes | no |  | hyperbolic-daat-crystal:p-3-centre-feeding-is-autonomic-shift |
| hyperbolic-daat-crystal:f-p1-core-theory-chain-link4-centre-specificity | yes | no |  | hyperbolic-daat-crystal:p-4-centre-specificity |
| hyperbolic-daat-crystal:f-p1-core-theory-chain-link5-centre-brain | yes | no |  | hyperbolic-daat-crystal:p-5-centre-to-assembly-point |
| hyperbolic-daat-crystal:f-p1-core-theory-chain-link6-brain-assembly-point | yes | no |  | hyperbolic-daat-crystal:p-5-centre-to-assembly-point |
| hyperbolic-daat-crystal:f-p1-core-theory-ev-no-blinded-crystal-specific-effect | yes | no | 2 | hyperbolic-daat-crystal:p-2-crystal-acts-on-body |
| hyperbolic-daat-crystal:f-p1-core-theory-ev-no-study-tested-crystal-changes-body-fields | yes | no |  | hyperbolic-daat-crystal:p-2-crystal-acts-on-body |
| hyperbolic-daat-crystal:f-p1-core-theory-ev-orch-or-not-support | yes | no | 1 | hyperbolic-daat-crystal:p-5-centre-to-assembly-point |
| hyperbolic-daat-crystal:f-p1-core-theory-h-g1-uniform-no-apex-concentration | yes | no |  | hyperbolic-daat-crystal:p-1-emitter-changes-crystal |
| hyperbolic-daat-crystal:f-p1-core-theory-lai2012-eeg-uncontrolled-signal | yes | no | 1 | hyperbolic-daat-crystal:p-2-crystal-acts-on-body |
| hyperbolic-daat-crystal:f-p1-core-theory-prior-plasma-clotting-ch19-ch21 | yes | unknown |  | hyperbolic-daat-crystal:p-1-emitter-changes-crystal |
| hyperbolic-daat-crystal:f-p1-core-theory-prior-yeast-density-ch17-ch21 | yes | unknown |  | hyperbolic-daat-crystal:p-1-emitter-changes-crystal |
| hyperbolic-daat-crystal:f-p2-design-protocols-h8-emitter-changes-growth-prediction | yes | no |  | hyperbolic-daat-crystal:p-1-emitter-changes-crystal |
| hyperbolic-daat-crystal:f-p2-design-protocols-primary-endpoint-choice-lnrmssd | yes | no |  | hyperbolic-daat-crystal:p-3-centre-feeding-is-autonomic-shift |
| hyperbolic-daat-crystal:f-p3-model-catalog-literature-audit-c2-hyperbolic-physics-single-origin | no | yes | 1 | hyperbolic-daat-crystal:p-1-emitter-changes-crystal |
| hyperbolic-daat-crystal:f-p3-model-catalog-literature-audit-c3-heartmath-partly-single-origin | no | yes | 1 | hyperbolic-daat-crystal:p-3-centre-feeding-is-autonomic-shift |
| hyperbolic-daat-crystal:f-p3-model-catalog-literature-audit-c7-gland-map-zero-empirical-sources | no | yes | 2 | hyperbolic-daat-crystal:p-3-centre-feeding-is-autonomic-shift, hyperbolic-daat-crystal:p-4-centre-specificity |
| hyperbolic-daat-crystal:f-p3-model-catalog-literature-chakra-article-gdv-no-validated-endocrine-link | yes | no |  | hyperbolic-daat-crystal:p-4-centre-specificity |
| hyperbolic-daat-crystal:f-p3-model-catalog-literature-cu-dissolves-in-sweat-uptake-small | yes | no | 2 | hyperbolic-daat-crystal:p-2-crystal-acts-on-body |
| hyperbolic-daat-crystal:f-p3-model-catalog-literature-no-crystal-effect-on-channels-shown | yes | no |  | hyperbolic-daat-crystal:p-2-crystal-acts-on-body |
| hyperbolic-daat-crystal:f-p4-assembly-chakra-penrose-lenggenhager2007-drift-inconsistent | yes | no | 1 | hyperbolic-daat-crystal:p-5-centre-to-assembly-point |
| hyperbolic-daat-crystal:f-p4-assembly-chakra-penrose-orch-or-no-measured-superposition | yes | no |  | hyperbolic-daat-crystal:p-5-centre-to-assembly-point |
| hyperbolic-daat-crystal:f-p6-meridians-notes-qa-lai2012-no-controls | yes | no | 1 | hyperbolic-daat-crystal:p-2-crystal-acts-on-body |
| hyperbolic-emitter-programs:f-part-1-overview-ip-catalogue-not-experiment | yes | no |  | hyperbolic-emitter-programs:p-inventory |
| hyperbolic-emitter-programs:f-part-1-overview-ip-counts-measured-not-listened | yes | no |  | hyperbolic-emitter-programs:p-inventory |
| hyperbolic-emitter-programs:f-part-1-overview-ip-filing-not-evidence-of-function | yes | no |  | hyperbolic-emitter-programs:p-emitter-intent |
| hyperbolic-emitter-programs:f-part-1-overview-ip-inventory-138-files | yes | no |  | hyperbolic-emitter-programs:p-inventory |
| hyperbolic-emitter-programs:f-part-1-overview-ip-no-protocol-no-results | yes | no |  | hyperbolic-emitter-programs:p-no-experiment |
| hyperbolic-emitter-programs:f-part-1-overview-ip-no-result-behind-active-research | yes | no |  | hyperbolic-emitter-programs:p-no-experiment |
| hyperbolic-emitter-programs:f-part-1-overview-ip-no-run-records | yes | no |  | hyperbolic-emitter-programs:p-no-experiment |
| hyperbolic-emitter-programs:f-part-1-overview-ip-patent-wording-protected | yes | no |  | hyperbolic-emitter-programs:p-emitter-intent |
| hyperbolic-emitter-programs:f-part-1-overview-ip-programs-intended-for-emitters | yes | no |  | hyperbolic-emitter-programs:p-emitter-intent |
| hyperbolic-emitter-programs:f-part-2-evidence-open-catalog-rows-sum-139-total-says-138 | yes | no |  | hyperbolic-emitter-programs:p-inventory |
| hyperbolic-emitter-programs:f-part-2-evidence-open-emitter-not-described-no-hardware-interface-firmware | yes | no |  | hyperbolic-emitter-programs:p-no-experiment |
| hyperbolic-emitter-programs:f-part-2-evidence-open-inventory-138-files-8-of-43-slots | yes | no |  | hyperbolic-emitter-programs:p-inventory |
| hyperbolic-emitter-programs:f-part-2-evidence-open-no-result-of-use-shown-nothing-about-effect | yes | no |  | hyperbolic-emitter-programs:p-no-experiment |
| hyperbolic-emitter-programs:f-part-2-evidence-open-patent-reference-is-application-not-granted | yes | no |  | hyperbolic-emitter-programs:p-emitter-intent |
| hyperbolic-emitter-programs:f-part-2-evidence-open-prior-readme-declares-transform-pipeline | yes | no |  | hyperbolic-emitter-programs:p-transform-pending |
| hyperbolic-emitter-programs:f-part-2-evidence-open-program-origin-undocumented | yes | no |  | hyperbolic-emitter-programs:p-transform-pending |
| hyperbolic-emitter-programs:f-part-2-evidence-open-session-protocol-log-not-in-repository | yes | no |  | hyperbolic-emitter-programs:p-no-experiment |
| hyperbolic-emitter-programs:f-part-2-evidence-open-solar-pmode-band-solar-genius-channel-not-shown | yes | no |  | hyperbolic-emitter-programs:p-transform-pending |
| hyperbolic-emitter-programs:f-part-2-evidence-open-transform-not-shown-no-code-parameters-output | yes | no |  | hyperbolic-emitter-programs:p-transform-pending |
| hyperbolic-emitter-programs:f-part-2-evidence-open-transform-pending-yet-programs-exist | yes | no |  | hyperbolic-emitter-programs:p-transform-pending |
| hyperbolic-emitter-programs:f-part-3-raw-data-sun-raw-data-no-transform-pipeline-yet | yes | no |  | hyperbolic-emitter-programs:p-transform-pending |
| hyperbolic-emitter-programs:f-part-5-docs-reference-playback-raw-data-pipeline | yes | no |  | hyperbolic-emitter-programs:p-transform-pending |
| hyperbolic-emitter-programs:f-part-5-docs-reference-playback-signal-chain | yes | no |  | hyperbolic-emitter-programs:p-emitter-intent |
| hyperbolic-platform:f-core-thesis-convergence-hard-to-explain-by-artefacts | yes | no |  | hyperbolic-platform:p-2 |
| hyperbolic-platform:f-core-thesis-convergence-is-claim-not-meta-analysis | yes | no |  | hyperbolic-platform:p-2 |
| hyperbolic-platform:f-core-thesis-platform-hypothesis-hfield-shifts-kinetics | yes | no |  | hyperbolic-platform:p-1 |
| hyperbolic-platform:f-core-thesis-repo-has-no-own-dataset-theory-synthetic | yes | no |  | hyperbolic-platform:p-1 |
| hyperbolic-platform:f-core-thesis-single-mechanism-covers-unrelated-domains | yes | no |  | hyperbolic-platform:p-2 |
| hyperbolic-platform:f-core-thesis-sub-studies-target-cross-substrate-kinetic-shift | yes | no |  | hyperbolic-platform:p-2 |
| hyperbolic-platform:f-core-thesis-substudies-are-independent-tests-of-one-mechanism | yes | no |  | hyperbolic-platform:p-2 |
| hyperbolic-platform:f-guide-evidence-all-findings-preliminary | yes | no |  | hyperbolic-platform:p-1 |
| hyperbolic-platform:f-guide-evidence-convergence-central-argument-theory | yes | no |  | hyperbolic-platform:p-2 |
| hyperbolic-platform:f-guide-evidence-no-raw-data | yes | no |  | hyperbolic-platform:p-1 |
| hyperbolic-platform:f-readme-spec-plan-is-not-a-result | yes | no |  | hyperbolic-platform:p-1 |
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
| inspira-x:f-p1-clinical-article-identifiers-self-published | yes | no |  | inspira-x:p-2 |
| inspira-x:f-p1-clinical-dyspnea-71-percent-subset | yes | no |  | inspira-x:p-3, inspira-x:p-5 |
| inspira-x:f-p1-clinical-hub-claims-paper-validates-device-and-daat | yes | no |  | inspira-x:p-2 |
| inspira-x:f-p1-clinical-no-control-no-randomisation-no-blinding | yes | no |  | inspira-x:p-3 |
| inspira-x:f-p1-clinical-no-device-output-reported | yes | no |  | inspira-x:p-3 |
| inspira-x:f-p1-clinical-no-statistical-test-yet-significance-claimed | yes | no |  | inspira-x:p-3 |
| inspira-x:f-p1-clinical-none-of-29-studies-belt-or-spirometry | yes | no | 1 | inspira-x:p-5 |
| inspira-x:f-p1-clinical-reference-list-identical-to-mitsea2024 | yes | no | 1 | inspira-x:p-5 |
| inspira-x:f-p1-clinical-sample-77-age-groups | yes | no |  | inspira-x:p-3 |
| inspira-x:f-p1-clinical-table1-before-after-values | yes | no |  | inspira-x:p-3, inspira-x:p-5 |
| inspira-x:f-p2-product-data-pack-sole-provenance | yes | unknown |  | inspira-x:p-1 |
| inspira-x:f-p2-product-no-code-demo-api | yes | no |  | inspira-x:p-1 |
| inspira-x:f-p2-product-no-raw-data | yes | no |  | inspira-x:p-1 |
| inspira-x:f-p2-product-patent-complementary-application | yes | no |  | inspira-x:p-4 |
| inspira-x:f-p2-product-patent-status-unverified | yes | no |  | inspira-x:p-4 |
| inspira-x:f-p2-product-patents-not-granted | yes | no |  | inspira-x:p-4 |
| inspira-x:f-p3-ecosystem-guide-doi-single-external-validation | yes | yes |  | inspira-x:p-2 |
| inspira-x:f-p3-ecosystem-guide-patent-0914-formal-exam-claimed | yes | no |  | inspira-x:p-4 |
| inspira-x:f-p3-ecosystem-guide-patent-1097-cabinet-corroborated | yes | no |  | inspira-x:p-4 |
| inspira-x:f-p4-overview-references-device-no-airflow-literature-not-applicable | yes | no |  | inspira-x:p-5 |
| inspira-x:f-p4-overview-references-no-source-supports-medical-number | yes | no |  | inspira-x:p-5 |
| inspira-x:f-p4-overview-references-verdict-article-validates-device-overstated | yes | no |  | inspira-x:p-3 |
| inspira-x:f-p6-literature-notes-santino2020-positive-effects-may | yes | no | 1 | inspira-x:p-11, inspira-x:p-5 |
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

## 10. Публичный бриф — что можно говорить наружу

### axionetic-art

- Согласно отчёту Art Basel & UBS Art Market Report 2026 (в изложении исследования), мировые продажи искусства в 2025 году составили $59,6 млрд, дилеры и галереи — $34,8 млрд, публичные аукционы — $20,7 млрд, только онлайн — $9,2 млрд, 41,5 млн сделок. — `axionetic-art:f-platform-market-2025-global-sales` · stated/E1 *(с оговоркой)*
- Art Basel & UBS 2026 (с. 153) в изложении исследования сообщает о продажах Sotheby's за 2025 год в $7,1 млрд (искусство $4,3 млрд плюс предметы роскоши $2,8 млрд) по данным компании; собственный релиз компании не получен. — `axionetic-art:f-platform-market-2025-sothebys` · stated/E1 *(с оговоркой)*

### hyperbolic-agricultural

- Исследование заключает, что контрольный и обработанный наборы надёжно различимы на уровне кадров по нескольким пиксельным каналам, но результат предварительный и не подтверждающий и не отделяет биологию обработки от различий образцов или сессий; это не доказательство эффекта обработки. — `hyperbolic-agricultural:f-pattern-embedding-conclusion-distinguishable-not-causal` · proven/E1 *(с оговоркой)*
