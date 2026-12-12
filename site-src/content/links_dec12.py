# -*- coding: utf-8 -*-
"""In-context links (12 Dec 2026) from existing pages to the new Nedbank, Standard Bank and Serbia digital nomad guides."""
from .guides_dec12_ot import NED_SLUG, SB_SLUG, DN_SLUG
P = lambda l, c, s: f"/{l}/{c}/{s}/"
SA, RS = "south-africa", "serbia"

def add(slug):
    if slug == "south-africa-bank-account-for-newcomers-fica-2026":
        return ("## Подробно по двум банкам",
                f"Какие документы просит [Nedbank]({P('ru', SA, NED_SLUG)}) и как открыть счёт временному резиденту в [Standard Bank]({P('ru', SA, SB_SLUG)}): отдельные гиды по каждому банку."), \
               ("## Bank by bank",
                f"What [Nedbank]({P('en', SA, NED_SLUG)}) asks for, and how a temporary resident opens an account at [Standard Bank]({P('en', SA, SB_SLUG)}): a separate guide for each bank.")
    if slug == "serbia-remote-work-digital-nomads-2026":
        return ("## Виза цифрового кочевника: что говорит закон",
                f"Что именно сказано в Законе об иностранцах, какие основания для ВНЖ используют удалённые работники и как подавать на единое разрешение: [виза цифрового кочевника в Сербии, пошагово]({P('ru', RS, DN_SLUG)})."), \
               ("## The digital nomad visa: what the law says",
                f"What the Law on Foreigners actually says, which residence grounds remote workers use and how to apply for the single permit: [Serbia digital nomad visa, step by step]({P('en', RS, DN_SLUG)}).")
    if slug == "serbia-single-permit-work-employment-foreigners-2026":
        return ("## Для удалённых работников",
                f"Как это единое разрешение получают фрилансеры и сотрудники иностранных компаний: [виза цифрового кочевника в Сербии]({P('ru', RS, DN_SLUG)})."), \
               ("## For remote workers",
                f"How freelancers and employees of foreign companies obtain this single permit: [Serbia digital nomad visa]({P('en', RS, DN_SLUG)}).")
    return None

def apply(arts):
    for a in arts:
        r = add(a["slug"])
        if not r: continue
        for l, (h, p) in zip(("ru", "en"), r):
            b = a[l]["body"]
            if not any(h == x for x in b): b.extend([h, p])
