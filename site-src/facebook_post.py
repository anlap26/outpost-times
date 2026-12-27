# -*- coding: utf-8 -*-
"""Post Outpost Times articles to the Facebook Page after the pages are live.

Russian article and guide URLs are posted once each. The message is the
title, a one- or two-sentence lead, and up to three hashtags. Facebook
builds the link preview from the article's og:title, og:description and
og:image. The post never mentions language, and it never uses the words
«русский», «русские», «на русском» or «русскоязычный».

New country news articles (type "news") have no daily cap: every new
news item is posted the same day. Posts are spread across the push
job and the scheduled runs, with a pause of about two and a half
minutes between them so the Page is not flagged. A single run sends
at most MAX_NEWS_PER_RUN news items; anything left over waits for
the next run that same day. New guides, Q&A and directory pages keep
the existing quota: at most one per run and four per day. Existing
pages sit in a priority backlog and drip at the same pace, one per
run and four per day, only on the scheduled jobs (09:00, 11:00,
13:00, 16:00, 18:00 and 21:00 Asia/Nicosia). A push job may send all
new news from that deploy plus a single new guide, and it never
sends the backlog. News is always planned before guides, including
inside the backlog drip, so a news item is never deferred behind a
guide. Hub and index pages are skipped. Queued items stay unmarked
for the next run.

Dedup state lives in site-src/content/facebook-posted.json. Editing a
page does not post it again.

FB_PAGE_TOKEN and FB_PAGE_ID are repository secrets. When either is
missing this script logs a notice, leaves the state file untouched and
exits 0. DRY_RUN=1 (or --dry-run) prints the messages, checks that the
Page is reachable, and does not publish or write state. Graph API
errors are logged and do not fail the job. Secrets are never printed.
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
from dataclasses import dataclass
from zoneinfo import ZoneInfo

SRC = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.normpath(os.path.join(SRC, ".."))
DEFAULT_STATE = os.path.join(SRC, "content", "facebook-posted.json")
SITE_JSON = os.path.join(SRC, "site.json")

if SRC not in sys.path:
    sys.path.insert(0, SRC)

from telegram_post import page_mismatch as telegram_page_mismatch

GRAPH = "https://graph.facebook.com/v21.0"
USER_AGENT = "outpost-times-facebook-poster"
COMMIT_MESSAGE = "Facebook: отмечены опубликованные статьи [skip-social]"
NOTE = (
    "Russian article URLs already handled for the Outpost Times Facebook "
    "Page, plus the ordered backlog of pages that existed when posting "
    "was switched on. An entry in posted means do not post again. "
    "Backlog items drip on the scheduled runs."
)

AFRICA_COUNTRIES = ("south-africa", "kenya", "egypt", "morocco", "tanzania", "madagascar")
AFRICA_GUIDE_PREFIXES = {
    "south-africa": ("south-africa-",),
    "kenya": ("kenya-",),
    "egypt": ("egypt-",),
    "morocco": ("morocco-",),
    "tanzania": ("tanzania-", "zanzibar-", "tanzania-zanzibar-"),
    "madagascar": ("madagascar-", "nosy-be-"),
}
COUNTRY_TAGS = {
    "south-africa": "#ЮАР",
    "kenya": "#Кения",
    "egypt": "#Египет",
    "morocco": "#Марокко",
    "tanzania": "#Танзания",
    "madagascar": "#Мадагаскар",
    "serbia": "#Сербия",
    "brazil": "#Бразилия",
    "georgia": "#Грузия",
    "armenia": "#Армения",
    "new-zealand": "#НоваяЗеландия",
    "el-salvador": "#Сальвадор",
}
CITY_PREFIX_TAGS = (
    (("johannesburg-",), "#Йоханнесбург"),
    (("pretoria-",), "#Претория"),
    (("cape-town-",), "#Кейптаун"),
    (("nairobi-",), "#Найроби"),
    (("zanzibar-",), "#Занзибар"),
)
# Within Africa country guides, post the most useful topics first.
# Patterns run against the path/slug, not the title, so a phrase like
# «для граждан» or «оценка» cannot bump a page into the wrong bucket.
PHARMACY_RE = re.compile(r"pharmac|aptek|аптек", re.I)
SHOP_RE = re.compile(r"supermarket|magazin|магази|checkers|pick-n-pay|woolworths|marjane|naivas|carrefour|souk", re.I)
VISA_CENTRE_RE = re.compile(r"visa-centr|embassy|embassies|vfs|визов|посольств|consulate", re.I)
CITIZEN_RE = re.compile(r"citizen|naturalis|гражданств", re.I)
STAY_RE = re.compile(r"residence|residency|how-to-stay|how-to-move|rentista|внж", re.I)
VISA_RE = re.compile(r"visa|evisa|(?<![a-z])eta(?![a-z])|въезд|въеха|vehat", re.I)
VISA_STAY_RE = re.compile(
    r"visa|evisa|(?<![a-z])eta(?![a-z])|residence|residency|citizen|naturalis|"
    r"permit|rentista|embassy|embassies|vfs|consulate|внж|виз|гражданств|"
    r"посольств|въезд|въеха|vehat",
    re.I,
)
RENT_COST_RE = re.compile(
    r"rent|cost-of-living|аренд|стоимост|stoit-zhizn|стоит-жизн",
    re.I,
)
GUIDE_TOPIC_COUNT = 6
TOPIC_TAG_RULES = (
    (re.compile(r"pharmac|аптек", re.I), "#аптеки"),
    (re.compile(r"supermarket|магази|checkers|pick-n-pay|woolworths|marjane|naivas|carrefour|souk", re.I), "#магазины"),
    (re.compile(r"citizen|naturalis|граждан", re.I), "#гражданство"),
    (re.compile(r"residence|residency|how-to-stay|how-to-move|permit|rentista|внж", re.I), "#ВНЖ"),
    (re.compile(r"visa|eta|evisa|embassy|embassies|vfs|визов|посольств|въезд", re.I), "#виза"),
    (re.compile(r"rent|аренд", re.I), "#аренда"),
    (re.compile(r"cost-of-living|стоим|цен", re.I), "#цены"),
    (re.compile(r"healthcare|hospital|медицин|больниц|врач", re.I), "#медицина"),
    (re.compile(r"safety|безопас", re.I), "#безопасность"),
    (re.compile(r"school|школ", re.I), "#школы"),
    (re.compile(r"money|cards?|банк|карт", re.I), "#финансы"),
    (re.compile(r"digital-nomad|remote-work|кочевн", re.I), "#кочевники"),
    (re.compile(r"driving|licence|rental|авто", re.I), "#авто"),
    (re.compile(r"weather|климат", re.I), "#климат"),
    (re.compile(r"transport|gautrain|транспорта", re.I), "#транспорт"),
)
BANNED_LANG_RE = re.compile(
    r"(?:на\s+русском(?:\s+языке)?|"
    r"русскоязычн\w*|"
    r"русск(?:ий|ая|ое|ие|ого|ой|ому|ом|ую|ою|им|ими|их))",
    re.I,
)
BANNED_LANG_WORDS = ("русский", "русские", "на русском", "русскоязычный")

MAX_NEW_PER_DAY = 4
MAX_BACKLOG_PER_DAY = 4
MAX_NEW_PER_RUN = 1
MAX_BACKLOG_PER_RUN = 1
# No daily cap for news; this only keeps one run inside the workflow timeout.
MAX_NEWS_PER_RUN = 30
POST_DELAY = 3.0
NEWS_POST_DELAY = 150.0
LEAD_SENTENCES = 2
LEAD_LIMIT = 500
_SENTENCE = re.compile(r"(?<=[.!?…])\s+")
_OG_IMAGE = re.compile(r'<meta property="og:image" content="([^"]*)"')
TRANSIENT_CODES = {1, 2, 4, 17, 32, 613}
TRANSIENT_HTTP = {0, 429, 500, 502, 503, 504}
PUSH_MODES = {"push"}
SCHEDULE_MODES = {"schedule", "workflow_dispatch", "schedule-like"}


def env_flag(name: str) -> bool:
    return os.environ.get(name, "").strip().lower() in {"1", "true", "yes", "on"}


def env_int(name: str, default: int) -> int:
    raw = os.environ.get(name, "").strip()
    if not raw:
        return default
    try:
        return int(raw)
    except ValueError:
        return default


def env_float(name: str, default: float) -> float:
    raw = os.environ.get(name, "").strip()
    if not raw:
        return default
    try:
        return float(raw)
    except ValueError:
        return default


def cyprus_today() -> datetime.date:
    override = os.environ.get("TODAY")
    if override:
        return datetime.date.fromisoformat(override)
    return datetime.datetime.now(ZoneInfo("Asia/Nicosia")).date()


def utcnow() -> datetime.datetime:
    return datetime.datetime.now(datetime.timezone.utc).replace(microsecond=0)


def stamp(moment: datetime.datetime) -> str:
    return moment.astimezone(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def load_site() -> dict:
    with open(SITE_JSON, encoding="utf-8") as handle:
        return json.load(handle)


def site_base(cfg: dict | None = None) -> str:
    data = cfg if cfg is not None else load_site()
    return str(data.get("base_url") or "https://outposttimes.com").rstrip("/")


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


def without_language_mentions(text: str) -> str:
    """Drop wording that names the language, keeping the sentence readable."""
    cleaned = BANNED_LANG_RE.sub("", text or "")
    cleaned = re.sub(r"\s{2,}", " ", cleaned)
    cleaned = re.sub(r"\s+([,.;:!?])", r"\1", cleaned)
    cleaned = re.sub(r"\bо\s+([аеёиоуыэюяАЕЁИОУЫЭЮЯ])", r"об \1", cleaned)
    return " ".join(cleaned.split())


def mentions_language(text: str) -> bool:
    lowered = (text or "").casefold()
    if any(word in lowered for word in BANNED_LANG_WORDS):
        return True
    return bool(BANNED_LANG_RE.search(text or ""))


def lead_summary(lede: str, sentences: int = LEAD_SENTENCES, limit: int = LEAD_LIMIT) -> str:
    text = " ".join(without_language_mentions(lede or "").split())
    if not text:
        return ""
    parts = [part.strip() for part in _SENTENCE.split(text) if part.strip()]
    chosen = " ".join(parts[:sentences]) if parts else text
    if len(chosen) > limit:
        chosen = clip(chosen, limit)
    return chosen


def _blob(*parts: str) -> str:
    return " ".join(p for p in parts if p)


def city_tag(slug: str) -> str:
    for prefixes, tag in CITY_PREFIX_TAGS:
        if any(slug.startswith(prefix) for prefix in prefixes):
            return tag
    return ""


def topic_tag(item_blob: str) -> str:
    for pattern, tag in TOPIC_TAG_RULES:
        if pattern.search(item_blob):
            return tag
    return ""


def hashtags(item: "Item") -> str:
    blob = _blob(item.slug, item.key, item.title, item.lede, item.kind)
    tags: list[str] = []
    topic = topic_tag(blob)
    city = city_tag(item.slug)
    country = COUNTRY_TAGS.get(item.country, "")
    for tag in (topic, city, country):
        if tag and tag not in tags:
            tags.append(tag)
        if len(tags) == 3:
            break
    if len(tags) < 3:
        filler = "#переезд" if item.kind in {"guide", "directory", "qa"} else "#новости"
        if filler not in tags:
            tags.append(filler)
    return " ".join(tags[:3])


def render_message(title: str, lede: str, tags: str) -> str:
    title = " ".join(without_language_mentions(title or "").split())
    lead = lead_summary(lede)
    tags = " ".join((tags or "").split())
    return "\n\n".join(part for part in (title, lead, tags) if part)


def redact(text: str, token: str = "", page_id: str = "") -> str:
    text = str(text)
    if token:
        text = text.replace(token, "***")
        text = text.replace(urllib.parse.quote(token, safe=""), "***")
    if page_id:
        text = text.replace(page_id, "***")
    text = re.sub(r"access_token=[^&\s]+", "access_token=***", text, flags=re.I)
    return text


def page_name_ok(name: str) -> bool:
    compact = re.sub(r"[^a-z0-9]", "", name.casefold())
    return "outposttimes" in compact


def visible_post_id(post_id: str, page_id: str) -> str:
    prefix = f"{page_id}_" if page_id else ""
    if prefix and post_id.startswith(prefix):
        return post_id[len(prefix):] or "-"
    if page_id and page_id in post_id:
        return "***"
    return post_id or "-"


@dataclass(frozen=True)
class Item:
    key: str
    date: datetime.date
    title: str
    lede: str
    kind: str
    country: str
    slug: str


@dataclass(frozen=True)
class Action:
    kind: str  # send, deferred
    bucket: str  # news, new, backlog
    item: Item


def is_news(item: Item) -> bool:
    """Country news articles, not evergreen guides, Q&A or directory pages."""
    return item.kind == "news"


def is_hub(path: str) -> bool:
    parts = [part for part in (path or "").strip("/").split("/") if part]
    if len(parts) <= 2:
        return True
    if len(parts) == 3 and parts[-1] in {"spravochnik", "directory"}:
        return True
    return False


def is_jhb_pta(item: Item) -> bool:
    return item.slug.startswith("johannesburg-") or item.slug.startswith("pretoria-")


def is_africa_country_guide(item: Item) -> bool:
    if item.country not in AFRICA_COUNTRIES or is_jhb_pta(item):
        return False
    if item.kind == "directory":
        return True
    if item.kind != "guide":
        return False
    prefixes = AFRICA_GUIDE_PREFIXES.get(item.country, ())
    return any(item.slug.startswith(prefix) for prefix in prefixes)


def _path_blob(item: Item) -> str:
    return _blob(item.slug, item.key)


def guide_topic_rank(item: Item) -> int:
    """0 pharmacies … 5 citizenship, then 6 for everything else."""
    blob = _path_blob(item)
    if PHARMACY_RE.search(blob):
        return 0
    if SHOP_RE.search(blob):
        return 1
    if VISA_CENTRE_RE.search(blob):
        return 2
    if CITIZEN_RE.search(blob):
        return 5
    stay = STAY_RE.search(blob)
    visa = VISA_RE.search(blob)
    if stay and visa:
        return 4 if stay.start() < visa.start() else 3
    if stay:
        return 4
    if visa:
        return 3
    return GUIDE_TOPIC_COUNT


def backlog_sort_key(item: Item) -> tuple:
    """Lower is better. Tiers: country guides, Joburg/Pretoria, visa/stay, rent, other."""
    if is_africa_country_guide(item):
        country_i = AFRICA_COUNTRIES.index(item.country)
        return (1, country_i, guide_topic_rank(item), item.key)
    if is_jhb_pta(item):
        city_i = 0 if item.slug.startswith("johannesburg-") else 1
        return (2, city_i, guide_topic_rank(item), item.key)
    blob = _path_blob(item)
    if item.kind in {"guide", "directory", "qa"} and VISA_STAY_RE.search(blob):
        return (3, -item.date.toordinal(), item.key)
    if RENT_COST_RE.search(blob):
        return (4, -item.date.toordinal(), item.key)
    return (5, -item.date.toordinal(), item.key)


def _article_dicts() -> list[dict]:
    import importlib
    import pkgutil

    import content

    found: list[dict] = []
    seen: set[tuple[str, str]] = set()
    for info in pkgutil.iter_modules(content.__path__):
        if info.name.startswith("_"):
            continue
        mod = importlib.import_module(f"content.{info.name}")
        candidates: list[dict] = []
        for art in getattr(mod, "ARTICLES", []) or []:
            if isinstance(art, dict):
                candidates.append(art)
        for name in dir(mod):
            obj = getattr(mod, name)
            if isinstance(obj, dict) and {"slug", "country", "ru"} <= obj.keys():
                candidates.append(obj)
        for art in candidates:
            key = (str(art.get("country") or ""), str(art.get("slug") or ""))
            if not key[0] or not key[1] or key in seen:
                continue
            seen.add(key)
            found.append(art)
    return found


def _directory_items() -> list[Item]:
    from content import sa_directory
    import directory as directory_mod

    try:
        dir_date = datetime.date.fromisoformat(str(getattr(directory_mod, "MOD"))[:10])
    except (TypeError, ValueError):
        dir_date = datetime.date(2026, 12, 5)
    items: list[Item] = []
    for cat in sa_directory.CATS:
        ru = cat.get("ru") if isinstance(cat.get("ru"), dict) else {}
        slug = cat.get("slug") or ""
        path = f"/ru/south-africa/spravochnik/{slug}/"
        title = " ".join((ru.get("title") or ru.get("name") or "").split())
        lede = " ".join((ru.get("desc") or ru.get("intro") or "").split())
        if not slug or not title or is_hub(path):
            continue
        items.append(
            Item(
                key=path,
                date=dir_date,
                title=title,
                lede=lede,
                kind="directory",
                country="south-africa",
                slug=slug,
            )
        )
    return items


def item_from_article(art: dict) -> Item | None:
    ru = art.get("ru") if isinstance(art.get("ru"), dict) else {}
    country = str(art.get("country") or "")
    slug = str(art.get("slug") or "")
    title = " ".join((ru.get("title") or "").split())
    lede = " ".join((ru.get("desc") or ru.get("lede") or "").split())
    if not country or not slug or not title:
        return None
    path = f"/ru/{country}/{slug}/"
    if is_hub(path):
        return None
    try:
        date = datetime.date.fromisoformat(str(art.get("date") or "")[:10])
    except ValueError:
        return None
    return Item(
        key=path,
        date=date,
        title=title,
        lede=lede,
        kind=str(art.get("type") or "news"),
        country=country,
        slug=slug,
    )


def collect_items() -> list[Item]:
    """Every Russian article, guide, Q&A and directory category, hubs excluded."""
    items = []
    for art in _article_dicts():
        item = item_from_article(art)
        if item:
            items.append(item)
    items.extend(_directory_items())
    items.sort(key=lambda item: (item.date, item.key))
    keys = [item.key for item in items]
    dupes = sorted({key for key in keys if keys.count(key) > 1})
    if dupes:
        raise SystemExit(f"Duplicate Facebook post keys: {dupes}")
    return items


def empty_state() -> dict:
    return {"note": NOTE, "posted": {}, "backlog": [], "usage": {}}


def load_state(path: str) -> dict:
    if not os.path.exists(path):
        return empty_state()
    with open(path, encoding="utf-8") as handle:
        data = json.load(handle)
    if not isinstance(data, dict) or not isinstance(data.get("posted"), dict):
        raise SystemExit(f"{path}: expected an object with a posted map")
    if data.get("backlog") is None:
        data["backlog"] = []
    if not isinstance(data.get("backlog"), list) or not all(isinstance(k, str) for k in data["backlog"]):
        raise SystemExit(f"{path}: backlog must be a list of paths")
    if data.get("usage") is None:
        data["usage"] = {}
    if not isinstance(data.get("usage"), dict):
        raise SystemExit(f"{path}: usage must be an object")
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
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    temporary = path + ".tmp"
    with open(temporary, "w", encoding="utf-8") as handle:
        handle.write(serialize(state))
    os.replace(temporary, path)


def is_marked(state: dict, key: str) -> bool:
    return key in state.get("posted", {})


def mark(state: dict, key: str, status: str, moment: datetime.datetime, bucket: str = "", post_id: str = "") -> None:
    entry = state.setdefault("posted", {})
    if key not in entry:
        record = {"at": stamp(moment), "status": status}
        if bucket:
            record["bucket"] = bucket
        if post_id:
            record["post_id"] = str(post_id)
        entry[key] = record


def usage_counts(state: dict, today: datetime.date) -> tuple[int, int]:
    day = (state.get("usage") or {}).get(today.isoformat()) or {}
    try:
        new = int(day.get("new") or 0)
    except (TypeError, ValueError):
        new = 0
    try:
        backlog = int(day.get("backlog") or 0)
    except (TypeError, ValueError):
        backlog = 0
    return max(new, 0), max(backlog, 0)


def record_usage(state: dict, today: datetime.date, bucket: str) -> None:
    days = state.setdefault("usage", {})
    if not isinstance(days, dict):
        raise SystemExit("facebook state usage map must be an object")
    day = days.setdefault(today.isoformat(), {"backlog": 0, "new": 0})
    if not isinstance(day, dict):
        raise SystemExit("facebook state usage day must be an object")
    day[bucket] = int(day.get(bucket) or 0) + 1


def initial_state(items: list[Item]) -> dict:
    """All current pages go into the backlog, none are marked as already posted."""
    ordered = sorted(items, key=backlog_sort_key)
    return {
        "note": NOTE,
        "posted": {},
        "backlog": [item.key for item in ordered],
        "usage": {},
    }


def backlog_items(items: list[Item], state: dict) -> list[Item]:
    by_key = {item.key: item for item in items}
    pending = []
    for key in state.get("backlog") or []:
        if is_marked(state, key):
            continue
        item = by_key.get(key)
        if item:
            pending.append(item)
    return pending


def new_items(items: list[Item], state: dict) -> list[Item]:
    backlog_set = set(state.get("backlog") or [])
    fresh = [
        item
        for item in items
        if not is_marked(state, item.key) and item.key not in backlog_set
    ]
    fresh.sort(key=lambda item: (item.date, item.key))
    return fresh


NEW_SINCE = datetime.date(2026, 12, 12)
BACKLOG_MIN_GAP = datetime.timedelta(minutes=50)
# How many later backlog items one run may try after earlier ones fail.
BACKLOG_FALLBACKS = 60


def is_new_guide(item: Item) -> bool:
    """Guides/Q&A/directory pages dated 12 Dec 2026 or later are new content."""
    return not is_news(item) and item.date >= NEW_SINCE


def old_backlog_items(items: list[Item], state: dict) -> list[Item]:
    """Old queue: every unposted guide/Q&A/directory page dated before 12 Dec 2026,
    oldest first (by date, then path), regardless of the stored backlog order.
    Unposted news always counts as new content, never as backlog."""
    listed = [
        item for item in backlog_items(items, state)
        if not is_news(item) and not is_new_guide(item)
    ]
    backlog_set = set(state.get("backlog") or [])
    extra = [
        item
        for item in items
        if not is_marked(state, item.key)
        and item.key not in backlog_set
        and not is_news(item)
        and not is_new_guide(item)
    ]
    return sorted(listed + extra, key=lambda item: (item.date, item.key))


def last_backlog_post(state: dict) -> datetime.datetime | None:
    latest = None
    for record in (state.get("posted") or {}).values():
        if record.get("bucket") != "backlog" or record.get("status") != "sent":
            continue
        try:
            moment = datetime.datetime.fromisoformat(str(record.get("at")).replace("Z", "+00:00"))
        except ValueError:
            continue
        if moment.tzinfo is None:
            moment = moment.replace(tzinfo=datetime.timezone.utc)
        if latest is None or moment > latest:
            latest = moment
    return latest


def normalize_mode(mode: str) -> str:
    value = (mode or "push").strip().lower()
    if value == "backlog":
        return "backlog"
    if value in PUSH_MODES:
        return "push"
    if value in SCHEDULE_MODES:
        return "schedule"
    return "push"


def plan(
    items: list[Item],
    state: dict,
    today: datetime.date,
    mode: str,
    now: datetime.datetime | None = None,
) -> list[Action]:
    """New content first, all of it; the old backlog only on the hourly run.

    push: every unposted news item and every unposted guide dated 12 Dec 2026
    or later; never the old backlog.
    schedule: same new content (catch-up for pages that were not live yet);
    never the old backlog.
    backlog/schedule (hourly cron): new content first; one old backlog item only if
    nothing new is planned in this run and no backlog item was posted in the
    last 50 minutes.
    """
    mode = normalize_mode(mode)
    now = now or utcnow()
    if now.tzinfo is None:
        now = now.replace(tzinfo=datetime.timezone.utc)
    fresh = new_items(items, state)
    backlog_set = set(state.get("backlog") or [])
    fresh_news = [item for item in fresh if is_news(item)]
    fresh_news += [
        item for item in backlog_items(items, state)
        if is_news(item)
    ]
    fresh_news.sort(key=lambda item: (item.date, item.key))
    fresh_guides = [item for item in fresh if is_new_guide(item)]
    fresh_guides += [item for item in backlog_items(items, state) if is_new_guide(item)]
    fresh_guides.sort(key=lambda item: (item.date, item.key))
    pending = old_backlog_items(items, state)
    room_news = max(0, MAX_NEWS_PER_RUN)
    actions: list[Action] = []
    for index, item in enumerate(fresh_news):
        actions.append(Action("send" if index < room_news else "deferred", "news", item))
    for item in fresh_guides:
        actions.append(Action("send", "new", item))
    # The hourly backlog item no longer waits when news or new guides are
    # caught up in the same run: pending news used to hold the backlog back.
    # It is still at most one backlog item per run and never twice within
    # BACKLOG_MIN_GAP.
    allow_backlog = mode in {"backlog", "schedule"}
    if allow_backlog:
        last = last_backlog_post(state)
        if last is not None and now - last < BACKLOG_MIN_GAP:
            allow_backlog = False
    for index, item in enumerate(pending):
        kind = "send" if allow_backlog and index < 1 else "deferred"
        actions.append(Action(kind, "backlog", item))
    return actions


def page_url(base: str, path: str) -> str:
    return base.rstrip("/") + path


def build_post(item: Item, base: str) -> dict:
    if item.slug == 'expat-remote-worker-money-transfers-russia-cis-2026-2027':
        return {
            'message': "When you move to another country, your money often ends up scattered. You get paid in one currency, pay rent in another, and still need to send something home to your family.\n\nWe wrote down what we found about sending money between Europe, Russia and the CIS, whether you're in Serbia, Georgia, Turkey, Thailand or somewhere else: https://outposttimes.com/en/world/expat-remote-worker-money-transfers-russia-cis-2026-2027/\n\nIf you'd rather not arrange an exchange with strangers in a chat, SendNOW is one online option. You can use it in a browser or on your phone, and you see the rate and fee before confirming. SendNOW (referral link): https://sendnow.money/app/login?ref=9veGJcrW\n\nWhat has been working for you where you live?",
            'link': 'https://outposttimes.com/en/world/expat-remote-worker-money-transfers-russia-cis-2026-2027/',
        }
    return {
        "message": render_message(item.title, item.lede, hashtags(item)),
        "link": page_url(base, item.key),
    }


def og_image_url(body: bytes) -> str:
    text = body.decode("utf-8", errors="replace")
    match = _OG_IMAGE.search(text)
    if not match:
        return ""
    return html.unescape(match.group(1)).strip()


def alternate_titles(path: str) -> list[str]:
    """Other titles the live page may legitimately show instead of the content
    title: the search title from seo_titles.py (replaces <title>/og:title, the
    visible H1 keeps the content title) and a merge retitle from merges.py
    (replaces both <title> and H1)."""
    key = path if path.endswith("/") else path + "/"
    slug = key.rstrip("/").rsplit("/", 1)[-1]
    found: list[str] = []
    try:
        import seo_titles
        override = (getattr(seo_titles, "OVERRIDES", {}) or {}).get(key) or {}
        found.append(" ".join(str(override.get("title") or "").split()))
    except Exception:
        pass
    try:
        import merges
        retitle = (getattr(merges, "RETITLE", {}) or {}).get(slug)
        if retitle:
            found.append(" ".join(str(retitle[0] or "").split()))
    except Exception:
        pass
    return [t for t in dict.fromkeys(found) if t]


def page_mismatch(body: bytes, path: str, title: str) -> str:
    """Like telegram_post.page_mismatch, but the <title> and the H1 may each
    carry the content title or one of the page's alternate titles."""
    mismatch = telegram_page_mismatch(body, path, title)
    if mismatch not in {"title", "h1"}:
        return mismatch
    from telegram_post import plain_fragment, canonical_path, _TITLE_RE, _H1_RE, _CANON_RE, _HREF_RE

    text = body.decode("utf-8", errors="replace")
    accepted = [" ".join((title or "").split())] + alternate_titles(path)
    accepted = [t for t in dict.fromkeys(accepted) if t]
    title_match = _TITLE_RE.search(text)
    got = plain_fragment(title_match.group(1)) if title_match else ""
    if not any(got == t or got == f"{t} | Outpost Times" for t in accepted):
        return "title"
    h1_match = _H1_RE.search(text)
    h1_text = plain_fragment(h1_match.group(1)) if h1_match else ""
    # Directory category pages prefix the h1 with a short emoji icon.
    if not any(
        h1_text == t or (h1_text.endswith(t) and len(h1_text) - len(t) <= 8)
        for t in accepted
    ):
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
    if page_mismatch(body, path, title):
        return False
    text = body.decode("utf-8", errors="replace")
    for prop in ("og:title", "og:description", "og:image"):
        if f'property="{prop}"' not in text:
            return False
    image = og_image_url(body)
    return image.startswith("https://")


