"""Cape Town directory builder. Called from build.py: directory.build_all(build_module)."""
import re
from content import sa_directory as D
import theme
import sys

SLUG = "south-africa"
MOD = "2026-12-05"
DIRCSS = (".dir-cats{display:flex;flex-wrap:wrap;gap:8px;margin:10px 0 18px}.dir-cats a{border:1px solid var(--b);border-radius:20px;padding:4px 12px;font-size:15px;font-weight:600;background:#fff}.dir-cats a.on{background:var(--c);color:#fff}"
 ".ent{border:1px solid var(--b);border-radius:10px;padding:12px 14px;margin:0 0 12px;background:#fff}.ent h4{margin:0 0 4px;font-size:17px}.ent p{margin:3px 0;font-size:15px}.ent .m{color:var(--m);font-size:14px}"
 ".ver{background:#f6f8fa;border-left:3px solid var(--c);padding:8px 12px;font-size:14px;margin:14px 0}.dtab{width:100%;border-collapse:collapse}.dtab td{border-bottom:1px solid var(--b);padding:6px 4px;vertical-align:top}")
L = {
 "ru": dict(hub="Справочник Кейптауна", ver="Проверено: декабрь 2026", note="Нашли ошибку или устаревший номер? Сообщите в чате, и мы проверим и исправим.", addr="Адрес", tel="Телефон", site="Сайт", src="Источник", count="записей", cats="Разделы справочника", emerg="Экстренные номера", in_hub="Справочник", other="Другие разделы", all="Все материалы по ЮАР"),
 "en": dict(hub="Cape Town directory", ver="Checked: December 2026", note="Spotted a mistake or an outdated number? Tell us in the chat and we will verify and fix it.", addr="Address", tel="Phone", site="Website", src="Source", count="entries", cats="Directory sections", emerg="Emergency numbers", in_hub="Directory", other="Other sections", all="All South Africa stories"),
}
def tel_href(t):
    d = re.sub(r"\s", "", t)
    if re.fullmatch(r"0\d{9}", d): return "+27" + d[1:]
    if re.fullmatch(r"\d{3,5}", d): return d
    return None

def ent_type(cat, e):
    ty = cat["type"]; n = e["n"]
    if ty == "Store": return "ShoppingCenter" if e in D.MALLS else "Organization"
    if ty == "School": return "GovernmentOrganization" if "WCED" in n or "Western Cape Education" in n else "School"
    if ty == "GovernmentOffice": return "GovernmentOrganization" if ("Home Affairs" in n or "ETA" in n) else "Organization"
    if ty == "Organization": return "GovernmentOrganization" if "Tribunal" in n else "Organization"
    return ty

def ent_html(e, l):
    p = [f'<h4>{B.E(e["n"])}</h4>']
    if e["a"]: p.append(f'<p>📍 {B.E(e["a"])}</p>')
    if e["t"]:
        th = tel_href(e["t"]); tt = B.E(e["t"])
        p.append(f'<p>📞 ' + (f'<a href="tel:{th}">{tt}</a>' if th else tt) + '</p>')
    if e["u"]: p.append(f'<p>🌐 <a href="{B.E(e["u"])}" rel="nofollow noopener" target="_blank">{B.E(re.sub(r"^https?://(www\.)?", "", e["u"]).rstrip("/")[:60])}</a></p>')
    if e[l]: p.append(f'<p>{B.E(e[l])}</p>')
    if e["s"]: p.append(f'<p class="m">{L[l]["src"]}: <a href="{B.E(e["s"][1])}" rel="nofollow noopener" target="_blank">{B.E(e["s"][0])}</a></p>')
    return '<div class="ent">' + "".join(p) + '</div>'

def ent_ld(cat, e, l):
    ty = ent_type(cat, e)
    o = {"@type": ty, "name": e["n"]}
    if e["u"]: o["url"] = e["u"]
    if e["t"] and tel_href(e["t"]) and tel_href(e["t"]).startswith("+"): o["telephone"] = tel_href(e["t"])
    if e["a"]:
        o["address"] = {"@type": "PostalAddress", "streetAddress": e["a"], "addressLocality": "Cape Town", "addressRegion": "Western Cape", "addressCountry": "ZA"}
    else:
        o["areaServed"] = {"@type": "City", "name": "Cape Town"}
    return o

def cat_path(l, c): return f"/{l}/{SLUG}/spravochnik/{c['slug']}/" if c else f"/{l}/{SLUG}/spravochnik/"

