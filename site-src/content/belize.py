"""Belize daily news (newest first). Procedure: site-src/belize-news-queue.md"""
from .b4_bz_b import RIO_SOE, GB_CAN
from .b4_bz_a import IMM_INV
from .b4_bz_c import PRESS_HOL, GB_HOL
IMM_MIN = ("Belize Immigration Department: Minister outlines investor residence permit during House sitting (2 Oct 2026)", "https://immigration.gov.bz/minister-outlines-investor-residence-permit-during-house-sitting/")
GB_BILL = ("Greater Belize Media: Residency for sale? Musa pitches amendments to Immigration Act (2 Oct 2026)", "https://www.greaterbelize.com/residency-for-sale-musa-pitches-amendments-to-immigration-act/")
BNE_BILL = ("bne IntelliNews: Belize proposes $500,000 investor residency route for entrepreneurs (14 Oct 2026)", "https://www.intellinews.com/belize-proposes-500000-investor-residency-route-for-entrepreneurs-476140/")

ARTICLES = [
{
"slug": "belize-state-of-emergency-ended-30-november-2026-what-changes",
"country": "belize", "type": "news", "date": "2026-12-06",
"sources": [RIO_SOE, GB_CAN],
"ru": {
"title": "В Белизе закончилось чрезвычайное положение: что известно и что изменилось для жителей",
"desc": "Белиз не стал продлевать месячное чрезвычайное положение в частях Белиз-Сити: полиция говорит о 14 задержанных, Великобритания и Канада убрали упоминание о нём из своих рекомендаций. Что это значит для живущих в стране.",
"keywords": "чрезвычайное положение Белиз, Белиз безопасность, Белиз-Сити преступность, новости Белиза, рекомендации МИД Белиз, Белиз декабрь 2026",
"body": [
"Белиз 30 ноября 2026 года завершил месячное чрезвычайное положение и пока не планирует вводить его снова. Как сообщает The Rio Times, оно действовало с 31 октября в отдельных частях Белиз-Сити и района Белиз и давало полиции и министрам дополнительные полномочия.",
"## Что произошло",
"Режим ввёл генерал-губернатор Фройла Тцалам специальным актом № 131 от 2026 года, опубликованным в официальном вестнике 31 октября. Министр национальной безопасности Мишель Чебат объяснил решение ростом числа перестрелок и убийств и данными о возможной мести между группировками: накануне на Прибрежном шоссе погибли четыре человека. Руководитель аппарата министерства обороны и пограничной безопасности Фрэнсис Ашер 27 ноября исключил продление и сказал, что режим помог сдержать резкий рост преступности.",
"## Что говорит полиция",
"Представитель полиции Стейси Смит заявил, что за месяц задержали 14 человек. Трибунал, который рассматривает такие задержания и начал заседания 18 ноября, признал дальнейшее содержание 12 из них необходимым, а по двум другим счёл задержание неоправданным и сообщил об этом министру. Министр не обязан следовать рекомендациям трибунала. Смит отверг разговоры о массовых арестах и сказал, что это не была облава. Полиция также вынесла 22 предписания не покидать дом в определённые часы и изъяла часть оружия, в том числе мощные винтовки и боеприпасы.",
"## Какие правила действовали",
"В зоне чрезвычайного положения нельзя было праздно находиться на улице, пить в общественных местах и собираться группами из трёх и более человек. Полиция могла входить и обыскивать помещения без ордера, если честно полагала, что найдёт улики. Несовершеннолетним без взрослых запрещалось выходить из дома с 20:00 до 6:00. Теперь эти полномочия прекратили действовать вместе с режимом.",
"## Рекомендации для путешественников",
"2 декабря МИД Великобритании убрал информацию о чрезвычайном положении из своих рекомендаций по Белизу, а 3 декабря то же сделало правительство Канады. Это не значит, что риски исчезли: обе страны по-прежнему советуют осторожность из-за насильственной преступности, а полиция признаёт, что перестрелки, связанные с группировками, были стабильными и до введения режима.",
"## Что это значит для живущих в Белизе",
"Если вы живёте или планируете жить в Белиз-Сити, ничего резко не изменится: по словам полиции, она скорректировала стратегию и обещает усиленное присутствие. Но не воспринимайте конец режима как сигнал, что можно отказаться от обычных мер: избегайте юга города, не гуляйте ночью пешком, пользуйтесь заказанным такси и держите при себе копию паспорта. Подробности — в нашем руководстве по безопасности в Белизе. Новое чрезвычайное положение возможно, но это будет отдельное решение правительства, и о нём сообщат официально; экстренный номер в стране — 911.",
],
},
"en": {
"title": "Belize's state of emergency has ended: what is known and what changes for residents",
"desc": "Belize let its month-long state of emergency in parts of Belize City lapse: police say 14 people were detained, and the UK and Canada have removed the emergency from their travel advice. What it means for people living there.",
"keywords": "Belize state of emergency, Belize safety, Belize City crime, Belize news, Belize travel advice, Belize December 2026",
"body": [
"Belize ended its month-long state of public emergency on 30 November 2026 and has no immediate plan to renew it. The Rio Times reports that the measure, in force since 31 October in certain parts of Belize City and the Belize District, gave police and ministers extra powers.",
"## What happened",
"Governor-General Froyla Tzalam made the order as Statutory Instrument No. 131 of 2026, published in the official gazette on 31 October. National Security Minister Michel Chebat cited a rise in shootings and murders and intelligence pointing to gang retaliation, a day after four people were killed along the Coastal Plain Highway. Francis Usher, a chief executive in the Ministry of National Defence and Border Security, ruled out an extension on 27 November and said the emergency had helped stem a sharp rise in crime.",
"## What police say",
"Police spokesman Stacy Smith said 14 people were detained during the emergency. The tribunal that reviews such detentions, whose hearings began on 18 November, found that continued detention of 12 was necessary, while for the other two it did not consider detention warranted and told the minister so. The minister is not obliged to follow the tribunal's recommendations. Smith rejected any suggestion of mass arrests and said it was not a dragnet. Police also issued 22 orders requiring people to stay indoors for specified periods and removed a number of firearms, including high-powered rifles, and ammunition.",
"## Which rules applied",
"In the emergency area nobody could loiter, drink in public or gather in groups of three or more in a public place. Police could enter and search premises without a warrant if they honestly believed evidence of an offence would be found. Minors had to stay at home from 8 pm to 6 am unless accompanied by an adult. Those powers ended together with the emergency.",
"## Travel advice",
"On 2 December the UK Foreign Office removed its emergency information from its Belize travel advice, and on 3 December the Government of Canada did the same. That does not mean the risks have gone: both countries still urge caution because of violent crime, and police acknowledge that gang-related shootings had been consistent before the emergency.",
"## What it means for people living in Belize",
"If you live or plan to live in Belize City, nothing changes sharply: police say they have adjusted their strategy and promise a heightened presence. But do not treat the end of the emergency as a signal to drop the usual precautions: avoid the south of the city, do not walk at night, use a booked taxi and carry a copy of your passport. Details are in our guide to safety in Belize. A new emergency is possible, but it would be a separate government decision announced officially; the national emergency number is 911.",
],
},
"related": ["belize-safety-crime-emergency-numbers-2026", "belize-where-to-live-cayes-placencia-cayo-2026", "belize-cost-of-living-belize-city-san-pedro-2026", "belize-healthcare-insurance-evacuation-2026", "moving-to-belize-step-by-step-plan"]
},
{
"slug": "belize-investor-residence-permit-bill-500000-what-is-proposed",
"country": "belize", "type": "news", "date": "2026-12-05",
"sources": [IMM_MIN, GB_BILL, BNE_BILL, IMM_INV],
"ru": {
"title": "Белиз предлагает вид на жительство для инвесторов от 500 тысяч: что предложено и на какой стадии законопроект",
"desc": "Министр иммиграции Белиза внёс законопроект об инвесторской резиденции: вложения от 500 тысяч, ускоренный путь к постоянной резиденции и временные рабочие визы. Что известно, чего нет в тексте и что делать сейчас.",
"keywords": "инвесторская резиденция Белиз, ВНЖ Белиз за инвестиции, Белиз законопроект иммиграция, Immigration Amendment Bill 2026, новости Белиза, резиденция Белиз 500000",
"body": [
"Правительство Белиза предлагает новый путь к резиденции для предпринимателей. Министр иммиграции, управления и труда Карим Муса представил 2 октября 2026 года в Палате представителей поправки к закону об иммиграции, а агентство bne IntelliNews 14 октября подробно описало эту инициативу. Это пока законопроект: мы не нашли сообщений о том, что он принят и вступил в силу.",
"## Что предлагается",
"Инвесторский вид на жительство предназначен для владельцев бизнеса, руководителей и управляющих, которые вложат не менее 500 тысяч долларов и подтвердят это документами, а также представят справки о несудимости и сведения о бизнесе. В источниках валюта не уточняется; для сравнения, нынешняя временная резиденция по инвестициям требует 500 000 белизских долларов, около 250 000 долларов США. По описанию иммиграционной службы, инвестор должен провести в Белизе 12 месяцев в течение трёх лет. Квалифицированные члены семьи смогут подавать заявление вместе с основным заявителем.",
"## Путь к постоянной резиденции",
"По словам министра, инвесторы с временной резиденцией смогут претендовать на постоянную через два с половиной года, если в сумме проведут в Белизе год. Сейчас для постоянной резиденции нужно физически находиться в стране 351 день в течение квалификационного года, то есть отсутствовать не больше 14 дней, а это неудобно предпринимателям с бизнесом в разных странах. Режим привязан к бизнесу: по данным bne IntelliNews, инвестор должен создать компанию в Белизе, а не просто купить недвижимость.",
"## Рабочие визы и другие поправки",
"Законопроект также позволит директору иммиграционной службы выдавать временные рабочие визы в сельском хозяйстве и агробизнесе, строительстве и гостиничном секторе, где не хватает рабочих рук. Министр подчеркнул, что приоритет остаётся за поиском белизцев на вакансии. Ещё одна поправка вводит в комитет по проверке виз уполномоченного по труду. Предусмотрены гарантии: статус инвестора можно отозвать, если заявитель дал ложные сведения или перестал выполнять условия.",
"## Что это значит для живущих в Белизе",
"Пока ничего не изменилось: действуют нынешние правила, включая постоянную резиденцию после года проживания за 6000 белизских долларов для граждан России, Украины и Беларуси. Не платите посредникам за «гарантированный» инвесторский статус до принятия закона и официальных правил. Следите за сайтами иммиграционной службы и парламента, а свои планы строите на действующих условиях. Подробности о нынешних путях к резиденции — в нашем руководстве.",
],
},
"en": {
"title": "Belize proposes an investor residence permit from 500,000: what is proposed and where the bill stands",
"desc": "Belize's immigration minister has tabled a bill for investor residence: investments from 500,000, a faster path to permanent residence and temporary work visas. What is known, what the text leaves open and what to do now.",
"keywords": "Belize investor residence, Belize residency by investment, Belize immigration bill, Immigration Amendment Bill 2026, Belize news, Belize residence 500000",
"body": [
"The Belize government is proposing a new route to residence for entrepreneurs. Minister of Immigration, Governance and Labour Kareem Musa presented amendments to the Immigration Act in the House of Representatives on 2 October 2026, and bne IntelliNews described the initiative in detail on 14 October. It is still a bill: we found no report that it has been passed or has entered into force.",
"## What is proposed",
"The investor residence permit is aimed at business owners, principals and managers who invest at least 500,000 dollars and prove it with documents, and who provide police records and business information. The sources do not specify the currency; for comparison, today's temporary residence by investment requires 500,000 Belize dollars, about 250,000 US dollars. According to the immigration service, the investor must spend 12 months in Belize over a three-year period. Qualifying family members would be able to apply alongside the principal investor.",
"## The path to permanent residence",
"The minister said investors holding temporary residence could become eligible for permanent residence after two and a half years, provided they spend a cumulative year in Belize. At present permanent residence requires physical presence in the country for 351 days of the qualifying year, meaning no more than 14 days abroad, which is hard for entrepreneurs with businesses in several countries. The scheme is tied to a business: according to bne IntelliNews the investor must build a company in Belize rather than just buy property.",
"## Work visas and other amendments",
"The bill would also let the Director of Immigration issue temporary employment visas for agriculture and agribusiness, construction and hospitality, sectors short of workers. The minister stressed that the priority remains finding Belizeans for vacant posts. Another amendment would add the Labour Commissioner to the Visa Vetting Committee. Safeguards are included: investor status can be revoked if an applicant gives false information or stops meeting the conditions.",
"## What it means for people living in Belize",
"Nothing has changed yet: current rules apply, including permanent residence after a year of residence for 6,000 Belize dollars for citizens of Russia, Ukraine and Belarus. Do not pay intermediaries for a supposedly guaranteed investor status before the law is passed and official rules are published. Follow the immigration service and parliament websites, and base your plans on the conditions in force. Details of today's routes to residence are in our guide.",
],
},
"related": ["belize-residence-permanent-qrp-work-permit-2026", "belize-citizenship-naturalization-5-years-2026", "belize-documents-police-record-apostille-2026", "moving-to-belize-step-by-step-plan"]
},
{
"slug": "belize-2027-public-holidays-calendar-long-weekends",
"country": "belize", "type": "news", "date": "2026-12-04",
"sources": [PRESS_HOL, GB_HOL],
"ru": {
"title": "Праздники Белиза в 2027 году: 14 выходных, девять трёхдневных уикендов и четырёхдневная Пасха",
"desc": "Правительство Белиза опубликовало список государственных и банковских праздников на 2027 год: 14 дат, девять длинных уикендов, Пасха с 26 по 29 марта и два праздника, выпавших на субботу.",
"keywords": "праздники Белиза 2027, выходные Белиз 2027, календарь Белиз 2027, новости Белиза, день независимости Белиза, длинные выходные Белиз",
"body": [
"Правительство Белиза 30 октября 2026 года официально объявило государственные и банковские праздники на 2027 год. Уведомление опубликовано пресс-службой правительства в Бельмопане на основании закона о праздниках, глава 289 законов Белиза. В списке 14 дат.",
"## Главные даты",
"Год начинается с длинных выходных: Новый год 1 января и День Джорджа Прайса 15 января приходятся на пятницы. Самый длинный отдых — Пасха: Страстная пятница 26 марта, Страстная суббота 27 марта и Пасхальный понедельник 29 марта. День независимости отмечают во вторник, 21 сентября. Ещё две пятницы дают длинные выходные: День Сент-Джорджес-Кей 10 сентября и День поселения гарифуна 19 ноября.",
"## Переносы на понедельник",
"Несколько праздников перенесены на понедельник вместо дня, на который они приходятся по календарю. День национальных героев и благотворителей будет 8 марта вместо 9 марта, День труда — 3 мая вместо 1 мая, День эмансипации — 2 августа вместо 1 августа, День сопротивления коренных народов — 11 октября вместо 12 октября, а День подарков — 27 декабря вместо 26 декабря.",
"## Как считают выходные",
"По подсчёту Greater Belize Media, у работающих белизцев будет девять трёхдневных выходных и четырёхдневный пасхальный отдых. Два праздника выпадают на субботу — Страстная суббота и Рождество 25 декабря, — и дополнительных выходных они не дают.",
"## Что это значит для живущих в Белизе",
"Для тех, кто живёт в стране, главное — вовремя учесть, что банки, государственные учреждения и иммиграционная служба в эти дни закрыты, а потому сроки продлений и подачи документов лучше планировать с запасом, особенно вокруг Пасхи и конца декабря. Если собираетесь на острова, бронируйте водные такси, самолёты и жильё заранее: в длинные выходные спрос растёт. Родителям стоит сверить школьный календарь с государственным списком, а тем, кто работает по найму, — уточнить у работодателя, как оплачиваются праздничные дни и перенесённые даты. Полный календарь с днями недели и советами — в нашем руководстве по праздникам Белиза на 2027 год, а для планирования поездок пригодятся гайды по транспорту и маршрутам.",
],
},
"en": {
"title": "Belize's 2027 public holidays: 14 days off, nine three-day weekends and a four-day Easter",
"desc": "The Government of Belize has published the public and bank holidays for 2027: 14 dates, nine long weekends, Easter from 26 to 29 March and two holidays falling on a Saturday.",
"keywords": "Belize public holidays 2027, Belize holidays calendar 2027, Belize news, Belize Independence Day, long weekends Belize",
"body": [
"On 30 October 2026 the Government of Belize officially announced the public and bank holidays for 2027. The notice was published by the Government Press Office in Belmopan under the Holidays Act, Chapter 289 of the Laws of Belize. The list has 14 dates.",
"## The main dates",
"The year starts with a long weekend: New Year's Day on 1 January and George Price Day on 15 January both fall on Fridays. The longest break is Easter: Good Friday on 26 March, Holy Saturday on 27 March and Easter Monday on 29 March. Independence Day is observed on a Tuesday, 21 September. Two more Fridays make long weekends: St. George's Caye Day on 10 September and Garifuna Settlement Day on 19 November.",
"## Monday shifts",
"Several holidays are moved to a Monday in lieu of the day on which they fall. National Heroes and Benefactors Day will be on 8 March instead of 9 March, Labour Day on 3 May instead of 1 May, Emancipation Day on 2 August instead of 1 August, Indigenous People's Resistance Day on 11 October instead of 12 October, and Boxing Day on 27 December instead of 26 December.",
"## How the weekends add up",
"By Greater Belize Media's count, working Belizeans get nine three-day weekends and a four-day Easter break. Two holidays land on Saturdays, Holy Saturday and Christmas Day on 25 December, and they do not add extra days off.",
"## What it means for people living in Belize",
"For residents the main point is to remember that banks, government offices and the immigration service are closed on these days, so plan deadlines for extensions and document filings with a margin, especially around Easter and the end of December. If you are heading to the islands, book water taxis, flights and accommodation early: demand rises on long weekends. Parents should compare the school calendar with the government list, and employees should ask their employer how holidays and shifted dates are paid. The full calendar with weekdays and tips is in our guide to Belize's 2027 holidays, and our transport and route guides help with trip planning.",
],
},
"related": ["belize-public-holidays-2027", "belize-transport-water-taxi-flights-buses-2026", "belize-travel-route-caye-caulker-cayo-blue-hole-2027", "belize-sim-card-esim-mobile-internet-2026", "moving-to-belize-step-by-step-plan"]
},
]
IMG = {"belize-state-of-emergency-ended-30-november-2026-what-changes": "bz-swing", "belize-investor-residence-permit-bill-500000-what-is-proposed": "bz-belmopan", "belize-2027-public-holidays-calendar-long-weekends": "bz-ignacio"}
