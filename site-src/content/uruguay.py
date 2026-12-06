"""Uruguay daily news (newest first). Procedure: site-src/uruguay-news-queue.md"""
from .b4_uy_c import MP_HOL, MTSS_HOL, OBS_SUB, IM_BUS
AMB = ("Ámbito Uruguay: the dollar beats its annual record at UYU 41.233 (4 Dec 2026)", "https://www.ambito.com/uruguay/el-dolar-aumento-y-volvio-batir-su-record-anual-n6352755")
BCU = ("Cambio Uruguay: BCU reference dollar rate history", "https://cambio-uruguay.com/historico/bcu/usd")

ARTICLES = [
{
"slug": "uruguay-dollar-annual-record-41-pesos-december-2026",
"country": "uruguay", "type": "news", "date": "2026-12-06",
"sources": [AMB, BCU],
"ru": {
"title": "Доллар в Уругвае обновил годовой максимум: 41,23 песо",
"desc": "4 декабря 2026 года справочный курс Центробанка Уругвая вырос до 41,233 песо за доллар — новый максимум года. С начала года доллар подорожал на 5,61%. Что это значит для тех, кто получает доход в валюте и платит аренду в песо.",
"keywords": "курс доллара Уругвай, доллар песо Уругвай декабрь 2026, курс BCU, обменный курс Монтевидео, новости Уругвая, доллар рекорд Уругвай",
"body": [
"Доллар в Уругвае завершил неделю новым годовым максимумом. По данным Центрального банка Уругвая (BCU), в пятницу, 4 декабря, справочный курс вырос на 0,29% и составил 41,233 песо за доллар. Как пишет Ámbito, с начала месяца доллар подорожал на 1,10%, а с начала года — на 5,61%.",
"## Что произошло",
"На Электронной бирже Уругвая (Bevsa) доллар закрылся на отметке 41,180 песо; минимум дня составил 41,150, максимум — 41,350 песо, объём торгов превысил 21,5 миллиона долларов. Курс впервые в этом году поднялся выше 41 песо после 115 торговых дней подряд выше 40. В обменной таблице государственного банка BROU наличный доллар продавали по 42,40 песо и покупали по 40,20, а в приложении eBROU — по 41,90 и 40,70 соответственно.",
"## Почему это важно",
"Уругвайская экономика частично долларизирована: недвижимость и автомобили продаются в долларах, а зарплаты, большинство цен и коммунальные платежи — в песо. Поэтому движение курса напрямую влияет на бюджет тех, кто живёт в стране на доход в валюте. При этом колебания в Уругвае плавные: здесь нет валютного контроля и «параллельного» курса, как в соседней Аргентине, а инфляция остаётся умеренной.",
"## Что это значит для живущих в Уругвае",
"Если вы получаете доход в долларах или евро и платите аренду в песо, более дорогой доллар немного удешевляет вашу жизнь в Уругвае. Обратная ситуация — у тех, кто зарабатывает в песо и платит аренду, указанную в долларах. При обмене сравнивайте курс в приложении банка, обменных пунктах и таблице BROU: разница между покупкой и продажей наличных достигает двух песо за доллар, а в приложении она меньше. Пошлины за резиденцию и другие сборы считаются в индексируемых единицах UI и от курса доллара напрямую не зависят. Крупные покупки в долларах — например, автомобиль или депозит за квартиру — выгоднее планировать с учётом текущего курса, но угадывать его движение никто не может, поэтому не откладывайте обязательные платежи в надежде на «удачный» день. Подробнее о том, как устроены деньги и банки в Уругвае, — в нашем гайде.",
],
},
"en": {
"title": "Uruguay's dollar hits a new annual high of 41.23 pesos",
"desc": "On 4 December 2026 the Central Bank of Uruguay's reference rate rose to 41.233 pesos per dollar, a new high for the year. The dollar is up 5.61% since January. What it means for people earning in foreign currency and paying rent in pesos.",
"keywords": "Uruguay dollar rate, dollar peso Uruguay December 2026, BCU exchange rate, Montevideo exchange rate, Uruguay news, dollar record Uruguay",
"body": [
"The dollar in Uruguay ended the week at a new annual high. According to the Central Bank of Uruguay (BCU), the reference rate rose 0.29% on Friday 4 December to 41.233 pesos per dollar. As Ámbito reports, the dollar is up 1.10% since the start of the month and 5.61% since the start of the year.",
"## What happened",
"On the Electronic Stock Exchange of Uruguay (Bevsa) the dollar closed at 41.180 pesos, with a daily low of 41.150 and a high of 41.350, and turnover above 21.5 million dollars. The rate rose above 41 pesos for the first time this year after 115 consecutive trading days above 40. On state bank BROU's board, cash dollars sold at 42.40 pesos and were bought at 40.20, while in the eBROU app the rates were 41.90 and 40.70.",
"## Why it matters",
"Uruguay's economy is partly dollarised: property and cars are sold in dollars, while wages, most prices and utility bills are in pesos. So exchange rate moves directly affect the budget of anyone living in the country on foreign income. Movements in Uruguay are gradual, though: there are no currency controls or parallel rate like in neighbouring Argentina, and inflation remains moderate.",
"## What it means for people living in Uruguay",
"If you earn in dollars or euros and pay rent in pesos, a stronger dollar makes life in Uruguay slightly cheaper. The reverse applies to those earning pesos and paying rent priced in dollars. When changing money, compare your bank app, exchange offices and the BROU board: the gap between buying and selling cash can reach two pesos per dollar, and it is narrower in the app. Residence fees and other charges are set in UI indexed units and do not depend directly on the dollar. Plan large dollar purchases, such as a car or a rental deposit, with the current rate in mind, but nobody can predict its moves, so do not delay required payments hoping for a lucky day. Our guide explains how money and banks work in Uruguay.",
],
},
"related": ["uruguay-banks-money-dollars-cards-2026", "uruguay-cost-of-living-montevideo-2026", "uruguay-renting-apartment-montevideo-2026", "uruguay-residence-permit-permanent-nomad-2026", "moving-to-uruguay-step-by-step-plan"]
},
{
"slug": "uruguay-suburban-bus-fares-december-2026-cash-surcharge-2027",
"country": "uruguay", "type": "news", "date": "2026-12-06",
"sources": [OBS_SUB, IM_BUS],
"ru": {
"title": "Пригородные автобусы в Уругвае подорожали на 3,09%, а с марта 2027 года за наличные будет надбавка 5%",
"desc": "С 1 декабря 2026 года тарифы пригородных автобусов в Уругвае выросли на 3,09%, а с 1 марта 2027 года пассажиры, оплачивающие проезд наличными, будут платить на 5% больше. Новые цены и как сэкономить с картой STM.",
"keywords": "пригородный автобус Уругвай тариф, проезд Монтевидео декабрь 2026, карта STM, надбавка за наличные автобус, транспорт Уругвай новости, Канелонес автобус",
"body": [
"С 1 декабря 2026 года в Уругвае подорожали пригородные автобусы. Как сообщает El Observador, Национальное управление транспорта Министерства транспорта и общественных работ (MTOP) утвердило повышение тарифов на 3,09% для регулярных пригородных линий. Кроме того, резолюция вводит новое правило: с 1 марта 2027 года проезд за наличные будет стоить на 5% дороже базового тарифа.",
"## Новые цены",
"Так называемый «Защищённый маршрут Монтевидео» (Viaje Protección Montevideo), который охватывает часть поездок в столичной агломерации, теперь стоит 89 песо, а периферийный билет — 61 песо. Минимальный тариф для пенсионеров по декрету 371/018 составляет 47 песо — 77% стоимости поездки до восьми километров. Минимальная цена абонементных билетов — 51 песо для поездок вне Монтевидео и 52 песо для маршрутов, которые начинаются или заканчиваются в столице. Для поездок, пересекающих границу департамента, тариф рассчитывается по системе колец.",
"## Надбавка за наличные",
"С 1 марта 2027 года пассажиры, которые платят наличными, будут доплачивать 5% к базовому тарифу, а при оплате электронными средствами цена останется прежней. По словам властей, цель — стимулировать использование карты Столичной транспортной системы (STM) и постепенно убрать наличные из автобусов. Городские автобусы Монтевидео эта резолюция не затрагивает: там с 5 января 2026 года действуют тарифы Интенденции — 52 песо по карте STM и 64 песо наличными.",
"## Что это значит для живущих в Уругвае",
"Если вы живёте в пригородах — Сьюдад-де-ла-Коста, Атлантиде, Лас-Пьедрас или Сан-Хосе — и ездите в Монтевидео, повышение заметно скажется на месячном бюджете при ежедневных поездках. Оформите карту STM до марта, чтобы избежать надбавки: её выдают в пунктах обслуживания и пополняют в сетях Abitab и RedPagos. Карта выгодна и в городе: поездка по ней на 12 песо дешевле, чем за наличные. При выборе жилья в пригороде заранее посчитайте расходы на дорогу: экономия на аренде может частично уйти на транспорт. Для тех, кто платит наличными по привычке или из-за отсутствия cédula, карта STM доступна и без персонализации — достаточно купить её и пополнить. Подробнее о транспорте и районах — в наших гайдах.",
],
},
"en": {
"title": "Uruguay's suburban buses rise 3.09%, with a 5% cash surcharge from March 2027",
"desc": "From 1 December 2026 suburban bus fares in Uruguay rose 3.09%, and from 1 March 2027 passengers paying cash will pay 5% more. The new prices and how to save with an STM card.",
"keywords": "suburban bus fare Uruguay, Montevideo fares December 2026, STM card, cash surcharge bus, Uruguay transport news, Canelones bus",
"body": [
"Suburban buses in Uruguay became more expensive on 1 December 2026. As El Observador reports, the National Transport Directorate of the Ministry of Transport and Public Works (MTOP) approved a 3.09% fare rise for regular suburban lines. The resolution also introduces a new rule: from 1 March 2027, paying cash will cost 5% more than the base fare.",
"## The new prices",
"The so-called Montevideo Protection Trip (Viaje Protección Montevideo), which covers some journeys in the metropolitan area, now costs 89 pesos, and the peripheral ticket 61 pesos. The minimum fare for pensioners under Decree 371/018 is 47 pesos, 77% of the price of a trip of up to eight kilometres. The minimum price of season tickets is 51 pesos for trips outside Montevideo and 52 pesos for routes starting or ending in the capital. Trips crossing departmental borders are priced by a ring system.",
"## The cash surcharge",
"From 1 March 2027 passengers paying cash will pay 5% on top of the base fare, while electronic payment keeps the ordinary price. The authorities say the aim is to encourage use of the Metropolitan Transport System (STM) card and gradually remove cash from buses. The resolution does not affect Montevideo city buses, where the Intendencia's fares have applied since 5 January 2026: 52 pesos with an STM card and 64 pesos in cash.",
"## What it means for people living in Uruguay",
"If you live in the suburbs (Ciudad de la Costa, Atlántida, Las Piedras or San José) and commute to Montevideo, the rise will be noticeable in your monthly budget. Get an STM card before March to avoid the surcharge: it is issued at service points and topped up at Abitab and RedPagos. The card pays off in the city too, where a ride costs 12 pesos less than in cash. When choosing a home in the suburbs, work out commuting costs in advance: savings on rent can partly go on transport. People who pay cash out of habit or because they have no cédula yet can buy a non-personalised STM card and top it up. See our guides on transport and neighbourhoods.",
],
},
"related": ["uruguay-transport-stm-buses-ferry-2026", "uruguay-where-to-live-montevideo-cities-2026", "uruguay-cost-of-living-montevideo-2026", "uruguay-renting-apartment-montevideo-2026", "moving-to-uruguay-step-by-step-plan"]
},
{
"slug": "uruguay-2027-public-holidays-calendar-long-weekends",
"country": "uruguay", "type": "news", "date": "2026-12-06",
"sources": [MP_HOL, MTSS_HOL],
"ru": {
"title": "Праздники Уругвая в 2027 году: 15 дней, Карнавал 8–9 февраля и шесть длинных выходных",
"desc": "Опубликован календарь праздников Уругвая на 2027 год: 15 праздничных дней, Карнавал 8–9 февраля, Неделя туризма 25–26 марта, два праздника перенесены на понедельник, а четыре выпадут на выходные.",
"keywords": "праздники Уругвая 2027, feriados 2027 Uruguay, Карнавал 2027 Уругвай, Неделя туризма 2027, длинные выходные Уругвай, новости Уругвая",
"body": [
"В Уругвае уже известен календарь праздников на 2027 год. Как сообщил Montevideo Portal 21 ноября, в следующем году в стране будет 15 праздничных дней. Два праздника по закону о переносе дат сдвинутся на понедельник, а четыре выпадут на субботу или воскресенье.",
"## Главные даты",
"Год начнётся с длинных выходных: Новый год выпадает на пятницу, 1 января. День волхвов — в среду, 6 января. Карнавал придётся на понедельник и вторник, 8 и 9 февраля, а Неделя туризма — на четверг и пятницу, 25 и 26 марта. Высадку Тридцати трёх Ориенталес отметят в понедельник, 19 апреля. Праздник в честь Битвы при Лас-Пьедрас перенесут со вторника 18 мая на понедельник 17 мая, а День культурного разнообразия — со вторника 12 октября на понедельник 11 октября.",
"## Праздники на выходных",
"День трудящихся 1 мая и День рождения Артигаса 19 июня выпадут на субботу, День присяги Конституции 18 июля — на воскресенье, а День семьи (Рождество) 25 декабря — снова на субботу. День провозглашения независимости 25 августа придётся на среду, а День поминовения усопших 2 ноября — на вторник.",
"## Что это значит для живущих в Уругвае",
"Длинных выходных в 2027 году будет шесть: на Новый год, Карнавал, Неделю туризма, в апреле, мае и октябре. Если планируете поездки по побережью или в Буэнос-Айрес, бронируйте билеты и жильё заранее — в эти даты цены растут. Если вы оформляете резиденцию или cédula, учитывайте, что в Неделю туризма государственные учреждения закрыты всю неделю, а сроки в рабочих днях не идут. Работающим по найму стоит помнить, что оплачиваемых нерабочих праздников пять — 1 января, 1 мая, 18 июля, 25 августа и 25 декабря, и в 2027 году три из них выпадают на выходные. В остальные праздники частные компании решают сами, работать или нет. Банки закрыты во все праздничные дни, а автобусы ходят по сокращённому расписанию, поэтому важные платежи и поездки лучше планировать заранее. Школьные летние каникулы продлятся до начала марта. Полный календарь с объяснениями — в нашем гайде о праздниках 2027 года.",
],
},
"en": {
"title": "Uruguay's 2027 holidays: 15 days, Carnival on 8–9 February and six long weekends",
"desc": "Uruguay's 2027 public holiday calendar is out: 15 holiday days, Carnival on 8–9 February, Tourism Week on 25–26 March, two holidays moved to Monday and four falling at weekends.",
"keywords": "Uruguay holidays 2027, feriados 2027 Uruguay, Carnival 2027 Uruguay, Tourism Week 2027, long weekends Uruguay, Uruguay news",
"body": [
"Uruguay's 2027 holiday calendar is already known. As Montevideo Portal reported on 21 November, the country will have 15 holiday days next year. Two holidays will move to Monday under the law on transferring dates, and four will fall on a Saturday or Sunday.",
"## Key dates",
"The year opens with a long weekend: New Year falls on Friday 1 January. Epiphany is on Wednesday 6 January. Carnival falls on Monday and Tuesday, 8 and 9 February, and Tourism Week on Thursday and Friday, 25 and 26 March. The Landing of the Thirty-Three Orientals will be marked on Monday 19 April. The Battle of Las Piedras holiday moves from Tuesday 18 May to Monday 17 May, and Cultural Diversity Day from Tuesday 12 October to Monday 11 October.",
"## Holidays at weekends",
"Workers' Day on 1 May and Artigas's birthday on 19 June fall on Saturdays, Constitution Day on 18 July on a Sunday, and Family Day (Christmas) on 25 December on a Saturday again. Independence Day on 25 August falls on a Wednesday and All Souls' Day on 2 November on a Tuesday.",
"## What it means for people living in Uruguay",
"There will be six long weekends in 2027: New Year, Carnival, Tourism Week, and in April, May and October. If you plan trips along the coast or to Buenos Aires, book tickets and accommodation early, as prices rise on those dates. If you are applying for residence or a cédula, remember that state offices close for all of Tourism Week and deadlines counted in working days pause. Employees should note there are five paid non-working holidays (1 January, 1 May, 18 July, 25 August and 25 December), and in 2027 three of them fall at weekends. On other holidays private companies decide whether to open. Banks close on all holidays and buses run a reduced service, so plan important payments and trips ahead. Our 2027 holidays guide has the full calendar with explanations.",
],
},
"related": ["uruguay-public-holidays-2027", "uruguay-travel-colonia-punta-del-este-2027", "uruguay-transport-stm-buses-ferry-2026", "uruguay-documents-apostille-cedula-2026", "moving-to-uruguay-step-by-step-plan"]
},
]
IMG = {"uruguay-dollar-annual-record-41-pesos-december-2026": "uy-mercado", "uruguay-suburban-bus-fares-december-2026-cash-surcharge-2027": "uy-bus", "uruguay-2027-public-holidays-calendar-long-weekends": "uy-salvo"}
