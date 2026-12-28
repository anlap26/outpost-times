"""New Zealand daily news of 28 Dec 2026 (ru + en). Inserted at the top of new_zealand.py."""

D28 = "2026-12-28"

NZH_SPARK = ("NZ Herald: Spark data breach exposes personal information of about 85,000 customers (28 December 2026)", "https://www.nzherald.co.nz/nz/spark-data-breach-exposes-personal-information-of-about-85000-customers/P6VN4HRXRNB35PA7BKPS5FECBU/")
CLM_SPARK = ("Chris Lynch Media: Personal information of 85,000 Spark customers accessed in security breach (28 December 2026)", "https://www.chrislynchmedia.com/news-item/personal-information-of-85000-spark-customers-accessed-in-security-breach")

WDC_OAM = ("Waitaki District Council: Boil Water Notice issued for Oamaru Supply (27 December 2026)", "https://www.waitaki.govt.nz/News/Boil-Water-Notice-issued-for-oamaru-Supply")
RNZ_OAM = ("RNZ: Ōamaru on boil-water notice after test finds E. coli (27 December 2026)", "https://www.rnz.co.nz/news/health/3372633/oamaru-on-boil-water-notice-after-test-finds-e-coli")
RNZ_OAM2 = ("RNZ: Oamaru to endure boil water notice for days longer (28 December 2026)", "https://www.rnz.co.nz/news/environment/3377265/oamaru-to-endure-boil-water-notice-for-days-longer")

RNZ_WX = ("RNZ: Weather: Last week of 2026 brings the heat, cloud and rain (28 December 2026)", "https://www.rnz.co.nz/news/weather/3376560/weather-last-week-of-2026-brings-the-heat-cloud-and-rain")

RNZ_CLAM = ("RNZ: Invasive freshwater clam found in Lake Tarawera cannot be eradicated (28 December 2026)", "https://www.rnz.co.nz/news/regional/3373776/invasive-freshwater-clam-found-in-lake-tarawera-cannot-be-eradicated")

