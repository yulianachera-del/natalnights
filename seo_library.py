"""Сторінки «Бібліотеки» сайту (16.12.2026): головна бібліотеки, 12 знаків, 10 планет, 12 домів.

Тексти — `texts_library.py`. Тут лише розмітка й те, що рахується з правил, а не пишеться:
гідність планети в знаку (`interpret.dignity`), тип дому, радість планети, природний знак і управитель дому.
Поєднання (планета в знаку / домі, дім у знаку) показуються лише ті, що вже написані; посилання — лише на них.

Викликає `seo_site.build` (модуль сайту передається параметром: під час `python seo_site.py` він зветься __main__).
"""

import datetime as dt
import json
import re
import os
from functools import lru_cache
from pathlib import Path

import texts_library as L
import texts_library_houses as LH
import texts_library_house_signs as HSG
import texts_library_points as LP

# ---- Мови (20.12.2026, англійська версія, етап 2): модулі текстів мови, що збирається ----
# Англійські — texts_library*_en: сторінка будується лише там, де текст уже написано (рішення користувачки
# «Ховати EN, де нема»). Назви тек в адресах (znaky / signs…) — з модуля текстів; українські — як і раніше.
import texts_library_en
import texts_library_houses_en
import texts_library_house_signs_en
import texts_library_points_en
import texts_library_symbols as SY          # «Символізм в астрології» (25.12.2026)
import texts_library_symbols_en
LANG_MODULES = {"uk": (L, LH, HSG, LP, SY),
                "en": (texts_library_en, texts_library_houses_en, texts_library_house_signs_en, texts_library_points_en,
                       texts_library_symbols_en)}
# Іспанська (26.12.2026, етап 2 іспанської версії): так само — сторінка лише там, де текст уже написано.
import texts_library_es
import texts_library_houses_es
import texts_library_house_signs_es
import texts_library_points_es
import texts_library_symbols_es
LANG_MODULES["es"] = (texts_library_es, texts_library_houses_es, texts_library_house_signs_es,
                      texts_library_points_es, texts_library_symbols_es)
import texts_library_fr                                             # французькою — етап 2 (01.01.2027)
import texts_library_houses_fr
import texts_library_house_signs_fr
import texts_library_points_fr
import texts_library_symbols_fr
LANG_MODULES["fr"] = (texts_library_fr, texts_library_houses_fr, texts_library_house_signs_fr,
                      texts_library_points_fr, texts_library_symbols_fr)
LANG = "uk"


def use_lang(lang):
    global L, LH, HSG, LP, SY, LANG
    L, LH, HSG, LP, SY = LANG_MODULES[lang]
    LANG = lang


def is_en():
    return LANG == "en"


def foreign():
    """Збирається не українська (en, es…): назви й граматика — з модуля мови L, а не з українських таблиць."""
    return LANG != "uk"


def colon(mark=":"):
    """Двокрапка (чи «;») після підпису: французькою — з нерозривним пробілом перед нею («Maître : Vénus»)."""
    return f"\u00a0{mark}" if LANG == "fr" else mark


def folder(name, uk):
    """Тека в адресі: у модулі мови — своя (SIGN_SLUG = "signs"), інакше українська."""
    return getattr(L, name, uk)


def nth(n):
    """«1st» для англійських підписів; українські шаблони {nth} не мають."""
    return getattr(L, "ORDINAL", {}).get(n, str(n))

SIGNS = ["Ari", "Tau", "Gem", "Can", "Leo", "Vir", "Lib", "Sco", "Sag", "Cap", "Aqu", "Pis"]
ELEMENT = {"Ari": "fire", "Leo": "fire", "Sag": "fire", "Tau": "earth", "Vir": "earth", "Cap": "earth",
           "Gem": "air", "Lib": "air", "Aqu": "air", "Can": "water", "Sco": "water", "Pis": "water"}
ANGULAR, SUCCEDENT = (1, 4, 7, 10), (2, 5, 8, 11)
CLASSIC = ["Sun", "Moon", "Mercury", "Venus", "Mars", "Jupiter", "Saturn"]


# ---------- роки повільних планет у знаках ----------
# Рахує бібліотека: SignIngressFactory (Kerykeion, Swiss Ephemeris). Її дані — 1850–2150; за цей час Уран, Нептун і
# Плутон проходять кожен знак. Перебування, що впирається в край діапазону, відкидаємо (справжні межі невідомі).
SLOW = ["Uranus", "Neptune", "Pluto"]
SPAN_RANGE = ("1850-01-02", "2149-12-30")
MERGE_DAYS = 1000          # повернення в сусідній знак через ретроградність коротші — це те саме перебування


def compute_spans(planet):
    """[(знак, перший вхід, остаточний вихід)] — дати ISO, з даних бібліотеки."""
    from kerykeion.sign_ingresses.factory import SignIngressFactory
    stays = SignIngressFactory.sign_periods_from_iso_range(*SPAN_RANGE, planets=[planet]).periods
    spans = []                                   # [знак, початок, кінець, обрізано]
    for p in stays:
        clipped = p.start_clipped or p.end_clipped
        same = [x for x in spans if x[0] == p.sign]
        if same and (dt.date.fromisoformat(p.start[:10]) - dt.date.fromisoformat(same[-1][2][:10])).days < MERGE_DAYS:
            same[-1][2] = p.end
            same[-1][3] = same[-1][3] or clipped
        else:
            spans.append([p.sign, p.start, p.end, clipped])
    return [(sign, a[:10], b[:10]) for sign, a, b, clipped in spans if not clipped]


def _cache_file():
    base = os.environ.get("LOCALAPPDATA") or str(Path.home())
    return Path(base) / "NatalChart" / "slow_sign_spans.json"


@lru_cache(maxsize=1)
def slow_spans():
    """{планета: [(знак, вхід, вихід)]}. Від дати не залежить, тому зберігається на диску (≈7 с рахунку)."""
    import kerykeion
    key = f"{getattr(kerykeion, '__version__', '?')}|{SPAN_RANGE}|{MERGE_DAYS}"
    f = _cache_file()
    try:
        data = json.loads(f.read_text(encoding="utf-8"))
        if data.get("key") == key:
            return {p: [tuple(x) for x in v] for p, v in data["spans"].items()}
    except (OSError, ValueError, KeyError, AttributeError):
        pass
    spans = {p: compute_spans(p) for p in SLOW}
    try:
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(json.dumps({"key": key, "spans": spans}, ensure_ascii=False), encoding="utf-8")
    except OSError:
        pass
    return spans


def nearest_span(planet, sign, today=None):
    """(вид, вхід, вихід): «now» — триває, інакше найближче за часом — «next» або «last»; None — немає даних."""
    today = today or dt.date.today()
    best = None
    for s, a, b in slow_spans().get(planet, []):
        if s != sign:
            continue
        a_d, b_d = dt.date.fromisoformat(a), dt.date.fromisoformat(b)
        if a_d <= today <= b_d:
            return ("now", a, b)
        kind, gap = ("next", (a_d - today).days) if a_d > today else ("last", (today - b_d).days)
        if best is None or gap < best[0]:
            best = (gap, kind, a, b)
    return best and best[1:]


def years_line(planet, sign, today=None):
    found = nearest_span(planet, sign, today) if planet in SLOW else None
    if not found:
        return ""
    kind, a, b = found
    tpl = {"now": L.YEARS_NOW, "next": L.YEARS_NEXT, "last": L.YEARS_LAST}[kind]
    return tpl.format(a=a[:4], b=b[:4])


# ---------- адреси й назви ----------
def sign_slug(key):
    return f"{L.SLUG}/{folder('SIGN_SLUG', 'znaky')}/{L.SIGNS[key]['slug']}"


def planet_slug(key):
    return f"{L.SLUG}/{folder('PLANET_SLUG', 'planety')}/{L.PLANETS[key]['slug']}"


def house_slug(n):
    return f"{L.SLUG}/{folder('HOUSE_DIR', 'domy')}/" + L.HOUSE_SLUG.format(n=n)


def ph_slug(key, n):
    """Стаття «планета в домі» (18.12.2026): biblioteka/planety/venera/dim-7."""
    return planet_slug(key) + "/" + L.HOUSE_SLUG.format(n=n)


def ph_name(key, n):
    return LH.PH_H1.format(planet=planet_name(key), prep=LH.prep(planet_name(key), n), n=n, nth=nth(n))


