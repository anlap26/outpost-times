"""Quality gate for the SEO-plan guides (Dec 2026): >=600 words per language, 2+ licensed in-body photos,
4-6 same-site related links, FAQ, sources, and banned language wording. Run: python3 check_guides.py"""
import re, sys, json, importlib
sys.dont_write_bytecode = True
import theme
from content import travel_b1
MODS = [travel_b1]
for name in ("travel_b2", "travel_b4", "sa_guides_e", "world_guides_2027", "guides_dec11_za", "guides_dec11_br", "guides_dec11_ar", "guides_dec12_ot", "guides_dec17_ot"):
    try: MODS.append(importlib.import_module("content." + name))
    except ModuleNotFoundError: pass
from content import visa_ext
from content import guides_br_a
EXTRA = [visa_ext.EG_VISA, visa_ext.TZ_VISA, guides_br_a.ENTRY]
BANNED = re.compile(r"русск|русскоязыч|Russian[- ]speak|in Russian\b|Russian language|на русском", re.I)
CREDITS = json.load(open("credits.json"))
import build  # noqa: E402  (gives the full slug list)
slugs = {a["slug"] for a in build.ARTS}
errs = []
arts = [a for m in MODS for a in m.ARTICLES] + EXTRA
alts = {}
for m in MODS: alts.update(getattr(m, "ALT", {}))
alts.update(theme.ALT)
for a in arts:
    s = a["slug"]
    for l in ("ru", "en"):
        b = a[l]["body"]
        wc = len(re.findall(r"\w+", " ".join(x for x in b if not x.startswith("!img:"))))
        if wc < 600: errs.append(f"{s} {l}: {wc} words < 600")
        imgs = [x[5:].strip() for x in b if x.startswith("!img:")]
        if len(imgs) < 2: errs.append(f"{s} {l}: only {len(imgs)} in-body photos")
        for k in imgs:
            if k not in alts: errs.append(f"{s}: no ALT for {k}")
            if k not in CREDITS: errs.append(f"{s}: no credit for {k}")
        txt = " ".join([a[l]["title"], a[l]["desc"], a[l]["keywords"], *b, *[q + " " + r for q, r in a[l]["faq"]]])
        if BANNED.search(txt): errs.append(f"{s} {l}: banned wording '{BANNED.search(txt).group(0)}'")
        if len(a[l]["faq"]) < 3: errs.append(f"{s} {l}: FAQ < 3")
    rel = a.get("related", [])
    if not 4 <= len(rel) <= 6: errs.append(f"{s}: related has {len(rel)} links")
    if slugs is not None:
        for r in rel:
            if r not in slugs: errs.append(f"{s}: related slug missing: {r}")
    if not a["sources"]: errs.append(f"{s}: no sources")
    if s not in theme.ART_IMG: errs.append(f"{s}: no hero image")
print("\n".join(errs) if errs else f"check_guides OK: {len(arts)} guides")
sys.exit(1 if errs else 0)
