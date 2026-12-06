# -*- coding: utf-8 -*-
"""Set up the Outpost Times Brazil Telegram channel and forum chat.

Channel @outposttimes_brazil, chat @chat_outposttimes_brazil (an unlinked
forum: Telegram forbids topics in a group linked to a channel).
@Cynews24_poster_bot must be an administrator of both, with permission to
manage topics in the chat. The token is read from the environment and is
never printed.

  python3 site-src/brazil_forum_setup.py --dry-run
  python3 site-src/brazil_forum_setup.py --photos --descriptions
  python3 site-src/brazil_forum_setup.py --topics --update-site-json
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import time
import urllib.request

import serbia_forum_setup as base
from serbia_forum_setup import api, redact, token_from_env

SRC = os.path.dirname(os.path.abspath(__file__))
SITE_JSON = os.path.join(SRC, "site.json")
CHANNEL = "@outposttimes_brazil"
CHAT = "@chat_outposttimes_brazil"
CHAT_LINK = "https://t.me/chat_outposttimes_brazil"
PHOTO = "/workspace/tg-avatar-brazil.jpg"

CHANNEL_DESCRIPTION = (
    "Новости Бразилии для тех, кто живёт здесь или переезжает: визы и ВНЖ, CPF, "
    "банки и Pix, налоги, аренда, цены. Сайт: outposttimes.com Чат: " + CHAT_LINK
)
CHAT_DESCRIPTION = (
    "Общение для тех, кто живёт в Бразилии или собирается переехать: документы и ВНЖ, "
    "жильё, работа, барахолка и просто разговоры. Новости: @outposttimes_brazil"
)

GENERAL_WELCOME = (
    "Добро пожаловать в чат Outpost Times · Бразилия! 🇧🇷\n\n"
    "Здесь собираются те, кто живёт в Бразилии или только готовится к переезду. "
    "Выберите тему под свой вопрос: документы и ВНЖ, жильё, работа и налоги, "
    "барахолка или просто общение.\n\n"
    "Свежие новости и гайды — в канале @outposttimes_brazil и на сайте outposttimes.com. "
    "Будьте доброжелательны, не публикуйте личные документы и не присылайте рекламу без согласования."
)

TOPICS = [
    {
        "key": "news",
        "name": "📰 Новости",
        "text": (
            "Здесь появляются новости Бразилии с сайта outposttimes.com — "
            "можно обсуждать прямо в этой теме."
        ),
    },
    {
        "key": "residence",
        "name": "🪪 ВНЖ, CPF и документы",
        "text": (
            "Визы, ВНЖ, CPF, Polícia Federal, переводы и апостили — вопросы и опыт сюда. "
            "Пожалуйста, не публикуйте сканы паспортов, карт и справок."
        ),
    },
    {
        "key": "housing",
        "name": "🏠 Жильё и аренда",
        "text": (
            "Аренда, поиск квартиры, районы Рио, Сан-Паулу и других городов. "
            "Если сдаёте или ищете жильё — напишите город, срок и бюджет."
        ),
    },
    {
        "key": "work",
        "name": "💼 Работа, налоги и деньги",
        "text": (
            "Работа, удалёнка, налоги, банки, Pix и переводы в Бразилии. "
            "Вакансии тоже сюда: укажите город и формат занятости."
        ),
    },
    {
        "key": "market",
        "name": "🛒 Барахолка",
        "text": (
            "Купить, продать или отдать вещи в Бразилии. Один лот — одно сообщение, "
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


def upload_photo(token: str, chat, path: str) -> dict:
    import telegram_post as tg
    with open(path, "rb") as fh:
        content = fh.read()
    body, ctype = tg.multipart_body([("chat_id", str(chat))], os.path.basename(path), content, "image/jpeg")
    req = urllib.request.Request(
        f"https://api.telegram.org/bot{token}/setChatPhoto", data=body, headers={"Content-Type": ctype}
    )
    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            return json.loads(resp.read().decode())
    except urllib.error.HTTPError as exc:
        return json.loads(exc.read().decode(errors="replace"))


def check(token: str):
    me = api(token, "getMe")
    bot_id = me["result"]["id"]
    out = {}
    problems = []
    for label, ref in (("channel", CHANNEL), ("chat", CHAT)):
        info = api(token, "getChat", chat_id=ref)
        if not info.get("ok"):
            problems.append(f"{label} {ref}: {info.get('description')}")
            continue
        res = info["result"]
        member = api(token, "getChatMember", chat_id=res["id"], user_id=bot_id).get("result") or {}
        print(f"{label} {ref} id={res['id']} type={res['type']} is_forum={res.get('is_forum')} "
              f"linked={res.get('linked_chat_id')} bot={member.get('status')} "
              f"manage_topics={member.get('can_manage_topics')}")
        out[label] = res["id"]
        if member.get("status") not in ("administrator", "creator"):
            problems.append(f"{label}: bot is not admin")
        if label == "chat":
            if not res.get("is_forum"):
                problems.append("chat: topics are off")
            if res.get("linked_chat_id"):
                problems.append("chat: linked to a channel")
            if member.get("can_manage_topics") is False:
                problems.append("chat: bot cannot manage topics")
    return out, problems


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--photos", action="store_true")
    ap.add_argument("--descriptions", action="store_true")
    ap.add_argument("--topics", action="store_true")
    ap.add_argument("--update-site-json", action="store_true")
    ap.add_argument("--pause", type=float, default=1.5)
    args = ap.parse_args(argv)
    token = token_from_env()
    if not token:
        print("token not set", file=sys.stderr)
        return 1
    ids, problems = check(token)
    if problems:
        print("STOP:", "; ".join(problems))
        return 2
    if args.dry_run:
        print("channel description:", len(CHANNEL_DESCRIPTION), CHANNEL_DESCRIPTION)
        return 0
    if args.photos:
        for label in ("channel", "chat"):
            r = upload_photo(token, ids[label], PHOTO)
            print("photo", label, r.get("ok"), redact(str(r.get("description") or ""), token))
    if args.descriptions:
        assert len(CHANNEL_DESCRIPTION) <= 255
        for label, text in (("channel", CHANNEL_DESCRIPTION), ("chat", CHAT_DESCRIPTION)):
            r = api(token, "setChatDescription", chat_id=ids[label], description=text)
            print("description", label, r.get("ok"), r.get("description") if not r.get("ok") else "")
    if args.topics:
        chat_id = ids["chat"]
        g = api(token, "sendMessage", chat_id=chat_id, text=GENERAL_WELCOME, disable_web_page_preview=True)
        if not g.get("ok"):
            print("general welcome FAIL", g.get("description"))
            return 1
        general_id = g["result"]["message_id"]
        print("general welcome message_id", general_id)
        topic_ids = {}
        for t in TOPICS:
            created = None
            for attempt in range(1, 5):
                created = api(token, "createForumTopic", chat_id=chat_id, name=t["name"])
                if created.get("ok"):
                    break
                print("createForumTopic FAIL", t["name"], created.get("description"), file=sys.stderr)
                time.sleep(3 * attempt)
            if not created.get("ok"):
                return 1
            tid = int(created["result"]["message_thread_id"])
            topic_ids[t["key"]] = tid
            p = api(token, "sendMessage", chat_id=chat_id, message_thread_id=tid, text=t["text"])
            print("topic", t["name"], tid, "welcome", p.get("ok"), p["result"]["message_id"] if p.get("ok") else p.get("description"))
            time.sleep(args.pause)
        pin = api(token, "pinChatMessage", chat_id=chat_id, message_id=general_id, disable_notification=True)
        print("pin", pin.get("ok"), pin.get("description") if not pin.get("ok") else "")
        print("topic ids:", json.dumps(topic_ids, ensure_ascii=False))
        if args.update_site_json:
            with open(SITE_JSON, encoding="utf-8") as fh:
                data = json.load(fh)
            br = data["telegram_chats"].setdefault("brazil", {})
            br["topics"] = topic_ids
            with open(SITE_JSON + ".tmp", "w", encoding="utf-8") as fh:
                json.dump(data, fh, ensure_ascii=False, indent=2)
                fh.write("\n")
            os.replace(SITE_JSON + ".tmp", SITE_JSON)
            print("site.json topics written")
    return 0


if __name__ == "__main__":
    sys.exit(main())
