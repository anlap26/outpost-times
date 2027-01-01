#!/usr/bin/env python3
"""Static site generator. Brand/domain/GA4 live in site.json; run: python3 build.py"""
import json, html, os, shutil, datetime, re
from urllib.parse import urlparse
import sys
from content import serbia, brazil, el_salvador, south_africa
from content import world, world_2027
from content import sa_guides_a, sa_guides_b, sa_guides_c, sa_guides_d
from content import kenya, egypt, morocco, tanzania, madagascar, guides_mg, cape_town, johannesburg, pretoria
from content import guides_za, guides_ke, guides_eg, guides_ma, guides_tz, guides_br_a, guides_br_b, guides_br_c
from content import travel_b1, travel_b2, travel_b4
from content import sa_guides_e, world_guides_2027, popular_links, sa_photos
GUIDE_MODS = [guides_za, guides_ke, guides_eg, guides_ma, guides_tz, guides_br_a, guides_br_b, guides_br_c, travel_b1, travel_b2, travel_b4]
GUIDE_MODS += [sa_guides_e, world_guides_2027]
from content import guides_dec10_a, guides_dec10_b  # search-demand guides, 10 Dec 2026
GUIDE_MODS += [guides_dec10_a, guides_dec10_b]
from content import guides_dec10_c, guides_dec10_d, guides_dec10_e, guides_dec10_f, guides_dec10_g  # search-demand guides, batch 2, 10 Dec 2026
GUIDE_MODS += [guides_dec10_c, guides_dec10_d, guides_dec10_e, guides_dec10_f, guides_dec10_g]
from content import guides_dec11_za, guides_dec11_br, guides_dec11_ar, links_dec11  # search-demand guides, 11 Dec 2026
GUIDE_MODS += [guides_dec11_za, guides_dec11_br, guides_dec11_ar]
from content import guides_dec12_ot, links_dec12  # search-demand guides, 12 Dec 2026 (Nedbank, Standard Bank, Serbia digital nomad)
GUIDE_MODS += [guides_dec12_ot]
from content import guides_dec17_ot  # practical guides, 17 Dec 2026 (El Salvador pharmacies and driving licence, NZ pharmacies)
GUIDE_MODS += [guides_dec17_ot]
from content import guides_easystaff_ot  # world guide, 27 Dec 2026 (getting paid by foreign clients without a company)
GUIDE_MODS += [guides_easystaff_ot]
from content import guides_sendnow_ot  # world guide, 27 Dec 2026 (expat money transfers)
GUIDE_MODS += [guides_sendnow_ot]
import importlib
# Country sections with grouped guide hubs, daily news, own sitemap and RSS.
# country slug -> (news module or None, [guide modules]); a guide module may define GROUPS.
SECTION_SPEC = {
    "brazil": (None, []),
    "georgia": ("georgia", ["guides_ge_a", "guides_ge_b", "guides_ge_c", "guides_ge_d"]),
    "armenia": ("armenia", ["guides_am_a", "guides_am_b", "guides_am_c", "guides_am_guest"]),
    "new-zealand": ("new_zealand", ["guides_nz_a", "guides_nz_b", "guides_nz_c", "guides_nz_d"]),
    "serbia": (None, ["guides_rs_a", "guides_rs_b", "guides_rs_c", "guides_rs_d"]),
    "el-salvador": (None, ["guides_sv_a", "guides_sv_b", "guides_sv_c"]),
    "argentina": ("argentina", []),
    "uruguay": ("uruguay", []),
    "paraguay": ("paraguay", []),
    "belize": ("belize", []),
    "cambodia": ("cambodia", []),
    "malaysia": ("malaysia", []),
    "laos": ("laos", []),
    "japan": (None, ["guides_jp_a", "guides_jp_b"]),
    "india": (None, ["guides_in_a", "guides_in_b"]),
}
SECTION_NEWS, SECTION_GROUPS = [], {"brazil": guides_br_c.BR_GROUPS}
for _c, (_news, _gm) in SECTION_SPEC.items():
    for _name in ([_news] if _news else []) + _gm:
        try:
            _mod = importlib.import_module("content." + _name)
        except ModuleNotFoundError as _e:
            if _e.name != "content." + _name: raise
            continue
        if _name == _news: SECTION_NEWS.append(_mod)
        else: GUIDE_MODS.append(_mod)
        if getattr(_mod, "GROUPS", None): SECTION_GROUPS[_c] = _mod.GROUPS
SECTIONS = list(SECTION_SPEC)
import directory, theme

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(os.path.dirname(ROOT), "docs")
CFG = json.load(open(os.path.join(ROOT, "site.json"), encoding="utf-8"))
BASE = CFG["base_url"].rstrip("/")
BPATH = urlparse(BASE).path.rstrip("/")  # "" on a custom domain
LANGS = ["ru", "en"]
COUNTRIES = {c["slug"]: c for c in CFG["countries"]}
SA_EXTRA = [sa_guides_a.W, sa_guides_b.R, sa_guides_c.K, sa_guides_c.DL, sa_guides_d.C]
ARTS = serbia.ARTICLES + brazil.ARTICLES + el_salvador.ARTICLES + south_africa.ARTICLES + SA_EXTRA + cape_town.ARTICLES + johannesburg.ARTICLES + pretoria.ARTICLES + kenya.ARTICLES + egypt.ARTICLES + morocco.ARTICLES + tanzania.ARTICLES + madagascar.ARTICLES + guides_mg.ARTICLES + world.ARTICLES + world_2027.ARTICLES + [a for m in SECTION_NEWS for a in m.ARTICLES] + [a for m in GUIDE_MODS for a in m.ARTICLES]
for _m in GUIDE_MODS + SECTION_NEWS + [serbia, brazil, el_salvador, madagascar, guides_mg]:  # brazil added 24 Dec: news images from 21 Dec were not applied
    theme.ART_IMG.update(getattr(_m, "IMG", {})); theme.ALT.update(getattr(_m, "ALT", {}))
ARTS.sort(key=lambda a: (a["date"], a["type"] == "news"), reverse=True)
popular_links.apply(ARTS)
links_dec11.apply(ARTS)
links_dec12.apply(ARTS)
sa_photos.apply(ARTS)
import img_retrofit; img_retrofit.apply(ARTS, theme.CREDITS)
import merges; merges.apply(ARTS)
import pillars, regions
PILLAR_HUBS = ["brazil", "south-africa", "kenya", "egypt", "morocco", "tanzania", "madagascar", "new-zealand", "argentina", "uruguay", "paraguay", "belize"]
theme.COUNTRY_IMG.update(travel_b4.COUNTRY_IMG)
pillars.TRAVEL_SLUGS.update(x["slug"] for m in (travel_b1, travel_b2) for x in m.ARTICLES)
SECTION_GROUPS["brazil"] = [(("С чего начать", "Getting started"), ["moving-to-brazil-step-by-step-plan", "living-in-brazil-pros-and-cons"])] + [
    (g, sl + (["rio-new-year-reveillon-2027-copacabana", "rio-carnival-2027-dates-sambadrome-tickets"] if g[1] == "Travel" else [])) for g, sl in SECTION_GROUPS["brazil"]]
NOW = datetime.datetime.now().strftime("%Y-%m-%d")
ROBOTS_INDEX = "index,follow,max-image-preview:large,max-snippet:-1"

def latest_date(articles, fallback=None):
    """Newest content date on a hub. Stable until an article is added or updated."""
    ds = [a["date"] for a in articles if a.get("date")]
    return max(ds) if ds else (fallback or NOW)
TZ = "+02:00"
E = html.escape

T = {
 "ru": {"home": "Главная", "news": "Новости", "guides": "Гайды", "about": "О редакции", "contacts": "Контакты",
        "privacy": "Политика конфиденциальности", "sources": "Источники", "faq": "Частые вопросы", "latest": "Последние новости",
        "allc": "Страны", "more": "Все материалы", "team": "Редакция", "read": "Читать", "published": "Опубликовано",
        "updated": "Обновлено", "other": "EN", "sec_note": "Материал подготовлен редакцией на основе указанных источников и пересказан своими словами.",
        "lang_name": "Русский", "locale": "ru_RU", "qa": "Вопросы и ответы", "chat_title": "Задай вопрос в чате", "chat_soon": "Чат скоро откроется", "chat_go": "Перейти в чат", "tg_box": "Telegram: новости и чат", "tg_channel": "Канал", "tg_chat": "Чат", "tg_subscribe": "Подписаться", "tg_cta": "Новости каждый день — в нашем Telegram. Подпишитесь.", "featured": "Главная тема", "related": "Читайте также"},
 "en": {"home": "Home", "news": "News", "guides": "Guides", "about": "About us", "contacts": "Contact",
        "privacy": "Privacy policy", "sources": "Sources", "faq": "FAQ", "latest": "Latest news",
        "allc": "Countries", "more": "All stories", "team": "Editorial Team", "read": "Read", "published": "Published",
        "updated": "Updated", "other": "RU", "sec_note": "Written by our editorial team in its own words, based on the sources listed.",
        "lang_name": "English", "locale": "en_US", "qa": "Q&A", "chat_title": "Ask in the chat", "chat_soon": "Chat coming soon", "chat_go": "Open the chat", "tg_box": "Telegram: news and chat", "tg_channel": "Channel", "tg_chat": "Chat", "tg_subscribe": "Subscribe", "tg_cta": "News every day — in our Telegram. Subscribe.", "featured": "Featured", "related": "Related guides"},
}

def url(path):  # absolute
    return BASE + path
def href(path):  # site-relative incl. base path
    return BPATH + path
def brand(l): return CFG["brand"][l]

# Current and future African country slugs (the Africa Telegram is shared).
AFRICAN_SLUGS = {
    "south-africa", "africa", "kenya", "egypt", "morocco", "tanzania", "nigeria",
    "ghana", "ethiopia", "uganda", "rwanda", "namibia", "botswana", "zimbabwe",
    "mozambique", "mauritius", "seychelles", "tunisia", "algeria", "senegal",
    "ivory-coast", "cote-divoire", "cote-d-ivoire", "zambia", "angola", "cameroon",
    "madagascar", "malawi", "sudan", "south-sudan", "zanzibar", "tanzania-zanzibar",
    "cape-verde", "cabo-verde", "drc", "congo", "democratic-republic-of-the-congo",
    "libya", "liberia", "sierra-leone", "benin", "togo", "mali", "niger",
    "burkina-faso", "guinea", "gabon", "chad", "somalia", "eritrea", "djibouti",
    "gambia", "mauritania", "eswatini", "swaziland", "lesotho", "burundi",
    "central-african-republic", "equatorial-guinea", "guinea-bissau", "sao-tome",
    "comoros",
}

def is_african(slug):
    if not slug:
        return False
    if slug in AFRICAN_SLUGS:
        return True
    c = COUNTRIES.get(slug) or {}
    return c.get("theme") == "warm-africa" or c.get("region") == "africa"

def path_section(path):
    m = re.match(r"/(?:ru|en)/([a-z-]+)/", path or "")
    return m.group(1) if m else ""

def chat_cfg(slug):
    """Return telegram config for a section. African pages inherit the shared Africa entry."""
    chats = CFG.get("telegram_chats") or {}
    chat = dict(chats.get(slug) or {})
    if is_african(slug):
        base = chats.get("africa") or chats.get("south-africa") or {}
        for k, v in base.items():
            if not chat.get(k):
                chat[k] = v
    return chat

def chat_ready(chat):
    return bool((chat.get("url") or "").strip() or (chat.get("channel_url") or "").strip())

TG_ICON = (
    '<svg class="tg-ico" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" width="28" height="28" aria-hidden="true" focusable="false">'
    '<circle cx="12" cy="12" r="12" fill="#229ED9"/>'
    '<path fill="#fff" d="M5.4 11.7 16.9 7.3c.55-.2 1.05.13.86.96l-1.96 9.23c-.14.66-.54.82-1.1.51l-3.05-2.25-1.47 1.42c-.16.16-.3.3-.61.3l.22-3.12 5.67-5.12c.25-.22-.05-.34-.38-.13L7.7 13.15l-3.05-.95c-.66-.2-.67-.66.75-.5z"/>'
    '</svg>'
)

def tg_btns(chat, l, kind="btn"):
    t = T[l]
    channel = (chat.get("channel_url") or "").strip()
    url_tg = (chat.get("url") or "").strip()
    buttons = []
    def link(href, label, extra=""):
        cls = f' class="{kind}{extra}"' if kind else ""
        return f'<a{cls} href="{E(href)}" rel="noopener" target="_blank">{label}</a>'
    if channel:
        buttons.append(link(channel, t["tg_channel"]))
    if url_tg:
        buttons.append(link(url_tg, t["tg_chat"], " btn-chat" if kind == "btn" else ""))
    return buttons

def chat_block(slug, l):
    """Prominent subscribe box after the article, before Related. Skip if this country has no Telegram channel."""
    t = T[l]
    chat = chat_cfg(slug)
    if not chat_ready(chat):
        return ""
    promo = (chat.get("promo_"+l) or chat.get("promo_ru") or "").strip() or t["tg_cta"]
    channel = (chat.get("channel_url") or "").strip()
    url_tg = (chat.get("url") or "").strip()
    buttons = []
    if channel:
        buttons.append(f'<a class="btn" href="{E(channel)}" rel="noopener" target="_blank">{t["tg_subscribe"]}</a>')
    if url_tg:
        buttons.append(f'<a class="btn btn-chat" href="{E(url_tg)}" rel="noopener" target="_blank">{t["tg_chat"]}</a>')
    if not buttons:
        return ""
    btns = "<div class=\"btns\">" + "".join(buttons) + "</div>"
    return (f'<aside class="chatbox chatbox-tg" aria-label="Telegram">'
            f'{TG_ICON}<div class="tg-copy"><p>{E(promo)}</p>{btns}</div></aside>')

def tg_nav(l, path):
    """Compact channel + chat links in the header and footer of sections with a Telegram channel."""
    slug = path_section(path)
    t = T[l]
    chat = chat_cfg(slug)
    if not chat_ready(chat):
        return ""
    return '<span class="tg-links">' + "".join(tg_btns(chat, l, kind="")) + "</span>"

def tg_strip(l, path):
    """Visible subscribe strip under the header on pages with a configured Telegram channel."""
    slug = path_section(path)
    chat = chat_cfg(slug)
    if not chat_ready(chat):
        return ""
    promo = (chat.get("promo_"+l) or chat.get("promo_ru") or "").strip()
    if not promo:
        return ""
    btns = "<div class=\"tg-strip-btns\">" + "".join(tg_btns(chat, l, kind="btn")) + "</div>"
    return (f'<aside class="tg-strip" aria-label="Telegram">'
            f'<div class="w">{TG_ICON}<p>{E(promo)}</p>{btns}</div></aside>')

def art_path(a, l): return f"/{l}/{a['country']}/{a['slug']}/"

def write(path, content):
    fp = os.path.join(OUT, path.lstrip("/"))
    if path.endswith("/"): fp = os.path.join(fp, "index.html")
    os.makedirs(os.path.dirname(fp), exist_ok=True)
    open(fp, "w", encoding="utf-8").write(content)

def org_ld(l):
    org = {"@type": "NewsMediaOrganization", "@id": url("/#org"), "name": brand(l), "url": url(f"/{l}/"),
            "logo": {"@type": "ImageObject", "url": url("/assets/logo.png"), "width": 512, "height": 512},
            "publishingPrinciples": url(f"/{l}/about/"), "ethicsPolicy": url(f"/{l}/about/"),
            "actionableFeedbackPolicy": url(f"/{l}/contacts/"), "inLanguage": l,
            "sameAs": ["https://t.me/outposttimes_africa"],
            "description": CFG["tagline"][l]}
    email = (CFG.get("contact_email") or "").strip()
    if email:
        org["email"] = email
        org["contactPoint"] = {"@type": "ContactPoint", "contactType": "editorial", "email": email, "url": url(f"/{l}/contacts/")}
    return org

