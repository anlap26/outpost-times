"""Per-country themes and photo mapping. Theme is keyed by countries[].theme in site.json."""
import json, os
CREDITS = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "credits.json"), encoding="utf-8"))
ALT = {
 'am-syunik-power-0101': ('Ландшафт у дороги M2 между Горисом и Шаки в Сюнике, Армения (архивное фото, 2014)', 'Landscape by the M2 road between Goris and Shaki in Syunik, Armenia (archive photo, 2014)'),
 'am-yerevan-taxi-0101': ('Такси в Ереване (архивное фото)', 'A taxi in Yerevan (archive photo)'),
 'am-gyumri-winter-0101': ('Заснеженная аллея среди деревьев в Гюмри (архивное фото)', 'A snow-covered alley between trees in Gyumri (archive photo)'),
 'ge-erzurum-0101': ('Эрзурум и гора Паландёкен в Турции (архивное фото)', 'Erzurum and Mount Palandöken in Turkey (archive photo)'),
 'ge-rustaveli-0101': ('Проспект Руставели в Тбилиси (архивное фото)', 'Rustaveli Avenue in Tbilisi (archive photo)'),
 'ge-apartments-0101': ('Жилые многоквартирные дома в Тбилиси (архивное фото)', 'Apartment buildings in Tbilisi (archive photo)'),
 "rs-melenci-3012": ("Озеро Русанда в Меленцах, Сербия (архивное фото)", "Lake Rusanda in Melenci, Serbia (archive photo)"),
 "rs-belgrade-nursery-3012": ("Международный детский сад и начальная школа IPS в Белграде (архивное фото)", "IPS International nursery and primary school in Belgrade (archive photo)"),
 "rs-belgrade-market-3012": ("Продовольственный рынок в Белграде (архивное фото)", "A produce market in Belgrade (archive photo)"),
 "am-winter-road-3012": ("Зимний пейзаж в Армении (архивное фото)", "Winter landscape in Armenia (archive photo)"),
 "am-snow-abovyan-3012": ("Снег на улице Абовяна в Ереване (архивное фото)", "Snow on Abovyan Street in Yerevan (archive photo)"),
 "am-zvartnots-3012": ("Международный аэропорт Звартноц в Ереване (архивное фото)", "Zvartnots International Airport in Yerevan (archive photo)"),
 "ge-batumi-atv-3012": ("Парк в Батуми (архивное фото)", "A park in Batumi (archive photo)"),
 "ge-azerbaijan-border-3012": ("Пограничный пункт «Красный мост» со стороны Азербайджана (архивное фото)", "Red Bridge checkpoint on the Azerbaijani side (archive photo)"),
 "ge-flu-iashvili-3012": ("Приёмное отделение детской больницы имени Иашвили в Тбилиси (архивное фото)", "Emergency room at Iashvili Children's Hospital in Tbilisi (archive photo)"),
 'br-pf-porto-alegre-3012': ('Здание Федеральной полиции в Порту-Алегри (архивное фото)', 'Federal Police building in Porto Alegre (library photo)'),
 'br-sp-apartment-3012': ('Жилой дом в Сан-Паулу (архивное фото)', 'Apartment building in São Paulo (library photo)'),
 'br-brigadeiro-3012': ('Вход на станцию метро Brigadeiro в Сан-Паулу (архивное фото, 2025)', 'Entrance to Brigadeiro metro station in São Paulo (library photo, 2025)'),
 'br-esplanada-3012': ('Эспланада министерств в Бразилиа (архивное фото)', 'Esplanade of Ministries in Brasília (library photo)'),
 'br-aedes-3012': ('Комар Aedes aegypti, переносчик лихорадки денге (архивное фото)', 'Aedes aegypti mosquito, which transmits dengue (library photo)'),
 'br-br381-2912m': ('Федеральная трасса BR-381 на границе штатов Сан-Паулу и Минас-Жерайс (архивное фото)', 'Federal highway BR-381 at the border of São Paulo and Minas Gerais (library photo)'),
 'am-yerevan-cascade-view-2912m': ('Вид на Ереван с Каскада (архивное фото, 2019)', 'View of Yerevan from the Cascade (library photo, 2019)'),
 'ge-pet-tbilisi-2912m': ('Собаки с микрочипами в Тбилиси (архивное фото)', 'Microchipped dogs in Tbilisi (library photo)'),
 "rs-sremska-mitrovica-2912": ("Сремска-Митровица, Сербия (архивное фото)", "Sremska Mitrovica, Serbia (library photo)"),
 "rs-kragujevac-2912": ("Крагуевац, Сербия (архивное фото)", "Kragujevac, Serbia (library photo)"),
 "rs-nbs-building-2912": ("Здание Народного банка Сербии в Белграде (архивное фото)", "National Bank of Serbia building in Belgrade (library photo)"),
 "am-dinamo-yerevan-2912": ("Спортивный комплекс «Динамо» в Ереване (архивное фото)", "Dinamo sports complex in Yerevan (library photo)"),
 "am-dzoraget-substation-2912": ("Электрическая подстанция в Дебедском ущелье у Дзорагета, Армения (архивное фото)", "Electrical substation in the Debed gorge near Dzoraget, Armenia (library photo)"),
 "am-zvartnots-ararat-2912": ("Терминал аэропорта Звартноц на фоне Арарата (архивное фото, 2023)", "Zvartnots Airport terminal with Mount Ararat behind it (library photo, 2023)"),
 "ge-varketili-buildings-2912": ("Жилые дома в Варкетили, Тбилиси (архивное фото)", "Apartment buildings in Varketili, Tbilisi (library photo)"),
 "ge-gudauri-227-2912": ("Дома и горы в Гудаури (архивное фото)", "Houses and mountains in Gudauri (library photo)"),
 "ge-mtskheta-bridge-2912": ("Мост во Мцхете, Грузия (архивное фото)", "A bridge in Mtskheta, Georgia (library photo)"),
 "ge-cng-station-2912": ("Автомобиль на газовой заправке CNG (иллюстрация, архивное фото)", "A car at a CNG filling station (illustration, library photo)"),
 "br-pitimbu-beach": ("Пляж Питимбу на юге побережья штата Параиба", "Pitimbu beach on the southern coast of Paraíba state"),
 "br-vaccination": ("Вакцинация от covid-19 в пункте drive-thru в Олинде, Пернамбуку", "Drive-through covid-19 vaccination in Olinda, Pernambuco"),
 "ge-gas-stove": ("Пламя газовой конфорки (иллюстрация, архивное фото)", "A gas stove burner flame (illustration, library photo)"),
 "ge-tbilisi-dog-street": ("Бездомная собака на улице в Тбилиси (архивное фото)", "A street dog in Tbilisi, Georgia (library photo)"),
 "ge-police-patrol": ("Патрульный автомобиль полиции Грузии в Тбилиси (архивное фото)", "A Georgian police patrol car in Tbilisi (library photo)"),
 "ge-crypto-atm": ("Криптовалютный банкомат (иллюстрация, архивное фото)", "A cryptocurrency ATM (illustration, library photo)"),
 "am-meghri": ("Мегри в Сюникской области Армении (архивное фото)", "Meghri in Armenia's Syunik province (library photo)"),
 "ge-kutaisi-wizz": ("Самолёт Wizz Air в международном аэропорту Кутаиси (архивное фото)", "A Wizz Air aircraft at Kutaisi International Airport (library photo)"),
 "am-central-bank": ("Здание Центрального банка Армении на улице Вазгена Саргсяна в Ереване", "The Central Bank of Armenia building on Vazgen Sargsyan Street in Yerevan"),
 "am-hrazdan-gorge": ("Разданское ущелье в Ереване, где находится Ереванская ГЭС (архивное фото)", "The Hrazdan Gorge in Yerevan, home to the Yerevan hydropower plant (library photo)"),
 "br-raoni": ("Касик Раони Метуктире в Сенате Бразилии, апрель 2015 года", "Chief Raoni Metuktire at the Brazilian Senate, April 2015"),
 "br-tramandai": ("Побережье Трамандаи в штате Риу-Гранди-ду-Сул (архивное фото)", "The coast at Tramandaí, Rio Grande do Sul (library photo)"),
 "ge-newyear-village": ("Уличная еда в новогодней деревне Тбилиси (архивный снимок 2026 года)", "Street food at the Tbilisi New Year village (library photo, 2026)"),
 "ge-keda": ("Кеда в Аджарии (архивное фото)", "Keda in Adjara (library photo)"),
 "am-abovyan": ("Город Абовян в Котайкской области (архивное фото)", "The city of Abovyan in Kotayk Province (library photo)"),
 "br-25-marco": ("Улица 25 de Março в центре Сан-Паулу (архивное фото)", "Rua 25 de Março in central São Paulo (library photo)"),
 "am-smartphone": ("Смартфон в руке", "A smartphone in a hand"),
 "br-stf": ("Пленарный зал Верховного федерального суда Бразилии в Бразилиа", "The plenary hall of Brazil's Supreme Federal Court in Brasília"),
 "rs-baric-plant": ("Вид с воздуха на завод взрывчатых веществ в Бариче на берегу Савы и жилые дома рядом, 2015 год (архивное фото)", "Aerial view of the explosives factory in Barič on the Sava river and the houses next to it, 2015 (archive photo)"),
 "am-child-seat": ("Детское автокресло на заднем сиденье автомобиля", "A child car seat on the back seat of a car"),
 "br-power-meter": ("Старый однофазный электросчётчик на стене", "An old single-phase electricity meter on a wall"),
 "world-earth-bluemarble": ("Земля из космоса, снимок экипажа «Аполлона-17» 1972 года (архивный снимок)", "The Earth seen from space, photographed by the Apollo 17 crew in 1972 (library photo)"),
 "world-israel-knesset": ("Здание Кнессета в Иерусалиме (архивный снимок)", "The Knesset building in Jerusalem (library photo)"),
 "world-us-capitol": ("Здание Капитолия США в Вашингтоне, восточный фасад (архивный снимок)", "The US Capitol in Washington, east front (library photo)"),
 "world-berlaymont": ("Здание Берлемон в Брюсселе, где работает Еврокомиссия (архивный снимок)", "The Berlaymont building in Brussels, seat of the European Commission (library photo)"),
 "br-hotel-lobby-rio": ("Лобби отеля на Копакабане в Рио-де-Жанейро", "Hotel lobby on Copacabana, Rio de Janeiro"),
 "br-banknote-20": ("Банкнота 20 реалов с золотистой львиной игрункой", "A 20-real banknote featuring a golden lion tamarin"),
 "br-fuel-station-teresina": ("Автозаправка в Терезине (архивное фото)", "A filling station in Teresina (archive photo)"),
 "br-congresso": ("Здание Национального конгресса Бразилии в Бразилиа", "The National Congress building in Brasília"),
 "br-bom-jesus-lapa": ("Солнечная улица в Бон-Жезус-да-Лапе, Баия (архивное фото)", "A sunny street in Bom Jesus da Lapa, Bahia (archive photo)"),
 "world-maldives-kaani": ("Грозовые тучи и полосы дождя над морем у пляжа на Мальдивах (архивный снимок циклона Окхи, декабрь 2017 года)", "Storm clouds and rain bands over the sea off a Maldives beach (library photo of Cyclone Ockhi, December 2017)"),
 "world-aceh": ("Дом в Ачех-Тамианге после паводка: грязь у крыльца (архивный снимок, не с нынешнего паводка)", "A house in Aceh Tamiang after a flood, with mud by the porch (library photo, not from this week's floods)"),
 "world-rooppur": ("Градирни АЭС «Руппур» на берегу реки Падма, на переднем плане мост Хардинг (архивное фото 2023 года)", "The cooling towers of the Rooppur nuclear power plant on the Padma river, with the Hardinge Bridge in front (library photo, 2023)"),
 "world-taganrog": ("Набережная Таганрога у Азовского моря (архивный снимок, не место удара)", "The Taganrog embankment on the Sea of Azov (library photo, not the strike site)"),
 "world-hormuz": ("Суда у побережья Бендер-Аббаса в Персидском заливе", "Ships off the coast of Bandar Abbas in the Persian Gulf"),
 "world-uk-teens-phone": ("Ребёнок смотрит в смартфон", "A child looking at a smartphone"),
 "world-riyadh": ("Вечерний Эр-Рияд: в центре башня Kingdom Centre с проёмом у вершины", "Riyadh at dusk, with the Kingdom Centre tower and its opening near the top"),
 "world-landtag": ("Здание ландтага Саксонии-Анхальт на Домплац в Магдебурге", "The Saxony-Anhalt state parliament on Domplatz in Magdeburg"),
 "world-fcdo": ("Здание Министерства иностранных дел Великобритании на Уайтхолле", "The Foreign, Commonwealth and Development Office building on Whitehall, London"),
 "sa-parliament": ("Здание парламента ЮАР в Кейптауне", "The Houses of Parliament in Cape Town"),
 "kh-angkor": ("Ангкор-Ват и его отражение в воде", "Angkor Wat reflected in the water"),
 "my-klcc": ("Башни Петронас в Куала-Лумпуре на закате", "The Petronas Towers in Kuala Lumpur at sunset"),
 "la-mekong": ("Лодки на Меконге у Луангпхабанга", "Boats on the Mekong at Luang Prabang"),
 "am-yerevan": ("Ереван и гора Арарат, вид с Каскада", "Yerevan skyline and Mount Ararat seen from the Cascade"),
 "am-parliament": ("Здание Национального собрания Армении в Ереване", "The National Assembly building in Yerevan"),
 "am-winter-road": ("Заснеженные холмы Котайкской области по дороге в Гегард", "Snow-covered hills in Kotayk province on the road to Geghard"),
 "am-gyumri": ("Гюмри, площадь Вардананц", "Vardanants Square in Gyumri"),
 "am-tatev": ("Монастырь Татев на юге Армении", "Tatev Monastery in southern Armenia"),
 "am-sevan": ("Озеро Севан и монастырь Севанаванк", "Lake Sevan and Sevanavank Monastery"),
 "am-metro": ("Станция метро «Маршал Баграмян» в Ереване", "Marshal Baghramyan metro station in Yerevan"),
 "am-gum": ("Сухофрукты на рынке ГУМ в Ереване", "Dried fruit at the GUM market in Yerevan"),
 "am-republic": ("Площадь Республики в Ереване", "Republic Square in Yerevan"),
 "am-garni": ("Храм Гарни", "Garni Temple"),
 "ge-tbilisi": ("Тбилиси: вид в сторону монумента «Мать Грузии»", "Tbilisi, looking towards the Mother of Georgia statue"),
 "ge-batumi": ("Аллея Батумского бульвара", "An alley on Batumi Boulevard"),
 "ge-kutaisi": ("Собор Баграти в Кутаиси", "Bagrati Cathedral in Kutaisi"),
 "ge-kazbegi": ("Церковь Гергети и гора Казбек", "Gergeti Trinity Church and Mount Kazbek"),
 "ge-tklapi": ("Ткемали-пастила тклапи на рынке Дезертирка в Тбилиси", "Tklapi fruit leather at Dezerter Bazaar in Tbilisi"),
 "ge-metro": ("Вход на станцию метро «Делиси» в Тбилиси", "Entrance to Delisi metro station in Tbilisi"),
 "ge-rustaveli": ("Проспект Руставели в Тбилиси", "Rustaveli Avenue in Tbilisi"),
 "ge-mia": ("Здание МВД Грузии в Тбилиси", "The Interior Ministry building in Tbilisi"),
 "ge-saburtalo": ("Новостройки и краны в районе Сабуртало, Тбилиси", "New high-rises and cranes in Saburtalo, Tbilisi"),
 "ge-parliament": ("Здание парламента Грузии на проспекте Руставели в Тбилиси", "The Parliament building on Rustaveli Avenue in Tbilisi"),
 "ge-stray-dog": ("Уличная собака с биркой в Тбилиси", "A tagged street dog in Tbilisi"),
 "ge-kukushka": ("Поезд «Кукушка» на узкоколейке Боржоми — Бакуриани", "The Kukushka train on the Borjomi–Bakuriani narrow-gauge line"),
 "ge-hospital": ("Детская больница имени Иашвили в Тбилиси", "Iashvili Children's Hospital in Tbilisi"),
  "jhb-hero": ("Панорама центра Йоханнесбурга", "Aerial view of central Johannesburg"), "jhb-rosebank": ("Улица Тирвитт в Роузбанке, Йоханнесбург", "Tyrwhitt Street in Rosebank, Johannesburg"),
 "jhb-sandton": ("Площадь Нельсона Манделы в Сандтон-сити, Йоханнесбург", "Nelson Mandela Square, Sandton City, Johannesburg"), "jhb-gautrain": ("Станция Gautrain в Сандтоне", "Sandton Gautrain station"),
 "jhb-hospital": ("Больница Charlotte Maxeke в Йоханнесбурге", "Charlotte Maxeke Johannesburg Academic Hospital"), "pta-hero": ("Здание Union Buildings в Претории", "The Union Buildings, Pretoria"),
 "pta-jacaranda": ("Цветущие джакаранды на улице в Претории", "Jacaranda trees in bloom on a Pretoria street"), "pta-menlyn": ("Район Менлин-Мейн в Претории", "Menlyn Maine, Pretoria"),
 "pta-brooklyn": ("Зелёная аллея в районе Бруклин, Претория", "A tree-lined path in Brooklyn, Pretoria"),
 "world-2027": ("Обложка спецвыпуска «Мир в 2027»", "Cover of the special issue The World in 2027"),
 "hero-capetown": ("Кейптаун и Столовая гора", "Cape Town and Table Mountain"), "bokaap": ("Цветные дома Бо-Каап в Кейптауне", "Colourful houses of Bo-Kaap, Cape Town"),
 "penguins": ("Пингвины на пляже Боулдерс", "Penguins at Boulders Beach"), "airport": ("Зона вылета международного аэропорта Кейптауна", "International departures at Cape Town Airport"),
 "waterfront": ("Набережная Waterfront в Кейптауне", "V&A Waterfront, Cape Town"), "seapoint": ("Набережная Си-Пойнт в Кейптауне", "Sea Point Promenade, Cape Town"),
 "camps-bay": ("Вид на Кэмпс-Бей с Столовой горы", "View of Camps Bay from Table Mountain"), "dam": ("Водохранилище Theewaterskloof в Западном Кейпе", "Theewaterskloof Dam, Western Cape"),
 "savanna": ("Носорог в национальном парке Крюгер", "Rhino in Kruger National Park"), "rand": ("Банкнота в два южноафриканских ранда", "Two South African rand banknote"),
 "hospital": ("Больница Groote Schuur в Кейптауне", "Groote Schuur Hospital, Cape Town"), "bus": ("Автобус и станция MyCiTi в Кейптауне", "MyCiTi bus and station, Cape Town"),
 "canalwalk": ("Интерьер торгового центра Canal Walk", "Canal Walk shopping centre interior"), "lionshead": ("Лайонс-Хед на закате", "Lion's Head at dusk"),
 "kenya": ("Панорама Найроби", "Nairobi skyline"), "egypt": ("Марина в Хургаде", "Hurghada Marina"),
 "morocco": ("Площадь Джема-эль-Фна в Марракеше", "Jemaa el-Fnaa square, Marrakech"), "zanzibar": ("Пляж Нунгви на Занзибаре", "Nungwi Beach, Zanzibar"),
 "br-rio": ("Рио-де-Жанейро и статуя Христа-Искупителя, вид с Сахарной головы", "Rio de Janeiro and Christ the Redeemer seen from Sugarloaf Mountain"),
 "br-copacabana": ("Пляж Копакабана в Рио-де-Жанейро", "Copacabana beach, Rio de Janeiro"),
 "br-juiz-de-fora": ("Жуис-ди-Фора, штат Минас-Жерайс", "Juiz de Fora, Minas Gerais"),
 "br-saopaulo": ("Парк Ибирапуэра и Авенида Паулиста в Сан-Паулу", "Ibirapuera Park and Avenida Paulista, São Paulo"),
 "br-floripa": ("Мост Эрсилиу Луз во Флорианополисе", "Hercílio Luz Bridge, Florianópolis"),
 "br-iguacu": ("Водопады Игуасу с бразильской стороны", "Iguaçu Falls from the Brazilian side"),
 "br-airport-guarulhos": ("Зал вылета терминала 3 аэропорта Гуарульюс в Сан-Паулу", "Departure lounge of Terminal 3, Guarulhos Airport, São Paulo"),
 "br-congonhas": ("Самолёты у терминала аэропорта Конгоньяс в Сан-Паулу (архивное фото)", "Aircraft at Congonhas Airport, São Paulo (archive photo)"),
 "br-rain-sp": ("Автобусная остановка под дождём в Сан-Паулу", "A bus stop in the rain, São Paulo"),
 "br-salvador": ("Площадь Ларгу-ду-Пелуриньу в Салвадоре", "Largo do Pelourinho, Salvador"),
 "br-esplanada": ("Эспланада министерств в Бразилиа", "Esplanada dos Ministérios, Brasília"),
 "br-metro-rush": ("Пассажиры в час пик на станции Пиньейрус в Сан-Паулу", "Evening rush hour at Pinheiros station, São Paulo"),
 "br-passport": ("Бразильский паспорт (архивное фото)", "A Brazilian passport (archive photo)"),
 "br-amazon-fire": ("Бригада Prevfogo осматривает выгоревший участок леса в Амазонии (архивное фото)", "Prevfogo firefighters inspect a burnt patch of Amazon forest (archive photo)"),
 "br-smartphone": ("Смартфон в руке (иллюстрация)", "A smartphone in hand (illustration)"),
 "br-storm-parana": ("Грозовые тучи над полями в штате Парана (архивное фото)", "Storm clouds over farmland in Paraná (archive photo)"),
 "br-maracana": ("Стадион Маракана в Рио-де-Жанейро с высоты", "Aerial view of the Maracanã stadium, Rio de Janeiro"),
}
ART_IMG = {
 "brazil-tax-reform-test-period-extended-1-march-2027-fazenda-stf-deal": "br-stf",
 "brazil-storm-orange-alert-parana-sao-paulo-rio-heat-level-3-december-2026": "br-storm-parana",
 "brazil-malaria-lowest-cases-48-years-2026-elimination-2035": "br-vaccination",
 "brazil-pix-night-weekend-limit-7000-reais-central-bank-march-2027": "br-smartphone",
 "brazil-oil-spill-paraiba-pitimbu-beaches-december-2026": "br-pitimbu-beach",
 "brazil-covid-srag-cases-rising-fiocruz-infogripe-december-2026": "br-vaccination",
 "brazil-stf-tax-reform-cbs-ibs-start-january-2027-ruling": "br-stf",
 "brazil-central-bank-2027-gdp-0-7-inflation-above-target-december-2026": "br-esplanada",
 "brazil-sao-paulo-viamobilidade-intervention-lines-8-9-180-days-2026": "br-metro-rush",
 "brazil-13th-salary-second-installment-deadline-ir-exemption-december-2026": "br-banknote-20",
 "brazil-reveillon-avenida-paulista-2026-2027-schedule-free-shows": "br-saopaulo",
 "brazil-alalunga-v-shipwreck-search-15-missing-suspended-navy-december-2026": "br-tramandai",
 "brazil-5x2-work-schedule-starts-16-december-42-hour-week-stf-rules-2026": "br-metro-rush",
 "brazil-raoni-dies-94-three-days-official-mourning-december-2026": "br-raoni",
 "brazil-shipwreck-alalunga-v-15-fishermen-missing-tramandai-december-2026": "br-tramandai",
 "brazil-sao-paulo-25-de-marco-fire-seven-storey-commercial-building-december-2026": "br-25-marco",
 "brazil-5x2-stf-ruling-14-15-december-42-hour-week-2026": "br-stf",
 "brazil-tarifa-hora-certa-aneel-time-of-use-electricity-2028": "br-power-meter",
 "israel-eisenkot-sworn-in-prime-minister-netanyahu-ousted-december-2026": "world-israel-knesset",
 "us-house-passes-iran-war-powers-resolution-213-208-december-2026": "world-us-capitol",
 "von-der-leyen-will-not-seek-third-term-european-commission-december-2026": "world-berlaymont",
 "copernicus-november-2026-first-month-above-2c-pre-industrial-warmest-autumn": "world-earth-bluemarble",
 "south-africa-january-2027-fuel-price-outlook-diesel-petrol-rand": "za-petrol",
 "brazil-rio-tourist-tax-20-reais-per-night-council-approves": "br-hotel-lobby-rio", "brazil-dollar-real-5-78-fed-hike-fiscal-pec-chamber": "br-banknote-20", "brazil-petrol-ethanol-tax-relief-extended-31-december-2026": "br-fuel-station-teresina", "brazil-cbs-tax-rate-10-5-percent-2027-senate-approves": "br-congresso", "brazil-heat-wave-red-alert-bahia-storms-sao-paulo-parana-december-2026": "br-bom-jesus-lapa",
 "cyclone-kaani-maldives-severe-storm-crosses-december-2026": "world-maldives-kaani",
 "aceh-sumatra-floods-landslides-seven-areas-5034-cut-off-december-2026": "world-aceh", "taganrog-day-of-mourning-rostov-14-dead-nine-missing-december-2026": "world-taganrog", "rooppur-npp-three-russian-engineers-died-11-days-green-city-rosatom-cause-december-2026": "world-rooppur",
 "iran-offer-reopen-strait-of-hormuz-two-days-seven-demands-december-2026": "world-hormuz", "uk-social-media-ban-under-16s-26-may-2027": "world-uk-teens-phone",
 "houthi-strike-riyadh-kingdom-tower-13-injured-december-2026": "world-riyadh",
 "afd-saxony-anhalt-siegmund-five-extra-votes-december-2026": "world-landtag",
 "uk-man-denies-spying-foreign-office-iran-december-2026": "world-fcdo",
 "south-africa-ramaphosa-will-not-resign-december-2026": "sa-parliament",
 "brazil-inmet-storm-alert-monday-two-cyclones-december-2026": "br-storm-parana", "brazil-amazon-fires-smoke-santarem-emergency-december-2026": "br-amazon-fire",
 "brazil-online-betting-ban-lula-survey-mp-1394": "br-smartphone", "brazil-womens-world-cup-2027-mascot-draw-tickets": "br-maracana",
 "johannesburg-where-to-live-safe-districts-2026": "jhb-rosebank", "johannesburg-rent-cost-of-living-2026": "jhb-sandton", "johannesburg-transport-gautrain-safety-2026": "jhb-gautrain", "johannesburg-healthcare-hospitals-medical-aid-2026": "jhb-hospital",
 "pretoria-where-to-live-districts-embassy-belt-2026": "pta-jacaranda", "pretoria-rent-cost-of-living-2026": "pta-menlyn", "pretoria-embassies-home-affairs-vfs-visa-offices-2026": "pta-brooklyn",
 "kenya-eta-class-n-digital-nomad-permit-russians-2026": "kenya", "nairobi-cost-of-living-rent-2026": "kenya", "kenya-money-cards-transfers-russians-2026": "kenya", "kenya-healthcare-insurance-nairobi-hospitals-2026": "kenya", "kenya-safety-best-areas-nairobi-mombasa-diani-2026": "kenya",
 "kenya-cbk-holds-rate-8-75-shilling-130-december-2026": "kenya", "kenya-jkia-festive-travel-jamhuri-airspace-december-2026": "kenya",
 "egypt-visa-russians-2026-sinai-stamp-residence-by-property": "egypt", "egypt-cost-of-living-hurghada-cairo-rent-2026": "egypt", "egypt-money-cards-russians-mir-unionpay-vtb-qr-2026": "egypt", "egypt-healthcare-hurghada-sharm-cairo-hospitals-2026": "egypt", "egypt-safety-best-places-hurghada-sharm-cairo-2026": "egypt",
 "egypt-visa-fee-33-dollars-digital-qr-airports-2027": "egypt", "egypt-landing-fee-exemption-extended-2028-december-2026": "egypt",
 "morocco-visa-free-90-days-residence-card-russians-2026": "morocco", "morocco-cost-of-living-rent-casablanca-marrakech-2026": "morocco", "morocco-money-cards-dirham-transfers-russians-2026": "morocco", "morocco-healthcare-insurance-clinics-2026": "morocco", "morocco-safety-best-cities-to-live-2026": "morocco",
 "morocco-el-al-marrakech-flights-21-december-2026": "morocco", "morocco-dirham-banknote-rates-9-december-2026": "morocco", "morocco-spain-updates-90-day-stay-cash-rules-december-2026": "morocco",
 "tanzania-zanzibar-visa-russians-2026-insurance-residence": "zanzibar", "zanzibar-cost-of-living-rent-paje-nungwi-stone-town-2026": "zanzibar", "zanzibar-money-cards-shillings-dollars-russians-2026": "zanzibar", "zanzibar-tanzania-healthcare-hospitals-evacuation-2026": "zanzibar", "zanzibar-tanzania-safety-best-places-to-live-2026": "zanzibar",
 "tanzania-british-airways-gatwick-kilimanjaro-zanzibar-2027": "zanzibar", "tanzania-international-passengers-down-spring-2026-december-report": "zanzibar", "tanzania-smartraveller-advice-insurance-screening-december-2026": "zanzibar",
 "cape-town-where-to-live-districts-rent-safety-2026": "seapoint", "cape-town-schools-admissions-international-school-fees-2026": "hero-capetown", "cape-town-load-shedding-water-electricity-guide-2026": "dam", "cape-town-healthcare-medical-aid-private-hospitals-2026": "hospital",
 "world-in-2027-expat-forecast": "world-2027",
 "south-africa-russian-tourist-arrivals-october-2026": "airport", "south-africa-one-million-tourists-october-2026": "camps-bay",
 "cape-town-property-prices-up-12-percent-2026": "seapoint", "bo-kaap-halts-external-tours-december-2026": "bokaap",
 "cape-town-credit-card-scam-festive-season-warning": "rand", "cape-town-level-1-water-restrictions-1-december-2026": "dam",
 "south-africa-eta-evisa-portal-changes-2026": "airport", "south-africa-visa-entry-rules-for-russians-2026": "airport",
 "cape-town-cost-of-living-and-rent-2026": "rand", "cape-town-safety-districts-and-places-2026": "lionshead",
 "kak-vehat-v-yuar-grazhdaninu-rossii-2026": "airport", "bezopasen-li-keptaun-v-kakikh-rajonakh-zhit": "lionshead",
 "skolko-stoit-zhizn-v-keptaune-v-randakh": "rand", "dengi-karty-i-banki-v-yuar": "rand", "sim-internet-transport-i-load-shedding-v-keptaune": "bus",
 "brazil-digital-nomad-visa-guide-2026": "br-floripa",
 "brazil-real-falls-dollar-5-68-fiscal-tension": "br-saopaulo", "brazil-digital-nomad-residency-stricter-documents": "br-floripa", "brazil-stj-guarulhos-airport-refugee-requests": "br-airport-guarulhos",
 "brazil-pf-sismigra-gov-br-login-migration-appointments": "br-airport-guarulhos", "brazil-mp-1404-airlines-credit-fuel-fares": "br-congonhas", "brazil-storm-alerts-southeast-south-weekend-december-2026": "br-rain-sp",
 "brazil-dollar-above-5-70-fiscal-package-monday": "br-esplanada", "brazil-42-hour-week-16-december-special-regimes-ordinance": "br-metro-rush", "brazil-pf-teresina-fake-documents-passport-arrests": "br-passport",
 "cape-town-weather-by-month-2026": "hero-capetown", "south-africa-remote-work-visa-digital-nomad-2026": "waterfront", "kruger-park-fees-safari-planning-2026": "savanna",
}
DIR_IMG = {None: "hero-capetown", "vrachi-bolnitsy": "hospital", "banki": "rand", "magaziny": "canalwalk", "arenda": "seapoint", "uslugi-transport": "bus"}
COUNTRY_IMG = {"new-zealand": "nz-milford", "brazil": "br-rio", "georgia": "ge-tbilisi", "armenia": "am-yerevan", "serbia": "rs-belgrade", "el-salvador": "sv-palacio", "south-africa": "hero-capetown", "kenya": "kenya", "egypt": "egypt", "morocco": "morocco", "tanzania": "zanzibar", "madagascar": "mg-baobab", "cambodia": "kh-angkor", "malaysia": "my-klcc", "laos": "la-mekong"}
CAPE_TOWN_IMG = "hero-capetown"
JOHANNESBURG_IMG = "jhb-hero"
PRETORIA_IMG = "pta-hero"

