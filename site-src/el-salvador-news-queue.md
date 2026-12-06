# El Salvador daily news — procedure

Same mechanism as Brazil (see brazil-news-queue.md): the news is written by the bot and pushed to `main`;
there is no news-writing GitHub Action. The daily trigger is a scheduled bot routine, once a day in the
morning (Asia/Nicosia).

1. Collect 3–5 real, current stories (last 1–3 days) about El Salvador. Sources: Diario El Salvador
   (diarioelsalvador.com), La Prensa Gráfica (laprensagrafica.com), El Mundo (elmundo.sv), elsalvador.com, El Faro,
   Reuters/AP/BBC/Rio Times for international coverage, the DGME (migracion.gob.sv, residence rules and fees),
   Banco Central de Reserva (bcr.gob.sv, trade, remittances, bitcoin registry), Ministerio de Hacienda (mh.gob.sv,
   taxes), Asamblea Legislativa (asamblea.gob.sv, decrees), the Tourism Ministry, IMF reviews, the UK FCDO and
   Government of Canada travel advice, the US Embassy, OPAMSS (construction), airports and airlines (flights).
   Priority: entry rules and residence for citizens of Russia, Ukraine and Belarus, rentista and the 90-day rule,
   Freedom Visa and investor news, bitcoin law and Chivo, taxes, banks and cards, rent and property, safety and the
   state of exception, healthcare, flights and tourism, prices, holidays and major national news. Check each fact in
   at least one primary or two independent sources; attribute official statistics to the authority.
2. Add one dict per story at the top of `ARTICLES` in `site-src/content/el_salvador.py`
   (`country: "el-salvador"`, `type: "news"`, `date` = today, `sources`, `related` = 4–6 slugs, mostly El Salvador
   guides from `guides_sv_a/b/c.py`, ru + en). 300+ words per language, no padding (merge or skip thin stories).
   Include the section «Что это значит для живущих в Сальвадоре» / «What it means for people living in El Salvador».
   Never write «русский/русские/на русском/русскоязычный» and never mention the language of the site. No AI
   clichés. Don't duplicate an earlier item.
3. Photo: Wikimedia Commons, free licence, credited in `credits.json` (or reuse an `sv-*` key listed in
   `content/_svimg.py`); add new keys to `ALT` in `content/_svimg.py` and map the slug in `_M` there (hero + two
   body photos; the module `el_salvador.py` calls `_svimg.wire(ARTICLES)` at the bottom).
4. `cd site-src && python3 check_news.py el-salvador <YYYY-MM-DD> && python3 build.py && python3 -m unittest test_facebook_post test_telegram_post`
5. `git checkout -- site-src/content/__pycache__` if it changed. Commit (without `[skip-social]` — the
   Facebook autopost posts RU pages, max 1 per run / 4 per day), `git pull --rebase origin main`, `git push`.
   Never force-push. Don't touch /scores/ or Telegram.
6. After deploy: curl the ru and en URLs (200), check them in sitemap-el-salvador.xml, sitemap.xml,
   news-sitemap.xml and /ru|en/el-salvador/rss.xml; resubmit sitemap-el-salvador.xml in Search Console.