def crumbs_ld(items):
    return {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": url(p)} for i, (n, p) in enumerate(items)]}

def faq_ld(faq):
    return {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q,
            "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}

CSS = """:root{--c:#0b5cad;--t:#1b1f24;--m:#5b6470;--b:#e6e8eb;--bg:#fff}*{box-sizing:border-box}body{margin:0;font:17px/1.6 -apple-system,Segoe UI,Roboto,Arial,sans-serif;color:var(--t);background:var(--bg)}a{color:var(--c);text-decoration:none}a:hover{text-decoration:underline}.w{max-width:960px;margin:0 auto;padding:0 16px}header{border-bottom:1px solid var(--b);background:#fafbfc}header .w{display:flex;flex-wrap:wrap;align-items:center;gap:8px 18px;padding-top:10px;padding-bottom:10px}.logo{display:inline-flex;align-items:center;gap:10px;font-weight:800;font-size:22px;color:var(--t);text-decoration:none}.logo img{width:44px;height:44px;display:block;flex:none;border-radius:50%}.logo:hover{text-decoration:none}.logo span{color:var(--c)}nav{display:flex;flex-wrap:wrap;gap:4px 14px;font-size:15px}.lang{margin-left:auto;font-size:14px;border:1px solid var(--b);padding:2px 10px;border-radius:14px}main{padding:18px 0 40px}h1{font-size:30px;line-height:1.25;margin:10px 0 12px}h2{font-size:22px;margin:28px 0 8px}.crumbs{font-size:13px;color:var(--m)}.crumbs a{color:var(--m)}.meta{color:var(--m);font-size:14px;margin-bottom:16px}.lead{font-size:19px;color:#333}.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(270px,1fr));gap:16px}.card{border:1px solid var(--b);border-radius:10px;padding:14px 16px;background:#fff}.card h3{font-size:18px;line-height:1.3;margin:6px 0}.card p{margin:4px 0;color:var(--m);font-size:15px}.tag{display:inline-block;font-size:12px;text-transform:uppercase;letter-spacing:.04em;color:var(--c);font-weight:700}.tag.g{color:#2b8a3e}.ctry{display:flex;flex-wrap:wrap;gap:10px;margin:8px 0 20px}.ctry a{border:1px solid var(--b);border-radius:20px;padding:6px 14px;font-weight:600}.src{background:#f6f8fa;border-left:3px solid var(--c);padding:10px 14px;font-size:15px;margin-top:26px}.faq dt{font-weight:700;margin-top:12px}.faq dd{margin:4px 0 0}article ul{padding-left:22px}footer{border-top:1px solid var(--b);color:var(--m);font-size:14px;padding:18px 0 30px;background:#fafbfc}footer a{color:var(--m);margin-right:14px}.tag.q{color:#8a4b12}.feature{background:#f3f7fc;border:1px solid var(--b);border-radius:12px;padding:18px 18px 8px;margin:8px 0 28px}.feature .grid{margin-top:12px;margin-bottom:8px}.chatbox{border:1px solid var(--b);border-radius:12px;padding:14px 16px;margin:28px 0 8px;background:#f7fbff}.chatbox h2{margin:0 0 8px;font-size:18px}.chatbox p{margin:0;color:var(--m)}.chatbox a.btn{display:inline-block;margin-top:8px;background:var(--c);color:#fff;padding:8px 14px;border-radius:8px;text-decoration:none}@media(max-width:600px){h1{font-size:25px}body{font-size:16px}}.related-pages{margin:28px 0 8px}.tbl{overflow-x:auto;margin:12px 0}.tbl table{border-collapse:collapse;width:100%;font-size:15px}.tbl th,.tbl td{border:1px solid var(--b);padding:6px 10px;text-align:left;vertical-align:top}.tbl th{background:#f3f7fc}.special{background:#0a1628;color:#f5e8c8;border-radius:12px;padding:16px;margin:8px 0 26px;display:flex;gap:18px;flex-wrap:wrap;align-items:center}.special img{width:190px;height:auto;border-radius:8px;display:block}.special h2{margin:4px 0 8px;color:#f5e8c8}.special p{margin:0 0 10px;color:#d8dde6}.special .tag{color:#d6a03c}.special a.cta{background:#d6a03c;color:#0a1628!important}.special .st{flex:1;min-width:230px}.cover{margin:0 0 18px;text-align:center}.cover img{max-width:min(520px,100%);height:auto;border-radius:12px}"""

CSS += directory.DIRCSS + theme.CSS
CSS += (".tg-links{display:inline-flex;flex-wrap:wrap;gap:6px;align-items:center;font-size:13px;font-weight:700}.tg-links a{border:1px solid var(--b);padding:2px 10px;border-radius:14px;white-space:nowrap;color:var(--t);text-decoration:none}.tg-links a:hover{text-decoration:none;background:#fff}header .tg-links{margin-left:4px}footer .tg-links{display:flex;margin:0 0 10px}body.theme-warm-africa .tg-links a{border-color:#eadcc6;background:#FFF3E0;color:#8a4b12}body.theme-warm-africa .tg-links a:hover{background:#ffe4c4}.chatbox .btns{display:flex;flex-wrap:wrap;gap:8px}.chatbox a.btn{margin-top:4px}")
CSS += (".tg-strip{background:#FFF3E0;border-bottom:1px solid #eadcc6;color:#4a2c17}.tg-strip .w{display:flex;flex-wrap:wrap;align-items:center;gap:10px 16px;padding-top:10px;padding-bottom:10px}.tg-strip .tg-ico{flex:none;width:32px;height:32px;display:block}.tg-strip p{margin:0;flex:1 1 220px;font-size:15px;line-height:1.45}.tg-strip-btns{display:flex;flex-wrap:wrap;gap:8px}.tg-strip a.btn{display:inline-block;background:#C8702A;color:#fff;padding:8px 14px;border-radius:8px;text-decoration:none;font-weight:700;font-size:14px;white-space:nowrap}.tg-strip a.btn:hover{text-decoration:none;filter:brightness(1.07)}.tg-strip a.btn-chat{background:#2e2218}@media(max-width:600px){.tg-strip .w{align-items:flex-start}.tg-strip p{font-size:14px;flex:1 1 160px}.tg-strip-btns{width:100%}.tg-strip a.btn{flex:1;text-align:center}}.chatbox.chatbox-tg{display:flex;flex-wrap:wrap;align-items:flex-start;gap:10px 14px;margin:22px 0 10px}.chatbox.chatbox-tg .tg-ico{flex:none;width:28px;height:28px;margin-top:2px}.chatbox.chatbox-tg .tg-copy{flex:1 1 220px}.chatbox.chatbox-tg p{margin:0 0 8px;color:#4a2c17}.chatbox.chatbox-tg{background:#FFF3E0;border:1px solid #eadcc6;border-top:4px solid #C8702A;padding:18px 18px 16px;margin:28px 0 16px}.chatbox.chatbox-tg p{font-size:17px;line-height:1.45;font-weight:700;margin:0 0 12px}.chatbox.chatbox-tg a.btn{padding:12px 20px;font-size:16px;font-weight:800;background:#C8702A;border-radius:8px}.chatbox.chatbox-tg a.btn:hover{text-decoration:none;filter:brightness(1.07)}.chatbox.chatbox-tg a.btn-chat{background:#2e2218}@media(max-width:600px){.chatbox.chatbox-tg .btns{width:100%}.chatbox.chatbox-tg a.btn{flex:1;text-align:center}}")

CONSENT_KEY = "outposttimes-consent"
CONSENT_TEXT = {
    "ru": ("Cookie выключены, пока вы не согласитесь. До этого Google может анонимно считать визиты без cookie.", "Принять", "Отклонить", "Политика конфиденциальности", "Настройки cookie", "Cookie"),
    "en": ("Cookies stay off until you accept. Before that, Google may count visits anonymously, without cookies.", "Accept", "Reject", "Privacy policy", "Cookie settings", "Cookies"),
}

def ga_snippet():
    """Consent Mode v2 (advanced): defaults denied, then gtag.js loads at once so GA gets cookieless pings;
    Accept in the banner updates consent to granted."""
    g = CFG.get("ga4_id")
    if not g: return "<!-- GA4: set ga4_id in site.json -->"
    boot = ('<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments)}'
            "gtag('consent','default',{ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied',analytics_storage:'denied',wait_for_update:500});"
            "gtag('set','ads_data_redaction',true);gtag('set','url_passthrough',false);"
            f"try{{if(localStorage.getItem('{CONSENT_KEY}')==='accepted'){{gtag('consent','update',{{ad_storage:'granted',ad_user_data:'granted',ad_personalization:'granted',analytics_storage:'granted'}});}}}}catch(e){{}}</script>")
    return (boot + f'<script async src="https://www.googletagmanager.com/gtag/js?id={g}"></script>'
            f'<script>gtag("js",new Date());gtag("config","{g}");</script>')

def consent_banner(l):
    """Small bottom strip with Accept and Reject. The choice is kept in localStorage and updates Consent Mode."""
    langs = ("ru", "en") if l == "both" else (l,)
    txt = " ".join(CONSENT_TEXT[x][0] for x in langs) if l != "both" else CONSENT_TEXT["ru"][0] + " / " + CONSENT_TEXT["en"][0]
    c = CONSENT_TEXT["ru" if l == "ru" else "en"] if l != "both" else CONSENT_TEXT["en"]
    pol = href(f"/{'en' if l == 'both' else l}/privacy/")
    acc = c[1] if l != "both" else "Принять / Accept"
    rej = c[2] if l != "both" else "Отклонить / Reject"
    if l == "both":
        txt = "Cookies stay off until you accept. Cookie выключены, пока вы не согласитесь."
    return (f'<div id="cookie-banner" class="cookiebar" hidden role="region" aria-label="{E(c[5])}"><p>{E(txt)} <a href="{pol}">{E(c[3])}</a></p>'
            f'<div class="cookiebar-actions"><button type="button" data-consent="rejected">{E(rej)}</button>'
            f'<button type="button" data-consent="accepted">{E(acc)}</button></div></div>'
            '<script>(function(){var K="' + CONSENT_KEY + '",b=document.getElementById("cookie-banner");if(!b||typeof gtag!=="function")return;'
            'function pad(){document.body.style.paddingBottom=b.hidden?"":b.offsetHeight+"px"}'
            'function show(f){b.hidden=false;pad();if(f){var x=b.querySelector("[data-consent]");if(x)x.focus()}}'
            'function apply(v){var s=v==="accepted"?"granted":"denied";gtag("consent","update",{ad_storage:s,ad_user_data:s,ad_personalization:s,analytics_storage:s});'
            'try{localStorage.setItem(K,v)}catch(e){}b.hidden=true;pad()}'
            'var sv="";try{sv=localStorage.getItem(K)||""}catch(e){}if(sv!=="accepted"&&sv!=="rejected")show(false);'
            'window.addEventListener("resize",pad);'
            'b.addEventListener("click",function(e){var t=e.target.closest("[data-consent]");if(t)apply(t.getAttribute("data-consent"))});'
            'document.querySelectorAll("[data-cookie-settings]").forEach(function(a){a.addEventListener("click",function(e){e.preventDefault();show(true)})});'
            '})();</script>')

CONSENT_CSS = (".cookiebar{position:fixed;z-index:50;left:0;right:0;bottom:0;background:#1b1f24;color:#fff;padding:6px 14px;font-size:12.5px;line-height:1.35;"
               "display:flex;flex-wrap:wrap;align-items:center;justify-content:center;gap:6px 12px;box-shadow:0 -2px 8px rgba(0,0,0,.25)}"
               ".cookiebar[hidden]{display:none}.cookiebar p{margin:0}.cookiebar a{color:#fff;text-decoration:underline}"
               ".cookiebar-actions{display:flex;gap:6px}.cookiebar button{font:inherit;font-weight:700;padding:3px 12px;border-radius:4px;cursor:pointer;border:1px solid #fff;background:transparent;color:#fff}"
               '.cookiebar button[data-consent="accepted"]{background:#fff;color:#1b1f24}'
               "@media print{.cookiebar{display:none}}")

def adsense_snippet():
    c = (CFG.get("adsense_client") or "").strip()
    if not c.startswith("ca-pub-"):
        return ""
    return f'<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client={c}" crossorigin="anonymous"></script>'

def verif_meta():
    tags = []
    v = CFG.get("google_site_verification")
    if v:
        tags.append(f'<meta name="google-site-verification" content="{v}">')
    y = CFG.get("yandex_verification")
    if y:
        tags.append(f'<meta name="yandex-verification" content="{y}">')
    b = CFG.get("bing_verification")
    if b:
        tags.append(f'<meta name="msvalidate.01" content="{b}">')
    pin = CFG.get("pinterest_verification")
    if pin:
        tags.append(f'<meta name="p:domain_verify" content="{pin}">')
    return "".join(tags)

def art_image(a):
    ik = theme.ART_IMG.get(a.get("slug", ""))
    return url(f"/assets/img/{ik}-og.jpg") if ik else url("/assets/og.png")

def logo_html(l):
    b = brand(l); h, _, rest = b.rpartition(' ')
    word = f'{E(h)} <span>{E(rest)}</span>' if h else E(b)
    return f'<img src="{href("/assets/logo.png")}" width="44" height="44" alt="">{word}'

def icon_links():
    return (
        f'<link rel="icon" href="{href("/assets/favicon.ico")}" sizes="any">'
        f'<link rel="icon" type="image/png" sizes="32x32" href="{href("/assets/favicon-32.png")}">'
        f'<link rel="icon" type="image/png" sizes="16x16" href="{href("/assets/favicon-16.png")}">'
        f'<link rel="apple-touch-icon" href="{href("/assets/apple-touch-icon.png")}">'
        f'<link rel="manifest" href="{href("/assets/site.webmanifest")}">'
        '<meta name="theme-color" content="#C35646">'
    )

def page(l, path, title, desc, keywords, body, ld, alt_path=None, og_type="website", noindex=False, extra_head="", img=None):
    # Search-title overrides (site-src/seo_titles.py): <title>, meta description, og/twitter title+description
    # and this page's JSON-LD headline / breadcrumb name. Visible H1, cards and RSS keep the content title.
    try:
        import seo_titles
        _ov = seo_titles.OVERRIDES.get(path if path.endswith("/") else path + "/")
    except ImportError:
        _ov = None
    seo_title = (_ov or {}).get("title") or title
    desc = (_ov or {}).get("desc") or desc
    if _ov and _ov.get("title") and seo_title != title and isinstance(ld, list):
        # JSON-LD of this page: Article/NewsArticle/CollectionPage headline|name and the
        # breadcrumb entry that points to this page follow the search title.
        import copy as _copy
        ld = _copy.deepcopy(ld)
        _self = url(path)
        for _n in ld:
            if not isinstance(_n, dict):
                continue
            _t = _n.get("@type")
            if _t in ("Article", "NewsArticle", "BlogPosting") and _n.get("headline") == title[:110]:
                _n["headline"] = seo_title[:110]
            if _t in ("CollectionPage", "WebPage") and _n.get("name") == title:
                _n["name"] = seo_title
            if _t == "BreadcrumbList":
                for _it in _n.get("itemListElement", []):
                    if _it.get("item") == _self and _it.get("name") == title:
                        _it["name"] = seo_title
    email = (CFG.get("contact_email") or "").strip()
    foot_mail = f'<a href="mailto:{E(email)}">{E(email)}</a>' if email else ""
    alt_l = "en" if l == "ru" else "ru"
    alt_path = alt_path or path.replace(f"/{l}/", f"/{alt_l}/", 1)
    t = T[l]
    nav = " ".join(f'<a href="{href(f"/{l}/{c}/")}">{E(COUNTRIES[c][l])}</a>' for c in COUNTRIES)
    nav += f' <a href="{href(f"/{l}/about/")}">{t["about"]}</a>'
    graph = {"@context": "https://schema.org", "@graph": ld}
    ogimg = url(f'/assets/img/{img}-og.jpg') if img else url('/assets/og.png')
    slug = path_section(path)
    th = (COUNTRIES.get(slug) or {}).get('theme')
    if not th and is_african(slug):
        th = 'warm-africa'
    bodycls = f'theme-{th}' if th else 'theme-base'
    full_title = seo_title if seo_title == brand(l) else f"{seo_title} | {brand(l)}"
    alt_locale = T[alt_l]["locale"]
    return f"""<!doctype html><html lang="{l}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(full_title)}</title><meta name="description" content="{E(desc)}"><meta name="keywords" content="{E(keywords)}">{verif_meta()}
{'<meta name="robots" content="noindex,follow">' if noindex else f'<meta name="robots" content="{ROBOTS_INDEX}">'}
<link rel="canonical" href="{url(path)}"><link rel="alternate" hreflang="{l}" href="{url(path)}"><link rel="alternate" hreflang="{alt_l}" href="{url(alt_path)}"><link rel="alternate" hreflang="x-default" href="{url(path if l=='en' else alt_path)}">
<link rel="alternate" type="application/rss+xml" title="{E(brand(l))}" href="{url(f'/{l}/rss.xml')}">
<link rel="alternate" type="application/rss+xml" title="{E(brand(l))} news" href="{url(f'/{l}/news.xml')}">
<meta property="og:type" content="{og_type}"><meta property="og:title" content="{E(seo_title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:url" content="{url(path)}"><meta property="og:site_name" content="{E(brand(l))}"><meta property="og:locale" content="{t['locale']}"><meta property="og:locale:alternate" content="{alt_locale}"><meta property="og:image" content="{ogimg}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="{E(title)}"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{E(seo_title)}"><meta name="twitter:description" content="{E(desc)}"><meta name="twitter:image" content="{ogimg}"><meta name="twitter:image:alt" content="{E(title)}">
{icon_links()}<style>{CSS}{CONSENT_CSS}</style>{extra_head}
<script type="application/ld+json">{json.dumps(graph, ensure_ascii=False)}</script>{ga_snippet()}{adsense_snippet()}</head>
<body class="{bodycls}"><header><div class="w"><a class="logo" href="{href(f'/{l}/')}">{logo_html(l)}</a><nav>{nav}</nav>{tg_nav(l, path)}<a class="lang" href="{href(alt_path)}" hreflang="{alt_l}">{t['other']}</a></div></header>
{tg_strip(l, path)}<main class="w">{body}</main>
<footer><div class="w">{tg_nav(l, path)}<a href="{href(f'/{l}/about/')}">{t['about']}</a><a href="{href(f'/{l}/contacts/')}">{t['contacts']}</a>{foot_mail}<a href="{href(f'/{l}/editorial-policy/')}">{STATIC['editorial-policy'][l][0]}</a><a href="{href(f'/{l}/privacy/')}">{t['privacy']}</a><a href="{href(f'/{l}/cookies/')}">{STATIC['cookies'][l][0]}</a><a href="{href(f'/{l}/terms/')}">{STATIC['terms'][l][0]}</a><a href="{href(f'/{l}/advertising/')}">{STATIC['advertising'][l][0]}</a><a href="{href(f'/{l}/rss.xml')}">RSS</a><a href="{href(f'/{l}/cookies/')}" data-cookie-settings>{CONSENT_TEXT[l][4]}</a><p>© 2026 {E(brand(l))}. {E(CFG['tagline'][l])}</p></div></footer>{consent_banner(l)}</body></html>"""

def fmt_date(d, l):
    dt = datetime.date.fromisoformat(d)
    if l == "ru":
        m = ["января","февраля","марта","апреля","мая","июня","июля","августа","сентября","октября","ноября","декабря"][dt.month-1]
        return f"{dt.day} {m} {dt.year}"
    return dt.strftime("%-d %B %Y")

def card(a, l):
    d = a[l]; c = COUNTRIES[a["country"]]
    kind = a["type"]
    label = T[l]["qa"] if kind=="qa" else T[l]["guides" if kind=="guide" else "news"]
    extra = " q" if kind=="qa" else (" g" if kind=="guide" else "")
    tag = f'<span class="pill {kind}">{label}</span> <span class="tag">{c["flag"]} {E(c[l])}</span>'
    ik = theme.ART_IMG.get(a["slug"]) or theme.COUNTRY_IMG.get(a["country"])
    th_html = theme.thumb(ik, l, sys.modules[__name__], href(art_path(a, l))) if ik else ""
    return f'<div class="card">{th_html}{tag}<h3><a href="{href(art_path(a,l))}">{E(d["title"])}</a></h3><p>{E(d["desc"])}</p><p><small>{fmt_date(a["date"], l)}</small></p></div>'

_LINK_RE = re.compile(r"\[([^\]]+)\]\(((?:follow:|sponsored:)?)(https?://[^)\s]+)\)")

_INT_RE = re.compile(r"\[([^\]]+)\]\((/[^)\s]+)\)")

def inline(text):
    """Escape text; turn [label](https://url) into an external link (nofollow by default).
    Prefixes: [label](follow:https://url) -> plain editorial link, no rel attribute (dofollow);
    [label](sponsored:https://url) -> rel="sponsored noopener" (paid/partner links)."""
    t = E(text)
    def rep(m):
        label, kind, href = m.group(1), m.group(2), m.group(3)
        # Armenia Sacra is a paid partner (Kelli, 17 Dec 2026): every link is sponsored.
        if "armenia-sacra.com" in href:
            kind = "sponsored:"
        if kind == "follow:":
            return f'<a href="{href}">{label}</a>'
        if kind == "sponsored:":
            if href.startswith("https://sendnow.money/app/login?ref="):
                return f'<a href="{href}" rel="sponsored noopener noreferrer" target="_blank">{label}</a>'
            # EasyStaff partner link (27 Dec 2026) also carries noreferrer.
            extra = " noreferrer" if href.startswith("https://easystaff.io/?ref=") else ""
            return f'<a href="{href}" rel="sponsored noopener{extra}" target="_blank">{label}</a>'
        return f'<a href="{href}" rel="nofollow noopener" target="_blank">{label}</a>'
    t = _LINK_RE.sub(rep, t)
    # internal links: [label](/ru/country/slug/) -> plain same-site link (no nofollow, same tab)
    return _INT_RE.sub(lambda m: '<a href="%s">%s</a>' % (href(m.group(2)), m.group(1)), t)

CUR_LANG = ['ru']

def render_body(paras):
    out, inlist, intable = [], False, False
    for p in paras:
        if p.startswith("|"):
            cells = [c.strip() for c in p.strip().strip("|").split("|")]
            if set("".join(cells)) <= set("-: "):
                continue
            if inlist: out.append("</ul>"); inlist = False
            if not intable:
                out.append('<div class="tbl"><table><thead><tr>' + "".join(f"<th>{inline(c)}</th>" for c in cells) + "</tr></thead><tbody>")
                intable = True
            else:
                out.append("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in cells) + "</tr>")
            continue
        if intable: out.append("</tbody></table></div>"); intable = False
        if p.startswith("- "):
            if not inlist: out.append("<ul>"); inlist = True
            out.append(f"<li>{inline(p[2:])}</li>"); continue
        if inlist: out.append("</ul>"); inlist = False
        if p.startswith("!btn:"):  # partner booking button: "!btn:Label|https://url" (sponsored link)
            label, _, href = p[5:].partition("|")
            out.append(f'<p class="partner-btn" style="margin:14px 0"><a class="btn" style="display:inline-block;flex:none;background:var(--c);color:#fff;padding:9px 16px;border-radius:8px;font-weight:700;font-size:16px;text-decoration:none" href="{E(href.strip())}" rel="sponsored noopener" target="_blank">{E(label.strip())}</a></p>')
            continue
        if p.startswith("!img:"):  # in-body photo: "!img:key" (licensed, credited, lazy-loaded)
            k = p[5:].strip()
            if k in theme.ALT and k in theme.CREDITS:
                out.append(theme.fig(k, CUR_LANG[0], sys.modules[__name__], hero=False))
            continue
        if p.startswith("## "): out.append(f"<h2>{E(p[3:])}</h2>")
        else: out.append(f"<p>{inline(p)}</p>")
    if inlist: out.append("</ul>")
    if intable: out.append("</tbody></table></div>")
    return "\n".join(out)

def wordcount(a, l): return len(re.findall(r"\w+", " ".join(a[l]["body"])))


_REL_STOP = {
    "the","a","an","and","or","of","to","in","on","for","with","from","by","at","is","are",
    "was","were","be","this","that","it","as","how","what","why","when","where","who",
    "news","guide","guides","для","или","как","что","это","и","в","на","по","с","от","из",
    "south","africa","юар","африка","cape","town","кейптаун","кейптауне",
}

def _rel_tokens(*parts):
    text = " ".join(str(x) for x in parts if x)
    text = re.sub(r"[-_/]+", " ", text.lower())
    return {w.casefold() for w in re.findall(r"[a-zа-яёά-ω]{3,}", text, re.I) if w.casefold() not in _REL_STOP}

def related_score(cur, other, l):
    score = 0
    if other["country"] == cur["country"]:
        score += 80
    if cur["type"] == other["type"] == "guide":
        score += 60
    if cur["type"] == other["type"] == "news":
        score += 40
    if cur["type"] == "qa" and other["type"] == "guide":
        score += 50
    ct, ot = cur[l], other[l]
    score += 8 * len(_rel_tokens(cur["slug"], ct["title"], ct.get("desc",""), " ".join(ct.get("keywords") or []))
                     & _rel_tokens(other["slug"], ot["title"], ot.get("desc",""), " ".join(ot.get("keywords") or [])))
    return score

def pick_related(a, l, n=6):
    cands = [x for x in ARTS if x is not a]
    if a.get('related'):
        by = {x['slug']: x for x in ARTS}
        return _with_country_guides(a, [by[s] for s in a['related'] if s in by], l, n)
    scored = sorted(cands, key=lambda x: (related_score(a, x, l), x["date"]), reverse=True)
    picked = []
    if a["type"] in ("guide", "qa"):
        for x in scored:
            if x["type"] in ("guide", "qa"):
                picked.append(x)
            if len(picked) >= n:
                break
        for x in scored:
            if len(picked) >= n:
                break
            if x not in picked:
                picked.append(x)
    else:
        news, guides = [], []
        for x in scored:
            if x["type"] == "guide":
                if len(guides) < 3 and (x["country"] == a["country"] or a["country"] == "world"):
                    guides.append(x)
            elif x["type"] == "news" and len(news) < 3:
                news.append(x)
            if len(news) >= 3 and len(guides) >= 3:
                break
        picked = news + guides
        for x in scored:
            if len(picked) >= 4:
                break
            if x not in picked:
                picked.append(x)
    return _with_country_guides(a, picked, l, n)

def _with_country_guides(a, picked, l, n):
    """Country news should also link to that country's evergreen guides."""
    if a.get("type") != "news":
        return picked[:n]
    have = {x["slug"] for x in picked}
    need = 2 - sum(1 for x in picked if x.get("type") == "guide")
    if need <= 0:
        return picked[:n]
    pool = [x for x in ARTS if x.get("type") == "guide" and x.get("country") == a.get("country") and x["slug"] not in have]
    pool.sort(key=lambda x: (related_score(a, x, l), x["date"]), reverse=True)
    add = pool[:need]
    if not add:
        return picked[:n]
    trimmed = list(picked)
    while len(trimmed) + len(add) > n:
        drop = next((i for i in range(len(trimmed) - 1, -1, -1) if trimmed[i].get("type") != "guide"), None)
        if drop is None:
            break
        trimmed.pop(drop)
    return (trimmed + add)[:n]

def related_html(a, l):
    items = pick_related(a, l)
    if not items:
        return "", None
    t = T[l]
    cards = "".join(card(x, l) for x in items)
    html = (f'<!-- related:start --><section class="related-pages" aria-labelledby="related-h">'
            f'<h2 id="related-h">{t["related"]}</h2><div class="grid">{cards}</div>'
            f'</section><!-- related:end -->')
    ld = {"@type": "ItemList", "name": t["related"],
          "itemListElement": [{"@type": "ListItem", "position": i, "name": x[l]["title"],
                               "url": url(art_path(x, l))} for i, x in enumerate(items, 1)]}
    return html, ld

def special_cover(l, title):
    alt = ("Обложка спецвыпуска Outpost Times «Мир в 2027»" if l == "ru" else "Cover of the Outpost Times special issue The World in 2027")
    return (f'<figure class="cover"><img src="{href("/assets/img/world-2027-900.webp")}" srcset="{href("/assets/img/world-2027-600.webp")} 600w, {href("/assets/img/world-2027-900.webp")} 900w, {href("/assets/img/world-2027-1200.webp")} 1200w" '
            f'sizes="(max-width:600px) 100vw, 520px" width="900" height="1200" alt="{E(alt)}" fetchpriority="high" decoding="async"></figure>')

def special_block(l):
    sp = [a for a in ARTS if a.get("special")]
    if not sp: return ""
    a = sp[0]
    if l == "ru":
        tag, title, cta = "Спецвыпуск: Мир в 2027", "Мир в 2027", "Читать выпуск"
        desc = "Визы и границы (EES, ETIAS), налоги, Африка, главные события года и календарь 2027. Только проверяемые факты и ссылки на источники."
    else:
        tag, title, cta = "Special issue: The World in 2027", "The World in 2027", "Read the issue"
        desc = "Visas and borders (EES, ETIAS), taxes, Africa, the year's big events and a 2027 calendar. Verifiable facts only, with sources."
    return (f'<section class="special"><a href="{href(art_path(a, l))}"><img src="{href("/assets/img/world-2027-600.webp")}" width="600" height="800" alt="{E(title)}" loading="eager"></a>'
            f'<div class="st"><p class="tag">{tag}</p><h2><a href="{href(art_path(a, l))}" style="color:inherit">{E(title)}</a></h2><p>{E(desc)}</p>'
            f'<p><a class="cta" href="{href(art_path(a, l))}">{cta} →</a></p></div></section>')

def guest_byline(a, l):
    g = a.get("guest")
    return f'<span class="guest-label">{E(g["label"][l])}</span>' if g else ""

def guest_author_ld(a):
    g = a.get("guest")
    if not g: return None
    return {"@type": "Organization", "name": g["org"], "url": g["url"]}

def src_block(a, l, srcs, t):
    """Sources box; for guest articles an author box with the guest's bio instead."""
    g = a.get("guest")
    if g:
        return (f'<aside class="src guest-box"><strong>{E(g["label"][l])}</strong>'
                f'<p>{inline(g["bio"][l])}</p></aside>')
    return f'<div class="src"><strong>{t["sources"]}:</strong><ul>{srcs}</ul><small>{t["sec_note"]}</small></div>'

def build_article(a, l):
    d, t, c = a[l], T[l], COUNTRIES[a["country"]]
    path = art_path(a, l)
    pub = f"{a['date']}T09:00:00{TZ}"
    mod_day = a.get("modified") or a["date"]
    mod = f"{mod_day}T12:41:00{TZ}" if a.get("modified") else pub
    crumbs = [(brand(l), f"/{l}/"), (c[l], f"/{l}/{a['country']}/"), (d["title"], path)]
    srcs = "".join((f'<li><a href="{E(u)}" rel="nofollow noopener" target="_blank">{E(n)}</a></li>' if u else f'<li>{E(n)}</li>') for n, u in a["sources"])
    faq_html = ""
    ld = [org_ld(l), crumbs_ld(crumbs)]
    art_ld = {"@type": "NewsArticle" if a["type"] == "news" else "Article", "headline": d["title"][:110], "description": d["desc"],
              "datePublished": pub, "dateModified": mod, "inLanguage": l, "mainEntityOfPage": url(path),
              "image": [url(f"/assets/img/{theme.ART_IMG[a['slug']]}-og.jpg") if a["slug"] in theme.ART_IMG else url("/assets/og.png")], "keywords": d["keywords"],
              "author": guest_author_ld(a) or {"@type": "Organization", "name": f"{brand(l)} — {t['team']}", "url": url(f"/{l}/about/")},
              "publisher": {"@id": url("/#org")}, "articleSection": c[l],
              "contentLocation": {"@type": "Country", "name": c["en"]},
              "isBasedOn": [u for _, u in a["sources"] if u], "citation": [u for _, u in a["sources"] if u]}
    ld.append(art_ld)
    if d.get("faq"):
        ld.append(faq_ld(d["faq"]))
        faq_html = f'<h2>{t["faq"]}</h2><dl class="faq">' + "".join(f"<dt>{E(q)}</dt><dd>{E(ans)}</dd>" for q, ans in d["faq"]) + "</dl>"
    rel_html, rel_ld = related_html(a, l)
    if rel_ld:
        ld.append(rel_ld)
    CUR_LANG[0] = l
    ik = theme.ART_IMG.get(a['slug']); art_fig = theme.fig(ik, l, sys.modules[__name__]) if ik else ''
    if a.get('special'):
        art_fig = special_cover(l, d['title'])
    body = f"""<div class="crumbs"><a href="{href(f'/{l}/')}">{t['home']}</a> › <a href="{href(f'/{l}/{a['country']}/')}">{E(c[l])}</a></div>
<article><h1>{E(d['title'])}</h1><div class="meta">{t['published']}: <time datetime="{pub}">{fmt_date(a['date'], l)}</time>{f' · {t["updated"]}: <time datetime="{mod}">{fmt_date(mod_day, l)}</time>' if a.get("modified") else ''} · {guest_byline(a, l) or f'<a href="{href(f"/{l}/about/")}">{E(brand(l))} — {t["team"]}</a>'}</div>
<p class="lead">{E(d['desc'])}</p>{art_fig}{render_body(d['body'])}{faq_html}
{src_block(a, l, srcs, t)}</article>{chat_block(a['country'], l)}{rel_html}"""
    extra = (f'<meta property="article:published_time" content="{pub}">'
             f'<meta property="article:modified_time" content="{mod}">'
             f'<meta property="article:section" content="{E(c[l])}">'
             f'<meta property="article:author" content="{E(a["guest"]["org"] if a.get("guest") else brand(l) + " — " + t["team"])}">')
    write(path, page(l, path, d["title"], d["desc"], d["keywords"], body, ld, og_type="article", extra_head=extra, img=ik))

HOME_CSS = """
.hm{--ac:#C35646}.hm h2{font-size:21px;margin:0}.hm .sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}
.hm-lead{display:block;color:inherit;text-decoration:none;margin:0 0 26px}.hm-lead:hover{text-decoration:none}.hm-lead:hover h2{text-decoration:underline}
.hm-lead .im{display:block;border-radius:12px;overflow:hidden;background:#e6e8eb}.hm-lead img{width:100%;height:auto;display:block;aspect-ratio:16/9;object-fit:cover}
.hm-lead h2{font-size:32px;line-height:1.2;margin:10px 0 8px;color:var(--t)}.hm-lead p{margin:0 0 6px;font-size:18px;line-height:1.5;color:#333;max-width:760px}
.hm-cap{font-size:12px;color:var(--m);margin:-18px 0 22px}.hm-cap a{color:var(--m);text-decoration:underline}
.hm .cat{display:block;font-size:12px;font-weight:700;letter-spacing:.04em;text-transform:uppercase;color:var(--ac)}
.hm .dt{display:block;font-size:12.5px;color:var(--m);margin-top:6px}
.hm-sec{margin:0 0 30px}.hm-h{display:flex;align-items:baseline;justify-content:space-between;gap:12px;border-bottom:3px solid var(--ac);padding-bottom:6px;margin:0 0 14px}
.hm-h a{font-size:14px;font-weight:600;white-space:nowrap}
.hm-g{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:14px}
.hm-c{border:1px solid var(--b);border-radius:10px;background:#fff;overflow:hidden;display:flex;flex-direction:column}
.hm-c a{color:inherit;text-decoration:none;display:flex;flex-direction:column;height:100%}.hm-c a:hover h3{text-decoration:underline}
.hm-c .im{display:block;background:#e6e8eb}.hm-c img{width:100%;height:auto;display:block;aspect-ratio:16/9;object-fit:cover}
.hm-c .ph{position:relative;aspect-ratio:16/9;background:#f4eeea}.hm-c .ph img{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);width:auto;height:68%;aspect-ratio:auto;opacity:.6}
.hm-c .pad{display:block;padding:10px 12px 12px}.hm-c h3{font-size:15.5px;line-height:1.3;margin:5px 0 0;color:var(--t)}
.hm-tg{border:1px solid var(--b);border-radius:12px;background:#f7fbff;padding:14px 16px;margin:6px 0 30px}.hm-tg h2{font-size:18px;margin:0 0 10px}
.hm-tg ul{list-style:none;margin:0;padding:0;display:flex;flex-wrap:wrap;gap:8px}.hm-tg a{display:inline-flex;align-items:center;gap:6px;border:1px solid #229ED9;color:#1b7fb0;border-radius:999px;padding:5px 12px;font-size:14px;font-weight:600;background:#fff}
.hm-tg svg{width:18px;height:18px}
@media(max-width:900px){.hm-g{grid-template-columns:repeat(3,minmax(0,1fr))}}
@media(max-width:700px){.hm-g{grid-template-columns:repeat(2,minmax(0,1fr));gap:10px}.hm-lead h2{font-size:25px}.hm-lead p{font-size:16.5px}.hm-c h3{font-size:14.5px}.hm-c .pad{padding:8px 10px 10px}.hm-g.hm-latest{grid-template-columns:1fr}.hm-g.hm-latest .hm-c h3{font-size:17px}}
"""

def _hm_img(a):
    return theme.ART_IMG.get(a["slug"]) or theme.COUNTRY_IMG.get(a["country"])

def hm_card(a, l, first=False):
    d = a[l]; c = COUNTRIES[a["country"]]
    ik = _hm_img(a)
    link = href(art_path(a, l))
    im = ""
    if ik:
        alt = theme.ALT[ik][0 if l == "ru" else 1] if ik in theme.ALT else d["title"]
        im = (f'<span class="im"><img src="{theme.img_url(ik,600,sys.modules[__name__])}" srcset="{theme.img_url(ik,600,sys.modules[__name__])} 600w, {theme.img_url(ik,1200,sys.modules[__name__])} 1200w" '
              f'sizes="(max-width:700px) 50vw, 230px" width="1600" height="900" alt="{E(alt)}" loading="lazy" decoding="async"></span>')
    if not im:
        im = f'<span class="im ph"><img src="{href("/assets/logo.png")}" width="120" height="120" alt="" loading="lazy" decoding="async"></span>'
    kind = " · " + T[l]["guides"] if a["type"] == "guide" else ""
    return (f'<article class="hm-c"><a href="{link}">{im}<span class="pad"><span class="cat">{c["flag"]} {E(c[l])}{kind}</span>'
            f'<h3>{E(d["title"])}</h3><time class="dt" datetime="{a["date"]}">{fmt_date(a["date"], l)}</time></span></a></article>')

def hm_lead(a, l):
    d = a[l]; c = COUNTRIES[a["country"]]
    ik = _hm_img(a); link = href(art_path(a, l)); B = sys.modules[__name__]
    im = ""
    if ik:
        alt = theme.ALT[ik][0 if l == "ru" else 1] if ik in theme.ALT else d["title"]
        im = (f'<span class="im"><img src="{theme.img_url(ik,1200,B)}" srcset="{theme.img_url(ik,600,B)} 600w, {theme.img_url(ik,1200,B)} 1200w, {theme.img_url(ik,1600,B)} 1600w" '
              f'sizes="(max-width:960px) 100vw, 928px" width="1600" height="900" alt="{E(alt)}" fetchpriority="high" decoding="async"></span>')
    cap = theme.credit_text(ik, l) if ik else ""
    return (f'<a class="hm-lead" href="{link}">{im}<span class="cat" style="margin-top:12px">{c["flag"]} {E(c[l])}</span>'
            f'<h2>{E(d["title"])}</h2><p>{E(d["desc"])}</p><time class="dt" datetime="{a["date"]}">{fmt_date(a["date"], l)}</time></a>'
            + (f'<p class="hm-cap">{cap}</p>' if cap else ""))

def hm_telegram(l):
    seen, items = set(), []
    for slug, ch in (CFG.get("telegram_chats") or {}).items():
        u = (ch.get("channel_url") or "").strip()
        if not u or u in seen: continue
        seen.add(u)
        name = ch.get("channel_name_" + l) or ch.get("name_" + l) or ch.get("channel_name_en") or u
        items.append(f'<li><a href="{E(u)}" rel="noopener" target="_blank">{TG_ICON}{E(name)}</a></li>')
    if not items: return ""
    h = "Telegram-каналы Outpost Times" if l == "ru" else "Outpost Times on Telegram"
    return f'<aside class="hm-tg" aria-label="Telegram"><h2>{h}</h2><ul>{"".join(items)}</ul></aside>'

import noindex_cleanup
def build_home(l):
    t = T[l]; path = f"/{l}/"
    intro = ("Главные мировые новости: коротко, по делу и всегда с источниками. Отдельные разделы — ЮАР и Африка с фокусом на Кейптауне, а также Бразилия, Сальвадор и Сербия."
             if l == "ru" else "Top world news: short, factual, and always sourced. Dedicated sections cover South Africa & Africa with a Cape Town focus, as well as Brazil, El Salvador and Serbia.")
    arts = [a for a in ARTS if not a.get("special")]  # ARTS is sorted newest first
    news = [a for a in arts if a["type"] == "news"]
    guides = [a for a in arts if a["type"] == "guide"]
    qas = [a for a in arts if a["type"] == "qa"]
    pic = [a for a in news if _hm_img(a)]  # lead and latest strip need a photo
    lead = pic[0] if pic else None
    latest = [a for a in pic if a is not lead][:8]
    # country blocks: world first, then the rest by the date of their newest news item
    def newest(c): return max([a["date"] for a in news if a["country"] == c] or ["0"])
    order = ["world"] + sorted([c for c in COUNTRIES if c != "world"], key=lambda c: newest(c), reverse=True)
    sections = []
    ld_items = ([lead] if lead else []) + latest
    for c in order:
        # each block lists the country's newest items first (date desc; within a date ARTS order =
        # news before guides, later additions first), even if they already appear in the latest strip
        pool = [a for a in arts if a["country"] == c and a["type"] in ("news", "guide")]
        pool.sort(key=lambda a: a["date"], reverse=True)
        pick = pool[:4]
        if not pick: continue
        ld_items += pick
        cn = COUNTRIES[c]
        title = ("Мировые новости" if l == "ru" else "World news") if c == "world" else cn[l]
        sections.append(f'<section class="hm-sec" aria-label="{E(title)}"><div class="hm-h"><h2>{cn["flag"]} {E(title)}</h2>'
                        f'<a href="{href(f"/{l}/{c}/")}">{t["more"]} →</a></div><div class="hm-g">{"".join(hm_card(a, l) for a in pick)}</div></section>')
    qa_html = (f'<section class="hm-sec"><div class="hm-h"><h2>{t["qa"]}</h2></div><div class="hm-g">{"".join(hm_card(a, l) for a in qas[:4])}</div></section>') if qas else ""
    home_title = CFG["tagline"][l]
    # Complete sentence. intro[:158] used to cut the English description mid-phrase.
    home_desc = ("Главные мировые новости с источниками: ЮАР и Кейптаун, Бразилия, Сербия, Аргентина и Сальвадор, плюс гайды по визам, ВНЖ и стоимости жизни."
                 if l == "ru" else
                 "World news with sources: South Africa and Cape Town, Brazil, Serbia, Argentina and El Salvador, plus visas, residence and the cost of living.")
    latest_html = (f'<section class="hm-sec" aria-label="{t["latest"]}"><div class="hm-h"><h2>{t["latest"]}</h2><a href="{href(f"/{l}/world/")}">{t["more"]} →</a></div>'
                   f'<div class="hm-g hm-latest">{"".join(hm_card(a, l) for a in latest)}</div></section>') if latest else ""
    body = (f'<div class="hm"><h1 class="sr">{E(home_title)} — {E(brand(l))}</h1>{hm_lead(lead, l) if lead else ""}{latest_html}'
            f'{"".join(sections[:2])}{special_block(l)}{"".join(sections[2:])}{hm_telegram(l)}{qa_html}{noindex_cleanup.home_core_guides_block(sys.modules[__name__], l)}</div>')
    ld = [org_ld(l), {"@type": "WebSite", "@id": url(f"/{l}/#website"), "name": brand(l), "url": url(path), "inLanguage": l,
          "publisher": {"@id": url("/#org")}, "description": home_desc, "dateModified": latest_date(arts)},
          {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i+1, "url": url(art_path(a, l))} for i, a in enumerate(ld_items)]}]
    kw = ("мировые новости, новости мира, международные новости, ЮАР и Африка, Кейптаун, Outpost Times"
          if l == "ru" else "world news, international news, South Africa news, Cape Town, Outpost Times")
    write(path, page(l, path, home_title, home_desc, kw, body, ld, extra_head=f"<style>{HOME_CSS}</style>"))

AFRICA_NEW = ["kenya", "egypt", "morocco", "tanzania", "madagascar"]
CT_EXISTING = ["cape-town-cost-of-living-and-rent-2026", "cape-town-safety-districts-and-places-2026", "cape-town-weather-by-month-2026",
               "russian-consulate-cape-town-embassy-pretoria-contacts", "south-africa-visa-entry-rules-for-russians-2026",
               "south-africa-remote-work-visa-digital-nomad-2026", "dengi-karty-i-banki-v-yuar", "sim-internet-transport-i-load-shedding-v-keptaune",
               "skolko-stoit-zhizn-v-keptaune-v-randakh", "bezopasen-li-keptaun-v-kakikh-rajonakh-zhit"]
CT_NEWS = ["cape-town-level-1-water-restrictions-1-december-2026", "eskom-567-days-without-load-shedding-december-2026",
           "cape-town-property-prices-up-12-percent-2026", "bo-kaap-halts-external-tours-december-2026", "cape-town-credit-card-scam-festive-season-warning"]
CT_PATH = lambda l: f"/{l}/south-africa/cape-town/"
CT_TXT = {
 "ru": {"title": "Кейптаун для переезда и жизни: районы, аренда, школы, медицина, свет и вода",
        "desc": "Всё о Кейптауне в одном месте: где жить, сколько стоит аренда, школы, медицина, load shedding и вода, безопасность, виза и справочник адресов.",
        "kw": "Кейптаун, переезд в Кейптаун, жизнь в Кейптауне, где жить в Кейптауне, аренда в Кейптауне, школы Кейптаун, медицина Кейптаун, load shedding Кейптаун, вода Кейптаун, справочник Кейптаун",
        "intro": "Кейптаун — главный город нашего раздела об Африке. Здесь собраны гайды для переезда и жизни, свежие новости и справочник с адресами. Все материалы со ссылками на источники; цены в рандах даны как ориентиры.",
        "h_guides": "Практические гайды", "h_news": "Новости Кейптауна", "h_more": "Ещё о ЮАР и Кейптауне", "h_dir": "Справочник Кейптауна", "h_faq": "Коротко о Кейптауне",
        "johannesburg": "Другие города ЮАР:",
        "faq": [("С чего начать переезд в Кейптаун?", "С визы и въезда (см. гайд по визе в ЮАР), затем с выбора района и аренды: ориентиры по ценам собраны в гайде «Где жить в Кейптауне»."),
                ("Есть ли в Кейптауне load shedding?", "По Eskom, на 4 декабря 2026 года ЮАР живёт 567 дней без load shedding; Западный Кейп выведен из load reduction. Водные ограничения первого уровня действуют с 1 декабря 2026 года."),
                ("Где найти врача, школу или обмен валюты в Кейптауне?", "В нашем справочнике Кейптауна: больницы, банки, магазины, жильё, школы и транспорт, с адресами по районам.")]},
 "en": {"title": "Cape Town for moving and living: districts, rents, schools, healthcare, power and water",
        "desc": "Everything about Cape Town in one place: where to live, rents, schools, healthcare, load shedding and water, safety, visas and a directory of addresses.",
        "kw": "Cape Town, moving to Cape Town, living in Cape Town, where to live in Cape Town, rent in Cape Town, schools Cape Town, healthcare Cape Town, load shedding Cape Town, water Cape Town, Cape Town for expats, Cape Town directory",
        "intro": "Cape Town is the lead city of our Africa section. This page gathers guides for moving and living, the latest news and an address directory. All materials link to their sources; rand prices are given as guides.",
        "h_guides": "Practical guides", "h_news": "Cape Town news", "h_more": "More on South Africa and Cape Town", "h_dir": "Cape Town directory", "h_faq": "Cape Town in brief",
        "johannesburg": "Other South African cities:",
        "faq": [("Where do I start a move to Cape Town?", "With the visa and entry rules (see the South Africa visa guide), then choosing a district and a rental: price guides are in the guide “Where to live in Cape Town”."),
                ("Is there load shedding in Cape Town?", "According to Eskom, as of 4 December 2026 South Africa has gone 567 days without load shedding; the Western Cape is out of load reduction. Level 1 water restrictions apply from 1 December 2026."),
                ("Where do I find a doctor, a school or currency exchange in Cape Town?", "In our Cape Town directory: hospitals, banks, shops, housing, schools and transport, with addresses by area.")]},
}
def _by(slugs): 
    d = {x["slug"]: x for x in ARTS}
    return [d[s] for s in slugs if s in d]

def ct_feature(l):
    x = CT_TXT[l]
    return (f'<section class="feature"><p class="tag">🏙 Cape Town</p><h2><a href="{href(CT_PATH(l))}">{E(x["title"])}</a></h2>'
            f'<p>{E(x["desc"])}</p></section>')

def africa_block(l):
    h = "Африка: страны" if l == "ru" else "Africa: countries"
    cs = "".join(f'<li><a href="{href(f"/{l}/{s}/")}">{COUNTRIES[s]["flag"]} {E(COUNTRIES[s][l])}</a> — {E(COUNTRIES[s]["intro_"+l])}</li>' for s in AFRICA_NEW)
    return f"<h2>{h}</h2><ul>{cs}</ul>"

def africa_related_html(l, cur):
    """Related block on a country hub: visa guides of the other African sections."""
    items = []
    for s in ["south-africa"] + AFRICA_NEW:
        if s == cur: continue
        g = [a for a in ARTS if a["country"] == s and a["type"] == "guide" and ("visa" in a["slug"] or "eta" in a["slug"])]
        if g: items.append(g[0])
    cards = "".join(card(x, l) for x in items)
    return (f'<!-- related:start --><section class="related-pages" aria-labelledby="related-h"><h2 id="related-h">{T[l]["related"]}</h2>'
            f'<div class="grid">{cards}</div></section><!-- related:end -->')

def build_ct_hub(l):
    t, x = T[l], CT_TXT[l]; path = CT_PATH(l); sa = COUNTRIES["south-africa"]
    crumbs = [(brand(l), f"/{l}/"), (sa[l], f"/{l}/south-africa/"), ("Кейптаун" if l == "ru" else "Cape Town", path)]
    new = _by([a["slug"] for a in cape_town.ARTICLES]); old = _by(CT_EXISTING); news = _by(CT_NEWS)
    grid = lambda arts: f'<div class="grid">{"".join(card(a, l) for a in arts)}</div>'
    dcards = "".join(f'<div class="card"><span class="pill dir">{"Справочник" if l=="ru" else "Directory"}</span> <span class="tag">{c["ico"]} {len(c["entries"])}</span><h3><a href="{href(directory.cat_path(l, c))}">{E(c[l]["name"])}</a></h3><p>{E(c[l]["desc"])}</p></div>' for c in directory.D.CATS)
    faq = x["faq"]
    body = f"""<div class="crumbs"><a href="{href(f'/{l}/')}">{t['home']}</a> › <a href="{href(f'/{l}/south-africa/')}">{E(sa[l])}</a> › Cape Town</div>
<h1>🏙 {E(x['title'])}</h1><p class="lead">{E(x['intro'])}</p>{theme.fig(theme.CAPE_TOWN_IMG, l, sys.modules[__name__])}
<h2>{x['h_guides']}</h2>{grid(new)}<h2>{x['h_news']}</h2>{grid(news)}<h2>{x['h_more']}</h2>{grid(old)}
<h2>{x['h_dir']}</h2><div class="grid">{dcards}</div><p><a href="{href(directory.cat_path(l, None))}">{E(directory.D.HUB[l]['title'])} →</a></p>
<h2>{x['h_faq']}</h2>{''.join(f'<h3>{E(q)}</h3><p>{E(a)}</p>' for q, a in faq)}<p>{E(x['johannesburg'])} <a href="{href(JHB_PATH(l))}">{"Йоханнесбург" if l == "ru" else "Johannesburg"}</a> · <a href="{href(PTA_PATH(l))}">{"Претория" if l == "ru" else "Pretoria"}</a></p>{chat_block('south-africa', l)}"""
    rel = africa_related_html(l, "south-africa")
    body += rel
    items = new + news + old
    ld = [org_ld(l), crumbs_ld(crumbs),
          {"@type": "CollectionPage", "name": x["title"], "url": url(path), "inLanguage": l, "dateModified": latest_date(items),
           "about": {"@type": "City", "name": "Cape Town", "containedInPlace": {"@type": "Country", "name": "South Africa"}},
           "isPartOf": {"@id": url(f"/{l}/#website")}},
          {"@type": "ItemList", "name": x["title"], "numberOfItems": len(items),
           "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": a[l]["title"], "url": url(art_path(a, l))} for i, a in enumerate(items)]},
          faq_ld(faq)]
    write(path, page(l, path, x["title"], x["desc"], x["kw"], body, ld, img=theme.CAPE_TOWN_IMG))