def credit_text(key, l):
    c = CREDITS.get(key)
    if not c: return ""
    return f'{"Фото" if l=="ru" else "Photo"}: {c["artist"]}, <a href="{c["page"]}" rel="nofollow noopener" target="_blank">Wikimedia Commons</a>, {c["lic"]}'

CSS = """
body.theme-warm-africa{--c:#B5601F;--t:#2e2218;--m:#6d5a49;--b:#e7d9c4;--bg:#FAF5EC;font-family:Georgia,'Times New Roman',serif}
body.theme-warm-africa h1,body.theme-warm-africa h2,body.theme-warm-africa h3,body.theme-warm-africa .logo{font-family:Georgia,'Times New Roman',serif;color:#4a2c17}
body.theme-warm-africa header{background:#FFF9F0;border-bottom:0;position:relative}
body.theme-warm-africa header:after{content:"";display:block;height:10px;background:repeating-linear-gradient(135deg,#C8702A 0 14px,#2e2218 14px 20px,#E9B44C 20px 34px,#FAF5EC 34px 40px)}
body.theme-warm-africa .card,body.theme-warm-africa .ent{border-radius:16px;background:#fff;border-color:#eadcc6}
body.theme-warm-africa .src,body.theme-warm-africa .ver,body.theme-warm-africa .chatbox,body.theme-warm-africa .feature{background:#FFF3E0;border-color:#eadcc6;border-radius:12px}
body.theme-warm-africa .btn,body.theme-warm-africa .chatbox a.btn{background:#C8702A}
body.theme-warm-africa .dir-cats a.on{background:#C8702A}
.hero{margin:0 0 18px;position:relative}.hero img{width:100%;height:auto;border-radius:16px;display:block;aspect-ratio:16/9;object-fit:cover;background:#eadcc6}
.hero figcaption,.cap{font-size:12px;color:var(--m);margin-top:4px}.hero figcaption a,.cap a{color:var(--m);text-decoration:underline}
.thumb{display:block;margin:-14px -16px 10px;overflow:hidden;border-radius:16px 16px 0 0}.thumb img{width:100%;height:auto;display:block;aspect-ratio:16/9;object-fit:cover}
.pill{display:inline-block;font-size:12px;font-weight:700;border-radius:999px;padding:2px 10px;background:#eef2f7;color:#34506f;letter-spacing:.02em}
.pill.news{background:#fde8d4;color:#9a4a10}.pill.guide{background:#e1f0dc;color:#2b6a22}.pill.qa{background:#f6e6c3;color:#7a5a10}.pill.dir{background:#e6e0f3;color:#4a3a85}
.cta{display:inline-block;margin:6px 0 4px;background:#C8702A;color:#fff!important;padding:9px 18px;border-radius:999px;font-weight:700}
.ft-photo{margin:0 0 12px}.ft-photo img{width:100%;height:auto;border-radius:14px;aspect-ratio:16/9;object-fit:cover;display:block}
"""

