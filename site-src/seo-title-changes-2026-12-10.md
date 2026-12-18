# Outpost Times: search-title changes, 10 December 2026

Approved by Kelli on 10 Dec 2026: «Да, значит, исправляй заголовки».

Changed: the `<title>` tag, meta description, og:title/og:description, twitter:title/twitter:description, and this page's JSON-LD `headline` (or `CollectionPage` name) and the breadcrumb entry pointing to the page. Not changed: visible H1, visible breadcrumbs, cards, RSS, slugs, sitemaps.

Update 10 Dec 2026, later the same day: JSON-LD was added to the override so a full rebuild cannot leave the structured-data headline on the old title. All overrides are applied by `build.py` from `site-src/seo_titles.py`, never by editing `docs/` directly.

How: overrides live in `site-src/seo_titles.py` and are applied in `page()` in `site-src/build.py`.
To revert a page: delete its entry from `OVERRIDES` in `site-src/seo_titles.py`, run `python3 build.py` in `site-src/`, commit with `[skip-social]`.

GSC figures: Search Console property https://outposttimes.com/, 10 Sep – 10 Dec 2026, query + page.

## 1. https://outposttimes.com/en/new-zealand/new-zealand-when-to-go-seasons-2026/

GSC top queries: “seasons in new zealand” (12 impr., pos. 73); “new zealand season” (6 impr., pos. 73); “what season is it in new zealand” (4 impr., pos. 57)

- Old `<title>`: When to go to New Zealand: seasons, weather and prices month by month | Outpost Times
- New `<title>`: Seasons in New Zealand: month by month, weather and when to go | Outpost Times
- Old meta description: The best time to visit New Zealand: summer from December to February, quieter autumn and spring, and the ski season in winter. What to expect for weather, crowds and prices, and when to book Great Walks and campervans.
- New meta description: Seasons in New Zealand month by month: summer from December to February, autumn from March to May, winter from June to August and spring from September to November, with weather, crowds and prices.

## 2. https://outposttimes.com/en/south-africa/kruger-park-fees-safari-planning-2026/

GSC top queries: “kruger national park entrance fee” (11 impr., pos. 49); “kruger national park entry fee” (9 impr., pos. 39); “entree krugerpark” (4 impr., pos. 41)

- Old `<title>`: Kruger Park in 2026: entry fees, gates and how to plan a safari | Outpost Times
- New `<title>`: Kruger National Park entrance fee 2026: daily fees, gates and safari planning | Outpost Times
- Old meta description: Official SANParks daily conservation fees for Kruger National Park from 1 November 2026, how to pay and book, and what to consider when planning a safari.
- New meta description: Kruger National Park entrance fee from 1 November 2026: R692 per adult and R345 per child for international visitors, charged per person per day. How to pay, book and plan a safari.

## 3. https://outposttimes.com/en/brazil/brazil-vaccines-yellow-fever-travel-health-2026/

GSC top queries: “brazil vaccinations” (10 impr., pos. 81); “brazil vaccination” (2 impr., pos. 85); “vaccinatie brazilie” (2 impr., pos. 10)

- Old `<title>`: Vaccines for Brazil: yellow fever, dengue and travel health | Outpost Times
- New `<title>`: Brazil vaccinations 2026: yellow fever, dengue and travel health | Outpost Times
- Old meta description: Do you need a yellow fever vaccine for Brazil, what Brazil's Ministry of Health recommends, who should not get it, plus dengue, chikungunya, Oropouche and mosquito protection.
- New meta description: Brazil vaccinations for travellers: no certificate is required on entry, but the Ministry of Health recommends the yellow fever vaccine at least 10 days before the trip. Dengue, chikungunya and mosquito protection.

## 4. https://outposttimes.com/en/argentina/argentina-sim-card-esim-mobile-internet-2026/

GSC top queries: “argentina sim card” (8 impr., pos. 75); “sim card argentina” (3 impr., pos. 81); “argentina sim” (2 impr., pos. 87)

- Old `<title>`: SIM cards and mobile internet in Argentina in 2026: Personal, Claro, Movistar and eSIM | Outpost Times
- New `<title>`: Argentina SIM card 2026: Personal, Claro, Movistar and eSIM | Outpost Times
- Old meta description: How to buy a SIM card in Argentina with a passport: Personal at Ezeiza airport, Claro and Movistar, eSIM from local operators, data prices (Movistar 3 GB for about ARS 7,000 for 30 days), registration, WhatsApp and bank SMS codes.
- New meta description: Argentina SIM card with a foreign passport: Personal at Ezeiza airport, Claro and Movistar, eSIM, registration and data prices (Movistar 3 GB for about ARS 7,000 for 30 days).

