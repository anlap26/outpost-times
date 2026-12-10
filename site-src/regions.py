"""Batch 3 (Dec 2026): region hubs /{l}/africa/ and /{l}/latin-america/."""
import html
E = html.escape
REGIONS = {
 "africa": dict(countries=["south-africa", "egypt", "morocco", "kenya", "tanzania", "madagascar"],
   ru=("Африка: переезд, жизнь и путешествия — ЮАР, Египет, Марокко, Кения, Занзибар, Мадагаскар",
       "Гайды по странам Африки: визы и въезд для граждан России, Украины и Беларуси, ВНЖ, деньги, жильё, безопасность, сафари и пляжный отдых.",
       "Африка переезд, жизнь в Африке, путешествие в Африку, виза ЮАР, виза Египет, виза Марокко, виза Кения, Занзибар виза, сафари Кения, Мадагаскар виза, отдых в Египте",
       ["Здесь собраны наши гайды по шести странам Африки. В каждой стране материалы разделены на три части: «Переезд» (въезд, визы, ВНЖ, документы), «Жизнь» (деньги и банки, жильё, медицина, связь, безопасность) и «Путешествие» (погода по месяцам, маршруты, экскурсии, цены).",
        "Правила въезда отличаются для граждан России, Украины и Беларуси, поэтому в визовых гайдах мы разбираем каждый случай отдельно и указываем дату проверки и официальные источники.",
        "Если вы выбираете страну для зимнего отдыха, начните с Египта и Занзибара; для сафари — с Кении и Танзании; для лемуров и баобабов — с Мадагаскара; для переезда и долгой жизни — с ЮАР и Марокко."]),
   en=("Africa: moving, living and travel — South Africa, Egypt, Morocco, Kenya, Zanzibar, Madagascar",
       "Country guides for Africa: entry rules for citizens of Russia, Ukraine and Belarus, residence, money, housing, safety, safaris and beach holidays.",
       "moving to Africa, living in Africa, Africa travel, South Africa visa, Egypt visa, Morocco visa, Kenya visa, Zanzibar visa, Kenya safari, Madagascar visa, Egypt holiday",
       ["Our guides to six African countries are collected here. For each country they are split into three parts: Moving (entry, visas, residence, documents), Living (money and banks, housing, healthcare, SIM cards, safety) and Travel (weather by month, routes, excursions, prices).",
        "Entry rules differ for citizens of Russia, Ukraine and Belarus, so our visa guides treat each case separately and show the date we checked them and the official sources.",
        "Choosing a winter holiday? Start with Egypt and Zanzibar. For a safari, Kenya and Tanzania; for lemurs and baobabs, Madagascar. For moving and long stays, South Africa and Morocco."])),
 "latin-america": dict(countries=["brazil", "argentina", "uruguay", "paraguay", "belize", "el-salvador"],
   ru=("Латинская Америка: переезд, жизнь и путешествия — Бразилия, Аргентина, Уругвай, Парагвай, Белиз",
       "Гайды по странам Латинской Америки: въезд для граждан России, Украины и Беларуси, ВНЖ и гражданство, банки, жильё, медицина, безопасность и путешествия.",
       "переезд в Латинскую Америку, жизнь в Латинской Америке, Бразилия ВНЖ, Аргентина ВНЖ, Уругвай ВНЖ, Парагвай ВНЖ, Белиз переезд, безвиз Латинская Америка",
       ["Здесь собраны наши гайды по странам Латинской Америки. В каждой стране материалы разделены на «Переезд», «Жизнь» и «Путешествие».",
        "Во многих странах региона граждане России, Украины и Беларуси въезжают без визы, но сроки пребывания и требования отличаются; в гайдах по въезду мы разбираем каждый паспорт отдельно и даём ссылки на официальные источники.",
        "Для переезда с ВНЖ и последующим гражданством чаще всего сравнивают Бразилию, Аргентину, Уругвай и Парагвай; Белиз выбирают ради английского языка в официальных документах и близости к Карибскому морю."]),
   en=("Latin America: moving, living and travel — Brazil, Argentina, Uruguay, Paraguay, Belize",
       "Country guides for Latin America: entry for citizens of Russia, Ukraine and Belarus, residence and citizenship, banks, housing, healthcare, safety and travel.",
       "moving to Latin America, living in Latin America, Brazil residence, Argentina residence, Uruguay residence, Paraguay residence, moving to Belize, visa-free Latin America",
       ["Our guides to Latin American countries are collected here. For each country they are split into Moving, Living and Travel.",
        "Citizens of Russia, Ukraine and Belarus can enter many countries in the region without a visa, but the length of stay and requirements differ; our entry guides treat each passport separately and link to official sources.",
        "For moving with residence and later citizenship, people most often compare Brazil, Argentina, Uruguay and Paraguay; Belize appeals because English is its official language and it sits on the Caribbean."])),
 "southeast-asia": dict(countries=["cambodia", "malaysia", "laos"],
   ru=("Юго-Восточная Азия: Камбоджа, Малайзия и Лаос — въезд, жизнь и новости",
       "Гайды и новости по Камбодже, Малайзии и Лаосу: визы и безвиз, карты прибытия, города, деньги и то, что меняется на этой неделе.",
       "Камбоджа виза, Малайзия DE Rantau, Лаос безвиз 30 дней, Юго-Восточная Азия переезд, Пномпень, Куала-Лумпур, Вьентьян",
       ["Здесь собраны гайды и новости по трём странам Юго-Восточной Азии: Камбодже, Малайзии и Лаосу.",
        "Правила въезда для граждан России мы сверяем с текстами соглашений и сайтами МИД. Где правила для Украины или Беларуси в том же источнике не названы, мы так и пишем.",
        "Для короткой поездки чаще сравнивают безвиз Лаоса и 30 дней в Малайзии. Для более долгого удалённого пребывания в Малайзии смотрите DE Rantau: это отдельный пропуск, а не продление туристического штампа."]),
   en=("Southeast Asia: Cambodia, Malaysia and Laos — entry, daily life and news",
       "Guides and news for Cambodia, Malaysia and Laos: visas and visa-free stays, arrival cards, cities, money and what changed this week.",
       "Cambodia visa, Malaysia DE Rantau, Laos visa-free 30 days, Southeast Asia move, Phnom Penh, Kuala Lumpur, Vientiane",
       ["Guides and news for three Southeast Asian countries are collected here: Cambodia, Malaysia and Laos.",
        "We check entry rules for citizens of Russia against treaty texts and foreign-ministry sites. Where the same source does not name the rules for Ukraine or Belarus, we say so.",
        "For a short trip, people often compare Laos's visa-free stay with 30 days in Malaysia. For a longer remote stay in Malaysia, look at DE Rantau: it is a separate pass, not an extension of a tourist stamp."])),
}
ALT = {"sv-cathedral": ("Кафедральный собор в центре Сан-Сальвадора", "Metropolitan Cathedral in central San Salvador")}
REGION_IMG = {"el-salvador": "sv-cathedral", "cambodia": "kh-angkor", "malaysia": "my-klcc", "laos": "la-mekong"}
REGION_OF = {c: r for r, v in REGIONS.items() for c in v["countries"]}
NAME = {"africa": ("Африка", "Africa"), "latin-america": ("Латинская Америка", "Latin America"), "southeast-asia": ("Юго-Восточная Азия", "Southeast Asia")}

