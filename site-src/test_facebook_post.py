# -*- coding: utf-8 -*-
"""Unit tests for the Facebook poster. No network and no posts to the Page."""
from __future__ import annotations

import datetime
import html
import json
import os
import tempfile
import unittest
from unittest import mock

import facebook_post as fb

HERE = os.path.dirname(os.path.abspath(__file__))
STATE = os.path.join(HERE, "content", "facebook-posted.json")
# Oldest old guide in PlanAndQuotaTests (all dated 5-6 Dec 2026): Egypt sorts
# before Kenya and South Africa by path.
OLDEST = "/ru/egypt/egypt-pharmacies-cairo-hurghada-el-ezaby-seif-2026/"


def page(title: str, path: str, *, noindex: bool = False, og: bool = True) -> bytes:
    robots = "noindex,follow" if noindex else "index,follow,max-image-preview:large,max-snippet:-1"
    escaped = html.escape(title, quote=True)
    tags = ""
    if og:
        slug = path.rstrip("/").rsplit("/", 1)[-1]
        tags = (
            f'<meta property="og:title" content="{escaped}">'
            f'<meta property="og:description" content="Lead.">'
            f'<meta property="og:image" content="https://outposttimes.com/assets/img/{slug}-og.jpg">'
        )
    return (
        f'<!doctype html><html lang="ru"><head><title>{escaped} | Outpost Times</title>'
        f'<meta name="robots" content="{robots}">'
        f'<link rel="canonical" href="https://outposttimes.com{path}">'
        f"{tags}</head><body><h1>{escaped}</h1></body></html>"
    ).encode("utf-8")


def jpeg() -> bytes:
    return b"\xff\xd8\xff" + b"x" * 120


class Clock:
    def __init__(self):
        self.now = 0.0

    def monotonic(self):
        return self.now

    def sleep(self, seconds):
        self.now += seconds


def item(**kwargs):
    defaults = dict(
        key="/ru/kenya/kenya-pharmacies-nairobi-goodlife-prescriptions-2026/",
        date=datetime.date(2026, 12, 5),
        title="Аптеки Найроби",
        lede="В аптеках Goodlife принимают рецепты. Второй абзац к месту. Третий уже лишний.",
        kind="guide",
        country="kenya",
        slug="kenya-pharmacies-nairobi-goodlife-prescriptions-2026",
    )
    defaults.update(kwargs)
    return fb.Item(**defaults)


class CollectAndSeedTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.items = fb.collect_items()
        cls.keys = [i.key for i in cls.items]
        cls.state = fb.load_state(STATE)

    def test_only_russian_article_paths_and_no_hubs(self):
        self.assertTrue(self.items)
        for it in self.items:
            self.assertTrue(it.key.startswith("/ru/"), it.key)
            self.assertFalse(it.key.startswith("/en/"))
            self.assertFalse(fb.is_hub(it.key), it.key)
        self.assertNotIn("/ru/", self.keys)
        self.assertNotIn("/ru/south-africa/", self.keys)
        self.assertNotIn("/ru/south-africa/spravochnik/", self.keys)
        self.assertIn("/ru/south-africa/spravochnik/apteki/", self.keys)
        self.assertIn("/ru/serbia/serbia-residence-permit-russians-2026-guide/", self.keys)
        self.assertIn("/ru/world/world-in-2027-expat-forecast/", self.keys)

    def test_committed_backlog_lists_every_current_page(self):
        # The backlog is the snapshot taken when posting was switched on. Pages
        # published later are "new" and are not added to it.
        self.assertTrue(set(self.state["backlog"]) <= set(self.keys))
        self.assertTrue(set(self.state["posted"]) <= set(self.keys))
        self.assertGreaterEqual(len(self.state["backlog"]), 90)

    def test_backlog_priority_order(self):
        in_backlog = set(self.state["backlog"])
        ordered = [it.key for it in sorted(self.items, key=fb.backlog_sort_key) if it.key in in_backlog]
        self.assertEqual(ordered, self.state["backlog"])
        self.assertEqual(
            ordered[0],
            "/ru/south-africa/south-africa-pharmacies-clicks-dis-chem-prescriptions-2026/",
        )
        # Country guides before city pages; Joburg before Pretoria; visa/stay
        # for other countries ahead of leftover news.
        self.assertLess(
            ordered.index("/ru/kenya/kenya-pharmacies-nairobi-goodlife-prescriptions-2026/"),
            ordered.index("/ru/south-africa/johannesburg-where-to-live-safe-districts-2026/"),
        )
        self.assertLess(
            ordered.index("/ru/south-africa/johannesburg-where-to-live-safe-districts-2026/"),
            ordered.index("/ru/south-africa/pretoria-where-to-live-districts-embassy-belt-2026/"),
        )
        self.assertLess(
            ordered.index("/ru/south-africa/pretoria-embassies-home-affairs-vfs-visa-offices-2026/"),
            ordered.index("/ru/serbia/serbia-residence-permit-russians-2026-guide/"),
        )
        self.assertLess(
            ordered.index("/ru/serbia/serbia-residence-permit-russians-2026-guide/"),
            ordered.index("/ru/south-africa/cape-town-cost-of-living-and-rent-2026/"),
        )
        self.assertLess(
            ordered.index("/ru/south-africa/cape-town-cost-of-living-and-rent-2026/"),
            ordered.index("/ru/world/world-in-2027-expat-forecast/"),
        )

    def test_news_is_typed_across_countries(self):
        news = [it for it in self.items if fb.is_news(it)]
        other = [it for it in self.items if not fb.is_news(it)]
        self.assertTrue(news)
        self.assertTrue(all(it.kind == "news" for it in news))
        self.assertTrue(all(it.kind != "news" for it in other))
        countries = {it.country for it in news}
        for country in ("brazil", "new-zealand", "south-africa", "georgia", "armenia"):
            self.assertIn(country, countries, country)


class MessageTests(unittest.TestCase):
    def test_title_lead_hashtags_and_link(self):
        post = fb.build_post(item(), "https://outposttimes.com")
        self.assertEqual(
            post["link"],
            "https://outposttimes.com/ru/kenya/kenya-pharmacies-nairobi-goodlife-prescriptions-2026/",
        )
        self.assertIn("Аптеки Найроби", post["message"])
        self.assertIn("В аптеках Goodlife принимают рецепты.", post["message"])
        self.assertIn("Второй абзац к месту.", post["message"])
        self.assertNotIn("Третий уже лишний.", post["message"])
        self.assertIn("#аптеки", post["message"])
        self.assertIn("#Кения", post["message"])
        tags = [part for part in post["message"].splitlines()[-1].split() if part.startswith("#")]
        self.assertLessEqual(len(tags), 3)
        self.assertNotIn("http", post["message"])

    def test_lead_keeps_two_sentences_and_clips(self):
        self.assertEqual(fb.lead_summary("Только одно."), "Только одно.")
        self.assertEqual(fb.lead_summary("Правда? Да. Больше не надо."), "Правда? Да.")
        long = "слово " * 400
        self.assertLessEqual(len(fb.lead_summary(long)), fb.LEAD_LIMIT)
        self.assertTrue(fb.lead_summary(long).endswith("…"))

    def test_strips_language_mentions_from_the_message(self):
        it = item(
            title="Опрос в Белграде",
            lede="На дискуссии о русской эмиграции представили опрос об отношении к новым русским переселенцам.",
        )
        post = fb.build_post(it, "https://outposttimes.com")
        self.assertFalse(fb.mentions_language(post["message"]))
        self.assertIn("об эмиграции", post["message"])
        self.assertIn("к новым переселенцам", post["message"])
        self.assertNotIn("русск", post["message"].casefold())

    def test_real_messages_never_mention_language(self):
        for it in fb.collect_items():
            message = fb.build_post(it, "https://outposttimes.com")["message"]
            self.assertFalse(fb.mentions_language(message), it.key)
            tags = [part for part in message.splitlines()[-1].split() if part.startswith("#")]
            self.assertLessEqual(len(tags), 3, it.key)

    def test_open_graph_ready_requires_absolute_image(self):
        title = "Аптеки Найроби"
        path = "/ru/kenya/kenya-pharmacies-nairobi-goodlife-prescriptions-2026/"
        self.assertTrue(fb.is_page_ready(page(title, path), path, title))
        self.assertFalse(fb.is_page_ready(page(title, path, og=False), path, title))
        self.assertFalse(fb.is_page_ready(page(title, path, noindex=True), path, title))
        other = page("Другой заголовок", "/ru/kenya/other/")
        self.assertFalse(fb.is_page_ready(other, path, title))
        self.assertTrue(fb.is_image_ready(jpeg()))
        self.assertFalse(fb.is_image_ready(b"<html>no</html>"))

    def test_redact_hides_token_and_page_id(self):
        token = "EAA" + "abcd" * 20
        page_id = "1571415209377819"
        raw = f"error token={token} url=https://graph.facebook.com/v19.0/{page_id}?access_token={token}"
        hidden = fb.redact(raw, token, page_id)
        self.assertNotIn(token, hidden)
        self.assertNotIn(page_id, hidden)
        self.assertIn("access_token=***", hidden)


