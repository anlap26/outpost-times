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
RNZ_AIP = ("RNZ: Immigration NZ reduces 'unacceptable risk' to integrity of golden visa rules (6 December 2026)", "https://www.rnz.co.nz/news/politics/3038753/immigration-nz-reduces-unacceptable-risk-to-integrity-of-golden-visa-rules")
AC40 = ("Immigration New Zealand: Amendment Circular 2026-40 (Active Investor Plus: unacceptable risk, borrowed funds; effective 24 November 2026)", "https://www.immigration.govt.nz/assets/inz/documents/amendment-circulars/Amendment-Circular-2026-40.pdf")
AC42 = ("Immigration New Zealand: Amendment Circular 2026-42 (Active Investor Plus: build-to-rent via managed funds; effective 7 December 2026)", "https://www.immigration.govt.nz/assets/inz/documents/amendment-circulars/Amendment-Circular-2026-42.pdf")
QV_NOV = ("QV House Price Index, November 2026: housing market on track for fourth annual decline in five years (7 December 2026)", "https://www.qv.co.nz/news/qv-house-price-index-november-2026-housing-market-on-track-for-fourth-annual-decline-in-five-years/")
RNZ_QV = ("RNZ: House prices on track for fourth annual fall in five years (7 December 2026)", "https://www.rnz.co.nz/news/business/3061259/house-prices-on-track-for-fourth-annual-fall-in-five-years")
RNZ_WRIT = ("RNZ: Return of the writ: Electoral Commission signs off on final election result (7 December 2026)", "https://www.rnz.co.nz/news/politics/3071065/return-of-the-writ-electoral-commission-signs-off-on-final-election-result")
ONE_WRIT = ("1News: Clock starts on new term with Parliament required to sit by January 14 (7 December 2026)", "https://www.1news.co.nz/2026/12/07/clock-starts-on-new-term-with-parliament-required-to-sit-by-january-18/")
RNZ_ACTING = ("RNZ: Christopher Luxon becomes acting Finance Minister (6 December 2026)", "https://www.rnz.co.nz/news/politics/3039813/christopher-luxon-becomes-acting-finance-minister")
EMP_PH = ("Employment New Zealand: public holidays and anniversary dates 2026–2027", "https://www.employment.govt.nz/leave-and-holidays/public-holidays/public-holidays-and-anniversary-dates")
RNZ_PH = ("RNZ: When are the public holidays in 2027 and how can I make the most of my annual leave? (7 December 2026)", "https://www.rnz.co.nz/news/community/3060220/when-are-the-public-holidays-in-2027-and-how-can-i-make-the-most-of-my-annual-leave")

D3 = "2026-12-11"
RNZ_RB2 = ("RNZ: Consider accounts with multiple banks, Reserve Bank says after cyberattacks (11 December 2026)", "https://www.rnz.co.nz/news/personal-finance/3164267/consider-accounts-with-multiple-banks-reserve-bank-says-after-cyberattacks")
POST_RB2 = ("The Post: Reserve Bank flags backup bank accounts as cyber risk rises (10–11 December 2026)", "https://www.thepost.co.nz/business/361133570/reserve-bank-flags-backup-bank-accounts-cyber-risk-rises")
NZH_RB2 = ("NZ Herald: Reserve Bank recommends Kiwis have accounts with two banks as cyber incidents rise (11 December 2026)", "https://www.nzherald.co.nz/business/reserve-bank-recommends-kiwis-have-accounts-with-two-banks-as-cyber-incidents-rise/URGXKNY2MNE6BG264M2TG634DY/")
RNZ_RBWEB = ("RNZ: Reserve Bank sets up second website after cyber threat (11 December 2026)", "https://www.rnz.co.nz/news/business/3167311/reserve-bank-sets-up-second-website-after-cyber-threat")
RNZ_WW = ("RNZ: Woolworths' online closure 'could cost it $145 million' (11 December 2026)", "https://www.rnz.co.nz/news/business/3162815/woolworths-online-closure-could-cost-it-145-million")
ONE_WW = ("1News: Woolworths shuts NZ online shopping, rewards over cyber threat (8 December 2026)", "https://www.1news.co.nz/2026/12/08/woolworths-shuts-nz-online-shopping-rewards-over-cyber-threat/")
STUFF_WW = ("Stuff: Woolworths cyber attack: what we know and what we still don't (9 December 2026)", "https://www.stuff.co.nz/nz-news/361069180/woolworths-cyber-attack-what-we-know-and-what-we-still-dont")
SMN_WW = ("Supermarket News: WWNZ managing director provides service update (10 December 2026)", "https://supermarketnews.co.nz/news/woolworths/wwnz-managing-director-provides-service-update/")
FENZ_HB2 = ("Fire and Emergency New Zealand: Hawke's Bay fires update #2 (11 December 2026)", "https://www.fireandemergency.nz/incidents-and-news/news-and-media/hawkes-bay-fires-update-2/")
FENZ_BAN = ("Fire and Emergency New Zealand: Open air fires now prohibited in Hawke's Bay region (10 December 2026)", "https://www.fireandemergency.nz/incidents-and-news/news-and-media/new-news-page-373/")
RNZ_BAN = ("RNZ: Fire and Emergency says total fire ban necessary in Hawke's Bay (11 December 2026)", "https://www.rnz.co.nz/news/weather/3167941/fire-and-emergency-says-total-fire-ban-necessary-in-hawke-s-bay")
RNZ_EXTREME = ("RNZ: Emergency services face another day of weather extremes (11 December 2026)", "https://www.rnz.co.nz/news/emergencies/3157462/emergency-services-face-another-day-of-weather-extremes")
NZH_WKU = ("NZ Herald / Hawke's Bay Today: Waikoau Village fire destroys six homes as residents count losses (11 December 2026)", "https://www.nzherald.co.nz/hawkes-bay-today/news/waikoau-fire-homes-destroyed-devastated-firefighters-contain-blaze-overnight/JZJPGXXYZRHIZMMSLFOD6E3OTY/")
RNZ_DUN = ("RNZ: Severe thunderstorm warning for Dunedin, warnings in effect for other parts of the South Island (11 December 2026)", "https://www.rnz.co.nz/news/weather/3167908/severe-thunderstorm-warning-for-dunedin-warnings-in-effect-for-other-parts-of-the-south-island")
RNZ_EBSP2 = ("RNZ: Government refuses to answer questions on US border deal (11 December 2026)", "https://www.rnz.co.nz/news/politics/3159181/government-refuses-to-answer-questions-on-us-border-deal")
RNZ_EBSP1 = ("RNZ: Officials warn against proposed border security agreement to share travellers' data with US (9 December 2026)", "https://www.rnz.co.nz/news/politics/3125567/officials-warn-against-proposed-border-security-agreement-to-share-travellers-data-with-us")
MFAT_EBSP = ("MFAT: Visa Waiver Program Enhanced Border Security Partnership, briefing released under the OIA", "https://www.mfat.govt.nz/assets/OIA/OIA-2026/OIA-31295-Response.pdf")