def pills(l, cur):
    items = [f'<a href="{B.href(cat_path(l, None))}"' + (' class="on"' if cur is None else "") + f'>{L[l]["in_hub"]}</a>']
    for c in D.CATS:
        items.append(f'<a href="{B.href(cat_path(l, c))}"' + (' class="on"' if c is cur else "") + f'>{c["ico"]} {B.E(c[l]["name"])}</a>')
    return '<div class="dir-cats">' + "".join(items) + "</div>"


def related_dir_html(c, l):
    """Other directory categories plus South Africa guides, 4–6 same-language links."""
    items = []
    others = [x for x in D.CATS if x is not c]
    for x in others:
        items.append(("dir", x[l]["name"], x[l]["desc"], cat_path(l, x)))
    guides = [a for a in B.ARTS if a["country"] == SLUG and a["type"] == "guide"]
    for a in guides:
        items.append(("guide", a[l]["title"], a[l].get("desc") or "", B.art_path(a, l)))
    # Prefer a mix: up to 3 other categories, fill with guides
    picked = [it for it in items if it[0] == "dir"][:3] + [it for it in items if it[0] == "guide"]
    picked = picked[:6]
    if len(picked) < 4:
        picked = items[:6]
    if not picked:
        return "", None
    cards = "".join(
        f'<div class="card"><h3><a href="{B.href(path)}">{B.E(name)}</a></h3><p>{B.E((desc or "")[:160])}</p></div>'
        for _kind, name, desc, path in picked)
    html = (f'<!-- related:start --><section class="related-pages" aria-labelledby="related-h">'
            f'<h2 id="related-h">{B.T[l]["related"]}</h2><div class="grid">{cards}</div>'
            f'</section><!-- related:end -->')
    ld = {"@type": "ItemList", "name": B.T[l]["related"],
          "itemListElement": [{"@type": "ListItem", "position": i, "name": name, "url": B.url(path)}
                              for i, (_k, name, _d, path) in enumerate(picked, 1)]}
    return html, ld

def build_cat(c, l):
    t, x, path = B.T[l], c[l], cat_path(l, c)
    ct = B.COUNTRIES[SLUG]
    crumbs = [(B.brand(l), f"/{l}/"), (ct[l], f"/{l}/{SLUG}/"), (L[l]["hub"], cat_path(l, None)), (x["name"], path)]
    groups = {}
    for e in c["entries"]: groups.setdefault(e["d"], []).append(e)
    html_g = ""
    for k in D.DIST:
        if k in groups:
            html_g += f'<h3>{B.E(D.DIST[k][0 if l=="ru" else 1])}</h3>' + "".join(ent_html(e, l) for e in groups[k])
    extra = ""
    if c.get("extra"):
        rows = "".join(f'<tr><td><strong>{B.E(e["t"])}</strong></td><td>{B.E(e["n"].split(" — ")[-1] if " — " in e["n"] else e["n"])}. {B.E(e[l])}</td></tr>' for e in c["extra"])
        extra = f'<h2>{L[l]["emerg"]}</h2><table class="dtab">{rows}</table>'
    secs = x["sections"]
    # split sections: intro text before first ## stays; put emergency table after first section block
    body_txt = B.render_body(secs)
    faq = x["faq"]
    faq_html = f'<h2>{t["faq"]}</h2><dl class="faq">' + "".join(f"<dt>{B.E(q)}</dt><dd>{B.E(a)}</dd>" for q, a in faq) + "</dl>"
    srcs = {}
    for e in c["entries"] + c.get("extra", []):
        if e["s"]: srcs[e["s"][1]] = e["s"][0]
    src_html = '<div class="src"><strong>' + t["sources"] + ':</strong><ul>' + "".join(f'<li><a href="{B.E(u)}" rel="nofollow noopener" target="_blank">{B.E(n)}</a></li>' for u, n in srcs.items()) + '</ul><small>' + t["sec_note"] + '</small></div>'
    ik = theme.DIR_IMG.get(c['slug']); figh = theme.fig(ik, l, B) if ik else ''
    rel_html, rel_ld = related_dir_html(c, l)
    body = f"""<div class="crumbs"><a href="{B.href(f'/{l}/')}">{t['home']}</a> › <a href="{B.href(f'/{l}/{SLUG}/')}">{B.E(ct[l])}</a> › <a href="{B.href(cat_path(l,None))}">{L[l]['hub']}</a></div>
<h1>{c['ico']} {B.E(x['title'])}</h1>{pills(l, c)}<p class="lead">{B.E(x['intro'])}</p>{figh}
<div class="ver">{L[l]['ver']} · {len(c['entries'])} {L[l]['count']}. {L[l]['note']}</div>
{extra}{html_g}{body_txt}{faq_html}{B.chat_block(SLUG, l)}{src_html}{rel_html}"""
    items = [{"@type": "ListItem", "position": i + 1, "item": ent_ld(c, e, l)} for i, e in enumerate(c["entries"])]
    ld = [B.org_ld(l), B.crumbs_ld(crumbs), B.faq_ld(faq),
          {"@type": "CollectionPage", "name": x["title"], "url": B.url(path), "inLanguage": l, "dateModified": MOD,
           "about": {"@type": "City", "name": "Cape Town"}, "isPartOf": {"@id": B.url(f"/{l}/#website")}, "publisher": {"@id": B.url("/#org")}},
          {"@type": "ItemList", "name": x["title"], "numberOfItems": len(items), "itemListElement": items}]
    if rel_ld:
        ld.append(rel_ld)
    B.write(path, B.page(l, path, x["title"], x["desc"], x["keywords"], body, ld, extra_head=f'<meta property="article:modified_time" content="{MOD}T09:00:00{B.TZ}">', img=ik))

