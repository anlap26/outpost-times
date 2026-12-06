"""In-body photos for the Georgia/Armenia/Serbia/El Salvador guides (2 per guide besides the hero).
Each line "!img:key" renders via theme.fig: alt text, credit caption, width/height, loading=lazy.
Usage at the end of a guide module: _bodyimg.apply(ARTICLES, IMG)."""
import theme

ALT = {
 "ge-psh": ("Дом юстиции в Тбилиси, где работает Public Service Hall", "The Public Service Hall building in Tbilisi"),
 "ge-airport": ("Зал вылета в аэропорту Тбилиси", "Departures hall at Tbilisi airport"),
 "ge-kut-airport": ("Самолёт Wizz Air в аэропорту Кутаиси", "A Wizz Air plane at Kutaisi airport"),
 "ge-sarpi": ("Пограничный пункт Сарпи на границе Грузии и Турции", "Sarpi border crossing between Georgia and Turkey"),
 "ge-boulevard": ("Аллея Батумского бульвара", "An alley on Batumi Boulevard"),
 "ge-gudauri": ("Горнолыжный курорт Гудаури", "Gudauri ski resort"),
 "ge-oldtown": ("Крепость Нарикала и Старый город Тбилиси в сумерках", "Narikala fortress and Tbilisi Old Town at dusk"),
 "ge-mestia": ("Сванские башни в Местии", "Svan towers in Mestia"),
 "ge-train": ("Двухэтажный поезд Грузинской железной дороги в Тбилиси", "A Georgian Railway double-decker train in Tbilisi"),
 "ge-tbc": ("Отделение TBC Bank в центре Тбилиси", "A TBC Bank building in central Tbilisi"),
 "ge-narikala": ("Панорама Тбилиси с крепости Нарикала", "Tbilisi seen from Narikala fortress"),
 "am-zvartnots": ("Терминал аэропорта Звартноц", "Zvartnots airport terminal"),
 "am-cascade": ("Каскад в Ереване", "The Cascade in Yerevan"),
 "am-vernissage": ("Ковры на рынке Вернисаж в Ереване", "Rugs at the Vernissage market in Yerevan"),
 "am-dilijan": ("Озеро в Дилижане", "The town lake in Dilijan"),
 "am-northern": ("Северный проспект в Ереване", "Northern Avenue in Yerevan"),
 "am-kumayri": ("Исторический район Кумайри в Гюмри", "The Kumayri historic district in Gyumri"),
 "am-bus": ("Остановка общественного транспорта в Ереване зимой", "A bus stop in Yerevan in winter"),
 "am-khorvirap": ("Монастырь Хор Вирап и гора Арарат", "Khor Virap monastery and Mount Ararat"),
 "am-geghard": ("Монастырь Гегард", "Geghard monastery"),
 "am-matenadaran": ("Матенадаран в Ереване", "The Matenadaran in Yerevan"),
 "am-ysu": ("Главный корпус Ереванского государственного университета", "Main building of Yerevan State University"),
 "am-border": ("Указатели на границе Армении и Грузии в Баграташене", "Border signs at Bagratashen on the Armenia–Georgia border"),
}

HERO = {
 "georgia-entry-rules-visa-free-year-insurance-2026": "ge-airport",
 "georgia-documents-tax-id-personal-number-apostille-2026": "ge-psh",
 "georgia-bank-account-foreigners-2026": "ge-tbc",
 "georgia-transport-metro-bolt-trains-driving-licence-2026": "ge-train",
 "armenia-entry-rules-russians-internal-passport-180-days-2026": "am-zvartnots",
 "armenia-transport-yerevan-metro-taxi-driving-licence-2026": "am-bus",
 "armenia-schools-kindergartens-2026": "am-ysu",
}

