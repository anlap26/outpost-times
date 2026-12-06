# Armenia daily news — procedure

Same mechanism as Brazil (see brazil-news-queue.md): the news is written by the bot and pushed to `main`;
there is no news-writing GitHub Action. The daily trigger is a scheduled bot routine, once a day in the
morning (Asia/Nicosia).

1. Collect 3–5 real, current stories (last 1–3 days) about Armenia. Sources: Armenpress (armenpress.am), ARKA (arka.am),
   NEWS.am, Novosti-Armenia (newsarmenia.am), Verelq, CivilNet, bne IntelliNews, Statistical Committee (armstat.am),
   Central Bank of Armenia (cba.am, AMD rates and policy), State Revenue Committee (src.am), Migration and
   Citizenship Service (migration.mia.gov.am, mcs-permits.am), Ministry of Health (moh.am), arlis.am (laws),
   Yerevan City Hall (yerevan.am), Hydromet Center, rescue service road updates, Zvartnots airport, the UK FCDO travel advice.
   Priority: entry rules (180 days, internal passport), residence status and mcs-permits.am, work and EAEU rules,
   AMD exchange rate, prices and inflation, rent, taxes (IE turnover tax, microbusiness, IT), banks, cards and
   transfers, healthcare and universal insurance, security and border, transport and flights, holidays,
   weather and roads (Dilijan, Sevan, passes), major national news. Check each fact in at least one primary
   or two independent sources.
2. Add one dict per story at the top of `ARTICLES` in `site-src/content/armenia.py`
   (`country: "armenia"`, `type: "news"`, `date` = today, `sources`, `related` = 4–6 slugs, mostly Armenia
   guides from `guides_am_a/b/c.py`, ru + en). 250+ words per language, no padding (merge or skip thin
   stories). Include the section «Что это значит для живущих в Армении» /
   «What it means for people living in Armenia». Never write «русский/русские/на русском/русскоязычный»
   and never mention the language of the site. No AI clichés. Don't duplicate an earlier item.
3. Photo: Wikimedia Commons, free licence, credited in `credits.json` (or reuse an `am-*` key);
   add new keys to `theme.ALT` and map the slug in `IMG` at the bottom of `content/armenia.py`.
4. `cd site-src && python3 check_news.py armenia <YYYY-MM-DD> && python3 build.py && python3 -m unittest test_facebook_post test_telegram_post`
5. `git checkout -- site-src/content/__pycache__` if it changed. Commit (without `[skip-social]` — the
   Facebook autopost posts RU pages, max 1 per run / 4 per day), `git pull --rebase origin main`, `git push`.
   Never force-push. Don't touch /scores/ or Telegram.
6. After deploy: curl the ru and en URLs (200), check them in sitemap-armenia.xml, sitemap.xml,
   news-sitemap.xml and /ru|en/armenia/rss.xml; resubmit sitemap-armenia.xml in Search Console.