## 5. https://outposttimes.com/en/south-africa/spravochnik/banki/

GSC top queries: “nedbank account opening requirements for foreigners” (8 impr., pos. 47); “standardbank resident permit bank account” (6 impr., pos. 42); “opening a bank account at nedbank for foreigners” (5 impr., pos. 44)

- Old `<title>`: South African banks for foreigners: how to open an account (FNB, Standard Bank, Capitec, Absa, Nedbank, Discovery) | Outpost Times
- New `<title>`: Nedbank account opening requirements for foreigners: Standard Bank, FNB, Capitec | Outpost Times
- Old meta description: How a foreigner opens a bank account in South Africa: FNB, Standard Bank, Capitec, Absa, Nedbank and Discovery requirements from official sources. Checked: December 2026.
- New meta description: Nedbank account opening requirements for foreigners: open in a branch with a passport and a permit. Standard Bank, FNB, Capitec, Absa and Discovery rules for non-residents and temporary residents.

## 6. https://outposttimes.com/en/serbia/serbia-presidential-election-27-december-2026/

GSC top queries: “serbia presidential elections 2026” (18 impr., pos. 7); “2026 serbian presidential election” (10 impr., pos. 13); “presidential elections serbia 2026” (7 impr., pos. 7)

- Old `<title>`: Serbia sets presidential election for 27 December: what expats need to know | Outpost Times
- New `<title>`: Serbia presidential elections 2026: 27 December, key dates and a possible runoff | Outpost Times
- Old meta description: Serbia will elect a new president on 27 December 2026. Key campaign dates, a possible runoff on 10 January and what it means for foreign residents.
- New meta description: Serbia presidential elections 2026 take place on Sunday, 27 December. Key campaign dates, the final candidate list due on 11 December and a possible runoff on 10 January 2027.

## 7. https://outposttimes.com/en/serbia/serbia-presidential-candidates-deadline-december-2026/

GSC top queries: “serbia presidential election 2026 candidates” (4 impr., pos. 8); “serbia candidates” (1 impr., pos. 7); “serbia presidential election december 27 2026 candidates” (1 impr., pos. 8)

- Old `<title>`: Who is running for president of Serbia: nominations close at midnight tonight | Outpost Times
- New `<title>`: Serbia presidential election 2026 candidates: who is running for president | Outpost Times
- Old meta description: Nominations for Serbia's 27 December presidential election close at midnight on 6 December. Only Radomir Saičić has been confirmed so far, Dačić has filed his signatures and the SNS is not taking part.
- New meta description: Serbia presidential election 2026 candidates: nominations closed on 6 December. The final list and ballot order are due by 11 December, ahead of the vote on 27 December.

## 8. https://outposttimes.com/en/new-zealand/new-zealand-north-vs-south-island-2026/

GSC top queries: “new zealand north vs south” (6 impr., pos. 61); “new zealand north vs south island” (3 impr., pos. 57); “new zealand north or south island” (2 impr., pos. 68)

- Old `<title>`: North or South Island: which part of New Zealand to choose for your trip | Outpost Times
- New `<title>`: New Zealand north vs south island: which to choose for your trip | Outpost Times
- Old meta description: How New Zealand's North and South Islands differ: volcanoes, geysers, Māori culture and beaches in the north; mountains, fiords, glaciers and lakes in the south. How to choose if time is short, and how to travel between them.
- New meta description: New Zealand north vs south island: volcanoes, geysers, beaches and Māori culture in the north; mountains, fiords, glaciers and lakes in the south, and how to choose if time is short.

## 9. https://outposttimes.com/en/brazil/brazil-digital-nomad-visa-guide-2026/

GSC top queries: “digital nomad visa brazil requirements 2026” (6 impr., pos. 88); “digital nomad visa brazil 2026” (5 impr., pos. 84); “brazil digital nomad visa 2026” (2 impr., pos. 86)

