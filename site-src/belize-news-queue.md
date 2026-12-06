# Belize daily news — procedure

Same mechanism as Africa (see africa-queue.md): the news is written by the bot and pushed to `main`;
there is no news-writing GitHub Action (it would need an LLM). The daily trigger is a scheduled bot
routine, once a day in the morning (Asia/Nicosia).

1. Collect 3–5 real, current stories (last 1–3 days) from Breaking Belize News, Love FM, Greater Belize Media (News 5), 7News, Amandala, the Government Press Office, the Immigration Department, Central Bank of Belize, Belize Tourism Board, National Meteorological Service, etc.
   Priority: migration (Immigration Department, residence and citizenship rules, fees), banks and the Belize dollar peg, prices, taxes, security (state of emergency, advisories), transport/flights and water taxis, holidays, hurricane season,
   health, major national news. Check each fact in at least one primary or two independent sources.
2. Add one dict per story at the top of `ARTICLES` in `site-src/content/belize.py`
   (`type: "news"`, `date` = today, `sources`, `related` = 4–6 slugs, mostly Belize guides (slugs belize-*, moving-to-belize-step-by-step-plan), ru + en).
   250+ words per language, no padding (merge or skip thin stories). Include the section
   «Что это значит для живущих в Белизе» / «What it means for people living in Belize».
   Never write «русский/русские/на русском/русскоязычный». No AI clichés. Don't duplicate an earlier item.
3. Photo: Wikimedia Commons, free licence, credited in `credits.json`; add keys to `theme.ALT`
   and map the slug in `theme.ART_IMG`.
4. `cd site-src && python3 check_news.py belize <YYYY-MM-DD> && python3 build.py && python3 -m unittest test_facebook_post test_telegram_post`
5. Commit (without `[skip-social]` — the Facebook autopost posts RU pages, max 1 per run / 4 per day),
   `git pull --rebase origin main`, `git push`. Never force-push. Don't touch /scores/ or Telegram.
6. After deploy: curl the ru and en URLs (200), check them in sitemap-belize.xml, sitemap.xml,
   news-sitemap.xml and /ru|en/belize/rss.xml; re-run IndexNow / resubmit the sitemap in Search Console.
