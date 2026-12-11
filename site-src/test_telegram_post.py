# -*- coding: utf-8 -*-
import datetime
import unittest

import telegram_post as tg


def item(**kwargs):
    defaults = dict(
        key="/ru/south-africa/example/",
        date=datetime.date(2026, 12, 5),
        title="Пример",
        lede="Короткий лид.",
        image_key=None,
        kind="news",
        country="south-africa",
        slug="example",
        topic_text="/ru/south-africa/example/ Пример Короткий лид.",
    )
    defaults.update(kwargs)
    if "topic_text" not in kwargs:
        defaults["topic_text"] = " ".join(
            [defaults["key"], defaults["title"], defaults["lede"], defaults["slug"]]
        )
    return tg.Item(**defaults)


class CollectTests(unittest.TestCase):
    def setUp(self):
        self.items = tg.collect_items()
        self.keys = [i.key for i in self.items]

    def test_posts_only_russian_africa_paths(self):
        self.assertTrue(self.items)
        for it in self.items:
            self.assertTrue(it.key.startswith("/ru/"), it.key)
            self.assertNotIn("/en/", it.key)

    def test_skips_hubs_and_includes_directory_categories(self):
        self.assertNotIn("/ru/south-africa/", self.keys)
        self.assertNotIn("/ru/south-africa/spravochnik/", self.keys)
        self.assertNotIn("/ru/", self.keys)
        self.assertIn("/ru/south-africa/spravochnik/apteki/", self.keys)
        self.assertIn("/ru/south-africa/spravochnik/banki/", self.keys)
        self.assertIn("/ru/south-africa/cape-town-property-prices-up-12-percent-2026/", self.keys)
        self.assertIn("/ru/south-africa/south-africa-visa-entry-rules-for-russians-2026/", self.keys)
        # Current world items are not Africa-related.
        self.assertFalse(any(k.startswith("/ru/world/") for k in self.keys))
        # Brazil has its own channel and is never posted to Africa or Serbia.
        self.assertTrue(any("/brazil/" in k for k in self.keys))
        brazil = [i for i in self.items if i.destination == "brazil"]
        self.assertTrue(brazil)
        self.assertTrue(all(i.key.startswith("/ru/brazil/") for i in brazil))
        self.assertFalse(any(i.destination != "brazil" and i.country == "brazil" for i in self.items))
        self.assertNotIn("/ru/serbia/", self.keys)
        self.assertTrue(any(k.startswith("/ru/serbia/") for k in self.keys))
        serbia = [i for i in self.items if i.destination == "serbia"]
        self.assertTrue(serbia)
        self.assertTrue(all(i.country == "serbia" for i in serbia))
        self.assertTrue(all(i.key.startswith("/ru/serbia/") for i in serbia))
        africa = [i for i in self.items if i.destination == "africa"]
        self.assertTrue(africa)
        self.assertFalse(any(i.country == "serbia" for i in africa))
        nz = [i for i in self.items if i.destination == "new-zealand"]
        self.assertTrue(nz)
        self.assertTrue(all(i.key.startswith("/ru/new-zealand/") for i in nz))
        self.assertFalse(any(i.destination != "new-zealand" and i.country == "new-zealand" for i in self.items))
        py = [i for i in self.items if i.destination == "paraguay"]
        self.assertTrue(py)
        self.assertTrue(all(i.key.startswith("/ru/paraguay/") for i in py))
        self.assertFalse(any(i.destination != "paraguay" and i.country == "paraguay" for i in self.items))
        self.assertFalse(any(i.country in {"new-zealand", "paraguay"} for i in africa))

    def test_oldest_to_newest(self):
        dates = [i.date for i in self.items]
        self.assertEqual(dates, sorted(dates))
        self.assertEqual(self.items[0].slug, "cape-town-property-prices-up-12-percent-2026")

    def test_expected_count(self):
        # No hardcoded totals: new articles are published daily, so fixed numbers went stale.
        # Check the queue is non-empty, has no duplicate pages, and every item belongs to a known destination.
        dests = {"africa", "serbia", "brazil", "new-zealand", "paraguay"}
        keys = [i.key for i in self.items]
        self.assertGreater(len(self.items), 0)
        self.assertEqual(len(keys), len(set(keys)), "duplicate pages in the Telegram queue")
        self.assertTrue({i.destination for i in self.items} <= dests)
        self.assertEqual(sum(i.destination in dests for i in self.items), len(self.items))
        for d in dests:
            self.assertGreater(sum(i.destination == d for i in self.items), 0, f"no items for {d}")