- Old `<title>`: Brazil digital nomad visa in 2026: requirements, documents and where to apply | Outpost Times
- New `<title>`: Digital nomad visa Brazil 2026: requirements, documents and where to apply | Outpost Times
- Old meta description: A guide to Brazil's digital nomad residency: US$1,500 a month or US$18,000 in savings, one year renewable, required documents and the latest requests from immigration.
- New meta description: Digital nomad visa Brazil requirements 2026: at least US$1,500 a month in foreign income or US$18,000 in savings, one year renewable, required documents and where to apply.

## 10. https://outposttimes.com/en/belize/belize-state-of-emergency-ended-30-november-2026-what-changes/

GSC top queries: “belize state of emergency” (4 impr., pos. 12); “belize state of emergency 2026” (4 impr., pos. 8); “state of emergency belize” (2 impr., pos. 8)

- Old `<title>`: Belize's state of emergency has ended: what is known and what changes for residents | Outpost Times
- New `<title>`: Belize state of emergency 2026: ended on 30 November, what changes | Outpost Times
- Old meta description: Belize let its month-long state of emergency in parts of Belize City lapse: police say 14 people were detained, and the UK and Canada have removed the emergency from their travel advice. What it means for people living there.
- New meta description: Belize state of emergency ended on 30 November 2026 after a month in parts of Belize City. Police say 14 people were detained, and the UK and Canada removed it from their travel advice.

## 11. https://outposttimes.com/en/el-salvador/el-salvador-elections-2027-diaspora-six-seats/

GSC top queries: “el salvador elections 2027” (7 impr., pos. 8); “when is el salvador election” (2 impr., pos. 7); “2027 el salvador election” (1 impr., pos. 9)

- Old `<title>`: El Salvador votes on 28 February 2027, with six seats for the diaspora for the first time | Outpost Times
- New `<title>`: El Salvador elections 2027: 28 February, and six seats for the diaspora | Outpost Times
- Old meta description: El Salvador elects its president, legislature and councils on 28 February 2027. For the first time six of 60 lawmakers will be chosen by citizens abroad. Bukele's party leads a poll at 55.1%.
- New meta description: El Salvador elections 2027 are on 28 February. Voters choose the president, legislature and councils, and for the first time six of 60 lawmakers are chosen by citizens abroad.

## 12. https://outposttimes.com/ru/uruguay/uruguay-safety-crime-emergency-numbers-2026/

GSC top queries: “уровень преступности в уругвае” (4 impr., pos. 6); “уругвай преступность” (4 impr., pos. 11); “безопасно ли в уругвае” (1 impr., pos. 11)

- Old `<title>`: Безопасность в Уругвае в 2026 году: преступность, районы Монтевидео, номер 911 | Outpost Times
- New `<title>`: Уровень преступности в Уругвае в 2026 году: безопасность, районы Монтевидео, 911 | Outpost Times
- Old meta description: Насколько безопасен Уругвай: уровень убийств 10,3 на 100 тысяч жителей в 2025 году и снижение грабежей на 10%, какие районы Монтевидео спокойные, а где осторожнее, уличные кражи, пляжи и номер 911.
- New meta description: Уровень преступности в Уругвае: в 2025 году 10,3 убийства на 100 тысяч жителей, грабежи снизились на 10%. Спокойные районы Монтевидео, уличные кражи и номер 911.

## 13. https://outposttimes.com/en/egypt/hurghada-weather-sea-temperature-by-month/

GSC top queries: “egypt weather january hurghada” (2 impr., pos. 54); “hurghada water temperature” (2 impr., pos. 66); “how hot is hurghada in january” (1 impr., pos. 66)

- Old `<title>`: Hurghada weather and sea temperature by month: when to go | Outpost Times
- New `<title>`: Hurghada weather by month and sea temperature: January to December | Outpost Times
- Old meta description: Average day and night air temperatures and sea temperature in Hurghada by month from long-term normals. When to swim, when it is windy or hot, and what to pack in winter.
- New meta description: Hurghada weather by month: average day and night air temperatures and sea temperature from January to December, from long-term normals. When to swim, when it is windy or hot, and what to pack.

## 14. https://outposttimes.com/en/brazil/brazil-cpf-how-to-get-abroad-2026/

GSC top queries: “how to get a cpf” (2 impr., pos. 72); “cpf brazil” (1 impr., pos. 50); “cpf for foreigners” (1 impr., pos. 27)

