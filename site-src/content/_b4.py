"""Batch 4 helper (Dec 2026): Latin America country guides (Argentina, Uruguay, Paraguay, Belize)."""
from ._mk import mk
D = "2026-12-06"

def _insert(body, keys):
    """Put !img lines after the 2nd and 4th section headings' first paragraph."""
    out, h = [], 0
    pending = list(keys)
    for i, p in enumerate(body):
        out.append(p)
        if p.startswith("## "):
            h += 1
            continue
        if pending and h in (2, 4) and (i + 1 >= len(body) or body[i + 1].startswith("## ")) and not out[-1].startswith("!img"):
            out.append("!img:" + pending.pop(0))
    for k in pending:  # fallback
        out.insert(len(out) // 2, "!img:" + k)
    return out

def G(slug, country, sources, ru, en, related, hero, imgs):
    a = mk(slug, country, "guide", sources, ru, en, D)
    a["ru"]["body"] = _insert(a["ru"]["body"], imgs)
    a["en"]["body"] = _insert(a["en"]["body"], imgs)
    a["related"] = related
    a["_hero"] = hero
    return a
