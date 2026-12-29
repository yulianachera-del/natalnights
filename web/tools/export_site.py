"""Переносить у новий сайт те, що досі живе в Python-версії: тексти, оформлення, скрипт сторінок, міста, картинки.

Потрібен, поки поруч працюють обидві версії: правки роблять у старій, а сюди їх приносить цей скрипт. Після переїзду
джерелом стануть самі файли у web/, і скрипт разом із Python-файлами можна прибрати.

Запуск з кореня репозиторію:  python web/tools/export_site.py          — записати
                              python web/tools/export_site.py --check  — лише перевірити, чи нічого не розійшлося
                              python web/tools/export_site.py --og     — ще й перемалювати картинки прев'ю (потрібен Chromium)
"""
import importlib
import json
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
WEB = ROOT / "web"
sys.path.insert(0, str(ROOT))

# файл без розширення: (модуль Python, мова). Назва файлу — назва модуля без «texts_» і «_en».
MODULES = ["texts_seo", "texts_library", "texts_library_houses", "texts_library_house_signs", "texts_library_points",
           "texts_retro"]
UK_ONLY = ["texts_points"]
EN_ONLY = ["texts_signs_en"]
# тексти тлумачень: ключі точок у них — як у розрахунку карти (sun, mean_node), а не як у Kerykeion
READING_UK = ["texts_base", "texts_base_art", "texts_detail", "texts_figures", "texts_practice", "texts_core", "texts_big3",
              "texts_big3_pairs", "texts_aspects", "texts_houses", "texts_houses_art", "texts_houses_chart", "texts_minor",
              "texts_notime"]
READING_EN = ["texts_base_en", "texts_big3_en", "texts_big3_pairs_en", "texts_planets_en", "texts_balance_en", "texts_aspects_en",
              "texts_houses_en", "texts_minor_en", "texts_portrait_en", "texts_notime_en"]
# прогнози й сумісність: ключі точок — теж як у розрахунку карти
READING_UK += ["texts_forecasts", "texts_transits", "texts_transits_art", "texts_transits_scenes", "texts_transits_steps",
               "texts_transits_ties", "texts_solar", "texts_solar_art", "texts_solar_more", "texts_year", "texts_month",
               "texts_progressions", "texts_synastry", "texts_today"]
READING_EN += [f"{name}_en" for name in READING_UK[-14:] if name != "texts_transits_art"] + ["texts_links_en"]
# службові таблиці старих тестів — на сайт не потрапляють
SKIP = {"FRAGMENT_TABLES", "FRAGMENT_KEYS"}


# у Python-версії стихії, хрести й гідності — українські слова; у новому сайті вони не залежать від мови
WORD_KEYS = {"вогонь": "fire", "земля": "earth", "повітря": "air", "вода": "water",
             "кардинальний": "cardinal", "фіксований": "fixed", "мутабельний": "mutable",
             "обитель": "domicile", "екзальтація": "exaltation", "вигнання": "detriment", "падіння": "fall"}
POINT_KEYS = {name: name.lower() for name in (
    "Sun Moon Mercury Venus Mars Jupiter Saturn Uranus Neptune Pluto Chiron Mean_Lilith Ascendant Medium_Coeli "
    "Descendant Imum_Coeli").split()} | {"Mean_North_Lunar_Node": "mean_node", "mean_north_lunar_node": "mean_node"}


def plain(value, where, keys=WORD_KEYS):
    """Значення Python → те, що вміє JSON. Ключі-кортежі зливаються через «:», множини — у впорядкований список."""
    if value is None or isinstance(value, (int, float, bool)):
        return value
    if isinstance(value, str):
        for word, key in WORD_KEYS.items():
            value = value.replace("{" + word + "}", "{" + key + "}")
        return value
    if isinstance(value, (list, tuple)):
        return [plain(v, where, keys) for v in value]
    if isinstance(value, (set, frozenset)):
        return sorted(plain(v, where, keys) for v in value)
    if isinstance(value, dict):
        out = {}
        for k, v in value.items():
            key = ":".join(str(keys.get(x, x)) for x in (k if isinstance(k, tuple) else (k,)))
            assert key not in out, f"{where}: два однакові ключі {key}"
            out[key] = plain(v, where, keys)
        return out
    raise TypeError(f"{where}: {type(value).__name__} не переноситься")


