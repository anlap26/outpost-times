# -*- coding: utf-8 -*-
"""Extra in-context links from the most-read pages (GA4, 6 Dec 2026) to the new practical guides."""
P = lambda l, c, s: f"/{l}/{c}/{s}/"
SA = "south-africa"
RENT, BANK, SIM, SAFE = ("south-africa-renting-apartment-lease-deposit-scams-2026", "south-africa-bank-account-for-newcomers-fica-2026",
                         "south-africa-sim-esim-rica-vodacom-mtn-2026", "south-africa-is-it-safe-tourists-scams-emergency-2026")
EES, DN, ECL = ("ees-etias-2027-what-changes-for-travellers", "digital-nomad-visas-income-thresholds-2027-compared",
                "total-solar-eclipse-2-august-2027-where-to-watch-spain-morocco-egypt")

def add(slug):
    ru = lambda c, s: P("ru", c, s); en = lambda c, s: P("en", c, s)
    if slug == "south-africa-visa-entry-rules-for-russians-2026":
        return ("## Что оформить сразу после въезда",
                f"Если вы приехали надолго, первым делом оформите [местную SIM с регистрацией RICA]({ru(SA, SIM)}), затем [счёт в банке]({ru(SA, BANK)}) и разберитесь с [арендой жилья]({ru(SA, RENT)}). Перед первой прогулкой по городу прочитайте [правила безопасности для туристов]({ru(SA, SAFE)})."), \
               ("## What to arrange right after you arrive",
                f"If you are staying long, first set up a [local SIM with RICA registration]({en(SA, SIM)}), then a [bank account]({en(SA, BANK)}) and sort out [renting a home]({en(SA, RENT)}). Before your first walk around the city, read the [safety rules for tourists]({en(SA, SAFE)}).")
    if slug == "south-africa-supermarkets-checkers-pick-n-pay-woolworths-delivery-2026":
        return ("## Что нужно для доставки и оплаты",
                f"Для заказа продуктов нужны местный номер и карта: см. [SIM и eSIM в ЮАР]({ru(SA, SIM)}) и [банковский счёт для новичка]({ru(SA, BANK)}). Если ищете жильё рядом с нужным магазином, сначала прочитайте [как снять квартиру]({ru(SA, RENT)})."), \
               ("## What you need for delivery and payment",
                f"To order groceries you need a local number and a card: see [SIM and eSIM in South Africa]({en(SA, SIM)}) and [a bank account for newcomers]({en(SA, BANK)}). If you are looking for a home near a particular store, first read [how to rent a flat]({en(SA, RENT)}).")
    if slug == "world-in-2027-expat-forecast":
        return ("## Подробные разборы по темам этого обзора",
                f"О границе Шенгена: [EES и ETIAS в 2027 году]({ru('world', EES)}). О порогах дохода: [визы для удалённой работы в 2027 году]({ru('world', DN)}). О поездках на лето: [полное солнечное затмение 2 августа 2027 года]({ru('world', ECL)})."), \
               ("## Detailed guides on topics in this overview",
                f"On the Schengen border: [EES and ETIAS in 2027]({en('world', EES)}). On income thresholds: [remote work visas in 2027]({en('world', DN)}). On summer trips: [the total solar eclipse of 2 August 2027]({en('world', ECL)}).")
    if slug == "cape-town-cost-of-living-and-rent-2026":
        return ("## Как снять жильё и не потерять деньги",
                f"Порядок платежей, срок возврата залога и схемы мошенников: [аренда жилья в ЮАР]({ru(SA, RENT)}). Безопасность по районам: [для туристов]({ru(SA, SAFE)})."), \
               ("## How to rent without losing money",
                f"The order of payments, deposit refund deadlines and scams: [renting a home in South Africa]({en(SA, RENT)}). Safety by area: [for tourists]({en(SA, SAFE)}).")
    if slug == "dengi-karty-i-banki-v-yuar":
        return ("## Если вы остаётесь в ЮАР надолго",
                f"Как открыть местный счёт по визе и какие документы просят банки: [банковский счёт в ЮАР для новичка]({ru(SA, BANK)}). Номер телефона для приложения: [SIM и RICA]({ru(SA, SIM)})."), \
               ("## If you are staying in South Africa long-term",
                f"How to open a local account on a visa and what banks ask for: [a bank account in South Africa for newcomers]({en(SA, BANK)}). A phone number for the app: [SIM and RICA]({en(SA, SIM)}).")
    if slug == "sim-internet-transport-i-load-shedding-v-keptaune":
        return ("## Регистрация SIM",
                f"Как зарегистрировать SIM по RICA и когда проще взять eSIM: [SIM и eSIM в ЮАР]({ru(SA, SIM)})."), \
               ("## SIM registration",
                f"How to register a SIM under RICA and when an eSIM is easier: [SIM and eSIM in South Africa]({en(SA, SIM)}).")
    return None

def apply(arts):
    for a in arts:
        r = add(a["slug"])
        if not r: continue
        for l, (h, p) in zip(("ru", "en"), r):
            b = a[l]["body"]
            if not any(h == x for x in b): b.extend([h, p])