SPARK = {
"slug": "new-zealand-spark-data-breach-85000-customers-personal-information-december-2026",
"country": "new-zealand", "type": "news", "date": D28,
"sources": [NZH_SPARK, CLM_SPARK],
"related": ["new-zealand-sim-card-mobile-internet-2026",
            "new-zealand-hellofresh-cyber-attack-customer-information-foodstuffs-sites-down-december-2026",
            "new-zealand-police-intelligence-system-hacked-riod-information-retrieved-december-2026",
            "new-zealand-bank-account-2026", "new-zealand-first-weeks-checklist-2026"],
"ru": {
"title": "Утечка данных в Spark: без разрешения получен доступ к личной информации около 85 000 клиентов",
"desc": "Крупнейший оператор связи Новой Зеландии Spark сообщил, что в День подарков, 26 декабря, посторонние получили доступ к именам, адресам электронной почты, номерам телефонов и номерам счетов около 85 000 клиентов. Примерно у 2000 клиентов стали известны и домашние адреса. Банковские данные, пароли и документы, удостоверяющие личность, не затронуты.",
"keywords": "Spark, Skinny, утечка данных, кибератака, личная информация клиентов, фишинг, Privacy Commissioner, мобильная связь, новости Новой Зеландии",
"body": [
"Крупнейшая телекоммуникационная компания Новой Зеландии Spark стала очередной жертвой утечки данных в декабре: без разрешения был получен доступ к личной информации около 85 000 её клиентов. Об этом компания сообщила в понедельник, 28 декабря, и принесла клиентам извинения.",
"## Что произошло",
"По словам представителя Spark, 26 декабря, в День подарков, компания в качестве меры предосторожности отключила сайты Spark и Skinny (это бренд Spark), когда заметила подозрительную активность. «Подозрительная активность была остановлена, введены дополнительные меры безопасности, и оба сайта были восстановлены тем же вечером», — говорится в заявлении компании, которое приводит NZ Herald.",
"Расследование показало, что среди полученных данных были имена и фамилии клиентов, адреса электронной почты, номера телефонов и номера счетов в Spark. Примерно у 2000 клиентов был получен доступ и к домашним адресам.",
"## Какие данные не пострадали",
"Spark подчёркивает, что её основные системы не были скомпрометированы. «Важно отметить, что эта информация не включает данные кредитных карт или банковские реквизиты, пароли или документы, удостоверяющие личность», — заявил представитель компании в комментарии Chris Lynch Media.",
"«Мы понимаем, что любой несанкционированный доступ к информации клиентов вызывает беспокойство, и искренне извиняемся перед нашими клиентами», — говорится в заявлении. Компания уведомила Управление уполномоченного по вопросам конфиденциальности (Office of the Privacy Commissioner) и начала напрямую связываться с пострадавшими клиентами, чтобы сообщить, какие именно данные были получены и какие шаги помогут защититься в интернете.",
"По данным Spark, все системы работают, дополнительные меры безопасности действуют. Клиенты могут, как обычно, пользоваться сайтом, приложением, магазинами и колл-центрами компании.",
"## Декабрьская волна кибератак",
"Случай со Spark продолжает череду инцидентов, о которых стало известно в праздничные дни. Ранее сообщалось о кибератаках на сайты супермаркетов New World и Pak'nSave, сервис доставки еды HelloFresh, страховщика FMG, Береговую охрану и систему оперативной разведки полиции. В ноябре Национальный центр кибербезопасности (NCSC) сообщил, что зафиксировал самый загруженный квартал за два года: около 1700 инцидентов с июля по сентябрь.",
"## Что это значит для живущих в Новой Зеландии",
"Если вы клиент Spark или Skinny, проверьте почту и сообщения от компании, но относитесь к ним внимательно. Мошенники часто пользуются такими новостями и рассылают письма и SMS «от имени оператора» со ссылками на поддельные страницы. Не переходите по ссылкам из неожиданных сообщений и не сообщайте пароли, коды из SMS и данные карты. Если хотите проверить, что происходит с вашим аккаунтом, откройте приложение или сайт Spark сами, набрав адрес вручную, или позвоните в поддержку по номеру с официального сайта.",
"Даже если банковские данные не утекли, имя, телефон, электронная почта и домашний адрес помогают мошенникам выглядеть убедительно. Будьте особенно осторожны со звонками, в которых собеседник знает ваши данные и просит «подтвердить» платёж или установить программу удалённого доступа. Тем, кто недавно переехал и только подключил местный номер, полезно заранее узнать, как их оператор обычно связывается с клиентами, и не отвечать на просьбы перейти по ссылке для «проверки аккаунта».",
]},
"en": {
"title": "Spark data breach: personal information of about 85,000 customers accessed without authorisation",
"desc": "New Zealand's largest telecommunications company, Spark, says that on Boxing Day, 26 December, outsiders accessed the names, email addresses, phone numbers and account numbers of about 85,000 customers. The physical addresses of about 2,000 customers were also accessed. Banking details, passwords and identification documents were not affected.",
"keywords": "Spark, Skinny, data breach, cyber attack, customer personal information, phishing, Privacy Commissioner, mobile providers, New Zealand news",
"body": [
"New Zealand's biggest telecommunications company, Spark, is the latest to suffer a data breach in December: the personal information of about 85,000 of its customers was accessed without authorisation. The company disclosed this on Monday 28 December and apologised to customers.",
"## What happened",
"According to a Spark spokesperson, on Boxing Day, 26 December, the company took the Spark and Skinny websites offline as a precaution after becoming aware of suspicious activity (Skinny is a Spark brand). \"The suspicious activity was shut down, additional security measures implemented, and both websites were reinstated the same evening,\" the company said in a statement quoted by the NZ Herald.",
"The investigation found that the information accessed included customers' first and last names, email addresses, phone numbers and Spark account numbers. The physical addresses of about 2,000 customers were also accessed.",
"## What was not affected",
"Spark stresses that its core systems were not compromised. \"Importantly, the information does not include credit card or banking details, passwords, or identification documents,\" a company spokesperson told Chris Lynch Media.",
"\"We understand that any unauthorised access to customer information is concerning, and we sincerely apologise to our customers,\" the statement said. Spark has notified the Office of the Privacy Commissioner and has started contacting affected customers directly to explain what data was accessed and what steps they can take to keep themselves safe online.",
"Spark says all its systems are operational, with extra security measures in place. Customers can continue to use its website, app, stores and call centres as usual.",
"## A December wave of cyber attacks",
"The Spark case adds to a string of incidents that came to light over the holidays. Earlier reports covered cyber attacks on the New World and Pak'nSave supermarket websites, the meal-kit company HelloFresh, the insurer FMG, Coastguard and a police operational intelligence system. In November, the National Cyber Security Centre (NCSC) said it had recorded its busiest quarter in two years, with about 1,700 incidents between July and September.",
"## What it means for people living in New Zealand",
"If you are a Spark or Skinny customer, check your email and messages from the company, but treat them carefully. Scammers often exploit news like this by sending emails and texts \"from your provider\" with links to fake pages. Do not follow links in unexpected messages, and never share passwords, SMS codes or card details. If you want to check what is happening with your account, open the Spark app or website yourself by typing the address, or call support on a number from the official website.",
"Even though banking details were not leaked, a name, phone number, email address and home address can help scammers sound convincing. Be especially wary of calls where the person knows your details and asks you to \"confirm\" a payment or install remote-access software. If you have moved recently and have just set up a local number, it helps to find out in advance how your provider normally contacts customers, and not to respond to requests to follow a link to \"verify your account\".",
]},
}