class CaptionAndTopicsTests(unittest.TestCase):
    def test_caption_and_buttons(self):
        it = item(
            title="Цены на жильё в Кейптауне выросли на 12% за год",
            lede="По данным агентства, рост в Кейптауне вдвое быстрее, чем в Йоханнесбурге.",
            key="/ru/south-africa/cape-town-property-prices-up-12-percent-2026/",
        )
        base = "https://outposttimes.com"
        post = tg.build_post(it, base, "https://t.me/+MFThVBZKJWNlY2Fk")
        self.assertIn("<b>Цены на жильё в Кейптауне выросли на 12% за год</b>", post["text"])
        self.assertIn("вдвое быстрее", post["text"])
        self.assertIn(base + it.key, post["text"])
        row = post["reply_markup"]["inline_keyboard"][0]
        self.assertEqual(row[0]["text"], "Читать на сайте")
        tagged = base + it.key + "?utm_source=telegram&utm_medium=social&utm_campaign=cape-town-property-prices-up-12-percent-2026"
        self.assertEqual(row[0]["url"], tagged)
        self.assertEqual(post["url"], base + it.key)  # live check keeps the clean URL
        self.assertEqual(row[1]["text"], "💬 Обсудить в чате")
        self.assertTrue(row[1]["url"].startswith("https://t.me/+"))

    def test_caption_fits_limit(self):
        it = item(title="Т" * 200, lede="Л" * 2000)
        caption = tg.render_caption(it.title, it.lede, "https://example.com/x/")
        visible = tg.visible_text(
            "Т" * 200 if "Т" * 200 in caption else it.title,
            "",
            "https://example.com/x/",
        )
        # Use the renderer contract: visible length after tags ≤ 1024
        plain = caption.replace("<b>", "").replace("</b>", "")
        self.assertLessEqual(len(plain), 1024)

    def test_topic_mapping(self):
        self.assertEqual(tg.topic_for(item(topic_text="виза ETA в ЮАР /south-africa-eta-evisa/")), 10)
        self.assertEqual(tg.topic_for(item(key="/ru/south-africa/spravochnik/arenda/", topic_text="arenda аренда жилья")), 11)
        self.assertEqual(tg.topic_for(item(topic_text="виза цифрового кочевника remote-work")), 10)
        self.assertEqual(tg.topic_for(item(topic_text="south-africa-remote-work-visa-digital-nomad работа кочевника")), 10)
        self.assertEqual(tg.topic_for(item(key="/ru/south-africa/spravochnik/apteki/", topic_text="аптеки")), 13)
        self.assertEqual(tg.topic_for(item(key="/ru/south-africa/spravochnik/shkoly-detsady/", topic_text="школы")), 14)
        self.assertEqual(tg.topic_for(item(topic_text="водительские права и аренда авто driving-licence")), 15)
        self.assertEqual(tg.topic_for(item(key="/ru/south-africa/spravochnik/banki/", topic_text="банки")), 16)
        self.assertEqual(tg.topic_for(item(topic_text="жители Бо-Капа кейптаун")), 4)
        self.assertEqual(tg.topic_for(item(topic_text="жизнь в Найроби, Кения")), 6)
        self.assertEqual(tg.topic_for(item(key="/ru/kenya/x/", country="kenya", title="Виза в Кению")), 6)
        self.assertEqual(tg.topic_for(item(key="/ru/egypt/x/", country="egypt", title="Медицина в Египте")), 7)
        self.assertEqual(tg.topic_for(item(key="/ru/morocco/x/", country="morocco", title="Банки Марокко")), 8)
        self.assertEqual(tg.topic_for(item(key="/ru/tanzania/x/", country="tanzania", title="Занзибар: аренда")), 9)
        self.assertEqual(tg.topic_for(item(key="/ru/south-africa/cape-town-schools/", title="Школы в Кейптауне")), 4)
        self.assertEqual(tg.topic_for(item(key="/ru/south-africa/x/", title="Аренда в Йоханнесбурге")), 5)
        self.assertIsNone(tg.topic_for(item(topic_text="Eskom 567 дней без load shedding ЮАР")))

    def test_plan_backfill_posts_old(self):
        old = item(date=datetime.date(2026, 11, 8), key="/ru/south-africa/old/")
        today = datetime.date(2026, 12, 5)
        empty = tg.empty_state()
        normal = tg.plan([old], empty, today, backfill=False)
        self.assertEqual(normal[0].kind, "stale")
        fill = tg.plan([old], empty, today, backfill=True)
        self.assertEqual(fill[0].kind, "send")
        marked = tg.empty_state()
        tg.mark(marked, old.key, "sent", datetime.datetime(2026, 12, 5, tzinfo=datetime.timezone.utc))
        self.assertEqual(tg.plan([old], marked, today, backfill=True), [])

    def test_africa_related_world(self):
        self.assertTrue(tg.is_africa_related_text("Засуха в Кении усиливается"))
        self.assertFalse(tg.is_africa_related_text("Непал объявил погибшими 3915 человек"))

    def test_page_mismatch_accepts_base_path(self):
        title = "Пример"
        html = (
            "<html><head><title>Пример | Outpost Times</title>"
            '<link rel="canonical" href="https://outposttimes.com/ru/south-africa/example/">'
            '</head><body><h1>Пример</h1></body></html>'
        )
        self.assertEqual(tg.page_mismatch(html.encode(), "/ru/south-africa/example/", title), "")

    def test_page_mismatch_allows_emoji_h1_prefix(self):
        title = "Аптеки Кейптауна: Clicks, Dis-Chem, круглосуточные"
        html = (
            f"<html><head><title>{title} | Outpost Times</title>"
            '<link rel="canonical" href="https://outposttimes.com/ru/south-africa/spravochnik/apteki/">'
            f"</head><body><h1>💊 {title}</h1></body></html>"
        )
        self.assertEqual(
            tg.page_mismatch(html.encode(), "/ru/south-africa/spravochnik/apteki/", title),
            "",
        )


    def test_serbia_destination_and_no_africa_topics(self):
        it = item(
            key="/ru/serbia/serbia-black-ice-red-alert-302-accidents-december-2026/",
            country="serbia",
            slug="serbia-black-ice-red-alert-302-accidents-december-2026",
            title="Гололёд в Сербии",
            destination="serbia",
        )
        dest = tg.destination_for(it, {
            "telegram_chats": {
                "serbia": {
                    "channel_username": "@outposttimes_serbia",
                    "url": "",
                    "topics": {},
                }
            }
        })
        self.assertEqual(dest["name"], "serbia")
        self.assertEqual(dest["channel"], "@outposttimes_serbia")
        self.assertEqual(dest["invite"], "")
        self.assertIsNone(dest["news_topic_id"])
        self.assertIsNone(tg.topic_for(it, {"telegram_chats": {"serbia": {"topics": {}}}}))
        post = tg.build_post(it, "https://outposttimes.com", dest["invite"], channel=dest["channel"])
        self.assertEqual(post["chat_id"], "@outposttimes_serbia")
        row = post["reply_markup"]["inline_keyboard"][0]
        self.assertEqual(len(row), 1)
        self.assertEqual(row[0]["text"], "Читать на сайте")

    def test_serbia_news_topic_when_configured(self):
        it = item(country="serbia", destination="serbia", key="/ru/serbia/example/")
        cfg = {"telegram_chats": {"serbia": {"topics": {"news": 12}, "chat_id": -1005849595139}}}
        self.assertEqual(tg.topic_for(it, cfg), 12)
        note = tg.build_topic_note(it, "https://outposttimes.com", 12, channel="@outposttimes_serbia", chat_id=-1005849595139)
        self.assertEqual(note["chat_id"], -1005849595139)
        self.assertEqual(note["message_thread_id"], 12)
        self.assertIn("@outposttimes_serbia", note["text"])
        self.assertIn('href="https://outposttimes.com/ru/serbia/example/?utm_source=telegram&amp;utm_medium=social&amp;utm_campaign=example"', note["text"])


    def test_serbia_chat_button_when_invite_configured(self):
        it = item(country="serbia", destination="serbia", key="/ru/serbia/example/")
        invite = "https://t.me/+vuMWMicOWgpjNjVk"
        cfg = {
            "telegram_chats": {
                "serbia": {
                    "channel_username": "@outposttimes_serbia",
                    "url": invite,
                    "chat_id": -1005849595139,
                    "topics": {},
                }
            }
        }
        dest = tg.destination_for(it, cfg)
        self.assertEqual(dest["invite"], invite)
        self.assertEqual(dest["forum_chat_id"], -1005849595139)
        self.assertEqual(tg.SERBIA_CHAT_ID, -1005849595139)
        post = tg.build_post(it, "https://outposttimes.com", dest["invite"], channel=dest["channel"])
        row = post["reply_markup"]["inline_keyboard"][0]
        self.assertEqual(len(row), 2)
        self.assertEqual(row[1]["text"], "💬 Обсудить в чате")
        self.assertEqual(row[1]["url"], invite)

    def test_serbia_site_json_invite_and_chat_id(self):
        cfg = tg.load_site()
        invite = "https://t.me/+vuMWMicOWgpjNjVk"
        self.assertEqual(tg.chat_invite(cfg, "serbia"), invite)
        it = item(country="serbia", destination="serbia", key="/ru/serbia/example/")
        dest = tg.destination_for(it, cfg)
        self.assertEqual(dest["forum_chat_id"], -1005849595139)
        self.assertEqual(dest["invite"], invite)
        self.assertEqual(dest["channel"], "@outposttimes_serbia")



