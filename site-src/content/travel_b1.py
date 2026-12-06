"""Batch 1 travel guides (Dec 2026): aggregates the Egypt and Zanzibar/New Year modules for build.GUIDE_MODS."""
from . import b1_egypt, b1_zanzibar, b1_extra, visa_ext
ARTICLES = b1_egypt.ARTICLES + b1_zanzibar.ARTICLES
IMG = {**b1_egypt.IMG, **b1_zanzibar.IMG}
ALT = {**b1_egypt.ALT, **b1_zanzibar.ALT}
b1_extra.apply(ARTICLES + [visa_ext.EG_VISA, visa_ext.TZ_VISA])