def constants(module, keys=WORD_KEYS):
    import types
    out = {}
    for name, value in vars(module).items():
        if not name.isupper() or name.startswith("_") or name in SKIP or isinstance(value, (types.ModuleType,)):
            continue
        out[name] = plain(value, f"{module.__name__}.{name}", keys)
    return out


def names_uk():
    """Назви, які в програмі лежать не в текстах, а поруч із логікою."""
    import glyphs
    import interpret
    import natal_core as nc
    import places
    import sky_today
    import texts_transits
    return {"PLANET": dict(nc.PLANET_UK), "ASPECT": dict(nc.ASPECTS_UK), "SIGN_FORMS": glyphs.SIGN_FORMS,
            "SIGN_LOC": interpret.SIGN_LOC, "MONTHS_GEN": texts_transits.MONTHS_GEN, "PHASES": sky_today.PHASES,
            "PHASE_MOOD": sky_today.PHASE_MOOD, "MOON_MOOD": sky_today.MOON_MOOD, "COUNTRY": places.COUNTRY_UK}


def sky(lang):
    """Панель «Небо сьогодні»: англійською її тексти — у словнику інтерфейсу (texts_app_en.UI)."""
    import sky_panel
    import sky_today
    import texts_app_en
    import texts_transits_en
    data = {"PHASES": sky_today.PHASES, "PHASE_MOOD": sky_today.PHASE_MOOD, "MOON_MOOD": sky_today.MOON_MOOD,
            "THOUGHTS": sky_today.THOUGHTS, "WEEKDAYS": sky_panel.WEEKDAYS, "HOUSE_TOPIC": sky_today.HOUSE_TOPIC,
            "MOON_NOTE": sky_today.MOON_NOTE}
    if lang == "uk":
        return data | {"SKY_NOTE": sky_today.SKY_NOTE, "SKY_NOTE_LINK": sky_today.SKY_NOTE_LINK["text"]}
    ui = texts_app_en.UI
    en = {name: ui[v] if isinstance(v, str) else {k: ui[x] for k, x in v.items()} if isinstance(v, dict) else [ui[x] for x in v]
          for name, v in data.items()}
    return en | {"SKY_NOTE": texts_transits_en.SKY_NOTE, "SKY_NOTE_LINK": texts_transits_en.SKY_NOTE_LINK["text"]}


def emblems():
    """Малюнки-символи й те, до чого вони належать: image — образ у тлумаченні, symbol — опора портрета."""
    import chart_base as cb
    import emblems as E
    import texts_base as T
    image = {**{f"sign:{s}": E.SIGN_PICTURE_OVERRIDE.get(s, E.key_of(name)) for s, name in T.SIGN_SYMBOL.items()},
             **{f"angle:{k}": v for k, v in E.ANGLE_PICTURE.items()},
             **{f"planet:{k}": v for k, v in E.DOMINANT_PICTURE.items()},
             **{f"shape:{k}": E.key_of(v) for k, v in cb.SHAPE_SYMBOL.items()},
             **E.PATTERN_PICTURE,
             **{f"element:{k}": E.key_of(v) for k, v in cb.ELEMENT_SYMBOL.items()},
             **{f"no-element:{k}": v for k, v in E.ELEMENT_MISSING_PICTURE.items()},
             **{f"modality:{k}": v for k, v in E.MODALITY_PICTURE.items()},
             **{f"hemisphere:{k}": E.key_of(v) for k, v in cb.HEMISPHERE_SYMBOL.items()},
             **{f"phase:{n}": v for n, v in enumerate(E.LUNAR_PICTURE)},
             "unaspected": "острів", "retro": "глибока річка", "stellium-house": "осередок сил", "ruler": "кермо",
             **{f"{point}:{sign}": v for point, table in E.BIG3_PICTURE.items() for sign, v in table.items()}}
    symbol = symbols()
    assert all(E.key_of(v) for v in (*image.values(), *symbol.values()))
    return {"draw": E.DRAW, "image": point_ids(image), "symbol": point_ids(symbol)}


def point_ids(table):
    return {":".join(WORD_KEYS.get(x, POINT_KEYS.get(x, x)) for x in k.split(":")): v for k, v in table.items()}


