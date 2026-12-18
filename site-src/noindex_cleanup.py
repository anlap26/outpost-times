"""Cleanup of weak mass-generated pages, 17 Dec 2026 (approved by Kelli).

Pages listed here get <meta name="robots" content="noindex,follow"> and are removed from
every sitemap (main, country, news). They stay live and linked for readers.
Selection (Search Console 18 Sep - 17 Dec 2026 + Kelli's "Crawled/Discovered - not indexed" exports):
- articles in the Madagascar, Cambodia, Malaysia and Laos sections (0 impressions);
- short-lived exchange-rate / inflation / fuel / central-bank rate news;
- minor short-lived event notices with 0 impressions;
- mass-generated guides of 5-6 Dec for non-core countries with 0 impressions in both languages;
- the thin /spravochnik/ hub (en, ru).
Never a page with clicks, nor its other-language version. Core-country evergreen guides, hubs and
strong news stay indexed. See /workspace/tmp-seo-1217/cleanup.csv.
"""
import os
import re

NOINDEX_PATHS = {
    "/en/armenia/armenia-central-bank-refinancing-rate-7-25-percent-december-2026/",
    "/en/armenia/armenia-closed-roads-lars-black-ice-snow-weekend-december-2026/",
    "/en/armenia/armenia-inflation-november-2026-food-prices/",
    "/en/armenia/armenia-yerevan-gyumri-highway-talin-nine-crashes-28-vehicles-black-ice-december-2026/",
    "/en/armenia/armenia-yerevan-power-outages-ena-limit-high-power-appliances-december-2026/",
    "/en/belize/belize-cost-of-living-belize-city-san-pedro-2026/",
    "/en/belize/belize-entry-visa-russia-ukraine-belarus-2026/",
    "/en/belize/belize-renting-home-san-pedro-placencia-2026/",
    "/en/belize/belize-residence-permanent-qrp-work-permit-2026/",
    "/en/belize/belize-where-to-live-cayes-placencia-cayo-2026/",
    "/en/brazil/brazil-dollar-above-5-70-fiscal-package-monday/",
    "/en/brazil/brazil-dollar-real-5-78-fed-hike-fiscal-pec-chamber/",
    "/en/brazil/brazil-heat-wave-red-alert-bahia-storms-sao-paulo-parana-december-2026/",
    "/en/brazil/brazil-pf-teresina-fake-documents-passport-arrests/",
    "/en/brazil/brazil-storm-alerts-southeast-south-weekend-december-2026/",
    "/en/cambodia/cambodia-air-cambodia-vladivostok-phnom-penh-december-2026/",
    "/en/cambodia/cambodia-cost-of-living-phnom-penh-2026/",
    "/en/cambodia/cambodia-entry-visa-earrival-cities-2026/",
    "/en/cambodia/cambodia-er-retirement-visa-requirements-cost-2026/",
    "/en/cambodia/cambodia-long-stay-visa-eb-extension-work-permit-2026/",
    "/en/cambodia/cambodia-sim-card-esim-bank-account-foreigners-2026/",
    "/en/cambodia/cambodia-thailand-border-50km-warning-december-2026/",
    "/en/egypt/egypt-embassies-visa-moscow-kyiv-how-to-apply-2026/",
    "/en/egypt/egypt-in-february-weather-sea-ramadan/",
    "/en/egypt/egypt-sim-card-esim-tourists/",
    "/en/egypt/egypt-tipping-how-much-baksheesh/",
    "/en/el-salvador/el-salvador-air-europa-madrid-direct-flights-december-2026/",
    "/en/el-salvador/el-salvador-construction-boom-cranes-opamss-8000-million-december-2026/",
    "/en/el-salvador/el-salvador-free-tow-truck-mop-te-asiste-2510-0199-until-3-january-2027/",
    "/en/el-salvador/el-salvador-strong-waves-rip-currents-14-16-december-2026-marn/",
    "/en/georgia/georgia-fuel-prices-fall-december-2026/",
    "/en/georgia/georgia-inflation-november-2026-transport-rent-prices/",
    "/en/georgia/tbilisi-new-year-village-christmas-tree-december-2026/",
    "/en/kenya/kenya-cbk-holds-rate-8-75-shilling-130-december-2026/",
    "/en/kenya/kenya-jkia-festive-travel-jamhuri-airspace-december-2026/",
    "/en/laos/laos-cost-of-living-vientiane-rent-budget-2026/",
    "/en/laos/laos-khammuan-revenue-growth-december-2026/",
    "/en/laos/laos-mekong-navigation-study-december-2026/",
    "/en/laos/laos-visa-extension-fees-where-to-apply-2026/",
    "/en/laos/laos-visa-free-30-days-90-in-180-2026/",
    "/en/madagascar/madagascar-assembly-impeaches-rajoelina-116-votes-december-2026/",
    "/en/madagascar/madagascar-best-time-to-visit-weather-by-month/",
    "/en/madagascar/madagascar-cost-of-living-prices-2026/",
    "/en/madagascar/madagascar-cyclone-season-2026-2027-outlook-december-2026/",
    "/en/madagascar/madagascar-gen-z-leaders-demand-assembly-dissolution-december-2026/",
    "/en/madagascar/madagascar-money-ariary-atm-cards-2026/",
    "/en/madagascar/madagascar-new-arrest-warrants-madarail-11-million-december-2026/",
    "/en/madagascar/madagascar-safety-health-vaccinations-malaria-2026/",
    "/en/madagascar/madagascar-shrimp-mangrove-crab-fishing-ban-three-months-december-2026/",
    "/en/madagascar/madagascar-visa-evisa-entry-rules-2026/",
    "/en/madagascar/nosy-be-travel-guide-islands-when-to-go-2026/",
    "/en/malaysia/malaysia-cost-of-living-kuala-lumpur-rent-budget-2026/",
    "/en/malaysia/malaysia-de-rantau-48-months-three-renewals-december-2026/",
    "/en/malaysia/malaysia-de-rantau-nomad-pass-requirements-income-fees-2026/",
    "/en/malaysia/malaysia-entry-visa-mdac-de-rantau-cities-2026/",
    "/en/malaysia/malaysia-mm2h-requirements-silver-gold-platinum-2026/",
    "/en/malaysia/malaysia-ringgit-4-162-december-2026/",
    "/en/malaysia/malaysia-sim-card-esim-bank-account-foreigners-2026/",
    "/en/morocco/morocco-10-day-route-itinerary/",
    "/en/morocco/morocco-dirham-banknote-rates-9-december-2026/",
    "/en/morocco/morocco-healthcare-insurance-clinics-2026/",
    "/en/new-zealand/new-zealand-inflation-forecast-4-3-percent-ocr-hike-december-2026/",
    "/en/new-zealand/new-zealand-ocr-raised-to-3-percent-december-2026/",
    "/en/paraguay/paraguay-inflation-november-2026-dollar-6250-guaranies/",
    "/en/paraguay/paraguay-renting-apartment-asuncion-2026/",
    "/en/paraguay/paraguay-travel-route-asuncion-missions-iguazu-2027/",
    "/en/serbia/serbia-fuel-prices-petrol-down-diesel-unchanged-december-2026/",
    "/en/serbia/serbia-ice-schools-closed-esdnevnik-eid-thaw-forecast-december-2026/",
    "/en/serbia/serbia-nbs-key-rate-6-percent-unchanged-inflation-december-2026/",
    "/en/south-africa/south-africa-january-2027-fuel-price-outlook-diesel-petrol-rand/",
    "/en/south-africa/south-africa-lebombo-border-mozambique-truck-queues-40km-extra-officers-drones-december-2026/",
    "/en/south-africa/spravochnik/",
    "/en/tanzania/zanzibar-where-to-stay-nungwi-kendwa-paje/",
    "/en/uruguay/uruguay-banks-money-dollars-cards-2026/",
    "/en/uruguay/uruguay-cost-of-living-montevideo-2026/",
    "/en/uruguay/uruguay-documents-apostille-cedula-2026/",
    "/en/uruguay/uruguay-dollar-annual-record-41-pesos-december-2026/",
    "/en/uruguay/uruguay-healthcare-mutualista-insurance-2026/",
    "/en/uruguay/uruguay-renting-apartment-montevideo-2026/",
    "/en/uruguay/uruguay-where-to-live-montevideo-cities-2026/",
    "/ru/armenia/armenia-central-bank-refinancing-rate-7-25-percent-december-2026/",
    "/ru/armenia/armenia-closed-roads-lars-black-ice-snow-weekend-december-2026/",
    "/ru/armenia/armenia-inflation-november-2026-food-prices/",
    "/ru/armenia/armenia-yerevan-gyumri-highway-talin-nine-crashes-28-vehicles-black-ice-december-2026/",
    "/ru/armenia/armenia-yerevan-power-outages-ena-limit-high-power-appliances-december-2026/",
    "/ru/belize/belize-cost-of-living-belize-city-san-pedro-2026/",
    "/ru/belize/belize-entry-visa-russia-ukraine-belarus-2026/",
    "/ru/belize/belize-renting-home-san-pedro-placencia-2026/",
    "/ru/belize/belize-residence-permanent-qrp-work-permit-2026/",
    "/ru/belize/belize-where-to-live-cayes-placencia-cayo-2026/",
    "/ru/brazil/brazil-dollar-above-5-70-fiscal-package-monday/",
    "/ru/brazil/brazil-dollar-real-5-78-fed-hike-fiscal-pec-chamber/",
    "/ru/brazil/brazil-heat-wave-red-alert-bahia-storms-sao-paulo-parana-december-2026/",
    "/ru/brazil/brazil-pf-teresina-fake-documents-passport-arrests/",
    "/ru/brazil/brazil-storm-alerts-southeast-south-weekend-december-2026/",
    "/ru/cambodia/cambodia-air-cambodia-vladivostok-phnom-penh-december-2026/",
    "/ru/cambodia/cambodia-cost-of-living-phnom-penh-2026/",
    "/ru/cambodia/cambodia-entry-visa-earrival-cities-2026/",
    "/ru/cambodia/cambodia-er-retirement-visa-requirements-cost-2026/",
    "/ru/cambodia/cambodia-long-stay-visa-eb-extension-work-permit-2026/",
    "/ru/cambodia/cambodia-sim-card-esim-bank-account-foreigners-2026/",
    "/ru/cambodia/cambodia-thailand-border-50km-warning-december-2026/",
    "/ru/egypt/egypt-embassies-visa-moscow-kyiv-how-to-apply-2026/",
    "/ru/egypt/egypt-in-february-weather-sea-ramadan/",
    "/ru/egypt/egypt-sim-card-esim-tourists/",
    "/ru/egypt/egypt-tipping-how-much-baksheesh/",
    "/ru/el-salvador/el-salvador-air-europa-madrid-direct-flights-december-2026/",
    "/ru/el-salvador/el-salvador-construction-boom-cranes-opamss-8000-million-december-2026/",
    "/ru/el-salvador/el-salvador-free-tow-truck-mop-te-asiste-2510-0199-until-3-january-2027/",
    "/ru/el-salvador/el-salvador-strong-waves-rip-currents-14-16-december-2026-marn/",
    "/ru/georgia/georgia-fuel-prices-fall-december-2026/",
    "/ru/georgia/georgia-inflation-november-2026-transport-rent-prices/",
    "/ru/georgia/tbilisi-new-year-village-christmas-tree-december-2026/",
    "/ru/kenya/kenya-cbk-holds-rate-8-75-shilling-130-december-2026/",
    "/ru/kenya/kenya-jkia-festive-travel-jamhuri-airspace-december-2026/",
    "/ru/laos/laos-cost-of-living-vientiane-rent-budget-2026/",
    "/ru/laos/laos-khammuan-revenue-growth-december-2026/",
    "/ru/laos/laos-mekong-navigation-study-december-2026/",
    "/ru/laos/laos-visa-extension-fees-where-to-apply-2026/",
    "/ru/laos/laos-visa-free-30-days-90-in-180-2026/",
    "/ru/madagascar/madagascar-assembly-impeaches-rajoelina-116-votes-december-2026/",
    "/ru/madagascar/madagascar-best-time-to-visit-weather-by-month/",
    "/ru/madagascar/madagascar-cost-of-living-prices-2026/",
    "/ru/madagascar/madagascar-cyclone-season-2026-2027-outlook-december-2026/",
    "/ru/madagascar/madagascar-gen-z-leaders-demand-assembly-dissolution-december-2026/",
    "/ru/madagascar/madagascar-money-ariary-atm-cards-2026/",
    "/ru/madagascar/madagascar-new-arrest-warrants-madarail-11-million-december-2026/",
    "/ru/madagascar/madagascar-safety-health-vaccinations-malaria-2026/",
    "/ru/madagascar/madagascar-shrimp-mangrove-crab-fishing-ban-three-months-december-2026/",
    "/ru/madagascar/madagascar-visa-evisa-entry-rules-2026/",
    "/ru/madagascar/nosy-be-travel-guide-islands-when-to-go-2026/",
    "/ru/malaysia/malaysia-cost-of-living-kuala-lumpur-rent-budget-2026/",
    "/ru/malaysia/malaysia-de-rantau-48-months-three-renewals-december-2026/",
    "/ru/malaysia/malaysia-de-rantau-nomad-pass-requirements-income-fees-2026/",
    "/ru/malaysia/malaysia-entry-visa-mdac-de-rantau-cities-2026/",
    "/ru/malaysia/malaysia-mm2h-requirements-silver-gold-platinum-2026/",
    "/ru/malaysia/malaysia-ringgit-4-162-december-2026/",
    "/ru/malaysia/malaysia-sim-card-esim-bank-account-foreigners-2026/",
    "/ru/morocco/morocco-10-day-route-itinerary/",
    "/ru/morocco/morocco-dirham-banknote-rates-9-december-2026/",
    "/ru/morocco/morocco-healthcare-insurance-clinics-2026/",
    "/ru/new-zealand/new-zealand-inflation-forecast-4-3-percent-ocr-hike-december-2026/",
    "/ru/new-zealand/new-zealand-ocr-raised-to-3-percent-december-2026/",
    "/ru/paraguay/paraguay-inflation-november-2026-dollar-6250-guaranies/",
    "/ru/paraguay/paraguay-renting-apartment-asuncion-2026/",
    "/ru/paraguay/paraguay-travel-route-asuncion-missions-iguazu-2027/",
    "/ru/serbia/serbia-fuel-prices-petrol-down-diesel-unchanged-december-2026/",
    "/ru/serbia/serbia-ice-schools-closed-esdnevnik-eid-thaw-forecast-december-2026/",
    "/ru/serbia/serbia-nbs-key-rate-6-percent-unchanged-inflation-december-2026/",
    "/ru/south-africa/south-africa-january-2027-fuel-price-outlook-diesel-petrol-rand/",
    "/ru/south-africa/south-africa-lebombo-border-mozambique-truck-queues-40km-extra-officers-drones-december-2026/",
    "/ru/south-africa/spravochnik/",
    "/ru/tanzania/zanzibar-where-to-stay-nungwi-kendwa-paje/",
    "/ru/uruguay/uruguay-banks-money-dollars-cards-2026/",
    "/ru/uruguay/uruguay-cost-of-living-montevideo-2026/",
    "/ru/uruguay/uruguay-documents-apostille-cedula-2026/",
    "/ru/uruguay/uruguay-dollar-annual-record-41-pesos-december-2026/",
    "/ru/uruguay/uruguay-healthcare-mutualista-insurance-2026/",
    "/ru/uruguay/uruguay-renting-apartment-montevideo-2026/",
    "/ru/uruguay/uruguay-where-to-live-montevideo-cities-2026/",
    # Phase 1, 18 Dec 2026. Search Console 18 Sep–17 Dec: 0 impressions in both languages.
    # Holiday news duplicates the evergreen calendar guide, which stays indexed.
    # The petrol notice is the same short-lived fuel class as the 17 Dec cleanup.
    "/en/argentina/argentina-2027-public-holidays-calendar-published/",
    "/en/brazil/brazil-petrol-ethanol-tax-relief-extended-31-december-2026/",
    "/en/paraguay/paraguay-2027-public-holidays-calendar-long-weekends/",
    "/ru/argentina/argentina-2027-public-holidays-calendar-published/",
    "/ru/brazil/brazil-petrol-ethanol-tax-relief-extended-31-december-2026/",
    "/ru/paraguay/paraguay-2027-public-holidays-calendar-long-weekends/",
}


