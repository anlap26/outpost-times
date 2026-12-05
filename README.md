# Outpost Times

Static bilingual (ru + en) news site: Outpost Times. Live at https://anlap26.github.io/outpost-times/
Country sections live at `/ru/<country>/` and `/en/<country>/`.

- Brand, base URL (domain), GA4 ID, AdSense client and contact email: `site-src/site.json` (single place to change).
- Content: `site-src/content/<country>.py` (one dict per article, ru + en, sources, keywords, optional FAQ).
- Add a country: add it to `countries` in `site.json` and create `site-src/content/<slug>.py`, import it in `build.py`.
- Build: `cd site-src && python3 build.py` -> writes `docs/` (GitHub Pages serves `main:/docs`).
- Related pages («Читайте также» / Related guides, 4–6 same-language links) are generated in `build_article` and on directory category pages. Re-run `cd site-src && python3 build.py` after each content batch so the blocks stay current.
- When the domain is bought: set `base_url` to `https://<domain>` and rebuild; `docs/CNAME` is generated automatically.