- Old `<title>`: The CPF in Brazil: what it is, why foreigners need it and how to get one, including from abroad | Outpost Times
- New `<title>`: How to get a CPF in Brazil: what it is, and how foreigners apply from abroad | Outpost Times
- Old meta description: You need a CPF for a bank account, phone line, lease and online shopping. How to get it free through Receita Federal and a Brazilian consulate, or once you arrive.
- New meta description: How to get a CPF in Brazil for free through Receita Federal and a Brazilian consulate, or after arrival. You need a CPF for a bank account, phone line, lease and online shopping.

## 15. https://outposttimes.com/en/south-africa/south-africa-permanent-residence-citizenship-2026/

GSC top queries: “south africa permanent residence” (2 impr., pos. 80); “how to get permanent residency in south africa” (2 impr., pos. 63); “permanent residence south africa” (2 impr., pos. 79)

- Old `<title>`: Permanent residence and citizenship in South Africa: how many years and on what grounds | Outpost Times
- New `<title>`: South Africa permanent residence 2026: how many years and citizenship | Outpost Times
- Old meta description: How to get permanent residence in South Africa: after five years on a work visa, through retirement income, R12 million net worth or marriage. When you can apply for citizenship and the 90-day rule.
- New meta description: South Africa permanent residence: after five years on a work visa, through retirement income, R12 million net worth or marriage, and when you can apply for citizenship.

## 16. https://outposttimes.com/en/el-salvador/el-salvador-economy-growth-imf-4-5-percent/

GSC top queries: “el salvador economic growth” (3 impr., pos. 33); “el salvador economy” (2 impr., pos. 10); “el salvador economy 2026” (1 impr., pos. 18)

- Old `<title>`: El Salvador's economy outpaces neighbours as IMF sees 4.5% growth in 2026 | Outpost Times
- New `<title>`: El Salvador economy 2026: IMF sees 4.5% growth, faster than its neighbours | Outpost Times
- Old meta description: The IMF projects El Salvador's economy will grow 4.5% in 2026 amid a construction and tourism boom, but nearly one in four people live below the poverty line.
- New meta description: El Salvador economy 2026: the IMF projects 4.5% growth amid a construction and tourism boom, but nearly one in four people live below the poverty line.

## 17. https://outposttimes.com/ru/kenya/kenya-embassies-visa-eta-moscow-kyiv-2026/

GSC top queries: “кения виза для украинцев” (3 impr., pos. 74); “виза в кению для украинцев” (2 impr., pos. 74); “виза кения для украинцев” (2 impr., pos. 72)

- Old `<title>`: Как получить визу в Кению: eTA, посольства и правила для граждан России, Украины, Беларуси и Казахстана | Outpost Times
- New `<title>`: Виза в Кению для украинцев и других иностранцев: eTA, стоимость и посольства | Outpost Times
- Old meta description: Пошагово: как оформить электронное разрешение eTA в Кению, сколько стоит, какие документы нужны, где находится посольство Кении в Москве и когда без посольства не обойтись.
- New meta description: Виза в Кению для украинцев: с января 2024 года вместо визы оформляют электронное разрешение eTA онлайн, правила такие же, как для граждан других стран. Пошагово: как подать, сколько стоит и когда нужно посольство.

## 18. https://outposttimes.com/ru/brazil/living-in-brazil-pros-and-cons/

GSC top queries: “плюсы и минусы жизни в бразилии” (2 impr., pos. 10); “хорошо ли жить в бразилии” (2 impr., pos. 10); “жизнь в бразилии плюсы и минусы” (1 impr., pos. 10)

- Old `<title>`: Жизнь в Бразилии: плюсы и минусы для тех, кто думает о переезде | Outpost Times
- New `<title>`: Плюсы и минусы жизни в Бразилии для тех, кто думает о переезде | Outpost Times
- Old meta description: Честные плюсы и минусы жизни в Бразилии: климат, безвиз и понятные визы, Pix и цифровые банки, бесплатная медицина SUS — и уличная преступность, бюрократия, налоги, португальский язык и цены в крупных городах.
- New meta description: Плюсы и минусы жизни в Бразилии: климат, безвиз и понятные визы, Pix и цифровые банки, бесплатная медицина SUS — и уличная преступность, бюрократия, налоги, португальский язык и цены в крупных городах.

## 19. https://outposttimes.com/en/brazil/brazil-cost-of-living-rent-by-city-2026/