def region_link(B, slug, l):
    r = REGION_OF.get(slug)
    if not r: return ""
    n = NAME[r][0 if l == "ru" else 1]
    return f'<p class="region-link">{"Регион" if l == "ru" else "Region"}: <a href="{B.href(f"/{l}/{r}/")}">{E(n)}</a></p>'

def build(B, r, l):
    import pillars
    B.theme.ALT.update(ALT)
    v = REGIONS[r]; title, desc, kw, intro = v[l]; path = f"/{l}/{r}/"
    T = B.T[l]; cs = [c for c in v["countries"] if c in B.COUNTRIES]
    cards, featured = [], []
    for c in cs:
        C = B.COUNTRIES[c]; g = [a for a in B.ARTS if a["country"] == c and a["type"] == "guide"]
        ik = B.theme.COUNTRY_IMG.get(c) or REGION_IMG.get(c) or next((B.theme.ART_IMG[a["slug"]] for a in g if a["slug"] in B.theme.ART_IMG), None)
        th = B.theme.thumb(ik, l, B, B.href(f"/{l}/{c}/")) if ik else ""
        picks = []
        for p in ("move", "life", "travel"):
            x = next((a for a in g if pillars.pillar(a) == p and a not in picks), None)
            if x: picks.append(x)
        featured += picks
        lis = "".join(f'<li><a href="{B.href(B.art_path(a, l))}">{E(a[l]["title"])}</a></li>' for a in picks)
        cards.append(f'<div class="card">{th}<h3><a href="{B.href(f"/{l}/{c}/")}">{C["flag"]} {E(C[l])}</a></h3><p>{E(C["intro_" + l])}</p><ul>{lis}</ul></div>')
    news = [a for a in B.ARTS if a.get("country") in cs and a.get("type") == "news"]
    news.sort(key=lambda a: a.get("date", ""), reverse=True)
    news_html = (f'<h2>{T["news"]}</h2><div class="grid">{"".join(B.card(a, l) for a in news[:12])}</div>' if news else "")
    body = (f'<div class="crumbs"><a href="{B.href(f"/{l}/")}">{T["home"]}</a> › {E(NAME[r][0 if l == "ru" else 1])}</div><h1>{E(title)}</h1>'
            + "".join(f"<p>{E(p)}</p>" for p in intro)
            + news_html
            + f'<h2>{"Страны" if l == "ru" else "Countries"}</h2><div class="grid">{"".join(cards)}</div>')
    chat = B.chat_cfg(r)
    if B.chat_ready(chat):
        body += B.chat_block(r, l)
    crumbs = [(B.brand(l), f"/{l}/"), (NAME[r][0 if l == "ru" else 1], path)]
    ld = [B.org_ld(l), B.crumbs_ld(crumbs), {"@type": "CollectionPage", "name": title, "url": B.url(path), "inLanguage": l,
          "isPartOf": {"@id": B.url(f"/{l}/#website")},
          "mainEntity": {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": B.COUNTRIES[c][l], "url": B.url(f"/{l}/{c}/")} for i, c in enumerate(cs)]},
          "hasPart": [{"@type": "Article", "headline": a[l]["title"], "url": B.url(B.art_path(a, l))} for a in featured]}]
    ik = B.theme.COUNTRY_IMG.get(cs[0]) if cs else None
    B.write(path, B.page(l, path, title, desc, kw, body, ld, img=ik))
    return path
