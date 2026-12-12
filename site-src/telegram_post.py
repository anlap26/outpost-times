# -*- coding: utf-8 -*-
"""Post new Outpost Times articles to regional Telegram channels.

Russian pages under /ru/south-africa/ and future /ru/<african-country>/,
plus Africa-related items in /ru/world/, go to @outposttimes_africa.
Russian pages under /ru/serbia/ go to @outposttimes_serbia.
Russian pages under /ru/brazil/ go to @outposttimes_brazil.
Russian pages under /ru/new-zealand/ go to @outposttimes_nz.
Russian pages under /ru/paraguay/ go to the Paraguay channel (private until the public username is set).
Directory category pages are posted as guides. Country hubs, the
directory hub, language homes and other index/rubric pages are skipped.

Each channel post has the title, a short lead, the site link, and two
inline buttons: «Читать на сайте» and «💬 Обсудить в чате».

Dedup state lives in site-src/content/telegram-posted.json. Editing a
page does not post it again. An item first seen more than 3 days after
its publication date is recorded without sending, unless --backfill is
set (used once to publish the existing archive).

A page is treated as live when it returns HTTP 200, is indexable, and
its canonical URL, <title> and <h1> match this article.

TELEGRAM_BOT_TOKEN is the repository secret (the same token as
@Cynews24_poster_bot). When it is missing this script logs a notice,
leaves the state file untouched and exits 0. DRY_RUN=1 (or --dry-run)
prints the messages and does not call Telegram or write state.
"""
from __future__ import annotations

import argparse
import datetime
import html
import json
import os
import re
import subprocess
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import uuid
from dataclasses import dataclass
from zoneinfo import ZoneInfo

SRC = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.normpath(os.path.join(SRC, ".."))
DEFAULT_STATE = os.path.join(SRC, "content", "telegram-posted.json")
SITE_JSON = os.path.join(SRC, "site.json")

# Ensure site-src is importable when the workflow runs from the repo root.
if SRC not in sys.path:
    sys.path.insert(0, SRC)

CHANNEL = "@outposttimes_africa"
CHANNEL_ID = -1005978389695
CHAT_ID = -1006079150622
CHAT_INVITE = "https://t.me/+MFThVBZKJWNlY2Fk"
SERBIA_CHANNEL = "@outposttimes_serbia"
SERBIA_CHANNEL_ID = -1005722895591
SERBIA_CHAT_ID = -1005849595139  # forum chat, not linked to the channel (Telegram forbids topics in linked groups)
BRAZIL_CHANNEL = "@outposttimes_brazil"
BRAZIL_CHANNEL_ID = -1005873864164
BRAZIL_CHAT_ID = -1005651318228  # forum chat @chat_outposttimes_brazil, not linked to the channel
NZ_CHANNEL = "@outposttimes_nz"
NZ_CHANNEL_ID = -1005967854263
NZ_CHAT_ID = -1005602737754  # unlinked forum; public username chat_outposttimes_nz later
PY_CHANNEL_ID = -1006058791275  # private until outposttimes_paraguay is set
PY_CHAT_ID = -1005875098033  # unlinked forum; public username chat_outposttimes_paraguay later
BTN_READ = "Читать на сайте"
BTN_CHAT = "💬 Обсудить в чате"
CAPTION_LIMIT = 1024
USER_AGENT = "outpost-times-telegram-poster"
GUIDES_SOCIAL_FROM = "2026-12-12"
COMMIT_MESSAGE = "Telegram: отмечены отправленные статьи [skip-social]"
PAUSE_SECONDS = 4  # 3–5 s between posts, within Telegram limits

NOTE = (
    "Paths already handled for the regional Telegram channels "
    "@outposttimes_africa, @outposttimes_serbia, @outposttimes_brazil, "
    "@outposttimes_nz and the Paraguay channel (Russian pages only). "
    "An entry means do not post again."
)

# Shared with build.py; keep in sync when a new African country section is added.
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

AFRICA_TEXT_RE = re.compile(
    r"африк|africa|\bюар\b|south[\s-]?africa|кейптаун|cape[\s-]?town|"
    r"йоханнесбург|johannesburg|претори|pretoria|кени[яи]|nairobi|\bkenya\b|"
    r"египет|cairo|\begypt\b|марокк|morocco|marrakech|casablanca|"
    r"танзани|tanzania|занзибар|zanzibar|нигери|nigeria|\bгана\b|\bghana\b|"
    r"эфиоп|ethiopia|руанд|rwanda|намиби|namibia|ботсван|botswana|"
    r"зимбабв|zimbabwe|мозамбик|mozambique|маврикий|mauritius|"
    r"сейшел|seychelles|тунис|\btunisia\b|алжир|\balgeria\b|мадагаскар|madagascar",
    re.I,
)

# First matching rule wins. More specific topics come before the Cape Town fallback.
TOPIC_RULES = [
    # Thematic topics first, then city/country fallbacks.
    (re.compile(r"виз[аыеу]|внж|паспорт|консульств|\beta\b|e-?visa|\bvisa\b|документ", re.I), 10),
    (re.compile(r"жиль[её]|аренд(?!а авто)|квартир|\brent\b|housing|\barenda\b|property-prices|cost-of-living", re.I), 11),
    (re.compile(r"работ|бизнес|кочевник|nomad|remote-work|remote work", re.I), 12),
    (re.compile(r"медици|больниц|аптек|врач|здрав|hospital|pharmac|\bapteki\b|\bvrachi\b", re.I), 13),
    (re.compile(r"школ|детск|сады|образован|\bschool\b|\bshkoly\b", re.I), 14),
    (re.compile(r"транспорт|водитель|прав[ао]|аренда авто|driving|licence|myciti|uslugi-transport", re.I), 15),
    (re.compile(r"банк|\bранд\b|карт[аыу]|деньг|валют|\bbanki\b|\bdengi\b", re.I), 16),
    (re.compile(r"барахолк|куплю|продам", re.I), 17),
    (re.compile(r"йоханнесбург|претори|johannesburg|pretoria", re.I), 5),
    (re.compile(r"кени[яи]|nairobi|\bkenya\b", re.I), 6),
    (re.compile(r"египет|cairo|\begypt\b", re.I), 7),
    (re.compile(r"марокк|morocco|marrakech|casablanca", re.I), 8),
    (re.compile(r"танзани|занзибар|tanzania|zanzibar", re.I), 9),
    (re.compile(r"кейптаун|cape[\s-]?town|бо-кап|bo-kaap|keptaun", re.I), 4),
]