class PlanAndQuotaTests(unittest.TestCase):
    def setUp(self):
        self.today = datetime.date(2026, 12, 6)
        self.existing = [
            item(key="/ru/south-africa/south-africa-pharmacies-clicks-dis-chem-prescriptions-2026/",
                 slug="south-africa-pharmacies-clicks-dis-chem-prescriptions-2026",
                 country="south-africa", title="Аптеки ЮАР"),
            item(key="/ru/kenya/kenya-pharmacies-nairobi-goodlife-prescriptions-2026/",
                 slug="kenya-pharmacies-nairobi-goodlife-prescriptions-2026",
                 country="kenya", title="Аптеки Кении"),
            item(key="/ru/egypt/egypt-pharmacies-cairo-hurghada-el-ezaby-seif-2026/",
                 slug="egypt-pharmacies-cairo-hurghada-el-ezaby-seif-2026",
                 country="egypt", title="Аптеки Египта"),
        ]
        self.fresh = [
            item(
                key="/ru/kenya/kenya-new-guide-2026/",
                slug="kenya-new-guide-2026",
                country="kenya",
                title="Новый гид",
                date=datetime.date(2026, 12, 6),
            ),
            item(
                key="/ru/morocco/morocco-new-guide-2026/",
                slug="morocco-new-guide-2026",
                country="morocco",
                title="Ещё один гид",
                date=datetime.date(2026, 12, 6),
            ),
        ]
        self.state = fb.initial_state(self.existing)
        self.items = self.existing + self.fresh

    def test_push_never_sends_the_old_backlog(self):
        actions = fb.plan(self.items, self.state, self.today, "push")
        self.assertEqual([a for a in actions if a.kind == "send"], [])
        deferred_backlog = [a for a in actions if a.kind == "deferred" and a.bucket == "backlog"]
        # The stored backlog plus the old guides dated before 12 Dec 2026.
        self.assertEqual(len(deferred_backlog), 5)

    def test_push_sends_every_new_guide_dated_12_dec_or_later(self):
        new = [
            item(key=f"/ru/serbia/serbia-guide-{n}-2026/", slug=f"serbia-guide-{n}-2026",
                 country="serbia", title="Новый гид", date=datetime.date(2026, 12, 12))
            for n in range(3)
        ]
        actions = fb.plan(self.items + new, self.state, datetime.date(2026, 12, 12), "push")
        sends = [a for a in actions if a.kind == "send"]
        self.assertEqual([a.item.key for a in sends], [g.key for g in new])
        self.assertTrue(all(a.bucket == "new" for a in sends))

    def test_hourly_run_sends_backlog_even_when_new_content_goes_out(self):
        new = item(key="/ru/serbia/serbia-guide-new-2026/", slug="serbia-guide-new-2026",
                   country="serbia", title="Новый гид", date=datetime.date(2026, 12, 13))
        actions = fb.plan(self.items + [new], self.state, datetime.date(2026, 12, 13), "schedule")
        sends = [a for a in actions if a.kind == "send"]
        self.assertEqual([(a.bucket, a.item.key) for a in sends], [
            ("new", new.key),
            ("backlog", OLDEST),
        ])

    def test_hourly_run_sends_one_backlog_item(self):
        actions = fb.plan(self.items, self.state, self.today, "schedule")
        sends = [a for a in actions if a.kind == "send"]
        self.assertEqual([(a.bucket, a.item.key) for a in sends], [
            ("backlog", OLDEST),
        ])

    def test_backlog_waits_if_one_went_out_within_the_hour(self):
        now = datetime.datetime(2026, 12, 6, 12, 17, tzinfo=datetime.timezone.utc)
        self.state["posted"]["/ru/x/old/"] = {"at": "2026-12-06T11:50:00Z", "status": "sent", "bucket": "backlog"}
        actions = fb.plan(self.items, self.state, self.today, "schedule", now)
        self.assertEqual([a for a in actions if a.kind == "send"], [])
        actions = fb.plan(self.items, self.state, self.today, "schedule", now + datetime.timedelta(minutes=30))
        self.assertEqual(len([a for a in actions if a.kind == "send"]), 1)

    def test_daily_caps_no_longer_limit_the_hourly_backlog(self):
        self.state["usage"] = {"2026-12-06": {"new": 4, "backlog": 4}}
        actions = fb.plan(self.items, self.state, self.today, "schedule")
        self.assertEqual(len([a for a in actions if a.kind == "send"]), 1)

    def _news(self, *slugs):
        items = []
        for slug in slugs:
            items.append(item(
                key=f"/ru/brazil/{slug}/",
                slug=slug,
                country="brazil",
                title="Новость",
                lede="Коротко о событии. Вторая фраза.",
                kind="news",
                date=datetime.date(2026, 12, 6),
            ))
        return items

    def test_push_sends_all_new_news_before_one_guide_and_no_backlog(self):
        news = self._news("brazil-news-one-2026", "brazil-news-two-2026", "brazil-news-three-2026")
        actions = fb.plan(self.items + news, self.state, self.today, "push")
        sends = [a for a in actions if a.kind == "send"]
        self.assertEqual([(a.bucket, a.item.key) for a in sends], [
            ("news", "/ru/brazil/brazil-news-one-2026/"),
            ("news", "/ru/brazil/brazil-news-three-2026/"),
            ("news", "/ru/brazil/brazil-news-two-2026/"),
        ])
        self.assertTrue(all(a.kind == "deferred" for a in actions if a.bucket == "backlog"))

    def test_daily_caps_do_not_block_news(self):
        self.state["usage"] = {"2026-12-06": {"new": 4, "backlog": 4}}
        news = self._news("brazil-news-one-2026", "brazil-news-two-2026")
        actions = fb.plan(self.items + news, self.state, self.today, "schedule")
        sends = [a for a in actions if a.kind == "send"]
        self.assertEqual([(a.bucket, a.item.key) for a in sends], [
            ("news", "/ru/brazil/brazil-news-one-2026/"),
            ("news", "/ru/brazil/brazil-news-two-2026/"),
            ("backlog", OLDEST),
        ])
        self.assertEqual(sum(a.bucket == "backlog" for a in sends), 1)

    def test_news_above_per_run_limit_is_deferred(self):
        total = 5
        news = self._news(*[f"brazil-news-{i:02d}-2026" for i in range(total)])
        with mock.patch.object(fb, "MAX_NEWS_PER_RUN", 2):
            actions = fb.plan(self.items + news, self.state, self.today, "push")
        sent_news = [a for a in actions if a.kind == "send" and a.bucket == "news"]
        deferred_news = [a for a in actions if a.kind == "deferred" and a.bucket == "news"]
        self.assertEqual(len(sent_news), 2)
        self.assertEqual(len(deferred_news), total - 2)

    def test_backlog_sends_news_before_guides(self):
        news_old = item(
            key="/ru/serbia/serbia-old-news-2026/",
            slug="serbia-old-news-2026",
            country="serbia",
            title="Старая новость",
            lede="Коротко. Вторая фраза.",
            kind="news",
            date=datetime.date(2026, 12, 5),
        )
        # Backlog lists the guide first, as in the committed snapshot.
        state = {
            "note": "test",
            "posted": {},
            "backlog": [self.existing[0].key, news_old.key],
            "usage": {},
        }
        actions = fb.plan(self.existing[:1] + [news_old], state, self.today, "schedule")
        sends = [a for a in actions if a.kind == "send"]
        self.assertEqual([(a.bucket, a.item.key) for a in sends], [
            ("news", "/ru/serbia/serbia-old-news-2026/"),
            ("backlog", self.existing[0].key),
        ])
        deferred = [a for a in actions if a.kind == "deferred" and a.bucket == "backlog"]
        self.assertEqual([a.item.key for a in deferred], [])

    def test_execute_push_on_seeded_state_posts_nothing(self):
        logs: list[str] = []
        sent = []

        def get(url):
            raise AssertionError(f"unexpected get {url}")

        code = fb.execute(
            self.existing,
            self.state,
            today=self.today,
            now=datetime.datetime(2026, 12, 6, 7, 0, tzinfo=datetime.timezone.utc),
            token="EAA-secret-token",
            page_id="1571415209377819",
            dry_run=False,
            mode="push",
            base="https://outposttimes.com",
            max_wait=1,
            delay=0,
            skip_live_wait=True,
            http_get=get,
            sleep=lambda _s: None,
            monotonic=lambda: 0.0,
            send=lambda payload: sent.append(payload) or (True, "99"),
            probe=lambda: (True, "Outpost Times"),
            log=logs.append,
            save=lambda: None,
        )
        self.assertEqual(code, 0)
        self.assertEqual(sent, [])
        self.assertEqual(self.state["posted"], {})
        self.assertTrue(any("sent 0 news, 0 new, 0 backlog" in line for line in logs))
        self.assertTrue(any("Outpost Times" in line for line in logs))
        self.assertTrue(all("EAA-secret-token" not in line for line in logs))
        self.assertTrue(all("1571415209377819" not in line for line in logs))

    def test_graph_error_is_logged_and_does_not_mark_or_fail(self):
        logs: list[str] = []
        saves = []
        fresh_state = fb.initial_state(self.existing)
        clock = Clock()

        def get(url):
            if "graph.facebook.com" in url:
                return 200, b'{"name":"Outpost Times"}'
            path = "/ru/kenya/kenya-new-guide-2026/"
            if url.endswith(".jpg"):
                return 200, jpeg()
            if path in url:
                return 200, page("Новый гид", path)
            if OLDEST in url or url.endswith("egypt-pharmacies-cairo-hurghada-el-ezaby-seif-2026-og.jpg"):
                return 200, page("Аптеки Египта", OLDEST)
            return 200, page("Аптеки ЮАР", "/ru/south-africa/south-africa-pharmacies-clicks-dis-chem-prescriptions-2026/")

        code = fb.execute(
            self.items,
            fresh_state,
            today=self.today,
            now=datetime.datetime(2026, 12, 6, 16, 0, tzinfo=datetime.timezone.utc),
            token="EAA-secret-token",
            page_id="1571415209377819",
            dry_run=False,
            mode="schedule",
            base="https://outposttimes.com",
            max_wait=1,
            delay=0,
            skip_live_wait=False,
            http_get=get,
            sleep=clock.sleep,
            monotonic=clock.monotonic,
            send=lambda payload: (False, "OAuthException; code=190"),
            probe=lambda: (True, "Outpost Times"),
            log=logs.append,
            save=lambda: saves.append(True),
        )
        self.assertEqual(code, 0)
        self.assertEqual(fresh_state["posted"], {})
        self.assertEqual(saves, [])
        self.assertTrue(any("OAuthException" in line for line in logs))
        self.assertTrue(any("failed 2" in line or "failed 1" in line for line in logs))

    def test_successful_schedule_marks_usage_and_redacts(self):
        logs: list[str] = []
        sent = []
        clock = Clock()
        path_new = "/ru/kenya/kenya-new-guide-2026/"
        path_old = OLDEST

        def get(url):
            if url.endswith(".jpg"):
                return 200, jpeg()
            if path_new in url:
                return 200, page("Новый гид", path_new)
            if path_old in url or url.endswith("egypt-pharmacies-cairo-hurghada-el-ezaby-seif-2026-og.jpg"):
                return 200, page("Аптеки Египта", path_old)
            return 404, b""

        now = datetime.datetime(2026, 12, 6, 16, 0, tzinfo=datetime.timezone.utc)
        code = fb.execute(
            self.items,
            self.state,
            today=self.today,
            now=now,
            token="EAA-secret-token",
            page_id="1571415209377819",
            dry_run=False,
            mode="schedule",
            base="https://outposttimes.com",
            max_wait=30,
            delay=0,
            skip_live_wait=False,
            http_get=get,
            sleep=clock.sleep,
            monotonic=clock.monotonic,
            send=lambda payload: sent.append(payload) or (True, "111"),
            probe=lambda: (True, "Outpost Times"),
            log=logs.append,
            save=lambda: None,
        )
        self.assertEqual(code, 0)
        self.assertEqual(len(sent), 1)
        self.assertNotIn(path_new, self.state["posted"])
        self.assertEqual(self.state["posted"][path_old]["bucket"], "backlog")
        self.assertEqual(self.state["usage"]["2026-12-06"], {"backlog": 1, "new": 0})
        self.assertTrue(all("EAA-secret-token" not in line for line in logs))

    def test_missing_token_exits_green_without_writing(self):
        logs: list[str] = []
        wrote = []
        code = fb.execute(
            self.items,
            self.state,
            today=self.today,
            now=datetime.datetime(2026, 12, 6, tzinfo=datetime.timezone.utc),
            token="",
            page_id="",
            dry_run=False,
            mode="schedule",
            base="https://outposttimes.com",
            max_wait=1,
            delay=0,
            skip_live_wait=True,
            http_get=lambda url: (0, b""),
            sleep=lambda _s: None,
            monotonic=lambda: 0.0,
            send=lambda payload: (True, "1"),
            probe=lambda: (False, "no"),
            log=logs.append,
            save=lambda: wrote.append(True),
        )
        self.assertEqual(code, 0)
        self.assertEqual(wrote, [])
        self.assertTrue(any("not set" in line for line in logs))


