"""Pre-publish check for Brazil daily news (run from site-src: python3 check_news.py [YYYY-MM-DD]).

Checks every Brazil news item of the given date (default: all dates): 250+ words per language,
the "what it means" paragraph, Russian wording rules, 4-6 related links that exist (mostly Brazil),
sources, keywords and a credited photo. Exit code 1 on any problem."""
import re, sys, json, os
import theme
from content import brazil, guides_br_a, guides_br_b, guides_br_c

HERE = os.path.dirname(os.path.abspath(__file__))
HEAD = {"ru": "Что это значит для живущих в Бразилии", "en": "What it means for people living in Brazil"}
BAD_RU = re.compile(r"русск|на русском|релокант", re.I)
CLICHE = re.compile(r"в современном мире|не секрет, что|стоит отметить|it is worth noting|in today's fast-paced|delve", re.I)

def words(a, l): return len(re.findall(r"\w+", " ".join(a[l]["body"])))

def main(day=None):
    allslugs = {x["slug"] for m in (guides_br_a, guides_br_b, guides_br_c, brazil) for x in m.ARTICLES}
    credits = json.load(open(os.path.join(HERE, "credits.json"), encoding="utf-8"))
    news = [a for a in brazil.ARTICLES if a["type"] == "news" and (day is None or a["date"] == day)]
    bad = []
    for a in news:
        s = a["slug"]
        for l in ("ru", "en"):
            d = a[l]
            if words(a, l) < 250: bad.append((s, l, "under 250 words", words(a, l)))
            if not any(HEAD[l] in b for b in d["body"]): bad.append((s, l, "missing heading", HEAD[l]))
            if not d.get("keywords") or not d.get("desc"): bad.append((s, l, "missing keywords/desc"))
            if CLICHE.search(" ".join(d["body"])): bad.append((s, l, "cliche phrase"))
        if BAD_RU.search(json.dumps(a["ru"], ensure_ascii=False)): bad.append((s, "ru", "forbidden word (русск/на русском/релокант)"))
        rel = a.get("related", [])
        if not 4 <= len(rel) <= 6: bad.append((s, "related count", len(rel)))
        for r in rel:
            if r not in allslugs: bad.append((s, "unknown related", r))
        if sum(1 for r in rel if r.startswith(("brazil-", "sao-paulo", "rio-de", "florianopolis"))) < max(len(rel) - 1, 1): bad.append((s, "related should be mostly Brazil guides"))
        if not a.get("sources"): bad.append((s, "no source"))
        k = theme.ART_IMG.get(s)
        if not k: bad.append((s, "no photo mapped (theme.ART_IMG)"))
        elif k not in credits or k not in theme.ALT: bad.append((s, "photo not credited / no alt", k))
    print(f"checked {len(news)} Brazil news items" + (f" dated {day}" if day else ""))
    for b in bad: print("PROBLEM:", *b)
    return 1 if bad or not news else 0

if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else None))