GSC top queries: “how much is rent in brazil” (5 impr., pos. 30); “brazil living expenses” (2 impr., pos. 56); “cost of living in brazil” (1 impr., pos. 47)

- Old `<title>`: Cost of living in Brazil in 2026: rent by city, groceries and wages | Outpost Times
- New `<title>`: How much is rent in Brazil in 2026? Cost of living by city | Outpost Times
- Old meta description: What it costs to live in Brazil: average rent per square metre in São Paulo, Rio, Florianópolis, Salvador, Curitiba and Fortaleza from the FipeZAP index, the food basket and the minimum wage.
- New meta description: How much is rent in Brazil: FipeZAP asking rents for October 2026, from R$42.85 per m² a month in Fortaleza to R$66.16 in São Paulo, plus the food basket and the minimum wage.

## 20. https://outposttimes.com/ru/serbia/serbia-cards-money-transfers-from-russia-2026/

GSC top queries: “банковские карты сербии” (2 impr., pos. 46); “какие банковские карты работают в сербии” (1 impr., pos. 44); “какие карты работают в сербии” (1 impr., pos. 54)

- Old `<title>`: Карты и переводы в Сербии в 2026 году: Мир не работает, что с UnionPay, наличными и переводами из России | Outpost Times
- New `<title>`: Банковские карты в Сербии в 2026 году: Мир не работает, UnionPay, наличные и переводы | Outpost Times
- Old meta description: Работает ли карта Мир в Сербии, где снимать деньги по UnionPay Россельхозбанка, сколько теряешь на обмене в Белграде, какие каналы переводов из России остались после санкций ЕС 16 ноября 2026 года.
- New meta description: Какие банковские карты работают в Сербии: карты Мир не принимает ни один банк, где снимать деньги по UnionPay, сколько теряешь на обмене в Белграде и какие каналы переводов остались.

## 21. https://outposttimes.com/en/brazil/brazil-schools-kindergartens-learning-portuguese-2026/

GSC top queries: “bilingual schools in sao paulo brazil” (4 impr., pos. 26); “international kindergartens in brazil” (1 impr., pos. 69); “international schools brazil” (1 impr., pos. 29)

- Old `<title>`: Schools and kindergartens in Brazil for foreign children, and where to learn Portuguese | Outpost Times
- New `<title>`: Bilingual schools in São Paulo and Brazil: kindergartens and learning Portuguese | Outpost Times
- Old meta description: How education works in Brazil, migrant children's right to enrol in public school even without documents (CNE/CEB Resolution 1/2020), private and international schools, Portuguese courses and the Celpe-Bras exam.
- New meta description: Bilingual schools in São Paulo and international schools in Brazil: how education works, migrant children's right to enrol in public school, Portuguese courses and the Celpe-Bras exam.

## 22. https://outposttimes.com/en/south-africa/eskom-567-days-without-load-shedding-december-2026/

GSC top queries: “eskom load shedding december 2026” (2 impr., pos. 3); “eskom load shedding threat johannesburg 2026” (1 impr., pos. 43); “is load shedding back in cape town” (1 impr., pos. 6)

- Old `<title>`: Eskom: South Africa has gone 567 days without load shedding, and the Western Cape is clear of load reduction | Outpost Times
- New `<title>`: Eskom load shedding December 2026: 567 days without load shedding | Outpost Times
- Old meta description: On 4 December Eskom said South Africa had recorded 567 consecutive days without load shedding since 16 May 2025. Seven provinces, including the Western Cape, are now free of load reduction.
- New meta description: Eskom load shedding December 2026: on 4 December Eskom said South Africa had recorded 567 consecutive days without load shedding since 16 May 2025, and the Western Cape is clear of load reduction.

## 23. https://outposttimes.com/en/south-africa/south-africa-driving-licence-car-rental-2026/

GSC top queries: “international driver license south africa” (1 impr., pos. 70); “international drivers license south africa” (1 impr., pos. 68); “international drivers permit south africa” (1 impr., pos. 86)

- Old `<title>`: Driving licence and car hire in South Africa: what a foreigner needs in 2026 | Outpost Times
- New `<title>`: International driving permit South Africa 2026: foreign licence and car hire rules | Outpost Times
- Old meta description: Can you drive in South Africa on a Russian licence, when you need an International Driving Permit (IDP) and how to exchange a foreign licence for a South African one.
- New meta description: International driving permit and foreign driving licence in South Africa: when visitors can drive on a foreign licence, when an English translation or IDP is needed, and how to exchange a licence.