class ParseGraphTests(unittest.TestCase):
    def test_parse_graph_and_page(self):
        token = "EAA-secret"
        page_id = "1571415209377819"
        ok, info, transient = fb.parse_graph(
            200,
            json.dumps({"id": f"{page_id}_99"}).encode(),
            token,
            page_id,
        )
        self.assertTrue(ok)
        self.assertEqual(info, "99")
        self.assertFalse(transient)
        ok, info, transient = fb.parse_graph(
            400,
            json.dumps({
                "error": {
                    "message": f"Invalid token {token}",
                    "type": "OAuthException",
                    "code": 190,
                }
            }).encode(),
            token,
            page_id,
        )
        self.assertFalse(ok)
        self.assertNotIn(token, info)
        self.assertFalse(transient)
        ok, name = fb.parse_page(200, b'{"name":"Outpost Times","fan_count":12}', token, page_id)
        self.assertTrue(ok)
        self.assertEqual(name, "Outpost Times")
        self.assertTrue(fb.page_name_ok("Outpost Times"))
        self.assertFalse(fb.page_name_ok("CyNews24"))


class SeoTitleAndSkipTests(PlanAndQuotaTests):
    KENYA = "/ru/kenya/kenya-embassies-visa-eta-moscow-kyiv-2026/"

    def test_seo_title_and_merge_retitle_are_accepted(self):
        import seo_titles
        content = "Как получить визу в Кению: eTA, посольства и правила"
        seo = seo_titles.OVERRIDES[self.KENYA]["title"]
        body = page(seo, self.KENYA).replace(
            f"<h1>{html.escape(seo, quote=True)}</h1>".encode(),
            f"<h1>{content}</h1>".encode(),
        )
        self.assertIn(content.encode(), body)
        self.assertTrue(fb.is_page_ready(body, self.KENYA, content))
        self.assertTrue(fb.is_page_ready(page(content, self.KENYA), self.KENYA, content))
        other = "/ru/kenya/kenya-pharmacies-nairobi-goodlife-prescriptions-2026/"
        self.assertEqual(fb.page_mismatch(page("Совсем другой заголовок", other), other, "Аптеки"), "title")
        cape = "/ru/south-africa/cape-town-where-to-live-districts-rent-safety-2026/"
        import merges
        retitle = merges.RETITLE["cape-town-where-to-live-districts-rent-safety-2026"][0]
        self.assertTrue(fb.is_page_ready(page(retitle, cape), cape, "Где жить в Кейптауне в 2026 году"))
        self.assertEqual(fb.page_mismatch(page(retitle, cape, noindex=True), cape, "Где жить"), "noindex")

    def _run(self, pages, send=None):
        logs, sent = [], []
        clock = Clock()
        state = fb.initial_state(self.existing)

        def get(url):
            if url.endswith(".jpg"):
                return 200, jpeg()
            for path, body in pages.items():
                if path in url:
                    return 200, body
            return 404, b""

        code = fb.execute(
            self.existing, state,
            today=self.today,
            now=datetime.datetime(2026, 12, 24, 16, 0, tzinfo=datetime.timezone.utc),
            token="EAA-secret-token", page_id="1571415209377819",
            dry_run=False, mode="schedule", base="https://outposttimes.com",
            max_wait=360, delay=0, skip_live_wait=False,
            http_get=get, sleep=clock.sleep, monotonic=clock.monotonic,
            send=send or (lambda payload: sent.append(payload) or (True, "222")),
            probe=lambda: (True, "Outpost Times"), log=logs.append, save=lambda: None,
        )
        return code, state, sent, logs, clock

    def test_failing_backlog_item_is_skipped_and_left_unmarked(self):
        order = [a.item for a in fb.plan(self.existing, fb.initial_state(self.existing), self.today, "schedule")
                 if a.bucket == "backlog"]
        first, second = order[0], order[1]
        pages = {i.key: page(i.title, i.key) for i in order}
        pages[first.key] = page(first.title, first.key, noindex=True)
        code, state, sent, logs, clock = self._run(pages)
        self.assertEqual(code, 0)
        self.assertEqual([p["link"] for p in sent], ["https://outposttimes.com" + second.key])
        self.assertNotIn(first.key, state["posted"])
        self.assertEqual(state["posted"][second.key]["bucket"], "backlog")
        self.assertTrue(any("skipped this run and left unmarked" in line for line in logs))
        self.assertLess(clock.now, 60, "a mismatched old page must not use up the wait budget")

    def test_graph_error_does_not_walk_the_backlog(self):
        order = [a.item for a in fb.plan(self.existing, fb.initial_state(self.existing), self.today, "schedule")
                 if a.bucket == "backlog"]
        pages = {i.key: page(i.title, i.key) for i in order}
        calls = []
        code, state, sent, logs, clock = self._run(
            pages, send=lambda payload: calls.append(payload) or (False, "OAuthException; code=190"))
        self.assertEqual(len(calls), 1)
        self.assertEqual(state["posted"], {})


if __name__ == "__main__":
    unittest.main()
