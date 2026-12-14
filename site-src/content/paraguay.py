"""Paraguay daily news (newest first). Procedure: site-src/paraguay-news-queue.md"""
from .b4_py_a import HOY_IPC, BCP_RATE, ABC_USD
from .b4_py_c import AHENDU_HOL
RDN_DEF = ("RDN: Ueno bank leaves a USD 1.95 billion deficit; new transfer of up to Gs 250 million per depositor (4 Dec 2026)", "https://www.rdn.com.py/2026/12/04/ueno-bank-deja-deficit-de-usd-1-950-millones-segun-el-bcp/")
RDN_MES = ("RDN: Ueno bank one month into resolution (3 Dec 2026)", "https://www.rdn.com.py/2026/12/03/ueno-bank-a-un-mes-del-inicio-de-la-resolucion/")

ARTICLES = [
{
"slug": "paraguay-ueno-bank-depositors-transfer-other-banks-december-2026",
"country": "paraguay", "type": "news", "date": "2026-12-06",
"sources": [RDN_DEF, RDN_MES],
"ru": {
"title": "Ueno bank: вкладчики получают остаток через другие банки, дефицит — 1,95 млрд долларов",
"desc": "Через месяц после начала санации Ueno bank Центробанк Парагвая оценил дефицит в 1,95 млрд долларов и начал передавать вклады другим банкам — до 250 млн гуарани на человека в первой волне. Что это значит для вкладчиков.",
"keywords": "Ueno bank, Ueno bank вклады, гарантия вкладов Парагвай, BCP Ueno, банк Парагвай новости, новости Парагвая, вклады Парагвай декабрь 2026",
"body": [
"Санация Ueno bank, одного из крупнейших банков Парагвая по числу клиентов, вошла в новую фазу. Как сообщает RDN, 3 декабря Центральный банк Парагвая (BCP) представил баланс исключения банка: дефицит составил около 1,95 млрд долларов, или примерно 12 трлн гуарани. Одновременно регулятор начал передавать вклады и «здоровые» кредиты Ueno другим банкам, чтобы вкладчики могли получить остаток своих денег.",
"## Что произошло",
"BCP начал процедуру санации 2 ноября: по данным регулятора, показатель достаточности капитала банка опустился ниже половины обязательного минимума. На сентябрь у Ueno было 2 807 978 вкладчиков и 17,2 трлн гуарани депозитов. После принятия закона № 7745 фонд гарантирования вкладов с 5 ноября выплатил аванс до 40 минимальных зарплат, то есть до 121,76 млн гуарани на человека, — всего около 3,9 трлн гуарани 1 812 348 получателям.",
"По словам члена совета BCP Фернандо Риваролы, в банке выявили «здоровые» активы на 9,5 трлн гуарани, около 1,52 млрд долларов. Их должно хватить на вклады частных лиц и компаний, а также на средства социального страхования IPS и пенсионных касс. Около 268 млн долларов государственных средств могут не вернуться. 3 декабря BCP получил предложения на 279 млн долларов за выставленные на торги активы и с 4 декабря запустил новую передачу — до 250 млн гуарани на человека. Те, кто уже получил аванс около 120 млн гуарани, в сумме могут вернуть до 370 млн. После второго тендера регулятор рассчитывает поднять покрытие до 5 млрд гуарани на вкладчика.",
"## Что изменилось для вкладчиков",
"Ранее планировалось доплатить из фонда оставшиеся 35 минимальных зарплат до полного лимита гарантии в 75 зарплат (228,3 млн гуарани). Теперь, как объяснили в BCP, эти деньги не выплачиваются напрямую: вклады вместе с кредитами переходят в банки-покупатели, и клиенты получают остаток уже там. Это может покрыть и суммы выше лимита гарантии. Сенат обсуждает закон о специальной стадии ликвидации до банкротства сроком 180 дней с возможностью продления.",
"## Что это значит для живущих в Парагвае",
"Если у вас был счёт в Ueno, проверьте уведомления о том, в какой банк переведён ваш вклад, и не передавайте данные карт и коды тем, кто звонит от имени банка: на фоне таких историй активизируются мошенники. Для всех остальных урок простой: гарантия покрывает до 75 минимальных зарплат на человека в одном банке, поэтому крупные суммы разумно распределять между несколькими банками. Подробнее о счетах, валюте и гарантии вкладов — в нашем гайде о банках Парагвая.",
],
},
"en": {
"title": "Ueno bank: depositors get their balance through other banks as the deficit hits USD 1.95 billion",
"desc": "A month into Ueno bank's resolution, Paraguay's central bank put the deficit at USD 1.95 billion and began moving deposits to other banks, up to 250 million guaraníes per person in the first wave. What it means for depositors.",
"keywords": "Ueno bank, Ueno bank deposits, Paraguay deposit guarantee, BCP Ueno, Paraguay bank news, Paraguay news, Paraguay deposits December 2026",
"body": [
"The resolution of Ueno bank, one of Paraguay's largest banks by number of customers, has entered a new phase. RDN reports that on 3 December the Central Bank of Paraguay (BCP) presented the bank's exclusion balance sheet, showing a deficit of about USD 1.95 billion, or roughly 12 trillion guaraníes. At the same time the regulator began transferring Ueno's deposits and performing loans to other banks so that depositors can recover the rest of their money.",
"## What happened",
"The BCP started the resolution on 2 November after the bank's capital adequacy ratio fell below half the required minimum. In September Ueno had 2,807,978 depositors and 17.2 trillion guaraníes in deposits. Under Law No. 7745, from 5 November the deposit guarantee fund paid an advance of up to 40 minimum wages, or 121.76 million guaraníes per person, about 3.9 trillion guaraníes in total to 1,812,348 recipients.",
"BCP board member Fernando Rivarola said sound assets worth 9.5 trillion guaraníes, about USD 1.52 billion, had been identified. They should cover deposits of individuals and companies as well as IPS social security and pension fund money. Around USD 268 million of public funds may not be recovered. On 3 December the BCP received bids of USD 279 million for assets put up for tender and from 4 December began a new transfer of up to 250 million guaraníes per person. Those who already received the advance of about 120 million could recover up to 370 million in total. After a second tender the regulator hopes to raise coverage to 5 billion guaraníes per depositor.",
"## What changed for depositors",
"The plan had been for the fund to pay the remaining 35 minimum wages up to the full guarantee of 75 wages (228.3 million guaraníes). The BCP has now explained that this money will not be paid directly: deposits move together with loans to the acquiring banks, and customers collect their balance there, which may also cover amounts above the guarantee. The Senate is debating a law creating a special 180-day liquidation stage before bankruptcy, extendable once.",
"## What it means for people living in Paraguay",
"If you had an account at Ueno, watch for notices about which bank your deposit has moved to, and never share card details or codes with callers claiming to be the bank: scammers thrive on stories like this. For everyone else the lesson is simple: the guarantee covers up to 75 minimum wages per person per bank, so it makes sense to spread large sums across several banks. Our Paraguay banking guide explains accounts, currency and the deposit guarantee in more detail.",
],
},
"related": ["paraguay-banks-money-guarani-dollars-2026", "paraguay-cost-of-living-asuncion-2026", "paraguay-safety-crime-emergency-numbers-2026", "paraguay-documents-apostille-cedula-2026", "moving-to-paraguay-step-by-step-plan"]
},
{
"slug": "paraguay-inflation-november-2026-dollar-6250-guaranies",
"country": "paraguay", "type": "news", "date": "2026-12-05",
"sources": [HOY_IPC, ABC_USD, BCP_RATE],
"ru": {
"title": "Инфляция в Парагвае в ноябре — 0,6%, доллар подешевел до 6250 гуарани",
"desc": "Цены в Парагвае в ноябре 2026 года выросли на 0,6%, годовая инфляция — 2,2%. Доллар закрыл неделю на 6250 гуарани в рознице и за год подешевел примерно на 11%. Что это значит для тех, кто получает доход в долларах.",
"keywords": "инфляция Парагвай, инфляция Парагвай ноябрь 2026, курс доллара Парагвай, гуарани доллар, курс BCP, цены в Парагвае, новости Парагвая",
"body": [
"Потребительские цены в Парагвае в ноябре 2026 года выросли на 0,6% за месяц. Как сообщает Diario HOY со ссылкой на Центральный банк Парагвая (BCP), годовая инфляция составила 2,2%, а с начала года цены выросли на 2,4%. Базовая инфляция, без самых волатильных товаров, — 1,3% в годовом выражении.",
"## Что происходит с ценами",
"Годовая инфляция остаётся ниже целевого ориентира BCP, и это одна из самых низких величин в регионе. Годовой показатель говорит о спокойной ценовой ситуации. Для сравнения: минимальная зарплата с 1 июля 2026 года — 3 044 000 гуарани, а проезд в автобусах Асунсьона весь год остаётся на уровне 2300 и 3400 гуарани.",
"## Доллар дешевеет",
"Одновременно продолжает дешеветь доллар. По данным ABC Color, 4 декабря он завершил неделю на отметке 6120 гуарани при покупке и 6250 при продаже в обменниках, а на межбанковском рынке — около 6341 гуарани. Справочный курс BCP в тот же день — 6312,61 гуарани. За год доллар подешевел примерно на 11%: год назад он стоил около 7060 гуарани.",
"## Что дальше",
"BCP публикует данные об инфляции в начале каждого месяца, а итоги 2026 года станут известны в начале января. Курс гуарани зависит от экспорта сои и электроэнергии, притока долларов и политики Центробанка, поэтому прогнозировать его на месяцы вперёд сложно. Справочный курс BCP обновляется каждый рабочий день.",
"## Почему это важно",
"Сильный гуарани сдерживает цены на импортные товары и топливо, и это одна из причин низкой инфляции. Но для тех, кто получает доход в долларах или евро, это означает, что жизнь в Парагвае в пересчёте на валюту за год заметно подорожала, хотя местные цены почти не изменились.",
"## Что это значит для живущих в Парагвае",
"Если ваш доход в валюте, а аренда и расходы в гуарани, пересчитайте бюджет: при курсе около 6250 тот же долларовый доход даёт примерно на десятую часть меньше гуарани, чем год назад. Не стоит менять крупные суммы сразу — менять частями удобнее и спокойнее. Арендные договоры в долларах при сильном гуарани выглядят дороже, поэтому при продлении стоит обсудить с хозяином цену в местной валюте. Подробнее о ценах и бюджете — в нашем гайде о стоимости жизни в Асунсьоне.",
],
},
"en": {
"title": "Paraguay inflation at 0.6% in November as the dollar slips to 6,250 guaraníes",
"desc": "Prices in Paraguay rose 0.6% in November 2026, with annual inflation at 2.2%. The dollar ended the week at 6,250 guaraníes retail and is about 11% cheaper than a year ago. What it means for people earning in dollars.",
"keywords": "Paraguay inflation, Paraguay inflation November 2026, dollar rate Paraguay, guarani dollar, BCP rate, prices in Paraguay, Paraguay news",
"body": [
"Consumer prices in Paraguay rose 0.6% month on month in November 2026. Diario HOY, citing the Central Bank of Paraguay (BCP), reports annual inflation of 2.2%, with prices up 2.4% since the start of the year. Core inflation, excluding the most volatile items, was 1.3% year on year.",
"## What is happening to prices",
"Annual inflation remains below the BCP's target and is among the lowest in the region. The annual figure points to calm prices. For comparison, the minimum wage since 1 July 2026 is 3,044,000 guaraníes, and Asunción bus fares stayed at 2,300 and 3,400 guaraníes all year.",
"## The dollar keeps falling",
"Meanwhile the dollar continues to weaken. ABC Color reports that on 4 December it ended the week at 6,120 guaraníes buying and 6,250 selling at exchange houses, and around 6,341 on the interbank market. The BCP reference rate that day was 6,312.61. Over the year the dollar has lost about 11%: a year earlier it was around 7,060 guaraníes.",
"## What comes next",
"The BCP publishes inflation data at the start of each month, and full-year 2026 figures will come in early January. The guaraní depends on soy and electricity exports, dollar inflows and central bank policy, so forecasting it months ahead is hard. The BCP reference rate is updated every working day.",
"## Why it matters",
"A strong guaraní restrains prices of imported goods and fuel, one reason inflation is low. But for those earning in dollars or euros, life in Paraguay has become noticeably more expensive in currency terms over the year, even though local prices have barely moved.",
"## What it means for people living in Paraguay",
"If your income is in foreign currency while rent and expenses are in guaraníes, recalculate your budget: at around 6,250, the same dollar income buys roughly a tenth fewer guaraníes than a year ago. Avoid converting large sums at once; changing money in parts is easier and calmer. Dollar-denominated leases look more expensive with a strong guaraní, so when renewing, discuss a price in local currency with your landlord. Our Asunción cost of living guide has more on prices and budgeting.",
],
},
"related": ["paraguay-cost-of-living-asuncion-2026", "paraguay-banks-money-guarani-dollars-2026", "paraguay-renting-apartment-asuncion-2026", "paraguay-where-to-live-asuncion-cities-2026", "moving-to-paraguay-step-by-step-plan"]
},
{
"slug": "paraguay-2027-public-holidays-calendar-long-weekends",
"country": "paraguay", "type": "news", "date": "2026-12-04",
"sources": [AHENDU_HOL],
"ru": {
"title": "Праздники Парагвая в 2027 году: 13 дат и всего несколько длинных выходных",
"desc": "В 2027 году в Парагвае 13 государственных праздников, включая новый — 20 июня, но шесть из них выпадают на выходные. Главные длинные уикенды — Страстная неделя 25–28 марта и День независимости 14–16 мая.",
"keywords": "праздники Парагвая 2027, выходные Парагвай 2027, feriados 2027 Paraguay, длинные выходные Парагвай, новости Парагвая, календарь 2027 Парагвай",
"body": [
"Парагвайцы уже планируют следующий год. По данным Ahendu, в 2027 году в стране будет 13 государственных праздников согласно закону 7544/2025. Закон добавил новую дату — 20 июня, день присяги Конституции. Но календарь 2027 года не самый щедрый: шесть праздников выпадают на субботу или воскресенье.",
"## Главные даты",
"Год начнётся с пятницы, 1 января, что даёт длинные выходные. 1 марта, в понедельник, — День героев. Великий четверг и Страстная пятница придутся на 25 и 26 марта, и это самые длинные выходные года — с 25 по 28 марта. День независимости отмечают 14 и 15 мая, в пятницу и субботу. Далее — 12 июня (День мира в Чако), 20 июня, 15 августа (основание Асунсьона), 29 сентября (битва при Бокероне), 8 декабря (Каакупе) и 25 декабря.",
"## Праздники в выходные",
"На выходные выпадают 1 мая, 15 мая, 12 июня, 20 июня, 15 августа и 25 декабря. Часть праздников по закону подвижна, и правительство может перенести их отдельным декретом. Кроме того, исполнительная власть вправе объявить до трёх дополнительных нерабочих дней в году — обычно для поддержки внутреннего туризма.",
"## Новый праздник 20 июня",
"Дата 20 июня связана с присягой Конституции 1992 года, действующей до сих пор. В 2027 году новый праздник впервые выпадает на воскресенье, поэтому дополнительного выходного он не даст, если правительство не перенесёт его. Работодателям и школам стоит заранее учесть все даты в графиках на следующий год.",
"## Работа в праздник",
"Тем, кто работает в официальный праздник, положена двойная оплата. По расчётам Ahendu, исходя из минимальной зарплаты, это не менее 234 154 гуарани за день.",
"## Что это значит для живущих в Парагвае",
"Страстная неделя и майские выходные — время массовых поездок к озеру Ипакарай, в Сан-Бернардино и Энкарнасьон, поэтому билеты на автобусы и жильё лучше бронировать заранее. Если у вас подходят сроки подачи документов в миграционную службу или продления резиденции, учтите, что в праздники учреждения и банки закрыты. 8 декабря трасса на Каакупе заполнена паломниками. Полный календарь с днями недели и советами — в нашем гайде о праздниках Парагвая 2027 года.",
],
},
"en": {
"title": "Paraguay's 2027 public holidays: 13 dates and only a few long weekends",
"desc": "Paraguay has 13 public holidays in 2027, including a new one on 20 June, but six fall on weekends. The main long weekends are Holy Week on 25–28 March and Independence on 14–16 May.",
"keywords": "Paraguay public holidays 2027, Paraguay holidays 2027, feriados 2027 Paraguay, long weekends Paraguay, Paraguay news, Paraguay calendar 2027",
"body": [
"Paraguayans are already planning next year. According to Ahendu, the country will have 13 public holidays in 2027 under Law 7544/2025. The law added a new date, 20 June, the day of the oath of the Constitution. But the 2027 calendar is not the most generous: six holidays fall on a Saturday or Sunday.",
"## Key dates",
"The year starts on Friday 1 January, giving a long weekend. Monday 1 March is Heroes' Day. Holy Thursday and Good Friday fall on 25 and 26 March, creating the longest weekend of the year, from 25 to 28 March. Independence is celebrated on 14 and 15 May, a Friday and Saturday. Then come 12 June (Chaco Peace Day), 20 June, 15 August (founding of Asunción), 29 September (battle of Boquerón), 8 December (Caacupé) and 25 December.",
"## Holidays on weekends",
"1 May, 15 May, 12 June, 20 June, 15 August and 25 December fall on weekends. Some holidays are movable by law, and the government may shift them by separate decree. The executive can also declare up to three extra non-working days a year, usually to support domestic tourism.",
"## The new 20 June holiday",
"The 20 June date marks the oath of the 1992 Constitution, still in force today. In 2027 the new holiday falls on a Sunday, so it will not give an extra day off unless the government moves it. Employers and schools should build all the dates into next year's schedules early.",
"## Working on a holiday",
"Those who work on an official holiday are entitled to double pay. Ahendu calculates that on the minimum wage this is at least 234,154 guaraníes for the day.",
"## What it means for people living in Paraguay",
"Holy Week and the May weekend bring mass trips to Lake Ypacaraí, San Bernardino and Encarnación, so book coaches and accommodation early. If migration filings or residence renewals are due, remember offices and banks close on holidays. On 8 December the road to Caacupé fills with pilgrims. Our Paraguay 2027 holidays guide has the full calendar with weekdays and tips.",
],
},
"related": ["paraguay-public-holidays-2027", "paraguay-travel-route-asuncion-missions-iguazu-2027", "paraguay-transport-buses-bolt-intercity-2026", "paraguay-documents-apostille-cedula-2026", "moving-to-paraguay-step-by-step-plan"]
},
]
IMG = {"paraguay-ueno-bank-depositors-transfer-other-banks-december-2026": "py-villamorra", "paraguay-inflation-november-2026-dollar-6250-guaranies": "py-lopez", "paraguay-2027-public-holidays-calendar-long-weekends": "py-panteon"}

from ._dec14_eve import PARAGUAY as _PY14E
ARTICLES.insert(0, _PY14E)
IMG[_PY14E["slug"]] = "py-villamorra"
