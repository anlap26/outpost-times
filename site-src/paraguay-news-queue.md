# Paraguay daily news — procedure

Same mechanism as Africa (see africa-queue.md): the news is written by the bot and pushed to `main`;
there is no news-writing GitHub Action (it would need an LLM). The daily trigger is a scheduled bot
routine, once a day in the morning (Asia/Nicosia).

1. Collect 3–5 real, current stories (last 1–3 days) from ABC Color, Última Hora, La Nación, RDN, Ahendu, BCP,
   DNM (Migraciones), DNIT, INE, IPS, MSPBS, MOPC, Municipalidad de Asunción, DMH (meteorología), etc.
   Priority: migration (DNM, residence and citizenship rules), the dollar rate and UI, prices, taxes, security, transport/flights, holidays,
   health (dengue…), major national news. Check each fact in at least one primary or two independent sources.
2. Add one dict per story at the top of `ARTICLES` in `site-src/content/paraguay.py`
   (`type: "news"`, `date` = today, `sources`, `related` = 4–6 slugs, mostly Paraguay guides (slugs paraguay-*, moving-to-paraguay-step-by-step-plan), ru + en).
   250+ words per language, no padding (merge or skip thin stories). Include the section
   «Что это значит для живущих в Уругвае» / «What it means for people living in Paraguay».
   Never write «русский/русские/на русском/русскоязычный». No AI clichés. Don't duplicate an earlier item.
3. Photo: Wikimedia Commons, free licence, credited in `credits.json`; add keys to `theme.ALT`
   and map the slug in `theme.ART_IMG`.
4. `cd site-src && python3 check_news.py paraguay <YYYY-MM-DD> && python3 build.py && python3 -m unittest test_facebook_post test_telegram_post`
5. Commit (without `[skip-social]` — the Facebook autopost posts RU pages, max 1 per run / 4 per day),
   `git pull --rebase origin main`, `git push`. Never force-push. Don't touch /scores/ or Telegram.
6. After deploy: curl the ru and en URLs (200), check them in sitemap-paraguay.xml, sitemap.xml,
   news-sitemap.xml and /ru|en/paraguay/rss.xml; re-run IndexNow / resubmit the sitemap in Search Console.