def img_url(key, size, B):  # relative to site base
    return B.href(f"/assets/img/{key}-{size}.webp")

def fig(key, l, B, hero=True):
    w, h = (1600, 900)
    alt = ALT[key][0 if l == "ru" else 1]
    src = img_url(key, 1200, B)
    sset = f'{img_url(key,600,B)} 600w, {img_url(key,1200,B)} 1200w, {img_url(key,1600,B)} 1600w'
    load = 'fetchpriority="high"' if hero else 'loading="lazy"'
    cap = credit_text(key, l)
    return f'<figure class="hero"><img src="{src}" srcset="{sset}" sizes="(max-width:960px) 100vw, 960px" width="{w}" height="{h}" alt="{B.E(alt)}" {load} decoding="async"><figcaption>{cap}</figcaption></figure>'

def thumb(key, l, B, link):
    alt = ALT[key][0 if l == "ru" else 1]
    return f'<a class="thumb" href="{link}" tabindex="-1"><img src="{img_url(key,600,B)}" srcset="{img_url(key,600,B)} 600w, {img_url(key,1200,B)} 1200w" sizes="(max-width:600px) 100vw, 300px" width="1600" height="900" alt="{B.E(alt)}" loading="lazy" decoding="async"></a>'

ART_IMG['brazil-federal-highway-christmas-deaths-66-killed-946-injured-prf-december-2026'] = 'br-br381-2912m'
ART_IMG['brazil-dengue-holiday-travel-empty-homes-2027-forecast-december-2026'] = 'br-aedes-3012'
ART_IMG['brazil-2027-public-holidays-official-calendar-mgi-december-2026'] = 'br-esplanada-3012'
ART_IMG['sao-paulo-metro-new-year-2027-special-hours-sao-silvestre'] = 'br-brigadeiro-3012'
ART_IMG['brazil-igp-m-2026-rent-index-6-73-percent-december'] = 'br-sp-apartment-3012'
ART_IMG['brazil-federal-police-sismigra-extension-28-february-2027'] = 'br-pf-porto-alegre-3012'
ALT['br-porto-alegre-gasometro-0101'] = ('Узина-ду-Газометру в Порту-Алегри (архивное фото)', 'Usina do Gasômetro in Porto Alegre (library photo)')
ALT['br-inss-sao-miguel-0101'] = ('Отделение службы социального обеспечения в Сан-Мигеле, штат Риу-Гранди-ду-Норти (архивное фото)', 'Social security office in São Miguel, Rio Grande do Norte (library photo)')
ART_IMG['brazil-petrol-ethanol-tax-relief-extended-31-january-2027-decree'] = 'br-fuel-station-teresina'
ART_IMG['brazil-biometrics-social-benefits-waiver-extended-30-june-2027-migrants'] = 'br-passport'
ART_IMG['brazil-inss-retirement-rules-1-january-2027-age-points'] = 'br-inss-sao-miguel-0101'
ART_IMG['brazil-porto-alegre-emergency-storm-water-power-southern-rain-december-2026'] = 'br-porto-alegre-gasometro-0101'
ART_IMG['brazil-dollar-ends-2026-at-5-73-reais-up-4-39-percent'] = 'br-saopaulo'
