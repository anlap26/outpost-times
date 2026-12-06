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

ARTICLES = [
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
