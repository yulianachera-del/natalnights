"""Сторінки «Бібліотеки» сайту (16.12.2026): головна бібліотеки, 12 знаків, 10 планет, 12 домів.

Тексти — `texts_library.py`. Тут лише розмітка й те, що рахується з правил, а не пишеться:
гідність планети в знаку (`interpret.dignity`), тип дому, радість планети, природний знак і управитель дому.
Поєднання (планета в знаку / домі, дім у знаку) показуються лише ті, що вже написані; посилання — лише на них.

Викликає `seo_site.build` (модуль сайту передається параметром: під час `python seo_site.py` він зветься __main__).
"""

import datetime as dt
import json
import os
from functools import lru_cache
from pathlib import Path

import texts_library as L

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
    return f"{L.SLUG}/znaky/{L.SIGNS[key]['slug']}"


def planet_slug(key):
    return f"{L.SLUG}/planety/{L.PLANETS[key]['slug']}"


def house_slug(n):
    return f"{L.SLUG}/domy/" + L.HOUSE_SLUG.format(n=n)


def planet_name(key):
    from natal_core import PLANET_UK
    return PLANET_UK[key]


def sign_name(key):
    import glyphs
    return glyphs.SIGN_FORMS[key][0]


def house_name(n):
    return L.HOUSE_NAME.format(n=n)


def menu_groups():
    """[(група, [(slug, підпис), …]), …] — список «Бібліотека» в шапці сайту й застосунку."""
    return [(L.GROUP_SIGNS, [(sign_slug(k), sign_name(k)) for k in SIGNS]),
            (L.GROUP_PLANETS, [(planet_slug(k), planet_name(k)) for k in L.PLANET_ORDER]),
            (L.GROUP_HOUSES, [(house_slug(n), house_name(n)) for n in L.HOUSES])]


# Плитки списку «Бібліотека» (правка користувачки 16.12.2026): значок і фон — стихія знака, планета, номер дому
TILE_COLORS = {"fire": "#e07a4f", "earth": "#c49a3c", "air": "#9a84e0", "water": "#3fa0cf"}


def tiles():
    """{slug: (значок, вид)} — вид: fire / earth / air / water / planet / house."""
    import glyphs
    out = {sign_slug(k): (glyphs.g(glyphs.SIGN[k]), ELEMENT[k]) for k in SIGNS}
    out.update({planet_slug(k): (glyphs.g(glyphs.PLANET[k]), "planet") for k in L.PLANET_ORDER})
    out.update({house_slug(n): (str(n), "house") for n in L.HOUSES})
    return out


def tile_html(slug, label, esc):
    mark, kind = tiles()[slug]
    return f'<span class="lib-mark" aria-hidden="true">{esc(mark)}</span><span class="lib-name">{esc(label)}</span>', kind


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
    text = "; ".join(parts)
    return text[0].upper() + text[1:] + "."


def sign_position(planet, sign):
    d, classic = dignity(planet, sign)
    if not classic or d is None:          # нейтральну позицію не пишемо: інакше той самий рядок у 8 знаках з 12
        return None
    text = L.DIGNITY_NAME[d]
    return text[0].upper() + text[1:] + "."