def is_image_ready(body: bytes) -> bool:
    if len(body) < 100:
        return False
    return body.startswith((b"\xff\xd8", b"\x89PNG", b"RIFF"))


def http_request(
    method: str,
    url: str,
    data: bytes | None = None,
    headers: dict | None = None,
    timeout: float = 30,
    token: str = "",
    page_id: str = "",
) -> tuple[int, bytes]:
    request = urllib.request.Request(url, data=data, headers=headers or {}, method=method)
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            return response.status, response.read()
    except urllib.error.HTTPError as exc:
        body = exc.read() if exc.fp else b""
        return exc.code, body
    except Exception as exc:
        return 0, redact(str(exc), token, page_id).encode("utf-8", errors="replace")


def http_get(url: str, timeout: float = 20) -> tuple[int, bytes]:
    return http_request(
        "GET",
        url,
        headers={
            "User-Agent": USER_AGENT,
            "Cache-Control": "no-cache",
            "Pragma": "no-cache",
            "Accept": "*/*",
        },
        timeout=timeout,
    )


def http_post(url: str, data: bytes, timeout: float = 30) -> tuple[int, bytes]:
    return http_request(
        "POST",
        url,
        data=data,
        headers={
            "Content-Type": "application/x-www-form-urlencoded",
            "User-Agent": USER_AGENT,
            "Accept": "application/json",
        },
        timeout=timeout,
    )