JHB_PATH = lambda l: f"/{l}/south-africa/johannesburg/"
PTA_PATH = lambda l: f"/{l}/south-africa/pretoria/"
CITY_NEWS = ["eskom-567-days-without-load-shedding-december-2026", "south-africa-eta-evisa-portal-changes-2026"]
CITY_MORE = ["south-africa-visa-entry-rules-for-russians-2026", "south-africa-remote-work-visa-digital-nomad-2026", "dengi-karty-i-banki-v-yuar",
             "south-africa-driving-licence-car-rental-2026", "russian-consulate-cape-town-embassy-pretoria-contacts"]
CITY = {
 "jhb": {"path": JHB_PATH, "mod": johannesburg, "img": theme.JOHANNESBURG_IMG, "en_name": "Johannesburg", "ru_name": "Йоханнесбург", "other": "pta",
         "news": CITY_NEWS, "more": CITY_MORE,
         "ru": {"title": "Йоханнесбург для переезда и жизни: районы, аренда, транспорт, безопасность и медицина",
                "desc": "Практические гайды по Йоханнесбургу: где жить, сколько стоит аренда и жизнь в рандах, Gautrain и безопасность на дорогах, частные больницы и страховка. Данные 2026 года со ссылками на источники.",
                "kw": "Йоханнесбург, переезд в Йоханнесбург, жизнь в Йоханнесбурге, где жить в Йоханнесбурге, аренда в Йоханнесбурге, Сандтон, Роузбанк, Gautrain, медицина Йоханнесбург, безопасность Йоханнесбург",
                "intro": "Йоханнесбург — крупнейший город ЮАР и её деловой центр. Здесь собраны практические гайды для переезда: районы и безопасность, бюджет в рандах, транспорт и медицина. Цены даны как ориентиры на конец 2026 года, под каждым гайдом указаны источники.",
                "h_guides": "Практические гайды", "h_news": "Новости ЮАР, важные для переезда", "h_more": "Ещё о ЮАР", "h_faq": "Коротко о Йоханнесбурге", "h_next": "Столица рядом:",
                "faq": [("С чего начать переезд в Йоханнесбург?", "С въезда и документов (см. гайд по визе в ЮАР), затем с района и аренды: ориентиры по ценам собраны в гайдах «Где жить» и «Сколько стоит жизнь». Заявления на визы и разрешения внутри страны принимает VFS Global, его центр в Йоханнесбурге находится в Rivonia Village."),
                        ("Нужна ли машина в Йоханнесбурге?", "На практике да: город разбросан, а общественный транспорт хорошо работает в основном вдоль линии Gautrain между Роузбанком, Сандтоном и аэропортом."),
                        ("Есть ли в Йоханнесбурге load shedding?", "По Eskom, на 4 декабря 2026 года ЮАР живёт 567 дней без load shedding. Но в части Гаутенга бывают ограничения нагрузки, поэтому резервное питание остаётся обычной статьёй расходов.")]},
         "en": {"title": "Johannesburg for moving and living: districts, rents, transport, safety and healthcare",
                "desc": "Practical guides to Johannesburg: where to live, rents and the cost of living in rand, the Gautrain and road safety, private hospitals and medical aid. 2026 data with source links.",
                "kw": "Johannesburg, moving to Johannesburg, living in Johannesburg, where to live in Johannesburg, rent in Johannesburg, Sandton, Rosebank, Gautrain, healthcare Johannesburg, safety Johannesburg",
                "intro": "Johannesburg is South Africa's biggest city and its business hub. This page gathers practical guides for moving: districts and safety, a budget in rand, transport and healthcare. Prices are given as guides for late 2026, and every guide lists its sources.",
                "h_guides": "Practical guides", "h_news": "South Africa news that matters for a move", "h_more": "More on South Africa", "h_faq": "Johannesburg in brief", "h_next": "The capital next door:",
                "faq": [("Where do I start a move to Johannesburg?", "With entry and documents (see the South Africa visa guide), then a district and a rental: price guides are in “Where to live” and “Cost of living”. Visa and permit applications inside the country go through VFS Global, whose Johannesburg centre is in Rivonia Village."),
                        ("Do I need a car in Johannesburg?", "In practice yes: the city is spread out, and public transport works well mainly along the Gautrain line between Rosebank, Sandton and the airport."),
                        ("Is there load shedding in Johannesburg?", "According to Eskom, as of 4 December 2026 South Africa has gone 567 days without load shedding. But load reduction can still hit parts of Gauteng, so backup power remains an ordinary expense.")]}},
 "pta": {"path": PTA_PATH, "mod": pretoria, "img": theme.PRETORIA_IMG, "en_name": "Pretoria", "ru_name": "Претория", "other": "jhb",
         "news": CITY_NEWS[1:], "more": CITY_MORE,
         "ru": {"title": "Претория: районы, аренда, посольства и Home Affairs для жизни и переезда",
                "desc": "Практические гайды по Претории: районы и безопасность, аренда и цены в рандах, адреса посольств, Home Affairs и визовые центры VFS Global. Данные 2026 года со ссылками на источники.",
                "kw": "Претория, переезд в Преторию, жизнь в Претории, где жить в Претории, аренда в Претории, посольства в Претории, Home Affairs Претория, VFS Global Претория, Уотерклуф, Менлин",
                "intro": "Претория — административная столица ЮАР: министерства, Union Buildings и больше сотни посольств. Здесь собраны гайды по районам, аренде и расходам, а также адреса посольств, Home Affairs и визовых центров. Цены даны как ориентиры на конец 2026 года, под каждым гайдом указаны источники.",
                "h_guides": "Практические гайды", "h_news": "Новости ЮАР, важные для переезда", "h_more": "Ещё о ЮАР", "h_faq": "Коротко о Претории", "h_next": "Коммерческая столица рядом:",
                "faq": [("Где в Претории посольства?", "Основной посольский район — Макленик, Хилкрест и Аркадия рядом с Университетом Претории; ряд посольств находится в Бруклине и Уотерклуфе. Адреса посольств России, Украины, Беларуси, Казахстана, Великобритании и США собраны в нашем гайде."),
                        ("Куда подавать документы на визу, если я в Претории?", "По разъяснению DHA, все иммиграционные заявления принимает VFS Global. Центр в Претории находится в Cherry Lane Office Park, 114 Fehrsen Street, Nieuw Muckleneuk."),
                        ("Почему в Претории пропадает свет, если нет load shedding?", "Городская сеть Тшване работает с перебоями независимо от Eskom: сказываются износ сети и аварии на подстанциях. Перед арендой спросите у хозяина про резервное питание.")]},
         "en": {"title": "Pretoria: districts, rents, embassies and Home Affairs for living and moving",
                "desc": "Practical guides to Pretoria: districts and safety, rents and prices in rand, embassy addresses, Home Affairs and VFS Global visa centres. 2026 data with source links.",
                "kw": "Pretoria, moving to Pretoria, living in Pretoria, where to live in Pretoria, rent in Pretoria, embassies in Pretoria, Home Affairs Pretoria, VFS Global Pretoria, Waterkloof, Menlyn",
                "intro": "Pretoria is South Africa's administrative capital: the ministries, the Union Buildings and well over 100 embassies. This page gathers guides to districts, rents and costs, plus addresses for embassies, Home Affairs and visa centres. Prices are given as guides for late 2026, and every guide lists its sources.",
                "h_guides": "Practical guides", "h_news": "South Africa news that matters for a move", "h_more": "More on South Africa", "h_faq": "Pretoria in brief", "h_next": "The business capital next door:",
                "faq": [("Where are the embassies in Pretoria?", "The main embassy district is Muckleneuk, Hillcrest and Arcadia next to the University of Pretoria; some missions are in Brooklyn and Waterkloof. Addresses for the embassies of Russia, Ukraine, Belarus, Kazakhstan, the UK and the US are in our guide."),
                        ("Where do I lodge a visa application if I am in Pretoria?", "According to DHA, VFS Global takes all immigration applications. The Pretoria centre is at Cherry Lane Office Park, 114 Fehrsen Street, Nieuw Muckleneuk."),
                        ("Why does Pretoria have power cuts when there is no load shedding?", "The City of Tshwane's own network is struggling independently of Eskom, because of ageing infrastructure and substation failures. Ask the landlord about backup power before renting.")]}},
}

