"""Batch 3 (Dec 2026): split country hubs into three pillars: Moving / Living / Travel."""
import html
E = html.escape
P = [("move", "Переезд", "Moving"), ("life", "Жизнь", "Living"), ("travel", "Путешествие", "Travel")]
MOVE_KW = ("visa", "eta", "residen", "permit", "citizenship", "embass", "entry", "consulate", "moving-to", "kak-vehat", "vfs",
           "remote-work", "digital-nomad", "permanent", "naturali", "crnm", "cpf", "ctps", "police-registration", "childbirth", "pros-and-cons", "documents", "apostille")
TRAVEL_KW = ("weather", "safari", "kruger", "route", "itinerary", "excursion", "tipping", "when-to-go", "where-to-stay", "how-to-get",
             "new-year", "tourists", "in-january", "in-february", "-vs-", "hurghada-or-sharm", "carnival", "reveillon", "first-trip", "trip", "holidays", "travel-route")
TRAVEL_SLUGS = set()

def pillar(a):
    s = a["slug"]
    if s in TRAVEL_SLUGS or any(k in s for k in TRAVEL_KW): return "travel"
    if any(k in s for k in MOVE_KW): return "move"
    return "life"

BR_PILLAR = {"С чего начать": "move", "Въезд и визы": "move", "ВНЖ, ПМЖ и гражданство": "move", "Документы": "move", "Путешествия": "travel"}

def html_for(slug, l, guides, card, groups=None):
    """Return pillar sections. groups: optional [((ru,en),[slugs])] (Brazil) rendered as h3 inside pillars."""
    gmap = {a["slug"]: a for a in guides}
    blocks = {k: [] for k, _, _ in P}
    used = set()
    if groups:
        for g in groups:
            (gru, gen), sl = g[0], g[1]
            items = [gmap[x] for x in sl if x in gmap and x not in used]
            if not items: continue
            used.update(a["slug"] for a in items)
            pk = (g[2] if len(g) > 2 else None) or BR_PILLAR.get(gru) or "life"
            blocks[pk].append(f"<h3>{E(gru if l == 'ru' else gen)}</h3><div class=\"grid\">{''.join(card(a, l) for a in items)}</div>")
    rest = {k: [] for k, _, _ in P}
    for a in guides:
        if a["slug"] not in used: rest[pillar(a)].append(a)
    for k in rest:
        if rest[k]:
            head = (f"<h3>{'Ещё' if l == 'ru' else 'More'}</h3>" if blocks[k] else "")
            blocks[k].append(head + f"<div class=\"grid\">{''.join(card(a, l) for a in rest[k])}</div>")
    nav = " · ".join(f'<a href="#{k}">{E(ru if l == "ru" else en)}</a>' for k, ru, en in P if blocks[k])
    out = [f'<nav class="pillars" aria-label="{"Разделы" if l == "ru" else "Sections"}"><strong>{"Разделы:" if l == "ru" else "Sections:"}</strong> {nav}</nav>']
    for k, ru, en in P:
        if blocks[k]: out.append(f'<section id="{k}"><h2>{E(ru if l == "ru" else en)}</h2>{"".join(blocks[k])}</section>')
    return "".join(out)
