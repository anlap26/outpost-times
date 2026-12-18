"""Search-title overrides (10 Dec 2026, approved by Kelli: «Да, значит, исправляй заголовки»).

Only the <title> tag, the meta description, og:title/og:description and
twitter:title/twitter:description change. The visible H1, breadcrumbs, schema
headline, cards, RSS and slugs keep the original title from the content files.

To revert one page: delete its entry below and rebuild.
Old values of every changed page are recorded in
site-src/seo-title-changes-2026-12-10.md.

Keys are site paths with a trailing slash, e.g. "/en/new-zealand/x/".
Values: {"title": ..., "desc": ...}; either key may be omitted.
The brand " | Outpost Times" is appended to <title> by build.py as before.
"""

OVERRIDES = {
    # ---------- From the draft table ----------
    "/en/new-zealand/new-zealand-when-to-go-seasons-2026/": {
        "title": "Seasons in New Zealand: month by month, weather and when to go",
        "desc": "Seasons in New Zealand month by month: summer from December to February, autumn from March to May, winter from June to August and spring from September to November, with weather, crowds and prices.",
    },
    "/en/south-africa/kruger-park-fees-safari-planning-2026/": {
        "title": "Kruger National Park entrance fee 2026: daily fees, gates and safari planning",
        "desc": "Kruger National Park entrance fee from 1 November 2026: R692 per adult and R345 per child for international visitors, charged per person per day. How to pay, book and plan a safari.",
    },
    "/en/brazil/brazil-vaccines-yellow-fever-travel-health-2026/": {
        "title": "Brazil vaccinations 2026: yellow fever, dengue and travel health",
        "desc": "Brazil vaccinations for travellers: no certificate is required on entry, but the Ministry of Health recommends the yellow fever vaccine at least 10 days before the trip. Dengue, chikungunya and mosquito protection.",
    },
    "/en/argentina/argentina-sim-card-esim-mobile-internet-2026/": {
        "title": "Argentina SIM card: Personal, Claro, Movistar and eSIM for 2026",
        "desc": "Argentina SIM card on a foreign passport: Personal at Ezeiza airport, Claro and Movistar in the city, eSIM, and a Movistar 3 GB plan for about ARS 7,000.",
    },
    "/en/south-africa/spravochnik/banki/": {
        "title": "Nedbank account opening requirements for foreigners: Standard Bank, FNB, Capitec",
        "desc": "Nedbank account opening requirements for foreigners: open in a branch with a passport and a permit. Standard Bank, FNB, Capitec, Absa and Discovery rules for non-residents and temporary residents.",
    },
    "/en/serbia/serbia-presidential-election-27-december-2026/": {
        "title": "2026 Serbian presidential election: 27 December vote and runoff",
        "desc": "The 2026 Serbian presidential election is on Sunday 27 December, with a possible runoff on 10 January 2027. Candidate deadline, key dates and what the vote decides.",
    },
    "/en/serbia/serbia-presidential-candidates-deadline-december-2026/": {
        "title": "Serbia presidential election 2026 candidates: who is running for president",
        "desc": "Serbia presidential election 2026 candidates: nominations closed on 6 December. The final list and ballot order are due by 11 December, ahead of the vote on 27 December.",
    },
    # ---------- Other pages with impressions where the title did not match the query ----------
    "/en/new-zealand/new-zealand-north-vs-south-island-2026/": {
        "title": "New Zealand north vs south island: which to choose for your trip",
        "desc": "New Zealand north vs south island: volcanoes, geysers, beaches and Māori culture in the north; mountains, fiords, glaciers and lakes in the south, and how to choose if time is short.",
    },
    "/en/brazil/brazil-digital-nomad-visa-guide-2026/": {
        "title": "Digital nomad visa Brazil requirements 2026: income, documents and where to apply",
        "desc": "Digital nomad visa Brazil requirements: at least US$1,500 a month from abroad or US$18,000 in savings, valid one year and renewable. Documents and where to apply.",
    },
    "/en/belize/belize-state-of-emergency-ended-30-november-2026-what-changes/": {
        "title": "Belize state of emergency 2026: ended on 30 November, what changes",
        "desc": "Belize state of emergency ended on 30 November 2026 after a month in parts of Belize City. Police say 14 people were detained, and the UK and Canada removed it from their travel advice.",
    },
    "/en/el-salvador/el-salvador-elections-2027-diaspora-six-seats/": {
        "title": "El Salvador elections 2027: 28 February, and six seats for the diaspora",
        "desc": "El Salvador elections 2027 are on 28 February. Voters choose the president, legislature and councils, and for the first time six of 60 lawmakers are chosen by citizens abroad.",
    },
    "/ru/uruguay/uruguay-safety-crime-emergency-numbers-2026/": {
        "title": "Уровень преступности в Уругвае в 2026 году: безопасность, районы Монтевидео, 911",
        "desc": "Уровень преступности в Уругвае: в 2025 году 10,3 убийства на 100 тысяч жителей, грабежи снизились на 10%. Спокойные районы Монтевидео, уличные кражи и номер 911.",
    },
    "/en/egypt/hurghada-weather-sea-temperature-by-month/": {
        "title": "Hurghada sea temperature and weather by month: January to December",
        "desc": "Hurghada sea temperature is about 23°C in January and 29°C in August. Month-by-month air and water temperatures, when to swim, and what to pack.",
    },
    "/en/brazil/brazil-cpf-how-to-get-abroad-2026/": {
        "title": "How to get a CPF in Brazil: what it is, and how foreigners apply from abroad",
        "desc": "How to get a CPF in Brazil for free through Receita Federal and a Brazilian consulate, or after arrival. You need a CPF for a bank account, phone line, lease and online shopping.",
    },
    "/en/south-africa/south-africa-permanent-residence-citizenship-2026/": {
        "title": "South Africa permanent residence: five years, retirement income and citizenship",
        "desc": "South Africa permanent residence after five years on a work visa, or sooner with R37,000 a month in retirement income or R12 million in net assets. Citizenship takes five more years.",
    },
    "/en/el-salvador/el-salvador-economy-growth-imf-4-5-percent/": {
        "title": "El Salvador economy 2026: IMF sees 4.5% growth, faster than its neighbours",
        "desc": "El Salvador economy 2026: the IMF projects 4.5% growth amid a construction and tourism boom, but nearly one in four people live below the poverty line.",
    },
    "/ru/kenya/kenya-embassies-visa-eta-moscow-kyiv-2026/": {
        "title": "Виза в Кению для украинцев и других иностранцев: eTA, стоимость и посольства",
        "desc": "Виза в Кению для украинцев: с января 2024 года вместо визы оформляют электронное разрешение eTA онлайн, правила такие же, как для граждан других стран. Пошагово: как подать, сколько стоит и когда нужно посольство.",
    },
    "/ru/brazil/living-in-brazil-pros-and-cons/": {
        "title": "Жизнь в Бразилии: плюсы и минусы переезда, цены и безопасность",
        "desc": "Жизнь в Бразилии — плюсы и минусы: безвиз, виза кочевника от $1500, Pix и бесплатная SUS, и уличная преступность, бюрократия, португальский и аренда в Сан-Паулу около 3300 реалов.",
    },
    "/en/brazil/brazil-cost-of-living-rent-by-city-2026/": {
        "title": "How much is rent in Brazil in 2026? Cost of living by city",
        "desc": "How much is rent in Brazil: FipeZAP asking rents for October 2026, from R$42.85 per m² a month in Fortaleza to R$66.16 in São Paulo, plus the food basket and the minimum wage.",
    },
    "/ru/serbia/serbia-cards-money-transfers-from-russia-2026/": {
        "title": "Банковские карты в Сербии в 2026 году: Мир не работает, UnionPay, наличные и переводы",
        "desc": "Какие банковские карты работают в Сербии: карты Мир не принимает ни один банк, где снимать деньги по UnionPay, сколько теряешь на обмене в Белграде и какие каналы переводов остались.",
    },
    "/en/brazil/brazil-schools-kindergartens-learning-portuguese-2026/": {
        "title": "Bilingual schools in São Paulo and Brazil: kindergartens and learning Portuguese",
        "desc": "Bilingual schools in São Paulo and international schools in Brazil: how education works, migrant children's right to enrol in public school, Portuguese courses and the Celpe-Bras exam.",
    },
    "/en/south-africa/eskom-567-days-without-load-shedding-december-2026/": {
        "title": "Eskom load shedding December 2026: 567 days without load shedding",
        "desc": "Eskom load shedding December 2026: on 4 December Eskom said South Africa had recorded 567 consecutive days without load shedding since 16 May 2025, and the Western Cape is clear of load reduction.",
    },
    "/en/south-africa/south-africa-driving-licence-car-rental-2026/": {
        "title": "International driving permit South Africa 2026: foreign licence and car hire rules",
        "desc": "International driving permit and foreign driving licence in South Africa: when visitors can drive on a foreign licence, when an English translation or IDP is needed, and how to exchange a licence.",
    },
    "/en/tanzania/tanzania-zanzibar-residence-permits-class-a-b-c-2026/": {
        "title": "Tanzania residence permit 2026: Class A, B and C in Tanzania and Zanzibar",
        "desc": "Tanzania residence permit in 2026: Class A for investors, B for employees, C for retirees, volunteers and researchers, official fees and Zanzibar residence through property.",
    },
    "/en/egypt/egypt-citizenship-investment-naturalisation-2026/": {
        "title": "Egypt citizenship by investment 2026: cost, marriage and residence",
        "desc": "Egypt citizenship in 2026: four investment routes from US$250,000, naturalisation after about 10 years of residence, rules for spouses, and why an Egyptian passport adds little for travel.",
    },
    "/en/kenya/kenya-residence-permits-work-retirement-class-k-2026/": {
        "title": "Kenyan residence permit 2026: Class K, work, business and remote work",
        "desc": "Kenyan residence permit classes: K for retirees with at least US$24,000 a year, D for employment, G for investors and N for remote work. How to apply online through eFNS.",
    },
    "/en/new-zealand/new-zealand-moving-with-pets-2026/": {
        "title": "New Zealand dog import requirements 2026: quarantine and the new MPI rules",
        "desc": "New Zealand dog import requirements under the MPI standard in force since 1 July 2026: country categories, rabies vaccination and the antibody test, and a minimum 10-day quarantine.",
    },
    "/en/serbia/serbia-remote-work-digital-nomads-2026/": {
        "title": "Serbia digital nomad visa 2026: no dedicated visa, and what the options are",
        "desc": "Serbia digital nomad visa: there is still no dedicated visa in December 2026. Remote workers use ordinary residence grounds and can look at flat-rate tax, freelancer tax or their own company.",
    },
    "/en/brazil/rio-new-year-reveillon-2027-copacabana/": {
        "title": "Reveillon 2027 Rio: New Year on Copacabana, programme, fireworks and tips",
        "desc": "Reveillon 2027 in Rio de Janeiro: the Copacabana Réveillon line-up (Djavan, Simone Mendes, Pedro Sampaio), 12 minutes of fireworks from 19 barges, a drone show, other venues, weather and safety.",
    },
    "/ru/serbia/serbia-company-doo-registration-taxes-2026/": {
        "title": "Регистрация компании в Сербии (d.o.o.) для иностранца: налоги и ВНЖ",
        "desc": "Регистрация компании в Сербии: чем d.o.o. отличается от ИП, сколько стоит регистрация, капитал 100 динаров, 15% налог на прибыль и 15% на дивиденды, зарплата директора и ВНЖ через свою компанию.",
    },
    # ---------- Phase 1, 18 Dec 2026: query-first titles from live Search Console ----------
    "/en/": {
        "title": "World news: South Africa, Brazil, Serbia and relocation guides",
        "desc": "World news with sources: South Africa and Cape Town, Brazil, Serbia, Argentina and El Salvador, plus visas, residence and the cost of living.",
    },
    "/en/kenya/kenya-permanent-residence-citizenship-2026/": {
        "title": "Permanent residence in Kenya: seven years on a work permit, then citizenship",
        "desc": "Permanent residence in Kenya after seven years on work permits and three years of continuous stay. Citizenship after seven years of residence or marriage, and dual citizenship since 2010.",
    },
    "/en/argentina/argentina-public-holidays-2027/": {
        "title": "Argentina public holidays 2027: Carnival, long weekends and the full calendar",
        "desc": "Argentina public holidays 2027: Carnival on 8–9 February, Good Friday on 26 March and Independence Day on 9 July. Which dates move to Monday under Law 27.399.",
    },
    "/en/serbia/serbia-visa-runs-what-changed-2026/": {
        "title": "Serbia visa run 2026: why border runs no longer work",
        "desc": "A Serbia visa run no longer resets a stay. Russian citizens get 30 visa-free days, and since 2026 police add up the days and fine people living on same-day exits.",
    },
    "/en/serbia/serbia-entry-rules-visa-free-by-citizenship-2026/": {
        "title": "Serbia visa-free entry 2026: how many days by passport",
        "desc": "Serbia visa-free entry in 2026: 30 days for Russian, Belarusian and Kazakh passports, 90 days for Ukrainian, EU, US and UK passports. What border officers check.",
    },
    "/en/south-africa/south-africa-visa-entry-rules-for-russians-2026/": {
        "title": "Do Russians need a visa for South Africa in 2026?",
        "desc": "No advance visa for a short trip: Home Affairs exempts Russian passports for up to 90 days. Documents for the border, when an ETA is optional, and when you still need a visa.",
    },
    "/en/south-africa/south-africa-remote-work-visa-digital-nomad-2026/": {
        "title": "South Africa digital nomad visa: income requirement, documents and duration",
        "desc": "South Africa digital nomad visa income: at least R650,796 a year in gross foreign income (the gazette also prints R650,976). Remote-work visitor visa from three months up to three years.",
    },
    "/en/brazil/brazil-pix-how-it-works-2026/": {
        "title": "How to use Pix in Brazil as a foreigner: keys, QR codes and limits",
        "desc": "How to use Pix in Brazil as a foreigner: free Central Bank transfers, Pix keys, QR codes and the R$1,000 night limit. Full use needs a local account.",
    },
    "/en/brazil/brazil-e-visa-usa-canada-australia-2026/": {
        "title": "Brazil visa cost in 2026: the US$80.90 e-Visa for the US, Canada and Australia",
        "desc": "Brazil visa cost: since 10 April 2025, US, Canadian and Australian citizens need an e-Visa. The fee is US$80.90. How long it lasts, which documents to upload and common mistakes.",
    },
    "/en/argentina/argentina-cost-of-living-buenos-aires-2026/": {
        "title": "Cost of living in Buenos Aires, Argentina: rent, food and transport in 2026",
        "desc": "Cost of living in Buenos Aires: studio rent from ARS 795,000 and the INDEC basket for a family of four at ARS 1.69 million in late 2026, plus bus fares and healthcare.",
    },
    "/en/armenia/armenia-public-holidays-2026-2027/": {
        "title": "Armenian public holidays 2026 and 2027: 13 non-working days",
        "desc": "Armenian public holidays under the law as amended on 24 July 2026: 13 non-working days, the 2026 and 2027 weekdays, what closes and how museums work.",
    },
}