def city_feature(l, key):
    c = CITY[key]; x = c[l]
    return (f'<section class="feature"><p class="tag">🏙 {c["ru_name"] if l == "ru" else c["en_name"]}</p><h2><a href="{href(c["path"](l))}">{E(x["title"])}</a></h2>'
            f'<p>{E(x["desc"])}</p></section>')

def city_related_html(l, slugs):
    cards = "".join(card(a, l) for a in _by(slugs))
    return (f'<!-- related:start --><section class="related-pages" aria-labelledby="related-h"><h2 id="related-h">{T[l]["related"]}</h2>'
            f'<div class="grid">{cards}</div></section><!-- related:end -->')

def build_city_hub(l, key):
    t, c = T[l], CITY[key]; x = c[l]; path = c["path"](l); sa = COUNTRIES["south-africa"]
    name = c["ru_name"] if l == "ru" else c["en_name"]; other = CITY[c["other"]]
    crumbs = [(brand(l), f"/{l}/"), (sa[l], f"/{l}/south-africa/"), (name, path)]
    new = _by([a["slug"] for a in c["mod"].ARTICLES]); news = _by(c["news"]); more = _by(c["more"])
    grid = lambda arts: f'<div class="grid">{"".join(card(a, l) for a in arts)}</div>'
    faq = x["faq"]
    ct_name = "Кейптаун" if l == "ru" else "Cape Town"
    nxt = (f'<p>{x["h_next"]} <a href="{href(other["path"](l))}">{other["ru_name"] if l == "ru" else other["en_name"]}</a> · '
           f'<a href="{href(CT_PATH(l))}">{ct_name}</a></p>')
    body = f"""<div class="crumbs"><a href="{href(f'/{l}/')}">{t['home']}</a> › <a href="{href(f'/{l}/south-africa/')}">{E(sa[l])}</a> › {E(name)}</div>
<h1>🏙 {E(x['title'])}</h1><p class="lead">{E(x['intro'])}</p>{theme.fig(c['img'], l, sys.modules[__name__])}
<h2>{x['h_guides']}</h2>{grid(new)}<h2>{x['h_news']}</h2>{grid(news)}<h2>{x['h_more']}</h2>{grid(more)}
<h2>{x['h_faq']}</h2>{''.join(f'<h3>{E(q)}</h3><p>{E(a)}</p>' for q, a in faq)}{nxt}{chat_block('south-africa', l)}"""
    body += city_related_html(l, [a["slug"] for a in new[:2]] + [a["slug"] for a in other["mod"].ARTICLES[:2]] + ["cape-town-where-to-live-districts-rent-safety-2026", "south-africa-visa-entry-rules-for-russians-2026"])
    items = new + news + more
    ld = [org_ld(l), crumbs_ld(crumbs),
          {"@type": "CollectionPage", "name": x["title"], "url": url(path), "inLanguage": l, "dateModified": latest_date(items),
           "about": {"@type": "City", "name": c["en_name"], "containedInPlace": {"@type": "Country", "name": "South Africa"}},
           "isPartOf": {"@id": url(f"/{l}/#website")}},
          {"@type": "ItemList", "name": x["title"], "numberOfItems": len(items),
           "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": a[l]["title"], "url": url(art_path(a, l))} for i, a in enumerate(items)]},
          faq_ld(faq)]
    write(path, page(l, path, x["title"], x["desc"], x["kw"], body, ld, img=c["img"]))

