"""Batch 4 guides (Dec 2026): Latin America — Argentina, Uruguay, Paraguay, Belize."""
import importlib
import theme
_names = ["b4_ar_a", "b4_ar_b", "b4_ar_c", "b4_uy_a", "b4_uy_b", "b4_uy_c", "b4_py_a", "b4_py_b", "b4_py_c", "b4_bz_a", "b4_bz_b", "b4_bz_c"]
_mods = []
for _n in _names:
    try: _mods.append(importlib.import_module("content." + _n))
    except ModuleNotFoundError as _e:
        if _e.name != "content." + _n: raise
ARTICLES = [a for m in _mods for a in m.ARTICLES]
IMG = {a["slug"]: a.pop("_hero") for a in ARTICLES if "_hero" in a}
ALT = {
 "ar-obelisco": ("Обелиск на проспекте 9 de Julio в Буэнос-Айресе на закате", "The Obelisk on Avenida 9 de Julio in Buenos Aires at sunset"),
 "ar-caminito": ("Цветные дома на улице Каминито в районе Ла-Бока, Буэнос-Айрес", "Colourful houses on Caminito street in La Boca, Buenos Aires"),
 "ar-perito": ("Ледник Перито-Морено в национальном парке Лос-Гласьярес", "The Perito Moreno glacier in Los Glaciares National Park"),
 "ar-iguazu": ("«Глотка дьявола» на водопадах Игуасу", "The Devil's Throat at Iguazú Falls"),
 "ar-bariloche": ("Озеро Науэль-Уапи у Барилоче на закате", "Lake Nahuel Huapi near Bariloche at sunset"),
 "ar-mendoza": ("Виноградники у подножия Анд в Мендосе", "Vineyards below the Andes in Mendoza"),
 "ar-rosada": ("Каса-Росада, резиденция президента Аргентины", "The Casa Rosada, seat of Argentina's president"),
 "ar-subte": ("Вход на станцию метро «Катедраль» в центре Буэнос-Айреса", "Entrance to Catedral subte station in central Buenos Aires"),
}
COUNTRY_IMG = {"argentina": "ar-obelisco"}
for _m in _mods:
    ALT.update(getattr(_m, "ALT", {})); COUNTRY_IMG.update(getattr(_m, "COUNTRY_IMG", {}))

theme.ALT.update(ALT)
