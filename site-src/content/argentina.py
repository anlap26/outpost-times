"""Argentina daily news (newest first). Procedure: site-src/argentina-news-queue.md"""
from .b4_ar_c import LN_FER
from .b4_ar_b import ZP, LN_BUS
LN_FER2 = ("La Nación: Argentina's 2027 holidays, fixed and movable dates (4 Dec 2026)", LN_FER[1])
BAE = ("BAE Negocios: transport and toll increases from December 2026", "https://www.baenegocios.com/sociedad/aumenta-el-transporte-desde-diciembre-cuanto-costaran-el-subte-los-colectivos-y-peajes/")

ARTICLES = [
{
"slug": "argentina-2027-public-holidays-calendar-published",
"country": "argentina", "type": "news", "date": "2026-12-06",
"sources": [LN_FER2, ("Ley 27.399: national public holidays (InfoLEG)", "https://servicios.infoleg.gob.ar/infolegInternet/anexos/280000-284999/284375/norma.htm")],
"ru": {
"title": "Праздники Аргентины в 2027 году: карнавал 8–9 февраля и семь длинных выходных",
"desc": "La Nación опубликовала календарь праздников Аргентины на 2027 год: карнавал 8–9 февраля, Страстная пятница 26 марта, День независимости в пятницу 9 июля. Дата переноса 20 ноября и «мосты» для туризма ещё не утверждены.",
"keywords": "праздники Аргентины 2027, карнавал Аргентина 2027, выходные Аргентина 2027, feriados 2027, длинные выходные Аргентина, новости Аргентины",
"body": [
"В Аргентине уже можно планировать 2027 год. La Nación 4 декабря опубликовала календарь праздников на следующий год по закону 27.399: неподвижные даты известны точно, для переносимых действует правило переноса, а дни-«мосты» для туризма правительство объявит отдельным декретом.",
"## Главные даты",
"- 1 января, пятница — Новый год.",
"- 8–9 февраля, понедельник и вторник — карнавал.",
"- 24 марта, среда — День памяти; 25 марта — нерабочий Страстной четверг; 26 марта — Страстная пятница.",
"- 2 апреля, пятница — День ветеранов Мальвинской войны.",
"- 25 мая, вторник — День Майской революции.",
"- 20 июня, воскресенье, и 21 июня, понедельник (перенос Дня Гуэмеса с 17 июня).",
"- 9 июля, пятница — День независимости.",
"- 16 августа и 11 октября, понедельники — переносимые праздники.",
"- 8 декабря, среда, и 25 декабря, суббота.",
"## Что ещё не решено",
"День национального суверенитета 20 ноября выпадает на субботу, и правительство должно решить, переносить ли его на пятницу или понедельник: декрет 614/2025 даёт ему такое право. Кроме того, до трёх нерабочих дней для туризма объявят позже. Напомним, в праздник работодатель обязан оплатить выход на работу в двойном размере, а в нерабочий день (día no laborable) решение о выходе остаётся за работодателем.",
"## Что это значит для живущих в Аргентине",
"Если вы планируете поездки, бронируйте билеты на карнавал и длинные выходные заранее: в эти дни аргентинцы массово едут на побережье, в Мендосу и Барилоче, и цены растут. Если у вас истекает туристический штамп или временная резиденция, учитывайте, что в праздники отделения DNM закрыты, а сроки в рабочих днях не идут. Полный календарь с таблицей длинных выходных — в нашем гайде о праздниках 2027 года. Школьникам стоит учесть, что летние каникулы продлятся примерно до конца февраля, а зимние займут две недели в июле: точные даты каждая провинция утверждает сама. Если вы работаете по найму, уточните у работодателя, даст ли он выходной в Страстной четверг: это нерабочий день, а не праздник. Банки и госучреждения в эти дни, как правило, закрыты, поэтому важные переводы и визиты лучше планировать заранее.",
],
},
"en": {
"title": "Argentina's 2027 holidays: Carnival on 8–9 February and seven long weekends",
"desc": "La Nación has published Argentina's 2027 public holiday calendar: Carnival on 8–9 February, Good Friday on 26 March and Independence Day on Friday 9 July. The move of 20 November and tourism bridge days are still to be confirmed.",
"keywords": "Argentina holidays 2027, Carnival Argentina 2027, Argentina long weekends 2027, feriados 2027, Argentina news",
"body": [
"People in Argentina can already plan 2027. On 4 December La Nación published next year's public holiday calendar under Law 27.399: fixed dates are certain, movable ones follow the transfer rule, and tourism bridge days will be announced by a separate government decree.",
"## Key dates",
"- Friday 1 January: New Year's Day.",
"- Monday and Tuesday 8–9 February: Carnival.",
"- Wednesday 24 March: Day of Remembrance; 25 March: non-working Holy Thursday; 26 March: Good Friday.",
"- Friday 2 April: Malvinas Veterans Day.",
"- Tuesday 25 May: May Revolution Day.",
"- Sunday 20 June and Monday 21 June (Güemes Day moved from 17 June).",
"- Friday 9 July: Independence Day.",
"- Mondays 16 August and 11 October: movable holidays.",
"- Wednesday 8 December and Saturday 25 December.",
"## Still to be decided",
"National Sovereignty Day on 20 November falls on a Saturday, and the government must decide whether to move it to the Friday or the Monday, as Decree 614/2025 allows. Up to three non-working tourism days will also be announced later. On a public holiday employers must pay double for work, while on a non-working day (día no laborable) the employer decides whether staff come in.",
"## What it means for people living in Argentina",
"If you are planning trips, book Carnival and long-weekend travel early: Argentines head en masse to the coast, Mendoza and Bariloche, and prices rise. If a tourist stamp or temporary residence is about to expire, remember that DNM offices close on holidays and working-day deadlines pause. The full calendar with a table of long weekends is in our 2027 holidays guide. Parents should note that summer school holidays run until about the end of February and winter holidays take two weeks in July, with exact dates set by each province. If you are employed, ask whether your employer gives Holy Thursday off: it is a non-working day, not a public holiday. Banks and public offices usually close on these days, so plan important transfers and visits in advance.",
],
},
"related": ["argentina-public-holidays-2027", "argentina-travel-route-iguazu-patagonia-2027", "argentina-transport-sube-subte-flights-2026", "argentina-entry-visa-free-russia-ukraine-belarus-2026", "argentina-where-to-live-cities-2026"]
},
{
"slug": "buenos-aires-rent-november-2026-smallest-rise-since-2013",
"country": "argentina", "type": "news", "date": "2026-12-06",
"sources": [ZP],
"ru": {
"title": "Аренда в Буэнос-Айресе в ноябре выросла всего на 0,8% — минимум с 2013 года",
"desc": "По индексу Zonaprop, двухкомнатная квартира в Буэнос-Айресе в ноябре 2026 года в среднем стоила 916 227 песо в месяц. Рост за месяц — 0,8%, за год — 25,5%, меньше инфляции. Дороже всего Пуэрто-Мадеро и Палермо.",
"keywords": "аренда Буэнос-Айрес ноябрь 2026, Zonaprop, цены на аренду Аргентина, аренда Палермо, недвижимость Буэнос-Айрес, новости Аргентины",
"body": [
"Рост арендных ставок в столице Аргентины продолжает замедляться. По данным индекса Zonaprop, который приводит Bank Magazine, средняя аренда двухкомнатной квартиры площадью 50 м² в Буэнос-Айресе в ноябре 2026 года составила 916 227 песо в месяц. Это на 0,8% больше, чем в октябре, — самый слабый месячный рост с июня 2013 года.",
"## Цифры",
"- С начала 2026 года аренда выросла на 23% при инфляции 29% за тот же период.",
"- За 12 месяцев — на 25,5%; инфляция за этот срок — 32,1%, индекс для договоров аренды ICL — 31,6%.",
"- Студия на 40 м² — 795 338 песо, трёхкомнатная на 70 м² — 1 238 675 песо.",
"- Дороже всего Пуэрто-Мадеро (1 316 877 песо), Палермо (1 023 955) и Нуньес (1 010 948); дешевле всего Лугано (671 668).",
"## Почему цены замедлились",
"Авторы индекса связывают перелом с отменой закона об аренде 27.551 в конце 2023 года. После этого предложение резко выросло: в январе 2024 года число объявлений увеличилось на 62% за месяц, а сейчас их в 3,7 раза больше, чем на минимуме февраля 2023 года. В ноябре 2026 года предложение выросло ещё на 4,2%. Цены продажи растут умеренно: средний метр стоит 2501 доллар, плюс 2,1% за год, а валовая доходность аренды — 5,69% годовых.",
"## Что это значит для живущих в Аргентине",
"Для арендаторов это хорошее время для переговоров: выбор большой, а новые договоры дорожают медленнее инфляции. Если ваш договор индексируется по ICL или инфляции, сравните итоговую сумму с текущими рыночными ценами в вашем районе: иногда выгоднее договориться о новых условиях или переехать. Подробнее о договорах, гарантиях и районах — в нашем гайде об аренде. Для тех, кто только переезжает, разрыв между районами по-прежнему велик: разница между Пуэрто-Мадеро и Лугано почти двукратная, поэтому выбор района сильнее всего влияет на бюджет. Перед подписанием договора уточните размер expensas и порядок индексации, а также кто платит комиссию агентства.",
],
},
"en": {
"title": "Buenos Aires rents rose just 0.8% in November, the smallest increase since 2013",
"desc": "According to the Zonaprop index, a one-bedroom flat in Buenos Aires cost ARS 916,227 a month on average in November 2026. Rents rose 0.8% in the month and 25.5% over the year, below inflation. Puerto Madero and Palermo are the priciest.",
"keywords": "Buenos Aires rent November 2026, Zonaprop, Argentina rent prices, Palermo rent, Buenos Aires property, Argentina news",
"body": [
"Rent increases in Argentina's capital keep slowing. According to the Zonaprop index reported by Bank Magazine, the average rent for a 50 m² one-bedroom flat in Buenos Aires was ARS 916,227 a month in November 2026. That is 0.8% more than in October, the weakest monthly rise since June 2013.",
"## The figures",
"- Since the start of 2026 rents are up 23%, against 29% inflation over the same period.",
"- Over 12 months they rose 25.5%, while inflation was 32.1% and the ICL rental contract index 31.6%.",
"- A 40 m² studio costs ARS 795,338 and a 70 m² two-bedroom ARS 1,238,675.",
"- Puerto Madero is the priciest (ARS 1,316,877), followed by Palermo (1,023,955) and Núñez (1,010,948); Lugano is the cheapest (671,668).",
"## Why prices have slowed",
"The index authors trace the turning point to the repeal of Rent Law 27.551 at the end of 2023. Supply jumped afterwards: listings rose 62% in January 2024 alone and are now 3.7 times the February 2023 low. In November 2026 supply grew another 4.2%. Sale prices are rising moderately: the average square metre costs USD 2,501, up 2.1% over the year, and the gross rental yield is 5.69%.",
"## What it means for people living in Argentina",
"For tenants this is a good time to negotiate: choice is wide and new contracts are rising more slowly than inflation. If your lease is indexed to the ICL or inflation, compare the resulting rent with current market prices in your area: sometimes it pays to renegotiate or move. Contracts, guarantees and neighbourhoods are covered in our renting guide. For newcomers, the gap between neighbourhoods is still wide: Puerto Madero costs almost twice as much as Lugano, so the choice of area matters most for your budget. Before signing, check the expensas, the indexation terms and who pays the agency commission.",
],
},
"related": ["argentina-renting-apartment-buenos-aires-2026", "argentina-cost-of-living-buenos-aires-2026", "argentina-where-to-live-cities-2026", "argentina-banks-money-cards-transfers-2026", "moving-to-argentina-step-by-step-plan"]
},
{
"slug": "buenos-aires-bus-subte-fares-december-2026",
"country": "argentina", "type": "news", "date": "2026-12-06",
"sources": [LN_BUS, BAE],
"ru": {
"title": "Проезд в Буэнос-Айресе подорожал: метро 1966 песо, автобус от 996,60",
"desc": "С 1 декабря 2026 года городские автобусы и метро Буэнос-Айреса подорожали на 4,2%, автобусы провинции — на 5,7%. Метро с зарегистрированной картой SUBE стоит 1966 песо, без регистрации — 2541. Поезда цены не меняли.",
"keywords": "проезд Буэнос-Айрес декабрь 2026, метро Буэнос-Айрес цена, автобус Буэнос-Айрес цена, SUBE, тарифы транспорт Аргентина, новости Аргентины",
"body": [
"С 1 декабря в агломерации Буэнос-Айреса снова выросли тарифы на общественный транспорт. По данным La Nación, правительство города подняло цены на городские автобусы и метро на 4,2% по формуле ежемесячной индексации: инфляция по данным INDEC плюс 2%. Автобусы, которые подчиняются провинции Буэнос-Айрес, подорожали на 5,7%. Линии национального подчинения и пригородные поезда тарифы не меняли.",
"## Новые цены в городе",
"- Минимальный проезд в городском автобусе (до 3 км): 996,60 песо вместо 956,69.",
"- 3–6 км: 1107,39 песо; 6–12 км: 1192,68; 12–27 км: 1278,05.",
"- Метро: 1966 песо вместо 1887 при зарегистрированной карте SUBE и 2541,10 песо без регистрации.",
"- Скидки для частых поездок в метро: 1572,80 песо с 21-й по 30-ю поездку в месяц, 1376,20 — с 31-й по 40-ю, 1179,60 — с 41-й.",
"- Премьетро: 688,10 песо с регистрацией.",
"## Провинциальные автобусы",
"В автобусах провинции Буэнос-Айрес минимальный тариф теперь 1348,71 песо, а самый длинный участок (12–27 км) — 2023,06 песо. При оплате бесконтактной банковской картой или телефоном с NFC в городских автобусах действует единый тариф между минимальным и максимальным. По данным BAE Negocios, вместе с транспортом выросли и тарифы на платных дорогах города.",
"## Что это значит для живущих в Аргентине",
"Если вы ещё не зарегистрировали карту SUBE на свой документ, сделайте это: разница в цене метро — почти 30%. При регистрации можно также восстановить баланс при потере карты. Тарифы пересматривают каждый месяц, поэтому закладывайте рост транспортных расходов в бюджет. Как устроены SUBE, метро, автобусы и междугородние поездки — в нашем гайде о транспорте. Если вы много ездите на метро, программа скидок для частых поездок заметно снижает расходы: после 40 поездок в месяц цена почти на 40% ниже базовой. Пополнить SUBE можно в киосках, на станциях и в банковских приложениях, а проверить баланс — в приложении SUBE. Какие документы принимаются для регистрации, проверьте в приложении SUBE перед поездкой.",
],
},
"en": {
"title": "Buenos Aires fares go up: subte ARS 1,966, buses from ARS 996.60",
"desc": "From 1 December 2026 Buenos Aires city buses and the subte cost 4.2% more and provincial buses 5.7% more. A subte ride with a registered SUBE card costs ARS 1,966, or ARS 2,541 unregistered. Train fares are unchanged.",
"keywords": "Buenos Aires fares December 2026, subte price, Buenos Aires bus fare, SUBE, Argentina transport fares, Argentina news",
"body": [
"Public transport fares in greater Buenos Aires rose again on 1 December. According to La Nación, the city government raised city bus and subte fares by 4.2% under its monthly indexation formula of INDEC inflation plus 2%. Buses under Buenos Aires Province rose 5.7%. National lines and suburban trains kept their fares.",
"## New city fares",
"- Minimum city bus fare (up to 3 km): ARS 996.60, up from 956.69.",
"- 3–6 km: ARS 1,107.39; 6–12 km: 1,192.68; 12–27 km: 1,278.05.",
"- Subte: ARS 1,966, up from 1,887, with a registered SUBE card, and ARS 2,541.10 unregistered.",
"- Frequent rider discounts on the subte: ARS 1,572.80 for rides 21–30 in a month, 1,376.20 for rides 31–40 and 1,179.60 from ride 41.",
"- Premetro: ARS 688.10 registered.",
"## Provincial buses",
"On Buenos Aires Province buses the minimum fare is now ARS 1,348.71 and the longest section (12–27 km) ARS 2,023.06. Paying with a contactless bank card or NFC phone on city buses gives a single fare between the minimum and maximum. According to BAE Negocios, city road tolls also went up.",
"## What it means for people living in Argentina",
"If you have not registered your SUBE card to your ID, do it: the subte price gap is almost 30%. Registration also lets you recover the balance if you lose the card. Fares are revised every month, so build rising transport costs into your budget. How SUBE, the subte, buses and long-distance travel work is explained in our transport guide. If you ride the subte a lot, the frequent rider scheme cuts costs noticeably: after 40 rides a month the fare is almost 40% below the base price. SUBE can be topped up at kiosks, stations and in bank apps, and the balance checked in the SUBE app. Check in the SUBE app which documents are accepted for registration before you travel.",
],
},
"related": ["argentina-transport-sube-subte-flights-2026", "argentina-cost-of-living-buenos-aires-2026", "argentina-where-to-live-cities-2026", "argentina-sim-card-esim-mobile-internet-2026", "moving-to-argentina-step-by-step-plan"]
},
]
IMG = {"argentina-2027-public-holidays-calendar-published": "ar-rosada", "buenos-aires-rent-november-2026-smallest-rise-since-2013": "ar-caminito", "buenos-aires-bus-subte-fares-december-2026": "ar-subte"}
from ._dec9 import ARGENTINA
ARTICLES.insert(0, ARGENTINA)
IMG[ARGENTINA["slug"]] = "ar-rosada"

from ._dec14_eve import ARGENTINA as _AR14E
ARTICLES.insert(0, _AR14E)
IMG[_AR14E["slug"]] = "ar-rosada"