def _graph_error(status: int, data: dict, token: str, page_id: str) -> tuple[str, bool]:
    err = data.get("error") if isinstance(data.get("error"), dict) else {}
    message = str(err.get("message") or f"HTTP {status}")
    try:
        code = int(err["code"]) if err.get("code") is not None else None
    except (TypeError, ValueError):
        code = None
    parts = [message]
    if err.get("type"):
        parts.append(f"type={err['type']}")
    if code is not None:
        parts.append(f"code={code}")
    if err.get("fbtrace_id"):
        parts.append(f"fbtrace_id={err['fbtrace_id']}")
    transient = bool(err.get("is_transient")) or code in TRANSIENT_CODES or status in TRANSIENT_HTTP
    return redact("; ".join(parts), token, page_id), transient


def parse_graph(status: int, raw: bytes, token: str, page_id: str) -> tuple[bool, str, bool]:
    text = raw.decode("utf-8", errors="replace")
    try:
        data = json.loads(text or "{}")
    except json.JSONDecodeError:
        return False, redact(f"HTTP {status}", token, page_id), status in TRANSIENT_HTTP
    if not isinstance(data, dict):
        return False, redact(f"HTTP {status}", token, page_id), status in TRANSIENT_HTTP
    if isinstance(data.get("error"), dict):
        info, transient = _graph_error(status, data, token, page_id)
        return False, info, transient
    if data.get("id") and (status == 0 or 200 <= status < 300):
        return True, visible_post_id(str(data["id"]), page_id), False
    return False, redact(f"HTTP {status}", token, page_id), status in TRANSIENT_HTTP