# ---------- розмітка ----------
def build_all(S):
    esc, url, glyph, page = S.esc, S.url, S.glyph, S.page
    parents = [(L.SLUG, L.NAV_BACK)]

    def gl(key):
        return f'<span class="glyph" aria-hidden="true">{glyph(key)}</span>'

    def pos_row(label, text):
        return f'<p class="lib-row"><b>{esc(label)}:</b> {esc(text)}</p>' if text else ""

    def entry(anchor, title, position, how, plus, minus, years=""):
        return (f'<section class="lib-entry" id="{anchor}"><h3>{title}</h3>'
                f'{pos_row(L.POSITION, position)}{pos_row(L.YEARS, years)}<p>{esc(how)}</p>'
                f'{pos_row(L.STRONG, plus)}{pos_row(L.WEAK, minus)}</section>')

    def chips(items):
        return '<p class="chips lib-chips">' + "".join(
            f'<a href="{h}">{t}</a>' for h, t in items) + "</p>"

    def pager(order, i, label):
        prev_s, prev_n = order[i - 1]
        next_s, next_n = order[(i + 1) % len(order)]
        return (f'<nav class="lib-pager" aria-label="{esc(label)}">'
                f'<a class="prev" href="{url(prev_s)}"><small>{esc(L.PREV)}</small>{esc(prev_n)}</a>'
                f'<a class="up" href="{url(L.SLUG)}">{esc(L.NAV_BACK)}</a>'
                f'<a class="next" href="{url(next_s)}"><small>{esc(L.NEXT)}</small>{esc(next_n)}</a></nav>')

    back = f'<p class="lib-back"><a href="{url(L.SLUG)}">← {esc(L.NAV_BACK)}</a></p>'
    note = f'<p class="note-box lib-note">{esc(L.CHART_NOTE)}</p>{S.cta_html()}'

    # --- головна бібліотеки ---
    def card(slug, head, text):
        return f'<a class="card lib-card" href="{url(slug)}"><b>{head}</b><span>{esc(text)}</span></a>'
    signs = "".join(card(sign_slug(k), f'{gl(k)} {esc(sign_name(k))}', L.SIGNS[k]["dates"]) for k in SIGNS)
    planets = "".join(card(planet_slug(k), f'{gl(k)} {esc(planet_name(k))}', L.PLANETS[k]["influence"].split(",")[0])
                      for k in L.PLANET_ORDER)
    houses = "".join(card(house_slug(n), esc(house_name(n)), L.HOUSES[n]["nick"]) for n in L.HOUSES)
    body = (f'<p class="lead">{esc(L.LEAD)}</p>'
            f'<section id="{L.ANCHOR_SIGNS}"><h2>{esc(L.GROUP_SIGNS)}</h2><p>{esc(L.GROUP_SIGNS_LEAD)}</p>'
            f'<div class="cards lib-cards">{signs}</div></section>'
            f'<section id="{L.ANCHOR_PLANETS}"><h2>{esc(L.GROUP_PLANETS)}</h2><p>{esc(L.GROUP_PLANETS_LEAD)}</p>'
            f'<div class="cards lib-cards">{planets}</div></section>'
            f'<section id="{L.ANCHOR_HOUSES}"><h2>{esc(L.GROUP_HOUSES)}</h2><p>{esc(L.GROUP_HOUSES_LEAD)}</p>'
            f'<div class="cards lib-cards">{houses}</div></section>{S.cta_html()}')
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
                 f'<p class="small lib-facts-note">{esc(L.DATES)}: {esc(L.DATES_NOTE)}; '
                 f'<a href="{url("znak-zodiaku")}">{esc(L.DATES_LINK)}</a>.</p>')
        myth = "".join(f"<li>{esc(m)}</li>" for m in s["myth"])
        loc = S.sign_loc(k)
        pl = [(f'{url(planet_slug(p))}#sign-{k}', f'{gl(p)} {esc(planet_name(p))} {esc(loc)}')
              for p in L.PLANET_ORDER if k in L.PLANET_IN_SIGN.get(p, {})]
        hs = [(f'{url(house_slug(n))}#sign-{k}', f'{esc(house_name(n))} {esc(loc)}')
              for n in L.HOUSES if k in L.HOUSE_IN_SIGN.get(n, {})]
        soon_p = "" if len(pl) == len(L.PLANETS) else f'<p class="muted">{esc(L.SOON.format(what="інші планети"))}</p>'
        soon_h = "" if len(hs) == len(L.HOUSES) else f'<p class="muted">{esc(L.SOON.format(what="інші доми"))}</p>'
        body = (f'{back}<p class="lib-hero">{gl(k)}<span><b>{esc(L.ESSENCE)}:</b> {esc(s["keywords"])}</span></p>'
                f'<p class="lead">{esc(s["essence"])}</p><h2>{esc(L.SIGN_FACTS)}</h2>{facts}'
                f'<h2>{esc(L.MYTH_TITLE)}</h2><ul class="lib-list">{myth}</ul>'
                f'<h2>{esc(L.PLANETS_IN_SIGN.format(loc=loc))}</h2>{chips(pl) if pl else ""}{soon_p}'
                f'<h2>{esc(L.HOUSES_IN_SIGN.format(loc=loc))}</h2>{chips(hs) if hs else ""}{soon_h}'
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
                               + (" <small>(традиційно)</small>" if L.RULERS[s] != k else "") for s in ruled)
        dign = ""

        def dign_href(s, written=L.PLANET_IN_SIGN.get(k, {})):     # опис на цій сторінці — якщо вже написаний
            return f"#sign-{s}" if s in written else url(sign_slug(s))
        if k in CLASSIC:
            rows = []
            for d in ("обитель", "екзальтація", "вигнання", "падіння"):
                where = [s for s in SIGNS if dignity(k, s)[0] == d]
                rows.append(f'<li><b>{esc(d.capitalize())}:</b> '
                            + ", ".join(f'<a href="{dign_href(s)}">{esc(sign_name(s))}</a>' for s in where) + "</li>")
            dign = f'<h2>{esc(L.PLANET_DIGNITY)}</h2><ul class="lib-list">{"".join(rows)}</ul>'
        facts = "".join(f"<li>{esc(m)}</li>" for m in p["facts"])
        in_sign = L.PLANET_IN_SIGN.get(k, {})
        in_house = L.PLANET_IN_HOUSE.get(k, {})
        sign_part = ""
        if in_sign:
            nav = chips([(f"#sign-{s}", f"{gl(s)} {esc(sign_name(s))}") for s in SIGNS if s in in_sign])
            note = f'<p class="muted lib-years-note">{esc(L.YEARS_NOTE)}</p>' if k in SLOW else ""
            sign_part = (f'<h2 id="signs">{esc(L.PLANET_SIGNS.format(planet=name))}</h2>{nav}{note}' + "".join(
                entry(f"sign-{s}", f'{gl(s)} {esc(name)} {esc(S.sign_loc(s))}', sign_position(k, s),
                      e["how"], e["plus"], e["minus"], years_line(k, s)) for s, e in ((s, in_sign[s]) for s in SIGNS if s in in_sign)))
        else:
            sign_part = (f'<h2 id="signs">{esc(L.PLANET_SIGNS.format(planet=name))}</h2>'
                         f'<p class="muted">{esc(L.SOON.format(what=name + " у знаках"))}</p>')
        if in_house:
            nav = chips([(f"#house-{n}", esc(str(n))) for n in L.HOUSES if n in in_house])
            house_part = (f'<h2 id="houses">{esc(L.PLANET_HOUSES.format(planet=name))}</h2>{nav}' + "".join(
                entry(f"house-{n}", f'{esc(name)} у <a href="{url(house_slug(n))}">{esc(n)}-му домі</a>',
                      house_position(k, n), e["how"], e["plus"], e["minus"])
                for n, e in ((n, in_house[n]) for n in L.HOUSES if n in in_house)))
        else:
            house_part = (f'<h2 id="houses">{esc(L.PLANET_HOUSES.format(planet=name))}</h2>'
                          f'<p class="muted">{esc(L.SOON.format(what=name + " в домах"))}</p>')
        body = (f'{back}<p class="lib-hero">{gl(k)}<span><b>{esc(L.PLANET_INFLUENCE)}:</b> {esc(p["influence"])}</span></p>'
                f'<p class="lead">{esc(p["about"])}</p>'
                f'<p class="lib-row"><b>{esc(L.PLANET_RULES)}:</b> {ruled_html}</p>{dign}'
                f'<h2>{esc(L.PLANET_FACTS)}</h2><ul class="lib-list">{facts}</ul>'
                f'{sign_part}{house_part}{note}{pager(order, i, L.GROUP_PLANETS)}')
        fill = {"name": name, "influence": p["influence"]}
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
        planets_here = [(f'{url(planet_slug(p))}#house-{n}', f'{gl(p)} {esc(planet_name(p))}')
                        for p in L.PLANET_ORDER if n in L.PLANET_IN_HOUSE.get(p, {})]
        if in_sign:
            nav = chips([(f"#sign-{s}", f"{gl(s)} {esc(sign_name(s))}") for s in SIGNS if s in in_sign])
            parts = []
            for s in SIGNS:
                if s not in in_sign:
                    continue
                e = in_sign[s]
                rl = " ".join(L.HOUSE_RULER_LINE.format(planet=planet_name(p)) if j == 0 else
                              cap(L.RULER_TRAD.format(planet=planet_name(p))) + "."
                              for j, p in enumerate(rulers_of(s)))
                parts.append(f'<section class="lib-entry" id="sign-{s}"><h3>{gl(s)} {esc(name)} '
                             f'{esc(S.sign_loc(s))}</h3><p>{esc(e["text"])}</p>{pos_row(L.FEATURE, e["feature"])}'
                             f'<p class="lib-row muted">{esc(rl)}</p></section>')
            sign_part = (f'<h2 id="signs">{esc(L.HOUSE_SIGNS.format(house=name))}</h2>'
                         f'<p class="muted">{esc(L.HOUSE_RULER_NOTE)}</p>{nav}{"".join(parts)}')
        else:
            sign_part = (f'<h2 id="signs">{esc(L.HOUSE_SIGNS.format(house=name))}</h2>'
                         f'<p class="muted">{esc(L.SOON.format(what=name + " у знаках"))}</p>')
        planets_part = (f'<h2>{esc(L.GROUP_PLANETS)} {esc("у " + str(n) + "-му домі")}</h2>{chips(planets_here)}'
                        if planets_here else "")
        body = (f'{back}<p class="lib-hero"><span class="glyph num">{n}</span><span><b>{esc(L.HOUSE_SPHERES)}:</b> '
                f'{esc(h["spheres"])}</span></p><p class="lead">{esc(h["text"])}</p>'
                f'<p class="lib-row"><b>{esc(L.HOUSE_TYPE)}:</b> {esc(kind)}.</p>'
                f'<p class="lib-row"><b>{esc(L.HOUSE_NATURAL)}:</b> <a href="{url(sign_slug(natural))}">{gl(natural)} '
                f'{esc(sign_name(natural))}</a> · {nat_rulers}</p>'
                f'{planets_part}{sign_part}{note}{pager(order, i, L.GROUP_HOUSES)}')
        fill = {"name": name, "nick": h["nick"], "spheres": h["spheres"]}
        page(house_slug(n), L.HOUSE_TITLE.format(**fill), L.HOUSE_DESC.format(**fill), L.HOUSE_H1.format(**fill),
             body, crumb=name, parents=parents)