OAMARU = {
"slug": "oamaru-boil-water-notice-e-coli-waitaki-district-december-2026",
"country": "new-zealand", "type": "news", "date": D28,
"sources": [WDC_OAM, RNZ_OAM, RNZ_OAM2],
"related": ["new-zealand-healthcare-gp-enrolment-2026", "new-zealand-north-vs-south-island-2026",
            "new-zealand-itinerary-2-3-weeks-2026", "new-zealand-travel-budget-2026",
            "new-zealand-first-weeks-checklist-2026"],
"ru": {
"title": "Оамару: весь город кипятит воду после обнаружения кишечной палочки, запрет продлится ещё несколько дней",
"desc": "Совет округа Уаитаки ввёл предупреждение о кипячении воды для всей системы водоснабжения Оамару, включая населённые пункты до Моераки, после положительных тестов на E. coli. Результаты тестов противоречивы, пробы отправлены в независимую лабораторию. Мэр округа говорит, что кипятить воду придётся ещё как минимум несколько дней.",
"keywords": "Оамару, кипячение воды, E. coli, кишечная палочка, Waitaki District Council, Отаго, питьевая вода, путешествие по Южному острову, новости Новой Зеландии",
"body": [
"Жителям и гостям Оамару на северо-востоке Отаго приходится кипятить водопроводную воду. Совет округа Уаитаки (Waitaki District Council) распространил предупреждение о кипячении воды на всю систему водоснабжения Оамару, и, по словам мэра, оно сохранится ещё как минимум несколько дней.",
"## Как всё началось",
"По данным совета, 25 декабря был получен положительный результат теста на кишечную палочку (E. coli) в пробе, взятой накануне в районе Ардгован. За два дня до этого там ремонтировали водопроводную трубу. В качестве меры предосторожности в Рождество совет ввёл предупреждение для затронутых домов, а жителей оповестили обходом и листовками в почтовых ящиках.",
"26 декабря пришли новые положительные результаты, в том числе из зоны Tower Zone, и предупреждение расширили на более широкую часть сети. При этом пробы из района South Hill дали отрицательный результат.",
"## Противоречивые результаты",
"Результаты, полученные утром 27 декабря, оказались смешанными. Утренние пробы 26 декабря из Ардгована, Tower Zone и South Hill были отрицательными, а дневные пробы того же дня из Tower Zone и South Hill — положительными. Два насоса, которые стоят рядом и подают воду из одного источника, показали разные результаты: один положительный, другой отрицательный. Совет называет эти результаты необычными и противоречивыми и выясняет их причину.",
"При этом уровень хлора во всех пробах остаётся в ожидаемых пределах, то есть вода обеззараживается. Совет подчёркивает, что на данный момент нет признаков загрязнения всей системы, но исключить более широкую проблему пока нельзя, поэтому предупреждение действует для всех, кто подключён к водоснабжению Оамару, вплоть до Моераки на юге. Пробы также отправлены в независимую лабораторию в Данидине, результаты ожидаются через несколько дней.",
"## Что говорит мэр",
"Мэр округа Уаитаки Мел Тавендейл рассказала RNZ, что показатели «скачут»: в одних местах уровень очень высокий, в других — нулевой. «Мы пытаемся понять, что происходит, но пока нам действительно нужно, чтобы люди кипятили воду», — сказала она. По её словам, до ясности остаётся минимум три дня, «и это при условии, что завтрашний тест будет без E. coli». Три супермаркета города распродали бутилированную воду и пополняют запасы, а в дома престарелых и больницу воду доставляют цистернами.",
"## Что это значит для живущих в Новой Зеландии",
"Если вы живёте в Оамару или остановились там в поездке по Южному острову, кипятите всю воду для питья, чистки зубов и приготовления еды или используйте бутилированную. По словам мэра, воду из-под крана можно использовать для туалета, стирки и мытья посуды в посудомоечной машине на горячем режиме с сушкой. Предупреждение снимут только после трёх подряд отрицательных результатов тестов. Обновления совет публикует на своём сайте и в Facebook, а также рассылает через приложение Antenno и SMS. Путешественникам на машине или кемпере стоит запастись бутилированной водой заранее, до въезда в город, и уточнить у хозяев жилья или кемпинга, подключены ли они к городской сети.",
]},
"en": {
"title": "Ōamaru: whole town boiling water after E. coli found, notice to stay for several more days",
"desc": "Waitaki District Council has issued a boil water notice for the entire Ōamaru water supply, including settlements through to Moeraki, after positive E. coli tests. The test results are inconsistent and samples have been sent to an independent laboratory. The district mayor says people will need to boil water for at least several more days.",
"keywords": "Ōamaru, boil water notice, E. coli, Waitaki District Council, Otago, drinking water, South Island road trip, New Zealand news",
"body": [
"Residents and visitors in Ōamaru, in north-east Otago, are having to boil their tap water. Waitaki District Council has extended a boil water notice to the entire Ōamaru water supply and, according to the mayor, it will stay in place for at least several more days.",
"## How it started",
"The council says that on 25 December it received a positive E. coli test result from a sample taken the previous day in the Ardgowan area. A water pipe had been repaired there two days earlier. As a precaution, on Christmas Day the council issued a boil water notice for the affected properties, and residents were told through door-knocking and letterbox drops.",
"On 26 December, further positive results came in, including one in the Tower Zone, and the notice was extended to a wider part of the network. Samples from the South Hill area, however, were negative.",
"## Inconsistent results",
"Results received on the morning of 27 December were mixed. Morning samples on 26 December from Ardgowan, the Tower Zone and South Hill were negative, while afternoon samples the same day from the Tower Zone and South Hill were positive. Two pumps that sit alongside each other and use the same source water gave different results: one positive and one negative. The council calls these results unusual and inconsistent and is investigating why.",
"Chlorine levels in all samples remain within the expected range, which indicates the water is being disinfected. The council stresses that there is currently no indication that the entire supply is contaminated, but a wider issue cannot yet be ruled out, so the notice applies to everyone connected to the Ōamaru supply, as far south as Moeraki. Samples have also been sent to an independent laboratory in Dunedin, with results expected in a few days.",
"## What the mayor says",
"Waitaki District mayor Mel Tavendale told RNZ the readings were \"jumping around\": some were extremely high, while others were zero. \"So we're trying to basically work out what is going on but in the interim we really need to get people boiling water,\" she said. She said it would be at least three days before things were clear, \"and that's presuming that tomorrow is free of E. coli\". The town's three supermarkets sold out of bottled water and were restocking, and tankers were supplying aged care facilities and the hospital.",
"## What it means for people living in New Zealand",
"If you live in Ōamaru or are staying there on a South Island trip, boil all water used for drinking, brushing teeth and preparing food, or use bottled water. According to the mayor, tap water can still be used for toilets, washing clothes, and dishes in a dishwasher on a hot cycle with drying. The notice will be lifted only after three consecutive negative test results. The council posts updates on its website and Facebook page and sends them through the Antenno app and text messages. If you are travelling by car or campervan, buy bottled water before you arrive in town, and ask your accommodation or campsite whether it is connected to the town supply.",
]},
}

