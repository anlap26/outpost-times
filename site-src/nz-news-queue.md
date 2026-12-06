# New Zealand daily news — procedure

Same mechanism as Brazil/Armenia (see brazil-news-queue.md): the news is written by the bot and pushed to `main`;
there is no news-writing GitHub Action. The daily trigger is a scheduled bot routine, once a day in the
morning (Asia/Nicosia; New Zealand is 11 hours ahead in summer, so NZ news of "today" is already out).

1. Collect 3–5 real, current stories (last 1–3 days) about New Zealand. Sources: Immigration New Zealand
   (immigration.govt.nz news and Amendment Circulars), Beehive (beehive.govt.nz, official ministerial releases),
   RNZ (rnz.co.nz), NZ Herald, Stuff, 1News, interest.co.nz, Stats NZ (stats.govt.nz), Reserve Bank (rbnz.govt.nz, OCR),
   IRD (ird.govt.nz), MBIE / Employment NZ, Tenancy Services, Health NZ (healthnz.govt.nz), NZTA Waka Kotahi
   (road closures, licences), Auckland Transport, Metlink, Environment Canterbury, MetService and NIWA (weather),
   NEMA / Civil Defence and GeoNet (earthquakes, volcanoes), DOC (tracks, huts), MPI (biosecurity), Tourism NZ / MBIE tourism data,
   Auckland/Christchurch/Queenstown airports.
   Priority: visas and residence (SMC, AEWV, Green List, visitor visa, NZeTA/IVL), Ukrainian special pathways,
   work and wages, OCR, inflation and the NZD rate, rent and housing, taxes and KiwiSaver, healthcare,
   transport and flights, weather and natural hazards, tourism season (campervans, Milford, Great Walks),
   major national news. Check each fact in at least one primary or two independent sources.
2. Add one dict per story at the top of `ARTICLES` in `site-src/content/new_zealand.py`
   (`country: "new-zealand"`, `type: "news"`, `date` = today, `sources`, `related` = 4–6 slugs, mostly NZ
   guides from `guides_nz_a/b/c/d.py`, ru + en). Slug must start with `new-zealand-` (or `auckland-`,
   `wellington-`, `christchurch-`, `queenstown-`). build.py requires 300+ words per language (check_news 250+);
   no padding (merge or skip thin stories). Include the section «Что это значит для живущих в Новой Зеландии» /
   «What it means for people living in New Zealand». Phrase things by citizenship (граждане России, Украины,
   Беларуси) where relevant. Never write «русский/русские/на русском/русскоязычный» and never mention the
   language of the site. No AI clichés. Don't duplicate an earlier item.
   Note: `_EXTRA` at the bottom of new_zealand.py appends an optional extra paragraph by slug (only if present).
3. Photo: Wikimedia Commons, free licence, credited in `credits.json` (or reuse an `nz-*` key);
   new keys need `img-src/nz-<key>-600/1200/1600.webp` (≤200 KB) + `-og.jpg`, an ALT entry in
   `content/nz_media.py`, and the slug mapped in `IMG` at the bottom of `content/new_zealand.py`.
4. `cd site-src && python3 check_news.py new-zealand <YYYY-MM-DD> && python3 build.py && python3 -m unittest test_facebook_post test_telegram_post`
5. `git checkout -- site-src/content/__pycache__` if it changed. Commit (without `[skip-social]` — the
   Facebook autopost posts RU pages, max 1 per run / 4 per day), `git pull --rebase origin main`, `git push`.
   Never force-push. Don't touch /scores/ or Telegram.
6. After deploy: curl the ru and en URLs (200), check them in sitemap-new-zealand.xml, sitemap.xml,
   news-sitemap.xml and /ru|en/new-zealand/rss.xml; resubmit sitemap-new-zealand.xml in Search Console.
