# -*- coding: utf-8 -*-
"""Create forum topics in the Outpost Times Serbia discussion group.

Do not run this until @Cynews24_poster_bot is an administrator of the
linked Serbia chat, with permission to manage topics, and Topics are
enabled (is_forum). The bot can already post to the channel
@outposttimes_serbia; the discussion group is a separate chat.

Usage (token is read from the environment, never printed):

  TELEGRAM_BOT_TOKEN=... python3 site-src/serbia_forum_setup.py \\
      --chat -1005849595139

  python3 site-src/serbia_forum_setup.py --chat @outposttimes_serbia

  python3 site-src/serbia_forum_setup.py --chat 'https://t.me/+invite'

--chat may be a numeric id, @username, a t.me link, or the public
channel @outposttimes_serbia (the script then follows linked_chat_id).

--dry-run only checks access and prints the welcome messages.
--update-site-json writes topic ids into site.json
telegram_chats.serbia.topics so news can be routed to «📰 Новости».
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

SRC = os.path.dirname(os.path.abspath(__file__))
SITE_JSON = os.path.join(SRC, "site.json")
DEFAULT_CHANNEL = "@outposttimes_serbia"
DEFAULT_CHAT_ID = -1005849595139

TOPICS = [
    {
        "key": "news",
        "name": "📰 Новости",
        "text": (
            "Здесь появляются новости Сербии с сайта outposttimes.com — "
            "можно обсуждать прямо в этой теме."
        ),
    },
    {
        "key": "residence",
        "name": "🪪 ВНЖ и документы",
        "text": (
            "Вопросы про белый картон, ВНЖ, единое разрешение и другие документы — "
            "в этой теме. Пожалуйста, не публикуйте сканы паспортов, карт и справок."
        ),
    },
    {
        "key": "housing",
        "name": "🏠 Жильё и аренда",
        "text": (
            "Аренда, поиск квартиры, районы Белграда, Нови-Сада и Ниша. "
            "Если сдаёте или ищете жильё — напишите город, срок и бюджет."
        ),
    },
    {
        "key": "work",
        "name": "💼 Работа и налоги",
        "text": (
            "Работа, паушал, налоги и оформление в Сербии. "
            "Вакансии тоже сюда: укажите город и формат занятости."
        ),
    },
    {
        "key": "market",
        "name": "🛒 Барахолка",
        "text": (
            "Купить, продать или отдать вещи в Сербии. Один лот — одно сообщение, "
            "с городом и ценой. Без рекламы сторонних услуг."
        ),
    },
    {
        "key": "chat",
        "name": "☕ Общение",
        "text": (
            "Свободное общение: встречи, советы и вопросы, которые не подходят "
            "к другим темам. Будьте доброжелательны и не переходите на личности."
        ),
    },
]


def token_from_env() -> str:
    return (
        os.environ.get("TELEGRAM_BOT_TOKEN", "").strip()
        or os.environ.get("TELEGRAM_BOT_TOKEN_CYNEWS24", "").strip()
    )


def api(token: str, method: str, **params):
    url = f"https://api.telegram.org/bot{token}/{method}"
    data = json.dumps(params, ensure_ascii=False).encode("utf-8")
    req = urllib.request.Request(url, data=data, headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        raw = exc.read().decode("utf-8", errors="replace")
        try:
            return json.loads(raw)
        except json.JSONDecodeError:
            return {"ok": False, "description": f"HTTP {exc.code}", "error_code": exc.code}


def redact(text: str, token: str) -> str:
    if token and token in text:
        return text.replace(token, "***")
    return text


def resolve_chat(token: str, raw: str):
    value = (raw or "").strip()
    if value.startswith("https://t.me/") or value.startswith("http://t.me/"):
        path = value.split("t.me/", 1)[1]
        if path.startswith("+") or path.startswith("joinchat/"):
            return value  # invite link — Bot API accepts some, may fail
        username = path.split("/")[0].split("?")[0].lstrip("@")
        return f"@{username}"
    return value


def load_site() -> dict:
    with open(SITE_JSON, encoding="utf-8") as handle:
        return json.load(handle)


def save_site_topics(topic_ids: dict[str, int], chat_id: int | None = None, url: str = "") -> None:
    data = load_site()
    chats = data.setdefault("telegram_chats", {})
    serbia = chats.setdefault("serbia", {})
    topics = dict(serbia.get("topics") or {})
    topics.update(topic_ids)
    serbia["topics"] = topics
    serbia["chat_id"] = int(chat_id) if chat_id is not None else DEFAULT_CHAT_ID
    if url:
        serbia["url"] = url
    temporary = SITE_JSON + ".tmp"
    with open(temporary, "w", encoding="utf-8") as handle:
        json.dump(data, handle, ensure_ascii=False, indent=2)
        handle.write("\n")
    os.replace(temporary, SITE_JSON)


def report_access(me: dict, chat: dict, member: dict, chat_ref: str) -> list[str]:
    missing = []
    username = (me.get("result") or {}).get("username") or "unknown"
    print(f"bot @{username}")
    if not chat.get("ok"):
        desc = chat.get("description") or "getChat failed"
        print(f"getChat {chat_ref}: FAIL — {desc}")
        if chat.get("error_code") == 403 or "not a member" in desc.lower():
            missing.append(
                f"bot @{username} is not a member of the discussion group; "
                f"add @{username} as an administrator with permission to manage topics"
            )
        else:
            missing.append(f"cannot read the discussion group: {desc}")
        return missing
    info = chat["result"]
    print(
        f"chat id={info.get('id')} type={info.get('type')} "
        f"title={info.get('title')!r} is_forum={info.get('is_forum')}"
    )
    if info.get("invite_link"):
        print(f"invite_link={info['invite_link']}")
    if not info.get("is_forum"):
        missing.append("topics are not enabled on the discussion group (is_forum is false); turn on Topics in Telegram")
    if not member.get("ok"):
        desc = member.get("description") or "getChatMember failed"
        print(f"getChatMember: FAIL — {desc}")
        missing.append(
            f"bot @{username} is not a member of the discussion group; "
            f"add @{username} as an administrator with permission to manage topics"
        )
        return missing
    status = (member.get("result") or {}).get("status")
    can_topics = (member.get("result") or {}).get("can_manage_topics")
    print(f"bot status={status} can_manage_topics={can_topics}")
    if status not in {"administrator", "creator"}:
        missing.append(
            f"bot @{username} is in the group as {status}, not an admin; "
            f"promote @{username} to administrator with permission to manage topics"
        )
    elif can_topics is False:
        missing.append(
            f"bot @{username} is an admin but cannot manage topics; "
            f"enable «Manage topics» for @{username}"
        )
    return missing


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Create Serbia Telegram forum topics and welcome posts.")
    parser.add_argument("--chat", default="", help="chat id, @username, invite link, or @outposttimes_serbia")
    parser.add_argument("--dry-run", action="store_true", help="check access and print messages, do not create topics")
    parser.add_argument("--update-site-json", action="store_true", help="write topic ids into site.json")
    parser.add_argument("--pause", type=float, default=1.5)
    args = parser.parse_args(argv)

    token = token_from_env()
    if not token:
        print("TELEGRAM_BOT_TOKEN is not set (value not printed).", file=sys.stderr)
        return 1
    print("TELEGRAM_BOT_TOKEN is configured (value not printed).")

    me = api(token, "getMe")
    if not me.get("ok"):
        print("getMe failed:", redact(str(me.get("description")), token), file=sys.stderr)
        return 1
    bot_id = me["result"]["id"]
    bot_username = me["result"].get("username") or ""

    raw = args.chat.strip() or DEFAULT_CHANNEL
    chat_ref = resolve_chat(token, raw)

    chat = api(token, "getChat", chat_id=chat_ref)
    # If the user passed the public channel, follow the linked discussion group.
    if chat.get("ok") and (chat["result"].get("type") == "channel") and chat["result"].get("linked_chat_id"):
        linked = chat["result"]["linked_chat_id"]
        print(f"{chat_ref} is a channel; following linked_chat_id={linked}")
        chat_ref = linked
        chat = api(token, "getChat", chat_id=chat_ref)

    member = api(token, "getChatMember", chat_id=chat_ref, user_id=bot_id)
    missing = report_access(me, chat, member, str(chat_ref))
    if missing:
        print("Cannot create topics yet:")
        for item in missing:
            print(f"- {item}")
        print(f"Bot username: @{bot_username}" if bot_username else "Bot username: unknown")
        return 2

    if args.dry_run:
        print("DRY RUN welcome messages:")
        for topic in TOPICS:
            print(f"--- {topic['name']} ---")
            print(topic["text"])
        print("Nothing was created.")
        return 0

    topic_ids: dict[str, int] = {}
    for topic in TOPICS:
        created = None
        for attempt in range(1, 5):
            created = api(token, "createForumTopic", chat_id=chat_ref, name=topic["name"])
            if created.get("ok"):
                break
            desc = created.get("description") or ""
            print(
                f"createForumTopic {topic['name']} attempt {attempt}: FAIL — {desc}",
                file=sys.stderr,
            )
            # CHANNEL_FORUM_MISSING / "chat is not a forum" can be transient
            # right after Topics are toggled. Wait and retry.
            if attempt < 4 and (
                "CHANNEL_FORUM_MISSING" in desc or "not a forum" in desc.lower()
            ):
                time.sleep(max(args.pause, 3) * attempt)
                continue
            return 1
        result = created["result"]
        thread_id = result.get("message_thread_id")
        if thread_id is None:
            print(f"createForumTopic {topic['name']}: no message_thread_id", file=sys.stderr)
            return 1
        topic_ids[topic["key"]] = int(thread_id)
        print(f"created {topic['name']} id={thread_id}")
        posted = api(
            token,
            "sendMessage",
            chat_id=chat_ref,
            message_thread_id=int(thread_id),
            text=topic["text"],
        )
        if not posted.get("ok"):
            print(f"welcome in {topic['name']}: FAIL — {posted.get('description')}", file=sys.stderr)
            return 1
        print(f"welcome posted in {topic['name']} message_id={posted['result'].get('message_id')}")
        time.sleep(args.pause)

    print("topic ids:", json.dumps(topic_ids, ensure_ascii=False))
    if args.update_site_json:
        try:
            numeric_chat = int(chat_ref)
        except (TypeError, ValueError):
            numeric_chat = DEFAULT_CHAT_ID
        invite = ""
        info = chat.get("result") or {}
        if info.get("invite_link"):
            invite = info["invite_link"]
        save_site_topics(topic_ids, chat_id=numeric_chat, url=invite)
        print("Wrote topic ids to site.json telegram_chats.serbia.topics")
        print("Re-run the site build and commit the updated site.json if you want news routed to «📰 Новости».")
    else:
        print("Pass --update-site-json to store these ids in site.json.")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except KeyboardInterrupt:
        sys.exit(130)