def build_hub(l):
    t, h, path = B.T[l], D.HUB[l], cat_path(l, None)
    ct = B.COUNTRIES[SLUG]
    crumbs = [(B.brand(l), f"/{l}/"), (ct[l], f"/{l}/{SLUG}/"), (L[l]["hub"], path)]
    cards = "".join(f'<div class="card"><span class="pill dir">{"Справочник" if l=="ru" else "Directory"}</span> <span class="tag">{c["ico"]} {len(c["entries"])} {L[l]["count"]}</span><h3><a href="{B.href(cat_path(l,c))}">{B.E(c[l]["name"])}</a></h3><p>{B.E(c[l]["desc"])}</p></div>' for c in D.CATS)
    dist = "".join(f"<li>{B.E(v[0 if l=='ru' else 1])}</li>" for k, v in D.DIST.items() if k != "city")
    dist_h = ("<h2>Районы</h2><p>Адреса сгруппированы по районам:</p><ul>" if l == "ru" else "<h2>Areas</h2><p>Entries are grouped by area:</p><ul>") + dist + "</ul>"
    body = f"""<div class="crumbs"><a href="{B.href(f'/{l}/')}">{t['home']}</a> › <a href="{B.href(f'/{l}/{SLUG}/')}">{B.E(ct[l])}</a></div>
<h1>📖 {B.E(h['title'])}</h1><p class="lead">{B.E(h['intro'])}</p>{theme.fig(theme.DIR_IMG[None], l, B)}<div class="ver">{L[l]['ver']}. {L[l]['note']}</div>
<h2>{L[l]['cats']}</h2><div class="grid">{cards}</div>{dist_h}{B.chat_block(SLUG, l)}
<p><a href="{B.href(f'/{l}/{SLUG}/')}">{L[l]['all']} →</a></p>"""
    items = [{"@type": "ListItem", "position": i + 1, "name": c[l]["title"], "url": B.url(cat_path(l, c))} for i, c in enumerate(D.CATS)]
    ld = [B.org_ld(l), B.crumbs_ld(crumbs),
          {"@type": "CollectionPage", "name": h["title"], "url": B.url(path), "inLanguage": l, "dateModified": MOD,
           "about": {"@type": "City", "name": "Cape Town"}, "isPartOf": {"@id": B.url(f"/{l}/#website")}},
          {"@type": "ItemList", "name": h["title"], "numberOfItems": len(items), "itemListElement": items}]
    B.write(path, B.page(l, path, h["title"], h["desc"], h["keywords"], body, ld, extra_head=f'<meta property="article:modified_time" content="{MOD}T09:00:00{B.TZ}">', img=theme.DIR_IMG[None]))

def dir_block(l):
    h = D.HUB[l]
    return f'<section class="feature"><p class="tag">📖 {L[l]["hub"]}</p><h2><a href="{B.href(cat_path(l,None))}">{B.E(h["title"])}</a></h2><p>{B.E(h["desc"])}</p>{pills(l, None).replace(" on", "")}</section>'

def build_all(b):
    global B
    B = b
    paths = []
    for l in b.LANGS:
        build_hub(l); paths.append((cat_path(l, None), MOD))
        for c in D.CATS: build_cat(c, l); paths.append((cat_path(l, c), MOD))
    return paths
