"""Batch 2 guides (Dec 2026): Brazil moving/pros-cons/Rio New Year/Carnival, Kenya safari, Morocco route."""
from . import b2_brazil, b2_africa
import img_retrofit
ARTICLES = b2_brazil.ARTICLES + b2_africa.ARTICLES
IMG = {**b2_brazil.IMG, **b2_africa.IMG}
ALT = dict(img_retrofit.NEW_ALT)
