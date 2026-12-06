# -*- coding: utf-8 -*-
"""Set up Outpost Times NZ and Paraguay Telegram channels and forum chats.

Chats stay unlinked forums: Telegram removes topics if a group is linked
to a channel as its discussion group. Do not link them.

  python3 site-src/nz_py_forum_setup.py --dry-run
  python3 site-src/nz_py_forum_setup.py --photos --descriptions --invites --topics --pin-channels
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import time
import urllib.request

from serbia_forum_setup import api, redact, token_from_env

SRC = os.path.dirname(os.path.abspath(__file__))

# Kelli's invite links, verified via the public t.me preview titles
# (the first link she sent is the chat, the second is the channel).
PY_CHANNEL_ID = -1006058791275
PY_CHAT_ID = -1005875098033
PY_CHANNEL_INVITE = "https://t.me/+pHolhD7U3MplZDc0"
PY_CHAT_INVITE = "https://t.me/+jp9NdQOldjJjNTRk"

NZ_CHANNEL_ID = -1005967854263
NZ_CHAT_ID = -1005602737754
NZ_CHANNEL_PUBLIC = "https://t.me/outposttimes_nz"
NZ_CHANNEL_USERNAME = "@outposttimes_nz"

NZ_CHANNEL_DESCRIPTION = (
    "Новости и гайды для тех, кто живёт в Новой Зеландии или переезжает: визы, "
    "ПМЖ, работа, налоги, аренда, цены. Окленд, Веллингтон, Крайстчерч. "
    "Сайт: outposttimes.com"
)
PY_CHANNEL_DESCRIPTION = (
    "Новости и гайды для тех, кто живёт в Парагвае или переезжает: ВНЖ и ПМЖ, "
    "документы, банки, цены, безопасность, медицина. Асунсьон и вся страна. "
    "Сайт: outposttimes.com"
)
NZ_CHAT_DESCRIPTION = (
    "Общение для тех, кто живёт в Новой Зеландии или собирается переехать: "
    "визы и ВНЖ, жильё, работа, барахолка и знакомства. Новости: @outposttimes_nz"
)
PY_CHAT_DESCRIPTION = (
    "Общение для тех, кто живёт в Парагвае или собирается переехать: "
    "ВНЖ и документы, жильё, банки, барахолка и знакомства. "
    "Новости: " + PY_CHANNEL_INVITE
)

NZ_GENERAL = (
    "Добро пожаловать в чат Outpost Times — Новая Зеландия! 🇳🇿\n\n"
    "Здесь собираются те, кто живёт в Новой Зеландии или только готовится к переезду. "
    "Выберите тему под свой вопрос: визы и ВНЖ, жильё, работа и налоги, "
    "барахолка или знакомства.\n\n"
    "Свежие новости и гайды — в канале @outposttimes_nz и на сайте outposttimes.com. "
    "Будьте доброжелательны, не публикуйте личные документы и не присылайте рекламу без согласования."
)
PY_GENERAL = (
    "Добро пожаловать в чат Outpost Times — Парагвай! 🇵🇾\n\n"
    "Здесь собираются те, кто живёт в Парагвае или только готовится к переезду. "
    "Выберите тему под свой вопрос: ВНЖ и документы, жильё, банки и деньги, "
    "барахолка или знакомства.\n\n"
    "Свежие новости и гайды — в канале и на сайте outposttimes.com. "
    "Ссылка на канал: " + PY_CHANNEL_INVITE + "\n"
    "Будьте доброжелательны, не публикуйте личные документы и не присылайте рекламу без согласования."
)

NZ_TOPICS = [
    {
        "key": "news",
        "name": "📰 Новости",
        "text": (
            "Здесь появляются новости Новой Зеландии с сайта outposttimes.com — "
            "можно обсуждать прямо в этой теме."
        ),
    },
    {
        "key": "residence",
        "name": "🪪 Визы, ВНЖ и ПМЖ",
        "text": (
            "Визы, Resident Visa, Permanent Resident Visa, гражданство и документы — "
            "вопросы и опыт сюда. Пожалуйста, не публикуйте сканы паспортов, карт и справок."
        ),
    },
    {
        "key": "housing",
        "name": "🏠 Жильё и аренда",
        "text": (
            "Аренда, поиск квартиры, районы Окленда, Веллингтона и Крайстчерча. "
            "Если сдаёте или ищете жильё — напишите город, срок и бюджет."
        ),
    },
    {
        "key": "work",
        "name": "💼 Работа, налоги и деньги",
        "text": (
            "Работа, удалёнка, налоги, IRD, банки и KiwiSaver в Новой Зеландии. "
            "Вакансии тоже сюда: укажите город и формат занятости."
        ),
    },
    {
        "key": "market",
        "name": "🛒 Барахолка",
        "text": (
            "Купить, продать или отдать вещи в Новой Зеландии. Один лот — одно сообщение, "
            "с городом и ценой. Без рекламы сторонних услуг."
        ),
    },
    {
        "key": "chat",
        "name": "☕ Знакомства и общение",
        "text": (
            "Знакомства, встречи, советы и вопросы, которые не подходят к другим темам. "
            "Будьте доброжелательны и не переходите на личности."
        ),
    },
]

PY_TOPICS = [
    {
        "key": "news",
        "name": "📰 Новости",
        "text": (
            "Здесь появляются новости Парагвая с сайта outposttimes.com — "
            "можно обсуждать прямо в этой теме."
        ),
    },
    {
        "key": "residence",
        "name": "🪪 ВНЖ, ПМЖ и документы",
        "text": (
            "ВНЖ, ПМЖ, гражданство, cédula, апостили и переводы — вопросы и опыт сюда. "
            "Пожалуйста, не публикуйте сканы паспортов, карт и справок."
        ),
    },
    {
        "key": "housing",
        "name": "🏠 Жильё и аренда",
        "text": (
            "Аренда, поиск квартиры, районы Асунсьона и других городов. "
            "Если сдаёте или ищете жильё — напишите город, срок и бюджет."
        ),
    },
    {
        "key": "work",
        "name": "💼 Работа, банки и деньги",
        "text": (
            "Работа, банки, гуарани и доллары, переводы в Парагвае. "
            "Вакансии тоже сюда: укажите город и формат занятости."
        ),
    },
    {
        "key": "market",
        "name": "🛒 Барахолка",
        "text": (
            "Купить, продать или отдать вещи в Парагвае. Один лот — одно сообщение, "
            "с городом и ценой. Без рекламы сторонних услуг."
        ),
    },
    {
        "key": "chat",
        "name": "☕ Знакомства и общение",
        "text": (
            "Знакомства, встречи, советы и вопросы, которые не подходят к другим темам. "
            "Будьте доброжелательны и не переходите на личности."
        ),
    },
]


def upload_photo(token: str, chat, path: str) -> dict:
    import telegram_post as tg
    with open(path, "rb") as fh:
        content = fh.read()
    body, ctype = tg.multipart_body(
        [("chat_id", str(chat))], os.path.basename(path), content, "image/jpeg"
    )
    req = urllib.request.Request(
        f"https://api.telegram.org/bot{token}/setChatPhoto",
        data=body,
        headers={"Content-Type": ctype},
    )
    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            return json.loads(resp.read().decode())
    except urllib.error.HTTPError as exc:
        return json.loads(exc.read().decode(errors="replace"))


def inspect(token: str, label: str, chat_id: int) -> dict:
    info = api(token, "getChat", chat_id=chat_id)
    if not info.get("ok"):
        print(f"{label}: FAIL {info.get('description')}")
        return info
    res = info["result"]
    print(
        f"{label} id={res['id']} type={res['type']} title={res.get('title')!r} "
        f"username={res.get('username')!r} is_forum={res.get('is_forum')} "
        f"linked={res.get('linked_chat_id')} desc_len={len(res.get('description') or '')}"
    )
    return info


def create_topics(token: str, chat_id: int, general: str, topics: list, pause: float) -> dict:
    g = api(token, "sendMessage", chat_id=chat_id, text=general, disable_web_page_preview=True)
    if not g.get("ok"):
        print("general welcome FAIL", g.get("description"))
        return {}
    general_id = g["result"]["message_id"]
    print("general welcome message_id", general_id)
    topic_ids = {}
    for t in topics:
        created = None
        for attempt in range(1, 5):
            created = api(token, "createForumTopic", chat_id=chat_id, name=t["name"])
            if created.get("ok"):
                break
            print("createForumTopic FAIL", t["name"], created.get("description"), file=sys.stderr)
            time.sleep(3 * attempt)
        if not created.get("ok"):
            return {}
        tid = int(created["result"]["message_thread_id"])
        topic_ids[t["key"]] = tid
        p = api(token, "sendMessage", chat_id=chat_id, message_thread_id=tid, text=t["text"])
        print(
            "topic", t["name"], tid, "welcome",
            p.get("ok"), p["result"]["message_id"] if p.get("ok") else p.get("description"),
        )
        time.sleep(pause)
    pin = api(token, "pinChatMessage", chat_id=chat_id, message_id=general_id, disable_notification=True)
    print("pin general", pin.get("ok"), pin.get("description") if not pin.get("ok") else "")
    return topic_ids


def pin_channel(token: str, channel_id: int, text: str, chat_url: str) -> None:
    markup = {
        "inline_keyboard": [[{"text": "💬 Перейти в чат", "url": chat_url}]]
    }
    sent = api(
        token,
        "sendMessage",
        chat_id=channel_id,
        text=text,
        disable_web_page_preview=True,
        reply_markup=markup,
    )
    if not sent.get("ok"):
        print("channel intro FAIL", sent.get("description"))
        return
    mid = sent["result"]["message_id"]
    pin = api(token, "pinChatMessage", chat_id=channel_id, message_id=mid, disable_notification=True)
    print("channel pinned", mid, pin.get("ok"), pin.get("description") if not pin.get("ok") else "")


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--photos", action="store_true")
    ap.add_argument("--descriptions", action="store_true")
    ap.add_argument("--invites", action="store_true")
    ap.add_argument("--topics", action="store_true")
    ap.add_argument("--pin-channels", action="store_true")
    ap.add_argument("--pause", type=float, default=1.5)
    args = ap.parse_args(argv)
    token = token_from_env()
    if not token:
        print("token not set", file=sys.stderr)
        return 1

    for label, cid in (
        ("NZ channel", NZ_CHANNEL_ID),
        ("NZ chat", NZ_CHAT_ID),
        ("PY channel", PY_CHANNEL_ID),
        ("PY chat", PY_CHAT_ID),
    ):
        inspect(token, label, cid)

    assert len(NZ_CHANNEL_DESCRIPTION) <= 255
    assert len(PY_CHANNEL_DESCRIPTION) <= 255
    assert len(NZ_CHAT_DESCRIPTION) <= 255
    assert len(PY_CHAT_DESCRIPTION) <= 255

    if args.dry_run:
        print("NZ channel desc", len(NZ_CHANNEL_DESCRIPTION), NZ_CHANNEL_DESCRIPTION)
        print("PY channel desc", len(PY_CHANNEL_DESCRIPTION), PY_CHANNEL_DESCRIPTION)
        print("NZ chat desc", len(NZ_CHAT_DESCRIPTION), NZ_CHAT_DESCRIPTION)
        print("PY chat desc", len(PY_CHAT_DESCRIPTION), PY_CHAT_DESCRIPTION)
        return 0

    result = {
        "py_channel_invite": PY_CHANNEL_INVITE,
        "py_chat_invite": PY_CHAT_INVITE,
        "nz_channel_url": NZ_CHANNEL_PUBLIC,
        "nz_chat_invite": "",
        "nz_topics": {},
        "py_topics": {},
    }

    if args.photos:
        for label, cid, path in (
            ("NZ chat", NZ_CHAT_ID, "/workspace/tg-avatar-nz.jpg"),
            ("PY chat", PY_CHAT_ID, "/workspace/tg-avatar-paraguay.jpg"),
        ):
            r = upload_photo(token, cid, path)
            print("photo", label, r.get("ok"), redact(str(r.get("description") or ""), token))

    if args.descriptions:
        pairs = (
            ("NZ channel", NZ_CHANNEL_ID, NZ_CHANNEL_DESCRIPTION),
            ("NZ chat", NZ_CHAT_ID, NZ_CHAT_DESCRIPTION),
            ("PY channel", PY_CHANNEL_ID, PY_CHANNEL_DESCRIPTION),
            ("PY chat", PY_CHAT_ID, PY_CHAT_DESCRIPTION),
        )
        for label, cid, text in pairs:
            r = api(token, "setChatDescription", chat_id=cid, description=text)
            print("description", label, r.get("ok"), r.get("description") if not r.get("ok") else "")

    if args.invites:
        inv = api(
            token,
            "createChatInviteLink",
            chat_id=NZ_CHAT_ID,
            name="site",
        )
        if inv.get("ok"):
            link = inv["result"]["invite_link"]
            result["nz_chat_invite"] = link
            print("NZ chat invite", link)
        else:
            print("NZ invite FAIL", inv.get("description"))
            return 1

    if args.topics:
        print("--- NZ topics ---")
        result["nz_topics"] = create_topics(token, NZ_CHAT_ID, NZ_GENERAL, NZ_TOPICS, args.pause)
        if not result["nz_topics"]:
            return 1
        print("--- PY topics ---")
        result["py_topics"] = create_topics(token, PY_CHAT_ID, PY_GENERAL, PY_TOPICS, args.pause)
        if not result["py_topics"]:
            return 1

    if args.pin_channels:
        nz_chat = result["nz_chat_invite"]
        if not nz_chat:
            # fall back to getChat invite if --invites was not in this run
            info = api(token, "getChat", chat_id=NZ_CHAT_ID)
            nz_chat = (info.get("result") or {}).get("invite_link") or ""
            result["nz_chat_invite"] = nz_chat
        if not nz_chat:
            print("no NZ chat invite for pinned post")
            return 1
        pin_channel(
            token,
            NZ_CHANNEL_ID,
            "Новости и гайды Outpost Times о Новой Зеландии: визы, ВНЖ и ПМЖ, "
            "работа, налоги, аренда и цены.\n\n"
            f"Обсуждение — в чате: {nz_chat}\n"
            "Сайт: https://outposttimes.com/ru/new-zealand/",
            nz_chat,
        )
        pin_channel(
            token,
            PY_CHANNEL_ID,
            "Новости и гайды Outpost Times о Парагвае: ВНЖ и ПМЖ, документы, "
            "банки, цены, безопасность и медицина.\n\n"
            f"Обсуждение — в чате: {PY_CHAT_INVITE}\n"
            "Сайт: https://outposttimes.com/ru/paraguay/",
            PY_CHAT_INVITE,
        )

    out = os.path.join("/workspace", "ot-nz-py-telegram.json")
    with open(out, "w", encoding="utf-8") as fh:
        json.dump(result, fh, ensure_ascii=False, indent=2)
        fh.write("\n")
    print("wrote", out)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