## 24. https://outposttimes.com/en/tanzania/tanzania-zanzibar-residence-permits-class-a-b-c-2026/

GSC top queries: “tanzania residence permit” (2 impr., pos. 12); “class a residence permit tanzania” (1 impr., pos. 12); “residence permit” (1 impr., pos. 8)

- Old `<title>`: How to stay in Tanzania and Zanzibar: residence permits Class A, B and C | Outpost Times
- New `<title>`: Tanzania residence permit 2026: Class A, B and C in Tanzania and Zanzibar | Outpost Times
- Old meta description: Tanzania's residence permits in 2026: Class A for investors, B for employees, C for retirees, volunteers and researchers. Official fees, work permits, and Zanzibar residence through property from US$100,000.
- New meta description: Tanzania residence permit in 2026: Class A for investors, B for employees, C for retirees, volunteers and researchers, official fees and Zanzibar residence through property.

## 25. https://outposttimes.com/en/egypt/egypt-citizenship-investment-naturalisation-2026/

GSC top queries: “egypt citizenship” (2 impr., pos. 82); “egypt citizenship by investment cost” (2 impr., pos. 34); “egypt citizenship by investment program” (1 impr., pos. 53)

- Old `<title>`: Egyptian citizenship: by investment, by marriage and through residence | Outpost Times
- New `<title>`: Egypt citizenship by investment 2026: cost, marriage and residence | Outpost Times
- Old meta description: How to get Egyptian citizenship in 2026: four investment routes from US$250,000, naturalisation after about 10 years of residence, rules for spouses, and why an Egyptian passport adds little for travel.
- New meta description: Egypt citizenship in 2026: four investment routes from US$250,000, naturalisation after about 10 years of residence, rules for spouses, and why an Egyptian passport adds little for travel.

## 26. https://outposttimes.com/en/kenya/kenya-residence-permits-work-retirement-class-k-2026/

GSC top queries: “kenyan residence permit” (3 impr., pos. 23); “class k permit kenya” (1 impr., pos. 78)

- Old `<title>`: How to stay in Kenya: permits for work, business, retirees and remote workers | Outpost Times
- New `<title>`: Kenyan residence permit 2026: Class K, work, business and remote work | Outpost Times
- Old meta description: Kenya's residence permits: Class K for retirees with at least US$24,000 a year, D for employment, G for investors and N for remote work. How to apply through eFNS.
- New meta description: Kenyan residence permit classes: K for retirees with at least US$24,000 a year, D for employment, G for investors and N for remote work. How to apply online through eFNS.

## 27. https://outposttimes.com/en/new-zealand/new-zealand-moving-with-pets-2026/

GSC top queries: “new zealand dog import requirements” (2 impr., pos. 6); “new zealand dog quarantine” (1 impr., pos. 10); “pet quarantine new zealand” (1 impr., pos. 9)

- Old `<title>`: Moving to New Zealand with a dog or cat in 2026: the new MPI rules | Outpost Times
- New `<title>`: New Zealand dog import requirements 2026: quarantine and the new MPI rules | Outpost Times
- Old meta description: A new standard for importing cats and dogs to New Zealand has applied since 1 July 2026. Country categories, rabies vaccination and the antibody test, a minimum 10-day quarantine, banned breeds and what to do if your country is not on the list.
- New meta description: New Zealand dog import requirements under the MPI standard in force since 1 July 2026: country categories, rabies vaccination and the antibody test, and a minimum 10-day quarantine.

## 28. https://outposttimes.com/en/serbia/serbia-remote-work-digital-nomads-2026/

GSC top queries: “serbia digital nomad visa” (4 impr., pos. 19)

- Old `<title>`: Remote work from Serbia in 2026: no digital nomad visa, and what the options are | Outpost Times
- New `<title>`: Serbia digital nomad visa 2026: no dedicated visa, and what the options are | Outpost Times
- Old meta description: Whether Serbia has a digital nomad visa, whether you can work for foreign clients without residence, when tax residency starts and which option to choose: flat-rate, freelancer tax or your own company.
- New meta description: Serbia digital nomad visa: there is still no dedicated visa in December 2026. Remote workers use ordinary residence grounds and can look at flat-rate tax, freelancer tax or their own company.