def symbols():
    """Символи опор портрета: що в карті → назва. Однакових назв немає, тож опори можна групувати за ключем."""
    import chart_base as cb
    import texts_base as T
    symbol = {**{f"sign:{k}": v for k, v in T.SIGN_SYMBOL.items()},
              **{f"planet:{k}": v for k, v in T.PLANET_ARCHETYPE.items()},
              **{f"shape:{k}": v for k, v in cb.SHAPE_SYMBOL.items()},
              **{f"element:{k}": v for k, v in cb.ELEMENT_SYMBOL.items()},
              **{f"hemisphere:{k}": v for k, v in cb.HEMISPHERE_SYMBOL.items()},
              "stellium-house": "осередок сил", "ruler": "кермо", "cross": "чотири вітри", "tsquare": "натягнутий лук",
              "gtrine": "замкнене коло", "kite": "повітряний змій", "yod": "стрілка компаса", "reception": "двоє господарів",
              "tight": "камертон", "no-element": "порожня клітинка", "singleton": "єдиний голос", "unaspected": "острів"}
    assert len(set(symbol.values())) == len(symbol)
    return symbol


def portrait_words():
    """Слова портрета англійською: у Python-версії їх знаходять за українськими."""
    import en_portrait
    import texts_base as T
    import texts_portrait_en as P
    words = {name: {k: [P.KEYWORD[w] for w in v] for k, v in getattr(T, name).items()}
             for name in ("SIGN_KEYWORDS", "PLANET_KEYWORDS", "ELEMENT_KEYWORDS", "MODALITY_KEYWORDS")}
    return plain({**words, "SYMBOL": point_ids({k: en_portrait.symbol_name(v) for k, v in symbols().items()})}, "portrait")


def texts():
    jobs = [("uk", m, m) for m in MODULES + UK_ONLY + READING_UK]
    jobs += [("en", m, m + "_en") for m in MODULES] + [("en", m.removesuffix("_en"), m) for m in EN_ONLY + READING_EN]
    for lang, name, module in jobs:
        reading = module in READING_UK + READING_EN
        data = constants(importlib.import_module(module), WORD_KEYS | POINT_KEYS if reading else WORD_KEYS)
        if module == "texts_portrait_en":
            data = {k: v for k, v in data.items() if k not in ("KEYWORD", "POINT_LABEL")} | portrait_words()
        elif module == "texts_big3_en":         # сфери домів, як у таблиці домів англійської програми
            data["HOUSE_TOPIC"] = {str(n): text for n, text in importlib.import_module("texts_app_en").HOUSE_TOPIC_EN.items()}
        elif module == "texts_base":
            data["SYMBOL"] = point_ids({k: v[0].upper() + v[1:] for k, v in symbols().items()})
        yield f"{lang}/{name.removeprefix('texts_')}.json", data
    yield "uk/names.json", plain(names_uk(), "names")
    for lang in ("uk", "en"):
        yield f"{lang}/sky.json", plain(sky(lang), "sky")
    for lang, module in (("uk", "legal"), ("en", "legal_en")):
        yield f"{lang}/legal.json", plain(legal(importlib.import_module(module)), module)


def cities():
    """Міста для калькуляторів кутів: пояси, рядки «назви;країна;широта;довгота;№ пояса», назви країн."""
    import seo_site
    zones, rows, names = seo_site.cities_rows()
    return {"z": zones, "c": "\n".join(rows), "n": names}


def places():
    """База міст (GeoNames, від 15 тис. жителів), рядок — місто: назва|інші назви, країна, область, широта, довгота,
    населення, пояс через табуляцію.
    Пояс — за межами на карті (timezonefinder), як його визначає застосунок, а не той, що записано в базі."""
    import natal_core as nc
    rows = []
    for c in nc._cities():
        names = "|".join(dict.fromkeys([c["name"]] + c["alt"]))
        assert "\t" not in names, c["name"]
        rows.append("\t".join([names, c["cc"], c["admin1"] or "", str(c["lat"]), str(c["lng"]), str(c["pop"]),
                               nc.tz_for(c["lat"], c["lng"])]))
    return rows


