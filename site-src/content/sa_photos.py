"""South Africa photo retrofit (Dec 2026): 2-3 licensed in-body photos per guide, heroes where missing.
Applied from build.py via sa_photos.apply(ARTS). Credits live in credits.json; alt texts below."""
import theme

ALT = {
 "za-ortambo": ("Зал вылета в терминале A аэропорта OR Tambo, Йоханнесбург", "Concourse in Terminal A of OR Tambo International Airport, Johannesburg"),
 "za-ortambo-b": ("Зона ожидания в терминале B аэропорта OR Tambo", "Waiting area in Terminal B of OR Tambo International Airport"),
 "ct-tablecloth": ("Облака над Столовой горой в Кейптауне", "Clouds over Table Mountain, Cape Town"),
 "kr-elephant": ("Слон в национальном парке Крюгера", "An elephant in Kruger National Park"),
 "kr-lion": ("Львица в национальном парке Крюгера", "A lioness in Kruger National Park"),
 "kr-skukuza": ("Въезд в лагерь Скукуза в парке Крюгера", "The entrance to Skukuza camp in Kruger National Park"),
 "kr-orpen": ("АЗС у ворот Орпен в национальном парке Крюгера", "A petrol station at the Orpen Gate of Kruger National Park"),
 "za-petrol": ("АЗС Astron Energy в Обсерватории, Кейптаун", "An Astron Energy petrol station in Observatory, Cape Town"),
 "za-n2": ("Вид на район Ланга с трассы N2, Кейптаун", "View of Langa from the N2 highway, Cape Town"),
 "jhb-taxi": ("Микроавтобус-такси в Йоханнесбурге", "A minibus taxi in Johannesburg"),
 "jhb-rv": ("Остановка автобуса Rea Vaya, Йоханнесбург", "A Rea Vaya bus stop in Johannesburg"),
 "ct-uct": ("Кампус Кейптаунского университета с воздуха", "Aerial view of the University of Cape Town campus"),
 "ct-koeberg": ("Атомная станция Кеберг рядом с Кейптауном", "Koeberg nuclear power station near Cape Town"),
 "za-solar": ("Солнечный водонагреватель на крыше дома в ЮАР", "A solar water heater on a roof in South Africa"),
 "ct-clicks": ("Аптека и магазин Clicks в Констанции, Кейптаун", "A Clicks pharmacy store in Constantia, Cape Town"),
 "ct-mediclinic": ("Головной офис сети клиник Mediclinic", "Mediclinic International head office"),
 "za-woolworths": ("Вход в продуктовый магазин Woolworths в Клермонте, Кейптаун", "Entrance to a Woolworths Food store in Claremont, Cape Town"),
 "za-checkers": ("Отдел свежих овощей и фруктов в супермаркете Checkers, Кейптаун", "The fresh produce section of a Checkers supermarket in Cape Town"),
 "za-pnp": ("Супермаркет Pick n Pay в Кейптауне", "A Pick n Pay store in Cape Town"),
 "jhb-melville": ("Седьмая улица в районе Мелвилл, Йоханнесбург", "7th Street in Melville, Johannesburg"),
 "jhb-maboneng": ("Арт-объект в районе Мабонг, Йоханнесбург", "An art installation in the Maboneng district, Johannesburg"),
 "jhb-park": ("Вокзал Парк-стейшн в Йоханнесбурге", "Park Station in Johannesburg"),
 "jhb-bryanston": ("Улица с цветущими жакарандами в Брайанстоне, Йоханнесбург", "A street lined with jacarandas in Bryanston, Johannesburg"),
 "pta-hatfield": ("Кампус Преторийского университета в Хэтфилде", "The University of Pretoria Hatfield campus"),
 "pta-church": ("Церковная площадь в центре Претории", "Church Square in central Pretoria"),
 "ct-constantia": ("Виноградники в Констанции, Кейптаун", "Vineyards in Constantia, Cape Town"),
 "ct-kirsten": ("Ботанический сад Кирстенбош в Кейптауне", "Kirstenbosch National Botanical Garden, Cape Town"),
 "ct-woodstock": ("Кофейня в районе Вудсток, Кейптаун", "A coffee roastery in Woodstock, Cape Town"),
}