## 29. https://outposttimes.com/en/brazil/rio-new-year-reveillon-2027-copacabana/

GSC top queries: “reveillon 2027 rio” (1 impr., pos. 6); “reveillon new year” (1 impr., pos. 77); “rio new years 2027” (1 impr., pos. 52)

- Old `<title>`: New Year 2027 in Rio de Janeiro: Réveillon on Copacabana, programme, fireworks and tips | Outpost Times
- New `<title>`: Reveillon 2027 Rio: New Year on Copacabana, programme, fireworks and tips | Outpost Times
- Old meta description: How to see in 2027 in Rio: the Copacabana Réveillon line-up (Djavan, Simone Mendes, Pedro Sampaio), 12 minutes of fireworks from 19 barges, a drone show, other city venues, weather, safety and visa-free entry.
- New meta description: Reveillon 2027 in Rio de Janeiro: the Copacabana Réveillon line-up (Djavan, Simone Mendes, Pedro Sampaio), 12 minutes of fireworks from 19 barges, a drone show, other venues, weather and safety.

## 30. https://outposttimes.com/ru/serbia/serbia-company-doo-registration-taxes-2026/

GSC top queries: “регистрация компании в сербии” (2 impr., pos. 70); “компания в сербии” (1 impr., pos. 78); “открытие компании в сербии” (1 impr., pos. 90)

- Old `<title>`: Компания (d.o.o.) в Сербии для иностранца: регистрация, налоги, ВНЖ | Outpost Times
- New `<title>`: Регистрация компании в Сербии (d.o.o.) для иностранца: налоги и ВНЖ | Outpost Times
- Old meta description: Чем сербское ООО (d.o.o.) отличается от ИП, сколько стоит регистрация, капитал 100 динаров, 15% налог на прибыль и 15% на дивиденды, зарплата директора и ВНЖ через свою компанию.
- New meta description: Регистрация компании в Сербии: чем d.o.o. отличается от ИП, сколько стоит регистрация, капитал 100 динаров, 15% налог на прибыль и 15% на дивиденды, зарплата директора и ВНЖ через свою компанию.

## Phase 1, 18 December 2026

Search Console property https://outposttimes.com/, 18 Sep – 17 Dec 2026. Same mechanism: `site-src/seo_titles.py`, visible H1 unchanged. Query at the start of `<title>`. No mention of the site language.

- `/en/serbia/serbia-presidential-election-27-december-2026/` — 136 impr., 0.74% CTR. Primary queries `2026 serbian presidential election` (10), `serbia presidential elections 2026` (18). New title starts with “2026 Serbian presidential election”.
- `/en/` — 53 impr., 0% CTR. Title was “World news”; the meta description was cut off mid-sentence. New title “World news: South Africa, Brazil, Serbia and relocation guides” and a complete description. Homepage layout and country order unchanged.
- `/ru/brazil/living-in-brazil-pros-and-cons/` — 36 impr., 5.56% CTR. Query `жизнь в бразилии плюсы и минусы`. Title now starts with “Жизнь в Бразилии: плюсы и минусы”.
- `/en/argentina/argentina-sim-card-esim-mobile-internet-2026/` — 25 impr., 0% CTR. Query `argentina sim card`.
- `/en/egypt/hurghada-weather-sea-temperature-by-month/` — 24 impr., 4.17% CTR. Title now starts with “Hurghada sea temperature”.
- `/en/kenya/kenya-permanent-residence-citizenship-2026/` — 20 impr., 15% CTR. Query `permanent residence in kenya`.
- `/en/south-africa/south-africa-permanent-residence-citizenship-2026/` — 19 impr., 5.26% CTR. Query `south africa permanent residence`. The query `south africa digital nomad visa income` belongs to the remote-work visa page, which was retitled separately.
- `/en/argentina/argentina-public-holidays-2027/` — 18 impr., 0% CTR.
- Also retitled, same window, 0% CTR evergreen guides: Serbia visa run (97 impr.), Serbia visa-free entry (79), South Africa visa for Russians (59; query `do russians need a visa for south africa`), Brazil digital nomad requirements (32), Brazil e-Visa cost (28), Pix for foreigners (21), Buenos Aires cost of living (13), Armenian public holidays (14), South Africa digital nomad visa (17 impr., including the income query).