class BrazilTests(unittest.TestCase):
    def test_brazil_site_json_chat_and_channel(self):
        cfg = tg.load_site()
        it = item(country="brazil", destination="brazil", key="/ru/brazil/example/")
        dest = tg.destination_for(it, cfg)
        self.assertEqual(dest["name"], "brazil")
        self.assertEqual(dest["channel"], "@outposttimes_brazil")
        self.assertEqual(dest["invite"], "https://t.me/chat_outposttimes_brazil")
        self.assertEqual(dest["forum_chat_id"], -1005651318228)
        self.assertEqual(tg.BRAZIL_CHAT_ID, -1005651318228)
        self.assertEqual(tg.topic_for(it, cfg), 6)
        self.assertEqual(tg.chat_invite(cfg, "brazil"), "https://t.me/chat_outposttimes_brazil")

    def test_brazil_chat_button(self):
        it = item(country="brazil", destination="brazil", key="/ru/brazil/example/")
        dest = tg.destination_for(it, tg.load_site())
        post = tg.build_post(it, "https://outposttimes.com", dest["invite"], channel=dest["channel"])
        self.assertEqual(post["chat_id"], "@outposttimes_brazil")
        row = post["reply_markup"]["inline_keyboard"][0]
        self.assertEqual(row[1]["text"], "💬 Обсудить в чате")
        self.assertEqual(row[1]["url"], "https://t.me/chat_outposttimes_brazil")