def apply_noindex(out_dir):
    n = 0
    for p in sorted(NOINDEX_PATHS):
        f = os.path.join(out_dir, p.strip("/"), "index.html")
        if not os.path.exists(f):
            continue
        s = open(f, encoding="utf-8").read()
        s2, k = re.subn(r'<meta name="robots" content="(?!noindex)[^"]*">', '<meta name="robots" content="noindex,follow">', s, count=1)
        if k:
            open(f, "w", encoding="utf-8").write(s2)
        n += 1
    return n


def _is_noindex_file(out_dir, loc):
    m = re.match(r"https?://[^/]+(/.*)$", loc)
    path = m.group(1) if m else loc
    f = os.path.join(out_dir, path.strip("/"), "index.html") if not path.endswith(".html") else os.path.join(out_dir, path.strip("/"))
    if not os.path.isfile(f):
        return False
    mm = re.search(r'<meta name="robots" content="([^"]*)"', open(f, encoding="utf-8").read())
    return bool(mm and "noindex" in mm.group(1).lower())


def drop_noindex_from_sitemaps(out_dir):
    """Remove every <url> whose page carries noindex, from all sitemap*.xml files (files are kept)."""
    removed = 0
    for name in sorted(os.listdir(out_dir)):
        if not (name.startswith("sitemap") and name.endswith(".xml")) and name != "news-sitemap.xml":
            continue
        fp = os.path.join(out_dir, name)
        s = open(fp, encoding="utf-8").read()
        def repl(m):
            nonlocal removed
            loc = re.search(r"<loc>([^<]+)</loc>", m.group(0))
            if loc and _is_noindex_file(out_dir, loc.group(1).strip()):
                removed += 1
                return ""
            return m.group(0)
        s2 = re.sub(r"<url>.*?</url>", repl, s, flags=re.S)
        if s2 != s:
            open(fp, "w", encoding="utf-8").write(s2)
    return removed


