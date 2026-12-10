"""Pre-publish check for daily country news (run from site-src).

  python3 check_news.py [COUNTRY] [YYYY-MM-DD]

COUNTRY is brazil (default), georgia, armenia, new-zealand, serbia or el-salvador; the date defaults to all dates.
Checks every news item of that country and date: 250+ words per language, the "what it means"
section, wording rules, 4-6 related links that exist (mostly guides of the same country),
sources, keywords and a credited photo. Exit code 1 on any problem."""
import re, sys, json, os, importlib
import theme

HERE = os.path.dirname(os.path.abspath(__file__))
# country -> (news module, guide modules, place name in the heading (ru, en), slug prefixes of its guides)
COUNTRIES = {
    "brazil": ("brazil", ["guides_br_a", "guides_br_b", "guides_br_c"], ("Бразилии", "Brazil"),
               ("brazil-", "sao-paulo", "rio-de", "florianopolis")),
    "georgia": ("georgia", ["guides_ge_a", "guides_ge_b", "guides_ge_c"], ("Грузии", "Georgia"),
                ("georgia-", "tbilisi-", "batumi-", "kutaisi-")),
    "armenia": ("armenia", ["guides_am_a", "guides_am_b", "guides_am_c"], ("Армении", "Armenia"),
                ("armenia-", "yerevan-", "gyumri-")),
    "new-zealand": ("new_zealand", ["guides_nz_a", "guides_nz_b", "guides_nz_c", "guides_nz_d"], ("Новой Зеландии", "New Zealand"),
                    ("new-zealand-", "auckland-", "wellington-", "christchurch-", "queenstown-")),
    "serbia": ("serbia", ["guides_rs_a", "guides_rs_b", "guides_rs_c"], ("Сербии", "Serbia"),
               ("serbia-", "belgrade-", "novi-sad-", "nis-")),
    "el-salvador": ("el_salvador", ["guides_sv_a", "guides_sv_b", "guides_sv_c"], ("Сальвадоре", "El Salvador"),
                    ("el-salvador-", "salvador-", "san-salvador-", "el-tunco-", "el-zonte-", "surf-")),
    "argentina": ("argentina", ["travel_b4"], ("Аргентине", "Argentina"), ("argentina-", "buenos-aires-", "moving-to-argentina")),
    "uruguay": ("uruguay", ["travel_b4"], ("Уругвае", "Uruguay"), ("uruguay-", "montevideo-", "moving-to-uruguay")),
    "paraguay": ("paraguay", ["travel_b4"], ("Парагвае", "Paraguay"), ("paraguay-", "asuncion-", "moving-to-paraguay")),
    "madagascar": ("madagascar", ["guides_mg"], ("Мадагаскаре", "Madagascar"), ("madagascar-", "nosy-be-")),
    "belize": ("belize", ["travel_b4"], ("Белизе", "Belize"), ("belize-", "moving-to-belize")),
}
BAD_RU = re.compile(r"русск|на русском|релокант", re.I)
CLICHE = re.compile(r"в современном мире|не секрет, что|стоит отметить|it is worth noting|in today's fast-paced|delve", re.I)

def words(a, l): return len(re.findall(r"\w+", " ".join(a[l]["body"])))

def load(name):
    try:
        return importlib.import_module("content." + name)
    except ModuleNotFoundError as e:
        if e.name != "content." + name: raise
        return None

def main(country="brazil", day=None):
    news_name, guide_names, (place_ru, place_en), prefixes = COUNTRIES[country]
    head = {"ru": "Что это значит для живущих в " + place_ru, "en": "What it means for people living in " + place_en}
    news_mod = load(news_name)
    mods = [m for m in [news_mod] + [load(n) for n in guide_names] if m]
    for m in mods: theme.ART_IMG.update(getattr(m, "IMG", {})); theme.ALT.update(getattr(m, "ALT", {}))
    allslugs = {x["slug"] for m in mods for x in m.ARTICLES}
    credits = json.load(open(os.path.join(HERE, "credits.json"), encoding="utf-8"))
    news = [a for a in (news_mod.ARTICLES if news_mod else []) if a["type"] == "news" and a.get("country") == country
            and (day is None or a["date"] == day)]
    bad = []
    for a in news:
        s = a["slug"]
        for l in ("ru", "en"):
            d = a[l]
            if words(a, l) < 250: bad.append((s, l, "under 250 words", words(a, l)))
            if not any(head[l] in b for b in d["body"]): bad.append((s, l, "missing heading", head[l]))
            if not d.get("keywords") or not d.get("desc"): bad.append((s, l, "missing keywords/desc"))
            if CLICHE.search(" ".join(d["body"])): bad.append((s, l, "cliche phrase"))
        if BAD_RU.search(json.dumps(a["ru"], ensure_ascii=False)): bad.append((s, "ru", "forbidden word (русск/на русском/релокант)"))
        rel = a.get("related", [])
        if not 4 <= len(rel) <= 6: bad.append((s, "related count", len(rel)))
        for r in rel:
            if r not in allslugs: bad.append((s, "unknown related", r))
        if sum(1 for r in rel if r.startswith(prefixes)) < max(len(rel) - 1, 1): bad.append((s, f"related should be mostly {place_en} guides"))
        if not a.get("sources"): bad.append((s, "no source"))
        k = theme.ART_IMG.get(s)
        if not k: bad.append((s, "no photo mapped (IMG in the news module or theme.ART_IMG)"))
        elif k not in credits or k not in theme.ALT: bad.append((s, "photo not credited / no alt", k))
    print(f"checked {len(news)} {place_en} news items" + (f" dated {day}" if day else ""))
    for b in bad: print("PROBLEM:", *b)
    return 1 if bad or not news else 0

if __name__ == "__main__":
    args = sys.argv[1:]
    country = args.pop(0) if args and args[0] in COUNTRIES else "brazil"
    sys.exit(main(country, args[0] if args else None))