def build_country(slug, l):
    c, t = COUNTRIES[slug], T[l]; path = f"/{l}/{slug}/"
    arts = [a for a in ARTS if a["country"] == slug]
    news = [a for a in arts if a["type"] == "news"]; guides = [a for a in arts if a["type"] == "guide"]
    if slug in SECTIONS: news.sort(key=lambda a: a["date"], reverse=True)  # newest first on the daily-news hub
    title = (f"Новости {c['ru'] if slug!='serbia' else 'Сербии'} для живущих за границей" if False else None)
    titles = {"ru": {"argentina": "Аргентина: переезд, ВНЖ, деньги, жильё и путешествия — гайды и новости", "uruguay": "Уругвай: переезд, ВНЖ, деньги, жильё и путешествия — гайды и новости", "paraguay": "Парагвай: переезд, ВНЖ, деньги, жильё и путешествия — гайды и новости", "belize": "Белиз: переезд, ВНЖ, деньги, жильё и путешествия — гайды и новости", "armenia": "Армения: въезд, ВНЖ, ИП, налоги, жильё и жизнь — гайды и новости", "georgia": "Грузия: визы, ВНЖ, работа, налоги, жильё и жизнь — гайды и новости", "serbia": "Сербия: въезд, ВНЖ, работа, паушал, налоги, жильё и жизнь — гайды и новости", "brazil": "Бразилия: визы, ВНЖ, деньги, жильё и жизнь — гайды и новости", "el-salvador": "Сальвадор: въезд, резиденция, работа, налоги, жильё и жизнь — гайды и новости", "world": "Мир: главные новости для живущих за границей", "south-africa": "ЮАР и Африка: новости и гайды о переезде, жизни и путешествиях, фокус на Кейптауне", "kenya": "Кения: переезд, жизнь и сафари — гайды по визе, деньгам и безопасности", "egypt": "Египет: переезд, жизнь и отдых — виза, Хургада и Шарм, деньги", "morocco": "Марокко: переезд, жизнь и путешествия — виза, деньги, безопасность", "tanzania": "Танзания и Занзибар: переезд, жизнь и отдых — визы, деньги, безопасность"},
              "en": {"argentina": "Argentina: moving, residence, money, housing and travel — guides and news", "uruguay": "Uruguay: moving, residence, money, housing and travel — guides and news", "paraguay": "Paraguay: moving, residence, money, housing and travel — guides and news", "belize": "Belize: moving, residence, money, housing and travel — guides and news", "armenia": "Armenia: entry, residence, sole proprietors, taxes, housing and daily life — guides and news", "georgia": "Georgia: visas, residence, work, taxes, housing and daily life — guides and news", "serbia": "Serbia: entry, residence, work, flat-rate tax, housing and daily life — guides and news", "brazil": "Brazil: visas, residence, money, housing and daily life — guides and news", "el-salvador": "El Salvador: entry, residence, work, taxes, housing and daily life — guides and news", "world": "World news for people living abroad", "south-africa": "South Africa & Africa news and guides, with a Cape Town focus", "kenya": "Kenya for expats: visa, living, money and safety guides", "egypt": "Egypt for expats: visa, living in Hurghada and Sharm, money guides", "morocco": "Morocco for expats: visa, living, money and safety guides", "tanzania": "Tanzania and Zanzibar for expats: visas, living, money, safety"}}
    titles["ru"]["new-zealand"] = "Новая Зеландия: визы, работа, резидентство, жизнь и путешествия — гайды и новости"
    titles["en"]["new-zealand"] = "New Zealand: visas, work, residence, daily life and travel — guides and news"
    titles["ru"]["cambodia"] = "Камбоджа: виза, въезд, города и новости"
    titles["en"]["cambodia"] = "Cambodia: visa, entry, cities and news"
    titles["ru"]["malaysia"] = "Малайзия: въезд, DE Rantau, города и новости"
    titles["en"]["malaysia"] = "Malaysia: entry, DE Rantau, cities and news"
    titles["ru"]["laos"] = "Лаос: безвиз, въезд, города и новости"
    titles["en"]["laos"] = "Laos: visa-free entry, cities and news"
    title = titles[l].get(slug, c[l])
    crumbs = [(brand(l), f"/{l}/"), (c[l], path)]
    qas = [a for a in arts if a["type"]=="qa"]
    qa_html = f"<h2>{t['qa']}</h2><div class=\"grid\">{''.join(card(a,l) for a in qas)}</div>" if qas else ""
    guides_html = f"<h2>{t['guides']}</h2><div class=\"grid\">{''.join(card(a,l) for a in guides)}</div>" if guides else ""
    news_html = f"<h2>{t['news']}</h2><div class=\"grid\">{''.join(card(a,l) for a in news)}</div>" if news else ""
    dir_html = directory.dir_block(l) if slug == "south-africa" else ""
    if slug in PILLAR_HUBS and guides:  # Moving / Living / Travel split (Dec 2026 SEO plan)
        guides_html = pillars.html_for(slug, l, guides, card, SECTION_GROUPS.get(slug))
    if slug == "south-africa":
        dir_html = ct_feature(l) + city_feature(l, 'jhb') + city_feature(l, 'pta') + africa_block(l) + dir_html
    elif slug in AFRICA_NEW:
        guides_html += africa_related_html(l, slug)
    elif slug in SECTION_GROUPS and guides and slug not in PILLAR_HUBS:
        gmap = {a["slug"]: a for a in guides}; used = set(); parts = []
        for (gru, gen), sl in SECTION_GROUPS[slug]:
            items = [gmap[x] for x in sl if x in gmap]
            if not items: continue
            used.update(a["slug"] for a in items)
            parts.append(f"<h3>{E(gru if l == 'ru' else gen)}</h3><div class=\"grid\">{''.join(card(a,l) for a in items)}</div>")
        rest = [a for a in guides if a["slug"] not in used]
        if rest: parts.append(f"<h3>{'Другое' if l == 'ru' else 'More'}</h3><div class=\"grid\">{''.join(card(a,l) for a in rest)}</div>")
        guides_html = f"<h2>{t['guides']}</h2>" + "".join(parts)
    ck = theme.COUNTRY_IMG.get(slug); hub_fig = theme.fig(ck, l, sys.modules[__name__]) if ck else ''
    ja_box = ""
    if slug == "india":
        if l == "ru":
            ja_box = (
                f'<div class="notice" style="margin:18px 0;padding:14px 16px;border:1px solid var(--b);border-radius:10px;background:#fff8f6">'
                f'<p><strong>Проверка фактов:</strong> <a href="{href("/ru/india/bhagi-in-russia-800000-rubles-maternity-capital/")}">Bhagi in Russia и «800 000 рублей за брак с россиянкой»</a> · '
                f'<a href="{href("/hi/india/bhagi-in-russia-800000-rubles-maternity-capital/")}" hreflang="hi" lang="hi">हिन्दी</a></p>'
                f'<p><strong>Тренажёр русского языка для индийцев:</strong> алфавит с озвучкой, 30 фраз и квиз — <a href="{href("/hi/russian-lessons/")}">Basic Russian trainer</a>.</p></div>'
            )
        else:
            ja_box = (
                f'<div class="notice" style="margin:18px 0;padding:14px 16px;border:1px solid var(--b);border-radius:10px;background:#fff8f6">'
                f'<p><strong>Fact-check:</strong> <a href="{href("/en/india/bhagi-in-russia-800000-rubles-maternity-capital/")}">Bhagi in Russia and the 800,000 rubles claim</a> · '
                f'<a href="{href("/hi/india/bhagi-in-russia-800000-rubles-maternity-capital/")}" hreflang="hi" lang="hi">हिन्दी</a></p>'
                f'<p><strong>Basic Russian trainer for Indians:</strong> alphabet with audio, 30 phrases and a quiz, English with a Hindi switch — <a href="{href("/hi/russian-lessons/")}">Open the trainer</a>.</p></div>'
            )
    if slug == "japan":
        if l == "ru":
            ja_box = f'<div class="notice" style="margin:18px 0;padding:14px 16px;border:1px solid var(--b);border-radius:10px;background:#fff8f6"><strong>🇷🇺🇯🇵 Для японцев, изучающих русский язык:</strong> открыт интерактивный тренажёр кириллицы и 30 базовых фраз с озвучкой + запись на бесплатный пробный онлайн-урок русского языка — <a href="{href("/ja/russian-lessons/")}" hreflang="ja">日本語ページを開く (/ja/russian-lessons/)</a>.</div>'
        else:
            ja_box = f'<div class="notice" style="margin:18px 0;padding:14px 16px;border:1px solid var(--b);border-radius:10px;background:#fff8f6"><strong>🇷🇺🇯🇵 For Japanese learners of Russian:</strong> interactive Cyrillic &amp; 30-phrase audio trainer plus free trial online Russian lesson sign-up — <a href="{href("/ja/russian-lessons/")}" hreflang="ja">Open Japanese page (/ja/russian-lessons/)</a>.</div>'
    body = f"""<div class="crumbs"><a href="{href(f'/{l}/')}">{t['home']}</a> › {E(c[l])}</div><h1>{c['flag']} {E(title)}</h1><p class="lead">{E(c['intro_'+l])}</p>{regions.region_link(sys.modules[__name__], slug, l)}{hub_fig}
{ja_box}{dir_html}{chat_block(slug, l)}{qa_html}{guides_html}{news_html}"""
    ld = [org_ld(l), crumbs_ld(crumbs), {"@type": "CollectionPage", "name": title, "url": url(path), "inLanguage": l,
          "dateModified": latest_date(arts),
          "about": {"@type": "Country", "name": c["en"]}, "isPartOf": {"@id": url(f"/{l}/#website")},
          "hasPart": [{"@type": "NewsArticle" if a["type"]=="news" else "Article", "headline": a[l]["title"], "url": url(art_path(a, l))} for a in arts]}]
    kw = ", ".join(sorted({k.strip() for a in arts for k in a[l]["keywords"].split(",")})[:14])
    write(path, page(l, path, title, c["intro_" + l], kw, body, ld, img=ck))