# Strong evergreen guides for the core countries that Google had discovered but not indexed.
# Linked from the home pages (ru/en) so they get crawl priority. slug -> exists in both languages.
CORE_GUIDE_LINKS = {
    "georgia": ["georgia-residence-permit-types-2026", "georgia-bank-account-foreigners-2026", "georgia-cost-of-living-2026"],
    "armenia": ["armenia-residence-permit-new-rules-november-2026", "armenia-bank-account-foreigners-2026", "armenia-cost-of-living-2026"],
    "serbia": ["serbia-residence-permit-russians-2026-guide", "serbia-bank-account-foreigners-2026", "serbia-cost-of-living-2026"],
    "el-salvador": ["el-salvador-residence-categories-fees-2026", "el-salvador-rentista-residency-90-day-rule-guide", "el-salvador-cost-of-living-2026"],
    "brazil": ["moving-to-brazil-step-by-step-plan", "brazil-banks-for-foreigners-nubank-inter-c6-2026", "brazil-cost-of-living-rent-by-city-2026"],
    "new-zealand": ["new-zealand-visitor-visa-how-to-apply-2026", "new-zealand-moving-with-pets-2026", "new-zealand-flights-from-europe-cyprus-arrival-2026"],
}


def home_core_guides_block(B, l):
    """Homepage block linking strong evergreen guides of the core countries (17 Dec 2026)."""
    arts = {(a["country"], a["slug"]): a for a in B.ARTS}
    parts = []
    for c, slugs in CORE_GUIDE_LINKS.items():
        links = []
        for slug in slugs:
            a = arts.get((c, slug))
            path = f"/{l}/{c}/{slug}/"
            if not a or path in NOINDEX_PATHS:
                continue
            links.append(f'<a href="{B.href(path)}">{B.E(a[l]["title"])}</a>')
        if links:
            parts.append(f'<li><a href="{B.href(f"/{l}/{c}/")}"><strong>{B.E(B.COUNTRIES[c][l])}</strong></a>: ' + " · ".join(links) + "</li>")
    if not parts:
        return ""
    head = "Гиды для переезда и жизни" if l == "ru" else "Guides for moving and living abroad"
    return f'<section class="hm-sec" aria-label="{head}"><div class="hm-h"><h2>{head}</h2></div><ul class="hm-core-guides">' + "".join(parts) + "</ul></section>"