def parse_page(status: int, raw: bytes, token: str, page_id: str) -> tuple[bool, str]:
    text = raw.decode("utf-8", errors="replace")
    try:
        data = json.loads(text or "{}")
    except json.JSONDecodeError:
        return False, redact(f"HTTP {status}", token, page_id)
    if not isinstance(data, dict):
        return False, redact(f"HTTP {status}", token, page_id)
    if isinstance(data.get("error"), dict):
        info, _transient = _graph_error(status, data, token, page_id)
        return False, info
    name = data.get("name")
    if isinstance(name, str) and name.strip() and (status == 0 or 200 <= status < 300):
        return True, name.strip()
    return False, redact(f"HTTP {status}", token, page_id)


def probe_page(page_id: str, token: str, get) -> tuple[bool, str]:
    """GET /{page-id}?fields=name. The token stays in the query and is never logged."""
    url = (
        f"{GRAPH}/{urllib.parse.quote(page_id, safe='')}"
        f"?fields=name&access_token={urllib.parse.quote(token, safe='')}"
    )
    try:
        status, raw = get(url)
    except Exception as exc:
        return False, redact(str(exc), token, page_id)
    return parse_page(status, raw, token, page_id)


def send_facebook(token: str, page_id: str, payload: dict, *, post, sleep, attempts: int = 4) -> tuple[bool, str]:
    url = f"{GRAPH}/{urllib.parse.quote(page_id, safe='')}/feed"
    data = urllib.parse.urlencode({
        "message": payload["message"],
        "link": payload["link"],
        "access_token": token,
    }).encode("utf-8")
    last = "no response"
    for attempt in range(attempts):
        try:
            status, raw = post(url, data)
        except Exception as exc:
            last = redact(str(exc), token, page_id)
            if attempt == attempts - 1:
                return False, last
            sleep(2)
            continue
        ok, info, transient = parse_graph(status, raw, token, page_id)
        if ok:
            return True, info
        last = info
        if not transient or attempt == attempts - 1:
            return False, last
        sleep(2)
    return False, last