WEATHER = {
"slug": "new-zealand-new-year-weather-forecast-heat-rain-severe-gales-december-2026",
"country": "new-zealand", "type": "news", "date": D28,
"sources": [RNZ_WX],
"related": ["new-zealand-climate-weather-by-region-2026", "new-zealand-when-to-go-seasons-2026",
            "new-zealand-christmas-day-weather-2026-metservice-forecast-wind-watch",
            "new-zealand-public-holidays-2027-dates-annual-leave", "new-zealand-campervan-freedom-camping-2026"],
"ru": {
"title": "Погода на последней неделе 2026 года: жара на востоке, дожди на юге и возможный штормовой ветер в новогоднюю ночь",
"desc": "Последняя неделя 2026 года в Новой Зеландии начинается в основном солнечно, но закончится облаками и ливнями. В понедельник, 28 декабря, в Гисборне ожидалось до 32 °C. К Новому году MetService предупреждает о возможных сильных штормовых ветрах, когда фронт будет двигаться на северо-восток через Южный остров.",
"keywords": "погода Новая Зеландия, прогноз MetService, Новый год 2027, штормовой ветер, дождь, жара, Гисборн, Крайстчерч, новости Новой Зеландии",
"body": [
"Последняя неделя 2026 года в Новой Зеландии начинается в основном с солнца, но к её концу во многие регионы придут облака и дожди, пишет RNZ со ссылкой на MetService. Для тех, кто планирует встречать Новый год на улице, это важная деталь.",
"## Понедельник, 28 декабря",
"На Северном острове понедельник в основном сухой, облака держатся на западных побережьях. С юга и запада подходит фронт, поэтому в городах Южного острова — Крайстчерче, Куинстауне и Инверкаргилле — пригодятся зонты. На восточных побережьях усиливается северо-западный ветер.",
"Самым жарким местом дня стал Гисборн — до 32 °C, следом Бленем с 31 °C. На восточном побережье Северного острова, от Тауранги до Мастертона, ожидалось 27–29 °C, в Крайстчерче — 29 °C, в Нельсоне — 25 °C. Холоднее всего было на островах Чатем и Стьюарт — около 12 °C, в Инверкаргилле и Куинстауне — около 13 °C.",
"## Где дождь",
"Дожди распределены неравномерно. В Нортленде, Окленде и на Короманделе — облачные периоды с отдельными ливнями. От Уаикато до Таранаки утром и вечером возможна морось, но днём будут ясные промежутки. В частях Кентербери и Отаго дождь распространяется на север во второй половине дня. В Саутленде и Клуте временами идёт дождь, днём местами сильный.",
"Синоптик MetService Итан Уолтон-Джонс сказал, что облака над Кентербери должны разойтись утром, и в Крайстчерче и к северу от Ашбертона будет ясно. В районе Уэст-Мелтона, где пожарные продолжают бороться с пожаром, выжегшим около 2900 гектаров, ветер, по его словам, останется слабым.",
"С ночи на вторник дожди должны перейти на Северный остров, особенно на его запад.",
"## Где будет ясно",
"В заливе Пленти, Роторуа, Таупо, Тайхапе и от Вангануи до Веллингтона облачно утром и вечером, а в остальное время ясно. От Гисборна до Уаирарапы, а также в Нельсоне и Марлборо днём в основном ясно, ночью облачнее.",
"## Новый год",
"В день Нового года на Северном острове облачно с отдельными ливнями, но на востоке в основном ясно. Южному острову повезло меньше: на западе возможен сильный дождь, который будет распространяться на север, в остальных районах облачно, с отдельными дождями, которые позже ослабнут.",
"MetService предупреждает о возможных сильных штормовых ветрах в некоторых районах, когда фронт будет двигаться на северо-восток через Южный остров и вечером достигнет юга Северного острова. Перед фронтом дует сильный северо-западный ветер, а на юге Южного острова после его прохождения — сильный западный. Метеоролог MetService Аланна Берроуз в воскресенье сказала, что вероятность повышения уровня предупреждения невелика, но синоптики следят за высокогорными районами центрального и северного Кентербери, а также за Веллингтоном и Уаирарапой.",
"## Что это значит для живущих в Новой Зеландии",
"Если вы планируете поездку или праздник на открытом воздухе в конце недели, проверьте прогноз MetService для своего региона ближе к дате: ситуация с ветром может измениться. Тем, кто путешествует на кемпере по Южному острову, стоит учитывать сильный дождь на западном побережье и порывистый ветер: в сильный ветер высокий кемпер вести сложнее, особенно на открытых участках и мостах. Жителям районов, где действуют ограничения на разведение огня, в ветреную погоду нужно быть особенно осторожными. Актуальные предупреждения публикуются на сайте MetService.",
]},
"en": {
"title": "Weather for the last week of 2026: heat in the east, rain in the south and possible severe gales on New Year's Eve",
"desc": "The last week of 2026 in New Zealand starts mostly sunny but will end with cloud and showers. On Monday 28 December, Gisborne was forecast to reach 32 °C. Towards New Year, MetService warns of possible severe gales as a front moves north-east over the South Island.",
"keywords": "New Zealand weather, MetService forecast, New Year 2027, severe gales, rain, heat, Gisborne, Christchurch, New Zealand news",
"body": [
"The last week of 2026 in New Zealand starts off mostly sunny, but by the end of it cloud and rain will reach many regions, RNZ reports, citing MetService. For anyone planning to see in the New Year outdoors, that matters.",
"## Monday 28 December",
"Monday is mostly dry in the North Island, with cloud on the western-facing coasts. A front is moving in from the south and west, so South Island cities such as Christchurch, Queenstown and Invercargill will need umbrellas. Stronger north-westerly winds are blowing on the eastern coasts.",
"Gisborne was the hottest place of the day, with a high of 32 °C, followed closely by Blenheim at 31 °C. The east coast of the North Island, from Tauranga to Masterton, was forecast to reach 27–29 °C, Christchurch 29 °C and Nelson 25 °C. The coldest spots were the Chatham Islands and Stewart Island at about 12 °C, and Invercargill and Queenstown at about 13 °C.",
"## Where it will rain",
"The rain is patchy. Northland, Auckland and the Coromandel have cloudy periods with isolated showers. From Waikato to Taranaki there may be drizzle in the morning and evening, with fine breaks during the day. In parts of Canterbury and Otago, scattered rain spreads north in the afternoon. Southland and Clutha have occasional rain, which could be heavy during the afternoon.",
"MetService forecaster Ethan Walton-Jones said cloud over Canterbury should clear in the morning, bringing fine weather to Christchurch and areas north of Ashburton. In the West Melton area, where firefighters are still battling a blaze that has burned about 2,900 hectares, he said winds were expected to remain light.",
"From Monday night into Tuesday, the wet weather is expected to move into the North Island, particularly in the west.",
"## Where it will be fine",
"Bay of Plenty, Rotorua, Taupō, Taihape and Whanganui to Wellington will have some morning and evening cloud but otherwise fine weather. From Gisborne to Wairarapa, and in Nelson and Marlborough, it will be mostly fine during the day and cloudier at night.",
"## New Year",
"On New Year's Eve day, the North Island will be cloudy with scattered showers, but mainly fine in the east. The South Island is less lucky: heavy rain is possible in the west, spreading northwards, while elsewhere it will be cloudy with scattered rain that should ease later in the day.",
"MetService is warning of possible severe gales in some areas as the front moves north-east over the South Island, reaching the lower North Island in the evening. Strong north-west winds precede the front, changing to strong westerlies in the south of the South Island after it passes. MetService meteorologist Alanna Burrows said on Sunday that the risk of the warning being upgraded is low, but forecasters are watching the high country of mid and north Canterbury, as well as Wellington and Wairarapa.",
"## What it means for people living in New Zealand",
"If you are planning a trip or an outdoor celebration later in the week, check the MetService forecast for your region closer to the day, as the wind outlook may change. If you are travelling by campervan around the South Island, allow for heavy rain on the west coast and gusty winds: a high campervan is harder to drive in strong wind, especially on exposed roads and bridges. People in areas with fire restrictions need to be especially careful in windy weather. Current warnings are published on the MetService website.",
]},
}

