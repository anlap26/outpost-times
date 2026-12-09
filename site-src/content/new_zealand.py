"""New Zealand daily news (ru + en). Queue and routine: site-src/nz-news-queue.md."""
from .nz_media import ALT
from .guides_nz_a import INZ_SMC_PRIO, INZ_SMC_MAR, INZ_SMC26
from .guides_nz_b import STATS_CPI, MPA_OCR
from .guides_nz_c import AT_CRL, CAB_MOTU, METRO_CHC
D = "2026-12-06"

AC41 = ("Immigration New Zealand: Amendment Circular 2026-41 (27 November 2026)", "https://www.immigration.govt.nz/assets/inz/documents/amendment-circulars/Amendment-Circular-2026-41.pdf")
NZIC_PRV = ("NZ Immigration Concepts: permanent residence eligibility changes for some investors", "https://www.new-zealand-immigration.com/news/permanent-residence-eligibility-changes-for-some-investors")
RNZ_ASB = ("RNZ: inflation will get worse before it improves, ASB warns (2 December 2026)", "https://www.rnz.co.nz/news/business/2934915/inflation-will-get-worse-before-it-improves-asb-warns")
B2B_ASB = ("B2B News: ASB tips 4.3% inflation and three OCR hikes to 3.5% (2 December 2026)", "https://b2bnews.co.nz/news/asb-tips-4-point-3-percent-inflation-and-three-ocr-hikes-to-3-point-5-percent/")
IVS = ("MBIE: International Visitor Survey, year ending September 2026, key highlights (1 December 2026)", "https://teic.mbie.govt.nz/assets/ivs/2026Q3%20IVS%20Top-line%20results.pdf")
MBIE_IVS = ("MBIE: International Visitor Survey (IVS)", "https://www.mbie.govt.nz/immigration-and-tourism/tourism-research-and-data/tourism-data-releases/international-visitor-survey-ivs")

D2 = "2026-12-07"
RNZ_AIP = ("RNZ: Immigration NZ reduces 'unacceptable risk' to integrity of golden visa rules (6 December 2026)", "https://www.rnz.co.nz/news/political/3038753/immigration-nz-reduces-unacceptable-risk-to-integrity-of-golden-visa-rules")
AC40 = ("Immigration New Zealand: Amendment Circular 2026-40 (Active Investor Plus: unacceptable risk, borrowed funds; effective 24 November 2026)", "https://www.immigration.govt.nz/assets/inz/documents/amendment-circulars/Amendment-Circular-2026-40.pdf")
AC42 = ("Immigration New Zealand: Amendment Circular 2026-42 (Active Investor Plus: build-to-rent via managed funds; effective 7 December 2026)", "https://www.immigration.govt.nz/assets/inz/documents/amendment-circulars/Amendment-Circular-2026-42.pdf")
QV_NOV = ("QV House Price Index, November 2026: housing market on track for fourth annual decline in five years (7 December 2026)", "https://www.qv.co.nz/news/qv-house-price-index-november-2026-housing-market-on-track-for-fourth-annual-decline-in-five-years/")
RNZ_QV = ("RNZ: House prices on track for fourth annual fall in five years (7 December 2026)", "https://www.rnz.co.nz/news/business/3061259/house-prices-on-track-for-fourth-annual-fall-in-five-years")
RNZ_WRIT = ("RNZ: Return of the writ: Electoral Commission signs off on final election result (7 December 2026)", "https://www.rnz.co.nz/news/political/3071065/return-of-the-writ-electoral-commission-signs-off-on-final-election-result")
ONE_WRIT = ("1News: Clock starts on new term with Parliament required to sit by January 14 (7 December 2026)", "https://www.1news.co.nz/2026/12/07/clock-starts-on-new-term-with-parliament-required-to-sit-by-january-18/")
RNZ_ACTING = ("RNZ: Christopher Luxon becomes acting Finance Minister (6 December 2026)", "https://www.rnz.co.nz/news/political/3039813/christopher-luxon-becomes-acting-finance-minister")
EMP_PH = ("Employment New Zealand: public holidays and anniversary dates 2026–2027", "https://www.employment.govt.nz/leave-and-holidays/public-holidays/public-holidays-and-anniversary-dates")
RNZ_PH = ("RNZ: When are the public holidays in 2027 and how can I make the most of my annual leave? (7 December 2026)", "https://www.rnz.co.nz/news/business/3060220/when-are-the-public-holidays-in-2027-and-how-can-i-make-the-most-of-my-annual-leave")