STATIC = {
 "about": {
  "ru": ("О редакции", "Кто делает " , [
    "{b} — независимое онлайн-издание для тех, кто живёт за границей. Мы рассказываем о новостях и правилах, которые влияют на жизнь иностранцев в разных странах: визы и виды на жительство, банки, налоги, безопасность, цены и важные политические события. Главный раздел сейчас — ЮАР и Африка, с фокусом на Кейптауне: новости, визы, цены, безопасность и жизнь в стране. Также есть материалы о Бразилии, Сальвадоре и Сербии; новые страны будут добавляться.",
    "## Редакция",
    "Материалы готовит {b} — Редакция (Editorial Team): небольшая команда авторов и редакторов, которые сами прошли через переезд. Мы публикуем материалы от имени редакции и отвечаем за них коллективно.",
    "## Редакционные принципы",
    "- Мы опираемся только на проверяемые источники: официальные сайты государственных органов, законы, крупные информационные агентства, местные СМИ и профильных юристов.",
    "- В каждом материале указаны источники со ссылками. Тексты мы пишем своими словами, а не копируем.",
    "- Мы не выдумываем факты и цифры. Если данные расходятся или не подтверждены, мы прямо об этом пишем.",
    "- Справочные материалы о визах и ВНЖ не являются юридической консультацией; правила меняются, и мы указываем дату проверки.",
    "- Реклама и партнёрские материалы, если появятся, будут явно помечены и не влияют на редакционные решения.",
    "## Исправления",
    "Если вы нашли ошибку или неточность, напишите нам на {email_addr} или через страницу «Контакты». Мы проверим информацию и исправим материал с пометкой об обновлении."]),
  "en": ("About us", "", [
    "{b} is an independent online publication for people living abroad. We cover the news and rules that shape the lives of foreigners in different countries: visas and residence permits, banking, taxes, safety, prices and major political events. Our lead section is South Africa & Africa, with a Cape Town focus: news, visas, prices, safety and everyday life. We also cover Brazil, El Salvador and Serbia, and more countries will follow.",
    "## Editorial Team",
    "Stories are produced by the {b} Editorial Team, a small group of writers and editors who have been through relocation themselves. We publish under the editorial team's name and take collective responsibility for our work.",
    "## Editorial principles",
    "- We rely only on verifiable sources: official government websites, laws, major news agencies, local media and specialist lawyers.",
    "- Every story lists its sources with links. We write in our own words and do not copy.",
    "- We never invent facts or figures. Where data conflict or are unconfirmed, we say so.",
    "- Guides on visas and residency are general information, not legal advice; rules change, and we state when we checked them.",
    "- Advertising and partner content, if any, will be clearly labelled and will not influence editorial decisions.",
    "## Corrections",
    "If you spot a mistake, please write to {email_addr} or use the Contact page. We will check and correct the story with an update note."])},
 "contacts": {
  "ru": ("Контакты", "", [
    "Мы будем рады новостям, вопросам, исправлениям и предложениям о сотрудничестве.",
    "{email}",
    "Если вы сообщаете об ошибке, укажите ссылку на материал и, по возможности, источник с правильной информацией. Мы стараемся отвечать в течение нескольких рабочих дней.",
    "Мы не оказываем юридических и миграционных услуг и не можем консультировать по личным делам. По вопросам ВНЖ и виз обращайтесь к лицензированным юристам или в официальные органы."]),
  "en": ("Contact", "", [
    "We welcome news tips, questions, corrections and partnership proposals.",
    "{email}",
    "If you are reporting an error, please include a link to the story and, if possible, a source with the correct information. We aim to reply within a few working days.",
    "We do not provide legal or immigration services and cannot advise on personal cases. For residence and visa matters, please contact licensed lawyers or the official authorities."])},
 "privacy": {
  "ru": ("Политика конфиденциальности", "", [
    "Последнее обновление: 6 декабря 2026 года.",
    "Эта политика объясняет, какие данные может собирать сайт {b} и как они используются.",
    "## Какие данные мы собираем",
    "Мы не требуем регистрации и не собираем персональные данные напрямую. Если вы пишете нам по электронной почте, мы получаем ваш адрес и содержание письма и используем их только для ответа.",
    "## Файлы cookie и аналитика",
    "Мы можем использовать Google Analytics для анонимной статистики посещаемости (страницы, устройство, страна). Пока вы не нажмёте «Принять» в строке внизу страницы, cookie Google выключены, но Google может получать анонимные сигналы без cookie (адрес страницы, время, тип устройства и браузера, примерное местоположение) для статистического моделирования. Вы можете отключить cookie в настройках браузера или установить дополнение для отказа от Google Analytics.",
    "## Реклама",
    "В будущем на сайте может показываться реклама, в том числе через Google AdSense. Сторонние поставщики, включая Google, используют cookie для показа объявлений на основе предыдущих посещений этого и других сайтов. Использование рекламных cookie позволяет Google и его партнёрам показывать объявления на основе посещений наших и других сайтов. Вы можете отказаться от персонализированной рекламы в настройках объявлений Google (adssettings.google.com) или на сайте www.aboutads.info.",
    "## Сторонние ссылки",
    "Материалы содержат ссылки на источники и сторонние сайты. Мы не отвечаем за их политику конфиденциальности.",
    "## Ваши права",
    "Если вы находитесь в ЕС или другой стране с законами о защите данных, вы можете запросить доступ к своим данным, их исправление или удаление, написав нам через страницу «Контакты».",
    "## Изменения",
    "Мы можем обновлять эту политику. Дата последнего обновления указана вверху страницы."]),
  "en": ("Privacy policy", "", [
    "Last updated: 6 December 2026.",
    "This policy explains what data {b} may collect and how it is used.",
    "## Data we collect",
    "We do not require registration and do not collect personal data directly. If you email us, we receive your address and message and use them only to reply.",
    "## Cookies and analytics",
    "We may use Google Analytics for anonymous traffic statistics (pages, device, country). Until you press Accept in the strip at the bottom of the page, Google cookies stay off, but Google may receive anonymous pings without cookies (page address, time, device and browser type, approximate location) for statistical modelling. You can disable cookies in your browser settings or install the Google Analytics opt-out add-on.",
    "## Advertising",
    "The site may show ads in the future, including through Google AdSense. Third-party vendors, including Google, use cookies to serve ads based on a user's prior visits to this and other websites. Google's use of advertising cookies enables it and its partners to serve ads based on visits to our site and other sites. You can opt out of personalised advertising in Google Ads Settings (adssettings.google.com) or at www.aboutads.info.",
    "## Third-party links",
    "Our stories link to sources and third-party websites. We are not responsible for their privacy practices.",
    "## Your rights",
    "If you are in the EU or another jurisdiction with data protection laws, you can request access to, correction or deletion of your data by contacting us via the Contact page.",
    "## Changes",
    "We may update this policy. The date of the latest update is shown at the top of this page."])},
 "editorial-policy": {
  "ru": ("Редакционная политика", "", [
    "Последнее обновление: 6 декабря 2026 года.",
    "{b} публикует новости и практические гайды для людей, которые живут, работают или учатся за границей. Здесь описано, как Редакция {b} выбирает темы, проверяет факты и исправляет ошибки.",
    "## Кто готовит материалы",
    "Все тексты выходят от имени «Редакция {b}» (Editorial Team). Редакция отвечает за каждый опубликованный материал коллективно.",
    "## Выбор тем",
    "Мы пишем о том, что влияет на повседневную жизнь иностранцев в стране: визы и сроки пребывания, документы, медицина и экстренная помощь, жильё, транспорт, банки, налоги, цены, безопасность и крупные политические события. Сенсации ради кликов мы не публикуем.",
    "## Источники и проверка",
    "- Основа каждого материала — первоисточники: сайты государственных органов, законы и постановления, официальные заявления, крупные информационные агентства и местные СМИ.",
    "- Цифры, даты, суммы и сроки мы сверяем с первоисточником. Если источники расходятся, мы прямо пишем об этом.",
    "- Под каждым материалом есть блок «Источники» со ссылками.",
    "- Мы пишем своими словами и не копируем чужие тексты.",
    "## Как мы используем автоматизацию",
    "При подготовке материалов редакция пользуется программными инструментами: для поиска источников, перевода и черновиков. Каждый текст перед публикацией проверяет редакция; за факты отвечаем мы, а не инструменты.",
    "## Практические гайды",
    "Гайды о визах, медицине, документах и правах — это общая справочная информация, а не юридическая или медицинская консультация. В гайдах указана дата проверки; при важных изменениях правил мы обновляем текст и дату.",
    "## Исправления",
    "Заметили ошибку? Напишите на {email_addr} или через страницу «Контакты» и приложите ссылку на материал. Существенные исправления мы отмечаем в тексте.",
    "## Реклама и независимость",
    "Реклама и партнёрские ссылки не влияют на выбор тем и выводы. Подробнее — на странице «Реклама»."]),
  "en": ("Editorial policy", "", [
    "Last updated: 6 December 2026.",
    "{b} publishes news and practical guides for people who live, work or study abroad. This page explains how the {b} Editorial Team chooses topics, checks facts and corrects mistakes.",
    "## Who writes our stories",
    "All stories are published under the name of the {b} Editorial Team, which takes collective responsibility for everything we publish.",
    "## Choosing topics",
    "We cover what affects foreigners' everyday life in a country: visas and permitted stay, documents, healthcare and emergency help, housing, transport, banking, taxes, prices, safety and major political events. We do not publish sensational stories for clicks.",
    "## Sources and fact-checking",
    "- Every story is based on primary sources: government websites, laws and regulations, official statements, major news agencies and local media.",
    "- Figures, dates, amounts and deadlines are checked against the primary source. Where sources disagree, we say so.",
    "- Every story ends with a Sources box with links.",
    "- We write in our own words and do not copy other publications.",
    "## How we use automation",
    "The editorial team uses software tools to find sources, translate and draft. Every text is reviewed by the editorial team before publication; we, not the tools, are responsible for the facts.",
    "## Practical guides",
    "Guides on visas, healthcare, documents and rights are general information, not legal or medical advice. Each guide shows when it was checked; when rules change we update the text and the date.",
    "## Corrections",
    "Spotted a mistake? Write to {email_addr} or use the Contact page and include a link to the story. Significant corrections are noted in the text.",
    "## Advertising and independence",
    "Advertising and partner links do not influence our topics or conclusions. See the Advertising page for details."])},
 "terms": {
  "ru": ("Условия использования", "", [
    "Последнее обновление: 6 декабря 2026 года.",
    "Пользуясь сайтом {b} (outposttimes.com), вы соглашаетесь с этими условиями.",
    "## Информация на сайте",
    "Материалы {b} носят информационный характер и не являются юридической, налоговой, медицинской или иммиграционной консультацией. Правила в разных странах меняются; перед важными решениями проверяйте информацию в официальных органах или у лицензированных специалистов.",
    "## Авторские права",
    "Тексты, иллюстрации и оформление сайта принадлежат {b}, если не указано иное. Фотографии используются по лицензиям, указанным у снимков. Цитирование с активной ссылкой на материал разрешено; полное копирование без согласия редакции — нет.",
    "## Ссылки на другие сайты",
    "Мы ссылаемся на источники и сторонние сайты. Мы не отвечаем за их содержание, доступность и политику конфиденциальности.",
    "## Реклама",
    "На сайте может показываться реклама, в том числе Google AdSense. Объявления помечены и не являются рекомендацией редакции.",
    "## Ограничение ответственности",
    "Мы стараемся поддерживать точность материалов, но не гарантируем отсутствие ошибок и не отвечаем за решения, принятые только на основании информации с сайта.",
    "## Изменения условий",
    "Мы можем обновлять эти условия. Дата последнего обновления указана вверху страницы. Вопросы: {email_addr}."]),
  "en": ("Terms of use", "", [
    "Last updated: 6 December 2026.",
    "By using {b} (outposttimes.com) you agree to these terms.",
    "## Information on this site",
    "{b} content is for general information and is not legal, tax, medical or immigration advice. Rules differ between countries and change; check with the official authorities or licensed professionals before making important decisions.",
    "## Copyright",
    "Texts, graphics and site design belong to {b} unless stated otherwise. Photographs are used under the licences shown with them. Quoting with a link to the story is welcome; republishing in full without the editorial team's permission is not.",
    "## Links to other websites",
    "We link to sources and third-party websites. We are not responsible for their content, availability or privacy practices.",
    "## Advertising",
    "The site may show advertising, including Google AdSense. Ads are labelled and are not editorial recommendations.",
    "## Limitation of liability",
    "We work to keep our stories accurate but cannot guarantee they are free of errors and are not liable for decisions made solely on the basis of information on this site.",
    "## Changes",
    "We may update these terms. The date of the latest update is shown at the top of this page. Questions: {email_addr}."])},
 "cookies": {
  "ru": ("Политика cookie", "", [
    "Последнее обновление: 6 декабря 2026 года.",
    "Здесь описано, какие файлы cookie и похожие технологии использует {b} и как ими управлять.",
    "## Что такое cookie",
    "Cookie — небольшие файлы, которые сайт сохраняет в браузере. Они помогают считать посещения и показывать рекламу.",
    "## Какие cookie мы используем",
    "- Необходимые: запоминают ваш выбор в строке согласия (хранится в localStorage браузера).",
    "- Аналитика: Google Analytics 4. Cookie включаются только после нажатия «Принять». До этого Google может получать анонимные сигналы без cookie (Consent Mode).",
    "- Реклама: Google AdSense и его партнёры могут использовать cookie для показа и измерения рекламы. Без согласия показывается неперсонализированная реклама.",
    "## Как изменить выбор",
    "Нажмите «Настройки cookie» внизу любой страницы и выберите «Принять» или «Отклонить». Также можно удалить cookie в настройках браузера. Отказаться от персонализированной рекламы Google можно на adssettings.google.com.",
    "## Подробнее",
    "Как мы обращаемся с данными, описано в «Политике конфиденциальности». Вопросы: {email_addr}."]),
  "en": ("Cookie policy", "", [
    "Last updated: 6 December 2026.",
    "This page explains which cookies and similar technologies {b} uses and how to control them.",
    "## What cookies are",
    "Cookies are small files a website stores in your browser. They help count visits and serve advertising.",
    "## Cookies we use",
    "- Necessary: remember your choice in the consent strip (stored in your browser's localStorage).",
    "- Analytics: Google Analytics 4. Cookies are set only after you press Accept. Before that, Google may receive anonymous cookieless pings (Consent Mode).",
    "- Advertising: Google AdSense and its partners may use cookies to serve and measure ads. Without consent, non-personalised ads are shown.",
    "## Changing your choice",
    "Use Cookie settings at the bottom of any page and choose Accept or Reject. You can also delete cookies in your browser settings, and opt out of personalised Google ads at adssettings.google.com.",
    "## More information",
    "How we handle data is described in our Privacy policy. Questions: {email_addr}."])},
 "advertising": {
  "ru": ("Реклама и партнёрские ссылки", "", [
    "Последнее обновление: 6 декабря 2026 года.",
    "{b} — бесплатное издание. Работу редакции поддерживает реклама.",
    "## Как устроена реклама",
    "- На сайте может показываться реклама Google AdSense. Объявления подбирает Google; редакция не выбирает конкретных рекламодателей.",
    "- Рекламные блоки визуально отделены от текста и помечены.",
    "- Реклама не показывается на служебных страницах (политики, контакты).",
    "## Партнёрские ссылки",
    "В некоторых гайдах могут быть партнёрские ссылки на сервисы (например, бронирование или связь). Если вы что-то покупаете по такой ссылке, мы можем получить комиссию; цена для вас не меняется. Такие ссылки помечены.",
    "## Независимость",
    "Рекламодатели и партнёры не влияют на темы, содержание и выводы материалов. Платных статей без пометки мы не публикуем.",
    "## Сотрудничество",
    "Предложения о сотрудничестве присылайте на {email_addr}."]),
  "en": ("Advertising and affiliate links", "", [
    "Last updated: 6 December 2026.",
    "{b} is free to read. Advertising supports the editorial team's work.",
    "## How advertising works",
    "- The site may show Google AdSense ads. Google selects the ads; the editorial team does not choose individual advertisers.",
    "- Ad units are visually separated from the text and labelled.",
    "- Ads are not shown on service pages (policies, contact).",
    "## Affiliate links",
    "Some guides may contain affiliate links to services (for example bookings or mobile data). If you buy through such a link we may earn a commission at no extra cost to you. These links are labelled.",
    "## Independence",
    "Advertisers and partners do not influence our topics, content or conclusions. We do not publish unlabelled paid content.",
    "## Partnerships",
    "Send partnership proposals to {email_addr}."])},

}