def wait_until_live(item: Item, base: str, *, get, sleep, monotonic, deadline, log,
                    give_up_on_mismatch: bool = False) -> bool:
    url = page_url(base, item.key)
    waits = (15, 30, 45, 60)
    attempt = 0
    while True:
        status, body = get(url)
        ready = status == 200 and is_page_ready(body, item.key, item.title)
        image = og_image_url(body) if status == 200 else ""
        if ready:
            image_status, image_body = get(image) if image else (0, b"")
            ready = image_status == 200 and is_image_ready(image_body)
        if ready:
            log(f"live {url}")
            return True
        detail = f"HTTP {status}"
        if status == 200:
            mismatch = page_mismatch(body, item.key, item.title)
            if mismatch:
                detail = f"HTTP 200, {mismatch} does not match this article"
            elif not image:
                detail = "HTTP 200, missing Open Graph image"
        log(f"waiting for {url} ({detail})")
        if give_up_on_mismatch and status == 200 and page_mismatch(body, item.key, item.title):
            return False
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
    _git(repo, ["git", "config", "user.name", "outpost-times-facebook[bot]"], env)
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
            print("Pushed Facebook state to main.", flush=True)
            return
        print(f"Push failed ({attempt}/3); rebasing onto origin/main.", flush=True)
        print(redact(push.stderr or push.stdout or ""), flush=True)
        pull = _git(repo, ["git", "pull", "--rebase", "-q", "origin", "main"], env, check=False)
        if pull.returncode != 0:
            _git(repo, ["git", "rebase", "--abort"], env, check=False)
            raise SystemExit((pull.stderr or pull.stdout or "could not rebase facebook state").strip())
    raise SystemExit("could not push facebook state")