ARTICLES = [
{
"slug": "new-zealand-election-writ-returned-caretaker-government-december-2026",
"country": "new-zealand", "type": "news", "date": D2,
"sources": [RNZ_WRIT, ONE_WRIT, RNZ_ACTING],
"ru": {
"title": "Выборы в Новой Зеландии официально завершены: парламент соберётся до 14 января, правительства пока нет",
"desc": "7 декабря 2026 года Избирательная комиссия вернула предвыборный указ, утвердив состав парламента из 130 депутатов. Коалиционные переговоры продолжаются, страной руководит временное правительство, с 9 декабря у части министерств новые министры.",
"keywords": "выборы Новая Зеландия 2026, return of the writ, коалиционные переговоры, временное правительство Новой Зеландии, caretaker government, Кристофер Луксон, парламент Новой Зеландии, новости Новой Зеландии",
"body": [
"Избирательная комиссия Новой Зеландии 7 декабря вернула секретарю парламента (Clerk of the House) предвыборный указ — так называемый return of the writ. Это формальная, но важная процедура: она окончательно закрепляет, кто из кандидатов прошёл в парламент, и запускает отсчёт до первого заседания. Об этом сообщили RNZ и 1News.",
"## Почему так поздно",
"Указ должны были вернуть ещё 3 декабря, но Национальная партия запросила судебные пересчёты голосов в округах Уаирарапа и Гамильтон-Восток. Пересчёты результат не изменили: оба округа остались за лейбористами.",
"## Расклад сил",
"В 55-м парламенте 130 депутатов. Национальная партия получила 40 мест, лейбористы — 36, «Зелёные» — 17, ACT — 13, NZ First — 12, Opportunity — 7, Те Пати Маори — 5. Бывшая коалиция (National, ACT и NZ First) набрала 65 мест, на одно меньше нужного большинства в 66. Поэтому в переговорах участвует и Opportunity, которая прошла в парламент впервые. Лейбористы, «Зелёные» и Те Пати Маори вместе имеют 58 мест.",
"## Что дальше",
"По Конституционному акту парламент должен собраться не позже 14 января 2027 года. Дату официального открытия комиссия объявит позже. Если к этому сроку коалиция не будет сформирована, временное (caretaker) правительство просто продолжит работу.",
"Пять министров, не прошедших в парламент или ушедших из него, покидают посты в конце 8 декабря. С 9 декабря их 22 портфеля переходят к исполняющим обязанности министрам. Премьер-министр Кристофер Луксон временно сам возглавит министерство финансов вместо Николы Уиллис, жилищную политику возьмёт Тама Потака, транспорт — Джеймс Мигер, трудовые отношения — лидер ACT Дэвид Сеймур.",
"## Что это значит для живущих в Новой Зеландии",
"Временное правительство по сложившимся правилам не принимает крупных решений и не вводит новую политику. Поэтому в ближайшие недели не стоит ждать новых налоговых, визовых или жилищных реформ: действуют правила, которые уже объявлены. Иммиграционная служба INZ продолжает работать в обычном режиме, а изменения, опубликованные ранее с конкретной датой вступления в силу, остаются в силе. Граждане России, Украины и Беларуси, которые ждут решения по визе или резидентству, ничего дополнительно делать не должны. Предвыборные обещания партий — например, по налогам или иммиграции — станут реальностью только после того, как появится коалиционное соглашение, а затем законопроект или новые правила INZ.",
]},
"en": {
"title": "New Zealand's election is officially over: Parliament must meet by 14 January, but there is no government yet",
"desc": "On 7 December 2026 the Electoral Commission returned the writ, confirming a 130-seat Parliament. Coalition talks continue, a caretaker government stays in charge, and acting ministers take over 22 portfolios from 9 December.",
"keywords": "New Zealand election 2026, return of the writ, coalition talks, caretaker government New Zealand, Christopher Luxon acting Finance Minister, New Zealand Parliament, New Zealand news",
"body": [
"New Zealand's Electoral Commission returned the writ for the 2026 general election to the Clerk of the House of Representatives on 7 December. The step is formal but it matters: it locks in who has won a seat and starts the clock on the new Parliament, RNZ and 1News reported.",
"## Why it took longer",
"The writ was originally due back on 3 December, but National asked for judicial recounts in Wairarapa and Hamilton East. The recounts changed nothing: Labour kept both electorates.",
"## The numbers",
"The 55th Parliament has 130 MPs. National has 40, Labour 36, the Greens 17, ACT 13, New Zealand First 12, Opportunity seven and Te Pāti Māori five. The former coalition of National, ACT and NZ First holds 65 seats, one short of the 66 needed for a majority, so Opportunity, which has entered Parliament for the first time, is part of the talks. Labour, the Greens and Te Pāti Māori hold 58 seats together.",
"## What happens next",
"Under the Constitution Act, Parliament must meet no later than 14 January 2027. The Electoral Commission will announce the opening dates when they are known. If no deal is reached by then, the caretaker government simply carries on.",
"Five ministers who are leaving Parliament leave office at the end of 8 December, and their 22 portfolios pass to acting ministers from 9 December. Prime Minister Christopher Luxon takes Finance from Nicola Willis for now, Tama Potaka becomes Housing Minister, James Meager takes Transport and ACT leader David Seymour takes Workplace Relations and Safety.",
"## What it means for people living in New Zealand",
"By convention a caretaker government does not make significant decisions or bring in new policy. So don't expect new tax, visa or housing reforms in the coming weeks: the rules already announced still apply. Immigration New Zealand keeps working as usual, and changes that were published earlier with a set start date still take effect. Citizens of Russia, Ukraine and Belarus waiting on a visa or residence decision don't need to do anything differently. Campaign promises on tax or immigration only become real once there is a coalition agreement, followed by a bill or new INZ instructions.",
]},
"related": ["new-zealand-residence-permanent-resident-citizenship-2026", "new-zealand-skilled-migrant-category-points-2026", "new-zealand-work-visa-aewv-2026", "new-zealand-tax-ird-number-kiwisaver-2026", "new-zealand-cities-compared-auckland-wellington-christchurch-2026"]
},
{
"slug": "new-zealand-active-investor-plus-visa-sanctions-risk-test-build-to-rent",
"country": "new-zealand", "type": "news", "date": D2,
"sources": [RNZ_AIP, AC40, AC42],
"ru": {
"title": "«Золотая виза» Новой Зеландии: новый тест на риск, санкции и ограничения на заёмные деньги",
"desc": "Immigration New Zealand может отклонить заявку на инвесторскую визу Active Investor Plus, если деньги связаны с санкциями, мошенничеством или серьёзными преступлениями. Заёмные средства разрешены только в исключительных случаях, а с 7 декабря 2026 года можно инвестировать в build-to-rent.",
"keywords": "Active Investor Plus, золотая виза Новая Зеландия, инвесторская виза Новая Зеландия, санкции, Amendment Circular 2026-40, build-to-rent, резидентство через инвестиции, Immigration New Zealand",
"body": [
"Immigration New Zealand (INZ) ужесточила правила инвесторской визы Active Investor Plus, которую часто называют «золотой». Изменения закреплены в циркуляре Amendment Circular 2026-40 и действуют для заявлений с 24 ноября 2026 года. 6 декабря подробности рассказало RNZ.",
"## Новый тест на «неприемлемый риск»",
"Теперь специалист INZ обязан отклонить заявку, если считает, что выдача визы создаст неприемлемый риск для целостности иммиграционной системы. Проверка обязательна, если заявитель:",
"- получал доход или капитал от бизнеса в сфере индустрии развлечений для взрослых;",
"- владеет долей или получил капитал от лица, компании или актива под международными санкциями;",
"- был участником гражданских или уголовных дел о мошенничестве либо его ждёт экстрадиция;",
"- прямо или косвенно связан с правительством, режимом или группой, которые поддерживали или совершали серьёзные преступления, включая отмывание денег, военные преступления и грубые нарушения прав человека.",
"При этом INZ оценивает всю картину: как давно это было, насколько человек был вовлечён и что он сделал, чтобы риск устранить. Министерство бизнеса MBIE объяснило RNZ, что годовой обзор программы выявил «узкий пробел»: заявитель мог пройти проверку на благонадёжность, но всё равно вызывать опасения. Такие случаи, по словам ведомства, редки; ранее одобренные заявки задним числом не пересматривали.",
"## Заёмные деньги — только в исключительных случаях",
"Инвестор должен действительно продать заявленные активы, перевести деньги в страну и вложить их. Кредит допустим, только если обстоятельства вне его контроля сделали продажу активов невыгодной или невозможной, а займ взят в той же стране, где находятся активы. По данным RNZ, с апреля 2025 года подано 1021 заявление, больше всего из США, Китая и Гонконга.",
"## Build-to-rent с 7 декабря",
"По циркуляру 2026-42 с 7 декабря в категории Growth можно вкладывать через одобренные управляемые фонды в проекты строительства жилья под аренду (build-to-rent). Минимальная сумма в этой категории — 5 млн NZD.",
"## Что это значит для живущих в Новой Зеландии",
"Для большинства людей на рабочих или студенческих визах ничего не меняется: правила касаются только инвесторов. Тем, кто думает об Active Investor Plus, стоит заранее собрать доказательства законного происхождения денег. Гражданам России и Беларуси нужно учитывать отдельно: если капитал прямо или через компании связан с лицами или активами под санкциями, заявку могут отклонить, даже если формальная проверка на благонадёжность пройдена. Новая Зеландия ведёт собственный санкционный список по закону Russia Sanctions Act 2022. Перед подачей лучше проверить структуру активов с лицензированным иммиграционным консультантом.",
]},
"en": {
"title": "New Zealand's 'golden visa': a new risk test, sanctions checks and limits on borrowed money",
"desc": "Immigration New Zealand can now decline an Active Investor Plus application if the money is linked to sanctions, fraud or serious offences. Borrowed funds are allowed only in exceptional cases, and build-to-rent investments are accepted from 7 December 2026.",
"keywords": "Active Investor Plus visa, New Zealand golden visa, investor visa New Zealand, sanctions, Amendment Circular 2026-40, build-to-rent, residence by investment, Immigration New Zealand",
"body": [
"Immigration New Zealand (INZ) has tightened the rules for the Active Investor Plus visa, often called the golden visa. The changes are set out in Amendment Circular 2026-40 and apply from 24 November 2026. RNZ reported the details on 6 December.",
"## A new 'unacceptable risk' test",
"A business immigration specialist must now decline an application if granting it would create an unacceptable risk to the integrity of New Zealand's immigration laws or policies. The test must be applied when the applicant:",
"- has had an interest in, or money from, a business in the adult entertainment industry;",
"- holds an interest in, or has capital from, a person, entity or asset under international sanctions;",
"- has faced civil or criminal proceedings over fraud or impropriety, or faces pending extradition;",
"- has a direct or indirect link to a government, regime or group that has advocated for or committed serious offences, such as money laundering, war crimes or gross human rights abuses.",
"INZ looks at the whole picture: how long ago it happened, how involved the person was and what they have done since to deal with it. MBIE told RNZ that a 12-month review of the visa found a 'narrow gap': an applicant could pass the character checks and still raise wider concerns. Such cases are rare, it said, and approved applications have not been reassessed.",
"## Borrowed money only in genuine cases",
"Investors must genuinely intend to sell the nominated assets, transfer the money to New Zealand and invest it. Borrowing is acceptable only where circumstances outside their control make selling the assets no longer viable or practical, and the loan must come from the same country as the assets. RNZ says 1021 applications have been lodged since April 2025, most from the United States, China and Hong Kong.",
"## Build-to-rent from 7 December",
"Under Amendment Circular 2026-42, from 7 December Growth Category investors can put money into eligible build-to-rent housing developments through approved managed funds. The minimum in this category is NZD 5 million.",
"## What it means for people living in New Zealand",
"For most people on work or student visas nothing changes: the rules only affect investors. Anyone considering Active Investor Plus should gather evidence of the lawful source of their money early. Citizens of Russia and Belarus should take particular care: if capital is linked, directly or through companies, to sanctioned people or assets, the application can be declined even when the standard character checks are passed. New Zealand keeps its own sanctions list under the Russia Sanctions Act 2022. It is worth having a licensed immigration adviser review how your assets are held before you apply.",
]},
"related": ["new-zealand-residence-permanent-resident-citizenship-2026", "new-zealand-visa-requirements-russia-ukraine-belarus-2026", "new-zealand-skilled-migrant-category-points-2026", "new-zealand-bank-account-2026", "new-zealand-tax-ird-number-kiwisaver-2026"]
},
{
"slug": "new-zealand-house-prices-qv-november-2026-fourth-annual-fall",
"country": "new-zealand", "type": "news", "date": D2,
"sources": [QV_NOV, RNZ_QV],
"ru": {
"title": "Жильё в Новой Зеландии дешевеет четвёртый год из пяти: средний дом стоит 889 796 NZD",
"desc": "По индексу QV за ноябрь 2026 года средняя стоимость дома в Новой Зеландии упала на 2,2% с начала года. Сильнее всего подешевели Веллингтон и Окленд, а Инверкаргилл, Квинстаун, Данидин и Крайстчёрч подорожали.",
"keywords": "цены на жильё Новая Зеландия, QV House Price Index, недвижимость Новая Зеландия 2026, купить дом в Новой Зеландии, Окленд цены на дома, Веллингтон недвижимость, Крайстчёрч, ипотека Новая Зеландия",
"body": [
"Оценочная компания QV 7 декабря опубликовала индекс цен на жильё за ноябрь. За три месяца до конца ноября стоимость домов по стране снизилась в среднем на 0,6%. Средний дом в Новой Зеландии сейчас оценивается в 889 796 NZD — на 2,2%, или почти на 20 500 NZD, дешевле, чем в начале 2026 года. Если в декабре не случится резкого разворота, год станет четвёртым годом снижения за последние пять.",
"## Север и юг",
"Сильнее всего с начала года подешевело жильё в Веллингтоне — на 5,3%, в том числе на 1,3% за последний квартал. В Окленде цены на 4,3% ниже январских, средний дом стоит 1 151 954 NZD. В Гамильтоне — 773 927 NZD, минус 2,7% за год. Исключение на Северном острове — Тауранга, где цены всё ещё на 0,6% выше, чем в январе.",
"На Южном острове картина другая. В Инверкаргилле цены выросли на 4,5% с января, в Квинстауне — на 4%, в Данидине — на 3,2%, в Крайстчёрче — на 2,2%. Средний дом в Крайстчёрче стоит 808 705 NZD.",
"## Почему рынок стоит",
"Представитель QV Саймон Петерсен называет год «вялым»: покупатели не спешат, выбирают и торгуются. На рынок давят безработица, стоимость кредитов, изменения миграции и политическая неопределённость после выборов. Оценщик QV в Окленде Хью Робсон говорит, что там сейчас явный рынок покупателя, а дом продаётся в среднем около 44 дней. Петерсен добавил, что банки и страховщики всё внимательнее смотрят на риски природных катастроф, и покупателям приходится проверять, можно ли дом застраховать и взять под него ипотеку.",
"## Что это значит для живущих в Новой Зеландии",
"Тем, кто копит на первый дом, такой рынок выгоден: можно торговаться и не спешить. Но учитывайте ставки: 9 декабря Резервный банк объявит решение по OCR, и многие экономисты ждут повышения, что сделает ипотеку дороже. Покупать жильё в Новой Зеландии иностранцам в целом нельзя: право на это есть у граждан и у резидентов, которые живут в стране. Граждане России, Украины и Беларуси на рабочей визе чаще арендуют, и падение цен на покупку не означает автоматического снижения аренды. Перед покупкой закажите отчёт LIM в местном совете и проверьте страховку на землетрясения и наводнения.",
]},
"en": {
"title": "New Zealand house prices fall for the fourth year in five: the average home is worth NZD 889,796",
"desc": "QV's November 2026 index shows the average New Zealand home value down 2.2% since January. Wellington and Auckland fell furthest, while Invercargill, Queenstown, Dunedin and Christchurch gained.",
"keywords": "New Zealand house prices, QV House Price Index November 2026, New Zealand property market 2026, buying a house in New Zealand, Auckland house prices, Wellington property, Christchurch house prices, New Zealand mortgage",
"body": [
"Property valuer QV published its November house price index on 7 December. Values fell by an average of 0.6% nationally in the three months to the end of November. The average New Zealand home is now worth NZD 889,796, which is 2.2%, or almost NZD 20,500, less than at the start of 2026. Unless December brings a sharp turnaround, it will be the fourth year of falling values in the past five.",
"## North and south",
"Wellington has fallen furthest among the main centres this year, down 5.3%, including 1.3% this quarter. Auckland values are 4.3% lower than in January, with the average home at NZD 1,151,954. Hamilton sits at NZD 773,927, down 2.7% for the year. Tauranga is the North Island exception, still 0.6% higher than at the start of the year.",
"The South Island looks different. Invercargill is up 4.5% since January, Queenstown 4%, Dunedin 3.2% and Christchurch 2.2%. The average Christchurch home is worth NZD 808,705.",
"## Why the market is flat",
"QV spokesperson Simon Petersen called it a 'languid' year: buyers have taken their time, shopped around and negotiated. Higher unemployment, borrowing costs, changing migration and post-election political uncertainty all weigh on the market. Auckland valuer Hugh Robson said it is clearly a buyers' market there, with homes taking about 44 days to sell. Petersen added that lenders and insurers are paying closer attention to natural hazard risk, so buyers have to check whether a home can be insured and financed at all.",
"## What it means for people living in New Zealand",
"If you are saving for a first home, this market works in your favour: you can negotiate and take your time. Keep an eye on rates, though: the Reserve Bank announces its OCR decision on 9 December and many economists expect a rise, which would make mortgages dearer. Most overseas buyers cannot buy homes in New Zealand; citizens and residents who live here can. Citizens of Russia, Ukraine and Belarus on work visas usually rent, and falling sale prices do not automatically mean lower rents. Before buying, order a LIM report from the local council and check earthquake and flood insurance.",
]},
"related": ["new-zealand-renting-tenancy-rules-2026", "new-zealand-cost-of-living-by-city-2026", "new-zealand-cities-compared-auckland-wellington-christchurch-2026", "new-zealand-earthquakes-natural-hazards-safety-2026", "new-zealand-bank-account-2026"]
},
{
"slug": "new-zealand-public-holidays-2027-dates-annual-leave",
"country": "new-zealand", "type": "news", "date": D2,
"sources": [EMP_PH, RNZ_PH],
"ru": {
"title": "Праздники в Новой Зеландии в 2027 году: даты и как отдыхать 13 дней, потратив 5 дней отпуска",
"desc": "Полный список государственных праздников и региональных дней годовщин в Новой Зеландии на 2027 год, переносы выходных на Рождество и Новый год 2026–2027 и советы, как продлить отдых.",
"keywords": "праздники Новая Зеландия 2027, public holidays 2027 New Zealand, выходные Рождество Новая Зеландия, Anniversary Day, Matariki 2027, отпуск Новая Зеландия, школьные каникулы 2027, работа в Новой Зеландии",
"body": [
"Employment New Zealand опубликовала даты государственных праздников на 2027 год, а RNZ 7 декабря подсказало, как их совместить с отпуском. Ближайшие праздники — рождественские, и в этом году они выпадают на пятницу и субботу.",
"## Рождество и Новый год",
"Рождество, 25 декабря 2026 года, — пятница. День подарков (Boxing Day) 26 декабря приходится на субботу, поэтому тем, кто по субботам не работает, выходной переносится на понедельник, 28 декабря. Так же с Новым годом: 1 января 2027 года — пятница, а 2 января — суббота, и его выходной переносится на понедельник, 4 января. Если взять пять дней отпуска — 23, 24, 29, 30 и 31 декабря, — получится 13 дней отдыха подряд, с 23 декабря по 4 января, и выход на работу во вторник, 5 января.",
"## Основные даты 2027 года",
"- Новый год: 1 января (пт), 2 января — выходной 4 января (пн);",
"- День Вайтанги: 6 февраля (сб), выходной 8 февраля (пн);",
"- Страстная пятница и Пасхальный понедельник: 26 и 29 марта;",
"- День АНЗАК: 25 апреля (вс), выходной 26 апреля (пн);",
"- День рождения короля: 7 июня; Матарики: 25 июня; День труда: 25 октября;",
"- Рождество: 25 декабря (сб), выходной 27 декабря; День подарков: 26 декабря (вс), выходной 28 декабря.",
"На Пасху можно взять четыре дня отпуска — 30 и 31 марта, 1 и 2 апреля — и отдыхать 10 дней.",
"## Региональные дни годовщин",
"У каждого региона свой праздник (Anniversary Day): в Веллингтоне — 25 января, в Окленде, Нортленде и Нельсоне — 1 февраля, в Таранаки — 8 марта, в Отаго — 22 марта, в Саутленде — 30 марта, в Кентербери — 12 ноября. Выходной зависит от того, где вы работаете.",
"## Что это значит для живущих в Новой Зеландии",
"Если вы работаете в праздник, который для вас обычный рабочий день, закон требует оплаты минимум в полуторном размере и дополнительный выходной (alternative holiday). Новичкам на работе стоит знать, что отпуск — четыре недели в год — полагается после 12 месяцев у одного работодателя, поэтому длинные выходные лучше согласовать заранее. Граждане России, Украины и Беларуси на рабочей визе имеют те же трудовые права, что и местные работники. Летние школьные каникулы начинаются не позже 18 декабря, а первый семестр 2027 года стартует между 28 января и 3 февраля.",
]},
"en": {
"title": "New Zealand public holidays 2027: the dates, and how to get 13 days off for five days of leave",
"desc": "The full list of New Zealand public holidays and regional anniversary days for 2027, how Christmas and New Year 2026–27 are observed, and tips for stretching your annual leave.",
"keywords": "New Zealand public holidays 2027, anniversary days 2027, Christmas public holidays New Zealand, Matariki 2027, annual leave New Zealand, school holidays 2027, working in New Zealand",
"body": [
"Employment New Zealand has published the public holiday dates for 2027, and on 7 December RNZ set out how to combine them with annual leave. The first ones up are the Christmas holidays, which fall on a Friday and Saturday this year.",
"## Christmas and New Year",
"Christmas Day, 25 December 2026, is a Friday. Boxing Day on 26 December is a Saturday, so for people who don't normally work Saturdays it is observed on Monday 28 December. The same happens at New Year: 1 January 2027 is a Friday and 2 January a Saturday, observed on Monday 4 January. Take five days of annual leave, on 23 and 24 December and 29, 30 and 31 December, and you get 13 days off in a row, from 23 December to 4 January, back at work on Tuesday 5 January.",
"## The main dates in 2027",
"- New Year: 1 January (Fri), 2 January observed on 4 January (Mon);",
"- Waitangi Day: 6 February (Sat), observed on 8 February (Mon);",
"- Good Friday and Easter Monday: 26 and 29 March;",
"- Anzac Day: 25 April (Sun), observed on 26 April (Mon);",
"- King's Birthday: 7 June; Matariki: 25 June; Labour Day: 25 October;",
"- Christmas Day: 25 December (Sat), observed 27 December; Boxing Day: 26 December (Sun), observed 28 December.",
"At Easter, four days of leave on 30 and 31 March and 1 and 2 April give you 10 days off.",
"## Regional anniversary days",
"Each region has its own anniversary day: Wellington on 25 January; Auckland, Northland and Nelson on 1 February; Taranaki on 8 March; Otago on 22 March; Southland on 30 March; Canterbury on 12 November. Which one you get depends on where you work.",
"## What it means for people living in New Zealand",
"If you work on a public holiday that would otherwise be a working day for you, the law requires at least time and a half plus an alternative holiday (a day in lieu). If you are new in a job, note that the four weeks of annual leave become due after 12 months with the same employer, so agree long breaks with your manager early. Citizens of Russia, Ukraine and Belarus on work visas have the same employment rights as local workers. Summer school holidays start no later than 18 December, and Term 1 of 2027 begins between 28 January and 3 February.",
]},
"related": ["new-zealand-salaries-minimum-wage-2026", "new-zealand-job-search-cv-2026", "new-zealand-schools-kindergartens-2026", "new-zealand-when-to-go-seasons-2026", "new-zealand-campervan-freedom-camping-2026", "new-zealand-work-visa-aewv-2026"]
},
{
"slug": "new-zealand-skilled-migrant-prioritisation-change-30-november-2026",
"country": "new-zealand", "type": "news", "date": D,
"sources": [INZ_SMC_PRIO, INZ_SMC_MAR, INZ_SMC26],
"ru": {
"title": "Новая Зеландия изменила очередь заявлений Skilled Migrant: шесть баллов больше не дают приоритета",
"desc": "С 30 ноября 2026 года Immigration New Zealand перестала автоматически ускорять заявления на резидентство с шестью баллами за образование, регистрацию или доход. Приоритет сохраняют профессии Tier 1 из Зелёного списка.",
"keywords": "Skilled Migrant Category, SMC, резидентство Новая Зеландия, Immigration New Zealand, Зелёный список, Green List Tier 1, ВНЖ Новая Зеландия, новости Новой Зеландии",
"body": [
"Immigration New Zealand (INZ) 26 ноября объявила, что меняет порядок рассмотрения заявлений на резидентство по программе Skilled Migrant Category (SMC). Новые правила действуют с 30 ноября 2026 года.",
"## Что изменилось",
"До сих пор INZ в первую очередь рассматривала заявления, в которых заявитель получал шесть баллов за квалификацию, профессиональную регистрацию или доход не ниже трёх медианных зарплат. Теперь такой приоритет снят. Ускоренное рассмотрение сохраняется для профессий первого уровня (Tier 1) Зелёного списка — например, для врачей, практикующих медсестёр высшей квалификации и инженеров.",
"Остальные заявления INZ будет группировать по общему признаку — работодателю или профессии — и рассматривать пачками. Начали с групп из пяти и более заявлений в одной профессии.",
"## Почему",
"После реформы SMC 24 августа 2026 года, когда в программе появились пути через опыт работы и через рабочие и технические специальности, число заявлений выросло. По данным INZ, 44% заявлений по баллам подают люди, которые получают шесть баллов за новозеландскую магистерскую степень. Ведомство объясняет изменения желанием обрабатывать поток предсказуемее.",
"## Кого это касается",
"- тех, кто уже подал заявление SMC и рассчитывал на приоритет из-за шести баллов;",
"- выпускников новозеландских магистратур, которые планируют подаваться в ближайшие месяцы;",
"- работников профессий из Зелёного списка Tier 1 — для них почти ничего не меняется.",
"## Что это значит для живущих в Новой Зеландии",
"Если вы на рабочей визе и ждёте решения по SMC, закладывайте больше времени и следите за сроком текущей визы: при необходимости подавайте на продление заранее, не дожидаясь резидентства. Если ваша профессия есть в Tier 1 Зелёного списка, выгоднее идти этим путём. Граждане России, Украины и Беларуси подают на SMC на общих основаниях; отдельных правил по гражданству в этом объявлении нет. Подробнее о баллах и медиане 35 NZD в час — в нашем гайде по Skilled Migrant.",
]},
"en": {
"title": "New Zealand changes the Skilled Migrant queue: six points no longer mean priority",
"desc": "From 30 November 2026 Immigration New Zealand stopped automatically fast-tracking residence applications claiming six points for qualifications, registration or income. Green List Tier 1 occupations stay prioritised.",
"keywords": "Skilled Migrant Category, SMC, New Zealand residence, Immigration New Zealand, Green List Tier 1, SMC prioritisation, New Zealand immigration news",
"body": [
"Immigration New Zealand (INZ) announced on 26 November that it is changing the order in which it processes Skilled Migrant Category (SMC) residence applications. The new approach applies from 30 November 2026.",
"## What changed",
"Until now INZ processed first the applications where the applicant claimed six points for a qualification, occupational registration or income of at least three times the median wage. That priority has gone. Fast-tracking remains for Green List Tier 1 occupations, such as doctors, nurse practitioners and engineers.",
"INZ will group other applications by a shared feature, such as the employer or occupation, and process them in batches. It has started with groups of five or more applications in the same occupation.",
"## Why",
"After the SMC reform of 24 August 2026, which added work experience and trades and technician pathways, applications rose. INZ says 44% of points-based applications come from people claiming six points for a New Zealand master's degree. The agency says the change is about processing the flow more predictably.",
"## Who is affected",
"- people who have already applied under the SMC and expected priority because of six points;",
"- graduates of New Zealand master's programmes planning to apply in the coming months;",
"- workers in Green List Tier 1 occupations, for whom little changes.",
"## What it means for people living in New Zealand",
"If you are on a work visa waiting for an SMC decision, allow more time and watch your current visa expiry: apply for an extension early if needed rather than waiting for residence. If your occupation is on Green List Tier 1, that route is now the faster one. Citizens of Russia, Ukraine and Belarus apply under the SMC on the same terms as everyone else; the announcement contains no nationality-specific rules. See our Skilled Migrant guide for points and the NZD 35 median wage.",
]},
"related": ["new-zealand-skilled-migrant-category-points-2026", "new-zealand-green-list-in-demand-jobs-2026", "new-zealand-work-visa-aewv-2026", "new-zealand-residence-permanent-resident-citizenship-2026", "new-zealand-qualification-recognition-nzqa-2026"]
},
{
"slug": "new-zealand-permanent-resident-visa-investment-business-routes-suspended-2027",
"country": "new-zealand", "type": "news", "date": D,
"sources": [AC41, NZIC_PRV],
"ru": {
"title": "Новая Зеландия закроет два пути к бессрочной резидентской визе: через инвестиции и бизнес",
"desc": "С 30 мая 2027 года обладатели резидентской визы не смогут подтвердить связь со страной инвестициями или открытием бизнеса, чтобы получить Permanent Resident Visa. Остаются пути через время в стране и налоговое резидентство.",
"keywords": "Permanent Resident Visa, бессрочная резидентская виза Новая Зеландия, ПМЖ Новая Зеландия, Amendment Circular 2026-41, резидентство Новая Зеландия, Immigration New Zealand, новости Новой Зеландии",
"body": [
"Immigration New Zealand опубликовала 27 ноября циркуляр Amendment Circular 2026-41. Он меняет правила получения Permanent Resident Visa — бессрочной резидентской визы, которая снимает ограничения на выезд и въезд.",
"## Как это работает сейчас",
"Обычная резидентская виза даёт право жить и работать в стране, но с условиями поездок. Чтобы получить бессрочную визу, нужно держать резидентскую визу не меньше 24 месяцев и подтвердить «приверженность Новой Зеландии» (commitment to New Zealand) одним из пяти способов. Среди них — провести в стране не меньше 184 дней в каждом из двух последних годов, стать налоговым резидентом, а также вложить деньги в Новой Зеландии или открыть здесь бизнес.",
"## Что меняется",
"По тексту циркуляра, способы через инвестиции (RV2.5.10) и через открытие бизнеса (RV2.5.15) приостанавливаются с 30 мая 2027 года для тех, кто получил резидентство не по инвестиционным и бизнес-категориям. Часть изменений, связанных с переходным периодом, вступила в силу 30 ноября 2026 года. Для тех, кто планировал воспользоваться приостановленными путями и выполняет требования, предусмотрено продление условий поездок на 24 месяца или повторная резидентская виза.",
"Обладателей виз Migrant Investor, Active Investor Plus и Parent Retirement изменения не затрагивают: их оценивают по отдельному пункту RV2.10.",
"## Что это значит для живущих в Новой Зеландии",
"Если вы живёте в стране по резидентской визе и проводите здесь большую часть года, ничего не меняется: путь через 184 дня в году или налоговое резидентство остаётся. Тем, кто много времени проводит за рубежом и рассчитывал на путь через инвестиции или бизнес, стоит до 30 мая 2027 года обсудить варианты с лицензированным иммиграционным советником. Правила одинаковы для всех гражданств, включая граждан России, Украины и Беларуси.",
]},
"en": {
"title": "New Zealand to close two routes to the Permanent Resident Visa: investment and business",
"desc": "From 30 May 2027 resident visa holders will no longer be able to show commitment to New Zealand through an investment or a new business to get a Permanent Resident Visa. Routes based on time in the country and tax residence remain.",
"keywords": "Permanent Resident Visa, New Zealand PRV, New Zealand permanent residence, Amendment Circular 2026-41, New Zealand residence, Immigration New Zealand, New Zealand news",
"body": [
"Immigration New Zealand published Amendment Circular 2026-41 on 27 November. It changes the rules for the Permanent Resident Visa, which removes travel conditions from residence.",
"## How it works now",
"An ordinary resident visa lets you live and work in New Zealand, but with travel conditions. To get a Permanent Resident Visa you must have held a resident visa for at least 24 months and show commitment to New Zealand in one of five ways. These include spending at least 184 days in the country in each of the last two years, becoming tax resident, or investing in New Zealand or setting up a business here.",
"## What changes",
"According to the circular, the investment (RV2.5.10) and business establishment (RV2.5.15) pathways are suspended from 30 May 2027 for people granted residence other than under investment or business categories. Some transitional changes took effect on 30 November 2026. People who intended to use the suspended pathways and meet the requirements can get a 24-month extension of their travel conditions or a further resident visa.",
"Holders of Migrant Investor, Active Investor Plus and Parent Retirement visas are not affected: they are assessed under a separate provision, RV2.10.",
"## What it means for people living in New Zealand",
"If you live here on a resident visa and spend most of the year in the country, nothing changes: the 184-days-a-year and tax residence routes remain. Those who spend a lot of time overseas and were counting on the investment or business route should discuss options with a licensed immigration adviser before 30 May 2027. The rules are the same for every nationality, including citizens of Russia, Ukraine and Belarus.",
]},
"related": ["new-zealand-residence-permanent-resident-citizenship-2026", "new-zealand-skilled-migrant-category-points-2026", "new-zealand-partner-parent-family-visas-2026", "new-zealand-tax-ird-number-kiwisaver-2026", "new-zealand-visa-requirements-russia-ukraine-belarus-2026"]
},
{
"slug": "new-zealand-inflation-forecast-4-3-percent-ocr-hike-december-2026",
"country": "new-zealand", "type": "news", "date": D,
"sources": [STATS_CPI, RNZ_ASB, B2B_ASB, MPA_OCR],
"ru": {
"title": "Инфляция в Новой Зеландии может дойти до 4,3%: банки ждут повышения ставки 9 декабря",
"desc": "Банк ASB прогнозирует рост инфляции с 3,7% до 4,3% в декабрьском квартале из-за топлива и авиабилетов. Резервный банк объявит решение по ставке OCR 9 декабря; экономисты ждут повышения до 3%.",
"keywords": "инфляция Новая Зеландия, OCR, Резервный банк Новой Зеландии, ставка RBNZ декабрь 2026, цены на бензин Новая Зеландия, ипотека Новая Зеландия, курс новозеландского доллара, новости Новой Зеландии",
"body": [
"Экономисты банка ASB в обзоре Inflation Watch прогнозируют, что годовая инфляция в Новой Зеландии вырастет до 4,3% в декабрьском квартале. По данным Stats NZ, в сентябрьском квартале она составляла 3,7%. Об этом 2 декабря сообщили RNZ и B2B News.",
"## Откуда давление",
"Старший экономист ASB Марк Смит сказал RNZ, что основная причина — цены на топливо, а также, по оценке банка, подорожание авиабилетов. Новозеландский доллар находится на минимуме за 17 лет, что делает импорт дороже. При этом рост зарплат остаётся низким, а цены на жильё, по словам Смита, в этом году почти не разгоняли инфляцию. Если топливо подешевеет, к концу 2027 года инфляция может вернуться к 2%.",
"## Что с процентной ставкой",
"Резервный банк Новой Зеландии (RBNZ) объявит решение по официальной ставке OCR 9 декабря. Сейчас она равна 2,75%. ASB ожидает три повышения по 0,25 процентного пункта — в декабре, марте и июне — до 3,5%. Westpac, по данным NZ Adviser, тоже прогнозирует повышение до 3% на следующей неделе. Там же отмечается, что безработица в сентябрьском квартале выросла до 5,7%.",
"## Что это значит для живущих в Новой Зеландии",
"Если у вас ипотека с плавающей ставкой или фиксация скоро заканчивается, платежи, скорее всего, вырастут: банки обычно поднимают ставки вслед за OCR. Вкладчики, наоборот, могут получить чуть более высокие проценты. Тем, кто получает доход в евро или долларах США, слабый новозеландский доллар выгоден, а тем, кто переводит деньги за границу, — нет. Для бюджета учитывайте и топливо: в ноябре литр бензина стоил около 3,20 NZD. Как спланировать расходы, — в нашем гайде о стоимости жизни.",
]},
"en": {
"title": "New Zealand inflation could hit 4.3%: banks expect a rate hike on 9 December",
"desc": "ASB forecasts inflation rising from 3.7% to 4.3% in the December quarter on fuel and airfares. The Reserve Bank announces its OCR decision on 9 December, and economists expect a rise to 3%.",
"keywords": "New Zealand inflation, OCR, Reserve Bank of New Zealand, RBNZ December 2026, petrol prices New Zealand, mortgage rates New Zealand, New Zealand dollar, New Zealand news",
"body": [
"ASB economists forecast in their Inflation Watch report that New Zealand's annual inflation will rise to 4.3% in the December quarter. Stats NZ put it at 3.7% in the September quarter. RNZ and B2B News reported the forecast on 2 December.",
"## Where the pressure comes from",
"ASB senior economist Mark Smith told RNZ that fuel prices are the main cause, along with what the bank expects to be higher airfares. The New Zealand dollar is at a 17-year low, which makes imports dearer. Wage growth remains low, and housing, Smith said, did little to push inflation this year. If fuel prices ease, inflation could return to 2% by the end of 2027.",
"## The interest rate",
"The Reserve Bank of New Zealand (RBNZ) announces its Official Cash Rate decision on 9 December. The OCR is currently 2.75%. ASB expects three 25-basis-point rises, in December, March and June, to 3.5%. Westpac, NZ Adviser reports, also expects a rise to 3% next week. The same report notes unemployment rose to 5.7% in the September quarter.",
"## What it means for people living in New Zealand",
"If you have a floating mortgage or a fixed term ending soon, repayments are likely to rise: banks usually follow the OCR. Savers may get slightly better rates. A weak New Zealand dollar helps people earning in euros or US dollars, and hurts those sending money abroad. Budget for fuel too: petrol cost about NZD 3.20 a litre in November. Our cost of living guide helps you plan.",
]},
"related": ["new-zealand-cost-of-living-by-city-2026", "new-zealand-salaries-minimum-wage-2026", "new-zealand-bank-account-2026", "new-zealand-renting-tenancy-rules-2026", "new-zealand-buying-a-car-2026"]
},
{
"slug": "new-zealand-tourism-record-visitor-spend-14-4-billion-summer-2026",
"country": "new-zealand", "type": "news", "date": D,
"sources": [IVS, MBIE_IVS],
"ru": {
"title": "Туристы потратили в Новой Зеландии рекордные 14,4 млрд долларов: что ждать этим летом",
"desc": "По данным MBIE, за год до сентября 2026 года иностранные туристы потратили 14,4 млрд NZD (+18%), а число приездов выросло до 3,74 млн. Перед пиком сезона это значит дорогое жильё и раскупленные кемперы.",
"keywords": "туризм Новая Зеландия, туристы Новая Зеландия 2026, International Visitor Survey, сколько тратят туристы, сезон в Новой Зеландии, бронирование Новая Зеландия, новости Новой Зеландии",
"body": [
"Министерство бизнеса, инноваций и занятости (MBIE) 1 декабря опубликовало результаты International Visitor Survey за год, закончившийся в сентябре 2026 года. Иностранные туристы потратили в стране 14,4 млрд NZD — на 18% больше, чем годом ранее, а число приездов выросло на 9%, до 3,74 млн.",
"## Главные цифры",
"- туристы на отдыхе потратили 9,8 млрд NZD, на 28% больше;",
"- больше всех потратили австралийцы — 4,3 млрд NZD; гости из США и Азии — по 2,2 млрд, из Китая — 1,6 млрд (+35%);",
"- медианные расходы одного туриста — 3139 NZD, в день — 330 NZD;",
"- больше всего денег уходит на жильё (3,9 млрд), рестораны (2,1 млрд) и аренду машин (1,8 млрд);",
"- средняя поездка сократилась с 10 до 9 дней; дольше всех остаются немцы (27 дней) и другие европейцы (21 день).",
"Туризм остаётся второй по величине экспортной отраслью страны: по данным MBIE, он уступает только молочной продукции (24,3 млрд NZD) и опережает мясо (12,2 млрд NZD).",
"## Что это значит для живущих в Новой Зеландии",
"Для жителей рост туризма — это работа: в отелях, ресторанах, прокате и экскурсиях в сезон нужны люди, особенно в Куинстауне и на Южном острове. Но и конкуренция за жильё в туристических городах выше. Для тех, кто собирается приехать этим летом, вывод простой: бронируйте как можно раньше. Кемперы, паромы через пролив Кука, Хоббитон и жильё в Куинстауне и Текапо на декабрь–февраль раскупаются за месяцы. Если даты гибкие, рассмотрите март или ноябрь: погода ещё хорошая, а цены ниже. Граждане России, Украины и Беларуси должны заранее получить гостевую визу, а граждане безвизовых стран — NZeTA и оплатить сбор IVL 100 NZD.",
]},
"en": {
"title": "Visitors spent a record NZD 14.4 billion in New Zealand: what to expect this summer",
"desc": "MBIE data show international visitors spent NZD 14.4 billion (+18%) in the year to September 2026, with arrivals up to 3.74 million. Ahead of peak season, that means pricey accommodation and booked-out campervans.",
"keywords": "New Zealand tourism, visitors New Zealand 2026, International Visitor Survey, tourist spending New Zealand, New Zealand travel season, booking New Zealand, New Zealand news",
"body": [
"The Ministry of Business, Innovation and Employment (MBIE) published International Visitor Survey results for the year to September 2026 on 1 December. International visitors spent NZD 14.4 billion, 18% more than a year earlier, and arrivals grew 9% to 3.74 million.",
"## Key figures",
"- holiday visitors spent NZD 9.8 billion, up 28%;",
"- Australians spent the most at NZD 4.3 billion; visitors from the US and Asia spent NZD 2.2 billion each, and from China NZD 1.6 billion (+35%);",
"- median spend per visitor was NZD 3,139, and NZD 330 per day;",
"- most money went on accommodation (NZD 3.9 billion), eating out (NZD 2.1 billion) and car rental (NZD 1.8 billion);",
"- the median stay fell from 10 to 9 days; Germans stay longest (27 days), followed by other Europeans (21 days).",
"Tourism remains the country's second-largest export earner: MBIE says only dairy (NZD 24.3 billion) earns more, ahead of meat (NZD 12.2 billion).",
"## What it means for people living in New Zealand",
"For residents, growing tourism means jobs: hotels, restaurants, rentals and tours need staff in season, especially in Queenstown and on the South Island. But competition for housing in tourist towns is higher too. For anyone planning to visit this summer, the message is simple: book as early as you can. Campervans, Cook Strait ferries, Hobbiton and accommodation in Queenstown and Tekapo for December–February sell out months ahead. If your dates are flexible, consider March or November, when the weather is still good and prices lower. Citizens of Russia, Ukraine and Belarus need a visitor visa in advance; citizens of visa waiver countries need an NZeTA and the NZD 100 IVL.",
]},
"related": ["new-zealand-when-to-go-seasons-2026", "new-zealand-travel-budget-2026", "new-zealand-campervan-freedom-camping-2026", "new-zealand-queenstown-activities-2026", "new-zealand-visitor-visa-how-to-apply-2026"]
},
{
"slug": "auckland-city-rail-link-five-million-trips-motu-move-christchurch",
"country": "new-zealand", "type": "news", "date": D,
"sources": [AT_CRL, METRO_CHC, CAB_MOTU],
"ru": {
"title": "City Rail Link в Окленде перевёз 5 млн пассажиров, а Крайстчёрч полностью перешёл на Motu Move",
"desc": "За 75 дней после открытия подземной линии City Rail Link поездок на электричках в Окленде стало на 64% больше. В Крайстчёрче с 23 ноября не принимают Metrocard и наличные: платят картой Motu Move или банковской картой.",
"keywords": "City Rail Link, электрички Окленд, Auckland Transport, Motu Move, Metrocard Крайстчёрч, общественный транспорт Новая Зеландия, AT HOP, новости Новой Зеландии",
"body": [
"Общественный транспорт двух крупнейших городов Новой Зеландии в конце 2026 года сильно изменился.",
"## Окленд: City Rail Link",
"Подземная линия City Rail Link длиной 3,45 км под центром Окленда открылась для пассажиров 13 сентября 2026 года, после десяти лет строительства. Auckland Transport (AT) сообщила, что 26 ноября, через 75 дней после открытия, число поездок на электричках достигло 5 миллионов. Это на 64,1% больше, чем годом ранее, и на 13% выше прежнего рекорда 2019 года. Новая линия связала центр с остальной сетью сквозными маршрутами, и поездки через центр стали заметно быстрее.",
"## Крайстчёрч: прощай, Metrocard",
"В Кентербери переход на новую национальную систему оплаты Motu Move завершён. По данным Environment Canterbury, карту Metrocard и наличные в автобусах Metro перестали принимать 23 ноября 2026 года. Теперь платят предоплаченной картой Motu Move, бесконтактной банковской картой или телефоном. Для льготных тарифов — детей 5–18 лет, студентов и пенсионеров с Gold Card — нужно завести аккаунт Motu Move и привязать льготу к одному способу оплаты.",
"## Что дальше",
"Citizens Advice Bureau пишет, что Motu Move внедряется по регионам; Веллингтон должен перейти в 2027 году, а последними, в конце 2027 года, — Гисборн, Нортленд, Уаикато и Окленд. До этого в Окленде продолжает работать AT HOP.",
"## Что это значит для живущих в Новой Зеландии",
"В Окленде электрички через центр стали реальной альтернативой машине, и это стоит учесть при выборе района для аренды: жильё рядом со станциями становится удобнее. В Крайстчёрче, если у вас остались деньги на старой Metrocard, узнайте у Environment Canterbury, как вернуть остаток. Туристам проще всего платить бесконтактной картой. Подробнее о транспорте — в нашем гайде.",
]},
"en": {
"title": "Auckland's City Rail Link hits 5 million trips as Christchurch fully switches to Motu Move",
"desc": "In the 75 days after the underground City Rail Link opened, Auckland rail trips rose 64% on a year earlier. In Christchurch the Metrocard and cash have not been accepted since 23 November: passengers pay with Motu Move or a bank card.",
"keywords": "City Rail Link, Auckland trains, Auckland Transport, Motu Move, Metrocard Christchurch, public transport New Zealand, AT HOP, New Zealand news",
"body": [
"Public transport in New Zealand's two biggest cities changed significantly in late 2026.",
"## Auckland: the City Rail Link",
"The 3.45 km underground City Rail Link beneath central Auckland opened to passengers on 13 September 2026 after a decade of construction. Auckland Transport (AT) said rail trips reached five million on 26 November, 75 days after opening. That is 64.1% more than a year earlier and 13% above the previous record set in 2019. The new line connects the city centre with the rest of the network through cross-town routes, making trips through the centre noticeably faster.",
"## Christchurch: goodbye Metrocard",
"Canterbury has completed its move to the new national payment system, Motu Move. Environment Canterbury says the Metrocard and cash stopped being accepted on Metro buses on 23 November 2026. Passengers now pay with a prepaid Motu Move card, a contactless bank card or a phone. Concession fares, for children 5–18, students and Gold Card holders, require a Motu Move account with the concession linked to one payment method.",
"## What comes next",
"Citizens Advice Bureau says Motu Move is rolling out region by region; Wellington is due to switch in 2027, and the last regions, Gisborne, Northland, Waikato and Auckland, in late 2027. Until then AT HOP keeps working in Auckland.",
"## What it means for people living in New Zealand",
"In Auckland, trains through the centre are now a real alternative to driving, which is worth considering when choosing a suburb to rent in: homes near stations become more convenient. In Christchurch, if you still have money on an old Metrocard, ask Environment Canterbury how to get the balance back. For tourists, a contactless card is the easiest way to pay. See our transport guide for more.",
]},
"related": ["new-zealand-public-transport-2026", "new-zealand-cities-compared-auckland-wellington-christchurch-2026", "new-zealand-renting-tenancy-rules-2026", "new-zealand-first-weeks-checklist-2026", "new-zealand-cost-of-living-by-city-2026"]
},
]
IMG = {
 "new-zealand-election-writ-returned-caretaker-government-december-2026": "nz-beehive",
 "new-zealand-active-investor-plus-visa-sanctions-risk-test-build-to-rent": "nz-auckland",
 "new-zealand-house-prices-qv-november-2026-fourth-annual-fall": "nz-auckland-houses",
 "new-zealand-public-holidays-2027-dates-annual-leave": "nz-cathedral-cove",
 "new-zealand-skilled-migrant-prioritisation-change-30-november-2026": "nz-beehive",
 "new-zealand-permanent-resident-visa-investment-business-routes-suspended-2027": "nz-wellington",
 "new-zealand-inflation-forecast-4-3-percent-ocr-hike-december-2026": "nz-supermarket",
 "new-zealand-tourism-record-visitor-spend-14-4-billion-summer-2026": "nz-queenstown",
 "auckland-city-rail-link-five-million-trips-motu-move-christchurch": "nz-train",
}