ARTICLES = [
{
"slug": "new-zealand-second-bank-account-reserve-bank-cyber-attacks-december-2026",
"country": "new-zealand", "type": "news", "date": D3,
"sources": [RNZ_RB2, POST_RB2, NZH_RB2, RNZ_RBWEB],
"ru": {
"title": "Второй банковский счёт в Новой Зеландии: Резервный банк советует запасной из-за кибератак",
"desc": "Второй банковский счёт в Новой Зеландии теперь официально советует Резервный банк: 11 декабря 2026 года RBNZ предложил держать счета в двух разных банках на случай сбоя после кибератаки. Что это значит и как подготовиться.",
"keywords": "второй банковский счёт Новая Зеландия, Резервный банк Новой Зеландии, RBNZ кибератака, банк в Новой Зеландии, кибератаки банки Новая Зеландия, BNZ NAB DDoS, Depositor Compensation Scheme, новости Новой Зеландии",
"body": [
"Резервный банк Новой Зеландии (RBNZ) 11 декабря 2026 года посоветовал жителям страны держать счета как минимум в двух разных банках или других депозитных организациях — кредитных союзах, строительных обществах. Повод — волна кибератак в Австралии и Новой Зеландии. Об этом сообщили RNZ, The Post и NZ Herald.",
"## Что сказал Резервный банк",
"Директор по специализированному надзору Скотт Маккиннон подчеркнул, что RBNZ доверяет устойчивости местных банков. Но, по его словам, кибератаки и другие сбои случаются и могут временно лишить людей доступа к счетам и платежам. «Иметь другой счёт с какими-то деньгами на нём — разумная предосторожность», — сказал он. Ответственность за защиту от кибератак при этом остаётся на самих банках. Регулятор ссылается и на отчёт Национального центра кибербезопасности (NCSC) за 2026 год: киберпреступность и вымогательство становятся серьёзнее.",
"## Что происходит вокруг",
"За последнюю неделю под удар попали несколько крупных австралийских компаний. В среду клиенты австралийского NAB, владельца новозеландского BNZ, не могли пользоваться банковскими услугами из-за DDoS-атаки; по данным NZ Herald, данные клиентов не пострадали. Сам Резервный банк перевёл свой сайт на резервную копию, чтобы закрыть возможную уязвимость. Платёжные и расчётные системы, на которые опираются банки, это не затронуло. В Woolworths с 8 декабря не работают онлайн-покупки. Глава NCSC Катриона Робинсон рассказала RNZ, что центр сейчас разбирает по одной атаке с использованием ИИ в день.",
"Глава Банковской ассоциации Новой Зеландии Роджер Бомонт согласился, что запасной счёт в другом банке — здравая мысль. Он напомнил, что у банков страны более 10 миллионов уникальных клиентов, то есть многие уже пользуются несколькими банками. Вклады до 100 000 долларов в одном банке защищены схемой компенсации вкладчиков (Depositor Compensation Scheme). Держать наличные дома RBNZ не советовал.",
"## Что это значит для живущих в Новой Зеландии",
"Если вся зарплата, аренда и карта для покупок привязаны к одному банку, сбой на день-два оставит без доступа к деньгам. Практичнее завести второй счёт в банке другой группы. ANZ, ASB, BNZ и Westpac принадлежат австралийским банкам, Kiwibank — новозеландский, есть также кредитные союзы и строительные общества. Держите на втором счёте сумму на неделю расходов и вторую карту в кошельке. Граждане России, Украины и Беларуси, недавно переехавшие в страну, могут открыть второй счёт так же, как первый: понадобятся паспорт с визой, подтверждение адреса и, если уже есть, IRD-номер. И помните: банк никогда не просит по телефону или в сообщении код из SMS или пароль — во время громких атак мошенники особенно активны.",
]},
"en": {
"title": "Second bank account in New Zealand: Reserve Bank advises a backup after cyber attacks",
"desc": "A second bank account in New Zealand is now official advice: on 11 December 2026 the Reserve Bank urged people to bank with two different providers in case a cyber attack knocks one offline. What it means and how to prepare.",
"keywords": "second bank account New Zealand, Reserve Bank of New Zealand, RBNZ cyber attack, banks New Zealand cyber attacks, backup bank account, BNZ NAB DDoS, Depositor Compensation Scheme, New Zealand news",
"body": [
"The Reserve Bank of New Zealand (RBNZ) on 11 December 2026 encouraged New Zealanders to hold accounts with at least two different deposit takers, which includes banks, credit unions and building societies. The trigger is a wave of cyber attacks in Australia and New Zealand, RNZ, The Post and the NZ Herald reported.",
"## What the Reserve Bank said",
"Scott McKinnon, Director of Specialist Supervision, said the RBNZ has confidence in local deposit takers and their systems. But cyber attacks and other operational incidents happen and can temporarily stop people accessing accounts or making payments. \"Having another account with some money available could help people continue to meet their everyday financial needs if their primary bank experiences an outage,\" he said. Banks remain responsible for managing cyber risk. The RBNZ also pointed to the National Cyber Security Centre's 2026 Cyber Threat Report, which found that cybercrime and extortion are becoming more severe.",
"## What is going on",
"Several large Australian companies have been hit over the past week. On Wednesday customers of Australia's NAB, the parent of BNZ, could not use banking services because of a DDoS attack; the NZ Herald said no data was at risk. The Reserve Bank itself moved its website to a backup site to protect it from a potential exploit, stressing that its payment and settlement systems were not affected. Woolworths has had online shopping switched off since 8 December. NCSC chief Catriona Robinson told RNZ the centre is dealing with one AI-driven attack a day.",
"New Zealand Banking Association chief executive Roger Beaumont agreed a backup account at another bank is sensible. He noted that banks have more than 10 million unique customers, so many people already bank in more than one place. Deposits of up to $100,000 per bank are protected by the Depositor Compensation Scheme. The RBNZ did not recommend keeping cash at home.",
"## What it means for people living in New Zealand",
"If your salary, rent payments and everyday card all sit with one bank, an outage of a day or two can leave you without access to money. A second account at a bank from a different group is the practical fix. ANZ, ASB, BNZ and Westpac are owned by Australian banks, Kiwibank is New Zealand-owned, and there are credit unions and building societies too. Keep about a week of spending on the second account and carry its card. Citizens of Russia, Ukraine and Belarus who have recently moved can open a second account the same way as the first: passport with visa, proof of address and your IRD number if you already have one. And remember that a bank never asks for an SMS code or password by phone or message; scammers get busier during high-profile attacks.",
]},
"related": ["new-zealand-bank-account-2026", "new-zealand-first-weeks-checklist-2026", "new-zealand-tax-ird-number-kiwisaver-2026", "new-zealand-cost-of-living-by-city-2026", "new-zealand-sim-card-mobile-internet-2026", "new-zealand-ocr-raised-to-3-percent-december-2026"]
},
{
"slug": "new-zealand-woolworths-online-shopping-down-cyber-attack-december-2026",
"country": "new-zealand", "type": "news", "date": D3,
"sources": [RNZ_WW, ONE_WW, STUFF_WW, SMN_WW],
"ru": {
"title": "Woolworths онлайн не работает: что известно о кибератаке и как покупать продукты",
"desc": "Онлайн-заказы Woolworths в Новой Зеландии не работают с 8 декабря 2026 года из-за кибератаки: доставка, Direct to Boot и Everyday Rewards отключены, магазины открыты. Что с заказами, баллами и данными покупателей.",
"keywords": "Woolworths онлайн не работает, Woolworths кибератака, Woolworths Новая Зеландия, Everyday Rewards баллы, доставка продуктов Новая Зеландия, New World Pak'nSave click and collect, Milkrun, новости Новой Зеландии",
"body": [
"Сеть супермаркетов Woolworths в Новой Зеландии с 8 декабря 2026 года не принимает онлайн-заказы. Компания отключила сайт, приложение, доставку, пункты выдачи и Direct to Boot, а также программу Everyday Rewards после того, как обнаружила признаки проникновения киберпреступников в свои системы. Сервис Milkrun тоже остановлен. На 11 декабря срока восстановления нет, сообщают RNZ, 1News и Stuff.",
"## Как это началось",
"За несколько дней до этого австралийская материнская компания Woolworths Group сообщила о взломе базы с 14 миллионами записей австралийских клиентов: имена, даты рождения, адреса, телефоны, электронная почта и номера карт Everyday Rewards. По словам компании, данные банковских карт и пароли не утекли, а новозеландских клиентов тот взлом не затронул. Затронул ли их второй инцидент, Woolworths пока не уточнила. Компания работает с Национальным центром кибербезопасности и Комиссаром по защите частной информации, по делу идёт уголовное расследование.",
"## Что с заказами и баллами",
"Неполученные онлайн-заказы отменены, заблокированные на картах суммы разблокированы, но в зависимости от банка деньги могут вернуться через несколько дней. Магазины Woolworths и FreshChoice работают как обычно, принимают EFTPOS, кредитные карты и наличные. Баллы Everyday Rewards в магазине можно получить по пластиковой карте, номеру участника или сохранённой копии карты. Если карта есть только в приложении, сохраните бумажные чеки: после восстановления системы баллы начислит служба поддержки. Доставка FreshChoice, по данным Stuff, работает.",
"Ущерб для компании заметный. Аналитик Generate Грег Смит оценивает, что онлайн даёт около 18% продаж Woolworths, а неделя простоя может стоить около 120 млн австралийских долларов выручки — около 145 млн новозеландских. Foodstuffs, владелец New World и Pak'nSave, отметил рост онлайн-заказов.",
"## Что это значит для живущих в Новой Зеландии",
"До Рождества лучше не рассчитывать на доставку Woolworths. Если вы без машины или заказывали продукты на дом, оформите доставку или click and collect в New World или Pak'nSave заранее: слоты перед праздниками быстро заканчиваются. Следите за банковской выпиской, пока не вернутся деньги за отменённые заказы. Будьте осторожны с письмами и SMS «о возврате денег» или «о начислении баллов» от имени Woolworths: не переходите по ссылкам, а проверяйте информацию на официальных каналах компании. Если пароль от аккаунта Woolworths совпадает с паролем на других сайтах, смените его там. Граждане России, Украины и Беларуси, которые только обустраиваются, могут спокойно ходить в магазины сети: оплата на кассах работает как обычно.",
]},
"en": {
"title": "Woolworths online shopping down in NZ: what the cyber attack means for shoppers",
"desc": "Woolworths online shopping in New Zealand has been offline since 8 December 2026 after a cyber attack: delivery, Direct to Boot and Everyday Rewards are paused while stores stay open. What happens to orders, points and data.",
"keywords": "Woolworths online shopping down, Woolworths cyber attack, Woolworths New Zealand, Everyday Rewards points, grocery delivery New Zealand, New World Pak'nSave click and collect, Milkrun, New Zealand news",
"body": [
"The Woolworths supermarket chain in New Zealand has not taken online orders since 8 December 2026. It shut its website, app, home delivery, pick-up lockers and Direct to Boot, along with Everyday Rewards, after finding signs that cyber criminals had got into more of its systems. Milkrun is paused too. As of 11 December there is no timeframe for restoring the service, RNZ, 1News and Stuff reported.",
"## How it started",
"A few days earlier the Australian parent, Woolworths Group, disclosed a breach of a database holding 14 million Australian customer records: names, dates of birth, home addresses, phone numbers, emails and Everyday Rewards card numbers. The company said card details, bank account information and passwords were not accessed, and that New Zealand customers were not affected by that breach. It has not said whether the second incident touched New Zealand data. Woolworths is working with the National Cyber Security Centre and the Office of the Privacy Commissioner, and the incident is subject to a criminal investigation.",
"## Orders and points",
"Online orders that had not been delivered were cancelled and payment holds released, though depending on your bank the money can take several days to reappear. Woolworths and FreshChoice stores are open as normal and take EFTPOS, credit cards and cash. In store you can still earn Everyday Rewards points with a physical card, your member number or a saved copy of the card. If your card lives only in the app, keep your paper receipts and contact Customer Care once systems are back so the points can be added. Stuff reported that FreshChoice deliveries are still running.",
"The cost to the company is real. Greg Smith of Generate estimates online makes up about 18 percent of Woolworths' sales and a week-long shutdown could cost about A$120 million in revenue, roughly NZ$145 million. Foodstuffs, which owns New World and Pak'nSave, said it had seen online orders rise.",
"## What it means for people living in New Zealand",
"Don't count on Woolworths delivery before Christmas. If you don't drive or rely on home delivery, book delivery or click and collect at New World or Pak'nSave early, as pre-holiday slots go fast. Watch your bank statement until refunds for cancelled orders arrive. Be wary of emails and texts about \"refunds\" or \"bonus points\" in Woolworths' name: don't click the links, check the company's official channels instead. If your Woolworths password is the same one you use elsewhere, change it on those sites. Citizens of Russia, Ukraine and Belarus who are still settling in can shop in the chain's stores as usual: checkout payments work normally.",
]},
"related": ["new-zealand-cost-of-living-by-city-2026", "new-zealand-first-weeks-checklist-2026", "new-zealand-bank-account-2026", "new-zealand-salaries-minimum-wage-2026", "new-zealand-inflation-forecast-4-3-percent-ocr-hike-december-2026"]
},
{
"slug": "new-zealand-hawkes-bay-total-fire-ban-waikoau-swannanoa-fires-december-2026",
"country": "new-zealand", "type": "news", "date": D3,
"sources": [FENZ_HB2, FENZ_BAN, RNZ_BAN, RNZ_EXTREME, NZH_WKU, RNZ_DUN],
"ru": {
"title": "Запрет на открытый огонь в Хокс-Бей: пожары уничтожили дома в Вайкоау и Суоннаноа",
"desc": "Полный запрет на открытый огонь в Хокс-Бей действует с 10 декабря 2026 года: под запретом мангалы на углях, костры, фейерверки и даже газонокосилки. Пожары уничтожили шесть домов в Вайкоау и четыре в Суоннаноа под Крайстчерчем.",
"keywords": "запрет на открытый огонь Хокс-Бей, total fire ban Hawke's Bay, пожар Вайкоау, пожар Суоннаноа, пожары Новая Зеландия декабрь 2026, Fire and Emergency, наводнение Квинстаун, гроза Данидин, новости Новой Зеландии",
"body": [
"В регионе Хокс-Бей на Северном острове с 10 декабря 2026 года действует полный запрет на открытый огонь. Пожарная служба Fire and Emergency New Zealand (FENZ) ввела его по статье 52 закона о пожарной службе после того, как сильный ветер за один день разжёг в регионе 12 пожаров, 11 из них — в зарослях и на пастбищах.",
"## Что сгорело",
"Сильнее всего пострадала деревня Вайкоау у Тутиры к северу от Нейпира: огонь уничтожил шесть домов, почти половину посёлка. Погибших нет, причину пожара выясняет следователь-специалист. На Южном острове, в Суоннаноа к северу от Крайстчерча, сгорели четыре дома, два предприятия и около десятка хозяйственных построек, огонь прошёл 46 гектаров. Эвакуировали около 86 домохозяйств. По предварительной версии, пожар начался после того, как автомобиль врезался в опору линии электропередачи. Оба пожара локализованы. 11 декабря в Хокс-Бей ещё работали на трёх очагах: Mohaka Coast Road, Waikōau Road у Тутиры и Whanawhana Road у Матапиро.",
"## Что запрещено",
"Под запрет попали костры, мангалы на углях, печи для пиццы, камины и чаши для огня на улице, мусоросжигатели, отжиг травы и фейерверки. Нельзя делать ничего, что даёт искры: сварку и резку, косить траву газонокосилкой, ставить машину на высокую сухую траву. Все выданные разрешения на огонь приостановлены. Совет округа Гастингс остановил покос и обрезку деревьев. FENZ пересмотрит запрет в понедельник, 14 декабря. В районе Нейпира и Гастингса, а также в Уаирарапе и так действует сезон запрета на огонь.",
"## Погода на выходные",
"Синоптик Алвин Баккер ожидает в Хокс-Бей в пятницу и субботу до +28…+32 °C с тёплым западным ветром и связывает такую погоду с Эль-Ниньо: сильный ветер и сухо на восточных побережьях обоих островов. На юге проблема обратная: 10 декабря у озёр Уакатипу и Ванака закладывали мешки с песком, подтопило низкие участки набережных Квинстауна, Кингстона и Гленорки. Совет Отаго не исключает, что уровень озёр достигнет пика в субботу. Вечером 11 декабря для Данидина объявили штормовое предупреждение о грозе, в Кентербери действуют предупреждения о ливнях и сильном ветре, а в Саутленде в субботу утром возможны порывы до 120 км/ч.",
"## Что это значит для живущих в Новой Зеландии",
"Перед тем как разжечь гриль на углях или костёр, проверьте свой адрес на сайте checkitsalright.nz: там видно, какой сезон огня действует в вашем районе. Газовый гриль обычно разрешён, но в Хокс-Бей сейчас избегайте всего, что даёт искры. Туристам на кемпервэнах не стоит парковаться на сухой траве — горячий выхлоп может её поджечь. Увидели дым или огонь — сразу звоните 111. Граждане России, Украины и Беларуси, которые снимают жильё в сельской местности, могут проверить, есть ли у хозяина план эвакуации и где ближайший пункт сбора: при эвакуации в Суоннаноа отключилось электричество, и у многих не открывались ворота и двери гаражей.",
]},
"en": {
"title": "Hawke's Bay total fire ban: fires destroy homes at Waikōau and Swannanoa",
"desc": "A total fire ban has covered Hawke's Bay since 10 December 2026: charcoal barbecues, campfires, fireworks and even mowing are banned. Fires destroyed six homes at Waikōau and four at Swannanoa near Christchurch.",
"keywords": "Hawke's Bay total fire ban, total fire ban New Zealand, Waikoau fire, Swannanoa fire, New Zealand fires December 2026, Fire and Emergency NZ, Queenstown lake flooding, Dunedin thunderstorm warning, New Zealand news",
"body": [
"A total fire ban has been in force across the Hawke's Bay region since 10 December 2026. Fire and Emergency New Zealand (FENZ) imposed it under Section 52 of the Fire and Emergency New Zealand Act after strong winds fanned 12 fires in the region in a single day, 11 of them vegetation fires.",
"## What burned",
"The worst hit was Waikōau, a village near Tūtira north of Napier, where six homes were destroyed, almost half the settlement. No one died, and a specialist fire investigator is looking into the cause. In the South Island, at Swannanoa north of Christchurch, four homes, two businesses and about a dozen smaller buildings were lost and 46 hectares burned. Around 86 households were evacuated. The fire is believed to have started when a vehicle hit a power pole. Both fires are contained. On 11 December crews in Hawke's Bay were still working on three sites: Mohaka Coast Road, Waikōau Road near Tūtira and Whanawhana Road near Matapiro.",
"## What is banned",
"The ban covers campfires, charcoal barbecues, pizza ovens, outdoor fireplaces and fire pits, incinerators, burn-offs and fireworks. Anything that can throw a spark is also out, including hot works, mowing and parking on long grass. All existing fire permits are suspended. Hastings District Council has stopped mowing and tree work. FENZ will review the ban on Monday 14 December. The Napier-Hastings area and Wairarapa were already in a prohibited fire season.",
"## Weekend weather",
"Meteorologist Alwynn Bakker expects high 20s to low 30s in Hawke's Bay on Friday and Saturday, with warm westerlies, and linked the pattern to El Niño: stronger winds and dry weather on the east of both islands. Further south the problem is water. On 10 December businesses near Lake Wakatipu and Lake Wānaka were sandbagged, and low-lying lakefront areas in Queenstown, Kingston and Glenorchy flooded. Otago Regional Council said lake levels could peak on Saturday. On the evening of 11 December MetService issued a severe thunderstorm warning for Dunedin, heavy rain and strong wind warnings were in place for Canterbury, and Southland could see gusts of up to 120 km/h on Saturday morning.",
"## What it means for people living in New Zealand",
"Before you light a charcoal barbecue or a campfire, check your address on checkitsalright.nz, which shows the fire season where you are. Gas barbecues are generally allowed, but in Hawke's Bay right now avoid anything that throws sparks. If you are touring in a campervan, don't park on dry grass: a hot exhaust can set it alight. If you see smoke or flames, call 111 straight away. Citizens of Russia, Ukraine and Belarus renting in rural areas should ask the landlord about an evacuation plan and the nearest assembly point. During the Swannanoa evacuation the power went out, and many people could not open electric gates or garage doors.",
]},
"related": ["new-zealand-earthquakes-natural-hazards-safety-2026", "new-zealand-climate-weather-by-region-2026", "new-zealand-campervan-freedom-camping-2026", "new-zealand-when-to-go-seasons-2026", "new-zealand-itinerary-2-3-weeks-2026"]
},
{
"slug": "new-zealand-us-visa-waiver-esta-ebsp-deadline-31-december-2026",
"country": "new-zealand", "type": "news", "date": D3,
"sources": [RNZ_EBSP2, RNZ_EBSP1, MFAT_EBSP],
"ru": {
"title": "Безвиз в США для граждан Новой Зеландии под вопросом: что означает срок EBSP 31 декабря",
"desc": "Безвиз в США для граждан Новой Зеландии может оказаться под угрозой: до 31 декабря 2026 года США ждут соглашения EBSP об обмене данными, а МИД предупредил, что страна не готова. Что известно и что делать путешественникам.",
"keywords": "безвиз США граждане Новой Зеландии, ESTA Новая Зеландия, Visa Waiver Program, EBSP соглашение, поездка в США из Новой Зеландии, MFAT, паспорт Новой Зеландии, новости Новой Зеландии",
"body": [
"Правительство Новой Зеландии отказывается объяснить, подпишет ли оно с США соглашение Enhanced Border Security Partnership (EBSP), хотя до срока, который Вашингтон поставил всем 42 странам программы безвизового въезда (Visa Waiver Program), осталось три недели. Об этом 9 и 11 декабря сообщило RNZ. 9 декабря по закону об официальной информации был опубликован сильно отредактированный брифинг МИД (MFAT) министрам: в нём прямо говорится о риске «ограничения безвизового доступа».",
"## Чего хотят США",
"Новая Зеландия участвует в программе с 1991 года. Её граждане ездят в США на срок до 90 дней по ESTA — электронному разрешению, которое действует два года. По данным брифинга, так в США въезжают около 250 000 новозеландцев в год. Ещё в 2022 году министерство внутренней безопасности США потребовало от стран программы к 31 декабря 2026 года заключить EBSP. Суть — автоматическая проверка отпечатков пальцев граждан этих стран по базам судимостей в реальном времени при оформлении виз, ESTA и на границе. Документы Еврокомиссии, на которые ссылается RNZ, уточняют: после этого срока США будут оценивать выполнение требования при проверке участия стран в программе.",
"## Почему Новая Зеландия не готова",
"В брифинге от 16 сентября 2026 года чиновники пишут, что у страны нет цифровой системы для такого обмена, что соглашение в нынешнем виде противоречит законам Новой Зеландии, включая закон о защите частной информации, и что технически выполнить требования можно не раньше 2028 года. Оценки затрат и выгод не проводилось. Раздел о последствиях полностью закрыт.",
"Офис министра иностранных дел Уинстона Питерса ответил двумя фразами: переговоры с США идут конструктивно, оснований считать, что США лишат обладателей новозеландских паспортов безвиза, нет, и Новая Зеландия не единственная страна с похожими трудностями. Партия «Зелёных» требует от правительства объяснений до начала праздничного сезона.",
"## Что это значит для живущих в Новой Зеландии",
"Сейчас ничего не изменилось: ESTA выдаются и действуют по прежним правилам, оформлять их нужно только на официальном сайте esta.cbp.dhs.gov. Если вы получили гражданство Новой Зеландии и планируете поездку в США в 2027 году, имеет смысл оформить ESTA заранее и следить за новостями в январе. Тех, у кого паспорт только России, Украины или Беларуси, это не касается: эти страны не входят в программу, и для поездки в США им и так нужна виза. Резиденты Новой Зеландии без её гражданства ездят в США по правилам для паспорта своей страны. На въезд в саму Новую Зеландию эта история не влияет.",
]},
"en": {
"title": "US visa waiver for New Zealanders at risk? What the 31 December EBSP deadline means",
"desc": "The US visa waiver for New Zealanders could be at risk: Washington wants an EBSP data-sharing deal by 31 December 2026 and officials warned New Zealand cannot comply. What we know and what travellers should do.",
"keywords": "US visa waiver New Zealand, ESTA New Zealand, Visa Waiver Program, Enhanced Border Security Partnership, EBSP deadline, travel to the US from New Zealand, MFAT briefing, New Zealand news",
"body": [
"The New Zealand government is refusing to say whether it has signed or will sign the Enhanced Border Security Partnership (EBSP) with the United States, even though the deadline Washington set for all 42 Visa Waiver Program countries is three weeks away, RNZ reported on 9 and 11 December. A heavily redacted Ministry of Foreign Affairs and Trade (MFAT) briefing released on 9 December under the Official Information Act warns of \"possible restriction of visa waiver access\".",
"## What the US wants",
"New Zealand joined the Visa Waiver Program in 1991. Its citizens visit the US for up to 90 days on an ESTA, an electronic travel authorisation valid for two years, and the briefing says about 250,000 New Zealanders a year travel that way. In 2022 the US Department of Homeland Security told partner countries to conclude an EBSP by 31 December 2026. In practice that means real-time, automated fingerprint checks of a country's citizens against its criminal records when they apply for visas or ESTAs and at the border. European Commission documents cited by RNZ say that after the deadline DHS will assess compliance when reviewing countries' participation in the programme.",
"## Why New Zealand is not ready",
"In the briefing, dated 16 September 2026, officials say New Zealand lacks a digital system to do this, that the proposal breaches current New Zealand law including the Privacy Act, and that the country could not technically comply until at least 2028. No cost-benefit assessment has been done. The section on consequences is fully redacted.",
"Foreign Minister Winston Peters' office replied with two lines: officials are in constructive talks with the US, there is no reason to believe New Zealand passport holders will lose visa waiver access, and New Zealand will not be the only partner facing similar issues. The Green Party wants ministers to explain their plans before the holiday season.",
"## What it means for people living in New Zealand",
"Nothing has changed yet: ESTAs are issued and used under the existing rules, and you should only apply on the official site, esta.cbp.dhs.gov. If you have become a New Zealand citizen and plan a US trip in 2027, it makes sense to get your ESTA early and watch the news in January. If you hold only a Russian, Ukrainian or Belarusian passport, this does not affect you: those countries are not in the programme and you already need a US visa. Residents who hold New Zealand residence but not citizenship also travel on their own country's passport and visa rules. Entry to New Zealand itself is not affected.",
]},
"related": ["new-zealand-residence-permanent-resident-citizenship-2026", "new-zealand-visa-requirements-russia-ukraine-belarus-2026", "new-zealand-flights-from-europe-cyprus-arrival-2026", "new-zealand-travel-budget-2026", "new-zealand-nzeta-who-can-use-2026"]
},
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
 "new-zealand-second-bank-account-reserve-bank-cyber-attacks-december-2026": "nz-reserve-bank",
 "new-zealand-woolworths-online-shopping-down-cyber-attack-december-2026": "nz-supermarket",
 "new-zealand-hawkes-bay-total-fire-ban-waikoau-swannanoa-fires-december-2026": "nz-fire-engine",
 "new-zealand-us-visa-waiver-esta-ebsp-deadline-31-december-2026": "nz-airport",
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
from ._dec13 import NZ as _NZ13
ARTICLES.insert(0, _NZ13)
IMG[_NZ13["slug"]] = "nz-airport-arrival"

from ._dec14 import NZ as _NZ14
ARTICLES.insert(0, _NZ14)
IMG[_NZ14["slug"]] = "nz-bunnings"

from ._dec14_eve import NZ as _NZ14E
ARTICLES.insert(0, _NZ14E)
IMG[_NZ14E["slug"]] = "nz-fire-engine"

from ._dec15 import NZ as _NZ15
ARTICLES.insert(0, _NZ15)
IMG[_NZ15["slug"]] = "nz-eyrewell"

from ._dec16 import NZ as _NZ16
ARTICLES.insert(0, _NZ16)
IMG[_NZ16["slug"]] = "nz-pike-river-road"

from ._dec17 import NZ as _NZ17
ARTICLES.insert(0, _NZ17)
IMG[_NZ17["slug"]] = "nz-maunganui-mount"

from ._dec18_nz import NZ18 as _NZ18, NZ18_IMG as _NZ18_IMG
ARTICLES[0:0] = _NZ18
IMG.update(_NZ18_IMG)

from ._dec18_midday import NZ_MID as _NZ18_MID
ARTICLES.insert(0, _NZ18_MID)
IMG[_NZ18_MID["slug"]] = "nz-mahia"

from ._dec19_nz import NZ19 as _NZ19, NZ19_IMG as _NZ19_IMG
ARTICLES[0:0] = _NZ19
IMG.update(_NZ19_IMG)

from ._dec20_nz import NZ20 as _NZ20, NZ20_IMG as _NZ20_IMG
ARTICLES[0:0] = _NZ20
IMG.update(_NZ20_IMG)

from ._dec21_nz import NZ21 as _NZ21, NZ21_IMG as _NZ21_IMG
ARTICLES[0:0] = _NZ21
IMG.update(_NZ21_IMG)

from ._dec22_nz import NZ22 as _NZ22, NZ22_IMG as _NZ22_IMG
ARTICLES[0:0] = _NZ22
IMG.update(_NZ22_IMG)

from ._dec23_nz import NZ23 as _NZ23, NZ23_IMG as _NZ23_IMG
ARTICLES[0:0] = _NZ23
IMG.update(_NZ23_IMG)

from ._dec24_nz import NZ24 as _NZ24, NZ24_IMG as _NZ24_IMG
ARTICLES[0:0] = _NZ24
IMG.update(_NZ24_IMG)

from ._dec25_nz import NZ25 as _NZ25, NZ25_IMG as _NZ25_IMG
ARTICLES[0:0] = _NZ25
IMG.update(_NZ25_IMG)

from ._dec26_nz import NZ26 as _NZ26, NZ26_IMG as _NZ26_IMG
ARTICLES[0:0] = _NZ26
IMG.update(_NZ26_IMG)

from ._dec27_nz import NZ27 as _NZ27, NZ27_IMG as _NZ27_IMG
ARTICLES[0:0] = _NZ27
IMG.update(_NZ27_IMG)

from ._dec28_nz import NZ28 as _NZ28, NZ28_IMG as _NZ28_IMG
ARTICLES[0:0] = _NZ28
IMG.update(_NZ28_IMG)

from ._dec29_nz import NZ29 as _NZ29, NZ29_IMG as _NZ29_IMG
ARTICLES[0:0] = _NZ29
IMG.update(_NZ29_IMG)

# Midday news, 29 Dec 2026
ARTICLES.insert(0, {'slug': 'new-zealand-renti-data-breach-15558-users-rent-payments-december-2026',
 'country': 'new-zealand',
 'type': 'news',
 'date': '2026-12-29',
 'sources': [("1News: Kiwi tenants' payments targeted in rental platform cyber-attack (29 Dec 2026)",
              'https://www.1news.co.nz/2026/12/29/kiwi-tenants-payments-targeted-in-rental-platform-cyber-attack/'),
             ('Skykiwi: Renti data breach exposes information of more than 15,000 users (29 Dec 2026)',
              'https://news.skykiwi.com/na/zh/2026-12-29/557710.shtml')],
 'related': ['new-zealand-renting-tenancy-rules-2026',
             'new-zealand-bank-account-2026',
             'new-zealand-cost-of-living-by-city-2026',
             'new-zealand-first-weeks-checklist-2026',
             'new-zealand-sim-card-mobile-internet-2026'],
 'ru': {'title': 'Утечка данных Renti в Новой Зеландии: затронуты 15 558 пользователей, арендные платежи пытались '
                 'изменить',
        'desc': 'Утечка данных Renti в Новой Зеландии затронула 15 558 пользователей арендной платформы. У 56 человек '
                'пытались вмешаться в оплату аренды; компания сообщила, что отменила эти транзакции.',
        'keywords': 'утечка данных Renti, Renti Новая Зеландия, оплата аренды Новая Зеландия, кибератака арендная '
                    'платформа, персональные данные арендаторов',
        'body': ['Утечка данных Renti в Новой Зеландии затронула 15 558 пользователей этой онлайн-платформы для аренды '
                 'жилья. Кроме того, неизвестные попытались вмешаться в арендные платежи 56 пользователей. Об этом 29 '
                 'декабря 2026 года сообщила телекомпания 1News, получившая заявление соосновательницы Renti Клаудии '
                 'Смит.',
                 '## Что произошло с платежами',
                 'Смит сообщила, что компания обнаружила утечку 28 декабря и быстро локализовала её. По её словам, '
                 'подозрительные транзакции заметили сразу и аннулировали до того, как они были обработаны. С '
                 'пострадавшими пользователями Renti связывается напрямую, чтобы урегулировать их платежи.',
                 'Компания не уточнила, каким именно способом пытались вмешаться в платежи, и не назвала суммы. 1News '
                 'задала вопрос о возможной пропаже денег после сообщений в социальных сетях от людей, '
                 'представлявшихся пользователями Renti.',
                 '## Какие сведения стали доступны',
                 'У 8 865 пользователей получили доступ к имени, адресу электронной почты, номеру мобильного телефона '
                 'и сведениям о домашних животных. Ещё у 6 693 человек, помимо этого, стали доступны дата рождения, '
                 'текущий адрес и состав домохозяйства.',
                 'По утверждению Renti, злоумышленники не получили данные кредитных и дебетовых карт или другую '
                 'финансовую информацию. Официальные документы, удостоверяющие личность, рекомендации и результаты '
                 'проверки кредитной истории также не были затронуты.',
                 'Компания заявила, что уведомила всех пострадавших пользователей и соответствующие ведомства. '
                 'Уязвимость закрыта, но перед полным восстановлением сервиса Renti проводит дополнительные проверки. '
                 'Извиняясь перед пользователями, Смит добавила, что учётные записи более чем миллиона остальных '
                 'клиентов платформы не пострадали.',
                 '## Что это значит для живущих в Новой Зеландии',
                 'Арендаторам, которые платят через Renti, стоит проверить в своём банковском приложении, прошла ли '
                 'последняя оплата аренды, и при необходимости уточнить у арендодателя или управляющего, получил ли он '
                 'деньги. Если платёж был приостановлен, сохраните переписку и подтверждения платежей.',
                 'Даже без банковских данных имя, телефон и адрес можно использовать для убедительных мошеннических '
                 'сообщений. Будьте осторожны, если вам придёт письмо или SMS якобы от Renti, арендодателя или банка с '
                 'просьбой перейти по ссылке, сообщить код или перевести арендную плату на новый счёт. Любое изменение '
                 'платёжных реквизитов лучше подтвердить по номеру телефона, который вы знали раньше.',
                 'Этот случай произошёл в череде предновогодних киберинцидентов в Новой Зеландии: ранее о '
                 'несанкционированном доступе к данным сообщали, в частности, телекоммуникационная компания Spark и '
                 'поставщик пенсионных накоплений KiwiSaver — Booster.']},
 'en': {'title': 'Renti data breach in New Zealand: 15,558 users affected and rent payments targeted',
        'desc': 'Renti data breach in New Zealand: personal information of 15,558 users of the rental platform was '
                "accessed. The company says it cancelled attempts to interfere with 56 users' rent payments.",
        'keywords': 'Renti data breach, Renti New Zealand, rent payments New Zealand, rental platform cyber attack, '
                    'tenant personal information',
        'body': ['The Renti data breach in New Zealand has affected 15,558 users of the online tenancy platform, whose '
                 'personal information was accessed, and there was an attempt to interfere with the rent payments of '
                 '56 users. 1News reported this on 29 December 2026 after receiving a statement from Renti co-founder '
                 'Claudia Smith.',
                 '## What happened to the payments',
                 'Smith said the company detected the breach on 28 December and acted quickly to contain it. According '
                 'to her, the suspicious transactions were spotted immediately and voided before they were processed. '
                 'Renti is working directly with the affected users to sort out their payments.',
                 'The company did not say exactly how the payments were targeted or disclose the amounts involved. '
                 '1News had asked whether any money had been taken after social media posts from apparent Renti users '
                 'about possible unauthorised transactions.',
                 '## What information was accessed',
                 'For 8,865 users, the information included their name, email address, mobile number and pet details. '
                 'For another 6,693 users, it also included their date of birth, current address and household '
                 'make-up.',
                 'Renti said no credit or debit card details or other financial information were accessed. Official '
                 'identity documents, references and credit checks were not accessed either.',
                 'The company said it had notified all affected users and the relevant authorities. The initial '
                 'vulnerability has been closed, but Renti is carrying out further checks before fully restoring its '
                 'service. Apologising to users, Smith added that the accounts of more than a million other customers '
                 'were not affected.',
                 '## What it means for people living in New Zealand',
                 'Tenants who pay rent through Renti should check their banking app to see whether their latest rent '
                 'payment went through and, if necessary, ask their landlord or property manager whether it arrived. '
                 'If a payment was paused, keep any correspondence and proof of payment.',
                 'Even without bank details, a name, phone number and address can be used to write convincing scam '
                 'messages. Be careful with any email or text that appears to come from Renti, a landlord or a bank '
                 'and asks you to click a link, share a code or send rent to a new account. Confirm any change of '
                 'payment details using a phone number you already knew.',
                 'The incident is part of a series of cyber incidents in New Zealand over the holiday period. '
                 'Telecommunications company Spark and KiwiSaver provider Booster had earlier reported unauthorised '
                 'access to data.']}})
IMG['new-zealand-renti-data-breach-15558-users-rent-payments-december-2026'] = 'nz-aro-valley-wellington-2912m'

from ._dec30_nz import NZ30 as _NZ30, NZ30_IMG as _NZ30_IMG
ARTICLES[0:0] = _NZ30
IMG.update(_NZ30_IMG)

from ._dec31_nz import NZ31 as _NZ31, NZ31_IMG as _NZ31_IMG
ARTICLES[0:0] = _NZ31
IMG.update(_NZ31_IMG)

from ._jan01_nz import JAN01 as _JAN01, JAN01_IMG as _JAN01_IMG
ARTICLES[0:0] = _JAN01
IMG.update(_JAN01_IMG)
