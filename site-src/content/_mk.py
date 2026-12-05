"""Tiny helper to build article dicts for the Africa country sections."""
DATE = "2026-12-05"

def mk(slug, country, typ, sources, ru, en, date=DATE):
    def side(t):
        title, desc, kw, body, faq = t
        return dict(title=title, desc=desc, keywords=kw, body=body, faq=faq)
    return dict(slug=slug, country=country, type=typ, date=date, sources=sources, ru=side(ru), en=side(en))