def build_static(key, l):
    title, _, paras = STATIC[key][l]
    email = CFG.get("contact_email")
    if email:
        em = ("Электронная почта редакции: " if l == "ru" else "Editorial email: ") + email
    else:
        em = ("Адрес электронной почты редакции появится здесь в ближайшее время." if l == "ru" else "Our editorial email address will be published here shortly.")
    paras = [p.replace("{b}", brand(l)).replace("{email}", em).replace("{email_addr}", email or "") for p in paras]
    path = f"/{l}/{key}/"
    desc = (paras[1] if paras[0].startswith(("Последнее обновление", "Last updated")) else paras[0])[:155] if key != "privacy" else (f"Политика конфиденциальности сайта {brand(l)}: cookie, аналитика, реклама Google AdSense и ваши права." if l=="ru" else f"{brand(l)} privacy policy: cookies, analytics, Google AdSense advertising and your rights.")
    crumbs = [(brand(l), f"/{l}/"), (title, path)]
    body = f'<div class="crumbs"><a href="{href(f"/{l}/")}">{T[l]["home"]}</a> › {E(title)}</div><article><h1>{E(title)}</h1>{render_body(paras)}</article>'
    if email: body = body.replace(E(email), f'<a href="mailto:{E(email)}">{E(email)}</a>')
    ld = [org_ld(l), crumbs_ld(crumbs)]
    if key == "about":
        ld.append({"@type": "AboutPage", "name": title, "url": url(path), "inLanguage": l, "about": {"@id": url("/#org")}})
    elif key == "contacts":
        cp = {"@type": "ContactPage", "name": title, "url": url(path), "inLanguage": l}
        if email:
            cp["email"] = email
            cp["contactPoint"] = {"@type": "ContactPoint", "contactType": "editorial", "email": email}
        ld.append(cp)
    else:
        ld.append({"@type": "WebPage", "name": title, "url": url(path), "inLanguage": l})
    kw = {"about": ("о редакции, редакционная политика, " + brand(l)) if l=="ru" else ("about us, editorial policy, " + brand(l)),
          "contacts": ("контакты, связаться с редакцией, " + brand(l)) if l=="ru" else ("contact, editorial team, " + brand(l)),
          "privacy": ("политика конфиденциальности, cookie, " + brand(l)) if l=="ru" else ("privacy policy, cookies, " + brand(l)),
          "editorial-policy": ("редакционная политика, проверка фактов, исправления, источники, " + brand(l)) if l=="ru" else ("editorial policy, fact-checking, corrections, sources, " + brand(l)),
          "terms": ("условия использования, авторские права, ответственность, " + brand(l)) if l=="ru" else ("terms of use, copyright, liability, " + brand(l)),
          "cookies": ("политика cookie, файлы cookie, Google Analytics, AdSense, согласие, " + brand(l)) if l=="ru" else ("cookie policy, cookies, Google Analytics, AdSense, consent, " + brand(l)),
          "advertising": ("реклама, партнёрские ссылки, AdSense, независимость редакции, " + brand(l)) if l=="ru" else ("advertising, affiliate links, AdSense, editorial independence, " + brand(l))}[key]
    write(path, page(l, path, title, desc, kw, body, ld))

def rss_pubdate(d):
    return datetime.datetime.fromisoformat(d + "T09:00:00+02:00").strftime("%a, %d %b %Y %H:%M:%S +0200")

def rss_items(arts, l):
    out = []
    for a in arts:
        img = art_image(a)
        content = render_body(a[l]["body"])
        out.append(
            f"<item><title>{E(a[l]['title'])}</title>"
            f"<link>{url(art_path(a, l))}</link>"
            f'<guid isPermaLink="true">{url(art_path(a, l))}</guid>'
            f"<pubDate>{rss_pubdate(a['date'])}</pubDate>"
            f"<category>{E(COUNTRIES[a['country']][l])}</category>"
            f"<dc:creator>{E(brand(l))} — {E(T[l]['team'])}</dc:creator>"
            f"<description>{E(a[l]['desc'])}</description>"
            f"<content:encoded><![CDATA[{content}]]></content:encoded>"
            f'<enclosure url="{img}" type="image/jpeg" length="0"/>'
            f'<media:content url="{img}" medium="image" type="image/jpeg"/>'
            f"</item>"
        )
    return "".join(out)

def write_rss(path, title, link, self_href, desc, lang, items):
    now = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=2))).strftime("%a, %d %b %Y %H:%M:%S +0200")
    email = (CFG.get("contact_email") or "").strip()
    managing = (f"<managingEditor>{E(email)} (editorial)</managingEditor>"
                f"<webMaster>{E(email)} (webmaster)</webMaster>") if email else ""
    write(path, (
        '<?xml version="1.0" encoding="UTF-8"?>'
        '<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom" '
        'xmlns:content="http://purl.org/rss/1.0/modules/content/" '
        'xmlns:dc="http://purl.org/dc/elements/1.1/" '
        'xmlns:media="http://search.yahoo.com/mrss/">'
        f"<channel><title>{E(title)}</title><link>{link}</link>"
        f'<atom:link href="{self_href}" rel="self" type="application/rss+xml"/>'
        f"<description>{E(desc)}</description><language>{lang}</language>"
        f"<lastBuildDate>{now}</lastBuildDate>{managing}"
        f"<image><url>{url('/assets/og.png')}</url><title>{E(title)}</title><link>{link}</link></image>"
        f"{items}</channel></rss>"
    ))

def rss(l):
    write_rss(f"/{l}/rss.xml", brand(l), url(f"/{l}/"), url(f"/{l}/rss.xml"), CFG["tagline"][l], l, rss_items(ARTS, l))
    news = [a for a in ARTS if a["type"] == "news"]
    ntitle = f"{brand(l)}: news" if l == "en" else f"{brand(l)}: новости"
    write_rss(f"/{l}/news.xml", ntitle, url(f"/{l}/"), url(f"/{l}/news.xml"), CFG["tagline"][l], l, rss_items(news, l))

def rss_root():
    """Language-neutral feed for aggregators; English news first, then the rest."""
    news_en = [a for a in ARTS if a["type"] == "news"]
    write_rss("/rss.xml", brand("en"), url("/"), url("/rss.xml"), CFG["tagline"]["en"], "en", rss_items(news_en, "en"))
    write_rss("/news.xml", f"{brand('en')}: news", url("/en/"), url("/news.xml"), CFG["tagline"]["en"], "en", rss_items(news_en, "en"))

