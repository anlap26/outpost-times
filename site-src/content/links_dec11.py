# -*- coding: utf-8 -*-
"""In-context links (11 Dec 2026) from the most-read existing guides to the new practical guides of the same day."""
P = lambda l, c, s: f"/{l}/{c}/{s}/"
SA, BR, AR = "south-africa", "brazil", "argentina"
PR_HOW = "south-africa-permanent-residence-how-to-apply-bi-947-fees-documents-2026"
LS = "johannesburg-pretoria-load-shedding-status-eskom-city-power-outages-2026"
FEE = "brazil-visa-cost-fees-embassy-moscow-federal-police-crnm-2026"
SCH = "brazil-international-schools-sao-paulo-rio-fees-admissions-2026"
PROP = "argentina-buying-property-foreigner-cuit-escribano-taxes-costs-2026"
REN = "argentina-rentista-residence-requirements-5-smvm-radex-2026"

def add(slug):
    ru = lambda c, s: P("ru", c, s); en = lambda c, s: P("en", c, s)
    if slug == "south-africa-visa-entry-rules-for-russians-2026":
        return ("## Если планируете остаться: ПМЖ",
                f"Как подать на постоянное проживание, сколько стоят сборы DHA и VFS и сколько ждать ответа: [ПМЖ в ЮАР, пошаговая подача]({ru(SA, PR_HOW)})."), \
               ("## If you plan to stay: permanent residence",
                f"How to apply for permanent residence, what the DHA and VFS fees are and how long the wait is: [permanent residence in South Africa, step by step]({en(SA, PR_HOW)}).")
    if slug == "south-africa-permanent-residence-citizenship-2026":
        return ("## Как подать заявление",
                f"Сборы, список документов, запись в VFS и сроки рассмотрения: [как подать на ПМЖ в ЮАР]({ru(SA, PR_HOW)})."), \
               ("## How to apply",
                f"Fees, the document list, the VFS appointment and processing times: [how to apply for permanent residence in South Africa]({en(SA, PR_HOW)}).")
    if slug == "cape-town-load-shedding-water-electricity-guide-2026":
        return ("## А в Йоханнесбурге и Претории",
                f"Текущая картина с отключениями в Gauteng и как узнать расписание: [load shedding в Йоханнесбурге и Претории]({ru(SA, LS)})."), \
               ("## And in Johannesburg and Pretoria",
                f"The current picture in Gauteng and how to find your schedule: [load shedding in Johannesburg and Pretoria]({en(SA, LS)}).")
    if slug == "brazil-citizenship-naturalization-celpe-bras-2026":
        return ("## Сколько стоит виза и ВНЖ",
                f"Сборы посольства в Москве и Федеральной полиции за визу, ВНЖ и карту CRNM: [стоимость визы в Бразилию]({ru(BR, FEE)})."), \
               ("## What the visa and residence cost",
                f"Embassy and Federal Police fees for the visa, residence and the CRNM card: [Brazil visa cost]({en(BR, FEE)}).")
    if slug == "brazil-entry-rules-visa-free-by-citizenship-2026":
        return ("## Сколько стоит виза",
                f"Сборы за визу VIVIS и временные визы, сбор за CRNM: [стоимость визы в Бразилию]({ru(BR, FEE)})."), \
               ("## What the visa costs",
                f"Fees for the VIVIS visa and temporary visas and the CRNM fee: [Brazil visa cost]({en(BR, FEE)}).")
    if slug == "brazil-cost-of-living-rent-by-city-2026":
        return ("## Школы с обучением на английском",
                f"Если переезжаете с детьми, сравните расходы на обучение: [международные школы в Сан-Паулу и Рио]({ru(BR, SCH)})."), \
               ("## Schools taught in English",
                f"If you are moving with children, compare tuition costs: [international schools in São Paulo and Rio]({en(BR, SCH)}).")
    if slug == "brazil-schools-kindergartens-learning-portuguese-2026":
        return ("## Международные школы",
                f"Цены, сроки приёма и программы Graded, St. Paul's и EARJ: [международные школы в Бразилии]({ru(BR, SCH)})."), \
               ("## International schools",
                f"Fees, admission dates and programmes at Graded, St. Paul's and EARJ: [international schools in Brazil]({en(BR, SCH)}).")
    if slug == "argentina-banks-money-cards-transfers-2026":
        return ("## Если планируете купить недвижимость",
                f"Что нужно иностранцу, какие налоги и как проходит сделка: [покупка недвижимости в Аргентине]({ru(AR, PROP)})."), \
               ("## If you plan to buy property",
                f"What a foreigner needs, the taxes and how the sale works: [buying property in Argentina]({en(AR, PROP)}).")
    if slug == "argentina-residence-permit-types-rentista-nomad-2026":
        return ("## Подробно о ВНЖ рентиста",
                f"Порог дохода в песо, документы, сборы и подача через RaDEX: [ВНЖ рентиста в Аргентине]({ru(AR, REN)})."), \
               ("## The rentista route in detail",
                f"The peso income threshold, documents, fees and the RaDEX application: [the Argentina rentista visa]({en(AR, REN)}).")
    return None

def apply(arts):
    for a in arts:
        r = add(a["slug"])
        if not r: continue
        for l, (h, p) in zip(("ru", "en"), r):
            b = a[l]["body"]
            if not any(h == x for x in b): b.extend([h, p])