def _dry_line(action: Action, base: str, get) -> str:
    item = action.item
    if action.kind == "deferred":
        return f"DRY RUN defer {action.bucket} {item.key}: cap reached; left unmarked"
    post = build_post(item, base)
    status, body = get(post["link"])
    live = status == 200 and is_page_ready(body, item.key, item.title)
    if live:
        image = og_image_url(body)
        image_status, image_body = get(image) if image else (0, b"")
        live = image_status == 200 and is_image_ready(image_body)
    return "\n".join([
        f"DRY RUN {action.bucket} {item.kind} {item.key} link={post['link']} live={'yes' if live else 'no'}",
        "message:",
        post["message"],
        "---",
    ])


def _log_secrets(log, token: str, page_id: str) -> None:
    log("FB_PAGE_TOKEN is " + ("configured" if token else "not set") + " (value not printed).")
    log("FB_PAGE_ID is " + ("configured" if page_id else "not set") + " (value not printed).")


def execute(
    items: list[Item],
    state: dict,
    *,
    today: datetime.date,
    now: datetime.datetime,
    token: str,
    page_id: str,
    dry_run: bool,
    mode: str,
    base: str,
    max_wait: float,
    delay: float,
    skip_live_wait: bool,
    http_get,
    sleep,
    monotonic,
    send,
    probe,
    log,
    save,
) -> int:
    mode = normalize_mode(mode)
    actions = plan(items, state, today, mode, now)
    to_send = [action for action in actions if action.kind == "send"]
    deferred = [action for action in actions if action.kind == "deferred"]
    _log_secrets(log, token, page_id)
    pending_news = [item for item in new_items(items, state) if is_news(item)]
    pending_guides = [item for item in new_items(items, state) if not is_news(item)]
    old_unlisted = [item for item in pending_guides if not is_new_guide(item)]
    fresh_guides = [item for item in pending_guides if is_new_guide(item)]
    log(
        f"mode={mode}; old backlog pending {len(old_backlog_items(items, state))} "
        f"(of which {len(old_unlisted)} old guides are outside the stored backlog list); "
        f"news pending {len(pending_news)}; new guides pending {len(fresh_guides)}"
    )

    def report_probe() -> bool:
        if not token or not page_id:
            return False
        ok, info = probe()
        info = redact(info, token, page_id)
        if ok:
            log(f"Facebook Page reachable: {info}")
            if not page_name_ok(info):
                log(f"::warning title=Facebook::Page name {info!r} does not look like Outpost Times")
            return True
        log(f"::warning title=Facebook::could not reach the Page ({info})")
        return False

    if dry_run:
        reachable = report_probe() if token and page_id else True
        other = "push" if normalize_mode(mode) != "push" else "schedule"
        other_send = [x for x in plan(items, state, today, other, now) if x.kind == "send"]
        log(
            f"DRY RUN preview for mode={other}: would send "
            + (", ".join(f"{x.bucket} {x.item.key}" for x in other_send) or "nothing")
        )
        if not actions:
            log("DRY RUN nothing new to post.")
        for action in actions:
            log(_dry_line(action, base, http_get))
        log(
            "DRY RUN summary: "
            f"would send {sum(a.kind == 'send' and a.bucket == 'news' for a in actions)} news, "
            f"would send {sum(a.kind == 'send' and a.bucket == 'new' for a in actions)} new, "
            f"would send {sum(a.kind == 'send' and a.bucket == 'backlog' for a in actions)} backlog, "
            f"deferred {len(deferred)}, page_reachable={'yes' if reachable else 'no'}. "
            "Nothing was published and the state file was not changed."
        )
        return 0

    if not token or not page_id:
        log(
            "::notice title=Facebook::FB_PAGE_TOKEN or FB_PAGE_ID is not set, so nothing was posted "
            f"({len(to_send)} post(s) pending). The state file was not changed."
        )
        return 0

    reachable = report_probe()
    if not to_send:
        log(
            f"Facebook: sent 0 news, 0 new, 0 backlog, deferred {len(deferred)}, failed 0"
        )
        return 0

    if not reachable:
        log("::warning title=Facebook::Page was not reachable; nothing was posted. Will retry next run.")
        return 0

    deadline = monotonic() + max_wait
    failures: list[str] = []
    sent_news = sent_new = sent_backlog = 0
    dirty = False

    def flush() -> bool:
        nonlocal dirty
        if not dirty:
            return True
        try:
            save()
        except SystemExit as exc:
            log(f"::error title=Facebook::{redact(str(exc), token, page_id)}")
            return False
        dirty = False
        return True

    # Backlog: one planned item plus the deferred backlog items behind it as
    # fallbacks. If a backlog item fails (page does not match or is not live),
    # it is logged, left unmarked, and the next backlog
    # item is tried, so one broken item cannot block the queue. At most one
    # backlog item is posted per run.
    backlog_fallbacks = [
        action for action in deferred
        if action.bucket == "backlog" and action.item.key not in {a.item.key for a in to_send}
    ]
    sendable: list[Action] = []
    backlog_added = False
    for action in to_send:
        if action.bucket == "backlog":
            if backlog_added:
                continue
            backlog_added = True
            sendable.append(action)
            sendable.extend(backlog_fallbacks[:BACKLOG_FALLBACKS])
        else:
            sendable.append(action)
    backlog_done = False
    backlog_skipped = 0
    for index, action in enumerate(sendable):
        item = action.item
        is_backlog = action.bucket == "backlog"
        if is_backlog and backlog_done:
            continue
        if not flush():
            return 1
        if is_backlog and not skip_live_wait and monotonic() >= deadline and index > 0:
            # Give a fallback at least one look even if earlier items used the wait budget.
            deadline = monotonic()
        if not skip_live_wait and not wait_until_live(
            item, base, get=http_get, sleep=sleep, monotonic=monotonic, deadline=deadline, log=log,
            give_up_on_mismatch=is_backlog,
        ):
            failures.append(f"{item.key}: page was not live in time")
            log(f"::warning title=Facebook::{failures[-1]}")
            if is_backlog:
                backlog_skipped += 1
                log(f"::warning title=Facebook::backlog {item.key} skipped this run and left unmarked; trying the next backlog item")
            continue
        post = build_post(item, base)
        if mentions_language(post["message"]):
            failures.append(f"{item.key}: message still mentions language; not posted")
            log(f"::warning title=Facebook::{failures[-1]}")
            if is_backlog:
                backlog_skipped += 1
            continue
        ok, info = send(post)
        info = redact(info, token, page_id)
        if not ok:
            failures.append(f"{item.key}: {info}")
            log(f"::warning title=Facebook::{failures[-1]}")
            if is_backlog:
                backlog_skipped += 1
                # A Graph API error (token, permissions, rate limit) would hit
                # every item, so do not walk the queue; retry next run.
                log(f"::warning title=Facebook::backlog {item.key} left unmarked; Facebook rejected the post, so no other backlog item is tried this run")
                backlog_done = True
            continue
        if is_backlog:
            backlog_done = True
        mark(state, item.key, "sent", now, bucket=action.bucket, post_id=info)
        record_usage(state, today, action.bucket)
        dirty = True
        if action.bucket == "news":
            sent_news += 1
        elif action.bucket == "new":
            sent_new += 1
        else:
            sent_backlog += 1
        log(f"sent {action.bucket} {item.key} link={post['link']} post={info or '-'}")
        if not flush():
            return 1
        more = index < len(sendable) - 1
        if more and delay:
            log(f"pause {delay:g}s")
            sleep(delay)
    if not flush():
        return 1
    log(
        f"Facebook: sent {sent_news} news, {sent_new} new, {sent_backlog} backlog, "
        f"deferred {len(deferred)}, failed {len(failures)}"
    )
    # Graph / live failures stay unmarked for the next run and do not fail the job.
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Post Outpost Times articles to the Facebook Page.")
    parser.add_argument("--dry-run", action="store_true", help="print posts without publishing or writing state")
    parser.add_argument("--write-seed", action="store_true", help="write the initial backlog state and exit")
    parser.add_argument("--mode", default=os.environ.get("FB_MODE", "push"), help="push or schedule")
    parser.add_argument("--skip-live-wait", action="store_true", help="do not wait for GitHub Pages")
    parser.add_argument("--state", default=DEFAULT_STATE)
    parser.add_argument("--base", default=os.environ.get("BASE") or "")
    parser.add_argument("--today", default=os.environ.get("TODAY") or "")
    parser.add_argument("--delay", type=float, default=env_float("FB_POST_DELAY", NEWS_POST_DELAY))
    parser.add_argument("--max-wait", type=float, default=env_float("FB_MAX_WAIT", 360))
    args = parser.parse_args(argv)
    dry_run = args.dry_run or env_flag("DRY_RUN")
    token = os.environ.get("FB_PAGE_TOKEN", "").strip()
    page_id = os.environ.get("FB_PAGE_ID", "").strip()
    today = datetime.date.fromisoformat(args.today) if args.today else cyprus_today()
    cfg = load_site()
    items = collect_items()
    if args.write_seed:
        state = initial_state(items)
        save_state(args.state, state)
        print(f"Wrote {len(state['backlog'])} backlog URLs to {args.state}; nothing was posted.")
        return 0
    state = load_state(args.state)
    base = (args.base or site_base(cfg)).rstrip("/")
    push = env_flag("PUSH_STATE") and not dry_run and bool(token) and bool(page_id)

    def save() -> None:
        save_state(args.state, state)
        if push:
            commit_and_push(REPO, args.state)

    def send(payload: dict) -> tuple[bool, str]:
        return send_facebook(token, page_id, payload, post=http_post, sleep=time.sleep)

    def probe() -> tuple[bool, str]:
        return probe_page(page_id, token, http_get)

    return execute(
        items,
        state,
        today=today,
        now=utcnow(),
        token=token,
        page_id=page_id,
        dry_run=dry_run,
        mode=args.mode,
        base=base,
        max_wait=args.max_wait,
        delay=args.delay,
        skip_live_wait=args.skip_live_wait or env_flag("SKIP_LIVE_WAIT"),
        http_get=http_get,
        sleep=time.sleep,
        monotonic=time.monotonic,
        send=send,
        probe=probe,
        log=lambda message: print(redact(message, token, page_id), flush=True),
        save=save,
    )


if __name__ == "__main__":
    try:
        sys.exit(main())
    except SystemExit as exc:
        if isinstance(exc.code, int):
            raise
        print(exc.code or exc, file=sys.stderr)
        sys.exit(1)