# У Python-версії цих перекладів немає: англійською там показувався напівперекладений рядок.
TIME_NOTES_EN = {
    "до 1918 р. місто належало Австро-Угорщині і жило за середньоєвропейським часом":
        "until 1918 the town belonged to Austria-Hungary and kept Central European Time",
    "у 1918–1939 рр. місто належало Польщі і жило за варшавським часом (у 1918–1922 рр. дані приблизні)":
        "in 1918–1939 the town belonged to Poland and kept Warsaw time (data for 1918–1922 are approximate)",
    "у 1918–1939 рр. місто належало Польщі і жило за варшавським часом":
        "in 1918–1939 the town belonged to Poland and kept Warsaw time",
    "у роки німецької окупації діяв берлінський час (дати окупації взято за обласним центром)":
        "Berlin time was in force during the German occupation (occupation dates are those of the regional capital)",
    "до 1918 р. Закарпаття належало Угорщині і жило за середньоєвропейським часом":
        "until 1918 Transcarpathia belonged to Hungary and kept Central European Time",
    "у 1919–1939 рр. Закарпаття належало Чехословаччині і жило за празьким часом":
        "in 1919–1939 Transcarpathia belonged to Czechoslovakia and kept Prague time",
    "у 1939–1944 рр. Закарпаття було під владою Угорщини і жило за будапештським часом":
        "in 1939–1944 Transcarpathia was under Hungarian rule and kept Budapest time",
    "до приєднання до УРСР у червні 1945 р. на Закарпатті лишався середньоєвропейський час":
        "Transcarpathia stayed on Central European Time until it joined Soviet Ukraine in June 1945",
    "у 1918–1940 рр. Буковина належала Румунії і жила за бухарестським часом":
        "in 1918–1940 Bukovina belonged to Romania and kept Bucharest time",
    "у 1941–1944 рр. Буковина була під владою Румунії": "in 1941–1944 Bukovina was under Romanian rule",
    "до 1940 р. південь Бессарабії жив за тим самим часом, що й Кишинів (з 1918 р. румунським)":
        "until 1940 southern Bessarabia kept the same time as Chișinău (Romanian time from 1918)",
    "у 1941–1944 рр. південь Бессарабії був під владою Румунії":
        "in 1941–1944 southern Bessarabia was under Romanian rule",
    "у 1941–1944 рр. Одещина була під румунською окупацією (час бухарестський, дані приблизні)":
        "in 1941–1944 the Odesa region was under Romanian occupation (Bucharest time, data are approximate)",
    "у 1918–1940 рр. лівий берег Дністра належав радянській Україні, а не Румунії":
        "in 1918–1940 the left bank of the Dniester belonged to Soviet Ukraine, not to Romania",
    "до 1940 р. місто належало Фінляндії і жило за гельсінським часом":
        "until 1940 the town belonged to Finland and kept Helsinki time",
    "у 1941–1944 рр. місто знову було під владою Фінляндії": "in 1941–1944 the town was under Finnish rule again",
    "до 1923 р. Клайпеда (Мемель) належала Німеччині": "until 1923 Klaipėda (Memel) belonged to Germany",
    "у 1939–1945 рр. Клайпеда належала Німеччині": "in 1939–1945 Klaipėda belonged to Germany",
    "до 1945 р. місто належало Німеччині і жило за берлінським часом":
        "until 1945 the town belonged to Germany and kept Berlin time",
    "до 1945 р. місто належало Німеччині і жило за берлінським часом (Гданськ у 1920–1939 рр. був вільним містом)":
        "until 1945 the town belonged to Germany and kept Berlin time (Gdańsk was a free city in 1920–1939)",
    "до 1922 р. Верхня Сілезія належала Німеччині": "until 1922 Upper Silesia belonged to Germany",
    "до 1919 р. Великопольща належала Німеччині": "until 1919 Greater Poland belonged to Germany",
    "до 1920 р. Помор'я належало Німеччині": "until 1920 Pomerania belonged to Germany",
    "до 1918 р. Трансильванія належала Угорщині і жила за середньоєвропейським часом":
        "until 1918 Transylvania belonged to Hungary and kept Central European Time",
    "у 1940–1944 рр. Північна Трансильванія була під владою Угорщини":
        "in 1940–1944 Northern Transylvania was under Hungarian rule",
    "у 1871–1918 рр. Ельзас і Лотарингія належали Німеччині": "in 1871–1918 Alsace and Lorraine belonged to Germany",
    "до жовтня 1916 р. вся Ірландія жила за дублінським часом (на 25 хвилин позаду Гринвіча)":
        "until October 1916 all of Ireland kept Dublin time (25 minutes behind Greenwich)",
}