class NewZealandParaguayTests(unittest.TestCase):
    def test_nz_site_json_chat_and_channel(self):
        cfg = tg.load_site()
        it = item(country="new-zealand", destination="new-zealand", key="/ru/new-zealand/example/")
        dest = tg.destination_for(it, cfg)
        self.assertEqual(dest["name"], "new-zealand")
        self.assertEqual(dest["channel"], "@outposttimes_nz")
        self.assertEqual(dest["invite"], "https://t.me/+Ho9WNiEG4WMzODNk")
        self.assertEqual(dest["forum_chat_id"], -1005602737754)
        self.assertEqual(tg.topic_for(it, cfg), 5)
        self.assertEqual(tg.chat_invite(cfg, "new-zealand"), dest["invite"])

    def test_nz_chat_button(self):
        it = item(country="new-zealand", destination="new-zealand", key="/ru/new-zealand/example/")
        dest = tg.destination_for(it, tg.load_site())
        post = tg.build_post(it, "https://outposttimes.com", dest["invite"], channel=dest["channel"])
        self.assertEqual(post["chat_id"], "@outposttimes_nz")
        row = post["reply_markup"]["inline_keyboard"][0]
        self.assertEqual(row[1]["text"], "💬 Обсудить в чате")
        self.assertEqual(row[1]["url"], "https://t.me/+Ho9WNiEG4WMzODNk")

    def test_paraguay_site_json_uses_invite_and_channel_id(self):
        cfg = tg.load_site()
        it = item(country="paraguay", destination="paraguay", key="/ru/paraguay/example/")
        dest = tg.destination_for(it, cfg)
        self.assertEqual(dest["name"], "paraguay")
        self.assertEqual(int(dest["channel"]), -1006058791275)
        self.assertEqual(dest["invite"], "https://t.me/+jp9NdQOldjJjNTRk")
        self.assertEqual(dest["forum_chat_id"], -1005875098033)
        self.assertEqual(tg.topic_for(it, cfg), 6)
        self.assertEqual(tg.chat_invite(cfg, "paraguay"), dest["invite"])

    def test_paraguay_chat_button(self):
        it = item(country="paraguay", destination="paraguay", key="/ru/paraguay/example/")
        dest = tg.destination_for(it, tg.load_site())
        post = tg.build_post(it, "https://outposttimes.com", dest["invite"], channel=dest["channel"])
        self.assertEqual(int(post["chat_id"]), -1006058791275)
        row = post["reply_markup"]["inline_keyboard"][0]
        self.assertEqual(row[1]["text"], "💬 Обсудить в чате")
        self.assertEqual(row[1]["url"], "https://t.me/+jp9NdQOldjJjNTRk")


if __name__ == "__main__":
    unittest.main()