def sitemaps(paths):
    def alt(p):
        if p == "/":
            return (
                f'<xhtml:link rel="alternate" hreflang="x-default" href="{url("/")}"/>'
                f'<xhtml:link rel="alternate" hreflang="ru" href="{url("/ru/")}"/>'
                f'<xhtml:link rel="alternate" hreflang="en" href="{url("/en/")}"/>'
            )
        for l in LANGS:
            if p.startswith(f"/{l}/"):
                o = "en" if l == "ru" else "ru"
                en_p = p if l == "en" else p.replace(f"/{l}/", "/en/", 1)
                return (f'<xhtml:link rel="alternate" hreflang="{l}" href="{url(p)}"/><xhtml:link rel="alternate" hreflang="{o}" href="{url(p.replace(f"/{l}/", f"/{o}/", 1))}"/>'
                        f'<xhtml:link rel="alternate" hreflang="x-default" href="{url(en_p)}"/>')
        if p.startswith("/hi/india/"):
            slug = p.strip("/").split("/")[-1]
            return (f'<xhtml:link rel="alternate" hreflang="hi" href="{url(p)}"/>'
                    f'<xhtml:link rel="alternate" hreflang="en" href="{url("/en/india/" + slug + "/")}"/>'
                    f'<xhtml:link rel="alternate" hreflang="ru" href="{url("/ru/india/" + slug + "/")}"/>'
                    f'<xhtml:link rel="alternate" hreflang="x-default" href="{url("/en/india/" + slug + "/")}"/>')
        if p.startswith("/hi/"):
            return (f'<xhtml:link rel="alternate" hreflang="en" href="{url(p)}"/>'
                    f'<xhtml:link rel="alternate" hreflang="hi" href="{url(p)}"/>'
                    f'<xhtml:link rel="alternate" hreflang="x-default" href="{url(p)}"/>')
        if p.startswith("/ja/"):
            return (f'<xhtml:link rel="alternate" hreflang="ja" href="{url(p)}"/>'
                    f'<xhtml:link rel="alternate" hreflang="x-default" href="{url(p)}"/>')
        return ""
    body = "".join(f"<url><loc>{url(p)}</loc><lastmod>{lm}</lastmod>{alt(p)}</url>" for p, lm in paths)
    write("/sitemap.xml", f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">{body}</urlset>')
    cutoff = (datetime.date.today() - datetime.timedelta(days=2)).isoformat()
    news = [a for a in ARTS if a["type"] == "news" and a["date"] >= cutoff]
    items = "".join(f"<url><loc>{url(art_path(a,l))}</loc><news:news><news:publication><news:name>{E(brand(l))}</news:name><news:language>{l}</news:language></news:publication><news:publication_date>{a['date']}T09:00:00{TZ}</news:publication_date><news:title>{E(a[l]['title'])}</news:title></news:news></url>" for a in news for l in LANGS)
    write("/news-sitemap.xml", f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:news="http://www.google.com/schemas/sitemap-news/0.9">{items}</urlset>')
    write("/robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {url('/sitemap.xml')}\nSitemap: {url('/news-sitemap.xml')}\n")

    ac = (CFG.get("adsense_client") or "").strip()
    if ac.startswith("ca-pub-"):
        write("/ads.txt", f"google.com, {ac[3:]}, DIRECT, f08c47fec0942fa0\n")

def root_pages():
    """Language-neutral, indexable site root. No auto-redirect (Google rejected the old chooser)."""
    b = brand("en")
    desc = f"{CFG['tagline']['ru']}. {CFG['tagline']['en']}."
    keywords = (
        "Outpost Times, world news, international news, Africa, South Africa, Cape Town, "
        "новости, международные новости, Африка, ЮАР, Кейптаун, мировые новости"
    )
    world_news = [a for a in ARTS if a.get("country") == "world" and a.get("type") == "news"]
    headlines = []
    for a in world_news:
        ru_t = "Мир в 2027" if a.get("special") else a["ru"]["title"]
        en_t = "The World in 2027" if a.get("special") else a["en"]["title"]
        headlines.append(
            "<li>"
            f'<a href="{href(art_path(a, "ru"))}" lang="ru">{E(ru_t)}</a>'
            '<span class="sep"> · </span>'
            f'<a href="{href(art_path(a, "en"))}" lang="en">{E(en_t)}</a>'
            f'<small>{E(a["date"])}</small>'
            "</li>"
        )
    news_html = "<ul class=\"headlines\">" + "".join(headlines) + "</ul>" if headlines else ""
    langs = (
        f'<p class="langs"><a href="{href("/ru/")}" hreflang="ru" lang="ru">RU</a>'
        f'<a href="{href("/en/")}" hreflang="en" lang="en">EN</a></p>'
    )
    countries = "".join(
        f'<span><a href="{href(f"/ru/{s}/")}">{c["flag"]} {E(c["ru"])}</a>'
        f'<span class="sep"> / </span>'
        f'<a href="{href(f"/en/{s}/")}">{E(c["en"])}</a></span>'
        for s, c in COUNTRIES.items()
    )
    ld = {
        "@context": "https://schema.org",
        "@type": "WebPage",
        "name": b,
        "url": url("/"),
        "inLanguage": ["ru", "en"],
        "description": desc,
        "isPartOf": {"@type": "WebSite", "name": b, "url": url("/"), "inLanguage": ["ru", "en"]},
        "publisher": {"@id": url("/#org")},
    }
    ogimg = url("/assets/og.png")
    write("/index.html", f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(b)}</title><meta name="description" content="{E(desc)}"><meta name="keywords" content="{E(keywords)}">{verif_meta()}
<meta name="robots" content="{ROBOTS_INDEX}">
<link rel="canonical" href="{url("/")}">
<link rel="alternate" hreflang="ru" href="{url("/ru/")}">
<link rel="alternate" hreflang="en" href="{url("/en/")}">
<link rel="alternate" hreflang="x-default" href="{url("/")}">
<link rel="alternate" type="application/rss+xml" title="{E(b)}" href="{url('/rss.xml')}">
<link rel="alternate" type="application/rss+xml" title="{E(b)} news" href="{url('/news.xml')}">
<meta property="og:type" content="website"><meta property="og:title" content="{E(b)}"><meta property="og:description" content="{E(desc)}"><meta property="og:url" content="{url("/")}"><meta property="og:site_name" content="{E(b)}"><meta property="og:image" content="{ogimg}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="{E(b)}"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{E(b)}"><meta name="twitter:description" content="{E(desc)}"><meta name="twitter:image" content="{ogimg}">
{icon_links()}
<style>body{{margin:0;font:18px/1.55 -apple-system,Segoe UI,Roboto,Arial,sans-serif;color:#1b1f24;background:#fff}}
.w{{max-width:800px;margin:0 auto;padding:36px 16px 48px}}h1{{font-size:32px;margin:0 0 8px}}
.tag{{color:#5b6470;margin:0 0 18px}}a{{color:#0b5cad;text-decoration:none}}a:hover{{text-decoration:underline}}
.langs a{{display:inline-block;margin:0 10px 0 0;border:1px solid #e6e8eb;border-radius:20px;padding:6px 16px;font-weight:700}}
h2{{font-size:20px;margin:28px 0 10px}}.headlines{{list-style:none;padding:0;margin:0}}
.headlines li{{border-top:1px solid #e6e8eb;padding:10px 0}}.headlines small{{display:block;color:#5b6470;font-size:13px;margin-top:2px}}
.sep{{color:#9aa3ad}}.ctry{{display:flex;flex-wrap:wrap;gap:8px 14px;margin:8px 0 0;font-size:15px}}
{CONSENT_CSS}</style>
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>{ga_snippet()}{adsense_snippet()}</head>
<body><div class="w">
<h1>{E(b)}</h1>
<p class="tag">{E(CFG["tagline"]["ru"])}<br>{E(CFG["tagline"]["en"])}</p>
{langs}
<h2>Мировые новости / World news</h2>
{news_html}
<h2>Разделы / Sections</h2>
<div class="ctry">{countries}</div>
<p class="ctry" style="margin-top:28px;font-size:14px">{"".join(f'<a href="{href(f"/en/{k}/")}">{E(STATIC[k]["en"][0])}</a>' for k in STATIC)}</p>
<p class="ctry" style="font-size:14px">{"".join(f'<a href="{href(f"/ru/{k}/")}" lang="ru">{E(STATIC[k]["ru"][0])}</a>' for k in STATIC)}</p>
</div>{consent_banner("both")}</body></html>""")
    # Old project-site paths (/outpost-times/...) from the github.io era: real redirect pages + a 404 catch-all.
    for _old, _new, _lbl in (("/outpost-times/", "/", "Outpost Times"), ("/outpost-times/en/", "/en/", "Outpost Times (EN)"), ("/outpost-times/ru/", "/ru/", "Outpost Times (RU)")):
        _dest = url(_new)
        write(_old, f'<!doctype html><html lang="{"ru" if _new == "/ru/" else "en"}"><head><meta charset="utf-8"><title>{_lbl}</title>'
                    f'<meta name="robots" content="noindex,follow"><link rel="canonical" href="{_dest}">'
                    f'<meta http-equiv="refresh" content="0; url={_dest}"><meta name="viewport" content="width=device-width,initial-scale=1"></head>'
                    f'<body><p><a href="{_dest}">{_lbl}</a></p></body></html>')
    _catch = ("<script>(function(){var p=location.pathname;if(p==='/outpost-times'||p.indexOf('/outpost-times/')===0){"
              "location.replace(p.replace(/^\\/outpost-times\\/?/,'/')+location.search+location.hash);}})();</script>")
    write("/404.html", f'<!doctype html><html><head><meta charset="utf-8"><meta name="robots" content="noindex">{_catch}<title>404</title>{ga_snippet()}{adsense_snippet()}</head><body style="font:18px Arial;text-align:center;padding:60px"><h1>404</h1><p><a href="{href("/ru/")}">{E(brand("ru"))}</a> · <a href="{href("/en/")}">{E(brand("en"))}</a></p></body></html>')
    gf = CFG.get("google_verification_file")
    if gf: open(os.path.join(OUT, gf), "w").write(f"google-site-verification: {gf}\n")
    ik = CFG.get("indexnow_key")
    if ik: open(os.path.join(OUT, ik + ".txt"), "w").write(ik)
    os.makedirs(os.path.join(OUT, "assets"), exist_ok=True)
    publish_brand_assets()
    open(os.path.join(OUT, ".nojekyll"), "w").write("")
    host = urlparse(BASE).netloc
    cname = os.path.join(OUT, "CNAME")
    if not host.endswith("github.io"): open(cname, "w").write(host + "\n")
    elif os.path.exists(cname): os.remove(cname)

def publish_brand_assets():
    """Copy the stamp logo, favicons and OG card; watermark article images."""
    import watermark
    watermark.run()
    dest = os.path.join(OUT, "assets")
    os.makedirs(dest, exist_ok=True)
    src = os.path.join(ROOT, "assets")
    names = [
        "logo.png", "logo-white.png",
        "favicon-16.png", "favicon-32.png", "favicon.ico",
        "apple-touch-icon.png", "icon-192.png", "icon-512.png", "og.png",
    ]
    for n in names:
        p = os.path.join(src, n)
        if os.path.exists(p):
            shutil.copy2(p, os.path.join(dest, n))
    old_svg = os.path.join(dest, "favicon.svg")
    if os.path.exists(old_svg):
        os.remove(old_svg)
    man = {
        "name": brand("en"),
        "short_name": "Outpost Times",
        "description": CFG["tagline"]["en"],
        "start_url": href("/") or "/",
        "display": "browser",
        "background_color": "#FFF9ED",
        "theme_color": "#C35646",
        "icons": [
            {"src": href("/assets/icon-192.png"), "sizes": "192x192", "type": "image/png"},
            {"src": href("/assets/icon-512.png"), "sizes": "512x512", "type": "image/png"},
        ],
    }
    open(os.path.join(dest, "site.webmanifest"), "w", encoding="utf-8").write(
        json.dumps(man, ensure_ascii=False, indent=2)
    )

def _check_sponsored_partner_links(out_dir):
    """Every Armenia Sacra <a> must carry rel=sponsored (Kelli, 17 Dec 2026)."""
    bad = []
    tag_re = re.compile(r"<a\b[^>]*>", re.I)
    for root, dirs, files in os.walk(out_dir):
        if "scores" in dirs:
            dirs.remove("scores")
        for fn in files:
            if not fn.endswith((".html", ".xml")):
                continue
            fp = os.path.join(root, fn)
            text = open(fp, encoding="utf-8", errors="replace").read()
            if "armenia-sacra.com" not in text:
                continue
            for tag in tag_re.findall(text):
                if "armenia-sacra.com" in tag and "sponsored" not in tag.lower():
                    bad.append(fp + " :: " + tag[:180])
    if bad:
        raise SystemExit("Armenia Sacra link missing rel=sponsored:\n" + "\n".join(bad[:20]))

def main():

    directory.B = sys.modules[__name__]
    if os.path.exists(OUT):
        for f in os.listdir(OUT):
            if f == "assets": continue
            p = os.path.join(OUT, f); shutil.rmtree(p) if os.path.isdir(p) else os.remove(p)
    paths = []
    for l in LANGS:
        build_home(l); paths.append((f"/{l}/", NOW))
        for s in COUNTRIES: build_country(s, l); paths.append((f"/{l}/{s}/", NOW))
        for _r in regions.REGIONS: paths.append((regions.build(sys.modules[__name__], _r, l), NOW))
        build_ct_hub(l); paths.append((CT_PATH(l), NOW))
        for ck in CITY: build_city_hub(l, ck); paths.append((CITY[ck]["path"](l), NOW))
        for a in ARTS:
            assert wordcount(a, l) >= (200 if a["country"] == "world" else 300), (a["slug"], l, wordcount(a, l))
            build_article(a, l); paths.append((art_path(a, l), a["date"]))
        for k in STATIC: build_static(k, l); paths.append((f"/{l}/{k}/", NOW))
        rss(l)
    rss_root()
    for s_ in AFRICA_NEW + ["south-africa"] + [x for x in SECTIONS if x in COUNTRIES]:
        for l in LANGS:
            cas = [a for a in ARTS if a["country"] == s_]
            write_rss(f"/{l}/{s_}/rss.xml", f"{brand(l)}: {COUNTRIES[s_][l]}", url(f"/{l}/{s_}/"), url(f"/{l}/{s_}/rss.xml"), COUNTRIES[s_]["intro_" + l], l, rss_items(cas, l))
    import ja_russian_lessons
    paths += ja_russian_lessons.build(sys.modules[__name__])
    import india_pages
    paths += india_pages.build(sys.modules[__name__])
    india_pages.polish(sys.modules[__name__])
    paths += directory.build_all(sys.modules[__name__])
    paths.insert(0, ("/", NOW))
    root_pages()
    # Stable lastmod: articles keep their date; hubs, static and directory pages that would
    # carry the build date keep the date of the last build in which their <main> text changed.
    import lastmod_state
    _lm = lastmod_state.LastmodStore(os.environ.get("LASTMOD_STATE") or os.path.join(ROOT, "lastmod-state.json"), NOW)
    paths = [(p_, _lm.date(p_, os.path.join(OUT, p_.lstrip("/"), "index.html")) if lm_ == NOW else lm_) for p_, lm_ in paths]
    _lm.save()
    sitemaps(paths)
    merges.write_stubs(sys.modules[__name__])
    sa = [(p, lm) for p, lm in paths if '/south-africa/' in p]
    write('/sitemap-south-africa.xml', '<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + ''.join(f'<url><loc>{url(p)}</loc><lastmod>{lm}</lastmod></url>' for p, lm in sa) + '</urlset>')
    af = [(p, lm) for p, lm in paths if any(f'/{x}/' in p for x in AFRICA_NEW)]
    write('/sitemap-africa.xml', '<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + ''.join(f'<url><loc>{url(p)}</loc><lastmod>{lm}</lastmod></url>' for p, lm in af) + '</urlset>')
    sec = [x for x in SECTIONS if x in COUNTRIES]
    for s_ in sec:
        cp = [(p, lm) for p, lm in paths if f'/{s_}/' in p or (s_ == 'japan' and p.startswith('/ja/')) or (s_ == 'india' and p.startswith('/hi/'))]
        write(f'/sitemap-{s_}.xml', '<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + ''.join(f'<url><loc>{url(p)}</loc><lastmod>{lm}</lastmod></url>' for p, lm in cp) + '</urlset>')
    rb = open(os.path.join(OUT, 'robots.txt')).read().rstrip('\n') + f"\nSitemap: {url('/sitemap-south-africa.xml')}\nSitemap: {url('/sitemap-africa.xml')}\n" + "".join(f"Sitemap: {url(f'/sitemap-{s_}.xml')}\n" for s_ in sec)
    open(os.path.join(OUT, 'robots.txt'), 'w').write(rb)
    # 17 Dec 2026 cleanup: noindex weak mass-generated pages and keep every noindex page out of all sitemaps.
    import noindex_cleanup
    noindex_cleanup.apply_noindex(OUT)
    noindex_cleanup.drop_noindex_from_sitemaps(OUT)
    _check_sponsored_partner_links(OUT)
    print(f"built {len(paths)} pages into {OUT}")
    for a in ARTS: print(a["slug"], wordcount(a, "ru"), wordcount(a, "en"))

if __name__ == "__main__":
    main()