# Practical "what to check" paragraphs, appended to the end of each news body.
_EXTRA = {
"new-zealand-skilled-migrant-prioritisation-change-30-november-2026": (
"Что проверить сейчас: откройте страницу Skilled Migrant Category на сайте INZ и посмотрите, входит ли ваша профессия в Tier 1 Зелёного списка. Если заявление уже подано, пересчитывать баллы не нужно: меняется очерёдность рассмотрения, а не сами требования. Следите за сроками на странице processing times и держите контакты в актуальном состоянии, чтобы не пропустить запрос INZ.",
"What to check now: open the Skilled Migrant Category page on the INZ website and see whether your occupation is on Green List Tier 1. If you have already applied, there is no need to recalculate points: the processing order changes, not the requirements."),
"new-zealand-permanent-resident-visa-investment-business-routes-suspended-2027": (
"Что проверить сейчас: посмотрите в своей визе дату окончания условий поездок (travel conditions) и посчитайте, сколько дней вы провели в стране за каждый из последних двух лет. Если до 184 дней не хватает, а налоговым резидентом вы не являетесь, подготовьте документы заранее и не откладывайте разговор с советником на весну 2027 года.",
"What to check now: find the expiry date of the travel conditions on your visa and count the days you spent in the country in each of the last two years. If you fall short of 184 days and are not a tax resident, get your documents ready early rather than leaving it to spring 2027."),
"new-zealand-inflation-forecast-4-3-percent-ocr-hike-december-2026": (
"Что сделать до 9 декабря: если фиксация ипотеки заканчивается в ближайшие месяцы, спросите у банка или ипотечного брокера текущие ставки на разные сроки и сравните варианты. Проверьте и свой бюджет на транспорт: при дорогом топливе общественный транспорт или совместные поездки на работу заметно экономят. Решение RBNZ публикуется на сайте rbnz.govt.nz в 14:00 по новозеландскому времени.",
"What to do before 9 December: if your mortgage fixed term ends in the coming months, ask your bank or a mortgage adviser for current rates on different terms and compare the options. Check your transport budget too: with fuel this expensive, public transport or car-pooling to work saves real money. The RBNZ publishes its decision on rbnz.govt.nz at 2pm New Zealand time."),
"new-zealand-tourism-record-visitor-spend-14-4-billion-summer-2026": (
"Что проверить перед поездкой: срок действия паспорта, визу или NZeTA, страховку с покрытием аренды машины и правила биобезопасности — еду, обувь с землёй и походное снаряжение нужно декларировать. Бронируя кемпер, читайте условия отмены: в пик сезона многие компании берут невозвратную предоплату.",
"Before you travel, check your passport validity, visa or NZeTA, insurance that covers a rental car, and the biosecurity rules: food, muddy shoes and hiking gear must be declared. When booking a campervan, read the cancellation terms, as many companies take a non-refundable deposit in peak season."),
"auckland-city-rail-link-five-million-trips-motu-move-christchurch": (
"Что сделать сейчас: в Окленде зарегистрируйте карту AT HOP онлайн — так при потере можно сохранить баланс. В Крайстчёрче, если вы получаете льготный тариф, заведите аккаунт Motu Move и привяжите к нему льготу и способ оплаты, иначе будете платить полную цену. Перед поездкой в другой регион проверьте, какая там система оплаты.",
"What to do now: in Auckland, register your AT HOP card online so you can keep the balance if you lose it. In Christchurch, if you get a concession fare, set up a Motu Move account and link the concession and a payment method, or you will pay the full fare."),
}
for _a in ARTICLES:
    if _a["slug"] in _EXTRA:
        _r, _e = _EXTRA[_a["slug"]]
        _a["ru"]["body"].append(_r)
        _a["en"]["body"].append(_e)
from ._dec9 import NZ
ARTICLES.insert(0, NZ)
IMG[NZ["slug"]] = "nz-wellington"
