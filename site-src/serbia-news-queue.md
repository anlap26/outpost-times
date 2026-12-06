# Serbia daily news — procedure

Same mechanism as Brazil (see brazil-news-queue.md): the news is written by the bot and pushed to `main`;
there is no news-writing GitHub Action. The daily trigger is a scheduled bot routine, once a day in the
morning (Asia/Nicosia).

1. Collect 3–5 real, current stories (last 1–3 days) about Serbia. Sources: RTS (rts.rs), Tanjug, B92, N1 (n1info.rs),
   NIN, Danas, Politika, Beta, Euronews Srbija, SNM (snm.rs), Telegraf, Espreso/Kurir (fuel prices, only with a second
   source), Republic Electoral Commission (rik.parlament.gov.rs), Government (srbija.gov.rs), Ministry of Interior
   (mup.gov.rs, foreigners, white card, traffic), National Bank of Serbia (nbs.rs, RSD rate, key rate), Tax
   Administration (purs.gov.rs), Statistical Office (stat.gov.rs, inflation), RFZO (health insurance), RHMZ (hidmet.gov.rs,
   weather warnings), Putevi Srbije / AMSS (roads), Belgrade airport, Srbijavoz, Grad Beograd (beograd.rs), the UK FCDO.
   Priority: entry and visa-free rules for Russian, Ukrainian and Belarusian citizens, visa runs and the 30/90-day
   limits, white card, residence and single permit, pausal and taxes, banks and cards, RSD rate, prices, fuel and
   inflation, rent, healthcare, transport and flights, holidays, weather and roads, elections and major national
   news. Check each fact in at least one primary or two independent sources.
2. Add one dict per story at the top of `ARTICLES` in `site-src/content/serbia.py`
   (`country: "serbia"`, `type: "news"`, `date` = today, `sources`, `related` = 4–6 slugs, mostly Serbia
   guides from `guides_rs_a/b/c.py`, ru + en). 300+ words per language, no padding (merge or skip thin
   stories). Include the section «Что это значит для живущих в Сербии» /
   «What it means for people living in Serbia». Never write «русский/русские/на русском/русскоязычный»
   and never mention the language of the site. No AI clichés. Don't duplicate an earlier item.
3. Photo: Wikimedia Commons, free licence, credited in `credits.json` (or reuse an `rs-*` key listed in
   `content/_rsimg.py`); add new keys to `ALT` in `content/_rsimg.py` and map the slug in `IMG` at the bottom
   of `content/serbia.py`.
4. `cd site-src && python3 check_news.py serbia <YYYY-MM-DD> && python3 build.py && python3 -m unittest test_facebook_post test_telegram_post`
5. `git checkout -- site-src/content/__pycache__` if it changed. Commit (without `[skip-social]` — the
   Facebook autopost posts RU pages, max 1 per run / 4 per day), `git pull --rebase origin main`, `git push`.
   Never force-push. Don't touch /scores/ or Telegram.
6. After deploy: curl the ru and en URLs (200), check them in sitemap-serbia.xml, sitemap.xml,
   news-sitemap.xml and /ru|en/serbia/rss.xml; resubmit sitemap-serbia.xml in Search Console.