def ph_slugs():
    return [ph_slug(k, n) for k in L.PLANET_ORDER for n in L.HOUSES if n in LH.PH.get(k, {})]


def ph_desc(key, n):
    """Опис для пошуковика: назва положення + суть; хвіст — лише якщо вміщається в 170 знаків."""
    essence = LH.PH[key][n][0]
    first = essence.split(". ")[0].rstrip(".") + "."
    text = LH.PH_DESC.format(planet=planet_name(key), prep=LH.prep(planet_name(key), n), n=n, nth=nth(n), essence_short=first)
    if len(text) > 170:
        text = text[:text.index(first) + len(first)]
    if len(text) > 170:
        text = LH.PH_DESC.format(planet=planet_name(key), prep=LH.prep(planet_name(key), n), n=n, nth=nth(n), essence_short="")
    return text


def hs_slug(n, sign):
    """Стаття «дім у знаку» (18.12.2026): biblioteka/domy/dim-8/bliznyuky."""
    return house_slug(n) + "/" + L.SIGNS[sign]["slug"]


def hs_name(n, sign):
    return HSG.HS_H1.format(n=n, nth=nth(n), loc=sign_loc(sign))


def hs_slugs():
    return [hs_slug(n, s) for n in L.HOUSES for s in SIGNS if s in HSG.HS.get(n, {})]


def hs_desc(n, sign):
    """Опис для пошуковика: назва + перше речення суті; без хвоста, якщо задовго."""
    first = re.split(r"(?<=[.!?]) |(?<=[.!?][”»\"]) ", HSG.HS[n][sign][0])[0]   # кінець речення — і перед лапкою (англ. «.”»)
    text = HSG.HS_DESC.format(n=n, nth=nth(n), loc=sign_loc(sign), essence_short=first)
    if len(text.replace("'", "&#x27;")) > 170:                 # в HTML апостроф стає «&#x27;»
        text = text[:text.index(first) + len(first)]
    if len(text.replace("'", "&#x27;")) > 170:                 # і саме речення задовге — без нього (21.12.2026)
        text = HSG.HS_DESC.format(n=n, nth=nth(n), loc=sign_loc(sign), essence_short="").replace("  ", " ")
    return text


def point_slug(key):
    """Статті про точки карти (19.12.2026): вузли, Асцендент, Десцендент, MC, Хірон, Ліліт."""
    return f"{L.SLUG}/{getattr(LP, 'DIR', 'tochky')}/{LP.POINTS[key]['slug']}"


def point_name(key):
    return LP.POINTS[key]["name"]


def point_desc(key):
    first = LP.POINTS[key]["lead"].split(". ")[0].rstrip(".") + "."
    text = first + " " + LP.DESC_TAIL
    if len(text.replace("'", "&#x27;")) > 170:                 # в HTML апостроф стає «&#x27;»
        text = first
    return text


def planet_name(key):
    if foreign():
        return L.PLANET_NAME[key]
    from natal_core import PLANET_UK
    return PLANET_UK[key]


def sign_name(key):
    if foreign():
        return L.SIGN_NAME[key]
    import glyphs
    return glyphs.SIGN_FORMS[key][0]


def sign_loc(key):
    """«в Овні» / «in Aries»."""
    if foreign():
        return L.SIGN_LOC[key]
    from interpret import SIGN_LOC
    return SIGN_LOC[key]


def sign_gen(key):
    """Знак у прикладі аспекту: «10° Овна» / «10° Aries»."""
    if foreign():
        return getattr(L, "SIGN_GEN", L.SIGN_NAME)[key]                  # французькою — «10° du Bélier»
    import glyphs
    return glyphs.SIGN_FORMS[key][2]


def house_name(n):
    return L.HOUSE_NAME.format(n=n, nth=nth(n))


# ---------- аспекти (18.12.2026) ----------
# Значки: основні — glyphs.ASPECT; напівсекстиль ⚺ і квінконс ⚻ — символи Юнікоду; квінтиль — «Q», як у Kerykeion.
ASPECT_GLYPH = {"conjunction": "☌", "sextile": "⚹", "square": "□", "trine": "△", "opposition": "☍",
                "semi-sextile": "⚺", "quintile": "Q", "quincunx": "⚻"}


def aspect_slug(key):
    return f"{L.SLUG}/{folder('ASPECT_DIR', 'aspekty')}/{L.ASPECTS[key]['slug']}"


def aspect_name(key):
    if foreign():
        return cap(L.ASPECT_NAME[key])
    from natal_core import ASPECTS_UK
    return cap(ASPECTS_UK[key])


def aspect_mark(key):
    import glyphs
    mark = ASPECT_GLYPH[key]
    return mark if mark.isascii() else glyphs.g(mark)


def aspect_angle(key):
    """Кут аспекту — з констант бібліотеки (ASPECT_DEGREE_*), а не з тексту."""
    import kerykeion.settings.config_constants as kc
    return getattr(kc, "ASPECT_DEGREE_" + key.upper().replace("-", "_"))


def num(x):
    return f"{x:g}".replace(".", getattr(L, "DECIMAL", ","))


def angle_text(key):
    return f"{num(aspect_angle(key))}°"


def circle_part(key):
    from fractions import Fraction
    a = aspect_angle(key)
    if a == 0:
        return L.CIRCLE_ZERO
    f = Fraction(int(a), 360)
    return L.CIRCLE_PART.format(part=f"{f.numerator}/{f.denominator}")