CLAM = {
"slug": "new-zealand-gold-clam-lake-tarawera-te-arawa-lakes-boat-restrictions-december-2026",
"country": "new-zealand", "type": "news", "date": D28,
"sources": [RNZ_CLAM],
"related": ["new-zealand-hobbiton-rotorua-waitomo-2026", "new-zealand-when-to-go-seasons-2026",
            "new-zealand-campervan-freedom-camping-2026", "new-zealand-climate-weather-by-region-2026",
            "new-zealand-travel-budget-2026"],
"ru": {
"title": "Золотистая мидия в озере Таравера: лодки и снаряжение с озёр Те-Арава нельзя перевозить на другие водоёмы 30 дней",
"desc": "Biosecurity New Zealand сообщила, что инвазивную золотистую мидию (Corbicula fluminea), найденную в озере Таравера, невозможно уничтожить в больших водоёмах. С 23 декабря действуют ограничения: лодки, каяки и снаряжение, использованные в одном из 14 озёр Те-Арава, нельзя переносить на другие озёра и реки в течение 30 дней.",
"keywords": "золотистая мидия, Corbicula fluminea, озеро Таравера, озёра Те-Арава, Роторуа, Biosecurity New Zealand, Check Clean Dry, лодки, каяки, новости Новой Зеландии",
"body": [
"Инвазивную пресноводную золотистую мидию, обнаруженную в озере Таравера недалеко от Роторуа, невозможно уничтожить, сообщила Biosecurity New Zealand. Чтобы вредитель не распространился дальше, ведомство ужесточило правила для всех 14 озёр Те-Арава.",
"## Что произошло",
"До сих пор золотистую мидию (Corbicula fluminea) удавалось удерживать в реке Уаикато. «Нам удавалось сдерживать её в реке Уаикато уже три года, поэтому мы очень надеялись, что наши ограничения работают», — сказала исполняющая обязанности директора по управлению вредителями Biosecurity New Zealand Кэтрин Дати. По её словам, пока неизвестно, как мидия попала в Тараверу, но её микроскопические личинки могут переноситься разными способами: «Личинки микроскопические и могут прикрепляться к чему угодно. Даже к такой простой вещи, как купальник, или находиться в воде, которую везут в лодке».",
"## Новые ограничения",
"Новое уведомление о контролируемой зоне (Controlled Area Notice) заменяет прежние меры на озёрах и вводит временные ограничения на перемещение лодок, каяков, других плавсредств и снаряжения для отдыха. Лодки, каяки и снаряжение, которые использовались в одном из 14 озёр Те-Арава, нельзя перевозить на другое озеро или водоём в течение 30 дней. Снаряжение, которое в предыдущие 30 дней использовалось на заражённом участке реки Уаикато, также запрещено спускать на воду в любом из озёр Те-Арава.",
"Ограничения действуют с 23 декабря и будут пересмотрены до конца января. По словам Дати, пока неизвестно, распространилась ли мидия на другие озёра: «Насколько нам известно, в других озёрах её сейчас нет». Региональный совет Бей-оф-Пленти и Te Arawa Lakes Trust проведут масштабное обследование после рождественских праздников.",
"Дати объяснила, что уничтожить мидию в таких больших озёрах, как Таравера, сейчас невозможно. Ранее ведомство уничтожило похожий вид в небольшом искусственном озере, но для этого потребовались месяцы химической обработки. Золотистая мидия быстро размножается, образует плотные колонии, нарушает пресноводные экосистемы и может засорять инфраструктуру.",
"## Закрытые лодочные спуски и волонтёры",
"В День подарков, 26 декабря, лодочные спуски на озёрах Таравера и Окатаина временно закрыли, чтобы остановить распространение мидии. Это было сделано по просьбе регионального совета Бей-оф-Пленти, одновременно действует рахуи, ограничивающий моторные лодки. Te Arawa Lakes Trust сообщил, что помогать вызвались более 70 волонтёров. Председатель траста Уоллас Хаумаха сказал, что сотрудники траста сталкиваются с расистскими оскорблениями, и призвал недовольных выражать несогласие без расизма.",
"Нарушителям новых ограничений грозит преследование и штрафы по Закону о биобезопасности. Летом у лодочных спусков и в местах отдыха будут работать волонтёры-информаторы, а ведомство продвигает по всей стране правило Check, Clean, Dry — проверить, очистить и высушить снаряжение.",
"## Что это значит для живущих в Новой Зеландии",
"Если вы катаетесь на лодке, каяке, сапборде или рыбачите, планируйте маршрут с учётом правила 30 дней: снаряжение с озёр Те-Арава нельзя сразу везти на другое озеро или реку. После каждого водоёма тщательно мойте и сушите лодку, вёсла, обувь, купальники и рыболовные снасти, а воду из лодки сливайте на берегу. Перед поездкой на озёра в районе Роторуа проверьте, открыты ли нужные лодочные спуски. Путешественникам, которые берут напрокат каяки или лодки, стоит уточнить у прокатчика, где снаряжение использовалось раньше и как его обработали.",
]},
"en": {
"title": "Gold clam in Lake Tarawera: boats and gear from the Te Arawa lakes cannot move to other waterways for 30 days",
"desc": "Biosecurity New Zealand says the invasive gold clam (Corbicula fluminea) found in Lake Tarawera cannot be eradicated from large waterways. Since 23 December, boats, kayaks and gear used in one of the 14 Te Arawa lakes cannot be taken to another lake or waterway for 30 days.",
"keywords": "gold clam, Corbicula fluminea, Lake Tarawera, Te Arawa lakes, Rotorua, Biosecurity New Zealand, Check Clean Dry, boats, kayaks, New Zealand news",
"body": [
"The invasive freshwater gold clam found in Lake Tarawera, near Rotorua, cannot be eradicated, Biosecurity New Zealand says. To stop the pest spreading further, the agency has tightened rules across all 14 Te Arawa lakes.",
"## What happened",
"Until now, the gold clam (Corbicula fluminea) had been contained to the Waikato River. \"We managed to keep it contained to the Waikato River for three years now, so we were quite hopeful that our restrictions had worked,\" said Catherine Duthie, Biosecurity New Zealand's acting director of pest management. She said it was not known how the clam entered Lake Tarawera, but its microscopic larvae could be transported in several ways: \"The larvae are microscopic and can attach themselves to any number of things. So even something as simple as a swimsuit or within water that's been carried in a boat.\"",
"## The new restrictions",
"A new Controlled Area Notice replaces existing controls across the lakes and brings temporary restrictions on the movement of boats, kayaks, other watercraft and recreational gear. Boats, kayaks and recreational equipment used in one of the 14 Te Arawa lakes cannot be taken to another lake or waterway for 30 days. Equipment used in an affected section of the Waikato River in the previous 30 days is also prohibited from entering any of the Te Arawa lakes.",
"The restrictions took effect on 23 December and will be reviewed by the end of January. Duthie said the agency did not yet know whether the clam had spread to other lakes: \"As far as we know, it's not in the other lakes at the moment.\" The Bay of Plenty Regional Council and Te Arawa Lakes Trust will carry out extensive surveillance once the Christmas break is over.",
"Duthie said there is currently no way to eradicate the clam from large bodies of water such as Lake Tarawera. Biosecurity New Zealand had previously eradicated a similar species from a small man-made lake, but that required months of chemical treatment. The gold clam can reproduce rapidly, establish dense populations, disrupt freshwater ecosystems and clog infrastructure.",
"## Closed boat ramps and volunteers",
"On Boxing Day, 26 December, boat ramps at Lake Tarawera and Lake Ōkataina were temporarily closed to help halt the spread. This was at the request of the Bay of Plenty Regional Council and is alongside a rāhui restricting motorised boats. Te Arawa Lakes Trust says more than 70 people have volunteered to help. Trust chairman Wallace Haumaha said the trust's staff had been subjected to racist abuse and asked people who disagree with the measures not to resort to racism.",
"People who breach the new restrictions could face prosecution and fines under the Biosecurity Act. Ambassadors will be stationed at boat ramps and recreational areas over summer, and the agency is promoting its Check, Clean, Dry message nationwide.",
"## What it means for people living in New Zealand",
"If you go boating, kayaking, paddleboarding or fishing, plan your trips around the 30-day rule: gear used on the Te Arawa lakes cannot go straight to another lake or river. After every waterway, thoroughly wash and dry your boat, paddles, footwear, swimwear and fishing gear, and drain water from your boat on land. Before heading to the lakes around Rotorua, check whether the boat ramps you need are open. If you hire kayaks or boats while travelling, ask the operator where the gear was last used and how it was cleaned.",
]},
}

NZ28 = [SPARK, OAMARU, WEATHER, CLAM]
NZ28_IMG = {SPARK["slug"]: "nz-ponsonby", OAMARU["slug"]: "nz-dunedin", WEATHER["slug"]: "nz-tekapo", CLAM["slug"]: "nz-rotorua"}