BODY = {
 "georgia-entry-rules-visa-free-year-insurance-2026": ["ge-sarpi", "ge-kut-airport"],
 "georgia-residence-permit-types-2026": ["ge-psh", "ge-oldtown"],
 "georgia-residence-permit-property-150k-investment-2026": ["ge-psh", "ge-boulevard"],
 "georgia-permanent-residence-citizenship-2026": ["ge-psh", "ge-narikala"],
 "georgia-work-permit-right-to-work-2026": ["ge-psh", "ge-rustaveli"],
 "georgia-documents-tax-id-personal-number-apostille-2026": ["ge-tbilisi", "ge-rustaveli"],
 "georgia-remote-work-digital-nomads-it-2026": ["ge-oldtown", "ge-boulevard"],
 "georgia-bank-account-foreigners-2026": ["ge-rustaveli", "ge-metro"],
 "georgia-cards-money-transfers-cash-2026": ["ge-tbc", "ge-airport"],
 "georgia-individual-entrepreneur-1-percent-small-business-2026": ["ge-psh", "ge-tbc"],
 "georgia-tax-residency-183-days-income-tax-2026": ["ge-psh", "ge-airport"],
 "georgia-healthcare-insurance-clinics-2026": ["ge-narikala", "ge-batumi"],
 "georgia-pharmacies-prescriptions-2026": ["ge-rustaveli", "ge-oldtown"],
 "georgia-renting-apartment-tbilisi-batumi-2026": ["ge-narikala", "ge-boulevard"],
 "georgia-buying-property-foreigners-2026": ["ge-psh", "ge-narikala"],
 "georgia-cost-of-living-2026": ["ge-tklapi", "ge-metro"],
 "georgia-supermarkets-markets-food-prices-2026": ["ge-oldtown", "ge-tbilisi"],
 "georgia-sim-card-esim-magti-silknet-cellfie-2026": ["ge-airport", "ge-rustaveli"],
 "georgia-transport-metro-bolt-trains-driving-licence-2026": ["ge-metro", "ge-kut-airport"],
 "georgia-safety-scams-emergency-112-2026": ["ge-rustaveli", "ge-gudauri"],
 "georgia-public-holidays-2026-2027": ["ge-oldtown", "ge-mestia"],
 "georgia-schools-kindergartens-learning-georgian-2026": ["ge-narikala", "ge-boulevard"],
 "georgia-moving-with-pets-2026": ["ge-airport", "ge-boulevard"],
 "tbilisi-living-guide-neighbourhoods-2026": ["ge-oldtown", "ge-narikala"],
 "batumi-living-guide-2026": ["ge-boulevard", "ge-sarpi"],
 "kutaisi-living-guide-2026": ["ge-kut-airport", "ge-train"],
 "georgia-first-trip-when-to-go-kazbegi-wine-2026": ["ge-mestia", "ge-gudauri"],
 "armenia-entry-rules-russians-internal-passport-180-days-2026": ["am-border", "am-republic"],
 "armenia-residence-permit-new-rules-november-2026": ["am-republic", "am-northern"],
 "armenia-residence-permit-sole-proprietor-business-2026": ["am-northern", "am-republic"],
 "armenia-family-residence-permanent-residence-2026": ["am-cascade", "am-republic"],
 "armenia-citizenship-naturalization-dual-2026": ["am-matenadaran", "am-yerevan"],
 "armenia-work-eaeu-certificate-work-visa-2026": ["am-northern", "am-zvartnots"],
 "armenia-public-service-number-social-card-documents-2026": ["am-northern", "am-cascade"],
 "armenia-remote-work-it-freelancers-2026": ["am-cascade", "am-dilijan"],
 "armenia-bank-account-foreigners-2026": ["am-northern", "am-cascade"],
 "armenia-cards-mir-money-transfers-2026": ["am-zvartnots", "am-northern"],
 "armenia-individual-entrepreneur-turnover-tax-microbusiness-2026": ["am-republic", "am-vernissage"],
 "armenia-tax-residency-183-days-income-tax-2026": ["am-republic", "am-zvartnots"],
 "armenia-healthcare-universal-insurance-polyclinic-2026": ["am-cascade", "am-northern"],
 "armenia-pharmacies-electronic-prescriptions-2026": ["am-northern", "am-republic"],
 "armenia-renting-apartment-yerevan-2026": ["am-cascade", "am-northern"],
 "armenia-buying-property-foreigners-2026": ["am-cascade", "am-kumayri"],
 "armenia-cost-of-living-2026": ["am-vernissage", "am-bus"],
 "armenia-supermarkets-markets-food-2026": ["am-vernissage", "am-northern"],
 "armenia-sim-card-esim-viva-team-ucom-2026": ["am-zvartnots", "am-northern"],
 "armenia-transport-yerevan-metro-taxi-driving-licence-2026": ["am-metro", "am-zvartnots"],
 "armenia-safety-border-emergency-numbers-2026": ["am-border", "am-dilijan"],
 "armenia-public-holidays-2026-2027": ["am-geghard", "am-cascade"],
 "armenia-schools-kindergartens-2026": ["am-matenadaran", "am-cascade"],
 "armenia-moving-with-pets-2026": ["am-zvartnots", "am-dilijan"],
 "yerevan-living-guide-districts-2026": ["am-cascade", "am-northern"],
 "gyumri-living-guide-2026": ["am-kumayri", "am-border"],
 "armenia-first-trip-garni-geghard-sevan-tatev-2026": ["am-geghard", "am-khorvirap"],
}

def apply(arts, img, body=BODY, hero=HERO, alt=ALT):
    theme.ALT.update(alt)
    for a in arts:
        s = a["slug"]
        if s in hero: img[s] = hero[s]
        picks = [k for k in body.get(s, []) if k != img.get(s)]
        for l in ("ru", "en"):
            b = a[l]["body"]
            if any(p.startswith("!img:") for p in b): continue
            heads = [n for n, p in enumerate(b) if p.startswith("## ")]
            spots = [heads[len(heads) // 3], heads[(2 * len(heads)) // 3]] if len(heads) >= 3 else [max(1, len(b) // 3), max(1, (2 * len(b)) // 3)]
            for k, pos in sorted(zip(picks, spots), key=lambda t: -t[1]):
                b.insert(pos, "!img:" + k)