# slug -> (hero key or None, [in-body photo keys])
PLAN = {
 # Cape Town
 "cape-town-cost-of-living-and-rent-2026": (None, ["canalwalk", "za-woolworths"]),
 "cape-town-weather-by-month-2026": (None, ["ct-tablecloth", "camps-bay"]),
 "cape-town-where-to-live-districts-rent-safety-2026": (None, ["camps-bay", "ct-constantia", "ct-kirsten"]),
 "cape-town-schools-admissions-international-school-fees-2026": (None, ["ct-uct", "ct-kirsten"]),
 "cape-town-load-shedding-water-electricity-guide-2026": (None, ["ct-koeberg", "za-solar"]),
 "cape-town-healthcare-medical-aid-private-hospitals-2026": (None, ["ct-mediclinic", "ct-clicks"]),
 "south-africa-remote-work-visa-digital-nomad-2026": (None, ["ct-woodstock", "bokaap"]),
 # Johannesburg and Pretoria
 "johannesburg-where-to-live-safe-districts-2026": (None, ["jhb-melville", "jhb-maboneng", "jhb-bryanston"]),
 "johannesburg-rent-cost-of-living-2026": (None, ["za-rent-downtown", "jhb-hero"]),
 "johannesburg-transport-gautrain-safety-2026": (None, ["jhb-taxi", "jhb-rv", "jhb-park"]),
 "johannesburg-healthcare-hospitals-medical-aid-2026": (None, ["jhb-hero", "jhb-park"]),
 "pretoria-where-to-live-districts-embassy-belt-2026": (None, ["pta-hero", "pta-menlyn"]),
 "pretoria-rent-cost-of-living-2026": (None, ["pta-hatfield", "pta-church"]),
 "pretoria-embassies-home-affairs-vfs-visa-offices-2026": (None, ["pta-hero", "pta-church"]),
 # general, Kruger, visas
 "south-africa-visa-entry-rules-for-russians-2026": (None, ["za-ortambo", "za-ortambo-b"]),
 "south-africa-visa-centres-vfs-embassies-moscow-kyiv-2026": (None, ["za-ortambo-b", "pta-brooklyn"]),
 "south-africa-residence-visas-work-retired-how-to-move-2026": (None, ["za-rent-bree", "jhb-hero"]),
 "south-africa-permanent-residence-citizenship-2026": (None, ["pta-hero", "jhb-hero"]),
 "south-africa-pharmacies-clicks-dis-chem-prescriptions-2026": (None, ["ct-clicks", "ct-mediclinic"]),
 "south-africa-supermarkets-checkers-pick-n-pay-woolworths-delivery-2026": (None, ["za-woolworths", "za-checkers", "za-pnp"]),
 "kruger-park-fees-safari-planning-2026": (None, ["kr-elephant", "kr-lion", "kr-skukuza"]),
 "south-africa-driving-licence-car-rental-2026": ("za-n2", ["za-petrol", "kr-orpen"]),
 "russian-consulate-cape-town-embassy-pretoria-contacts": ("pta-hero", ["pta-brooklyn", "hero-capetown"]),
}
EXTRA_HERO = {"eskom-567-days-without-load-shedding-december-2026": "ct-koeberg"}


def _insert(body, keys):
    """Place photos at the end of the 2nd, 4th and 6th sections (fallback: spread through the text)."""
    heads = [i for i, p in enumerate(body) if isinstance(p, str) and p.startswith("## ")]
    ends = []
    for n in (2, 4, 6):
        if len(heads) > n:
            ends.append(heads[n])  # insert before the heading that starts section n+1
    pos = []
    for j, k in enumerate(keys):
        if j < len(ends):
            pos.append(ends[j])
        else:
            pos.append(max(1, len(body) * (j + 1) // (len(keys) + 1)))
    pos = sorted(pos)
    out = list(body)
    for off, (p, k) in enumerate(zip(pos, keys)):
        out.insert(p + off, "!img:" + k)
    return out


def apply(arts):
    theme.ALT.update(ALT)
    for a in arts:
        s = a["slug"]
        if s in EXTRA_HERO and s not in theme.ART_IMG:
            theme.ART_IMG[s] = EXTRA_HERO[s]
        if s not in PLAN:
            continue
        hero, keys = PLAN[s]
        if hero and s not in theme.ART_IMG:
            theme.ART_IMG[s] = hero
        keys = [k for k in keys if k != theme.ART_IMG.get(s)]
        for l in ("ru", "en"):
            body = a[l]["body"]
            if any(isinstance(p, str) and p.startswith("!img:") for p in body):
                continue
            a[l]["body"] = _insert(body, keys)