def sign_relation(key):
    """Які знаки поєднує аспект — перебір усіх 12 пар знаків на цій відстані (стихії й хрести з texts_library)."""
    a = aspect_angle(key)
    if a % 30:
        return L.ASPECT_REL["none"].format(signs=L.SIGNS_COUNT[int(a // 30)], deg=num(a % 30))
    k = int(a // 30)
    pairs = [(SIGNS[i], SIGNS[(i + k) % 12]) for i in range(12)]
    el = [(ELEMENT[x], ELEMENT[y]) for x, y in pairs]
    cross = [(L.SIGNS[x]["cross"], L.SIGNS[y]["cross"]) for x, y in pairs]
    friends = ({"fire", "air"}, {"earth", "water"})
    same_el = all(x == y for x, y in el)
    same_cross = all(x == y for x, y in cross)
    friendly = all({x, y} in friends for x, y in el)
    apart = all(x != y for x, y in el) and all(x != y for x, y in cross)
    couples = ", ".join(L.ASPECT_PAIRS.format(a=L.ELEMENTS[x], b=L.ELEMENTS[y])
                        for x, y in (("fire", "air"), ("earth", "water")))
    if k == 0:
        return L.ASPECT_REL["same"]
    if same_el:
        return L.ASPECT_REL["element"]
    if same_cross and k == 6 and friendly:
        return L.ASPECT_REL["opposite"].format(pairs=couples)
    if same_cross:
        return L.ASPECT_REL["cross"]
    if friendly:
        return L.ASPECT_REL["friendly"].format(pairs=couples)
    if apart:
        return L.ASPECT_REL["next" if k == 1 else "far"]
    raise ValueError(key)


EXAMPLE_FROM = 10      # приклад: від 10° Овна


def aspect_example(key):
    """«10° Овна — 10° Лева»: друга точка — на кут аспекту далі; для з'єднання прикладу немає."""
    a = aspect_angle(key)
    if a == 0:
        return None
    lon = EXAMPLE_FROM + a
    return L.ASPECT_EXAMPLE_TEXT.format(deg_a=EXAMPLE_FROM, sign_a=sign_gen("Ari"),
                                        deg_b=num(lon % 30), sign_b=sign_gen(SIGNS[int(lon // 30)]))


def aspect_orb(key):
    """Орбіс, з яким цей сайт показує аспект: основні — стандарт бібліотеки для карти й транзитів,
    квінтиль і напівсекстиль — natal_core.MINOR_ORB, квінконс — лише в йоді (chart_base.QUINCUNX_ORB)."""
    import natal_core as nc
    if key in nc.MINOR:
        return L.ORB_MINOR.format(orb=num(nc.MINOR_ORB))
    if key == "quincunx":
        import chart_base
        return L.ORB_YOD.format(orb=num(chart_base.QUINCUNX_ORB))
    from kerykeion.settings.config_constants import DEFAULT_ACTIVE_ASPECTS, PREDICTIVE_ACTIVE_ASPECTS
    natal = next(x["orb"] for x in DEFAULT_ACTIVE_ASPECTS if x["name"] == key)
    transit = next(x["orb"] for x in PREDICTIVE_ACTIVE_ASPECTS if x["name"] == key)
    return L.ORB_MAJOR.format(natal=num(natal), transit=num(transit))


# ---------- ретроградні планети в карті (18.12.2026) ----------
RETRO_RANGE = (1900, 2100)      # роки, за які рахується частота й частка ретроградності


def compute_retro_stats(first=RETRO_RANGE[0], last=RETRO_RANGE[1]):
    """{планета: {every, min, max, share}} з точних розворотів бібліотеки (retro._stations): середній проміжок між
    розворотами назад (днів), найкоротша й найдовша ретроградність (днів), частка часу в ретроградному русі (%).
    Рахуються лише повні цикли від розвороту назад до розвороту вперед усередині діапазону."""
    import retro
    stations = retro._stations(dt.date(first, 1, 1), dt.date(last, 1, 1))
    span = (dt.date(last, 1, 1) - dt.date(first, 1, 1)).days
    out = {}
    for p in L.RETRO_ORDER:
        seq = [(m, kind) for m, planet, kind, _ in stations if planet == p]
        durs = [(b - a).total_seconds() / 86400 for (a, ka), (b, kb) in zip(seq, seq[1:]) if ka == "SR" and kb == "SD"]
        srs = [m for m, kind in seq if kind == "SR"]
        every = (srs[-1] - srs[0]).total_seconds() / 86400 / (len(srs) - 1)
        out[p] = {"every": round(every), "min": round(min(durs)), "max": round(max(durs)),
                  "share": round(sum(durs) / span * 100, 1)}
    return out


def _retro_cache_file():
    base = os.environ.get("LOCALAPPDATA") or str(Path.home())
    return Path(base) / "NatalChart" / "retro_stats.json"


@lru_cache(maxsize=1)
def retro_stats():
    """Те саме, що compute_retro_stats(), але з диска: від дати не залежить (≈20 с рахунку)."""
    import kerykeion
    key = f"{getattr(kerykeion, '__version__', '?')}|{RETRO_RANGE}|{L.RETRO_ORDER}"
    f = _retro_cache_file()
    try:
        data = json.loads(f.read_text(encoding="utf-8"))
        if data.get("key") == key:
            return data["stats"]
    except (OSError, ValueError, KeyError, AttributeError):
        pass
    stats = compute_retro_stats()
    try:
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(json.dumps({"key": key, "stats": stats}, ensure_ascii=False), encoding="utf-8")
    except OSError:
        pass
    return stats


def retro_every(st):
    days = st["every"]
    if days < 365:
        return L.RETRO_EVERY_DAYS.format(days=days)
    if days < 420:
        return L.RETRO_EVERY_YEAR.format(days=days)
    return L.RETRO_EVERY_YEARS.format(years=num(round(days / 365.2422, 1)))


def retro_long(st):
    return L.RETRO_LONG_TEXT.format(a=st["min"], b=st["max"])


def retro_share(st):
    return L.RETRO_SHARE_TEXT.format(p=num(round(st["share"])))


def retro_index_slug():
    return f"{L.SLUG}/{L.RETRO_SLUG}"


def retro_slug(key):
    return f"{L.SLUG}/{L.RETRO_SLUG}/{L.RETRO_PLANETS[key]['slug']}"


def retro_adj(key):
    import texts_retro
    return L.RETRO_ADJ["f" if key in texts_retro.RETRO_ADJ else "m"]


def retro_name(key):
    """«Ретроградний Меркурій» / «Retrograde Mercury» / «Mercurio retrógrado» (порядок — RETRO_NAME мови)."""
    return getattr(L, "RETRO_NAME", "{adj} {name}").format(adj=retro_adj(key), name=planet_name(key))


def symbolism_slug():
    """Стаття «Символізм в астрології» (25.12.2026): biblioteka/symvolizm, en/library/symbolism."""
    return f"{L.SLUG}/{SY.DIR}"


def menu_groups():
    """[(група, [(slug, підпис), …]), …] — список «Бібліотека» в шапці сайту й застосунку."""
    groups = [(SY.GROUP, [(symbolism_slug(), SY.NAME)]),
              (L.GROUP_SIGNS, [(sign_slug(k), sign_name(k)) for k in SIGNS]),
              (L.GROUP_PLANETS, [(planet_slug(k), planet_name(k)) for k in L.PLANET_ORDER]),
              (LP.GROUP, [(point_slug(k), LP.POINTS[k].get("menu", point_name(k))) for k in LP.ORDER]),
              (L.GROUP_HOUSES, [(house_slug(n), house_name(n)) for n in L.HOUSES]),
              (L.GROUP_ASPECTS, [(aspect_slug(k), aspect_name(k)) for k in L.ASPECT_ORDER]),
              (L.GROUP_RETRO, ([(retro_index_slug(), L.RETRO_MENU_ALL)] if L.RETRO_ORDER else [])
               + [(retro_slug(k), planet_name(k)) for k in L.RETRO_ORDER])]
    return [(t, items) for t, items in groups if items]     # англійською — лише вже перекладене


# Плитки списку «Бібліотека» (правка користувачки 16.12.2026): значок і фон — стихія знака, планета, номер дому
TILE_COLORS = {"fire": "#e07a4f", "earth": "#c49a3c", "air": "#9a84e0", "water": "#3fa0cf"}


def tiles():
    """{slug: (значок, вид)} — вид: fire / earth / air / water / planet / house."""
    import glyphs
    out = {sign_slug(k): (glyphs.g(glyphs.SIGN[k]), ELEMENT[k]) for k in SIGNS}
    out.update({planet_slug(k): (glyphs.g(glyphs.PLANET[k]), "planet") for k in L.PLANET_ORDER})
    out.update({house_slug(n): (str(n), "house") for n in L.HOUSES})
    out.update({aspect_slug(k): (aspect_mark(k), "aspect") for k in L.ASPECT_ORDER})
    out.update({point_slug(k): (LP.POINTS[k]["mark"] if LP.POINTS[k]["mark"].isascii()
                                else glyphs.g(LP.POINTS[k]["mark"]), "point") for k in LP.ORDER})
    out[retro_index_slug()] = ("℞", "retro")
    out[symbolism_slug()] = (SY.MARK, "general")
    out.update({retro_slug(k): (glyphs.g(glyphs.PLANET[k]) + "℞", "retro") for k in L.RETRO_ORDER})
    return out


def tile_html(slug, label, esc):
    mark, kind = tiles()[slug]
    text = " lib-mark-text" if mark.isascii() and not mark.isdigit() else ""     # AC, MC, DC — літерами
    return f'<span class="lib-mark{text}" aria-hidden="true">{esc(mark)}</span><span class="lib-name">{esc(label)}</span>', kind


def all_slugs():
    return [L.SLUG] + [s for _, items in menu_groups() for s, _ in items]


# ---------- правила (не тексти) ----------
def dignity(planet, sign):
    import interpret
    if planet not in CLASSIC:
        return None, False
    return interpret.dignity(planet.lower(), sign), True


def house_kind(n):
    return "angular" if n in ANGULAR else "succedent" if n in SUCCEDENT else "cadent"


def rulers_of(sign):
    out = [L.RULERS[sign]]
    if sign in L.RULERS_TRAD:
        out.append(L.RULERS_TRAD[sign])
    return out


def cap(text):
    return text[:1].upper() + text[1:]


def house_position(planet, n):
    parts = [L.HOUSE_KIND[house_kind(n)]]
    if L.JOY.get(planet) == n:
        parts.append(L.JOY_LINE)
    natural = SIGNS[n - 1]
    if planet in rulers_of(natural):
        parts.append(L.NATURAL_LINE.format(sign=sign_name(natural)))
    text = f'{colon(";")} '.join(parts)
    return text[0].upper() + text[1:] + "."


def sign_position(planet, sign):
    d, classic = dignity(planet, sign)
    if not classic or d is None:          # нейтральну позицію не пишемо: інакше той самий рядок у 8 знаках з 12
        return None
    text = L.DIGNITY_NAME[d]
    return text[0].upper() + text[1:] + "."


# ---------- розмітка ----------
def page_keys():
    """{ключ сторінки: адреса} у мові, що зараз, — лише сторінки, які будуються. Ключ однаковий для обох мов,
    тож перемикач мов знаходить ту саму сторінку іншою мовою (counterpart)."""
    out = {("index",): L.SLUG, ("symbolism",): symbolism_slug()}
    out.update({("sign", k): sign_slug(k) for k in SIGNS})
    out.update({("planet", k): planet_slug(k) for k in L.PLANET_ORDER})
    out.update({("house", n): house_slug(n) for n in L.HOUSES})
    out.update({("ph", k, n): ph_slug(k, n) for k in L.PLANET_ORDER for n in L.HOUSES if n in LH.PH.get(k, {})})
    out.update({("hs", n, s): hs_slug(n, s) for n in L.HOUSES for s in SIGNS if s in HSG.HS.get(n, {})})
    out.update({("point", k): point_slug(k) for k in LP.ORDER})
    out.update({("aspect", k): aspect_slug(k) for k in L.ASPECT_ORDER})
    if L.RETRO_ORDER:
        out[("retro",)] = retro_index_slug()
    out.update({("retro", k): retro_slug(k) for k in L.RETRO_ORDER})
    return out


def counterpart(slug, lang):
    """Адреса тієї самої сторінки бібліотеки мовою lang; None — її там ще немає (не перекладено)."""
    key = {v: k for k, v in page_keys().items()}.get(slug)
    if key is None:
        return None
    cur = LANG
    use_lang(lang)
    try:
        return page_keys().get(key)
    finally:
        use_lang(cur)


def build_all(S):
    esc, url, glyph = S.esc, S.url, S.glyph

    def page(slug, *args, **kw):
        S.page(slug, *args, pid=("lib", slug), **kw)
    in_house_tpl = getattr(L, "IN_HOUSE_LINE", "у {n}-му домі")          # «у 5-му домі» / «in the 5th house»
    house_link = getattr(L, "HOUSE_LOC_LINK", "{n}-му домі")    # «Марс у <5-му домі>» / «Mars in the <5th house>»
    parents = [(L.SLUG, L.NAV_BACK)]

    def gl(key):
        return f'<span class="glyph" aria-hidden="true">{glyph(key)}</span>'

    def pos_row(label, text):
        return f'<p class="lib-row"><b>{esc(label)}{colon()}</b> {esc(text)}</p>' if text else ""

    def entry(anchor, title, position, how, plus, minus, years=""):
        return (f'<section class="lib-entry" id="{anchor}"><h3>{title}</h3>'
                f'{pos_row(L.POSITION, position)}{pos_row(L.YEARS, years)}<p>{esc(how)}</p>'
                f'{pos_row(L.STRONG, plus)}{pos_row(L.WEAK, minus)}</section>')

    def chips(items):
        return '<p class="chips lib-chips">' + "".join(
            f'<a href="{h}">{t}</a>' for h, t in items) + "</p>"

    def tabs(label, nav, entries, between=""):
        """Положення одне за раз (18.12.2026): кнопки-вкладки й тексти. Без скрипту видно все, як раніше; скрипт
        (zirnyk.js, initLibTabs) лишає видимим одне положення, а кнопки перемикають його."""
        return (f'<div class="lib-tabs" data-lib-tabs aria-label="{esc(label)}">{nav}{between}'
                + "".join(entries) + "</div>")

    def pager(order, i, label):
        prev_s, prev_n = order[i - 1]
        next_s, next_n = order[(i + 1) % len(order)]
        return (f'<nav class="lib-pager" aria-label="{esc(label)}">'
                f'<a class="prev" href="{url(prev_s)}"><small>{esc(L.PREV)}</small>{esc(prev_n)}</a>'
                f'<a class="up" href="{url(L.SLUG)}">{esc(L.NAV_BACK)}</a>'
                f'<a class="next" href="{url(next_s)}"><small>{esc(L.NEXT)}</small>{esc(next_n)}</a></nav>')

    def house_entry(anchor, n, s, title):
        """Дім n у знаку s: текст, особливість, управитель (сторінка дому й сторінка знака)."""
        e = L.HOUSE_IN_SIGN[n][s]
        rl = " ".join(L.HOUSE_RULER_LINE.format(planet=planet_name(p)) if j == 0 else
                      cap(L.RULER_TRAD.format(planet=planet_name(p))) + "."
                      for j, p in enumerate(rulers_of(s)))
        return (f'<section class="lib-entry" id="{anchor}"><h3>{title}</h3><p>{esc(e["text"])}</p>'
                f'{pos_row(L.FEATURE, e["feature"])}<p class="lib-row muted">{esc(rl)}</p>{hs_more(n, s)}</section>')

    def hs_more(n, s):
        if s not in HSG.HS.get(n, {}):
            return ""
        label = HSG.HS_MORE.format(n=n, nth=nth(n), loc=S.sign_loc(s))
        return f'<p class="lib-more"><a href="{url(hs_slug(n, s))}">{esc(label)} →</a></p>'

    def ph_more(k, n):
        if n not in LH.PH.get(k, {}):
            return ""
        label = LH.PH_MORE.format(planet=planet_name(k), prep=LH.prep(planet_name(k), n), n=n, nth=nth(n))
        return f'<p class="lib-more"><a href="{url(ph_slug(k, n))}">{esc(label)} →</a></p>'

    back = f'<p class="lib-back"><a href="{url(L.SLUG)}">← {esc(L.NAV_BACK)}</a></p>'
    note = f'<p class="note-box lib-note">{esc(L.CHART_NOTE)}</p>{S.cta_html()}'

    # --- головна бібліотеки ---
    def card(slug, head, text):
        return f'<a class="card lib-card" href="{url(slug)}"><b>{head}</b><span>{esc(text)}</span></a>'
    signs = "".join(card(sign_slug(k), f'{gl(k)} {esc(sign_name(k))}', L.SIGNS[k]["dates"]) for k in SIGNS)
    planets = "".join(card(planet_slug(k), f'{gl(k)} {esc(planet_name(k))}', L.PLANETS[k]["influence"].split(",")[0])
                      for k in L.PLANET_ORDER)
    houses = "".join(card(house_slug(n), esc(house_name(n)), L.HOUSES[n]["nick"]) for n in L.HOUSES)

    def pgl(key):
        m = LP.POINTS[key]["mark"]
        return f'<span class="glyph" aria-hidden="true">{esc(m if m.isascii() else __import__('glyphs').g(m))}</span>'
    points = "".join(card(point_slug(k), f'{pgl(k)} {esc(point_name(k))}', LP.POINTS[k]["nick"]) for k in LP.ORDER)

    def agl(key):
        return f'<span class="glyph" aria-hidden="true">{esc(aspect_mark(key))}</span>'
    aspects = "".join(card(aspect_slug(k), f'{agl(k)} {esc(aspect_name(k))}',
                           f'{angle_text(k)} · {L.ASPECTS[k]["nick"]}') for k in L.ASPECT_ORDER)
    retros = card(retro_index_slug(), f'<span class="glyph" aria-hidden="true">℞</span> {esc(L.RETRO_MENU_ALL)}',
                  L.RETRO_LEAD.split(".")[0]) + "".join(
        card(retro_slug(k), f'{gl(k)} {esc(retro_name(k))}', L.RETRO_PLANETS[k]["nick"]) for k in L.RETRO_ORDER)
    general = card(symbolism_slug(), f'<span class="glyph" aria-hidden="true">{esc(SY.MARK)}</span> {esc(SY.NAME)}', SY.NICK)
    body = (f'<p class="lead">{esc(L.LEAD)}</p>'
            f'<section id="{SY.ANCHOR}"><h2>{esc(SY.GROUP)}</h2><p>{esc(SY.GROUP_LEAD)}</p>'
            f'<div class="cards lib-cards">{general}</div></section>'
            f'<section id="{L.ANCHOR_SIGNS}"><h2>{esc(L.GROUP_SIGNS)}</h2><p>{esc(L.GROUP_SIGNS_LEAD)}</p>'
            f'<div class="cards lib-cards">{signs}</div></section>'
            f'<section id="{L.ANCHOR_PLANETS}"><h2>{esc(L.GROUP_PLANETS)}</h2><p>{esc(L.GROUP_PLANETS_LEAD)}</p>'
            f'<div class="cards lib-cards">{planets}</div></section>'
            + (f'<section id="{LP.ANCHOR}"><h2>{esc(LP.GROUP)}</h2><p>{esc(LP.GROUP_LEAD)}</p>'
               f'<div class="cards lib-cards">{points}</div></section>' if points else "") +
            f'<section id="{L.ANCHOR_HOUSES}"><h2>{esc(L.GROUP_HOUSES)}</h2><p>{esc(L.GROUP_HOUSES_LEAD)}</p>'
            f'<div class="cards lib-cards">{houses}</div></section>'
            f'<section id="{L.ANCHOR_ASPECTS}"><h2>{esc(L.GROUP_ASPECTS)}</h2><p>{esc(L.GROUP_ASPECTS_LEAD)}</p>'
            f'<div class="cards lib-cards">{aspects}</div></section>'
            f'<section id="{L.ANCHOR_RETRO}"><h2>{esc(L.GROUP_RETRO)}</h2><p>{esc(L.GROUP_RETRO_LEAD)}</p>'
            f'<div class="cards lib-cards">{retros}</div></section>{S.cta_html()}')
    page(L.SLUG, L.TITLE, L.DESCRIPTION, L.H1, body, crumb=L.MENU_TITLE)

    # --- знаки ---
    order = [(sign_slug(k), sign_name(k)) for k in SIGNS]
    import interpret
    for i, k in enumerate(SIGNS):
        s = L.SIGNS[k]
        name = sign_name(k)
        rul = L.RULERS[k]
        ruler = f'<a href="{url(planet_slug(rul))}">{esc(planet_name(rul))}</a>'
        if k in L.RULERS_TRAD:
            t = L.RULERS_TRAD[k]
            ruler += " (" + esc(L.RULER_TRAD.format(planet="")).rstrip() + f' <a href="{url(planet_slug(t))}">{esc(planet_name(t))}</a>)'
        opp = interpret.opposite(k)
        facts = (f'<dl class="lib-facts">'
                 f'<div><dt>{esc(L.DATES)}</dt><dd>{esc(s["dates"])}</dd></div>'
                 f'<div><dt>{esc(L.ELEMENT)}</dt><dd>{esc(L.ELEMENTS[s["element"]])}</dd></div>'
                 f'<div><dt>{esc(L.CROSS)}</dt><dd>{esc(L.CROSSES[s["cross"]])}</dd></div>'
                 f'<div><dt>{esc(L.RULER)}</dt><dd>{ruler}</dd></div>'
                 f'<div><dt>{esc(L.OPPOSITE)}</dt><dd><a href="{url(sign_slug(opp))}">{gl(opp)} '
                 f'{esc(sign_name(opp))}</a></dd></div></dl>'
                 f'<p class="small lib-facts-note">{esc(L.DATES)}{colon()} {esc(L.DATES_NOTE)}{colon(";")} '
                 f'<a href="{url(S.T.CALCS["Sun"]["slug"])}">{esc(L.DATES_LINK)}</a>.</p>')
        myth = "".join(f"<li>{esc(m)}</li>" for m in s["myth"])
        loc = S.sign_loc(k)
        # 18.12.2026: тексти планет і домів у знаку — тут же, одне положення за раз (кнопки перемикають);
        # назва в заголовку пункту веде на сторінку планети чи дому
        pls = [p for p in L.PLANET_ORDER if k in L.PLANET_IN_SIGN.get(p, {})]
        hss = [n for n in L.HOUSES if k in L.HOUSE_IN_SIGN.get(n, {})]
        soon_p = "" if len(pls) == len(L.PLANETS) else f'<p class="muted">{esc(L.SOON.format(what=getattr(L, "SOON_PLANETS", "інші планети")))}</p>'
        soon_h = "" if len(hss) == len(L.HOUSES) else f'<p class="muted">{esc(L.SOON.format(what=getattr(L, "SOON_HOUSES", "інші доми")))}</p>'
        pl_title, hs_title = L.PLANETS_IN_SIGN.format(loc=loc), L.HOUSES_IN_SIGN.format(loc=loc)
        pl_part = tabs(pl_title, chips([(f"#planet-{p}", f"{gl(p)} {esc(planet_name(p))}") for p in pls]), [
            entry(f"planet-{p}", f'{gl(p)} <a href="{url(planet_slug(p))}">{esc(planet_name(p))}</a> {esc(loc)}',
                  sign_position(p, k), L.PLANET_IN_SIGN[p][k]["how"], L.PLANET_IN_SIGN[p][k]["plus"],
                  L.PLANET_IN_SIGN[p][k]["minus"], years_line(p, k)) for p in pls]) if pls else ""
        hs_part = tabs(hs_title, chips([(f"#house-{n}", esc(str(n))) for n in hss]), [
            house_entry(f"house-{n}", n, k, f'<a href="{url(house_slug(n))}">{esc(house_name(n))}</a> {esc(loc)}')
            for n in hss]) if hss else ""
        body = (f'{back}<p class="lib-hero">{gl(k)}<span><b>{esc(L.ESSENCE)}{colon()}</b> {esc(s["keywords"])}</span></p>'
                f'<p class="lead">{esc(s["essence"])}</p><h2>{esc(L.SIGN_FACTS)}</h2>{facts}'
                f'<h2>{esc(L.MYTH_TITLE)}</h2><ul class="lib-list">{myth}</ul>'
                + (f'<h2 id="planets">{esc(pl_title)}</h2>{pl_part}{soon_p}' if pls else "")
                + (f'<h2 id="houses">{esc(hs_title)}</h2><p class="muted">{esc(L.HOUSE_RULER_NOTE)}</p>{hs_part}{soon_h}'
                   if hss else "") +
                f'{note}{pager(order, i, L.GROUP_SIGNS)}')
        fill = {"name": name, "dates": s["dates"], "keywords": s["keywords"]}
        page(sign_slug(k), L.SIGN_TITLE.format(**fill), L.SIGN_DESC.format(**fill), L.SIGN_H1.format(**fill), body,
             crumb=name, parents=parents)

    # --- планети ---
    order = [(planet_slug(k), planet_name(k)) for k in L.PLANET_ORDER]
    for i, k in enumerate(L.PLANET_ORDER):
        p = L.PLANETS[k]
        name = planet_name(k)
        ruled = [s for s in SIGNS if k in rulers_of(s)]
        ruled_html = ", ".join(f'<a href="{url(sign_slug(s))}">{gl(s)} {esc(sign_name(s))}</a>'
                               + (f" <small>({esc(getattr(L, 'TRADITIONALLY', 'традиційно'))})</small>" if L.RULERS[s] != k else "") for s in ruled)
        dign = ""

        def dign_href(s, written=L.PLANET_IN_SIGN.get(k, {})):     # опис на цій сторінці — якщо вже написаний
            return f"#sign-{s}" if s in written else url(sign_slug(s))
        if k in CLASSIC:
            rows = []
            for d in ("обитель", "екзальтація", "вигнання", "падіння"):
                where = [s for s in SIGNS if dignity(k, s)[0] == d]
                rows.append(f'<li><b>{esc(getattr(L, "DIGNITY_LABEL", {}).get(d, d.capitalize()))}{colon()}</b> '
                            + ", ".join(f'<a href="{dign_href(s)}">{esc(sign_name(s))}</a>' for s in where) + "</li>")
            dign = f'<h2>{esc(L.PLANET_DIGNITY)}</h2><ul class="lib-list">{"".join(rows)}</ul>'
        facts = "".join(f"<li>{esc(m)}</li>" for m in p["facts"])
        retro_row = (f'<p class="lib-row"><b>{esc(L.RETRO_MORE)}{colon()}</b> <a href="{url(retro_slug(k))}">'
                     f'{esc(L.RETRO_PLANET_LINK.format(adj=retro_adj(k), name=name))}</a></p>'
                     if k in L.RETRO_PLANETS else "")
        in_sign = L.PLANET_IN_SIGN.get(k, {})
        in_house = L.PLANET_IN_HOUSE.get(k, {})
        sign_part = ""
        if in_sign:
            nav = chips([(f"#sign-{s}", f"{gl(s)} {esc(sign_name(s))}") for s in SIGNS if s in in_sign])
            years_note = f'<p class="muted lib-years-note">{esc(L.YEARS_NOTE)}</p>' if k in SLOW else ""
            title = L.PLANET_SIGNS.format(planet=name)
            sign_part = f'<h2 id="signs">{esc(title)}</h2>' + tabs(title, nav, [
                entry(f"sign-{s}", f'{gl(s)} {esc(name)} {esc(S.sign_loc(s))}', sign_position(k, s),
                      e["how"], e["plus"], e["minus"], years_line(k, s))
                for s, e in ((s, in_sign[s]) for s in SIGNS if s in in_sign)], between=years_note)
        else:
            sign_part = (f'<h2 id="signs">{esc(L.PLANET_SIGNS.format(planet=name))}</h2>'
                         f'<p class="muted">{esc(L.SOON.format(what=getattr(L, "SOON_IN_SIGNS", "{name} у знаках").format(name=name)))}</p>')
            if foreign():        # цією мовою ще не перекладено — розділу немає (не «скоро буде»)
                sign_part = ""
        if in_house:
            nav = chips([(f"#house-{n}", esc(str(n))) for n in L.HOUSES if n in in_house])
            title = L.PLANET_HOUSES.format(planet=name)
            house_part = f'<h2 id="houses">{esc(title)}</h2>' + tabs(title, nav, [
                entry(f"house-{n}", f'{esc(name)} {LH.prep(name, n)} <a href="{url(house_slug(n))}">{esc(house_link.format(n=n, nth=nth(n)))}</a>',
                      house_position(k, n), e["how"], e["plus"], e["minus"]).replace(
                    "</section>", ph_more(k, n) + "</section>")
                for n, e in ((n, in_house[n]) for n in L.HOUSES if n in in_house)])
        else:
            house_part = (f'<h2 id="houses">{esc(L.PLANET_HOUSES.format(planet=name))}</h2>'
                          f'<p class="muted">{esc(L.SOON.format(what=getattr(L, "SOON_IN_HOUSES", "{name} в домах").format(name=name)))}</p>')
            if foreign():        # цією мовою ще не перекладено — розділу немає (не «скоро буде»)
                house_part = ""
        body = (f'{back}<p class="lib-hero">{gl(k)}<span><b>{esc(L.PLANET_INFLUENCE)}{colon()}</b> {esc(p["influence"])}</span></p>'
                f'<p class="lead">{esc(p["about"])}</p>'
                f'<p class="lib-row"><b>{esc(L.PLANET_RULES)}{colon()}</b> {ruled_html}</p>{retro_row}{dign}'
                f'<h2>{esc(L.PLANET_FACTS)}</h2><ul class="lib-list">{facts}</ul>'
                f'{sign_part}{house_part}{note}{pager(order, i, L.GROUP_PLANETS)}')
        fill = {"name": getattr(L, "PLANET_TITLE_NAME", {}).get(k, name), "influence": p["influence"]}   # «El Sol» (es)
        page(planet_slug(k), L.PLANET_TITLE.format(**fill), L.PLANET_DESC.format(**fill), L.PLANET_H1.format(**fill),
             body, crumb=name, parents=parents)

    # --- доми ---
    order = [(house_slug(n), house_name(n)) for n in L.HOUSES]
    for i, n in enumerate(L.HOUSES):
        h = L.HOUSES[n]
        name = house_name(n)
        natural = SIGNS[n - 1]
        nat_rulers = ", ".join(f'<a href="{url(planet_slug(p))}">{gl(p)} {esc(planet_name(p))}</a>'
                               for p in rulers_of(natural))
        kind = L.HOUSE_KIND[house_kind(n)]
        in_sign = L.HOUSE_IN_SIGN.get(n, {})
        planets_here = [(url(ph_slug(p, n)) if n in LH.PH.get(p, {}) else f'{url(planet_slug(p))}#house-{n}',
                         f'{gl(p)} {esc(planet_name(p))}')
                        for p in L.PLANET_ORDER if n in L.PLANET_IN_HOUSE.get(p, {}) or n in LH.PH.get(p, {})]
        if in_sign:
            nav = chips([(f"#sign-{s}", f"{gl(s)} {esc(sign_name(s))}") for s in SIGNS if s in in_sign])
            parts = []
            for s in SIGNS:
                if s not in in_sign:
                    continue
                parts.append(house_entry(f"sign-{s}", n, s, f'{gl(s)} {esc(name)} {esc(S.sign_loc(s))}'))
            title = L.HOUSE_SIGNS.format(house=name)
            sign_part = (f'<h2 id="signs">{esc(title)}</h2>'
                         f'<p class="muted">{esc(L.HOUSE_RULER_NOTE)}</p>' + tabs(title, nav, parts))
        else:
            sign_part = (f'<h2 id="signs">{esc(L.HOUSE_SIGNS.format(house=name))}</h2>'
                         f'<p class="muted">{esc(L.SOON.format(what=getattr(L, "SOON_IN_SIGNS", "{name} у знаках").format(name=name)))}</p>')
            if foreign():        # цією мовою ще не перекладено — розділу немає (не «скоро буде»)
                sign_part = ""
        history = (f'<h2 id="history">{esc(HSG.HISTORY_TITLE)}</h2><p>{esc(HSG.HOUSE_HISTORY[n])}</p>'
                   f'<p>{esc(HSG.HISTORY_NOTE)}</p><p class="small muted">{esc(HSG.HISTORY_SOURCE)}</p>'
                   if n in HSG.HOUSE_HISTORY else "")
        planets_part = (f'<h2>{esc(L.GROUP_PLANETS)} {esc(in_house_tpl.format(n=n, nth=nth(n)))}</h2>{chips(planets_here)}'
                        if planets_here else "")
        body = (f'{back}<p class="lib-hero"><span class="glyph num">{n}</span><span><b>{esc(L.HOUSE_SPHERES)}{colon()}</b> '
                f'{esc(h["spheres"])}</span></p><p class="lead">{esc(h["text"])}</p>'
                f'<p class="lib-row"><b>{esc(L.HOUSE_TYPE)}{colon()}</b> {esc(kind)}.</p>'
                f'<p class="lib-row"><b>{esc(L.HOUSE_NATURAL)}{colon()}</b> <a href="{url(sign_slug(natural))}">{gl(natural)} '
                f'{esc(sign_name(natural))}</a> · {nat_rulers}</p>'
                f'{sign_part}{history}{planets_part}{note}{pager(order, i, L.GROUP_HOUSES)}')   # планети — унизу, перед note (19.12.2026)
        fill = {"name": name, "nth": nth(n), "nick": h["nick"], "spheres": h["spheres"]}
        page(house_slug(n), L.HOUSE_TITLE.format(**fill), L.HOUSE_DESC.format(**fill), L.HOUSE_H1.format(**fill),
             body, crumb=name, parents=parents)

    # --- планета в домі (18.12.2026): окрема стаття на кожне положення ---
    for k in L.PLANET_ORDER:
        name = planet_name(k)
        p_parents = parents + [(planet_slug(k), name)]
        houses_k = [n for n in L.HOUSES if n in LH.PH.get(k, {})]
        order = [(ph_slug(k, n), ph_name(k, n)) for n in houses_k]
        for i, n in enumerate(houses_k):
            essence, life, mature, helps = LH.PH[k][n]
            fill = {"planet": name, "prep": LH.prep(name, n), "n": n, "nth": nth(n)}
            slow = f'<p class="muted">{esc(LH.SLOW_NOTE.format(planet=name))}</p>' if k in SLOW else ""
            others = [(url(ph_slug(p, n)), f'{gl(p)} {esc(planet_name(p))}')
                      for p in L.PLANET_ORDER if p != k and n in LH.PH.get(p, {})]
            other_houses = [(url(ph_slug(k, m)), esc(str(m))) for m in houses_k if m != n]
            links = (f'<p class="lib-row"><b>{esc(LH.PH_ABOUT_PLANET)}{colon()}</b> '
                     f'<a href="{url(planet_slug(k))}">{gl(k)} {esc(name)}</a></p>'
                     f'<p class="lib-row"><b>{esc(LH.PH_ABOUT_HOUSE)}{colon()}</b> '
                     f'<a href="{url(house_slug(n))}">{esc(house_name(n))}</a> — {esc(L.HOUSES[n]["spheres"])}</p>')
            body = (f'<p class="lib-back"><a href="{url(planet_slug(k))}#house-{n}">← {esc(name)}</a></p>'
                    f'<p class="lib-hero">{gl(k)}<span class="glyph num">{n}</span>'
                    f'<span><b>{esc(L.POSITION)}{colon()}</b> {esc(house_position(k, n))}</span></p>'
                    f'<p class="lead">{esc(essence)}</p>{slow}'
                    f'<h2>{esc(LH.PH_LIFE)}</h2><ul class="lib-list">{"".join(f"<li>{esc(t)}</li>" for t in life)}</ul>'
                    f'<h2>{esc(LH.PH_MATURE)}</h2><p>{esc(mature)}</p>'
                    f'<h2>{esc(LH.PH_HELP)}</h2><ul class="lib-list">{"".join(f"<li>{esc(t)}</li>" for t in helps)}</ul>'
                    f'{links}'
                    f'<h2>{esc(LH.PH_OTHER_HOUSES.format(**fill))}</h2>{chips(other_houses)}'
                    f'<h2>{esc(LH.PH_OTHER_PLANETS.format(**fill))}</h2>{chips(others)}'
                    f'{note}{pager(order, i, LH.PH_PAGER.format(**fill))}')
            page(ph_slug(k, n), LH.PH_TITLE.format(**fill), ph_desc(k, n), LH.PH_H1.format(**fill), body,
                 crumb=LH.PH_H1.format(**fill), parents=p_parents)

    # --- дім у знаку (18.12.2026): окрема стаття на кожне поєднання ---
    for n in L.HOUSES:
        hname = house_name(n)
        h_parents = parents + [(house_slug(n), hname)]
        signs_n = [s for s in SIGNS if s in HSG.HS.get(n, {})]
        order = [(hs_slug(n, s), hs_name(n, s)) for s in signs_n]
        for i, s in enumerate(signs_n):
            essence, life, helps = HSG.HS[n][s]
            loc = S.sign_loc(s)
            sname = sign_name(s)
            fill = {"n": n, "nth": nth(n), "loc": loc, "sign": sname}
            rul = rulers_of(s)
            ruler_html = f'<a href="{url(planet_slug(rul[0]))}">{gl(rul[0])} {esc(planet_name(rul[0]))}</a>' + "".join(
                f' ({esc(HSG.HS_RULER_TRAD)} <a href="{url(planet_slug(p))}">{esc(planet_name(p))}</a>)'
                for p in rul[1:])
            myth = HSG.MYTH.get((n, s))
            myth_part = f'<h2>{esc(HSG.HS_TRADITION)}</h2><p>{esc(myth)}</p>' if myth else ""
            other_signs = [(url(hs_slug(n, t)), f'{gl(t)} {esc(sign_name(t))}') for t in signs_n if t != s]
            other_houses = [(url(hs_slug(m, s)), esc(str(m))) for m in L.HOUSES
                            if m != n and s in HSG.HS.get(m, {})]
            links = (f'<p class="lib-row"><b>{esc(HSG.HS_ABOUT_HOUSE)}{colon()}</b> '
                     f'<a href="{url(house_slug(n))}">{esc(hname)}</a> — {esc(L.HOUSES[n]["spheres"])}</p>'
                     f'<p class="lib-row"><b>{esc(HSG.HS_ABOUT_SIGN)}{colon()}</b> '
                     f'<a href="{url(sign_slug(s))}">{gl(s)} {esc(sname)}</a></p>')
            body = (f'<p class="lib-back"><a href="{url(house_slug(n))}#sign-{s}">← {esc(hname)}</a></p>'
                    f'<p class="lib-hero"><span class="glyph num">{n}</span>{gl(s)}'
                    f'<span><b>{esc(HSG.HS_RULER)}{colon()}</b> {ruler_html}</span></p>'
                    f'<p class="lead">{esc(essence)}</p>'
                    f'<h2>{esc(HSG.HS_LIFE)}</h2><ul class="lib-list">{"".join(f"<li>{esc(t)}</li>" for t in life)}</ul>'
                    f'{myth_part}'
                    f'<h2>{esc(HSG.HS_HELP)}</h2><ul class="lib-list">{"".join(f"<li>{esc(t)}</li>" for t in helps)}</ul>'
                    f'{links}'
                    f'<h2>{esc(HSG.HS_OTHER_SIGNS.format(**fill))}</h2>{chips(other_signs)}'
                    f'<h2>{esc(HSG.HS_OTHER_HOUSES.format(**fill))}</h2>{chips(other_houses)}'
                    f'{note}{pager(order, i, HSG.HS_PAGER.format(**fill))}')
            page(hs_slug(n, s), HSG.HS_TITLE.format(**fill), hs_desc(n, s), HSG.HS_H1.format(**fill), body,
                 crumb=HSG.HS_H1.format(**fill), parents=h_parents)

    # --- аспекти (18.12.2026) ---
    order = [(aspect_slug(k), aspect_name(k)) for k in L.ASPECT_ORDER]
    for i, k in enumerate(L.ASPECT_ORDER):
        a = L.ASPECTS[k]
        name = aspect_name(k)
        rows = [(L.ASPECT_KIND, L.ASPECT_KINDS[a["kind"]]), (L.ASPECT_ANGLE, angle_text(k)),
                (L.ASPECT_CIRCLE, circle_part(k)), (L.ASPECT_SIGNS, sign_relation(k)),
                (L.ASPECT_EXAMPLE, aspect_example(k)), (L.ASPECT_ORB, aspect_orb(k))]
        facts = ('<dl class="lib-facts asp">' + "".join(
            f'<div><dt>{esc(t)}</dt><dd>{esc(v)}</dd></div>' for t, v in rows if v) + "</dl>"
            f'<p class="small lib-facts-note">{esc(L.ASPECT_SIGNS_NOTE)} {esc(L.ASPECT_ORB_NOTE)}</p>')
        more = "".join(f"<li>{esc(m)}</li>" for m in a["facts"])
        body = (f'{back}<p class="lib-hero"><span class="glyph" aria-hidden="true">{esc(aspect_mark(k))}</span>'
                f'<span><b>{esc(L.ESSENCE)}{colon()}</b> {esc(a["keywords"])}</span></p>'
                f'<p class="lead">{esc(a["essence"])}</p><h2>{esc(L.ASPECT_FACTS)}</h2>{facts}'
                f'<h2>{esc(L.ASPECT_HOW)}</h2><p>{esc(a["how"])}</p>'
                f'{pos_row(L.STRONG, a["plus"])}{pos_row(L.WEAK, a["minus"])}'
                f'<h2>{esc(L.PLANET_FACTS)}</h2><ul class="lib-list">{more}</ul>'
                f'{note}{pager(order, i, L.GROUP_ASPECTS)}')
        fill = {"name": name, "angle": angle_text(k), "nick": a["nick"]}
        page(aspect_slug(k), L.ASPECT_TITLE.format(**fill), L.ASPECT_DESC.format(**fill), L.ASPECT_H1.format(**fill),
             body, crumb=name, parents=parents)

    # --- ретроградні планети в карті (18.12.2026) ---
    stats = retro_stats()
    retro_parents = parents + [(retro_index_slug(), L.RETRO_BACK)]
    rows = "".join(f'<tr><th scope="row"><a href="{url(retro_slug(k))}">{gl(k)} {esc(planet_name(k))}</a></th>'
                   f'<td data-label="{esc(L.RETRO_COL_EVERY)}">{esc(retro_every(stats[k]))}</td>'
                   f'<td data-label="{esc(L.RETRO_COL_LONG)}">{esc(retro_long(stats[k]))}</td>'
                   f'<td data-label="{esc(L.RETRO_COL_SHARE)}">{esc(retro_share(stats[k]))}</td></tr>'
                   for k in L.RETRO_ORDER)
    table = (f'<div class="table-wrap"><table class="lib-table"><thead><tr><th>{esc(L.RETRO_COL_PLANET)}</th>'
             f'<th>{esc(L.RETRO_COL_EVERY)}</th><th>{esc(L.RETRO_COL_LONG)}</th><th>{esc(L.RETRO_COL_SHARE)}</th>'
             f'</tr></thead><tbody>{rows}</tbody></table></div>'
             f'<p class="small lib-facts-note">{esc(L.RETRO_TABLE_NOTE.format(a=RETRO_RANGE[0], b=RETRO_RANGE[1]))}</p>')
    cal = S.T.RETRO_ALL["slug"].format(year=S.T.calendar_year(dt.date.today()))
    cal_link = f'<a href="{url(cal)}">{esc(L.RETRO_CALENDAR_LINK)}</a>'
    cal_line = f'<p>{esc(L.RETRO_CALENDAR).replace(esc("{link}"), cal_link)}</p>'
    sections = "".join(f"<h2>{esc(h)}</h2><p>{esc(t)}</p>" for h, t in L.RETRO_SECTIONS)
    history = "".join(f"<li>{esc(m)}</li>" for m in L.RETRO_HISTORY)
    articles = "".join(card(retro_slug(k), f'{gl(k)} {esc(retro_name(k))}', L.RETRO_PLANETS[k]["nick"])
                       for k in L.RETRO_ORDER)
    body = (f'{back}<p class="lead">{esc(L.RETRO_LEAD)}</p>{sections}'
            f'<h2>{esc(L.RETRO_TABLE_TITLE)}</h2>{table}{cal_line}'
            f'<h2>{esc(L.RETRO_HISTORY_TITLE)}</h2><ul class="lib-list">{history}</ul>'
            f'<h2 id="planety">{esc(L.RETRO_ARTICLES)}</h2><div class="cards lib-cards">{articles}</div>{note}')
    page(retro_index_slug(), L.RETRO_TITLE, L.RETRO_DESC, L.RETRO_H1, body, crumb=L.RETRO_BACK, parents=parents)

    retro_back = f'<p class="lib-back"><a href="{url(retro_index_slug())}">← {esc(L.RETRO_BACK)}</a></p>'
    order = [(retro_slug(k), retro_name(k)) for k in L.RETRO_ORDER]
    for i, k in enumerate(L.RETRO_ORDER):
        r, st, name = L.RETRO_PLANETS[k], stats[k], planet_name(k)
        rows = [(L.RETRO_COL_EVERY, retro_every(st)), (L.RETRO_COL_LONG, retro_long(st)),
                (L.RETRO_COL_SHARE, retro_share(st))]
        facts = ('<dl class="lib-facts asp">' + "".join(
            f'<div><dt>{esc(t)}</dt><dd>{esc(v)}</dd></div>' for t, v in rows) + "</dl>"
            f'<p class="small lib-facts-note">{esc(L.RETRO_TABLE_NOTE.format(a=RETRO_RANGE[0], b=RETRO_RANGE[1]))}</p>')
        more = "".join(f"<li>{esc(m)}</li>" for m in r["facts"])
        about = (f'<p class="lib-row"><b>{esc(L.RETRO_ABOUT_PLANET)}{colon()}</b> '
                 f'<a href="{url(planet_slug(k))}">{gl(k)} {esc(name)}</a></p>')
        body = (f'{retro_back}<p class="lib-hero">{gl(k)}<span><b>{esc(L.ESSENCE)}{colon()}</b> {esc(r["keywords"])}</span></p>'
                f'<p class="lead">{esc(r["essence"])}</p>{about}<h2>{esc(L.RETRO_FACTS)}</h2>{facts}'
                f'<h2>{esc(L.RETRO_HOW)}</h2><p>{esc(r["how"])}</p>'
                f'{pos_row(L.STRONG, r["plus"])}{pos_row(L.WEAK, r["minus"])}'
                f'<h2>{esc(L.PLANET_FACTS)}</h2><ul class="lib-list">{more}</ul>'
                f'{note}{pager(order, i, L.GROUP_RETRO)}')
        fill = {"adj": retro_adj(k), "name": name, "nick": r["nick"]}
        page(retro_slug(k), L.RETRO_PLANET_TITLE.format(**fill), L.RETRO_PLANET_DESC.format(**fill),
             L.RETRO_PLANET_H1.format(**fill), body, crumb=name, parents=retro_parents)

    # --- точки карти (19.12.2026) ---
    import re

    def inline(text):
        """**жирне** і [текст](slug) — посилання на сторінку сайту; «zatemnennya» — затемнення поточного року."""
        out = esc(text)
        out = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", out)

        def link(m):
            target = m.group(2)
            if target == "zatemnennya":
                target = S.T.ECLIPSES["slug"].format(year=S.T.calendar_year(dt.date.today()))
            return f'<a href="{url(target)}">{m.group(1)}</a>'
        return re.sub(r"\[(.+?)\]\(([a-z0-9/-]+)\)", link, out)    # «/» — англійські адреси en/… (20.12.2026)

    order = [(point_slug(k), point_name(k)) for k in LP.ORDER]
    for i, k in enumerate(LP.ORDER):
        p = LP.POINTS[k]
        parts = []
        for head, blocks in p["sections"]:
            html = "".join("<ul class=\"lib-list\">" + "".join(f"<li>{esc(x)}</li>" for x in b) + "</ul>"
                           if isinstance(b, list) else f"<p>{esc(b)}</p>" for b in blocks)
            parts.append(f"<h2>{esc(head)}</h2>{html}")
        chart = '<ul class="lib-list">' + "".join(f"<li>{inline(x)}</li>" for x in p["chart"]) + "</ul>"
        others = chips([(url(point_slug(o)), f'{pgl(o)} {esc(point_name(o))}') for o in LP.ORDER if o != k])
        body = (f'{back}<p class="lib-hero">{pgl(k)}<span><b>{esc(LP.KEYWORDS)}{colon()}</b> {esc(p["keywords"])}</span></p>'
                f'<p class="lead">{esc(p["lead"])}</p>{"".join(parts)}'
                f'<h2>{esc(LP.CHART)}</h2>{chart}'
                f'<p class="small muted">{esc(LP.SOURCES_NOTE)}</p>'
                f'<h2>{esc(LP.OTHER)}</h2>{others}{note}{pager(order, i, LP.GROUP)}')
        page(point_slug(k), LP.TITLE.format(name=point_name(k)), point_desc(k), point_name(k), body,
             crumb=point_name(k), parents=parents)

    # --- «Символізм в астрології» (25.12.2026): зміст угорі, розділи з якорями, джерела ---
    targets = {"library": L.SLUG, "retro": retro_index_slug()}
    targets.update({f"sign:{k}": sign_slug(k) for k in SIGNS})
    targets.update({f"planet:{k}": planet_slug(k) for k in L.PLANET_ORDER})
    targets.update({f"point:{k}": point_slug(k) for k in LP.ORDER})
    targets.update({f"aspect:{k}": aspect_slug(k) for k in L.ASPECT_ORDER})

    def sy_inline(text):
        out = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", esc(text))
        out = re.sub(r"\[(.+?)\]\(([a-zA-Z_:-]+)\)", lambda m: f'<a href="{url(targets[m.group(2)])}">{m.group(1)}</a>', out)
        # значки — шрифтом символів і текстом, не кольоровими емодзі (як .glyph деінде на сайті)
        return re.sub("([\u2648-\u2653\u2609\u263d\u263f\u2640\u2642-\u2647\u26b7\u26b8\u260a\u211e])\ufe0e?",
                      lambda m: f'<span class="glyph">{m.group(1)}\ufe0e</span>', out)

    toc = (f'<nav class="lib-toc" aria-label="{esc(SY.TOC)}"><p class="lib-toc-title">{esc(SY.TOC)}</p><ol>'
           + "".join(f'<li><a href="#{a}">{esc(h)}</a></li>' for a, h, _ in SY.SECTIONS) + '</ol></nav>')
    parts = []
    for a, h, blocks in SY.SECTIONS:
        html = "".join('<ul class="lib-list">' + "".join(f"<li>{sy_inline(x)}</li>" for x in b) + "</ul>"
                       if isinstance(b, list) else f"<p>{sy_inline(b)}</p>" for b in blocks)
        parts.append(f'<section class="lib-sec" id="{a}"><h2>{esc(h)}</h2>{html}</section>')
    body = (f'{back}<p class="lib-hero"><span class="glyph" aria-hidden="true">{esc(SY.MARK)}</span>'
            f'<span>{esc(SY.NICK[0].upper() + SY.NICK[1:])}</span></p>'
            f'<p class="lead">{sy_inline(SY.LEAD)}</p>{toc}{"".join(parts)}{note}')     # джерела не показуємо (25.12.2026)
    page(symbolism_slug(), SY.TITLE, SY.DESC, SY.NAME, body, crumb=SY.NAME, parents=parents)


def point_slugs():
    return [point_slug(k) for k in LP.ORDER]
