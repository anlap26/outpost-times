# Georgia daily news — procedure

Same mechanism as Brazil (see brazil-news-queue.md): the news is written by the bot and pushed to `main`;
there is no news-writing GitHub Action. The daily trigger is a scheduled bot routine, once a day in the
morning (Asia/Nicosia).

1. Collect 3–5 real, current stories (last 1–3 days) about Georgia. Sources: Civil Georgia (civil.ge),
   Interpressnews, Agenda.ge, 1TV, Bizzone (bizzone.info), BM.ge, Geostat (geostat.ge),
   National Bank of Georgia (nbg.gov.ge, GEL rates), Revenue Service (rs.ge), Public Service Hall /
   SDA (sda.gov.ge), Ministry of Foreign Affairs (geoconsul.gov.ge), matsne.gov.ge (laws), Tbilisi City Hall,
   Georgian Railway, Tbilisi/Batumi/Kutaisi airports, meteo.gov.ge, the UK FCDO travel advice.
   Priority: entry rules, insurance, residence permits and the right to work for foreigners, GEL exchange
   rate, prices and inflation, rent, taxes (1% small business, VAT), banks and transfers, security and
   protests, transport and flights, holidays, weather and roads (Gudauri/Kazbegi, Batumi), health,
   major national news. Check each fact in at least one primary or two independent sources.
2. Add one dict per story at the top of `ARTICLES` in `site-src/content/georgia.py`
   (`country: "georgia"`, `type: "news"`, `date` = today, `sources`, `related` = 4–6 slugs, mostly Georgia
   guides from `guides_ge_a/b/c.py`, ru + en). 250+ words per language, no padding (merge or skip thin
   stories). Include the section «Что это значит для живущих в Грузии» /
   «What it means for people living in Georgia». Never write «русский/русские/на русском/русскоязычный»
   and never mention the language of the site. No AI clichés. Don't duplicate an earlier item.
3. Photo: Wikimedia Commons, free licence, credited in `credits.json` (or reuse a `ge-*` key);
   add new keys to `theme.ALT` and map the slug in `IMG` at the bottom of `content/georgia.py`.
4. `cd site-src && python3 check_news.py georgia <YYYY-MM-DD> && python3 build.py && python3 -m unittest test_facebook_post test_telegram_post`
5. `git checkout -- site-src/content/__pycache__` if it changed. Commit (without `[skip-social]` — the
   Facebook autopost posts RU pages, max 1 per run / 4 per day), `git pull --rebase origin main`, `git push`.
   Never force-push. Don't touch /scores/ or Telegram.
6. After deploy: curl the ru and en URLs (200), check them in sitemap-georgia.xml, sitemap.xml,
   news-sitemap.xml and /ru|en/georgia/rss.xml; resubmit sitemap-georgia.xml in Search Console.
