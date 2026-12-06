"""Batch 3 (Dec 2026): merge duplicate South Africa pages into the strongest page.
Merged-away URLs become redirect stubs (noindex + canonical + meta refresh) and drop out of hubs, RSS and sitemaps."""
import html

# old slug -> (target slug, [(ru heading filter), ...]) ; sections of the old page are appended to the target
MERGES = {
    "kak-vehat-v-yuar-grazhdaninu-rossii-2026": "south-africa-visa-entry-rules-for-russians-2026",
    "bezopasen-li-keptaun-v-kakikh-rajonakh-zhit": "cape-town-where-to-live-districts-rent-safety-2026",
    "cape-town-safety-districts-and-places-2026": "cape-town-where-to-live-districts-rent-safety-2026",
}
# sections worth carrying over (by heading text), per old page and language
KEEP = {
    "kak-vehat-v-yuar-grazhdaninu-rossii-2026": {"ru": ["Что взять с собой", "Как это выглядит на практике"], "en": None},
    "bezopasen-li-keptaun-v-kakikh-rajonakh-zhit": {"ru": ["Как снизить риски без паники"], "en": None},
    "cape-town-safety-districts-and-places-2026": {"ru": ["Экстренные номера и осторожность", "Районы, куда чаще селят гостей", "Что посмотреть", "Сезон и ограничения"], "en": None},
}
RETITLE = {
    "south-africa-visa-entry-rules-for-russians-2026": (
        "Нужна ли виза в ЮАР гражданам России в 2026 году: въезд, сроки, ETA и документы",
        "Do Russian citizens need a visa for South Africa in 2026? Entry, length of stay, ETA and documents"),
    "cape-town-where-to-live-districts-rent-safety-2026": (
        "Безопасен ли Кейптаун и где жить: районы, аренда и безопасность в 2026 году",
        "Is Cape Town safe and where to live: districts, rent and safety in 2026"),
}
STUBS = []  # (old article, target article)

def _sections(body):
    out, cur = [], None
    for p in body:
        if p.startswith("## "):
            cur = [p]; out.append(cur)
        elif cur is not None:
            cur.append(p)
    return out

def apply(arts):
    by = {a["slug"]: a for a in arts}
    for old, tgt in MERGES.items():
        if old not in by or tgt not in by: continue
        o, t = by[old], by[tgt]
        for l in ("ru", "en"):
            secs = _sections(o[l]["body"])
            keep_ru = KEEP[old]["ru"]
            if l == "ru":
                idx = [i for i, s in enumerate(secs) if s[0][3:].strip() in keep_ru]
                KEEP[old]["en"] = idx
            else:
                idx = KEEP[old]["en"] or []
            add = [p for i in idx if i < len(secs) for p in secs[i]]
            have = {p.strip() for p in t[l]["body"]}
            add = [p for p in add if p.strip() not in have]
            b = t[l]["body"]
            # insert before the target's trailing disclaimer paragraph if it has one, otherwise append
            tail = len(b)
            if b and not b[-1].startswith(("## ", "- ", "|")) and len(b[-1]) < 220: tail = len(b) - 1
            t[l]["body"] = b[:tail] + add + b[tail:]
            qs = {q for q, _ in t[l]["faq"]}
            t[l]["faq"] = t[l]["faq"] + [(q, a) for q, a in o[l]["faq"] if q not in qs][:2]
            t[l]["keywords"] = t[l]["keywords"] + ", " + o[l]["keywords"] if isinstance(t[l]["keywords"], str) else t[l]["keywords"]
        srcs = [tuple(s) if isinstance(s, list) else s for s in t["sources"]]
        for s in o["sources"]:
            s2 = tuple(s) if isinstance(s, list) else s
            if s2 not in srcs: t["sources"].append(s); srcs.append(s2)
        STUBS.append((o, t))
    for tgt, (ru, en) in RETITLE.items():
        if tgt in by: by[tgt]["ru"]["title"], by[tgt]["en"]["title"] = ru, en
    gone = {o["slug"] for o, _ in STUBS}
    arts[:] = [a for a in arts if a["slug"] not in gone]

def write_stubs(B):
    for o, t in STUBS:
        for l in B.LANGS:
            dest = B.url(B.art_path(t, l)); title = html.escape(t[l]["title"])
            label = "Материал перенесён" if l == "ru" else "This page has moved"
            go = "Перейти" if l == "ru" else "Go to"
            B.write(B.art_path(o, l), f'<!doctype html><html lang="{l}"><head><meta charset="utf-8"><title>{title}</title>'
                    f'<meta name="robots" content="noindex,follow"><link rel="canonical" href="{dest}">'
                    f'<meta http-equiv="refresh" content="0; url={dest}"><meta name="viewport" content="width=device-width,initial-scale=1"></head>'
                    f'<body><p>{label}. {go}: <a href="{dest}">{title}</a></p></body></html>')
