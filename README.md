# expat-news (working name: Relocant24)

Static news site for Russian-speaking (ru) and English-speaking (en) expats/relocants.
Country sections live at `/ru/<country>/` and `/en/<country>/`.

- Brand, base URL (domain), GA4 ID, AdSense client and contact email: `site-src/site.json` (single place to change).
- Content: `site-src/content/<country>.py` (one dict per article, ru + en, sources, keywords, optional FAQ).
- Add a country: add it to `countries` in `site.json` and create `site-src/content/<slug>.py`, import it in `build.py`.
- Build: `cd site-src && python3 build.py` -> writes `docs/` (GitHub Pages serves `main:/docs`).
- When the domain is bought: set `base_url` to `https://<domain>` and rebuild; `docs/CNAME` is generated automatically.