_TITLE_RE = re.compile(r"<title[^>]*>(.*?)</title>", re.I | re.S)
_H1_RE = re.compile(r"<h1[^>]*>(.*?)</h1>", re.I | re.S)
_CANON_RE = re.compile(r"<link\b[^>]*\brel=[\"']canonical[\"'][^>]*>", re.I)
_HREF_RE = re.compile(r"""href=["']([^"']+)["']""", re.I)


def env_flag(name: str) -> bool:
    return os.environ.get(name, "").strip().lower() in {"1", "true", "yes", "on"}


def cyprus_today() -> datetime.date:
    override = os.environ.get("TODAY")
    if override:
        return datetime.date.fromisoformat(override)
    return datetime.datetime.now(ZoneInfo("Asia/Nicosia")).date()


def utcnow() -> datetime.datetime:
    return datetime.datetime.now(datetime.timezone.utc).replace(microsecond=0)


def stamp(moment: datetime.datetime) -> str:
    return moment.astimezone(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def older_than_three_days(article_date: datetime.date, today: datetime.date) -> bool:
    return (today - article_date).days > 3


def escape_text(value: str) -> str:
    return value.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def escape_attr(value: str) -> str:
    return escape_text(value).replace('"', "&quot;")


def clip(text: str, room: int) -> str:
    if room <= 0 or not text:
        return ""
    if len(text) <= room:
        return text
    if room == 1:
        return "…"
    budget = room - 1
    cut = text[:budget].rstrip()
    space = cut.rfind(" ")
    if space >= budget // 2:
        cut = cut[:space].rstrip()
    if not cut:
        cut = text[:budget]
    return cut + "…"


def load_site() -> dict:
    with open(SITE_JSON, encoding="utf-8") as handle:
        return json.load(handle)


def site_base(cfg: dict | None = None) -> str:
    data = cfg if cfg is not None else load_site()
    return str(data.get("base_url") or "https://outposttimes.com").rstrip("/")


REGIONAL = {
    "serbia": (SERBIA_CHANNEL, SERBIA_CHAT_ID),
    "brazil": (BRAZIL_CHANNEL, BRAZIL_CHAT_ID),
    "new-zealand": (NZ_CHANNEL, NZ_CHAT_ID),
    "paraguay": (PY_CHANNEL_ID, PY_CHAT_ID),
}


def chat_invite(cfg: dict | None = None, slug: str = "africa") -> str:
    data = cfg if cfg is not None else load_site()
    chats = data.get("telegram_chats") or {}
    if slug in REGIONAL:
        chat = chats.get(slug) or {}
        return (chat.get("url") or "").strip()
    africa = chats.get("south-africa") or chats.get("africa") or {}
    return (africa.get("url") or CHAT_INVITE).strip() or CHAT_INVITE


def destination_for(item: "Item", cfg: dict | None = None) -> dict:
    """Channel, invite link and forum chat for an item's regional destination."""
    data = cfg if cfg is not None else load_site()
    chats = data.get("telegram_chats") or {}
    dest = getattr(item, "destination", "") or (
        item.country if item.country in REGIONAL else "africa"
    )
    if dest in REGIONAL:
        default_channel, default_chat = REGIONAL[dest]
        chat = chats.get(dest) or {}
        topics = chat.get("topics") or {}
        news_topic = topics.get("news")
        try:
            news_topic = int(news_topic) if news_topic not in (None, "") else None
        except (TypeError, ValueError):
            news_topic = None
        forum_id = chat.get("chat_id") or default_chat
        try:
            forum_id = int(forum_id) if forum_id not in (None, "") else default_chat
        except (TypeError, ValueError):
            forum_id = default_chat
        username = (chat.get("channel_username") or "").strip()
        channel_ref = username or chat.get("channel_id") or default_channel
        if isinstance(channel_ref, str):
            channel_ref = channel_ref.strip() or default_channel
        channel_url = (chat.get("channel_url") or "").strip()
        return {
            "name": dest,
            "channel": channel_ref,
            "channel_display": username or channel_url or str(channel_ref),
            "invite": (chat.get("url") or "").strip(),
            "forum_chat_id": forum_id,
            "news_topic_id": news_topic,
        }
    chat = chats.get("south-africa") or chats.get("africa") or {}
    return {
        "name": "africa",
        "channel": CHANNEL,
        "invite": (chat.get("url") or CHAT_INVITE).strip() or CHAT_INVITE,
        "forum_chat_id": CHAT_ID,
        "news_topic_id": None,
    }


def is_african_slug(slug: str, cfg: dict | None = None) -> bool:
    if not slug:
        return False
    if slug in AFRICAN_SLUGS:
        return True
    data = cfg or {}
    for country in data.get("countries") or []:
        if country.get("slug") == slug and (
            country.get("theme") == "warm-africa" or country.get("region") == "africa"
        ):
            return True
    return False


def is_africa_related_text(*parts: str) -> bool:
    blob = " ".join(p for p in parts if p)
    return bool(AFRICA_TEXT_RE.search(blob))


@dataclass(frozen=True)
class Item:
    key: str  # public path, e.g. /ru/south-africa/slug/
    date: datetime.date
    title: str
    lede: str
    image_key: str | None
    kind: str  # news, guide, qa, directory
    country: str
    slug: str
    topic_text: str
    destination: str = "africa"


def _text_join(block: dict) -> str:
    parts = [block.get("title") or "", block.get("desc") or "", block.get("keywords") or ""]
    body = block.get("body") or block.get("sections") or []
    if isinstance(body, list):
        parts.extend(str(p) for p in body)
    return " ".join(parts)


def collect_items(cfg: dict | None = None) -> list[Item]:
    """All Russian Africa and Serbia posts: articles, Q&A, guides, directory categories."""
    import theme
    from content import brazil, el_salvador, sa_directory, sa_guides_a, sa_guides_b
    from content import sa_guides_c, sa_guides_d, serbia, south_africa, world
    from content import cape_town, egypt, johannesburg, kenya, morocco, pretoria, tanzania
    from content import madagascar, guides_mg
    from content import guides_rs_a, guides_rs_b, guides_rs_c
    from content import guides_br_a, guides_br_b, guides_br_c
    from content import new_zealand, guides_nz_a, guides_nz_b, guides_nz_c, guides_nz_d
    from content import paraguay, b4_py_a, b4_py_b, b4_py_c
    from content import guides_dec12_ot  # Nedbank, Standard Bank, Serbia digital nomad (12 Dec 2026)

    cfg = cfg if cfg is not None else load_site()
    extras = [sa_guides_a.W, sa_guides_b.R, sa_guides_c.K, sa_guides_c.DL, sa_guides_d.C]
    articles = (
        serbia.ARTICLES
        + guides_rs_a.ARTICLES
        + guides_rs_b.ARTICLES
        + guides_rs_c.ARTICLES
        + brazil.ARTICLES
        + guides_br_a.ARTICLES
        + guides_br_b.ARTICLES
        + guides_br_c.ARTICLES
        + new_zealand.ARTICLES
        + guides_nz_a.ARTICLES
        + guides_nz_b.ARTICLES
        + guides_nz_c.ARTICLES
        + guides_nz_d.ARTICLES
        + paraguay.ARTICLES
        + b4_py_a.ARTICLES
        + b4_py_b.ARTICLES
        + b4_py_c.ARTICLES
        + el_salvador.ARTICLES
        + south_africa.ARTICLES
        + extras
        + cape_town.ARTICLES
        + johannesburg.ARTICLES
        + pretoria.ARTICLES
        + kenya.ARTICLES
        + egypt.ARTICLES
        + morocco.ARTICLES
        + tanzania.ARTICLES
        + madagascar.ARTICLES
        + guides_mg.ARTICLES
        + world.ARTICLES
        + guides_dec12_ot.ARTICLES
    )
    # Guides from 12 Dec 2026 on (Kelli): every guide module is picked up, so a
    # new guide file does not have to be registered here. Older guides stay as
    # they were (only the modules listed above).
    import importlib
    import pkgutil
    import content
    known = {id(a) for a in articles}
    seen = {(str(a.get("country") or ""), str(a.get("slug") or "")) for a in articles if isinstance(a, dict)}
    extra_guides: list[dict] = []
    for info in pkgutil.iter_modules(content.__path__):
        if info.name.startswith("_"):
            continue
        mod = importlib.import_module(f"content.{info.name}")
        candidates: list[dict] = [a for a in (getattr(mod, "ARTICLES", []) or []) if isinstance(a, dict)]
        for name in dir(mod):
            obj = getattr(mod, name)
            if isinstance(obj, dict) and {"slug", "country", "ru"} <= obj.keys():
                candidates.append(obj)
        for art in candidates:
            if id(art) in known or (art.get("type") or "news") == "news":
                continue
            if str(art.get("date") or "")[:10] < GUIDES_SOCIAL_FROM:
                continue
            key = (str(art.get("country") or ""), str(art.get("slug") or ""))
            if not key[0] or not key[1] or key in seen:
                continue
            seen.add(key)
            known.add(id(art))
            extra_guides.append(art)
    articles = list(articles) + extra_guides
    items: list[Item] = []
    for art in articles:
        country = art.get("country") or ""
        ru = art.get("ru") if isinstance(art.get("ru"), dict) else {}
        en = art.get("en") if isinstance(art.get("en"), dict) else {}
        if country == "world":
            # Title, description and keywords only — a passing mention in the body
            # (for example Morocco in a Gaza story) is not enough.
            head = " ".join(
                [
                    ru.get("title") or "",
                    ru.get("desc") or "",
                    ru.get("keywords") or "",
                    en.get("title") or "",
                    en.get("desc") or "",
                    en.get("keywords") or "",
                ]
            )
            if not is_africa_related_text(head):
                continue
            dest = "africa"
        elif is_african_slug(country, cfg):
            dest = "africa"
        elif country in REGIONAL:
            dest = country
        else:
            continue
        slug = art["slug"]
        path = f"/ru/{country}/{slug}/"
        title = " ".join((ru.get("title") or "").split())
        lede = " ".join((ru.get("desc") or "").split())
        if not title:
            continue
        items.append(
            Item(
                key=path,
                date=datetime.date.fromisoformat(str(art["date"])[:10]),
                title=title,
                lede=lede,
                image_key=theme.ART_IMG.get(slug),
                kind=art.get("type") or "news",
                country=country,
                slug=slug,
                topic_text=" ".join([path, title, lede, _text_join(ru)]),
                destination=dest,
            )
        )

    # Directory category pages (not the hub /spravochnik/).
    dir_date = datetime.date.fromisoformat(getattr(__import__("directory", fromlist=["MOD"]), "MOD"))
    for cat in sa_directory.CATS:
        ru = cat["ru"]
        slug = cat["slug"]
        path = f"/ru/south-africa/spravochnik/{slug}/"
        title = " ".join((ru.get("title") or ru.get("name") or "").split())
        lede = " ".join((ru.get("desc") or ru.get("intro") or "").split())
        if not title:
            continue
        items.append(
            Item(
                key=path,
                date=dir_date,
                title=title,
                lede=lede,
                image_key=(theme.DIR_IMG.get(slug) if theme.DIR_IMG.get(slug) else None),
                kind="directory",
                country="south-africa",
                slug=slug,
                topic_text=" ".join([path, title, lede, _text_join(ru)]),
            )
        )

    items.sort(key=lambda item: (item.date, item.key))
    keys = [item.key for item in items]
    dupes = sorted({key for key in keys if keys.count(key) > 1})
    if dupes:
        raise SystemExit(f"Duplicate Telegram post keys: {dupes}")
    return items


COUNTRY_TOPICS = {"kenya": 6, "egypt": 7, "morocco": 8, "tanzania": 9}
_CT_HEAD_RE = re.compile(r"кейптаун|cape[\s-]?town|keptaun", re.I)
_JNB_HEAD_RE = re.compile(r"йоханнесбург|претори|johannesburg|pretoria", re.I)


def topic_for(item: Item, cfg: dict | None = None) -> int | None:
    """Forum topic id for a short cross-post, or None when no rule fits.

    Serbia, Brazil, New Zealand and Paraguay items go to the «Новости» topic
    once its id is stored in site.json telegram_chats.<country>.topics.news.
    Until then nothing is cross-posted (the discussion group may not have topics yet).

    For Africa, new country sections go to their own topic (Kenya 6, Egypt 7,
    Morocco 8, Tanzania and Zanzibar 9) whatever the theme. Inside South Africa
    a page whose path, title or lede is about Cape Town goes to topic 4, and one
    about Johannesburg or Pretoria (and not Cape Town) to topic 5, ahead of the
    thematic topics. Body text is not used for these two checks.
    """
    dest = destination_for(item, cfg)
    if dest["name"] in REGIONAL:
        return dest.get("news_topic_id")
    if item.country in COUNTRY_TOPICS:
        return COUNTRY_TOPICS[item.country]
    if item.country == "south-africa":
        head = " ".join([item.key, item.title, item.lede])
        has_ct, has_jnb = _CT_HEAD_RE.search(head), _JNB_HEAD_RE.search(head)
        if has_jnb and not has_ct:
            return 5
        if has_ct:
            return 4
    blob = item.topic_text
    for pattern, topic_id in TOPIC_RULES:
        if pattern.search(blob):
            return topic_id
    return None


def visible_text(title: str, lede: str, url: str) -> str:
    parts = [p for p in (title, lede, url) if p]
    return "\n\n".join(parts)


def render_caption(title: str, lede: str, url: str) -> str:
    title = " ".join((title or "").split())
    lede = " ".join((lede or "").split())
    url = (url or "").strip()

    def pack(title_text: str, lede_text: str) -> int:
        return len(visible_text(title_text, lede_text, url))

    if pack(title, lede) > CAPTION_LIMIT:
        without_lede = pack(title, "")
        spare = CAPTION_LIMIT - without_lede - 2
        if spare >= 1 and lede:
            lede = clip(lede, spare)
        else:
            lede = ""
        if pack(title, lede) > CAPTION_LIMIT:
            lede = ""
            spare_title = CAPTION_LIMIT - (pack("", "") + 2)
            title = clip(title, max(spare_title, 1))
            while pack(title, "") > CAPTION_LIMIT and len(title) > 1:
                title = clip(title, len(title) - 1)
    if pack(title, lede) > CAPTION_LIMIT:
        raise RuntimeError("Telegram caption still exceeds 1024 characters")

    blocks = []
    if title:
        blocks.append(f"<b>{escape_text(title)}</b>")
    if lede:
        blocks.append(escape_text(lede))
    if url:
        blocks.append(escape_text(url))
    return "\n\n".join(blocks)


def inline_keyboard(url: str, invite: str) -> dict:
    row = []
    if url:
        row.append({"text": BTN_READ, "url": url})
    if invite:
        row.append({"text": BTN_CHAT, "url": invite})
    return {"inline_keyboard": [row]} if row else {"inline_keyboard": []}


def page_url(base: str, path: str) -> str:
    return base.rstrip("/") + path


def with_telegram_utm(url: str, path: str) -> str:
    """Article link as posted to Telegram: tagged so GA4 counts the visit as
    telegram / social even when the Telegram app sends no referrer."""
    if not url or "utm_source=" in url:
        return url
    parts = [p for p in (path or "").split("/") if p]
    campaign = urllib.parse.quote(parts[-1], safe="-_.~") if parts else ""
    sep = "&" if "?" in url else "?"
    tagged = f"{url}{sep}utm_source=telegram&utm_medium=social"
    if campaign:
        tagged += f"&utm_campaign={campaign}"
    return tagged


def image_url(base: str, key: str) -> str:
    return f"{base.rstrip('/')}/assets/img/{key}-og.jpg"


def build_post(item: Item, base: str, invite: str, channel: str | None = None) -> dict:
    url = page_url(base, item.key)
    link = with_telegram_utm(url, item.key)
    caption = render_caption(item.title, item.lede, link)
    markup = inline_keyboard(link, invite)
    post = {
        "method": "sendPhoto" if item.image_key else "sendMessage",
        "chat_id": channel or CHANNEL,
        "parse_mode": "HTML",
        "url": url,
        "reply_markup": markup,
    }
    if item.image_key:
        post["photo"] = image_url(base, item.image_key)
        post["caption"] = caption
    else:
        post["text"] = caption
        post["disable_web_page_preview"] = False
    return post


def build_topic_note(
    item: Item,
    base: str,
    topic_id: int,
    *,
    channel: str | None = None,
    chat_id: int | str | None = None,
) -> dict:
    url = page_url(base, item.key)
    link = with_telegram_utm(url, item.key)
    title = escape_text(item.title)
    channel_ref = str(channel or CHANNEL)
    text = f'📝 В канале: <a href="{escape_attr(link)}">{title}</a>\n{escape_text(channel_ref)}'
    return {
        "method": "sendMessage",
        "chat_id": CHAT_ID if chat_id is None else chat_id,
        "message_thread_id": topic_id,
        "parse_mode": "HTML",
        "text": text,
        "disable_web_page_preview": True,
        "url": url,
    }


def empty_state() -> dict:
    return {"note": NOTE, "posted": {}}


def load_state(path: str) -> dict:
    if not os.path.exists(path):
        return empty_state()
    with open(path, encoding="utf-8") as handle:
        data = json.load(handle)
    if not isinstance(data, dict) or not isinstance(data.get("posted"), dict):
        raise SystemExit(f"{path}: expected an object with a posted map")
    for key, record in data["posted"].items():
        if not isinstance(key, str) or not isinstance(record, dict):
            raise SystemExit(f"{path}: {key} must be an object")
        if not isinstance(record.get("status"), str) or not record["status"]:
            raise SystemExit(f"{path}: {key} must include status")
        if not isinstance(record.get("at"), str) or not record["at"]:
            raise SystemExit(f"{path}: {key} must include at")
    if "note" not in data:
        data["note"] = NOTE
    return data


def serialize(state: dict) -> str:
    return json.dumps(state, ensure_ascii=False, indent=2, sort_keys=True) + "\n"


def save_state(path: str, state: dict) -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    temporary = path + ".tmp"
    with open(temporary, "w", encoding="utf-8") as handle:
        handle.write(serialize(state))
    os.replace(temporary, path)


def is_marked(state: dict, key: str) -> bool:
    return key in state.get("posted", {})


def mark(state: dict, key: str, status: str, moment: datetime.datetime, message_id: str = "") -> None:
    entry = state.setdefault("posted", {})
    if key not in entry:
        record = {"at": stamp(moment), "status": status}
        if message_id:
            record["message_id"] = str(message_id)
        entry[key] = record


@dataclass(frozen=True)
class Action:
    kind: str  # send, stale
    item: Item


def plan(items: list[Item], state: dict, today: datetime.date, backfill: bool) -> list[Action]:
    actions = []
    for item in items:
        if is_marked(state, item.key):
            continue
        if not backfill and older_than_three_days(item.date, today):
            actions.append(Action("stale", item))
        else:
            actions.append(Action("send", item))
    return actions


def plain_fragment(fragment: str) -> str:
    text = re.sub(r"<[^>]+>", "", fragment)
    return " ".join(html.unescape(text).split())


def canonical_path(value: str) -> str:
    text = html.unescape(value).strip()
    text = text.split("#", 1)[0].split("?", 1)[0].strip()
    if "://" in text:
        rest = text.split("://", 1)[1]
        slash = rest.find("/")
        text = rest[slash:] if slash >= 0 else "/"
    if not text.startswith("/"):
        text = "/" + text
    if len(text) > 1 and not text.endswith("/"):
        text += "/"
    return text


def page_mismatch(body: bytes, path: str, title: str, brand: str = "Outpost Times") -> str:
    text = body.decode("utf-8", errors="replace")
    if 'name="robots" content="noindex' in text:
        return "noindex"
    expected = " ".join((title or "").split())
    if not expected:
        return "title"
    title_match = _TITLE_RE.search(text)
    got = plain_fragment(title_match.group(1)) if title_match else ""
    if got != expected and got != f"{expected} | {brand}":
        return "title"
    h1_match = _H1_RE.search(text)
    h1_text = plain_fragment(h1_match.group(1)) if h1_match else ""
    # Directory category pages prefix the h1 with a short emoji icon.
    if h1_text != expected:
        prefix_ok = h1_text.endswith(expected) and len(h1_text) - len(expected) <= 8
        if not prefix_ok:
            return "h1"
    canon = _CANON_RE.search(text)
    href = _HREF_RE.search(canon.group(0)) if canon else None
    if not href:
        return "canonical"
    got_path = canonical_path(href.group(1))
    want = path if path.startswith("/") else "/" + path
    if got_path != want and not got_path.endswith(want):
        return "canonical"
    return ""


def is_page_ready(body: bytes, path: str, title: str) -> bool:
    return page_mismatch(body, path, title) == ""


def is_image_ready(body: bytes) -> bool:
    return len(body) >= 100 and body.startswith(b"\xff\xd8")


def http_get(url: str, timeout: float = 20) -> tuple[int, bytes]:
    request = urllib.request.Request(
        url,
        headers={
            "User-Agent": USER_AGENT,
            "Cache-Control": "no-cache",
            "Pragma": "no-cache",
            "Accept": "*/*",
        },
    )
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            return response.status, response.read()
    except urllib.error.HTTPError as exc:
        body = exc.read() if exc.fp else b""
        return exc.code, body
    except Exception:
        return 0, b""


def http_post(
    url: str,
    data: bytes,
    timeout: float = 30,
    content_type: str = "application/json; charset=utf-8",
) -> tuple[int, bytes]:
    request = urllib.request.Request(
        url,
        data=data,
        headers={"Content-Type": content_type, "User-Agent": USER_AGENT},
    )
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            return response.status, response.read()
    except urllib.error.HTTPError as exc:
        body = exc.read() if exc.fp else b""
        return exc.code, body
    except Exception as exc:
        return 0, str(exc).encode("utf-8", errors="replace")


def redact(text: str, token: str) -> str:
    if token and token in text:
        text = text.replace(token, "***")
    return text


def parse_telegram(status: int, raw: bytes) -> tuple[bool, str, int | None]:
    try:
        data = json.loads(raw.decode("utf-8", errors="replace") or "{}")
    except json.JSONDecodeError:
        return False, f"HTTP {status}", None
    if data.get("ok"):
        message_id = (data.get("result") or {}).get("message_id")
        return True, "" if message_id is None else str(message_id), None
    retry = (data.get("parameters") or {}).get("retry_after")
    try:
        retry_after = int(retry) if retry is not None else None
    except (TypeError, ValueError):
        retry_after = None
    description = data.get("description") or f"HTTP {status}"
    return False, str(description), retry_after


def send_telegram(token: str, payload: dict, *, post, sleep, attempts: int = 4) -> tuple[bool, str]:
    method = payload["method"]
    body = {key: value for key, value in payload.items() if key not in {"method", "url"}}
    url = f"https://api.telegram.org/bot{token}/{method}"
    data = json.dumps(body, ensure_ascii=False).encode("utf-8")
    last = "no response"
    for attempt in range(attempts):
        try:
            status, raw = post(url, data)
        except Exception as exc:
            last = redact(str(exc), token)
            if attempt == attempts - 1:
                return False, last
            sleep(2)
            continue
        ok, info, retry_after = parse_telegram(status, raw)
        if ok:
            return True, info
        last = redact(info, token)
        transient = status in {0, 429, 500, 502, 503, 504}
        if not transient or attempt == attempts - 1:
            return False, last
        sleep(retry_after if retry_after is not None else 2)
    return False, last


def url_fetch_failed(message: str) -> bool:
    text = (message or "").lower()
    return (
        "failed to get http url content" in text
        or "wrong type of the web page content" in text
        or "failed to get url content" in text
    )


def cache_busted(url: str) -> str:
    sep = "&" if "?" in url else "?"
    return f"{url}{sep}v=1"


def multipart_body(fields: list[tuple[str, str]], filename: str, content: bytes, mime: str) -> tuple[bytes, str]:
    boundary = "OutpostTimes" + uuid.uuid4().hex
    chunks: list[bytes] = []
    for name, value in fields:
        chunks.append(
            f"--{boundary}\r\nContent-Disposition: form-data; name=\"{name}\"\r\n\r\n".encode("utf-8")
            + value.encode("utf-8")
            + b"\r\n"
        )
    chunks.append(
        (
            f"--{boundary}\r\n"
            f"Content-Disposition: form-data; name=\"photo\"; filename=\"{filename}\"\r\n"
            f"Content-Type: {mime}\r\n\r\n"
        ).encode("utf-8")
        + content
        + b"\r\n"
    )
    chunks.append(f"--{boundary}--\r\n".encode("utf-8"))
    return b"".join(chunks), f"multipart/form-data; boundary={boundary}"


def send_photo_bytes(token: str, payload: dict, image: bytes, *, post, sleep, attempts: int = 3) -> tuple[bool, str]:
    fields = [
        ("chat_id", str(payload["chat_id"])),
        ("caption", payload.get("caption") or ""),
        ("parse_mode", payload.get("parse_mode") or "HTML"),
    ]
    if payload.get("reply_markup"):
        fields.append(("reply_markup", json.dumps(payload["reply_markup"], ensure_ascii=False)))
    body, content_type = multipart_body(fields, "photo.jpg", image, "image/jpeg")
    url = f"https://api.telegram.org/bot{token}/sendPhoto"
    last = "no response"
    for attempt in range(attempts):
        try:
            status, raw = post(url, body, content_type=content_type)
        except Exception as exc:
            last = redact(str(exc), token)
            if attempt == attempts - 1:
                return False, last
            sleep(2)
            continue
        ok, info, retry_after = parse_telegram(status, raw)
        if ok:
            return True, info
        last = redact(info, token)
        transient = status in {0, 429, 500, 502, 503, 504}
        if not transient or attempt == attempts - 1:
            return False, last
        sleep(retry_after if retry_after is not None else 2)
    return False, last


def text_payload(payload: dict) -> dict:
    out = {
        "method": "sendMessage",
        "chat_id": payload["chat_id"],
        "parse_mode": payload.get("parse_mode") or "HTML",
        "text": payload.get("caption") or payload.get("text") or "",
        "disable_web_page_preview": False,
        "url": payload.get("url"),
    }
    if payload.get("reply_markup"):
        out["reply_markup"] = payload["reply_markup"]
    if payload.get("message_thread_id") is not None:
        out["message_thread_id"] = payload["message_thread_id"]
    return out


def deliver(token: str, payload: dict, *, post, get, sleep) -> tuple[bool, str]:
    ok, info = send_telegram(token, payload, post=post, sleep=sleep)
    if ok or payload.get("method") != "sendPhoto" or not url_fetch_failed(info):
        return ok, info
    photo = payload.get("photo") or ""
    if photo:
        busted = dict(payload)
        busted["photo"] = cache_busted(photo)
        ok, info = send_telegram(token, busted, post=post, sleep=sleep, attempts=2)
        if ok:
            payload["photo"] = busted["photo"]
            return True, info
        if not url_fetch_failed(info):
            return False, info
        status, image = get(photo)
        if status == 200 and is_image_ready(image):
            ok, info = send_photo_bytes(token, payload, image, post=post, sleep=sleep)
            if ok or not url_fetch_failed(info):
                return ok, info
    message = text_payload(payload)
    ok, info = send_telegram(token, message, post=post, sleep=sleep, attempts=2)
    if ok:
        payload.clear()
        payload.update(message)
    return ok, info


def wait_until_live(item: Item, base: str, *, get, sleep, monotonic, deadline, log) -> bool:
    post = build_post(item, base, CHAT_INVITE)
    checks = [(post["url"], lambda body, it=item: is_page_ready(body, it.key, it.title))]
    if item.image_key:
        checks.append((post["photo"], is_image_ready))
    waits = (15, 30, 45, 60)
    attempt = 0
    while True:
        ready = True
        for url, check in checks:
            status, body = get(url)
            if status == 200 and check(body):
                continue
            detail = f"HTTP {status}"
            if status == 200 and url == post["url"]:
                detail = f"HTTP 200, {page_mismatch(body, item.key, item.title)} does not match this article"
            log(f"waiting for {url} ({detail})")
            ready = False
            break
        if ready:
            log(f"live {post['url']}")
            return True
        remaining = deadline - monotonic()
        if remaining <= 0:
            return False
        step = min(waits[min(attempt, len(waits) - 1)], remaining)
        attempt += 1
        log(f"retrying in {int(step)}s")
        sleep(step)


def _git(repo: str, args: list[str], env: dict, check: bool = True) -> subprocess.CompletedProcess:
    result = subprocess.run(args, cwd=repo, env=env, text=True, capture_output=True)
    if check and result.returncode != 0:
        detail = (result.stderr or result.stdout or "").strip()
        raise SystemExit(f"git {' '.join(args[1:] if args and args[0] == 'git' else args)} failed: {detail}")
    return result


def commit_and_push(repo: str, path: str) -> None:
    env = os.environ.copy()
    env["GIT_MERGE_AUTOEDIT"] = "no"
    env["GIT_TERMINAL_PROMPT"] = "0"
    _git(repo, ["git", "config", "user.name", "outpost-times-telegram[bot]"], env)
    _git(repo, ["git", "config", "user.email", "41898282+github-actions[bot]@users.noreply.github.com"], env)
    rel = os.path.relpath(path, repo)
    _git(repo, ["git", "add", "--", rel], env)
    diff = _git(repo, ["git", "diff", "--cached", "--quiet"], env, check=False)
    if diff.returncode == 0:
        print("State file unchanged; not committing.", flush=True)
        return
    if diff.returncode != 1:
        raise SystemExit((diff.stderr or "git diff failed").strip())
    _git(repo, ["git", "commit", "-q", "-m", COMMIT_MESSAGE], env)
    for attempt in range(1, 4):
        push = _git(repo, ["git", "push", "origin", "HEAD:main"], env, check=False)
        if push.returncode == 0:
            print("Pushed Telegram state to main.", flush=True)
            return
        print(f"Push failed ({attempt}/3); rebasing onto origin/main.", flush=True)
        print((push.stderr or push.stdout or "").strip(), flush=True)
        pull = _git(repo, ["git", "pull", "--rebase", "-q", "origin", "main"], env, check=False)
        if pull.returncode != 0:
            _git(repo, ["git", "rebase", "--abort"], env, check=False)
            raise SystemExit((pull.stderr or pull.stdout or "could not rebase telegram state").strip())
    raise SystemExit("could not push telegram state")


def _dry_line(action: Action, base: str, invite: str, get, topics: bool, cfg: dict | None = None) -> str:
    item = action.item
    dest = destination_for(item, cfg)
    channel = dest["channel"]
    invite = dest["invite"]
    if action.kind == "stale":
        return (
            f"DRY RUN skip {channel} {item.key}: "
            f"older than 3 days ({item.date.isoformat()}); would mark posted without sending"
        )
    post = build_post(item, base, invite, channel=channel)
    status, body = get(post["url"])
    live = status == 200 and is_page_ready(body, item.key, item.title)
    if live and item.image_key:
        image_status, image_body = get(post["photo"])
        live = image_status == 200 and is_image_ready(image_body)
    topic = topic_for(item, cfg) if topics else None
    lines = [
        f"DRY RUN {post['chat_id']} {post['method']} {item.kind} {item.key} "
        f"live={'yes' if live else 'no'} topic={topic or '-'}"
    ]
    if post["method"] == "sendPhoto":
        lines.append(f"photo: {post['photo']}")
        lines.append("caption:")
        lines.append(post["caption"])
    else:
        lines.append("text:")
        lines.append(post["text"])
    buttons = post.get("reply_markup", {}).get("inline_keyboard", [])
    if buttons:
        labels = " | ".join(btn["text"] for row in buttons for btn in row)
        lines.append(f"buttons: {labels}")
    lines.append("---")
    return "\n".join(lines)


def execute(
    items: list[Item],
    state: dict,
    *,
    today: datetime.date,
    now: datetime.datetime,
    token: str,
    dry_run: bool,
    backfill: bool,
    topics: bool,
    base: str,
    invite: str,
    max_wait: float,
    pause: float,
    skip_live_wait: bool,
    http_get,
    sleep,
    monotonic,
    send,
    log,
    save,
    cfg: dict | None = None,
) -> int:
    actions = plan(items, state, today, backfill=backfill)
    log(
        "TELEGRAM_BOT_TOKEN is "
        + ("configured" if token else "not set")
        + " (value not printed)."
    )
    if dry_run:
        if not actions:
            log("DRY RUN nothing new to post.")
        for action in actions:
            log(_dry_line(action, base, invite, http_get, topics, cfg))
        log(
            "DRY RUN summary: "
            f"would send {sum(item.kind == 'send' for item in actions)}, "
            f"would mark old {sum(item.kind == 'stale' for item in actions)}. "
            "Nothing was sent and the state file was not changed."
        )
        return 0
    if not token:
        pending = sum(item.kind == "send" for item in actions)
        log(
            "::notice title=Telegram::TELEGRAM_BOT_TOKEN is not set, so nothing was posted "
            f"({pending} post(s) pending). The state file was not changed."
        )
        return 0

    deadline = monotonic() + max_wait
    failures = []
    sent = stale = topics_sent = 0
    dirty = False

    def flush() -> bool:
        nonlocal dirty
        if not dirty:
            return True
        try:
            save()
        except SystemExit as exc:
            log(f"::error title=Telegram::{exc}")
            return False
        dirty = False
        return True

    for action in actions:
        item = action.item
        if action.kind == "stale":
            mark(state, item.key, "skipped-old", now)
            dirty = True
            stale += 1
            dest = destination_for(item, cfg)
            log(
                f"mark {dest['channel']} {item.key} posted without sending "
                f"(older than 3 days: {item.date.isoformat()})"
            )
            continue
        if not flush():
            return 1
        if not skip_live_wait and not wait_until_live(
            item, base, get=http_get, sleep=sleep, monotonic=monotonic, deadline=deadline, log=log
        ):
            failures.append(f"{item.key}: page was not live in time")
            log(f"::error title=Telegram::{failures[-1]}")
            continue
        dest = destination_for(item, cfg)
        post = build_post(item, base, dest["invite"], channel=dest["channel"])
        ok, info = send(post)
        if not ok:
            failures.append(f"{item.key}: {info}")
            log(f"::error title=Telegram::{failures[-1]}")
            continue
        mark(state, item.key, "sent", now, message_id=info)
        dirty = True
        sent += 1
        log(f"sent {post['chat_id']} {post['method']} {item.key} message_id={info or '-'}")
        if topics:
            topic_id = topic_for(item, cfg)
            if topic_id:
                note = build_topic_note(
                    item, base, topic_id,
                    channel=dest.get("channel_display") or dest["channel"],
                    chat_id=dest["forum_chat_id"],
                )
                tok_ok, tok_info = send(note)
                if tok_ok:
                    topics_sent += 1
                    log(f"sent topic {topic_id} {item.key} message_id={tok_info or '-'}")
                else:
                    log(f"::warning title=Telegram::topic {topic_id} {item.key}: {tok_info}")
        if not flush():
            return 1
        sleep(pause)
    if not flush():
        return 1
    log(
        f"Telegram: sent {sent}, marked old {stale}, "
        f"topic notes {topics_sent}, failed {len(failures)}"
    )
    return 1 if failures else 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Post new Outpost Times articles to regional Telegram channels.")
    parser.add_argument("--dry-run", action="store_true", help="print messages without sending or writing state")
    parser.add_argument("--backfill", action="store_true", help="post every unmarked item, ignoring the 3-day window")
    parser.add_argument("--topics", action="store_true", help="also post a short note into the matching forum topic")
    parser.add_argument("--no-topics", action="store_true", help="do not cross-post into the forum group")
    parser.add_argument("--skip-live-wait", action="store_true", help="do not wait for GitHub Pages (pages already live)")
    parser.add_argument("--state", default=DEFAULT_STATE)
    parser.add_argument("--base", default=os.environ.get("BASE") or "")
    parser.add_argument("--today", default=os.environ.get("TODAY") or "")
    parser.add_argument("--max-wait", type=float, default=float(os.environ.get("TELEGRAM_MAX_WAIT", "360")))
    parser.add_argument("--pause", type=float, default=float(os.environ.get("TELEGRAM_PAUSE", str(PAUSE_SECONDS))))
    args = parser.parse_args(argv)
    dry_run = args.dry_run or env_flag("DRY_RUN")
    backfill = args.backfill or env_flag("BACKFILL")
    if args.no_topics:
        topics = False
    elif args.topics or env_flag("TOPICS"):
        topics = True
    else:
        # Topic notes are on for regular workflow runs, off for the one-time backfill.
        topics = not backfill
    token = os.environ.get("TELEGRAM_BOT_TOKEN", "").strip() or os.environ.get("TELEGRAM_BOT_TOKEN_CYNEWS24", "").strip()
    today = datetime.date.fromisoformat(args.today) if args.today else cyprus_today()
    cfg = load_site()
    items = collect_items(cfg)
    state = load_state(args.state)
    base = (args.base or site_base(cfg)).rstrip("/")
    invite = chat_invite(cfg)
    push = env_flag("PUSH_STATE") and not dry_run and bool(token)

    def save() -> None:
        save_state(args.state, state)
        if push:
            commit_and_push(REPO, args.state)

    def send(payload: dict) -> tuple[bool, str]:
        return deliver(token, payload, post=http_post, get=http_get, sleep=time.sleep)

    return execute(
        items,
        state,
        today=today,
        now=utcnow(),
        token=token,
        dry_run=dry_run,
        backfill=backfill,
        topics=topics,
        base=base,
        invite=invite,
        max_wait=args.max_wait,
        pause=args.pause,
        skip_live_wait=args.skip_live_wait or env_flag("SKIP_LIVE_WAIT"),
        http_get=http_get,
        sleep=time.sleep,
        monotonic=time.monotonic,
        send=send,
        log=lambda message: print(message, flush=True),
        save=save,
        cfg=cfg,
    )


if __name__ == "__main__":
    try:
        sys.exit(main())
    except SystemExit as exc:
        if isinstance(exc.code, int):
            raise
        print(exc.code or exc, file=sys.stderr)
        sys.exit(1)