def countries():
    import natal_core as nc
    import places as P
    return {"en": dict(sorted({c["cc"]: c["country"] for c in nc._cities()}.items())), "uk": P.COUNTRY_UK}


def time_history():
    """Історичні правила часу (tz_history.py) з поясненнями двома мовами."""
    import tz_history as H
    return {
        "cityMeanTime": dict(sorted(H.CITY_MEAN_TIME)),
        "rules": [{"country": r.cc, "from": r.start.isoformat(), "to": r.end.isoformat(), "zone": r.zone,
                   "note": {"uk": r.note, "en": TIME_NOTES_EN[r.note]},
                   "regions": r.anchors, "cities": r.names, "except": r.exclude, "approximate": r.approximate}
                  for r in H.RULES],
        "oldStyleUntil": {cc: day.isoformat() for cc, day in H.OLD_STYLE_UNTIL.items()},
        "gregorianRegions": H.GREGORIAN_ANCHORS,
    }


def files():
    """Усі файли: шлях від web/ → вміст (bytes)."""
    import seo_site

    def as_json(data):
        return (json.dumps(data, ensure_ascii=False, indent=1) + "\n").encode()
    for name, data in texts():
        yield f"src/texts/{name}", as_json(data)
    yield "src/data/cities.json", as_json(cities())
    yield "src/data/places.json", as_json(places())
    yield "src/data/emblems.json", as_json(emblems())
    yield "src/data/countries.json", as_json(countries())
    yield "src/data/time-history.json", as_json(time_history())
    yield "src/styles/theme.css", seo_site.theme_css().encode()
    yield "src/styles/site.css", (ROOT / "seo_assets" / "site.css").read_bytes()
    yield "src/scripts/zirnyk.js", (ROOT / "seo_assets" / "zirnyk.js").read_bytes()
    for f in sorted((ROOT / "static" / "sky").iterdir()):
        if f.stem.split("-")[0] in ("sky", "stars") and f.stem.split("-")[-1] in ("light", "dark"):
            yield f"public/assets/sky/{f.name}", f.read_bytes()
    for f in sorted((ROOT / "static" / "fonts").iterdir()):
        if f.name.startswith("IBMPlex-") or f.suffix == ".txt":
            yield f"public/fonts/{f.name}", f.read_bytes()


def og_images():
    """Картинки прев'ю посилань малює og_image.py через Chromium."""
    import seo_site
    with tempfile.TemporaryDirectory() as folder:
        seo_site.OUT = Path(folder)
        seo_site.make_og()
        assert seo_site.OG, "Chromium не знайдено — картинок немає"
        for f in sorted((seo_site.OUT / "og").iterdir()):
            yield f"src/assets/og/{f.name}", f.read_bytes()


def legal(module):
    """Правові тексти збирають функції: беремо обидва варіанти — без реклами й з нею (ads.enabled)."""
    import ads
    was = ads.enabled
    out = {}
    try:
        for name, on in (("plain", False), ("ads", True)):
            ads.enabled = lambda on=on: on
            out[name] = {"privacy": module.privacy_md(), "terms": module.terms_md()}
    finally:
        ads.enabled = was
    for page in ("PRIVACY", "TERMS"):
        title = getattr(module, page + "_TITLE")
        out[page.lower()] = {"slug": getattr(module, page + "_SLUG"), "title": title,
                             "description": module.page_description(title)}
    return out


def main():
    check = "--check" in sys.argv
    stale = []
    for name, data in files():
        path = WEB / name
        if path.is_file() and path.read_bytes() == data:
            continue
        stale.append(name)
        if not check:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(data)
    if check and stale:
        sys.exit("Розійшлося з Python-версією: " + ", ".join(stale))
    if "--og" in sys.argv:
        for name, data in og_images():
            (WEB / name).parent.mkdir(parents=True, exist_ok=True)
            (WEB / name).write_bytes(data)
            stale.append(name)
    print(f"Оновлено файлів: {len(stale)}" if stale else "Усе збігається")


if __name__ == "__main__":
    main()
