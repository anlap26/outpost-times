"""Add 2 topical, licensed in-body photos to older Brazil/Africa guides that have none (Dec 2026 SEO plan).
Each photo renders through theme.fig (alt text, credit caption, width/height, loading=lazy)."""
import theme

NEW_ALT = {
 "br-reveillon": ("Новогодний салют над Копакабаной", "New Year fireworks over Copacabana"),
 "br-reveillon-2": ("Салют на Копакабане в новогоднюю ночь", "Fireworks on Copacabana on New Year's Eve"),
 "br-sambadrome": ("Костюмы участников парада на Самбодроме", "Costumed dancers at the Sambadrome parade"),
 "br-sugarloaf": ("Гора Сахарная Голова в Рио-де-Жанейро", "Sugarloaf Mountain in Rio de Janeiro"),
 "br-ipanema": ("Пляж Ипанема на закате", "Ipanema beach at sunset"),
 "ke-mara": ("Гну переходят реку Мара во время миграции", "Wildebeest crossing the Mara River during the migration"),
 "ke-amboseli": ("Слоны в Амбосели на фоне Килиманджаро", "Elephants in Amboseli with Kilimanjaro behind"),
 "ke-giraffe": ("Жираф в национальном парке Найроби", "A giraffe in Nairobi National Park"),
 "ke-diani": ("Рассвет на пляже Диани", "Sunrise at Diani Beach"),
 "ma-chefchaouen": ("Синие улочки Шефшауэна", "The blue lanes of Chefchaouen"),
 "ma-fes": ("Кожевенные чаны Шуара в Фесе", "The Chouara tannery vats in Fes"),
 "ma-merzouga": ("Дюны Эрг-Шебби у Мерзуги", "The Erg Chebbi dunes near Merzouga"),
 "ma-aitbenhaddou": ("Ксар Айт-Бен-Хадду", "The ksar of Aït Benhaddou"),
 "ma-essaouira": ("Порт Эс-Сувейры", "The port of Essaouira"),
 "ma-jemaa": ("Площадь Джема-эль-Фна в Марракеше на закате", "Jemaa el-Fnaa square in Marrakesh at sunset"),
}

POOLS = {
 "brazil": [("sao-paulo", ["br-saopaulo", "br-metro-rush", "br-rain-sp"]), ("rio", ["br-ipanema", "br-sugarloaf", "br-copacabana"]),
            ("florianopolis", ["br-floripa", "br-copacabana"]), ("salvador", ["br-salvador", "br-floripa"]), ("iguacu", ["br-iguacu", "br-sugarloaf"]),
            ("carnival", ["br-sambadrome", "br-reveillon"]), ("holiday", ["br-sambadrome", "br-reveillon"]),
            ("transport", ["br-metro-rush", "br-congonhas"]), ("sim", ["br-metro-rush", "br-saopaulo"]), ("shopping", ["br-airport-guarulhos", "br-saopaulo"]),
            ("visa", ["br-passport", "br-esplanada"]), ("residen", ["br-esplanada", "br-passport"]), ("citizenship", ["br-esplanada", "br-passport"]),
            ("police", ["br-passport", "br-esplanada"]), ("cpf", ["br-esplanada", "br-passport"]), ("ctps", ["br-esplanada", "br-passport"]),
            ("", ["br-sugarloaf", "br-ipanema", "br-saopaulo", "br-salvador", "br-floripa", "br-copacabana"])],
 "egypt": [("", ["eg-hrg-aerial", "eg-naama", "eg-giza", "eg-hrg-dahar", "eg-sharm-oldmarket", "eg-luxor-nile", "eg-makadi"])],
 "kenya": [("", ["ke-giraffe", "ke-amboseli", "ke-diani", "ke-mara", "savanna"])],
 "morocco": [("", ["ma-jemaa", "ma-chefchaouen", "ma-essaouira", "ma-fes", "ma-aitbenhaddou"])],
 "tanzania": [("", ["tz-stonetown-door", "tz-paje", "tz-kendwa", "tz-dhow", "tz-matemwe"])],
}

def apply(arts, credits):
    theme.ALT.update(NEW_ALT)
    rot = {}
    for a in arts:
        c = a["country"]
        if a["type"] != "guide" or c not in POOLS: continue
        if any(p.startswith("!img:") for p in a["ru"]["body"]): continue
        hero = theme.ART_IMG.get(a["slug"])
        pool = next(keys for kw, keys in POOLS[c] if kw in a["slug"])
        pool = [k for k in pool if k != hero and k in credits and k in theme.ALT]
        if not pool: continue
        i = rot.get(c, 0); rot[c] = i + 1
        pick = [pool[(i + j) % len(pool)] for j in range(min(2, len(pool)))]
        for l in ("ru", "en"):
            b = a[l]["body"]
            heads = [n for n, p in enumerate(b) if p.startswith("## ")]
            spots = [heads[len(heads) // 3], heads[(2 * len(heads)) // 3]] if len(heads) >= 3 else [len(b) // 3 or 1, (2 * len(b)) // 3 or 1]
            for k, pos in sorted(zip(pick, spots), key=lambda t: -t[1]):
                b.insert(pos, "!img:" + k)
