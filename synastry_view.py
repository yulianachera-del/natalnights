"""Наочна «Сумісність»: шкала балу, стихії двох людей поруч, сітка зв'язків між планетами, коло домів
і картки композиту. Лише оформлення: усі числа й положення — з synastry.py (а той бере їх у бібліотеки).

У застосунку — анімація (вимикається системним «зменшити рух»), у PDF — статично (animated=False).
Малюнки — SVG у <img> (data-URI), як у elements_view: їх не вирізає Streamlit і вони однакові в PDF.
"""
import base64
import html
import math

import elements_view as EV
import glyphs
import interpret as it
import natal_core as nc

SOFT, HARD, CONJ = "#2a9d8f", "#d1495b", "#7b5ea7"
NATURE_COLOR = {"soft": SOFT, "hard": HARD, "conj": CONJ}
NATURE_NAME = {"soft": "гармонійний", "hard": "напружений", "conj": "з'єднання"}
SHORT = {"Ascendant": "Asc"}                                  # в Асцендента немає значка
HOUSE_WORD = {1: "Я", 2: "Гроші", 3: "Розмови", 4: "Дім", 5: "Радість", 6: "Будні", 7: "Пара", 8: "Глибина",
              9: "Сенс", 10: "Кар'єра", 11: "Друзі", 12: "Тиша"}
# межі шкали Чіро Дішеполо (як у бібліотеці); назви — сила зв'язку між картами (texts_synastry.SCORE_LEVEL)
SCALE = [(5, "слабкий"), (10, "помірний"), (15, "помітний"), (20, "сильний"), (30, "дуже сильний")]
SCALE_MAX = 30
# англійські підписи (22.12.2026): view["en"] ставить en_synastry; підписи всередині картинок словник застосунку не бачить
NATURE_NAME_EN = {"soft": "harmonious", "hard": "tense", "conj": "conjunction"}
HOUSE_WORD_EN = {1: "Self", 2: "Money", 3: "Talk", 4: "Home", 5: "Joy", 6: "Routine", 7: "Partner", 8: "Depth",
                 9: "Meaning", 10: "Career", 11: "Friends", 12: "Quiet"}
SCALE_EN = [(5, "weak"), (10, "moderate"), (15, "noticeable"), (20, "strong"), (30, "very strong")]
WORDS = {
    False: {"of": "з {n}+", "score": "Бал {score}", "top": "винятково сильний", "none": "класичних зв'язків цієї методики немає",
            "strength": "сила зв'язку", "you": "ви", "elements": "Стихії обох", "corner": "ви ↓<br>інша →",
            "you_short": "ви", "orb": "орбіс", "links": "Карта зв'язків",
            "bigger": "Більший кружечок — точніший аспект. Кожен зв'язок докладно описано нижче.",
            "houses": "доми", "wheel": "Коло домів", "we": "Ми", "house": "{h}-й дім",
            "middle": "Посередині між двома картами — карта вашого «ми»."},
    True: {"of": "of {n}+", "score": "Score {score}", "top": "exceptionally strong",
           "none": "none of this method's classic links", "strength": "strength of the link", "you": "you",
           "elements": "Both people's elements", "corner": "you ↓<br>other →", "you_short": "you", "orb": "orb",
           "links": "Map of links", "bigger": "A bigger circle means a more exact aspect. Each link is described below.",
           "houses": "houses", "wheel": "Wheel of houses", "we": "Us", "house": "{nth} house",
           "middle": "Halfway between the two charts — the chart of your “us.”"},
    # іспанські підписи (28.12.2026): view["lang"] = "es" ставить es_synastry
    "es": {"of": "de {n}+", "score": "Puntaje {score}", "top": "excepcionalmente fuerte",
           "none": "ninguno de los vínculos clásicos de este método", "strength": "fuerza del vínculo", "you": "tú",
           "elements": "Los elementos de cada carta", "corner": "tú ↓<br>otra →", "you_short": "tú", "orb": "orbe",
           "links": "Mapa de vínculos",
           "bigger": "Un círculo más grande indica un aspecto más exacto. Cada vínculo se describe abajo.",
           "houses": "casas", "wheel": "Rueda de casas", "we": "La pareja", "house": "casa {h}",
           "middle": "A mitad de camino entre las dos cartas: la carta de la relación misma."},
    # французькі підписи (02.01.2027): view["lang"] = "fr" ставить fr_synastry
    "fr": {"of": "sur {n}+", "score": "Score {score}", "top": "exceptionnel",
           "none": "aucun des liens classiques de cette méthode", "strength": "force du lien\u00a0", "you": "vous",
           "elements": "Les éléments de chaque thème", "corner": "vous ↓<br>l’autre →", "you_short": "vous", "orb": "orbe",
           "links": "Carte des liens",
           "bigger": "Un cercle plus grand indique un aspect plus exact. Chaque lien est décrit plus bas.",
           "houses": "maisons", "wheel": "Roue des maisons", "we": "Vous deux", "house": "maison {h}",
           "middle": "À mi-chemin entre les deux thèmes\u00a0: le thème de la relation elle-même."},
}
NATURE_NAME_FR = {"soft": "harmonieux", "hard": "tendu", "conj": "conjonction"}
HOUSE_WORD_FR = {1: "Moi", 2: "Argent", 3: "Échanges", 4: "Foyer", 5: "Joie", 6: "Quotidien", 7: "Couple",
                 8: "Profondeur", 9: "Sens", 10: "Carrière", 11: "Amitié", 12: "Silence"}
SCALE_FR = [(5, "faible"), (10, "modéré"), (15, "notable"), (20, "fort"), (30, "très fort")]
EL_FR = {"вогонь": "feu", "земля": "terre", "повітря": "air", "вода": "eau"}
NATURE_NAME_ES = {"soft": "armónico", "hard": "tenso", "conj": "conjunción"}
HOUSE_WORD_ES = {1: "Yo", 2: "Dinero", 3: "Charlas", 4: "Hogar", 5: "Alegría", 6: "Rutina", 7: "Pareja",
                 8: "Profundidad", 9: "Sentido", 10: "Carrera", 11: "Amistad", 12: "Silencio"}
SCALE_ES = [(5, "débil"), (10, "moderado"), (15, "notable"), (20, "fuerte"), (30, "muy fuerte")]
EL_ES = {"вогонь": "fuego", "земля": "tierra", "повітря": "aire", "вода": "agua"}


def _key(view):
    """Мова підписів: False — українська, True — англійська, "es" — іспанська, "fr" — французька."""
    return view["lang"] if view.get("lang") in ("es", "fr") else view.get("en", False)


def _scale(en):
    return SCALE_ES if en == "es" else SCALE_FR if en == "fr" else SCALE_EN if en else SCALE


def _es_name(point):
    import texts_library_es as L
    return {"Ascendant": "Ascendente"}.get(point) or L.PLANET_NAME.get(point, point)


def _es_aspect(aspect):
    import texts_base_es as T
    return T.ASPECT_NAME.get(aspect, aspect)


def _fr_name(point):
    import texts_library_fr as L
    return {"Ascendant": "Ascendant"}.get(point) or L.PLANET_NAME.get(point, point)


def _fr_aspect(aspect):
    import texts_base_fr as T
    return T.ASPECT_NAME.get(aspect, aspect)


def _en_name(point):
    import texts_library_en as L
    return {"Ascendant": "Ascendant"}.get(point) or L.PLANET_NAME.get(point, point)
SYMBOL_FONT = "'Segoe UI Symbol','Noto Sans Symbols 2','DejaVu Sans',sans-serif"


def _img(svg_body, view, style, animated, label, cls, w=None, h=None):
    css = (f"<style>{style}@media (prefers-reduced-motion: reduce){{*{{animation:none!important}}}}</style>"
           if animated and style else "")
    size = f' width="{w}" height="{h}"' if w else ""
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{view}"{size}>{css}{svg_body}</svg>'
    data = base64.b64encode(svg.encode("utf-8")).decode("ascii")
    return f'<img class="{cls}" alt="{html.escape(label)}" src="data:image/svg+xml;base64,{data}">'


def glyph(point):
    return SHORT.get(point) or glyphs.planet(point)


# --- шкала балу ----------------------------------------------------------------------------------------

def gauge(score, animated=True, en=False):
    """Півколо-шкала від 0 до 30: заповнена дуга — бал, поділки — межі рівнів."""
    r, cx, cy = 80, 100, 100
    length = math.pi * r
    share = min(score, SCALE_MAX) / SCALE_MAX
    ticks = ""
    for limit, _ in SCALE[:-1]:
        a = math.pi * (1 - limit / SCALE_MAX)
        x1, y1 = cx + (r - 12) * math.cos(a), cy - (r - 12) * math.sin(a)
        x2, y2 = cx + (r + 12) * math.cos(a), cy - (r + 12) * math.sin(a)
        ticks += f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#fff" stroke-width="2.5"/>'
    arc = f"M{cx - r} {cy} A{r} {r} 0 0 1 {cx + r} {cy}"
    body = (f'<defs><linearGradient id="g" x1="0" x2="1"><stop offset="0" stop-color="#e3c6a2"/>'
            f'<stop offset="1" stop-color="#8a3f16"/></linearGradient></defs>'
            f'<path d="{arc}" fill="none" stroke="#eceaf1" stroke-width="18" stroke-linecap="round"/>'
            f'<path class="a" d="{arc}" fill="none" stroke="url(#g)" stroke-width="18" stroke-linecap="round" '
            f'stroke-dasharray="{length * share:.1f} {length:.1f}"/>{ticks}'
            f'<text x="{cx}" y="{cy - 14}" text-anchor="middle" font-family="IBM Plex Sans,Segoe UI,sans-serif" font-size="40" '
            f'font-weight="600" fill="#2b2f3a">{score}</text>'
            f'<text x="{cx}" y="{cy + 4}" text-anchor="middle" font-family="IBM Plex Sans,Segoe UI,sans-serif" font-size="11" '
            f'fill="#7a8192">{WORDS[en]["of"].format(n=SCALE_MAX)}</text>')
    style = (f".a{{animation:s 1.4s cubic-bezier(.2,.7,.2,1) both}}"
             f"@keyframes s{{from{{stroke-dasharray:0 {length:.1f}}}}}")
    return _img(body, "0 0 200 112", style, animated, WORDS[en]["score"].format(score=score), "nc-sy-gauge")


def level_name(score, en=False):
    return next((name for limit, name in _scale(en) if score < limit), WORDS[en]["top"])


def overview_html(view, animated=True):
    score, en = view["score"], _key(view)
    w = WORDS[en]
    levels = "".join(f'<span class="{"nc-sy-on" if level_name(score, en) == name else ""}">{name}</span>'
                     for _, name in _scale(en))
    rules = "".join(f'<li><b>+{p}</b> {html.escape(t)}</li>' for t, p in view["rules"]) or \
        f'<li class="nc-sy-muted">{html.escape(w["none"])}</li>'
    gauge_block = (f'<div class="nc-sy-score">{gauge(score, animated, en)}<div class="nc-sy-level">{w["strength"]}: '
                   f'<b>{level_name(score, en)}</b></div><div class="nc-sy-levels">{levels}</div></div>'
                   f'<ul class="nc-sy-rules">{rules}</ul>')
    rows = []
    def icon(el):           # англійською підпис стихії стоїть поруч — український alt не потрібен
        out = EV.element_icon(el, animated).replace("nc-el-icon", "nc-sy-el-icon")
        return out.replace(f'alt="{html.escape(el)}"', 'alt=""') if en else out
    for i, (el, mine) in enumerate(view["mine"].items()):
        theirs = view["theirs"][el]
        light, dark = EV.COLORS[el]
        rows.append(f'<div class="nc-sy-el" style="--light:{light};--dark:{dark};--i:{i}">'
                    f'{icon(el)}'
                    f'<div class="nc-sy-el-name">{(EL_ES[el] if en == "es" else EL_FR[el] if en == "fr" else EL_EN[el] if en else el).capitalize()}</div>'
                    f'<div class="nc-sy-el-bars"><div class="nc-sy-bar nc-sy-you"><span style="--w:{mine * 10}%">'
                    f'</span><b>{mine}</b></div><div class="nc-sy-bar nc-sy-they"><span style="--w:{theirs * 10}%">'
                    f'</span><b>{theirs}</b></div></div></div>')
    legend = (f'<div class="nc-sy-legend"><span class="nc-sy-key nc-sy-you"></span>{w["you"]} '
              f'<span class="nc-sy-key nc-sy-they"></span>{html.escape(view["name"])}</div>')
    return (f'<div class="nc-sy nc-sy-overview"><div class="nc-sy-card">{gauge_block}</div>'
            f'<div class="nc-sy-card"><div class="nc-sy-head">{w["elements"]}</div>{legend}{"".join(rows)}</div></div>')


# --- сітка зв'язків ------------------------------------------------------------------------------------

def aspects_html(view, animated=True):
    """Сітка: рядки — ваші точки, стовпці — точки іншої людини; кружечок — аспект (колір — характер,
    розмір — точність). Лише точки, що мають хоч один аспект."""
    found, en = view["aspects"], _key(view)
    w = WORDS[en]
    name = _es_name if en == "es" else _fr_name if en == "fr" else _en_name if en else nc.PLANET_UK.__getitem__
    aspect_name = _es_aspect if en == "es" else _fr_aspect if en == "fr" else (lambda a: a) if en else nc.ASPECTS_UK.__getitem__
    natures = NATURE_NAME_ES if en == "es" else NATURE_NAME_FR if en == "fr" else NATURE_NAME_EN if en else NATURE_NAME
    if not found:
        return ""
    order = view["points"]
    rows = [p for p in order if any(a["mine"] == p for a in found)]
    cols = [p for p in order if any(a["theirs"] == p for a in found)]
    cells = {(a["mine"], a["theirs"]): a for a in found}
    head = f'<div class="nc-sy-cell nc-sy-corner">{w["corner"]}</div>' + "".join(
        f'<div class="nc-sy-cell nc-sy-colhead" title="{html.escape(name(p))}">{glyph(p)}</div>' for p in cols)
    body, n = [], 0
    for r in rows:
        line = f'<div class="nc-sy-cell nc-sy-rowhead" title="{html.escape(name(r))}">{glyph(r)}</div>'
        for c in cols:
            a = cells.get((r, c))
            if a:
                size = 16 + (6 - min(a["orb"], 6)) * 2.6    # точніший аспект — більший кружечок
                tip = (f'{name(r)} ({w["you_short"]}) — {name(c)}: {aspect_name(a["aspect"])}, '
                       f'{w["orb"]} {a["orb"]:.1f}°')
                tip = tip if en is True else tip.replace(".", ",")
                tip = tip.replace(": ", "\u00a0: ") if en == "fr" else tip
                line += (f'<div class="nc-sy-cell" title="{html.escape(tip)}"><span class="nc-sy-dot" '
                         f'style="--c:{NATURE_COLOR[a["nature"]]};--s:{size:.0f}px;--i:{n}">'
                         f'{glyphs.g(glyphs.ASPECT[a["aspect"]])}</span></div>')
                n += 1
            else:
                line += '<div class="nc-sy-cell nc-sy-empty"></div>'
        body.append(line)
    counts = {k: sum(a["nature"] == k for a in found) for k in ("soft", "conj", "hard")}
    total = max(1, len(found))
    colon = "\u00a0:" if en == "fr" else ":"
    split = "".join(f'<span style="--w:{counts[k] * 100 / total:.1f}%;--c:{NATURE_COLOR[k]}" '
                    f'title="{natures[k]}{colon} {counts[k]}"></span>' for k in counts if counts[k])
    legend = "".join(f'<span><i style="background:{NATURE_COLOR[k]}"></i>{natures[k]} — {counts[k]}</span>'
                     for k in counts)
    grid = (f'<div class="nc-sy-grid" style="--cols:{len(cols)}">'
            f'{head}{"".join(body)}</div>')
    return (f'<div class="nc-sy"><div class="nc-sy-card nc-sy-wide"><div class="nc-sy-head">{w["links"]}</div>'
            f'<div class="nc-sy-split">{split}</div><div class="nc-sy-nlegend">{legend}</div>{grid}'
            f'<div class="nc-sy-note">{w["bigger"]}</div></div></div>')


# --- коло домів ----------------------------------------------------------------------------------------

def houses_wheel(placements, animated=True, en=False):
    """Спрощене коло з 12 рівних домів (1-й — ліворуч, далі проти годинникової стрілки, як у карті);
    у домах — значки планет іншої людини."""
    cx = cy = 130
    r_out, r_in, r_mid = 124, 58, 92
    body = [f'<circle cx="{cx}" cy="{cy}" r="{r_out}" fill="#fbfaf7" stroke="#e3d9f2" stroke-width="1.5"/>']
    n = 0
    for h in range(1, 13):
        a0 = math.radians(180 + (h - 1) * 30)     # куспід дому
        a1 = a0 + math.radians(30)
        pts = lambda r, a: (cx + r * math.cos(a), cy - r * math.sin(a))
        (x0, y0), (x1, y1) = pts(r_out, a0), pts(r_out, a1)
        (u0, v0), (u1, v1) = pts(r_in, a0), pts(r_in, a1)
        busy = h in placements
        fill = "#f1e5d3" if busy else "#fff"
        cls = f' class="h" style="animation-delay:{n * 0.12:.2f}s"' if busy else ""
        body.append(f'<path{cls} d="M{u0:.1f} {v0:.1f} L{x0:.1f} {y0:.1f} A{r_out} {r_out} 0 0 0 {x1:.1f} {y1:.1f} '
                    f'L{u1:.1f} {v1:.1f} A{r_in} {r_in} 0 0 1 {u0:.1f} {v0:.1f}z" fill="{fill}" stroke="#e3d9f2"/>')
        mid = a0 + math.radians(15)
        tx, ty = pts(r_in + 12, mid)
        body.append(f'<text x="{tx:.1f}" y="{ty + 3:.1f}" text-anchor="middle" font-family="IBM Plex Sans,Segoe UI,sans-serif" '
                    f'font-size="9" fill="#9aa0ad">{h}</text>')
        if busy:
            planets = placements[h]
            for k, p in enumerate(planets):
                spread = (k - (len(planets) - 1) / 2) * math.radians(8)
                gx, gy = pts(r_mid + (8 if len(planets) > 3 and k % 2 else 0), mid + spread)
                body.append(f'<text class="p" style="animation-delay:{n * 0.12 + 0.2:.2f}s" x="{gx:.1f}" '
                            f'y="{gy + 6:.1f}" text-anchor="middle" font-family="{SYMBOL_FONT}" font-size="17" '
                            f'fill="#8a3f16">{glyphs.g(glyphs.PLANET[p])}</text>')
            n += 1
    body.append(f'<circle cx="{cx}" cy="{cy}" r="{r_in}" fill="#fff" stroke="#e3d9f2"/>')
    body.append(f'<text x="{cx}" y="{cy + 5}" text-anchor="middle" font-family="IBM Plex Sans,Segoe UI,sans-serif" font-size="14" '
                f'fill="#8a3f16">{WORDS[en]["houses"]}</text>')
    style = (".h{animation:f .6s ease-out both}.p{animation:p .5s cubic-bezier(.3,1.6,.5,1) both;"
             "transform-box:fill-box;transform-origin:center}"
             "@keyframes f{from{opacity:0}}@keyframes p{from{opacity:0;transform:scale(.2)}}")
    return _img("".join(body), "0 0 260 260", style, animated, WORDS[en]["wheel"], "nc-sy-wheel")


def houses_html(view, animated=True):
    placements, en = view["placements"], _key(view)
    name = _es_name if en == "es" else _fr_name if en == "fr" else _en_name if en else nc.PLANET_UK.__getitem__
    words = HOUSE_WORD_ES if en == "es" else HOUSE_WORD_FR if en == "fr" else HOUSE_WORD_EN if en else HOUSE_WORD
    if not placements:
        return ""
    tiles = []
    for i, h in enumerate(range(1, 13)):
        planets = placements.get(h, [])
        chips = "".join(f'<span title="{html.escape(name(p))}">{glyphs.planet(p)}</span>' for p in planets)
        tiles.append(f'<div class="nc-sy-house{" nc-sy-busy" if planets else ""}" style="--i:{i}">'
                     f'<b>{h}</b> {words[h]}<div class="nc-sy-chips">{chips}</div></div>')
    return (f'<div class="nc-sy nc-sy-houses"><div class="nc-sy-card nc-sy-center">'
            f'{houses_wheel(placements, animated, en)}</div><div class="nc-sy-card"><div class="nc-sy-head">'
            f'{html.escape(view["head"])}</div><div class="nc-sy-housegrid">{"".join(tiles)}</div></div></div>')


# --- композит ------------------------------------------------------------------------------------------

def merge_icon(animated=True, en=False):
    """Два кола, що сходяться, і точка посередині — образ «ми»."""
    body = ('<circle class="l" cx="46" cy="40" r="26" fill="#e3c6a2" fill-opacity=".55" stroke="#8a3f16" '
            'stroke-width="2"/><circle class="r" cx="74" cy="40" r="26" fill="#bfdad4" fill-opacity=".55" '
            'stroke="#3f7f78" stroke-width="2"/><circle class="m" cx="60" cy="40" r="5" fill="#8a3f16"/>')
    style = (".l{animation:l 2.6s ease-in-out infinite alternate}.r{animation:r 2.6s ease-in-out infinite alternate}"
             ".m{transform-box:fill-box;transform-origin:center;animation:m 2.6s ease-in-out infinite alternate}"
             "@keyframes l{from{transform:translateX(-8px)}}@keyframes r{from{transform:translateX(8px)}}"
             "@keyframes m{from{transform:scale(.4);opacity:.4}}")
    return _img(body, "0 0 120 80", style, animated, WORDS[en]["we"], "nc-sy-merge")


def composite_html(view, animated=True):
    cards, en = [], _key(view)
    w = WORDS[en]
    for i, (label, point, sign, house) in enumerate(view["cards"]):
        light, dark = EV.COLORS[it.ELEMENT[sign]]
        where = " · " + w["house"].format(h=house, nth=_nth(house)) if house else ""
        sign_name = _sign_es(sign) if en == "es" else _sign_fr(sign) if en == "fr" else _sign_en(sign) if en else nc.SIGNS_UK[sign]
        cards.append(f'<div class="nc-sy-big" style="--light:{light};--dark:{dark};--i:{i}">'
                     f'<div class="nc-sy-big-glyph">{glyph(point)}</div><div class="nc-sy-big-label">{label}</div>'
                     f'<div class="nc-sy-big-sign">{glyphs.g(glyphs.SIGN[sign])} {sign_name}{where}</div></div>')
    return (f'<div class="nc-sy nc-sy-comp"><div class="nc-sy-card nc-sy-center">{merge_icon(animated, en)}'
            f'<div class="nc-sy-note">{html.escape(w["middle"])}</div></div>'
            f'<div class="nc-sy-bigrow">{"".join(cards)}</div></div>')


EL_EN = {"вогонь": "fire", "земля": "earth", "повітря": "air", "вода": "water"}


def _nth(n):
    import en_reading
    return en_reading.nth(n)


def _sign_en(sign):
    import texts_library_en as L
    return L.SIGN_NAME[sign]


def _sign_fr(sign):
    import texts_library_fr as L
    return L.SIGN_NAME[sign]


def _sign_es(sign):
    import texts_library_es as L
    return L.SIGN_NAME[sign]


RENDER = {"overview": overview_html, "aspects": aspects_html, "houses": houses_html, "composite": composite_html}


def render(view, animated=True):
    return RENDER[view["kind"]](view, animated)


_BASE_CSS = """
.nc-sy { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: .7rem; margin: .3rem 0 .9rem; }
.nc-sy-card { background: var(--nc-card, #ffffff); border: 1px solid var(--nc-line2, #eceaf1); border-radius: 14px; padding: .8rem .9rem; }
.nc-sy-wide { grid-column: 1 / -1; }
.nc-sy-center { display: flex; flex-direction: column; align-items: center; justify-content: center; }
.nc-sy-head { font-family: 'IBM Plex Sans', system-ui, sans-serif; font-weight: 600; color: var(--nc-ink, #2b2f3a); margin-bottom: .4rem; }
.nc-sy-note, .nc-sy-muted { font-size: .78rem; color: var(--nc-faint, #9aa0ad); text-align: center; margin-top: .3rem; }
.nc-sy-score { text-align: center; }
.nc-sy-gauge { width: 210px !important; max-width: 100% !important; display: block; margin: 0 auto; }
.nc-sy-level { color: var(--nc-muted2, #5b6170); font-size: .9rem; }
.nc-sy-level b { color: var(--nc-accent, #8a3f16); }
.nc-sy-levels { display: flex; flex-wrap: wrap; justify-content: center; gap: .25rem; margin: .4rem 0 .2rem; }
.nc-sy-levels span { font-size: .7rem; color: var(--nc-faint, #9aa0ad); border: 1px solid var(--nc-line2, #eceaf1); border-radius: 999px;
  padding: .05rem .45rem; }
.nc-sy-levels span.nc-sy-on { background: #8a3f16; color: #fff; border-color: var(--nc-accent, #8a3f16); }
.nc-sy-rules { list-style: none; padding: 0; margin: .5rem 0 0; font-size: .84rem; color: var(--nc-text, #3a3f4b); }
.nc-sy-rules li { padding: .2rem 0; border-top: 1px dashed var(--nc-line2, #eceaf1); }
.nc-sy-rules b { color: var(--nc-accent, #8a3f16); display: inline-block; min-width: 1.8rem; }
.nc-sy-legend { font-size: .78rem; color: var(--nc-muted2, #5b6170); display: flex; align-items: center; gap: .35rem;
  margin-bottom: .3rem; }
.nc-sy-key { width: 14px; height: 8px; border-radius: 3px; display: inline-block; background: #8d78b8; }
.nc-sy-key.nc-sy-they { background: repeating-linear-gradient(45deg, #8d78b8 0 3px, #d9cdee 3px 6px);
  margin-left: .5rem; }
.nc-sy-el { display: grid; grid-template-columns: 34px 5.2rem 1fr; align-items: center; gap: .4rem; padding: .25rem 0; }
.nc-sy-el-icon { width: 32px !important; height: 32px; }
.nc-sy-el-name { font-weight: 600; color: var(--dark); font-size: .9rem; }
.nc-sy-bar { position: relative; height: 9px; background: var(--nc-track, #f2f0f5); border-radius: 5px; margin: 3px 1.6rem 3px 0; }
.nc-sy-bar span { display: block; height: 100%; width: var(--w); border-radius: 5px; background: var(--dark); }
.nc-sy-they span { background: repeating-linear-gradient(45deg, var(--dark) 0 3px, var(--light) 3px 6px); }
.nc-sy-bar b { position: absolute; right: -1.4rem; top: -4px; font-size: .78rem; color: var(--dark); }
.nc-sy-split { display: flex; height: 10px; border-radius: 5px; overflow: hidden; background: var(--nc-line2, #eceaf1); }
.nc-sy-split span { width: var(--w); background: var(--c); }
.nc-sy-nlegend { display: flex; flex-wrap: wrap; gap: .8rem; font-size: .8rem; color: var(--nc-muted2, #5b6170); margin: .35rem 0 .6rem; }
.nc-sy-nlegend i { display: inline-block; width: 10px; height: 10px; border-radius: 50%; margin-right: .3rem; }
.nc-sy-grid { display: grid; gap: 3px; overflow-x: auto;
  grid-template-columns: 3.2rem repeat(var(--cols), minmax(2rem, 1fr)); }
.nc-sy-cell { height: 2.3rem; display: flex; align-items: center; justify-content: center; background: var(--nc-cell, #faf9fc);
  border-radius: 6px; font-family: 'Segoe UI Symbol', 'Noto Sans Symbols 2', sans-serif; }
.nc-sy-colhead, .nc-sy-rowhead { background: var(--nc-head, #efe4d2); color: var(--nc-accent, #8a3f16); font-size: 1.05rem; font-weight: 600; }
.nc-sy-corner { background: transparent; font-size: .66rem; color: var(--nc-faint, #9aa0ad); font-family: 'IBM Plex Sans', sans-serif; }
.nc-sy-empty { background: var(--nc-cell-empty, #fcfbfd); }
.nc-sy-dot { width: var(--s); height: var(--s); border-radius: 50%; background: var(--c); color: #fff;
  display: flex; align-items: center; justify-content: center; font-size: .72rem; }
.nc-sy-wheel { width: 100% !important; max-width: 280px !important; height: auto; display: block; }
.nc-sy-housegrid { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: .35rem; }
.nc-sy-house { border: 1px solid var(--nc-line2, #eceaf1); border-radius: 10px; padding: .3rem .45rem; font-size: .8rem;
  color: var(--nc-faint, #9aa0ad); min-height: 3rem; }
.nc-sy-house b { color: var(--nc-faint, #9aa0ad); }
.nc-sy-busy { background: var(--nc-soft2, #f6f2fb); border-color: var(--nc-soft-line, #e3d9f2); color: var(--nc-text, #3a3f4b); }
.nc-sy-busy b { color: var(--nc-accent, #8a3f16); }
.nc-sy-chips { font-family: 'Segoe UI Symbol', 'Noto Sans Symbols 2', sans-serif; color: var(--nc-accent, #8a3f16); font-size: 1.05rem;
  letter-spacing: .1rem; }
.nc-sy-merge { width: 150px !important; max-width: 100% !important; height: auto; }
.nc-sy-bigrow { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: .6rem; }
.nc-sy-big { background: linear-gradient(180deg, var(--light), #fff 75%); border: 1px solid var(--light);
  border-radius: 14px; padding: .7rem .5rem; text-align: center; }
.nc-sy-big-glyph { font-family: 'Segoe UI Symbol', 'Noto Sans Symbols 2', sans-serif; font-size: 2rem;
  color: var(--dark); line-height: 1.1; }
.nc-sy-big-label { font-size: .78rem; color: var(--nc-muted2, #5b6170); text-transform: uppercase; letter-spacing: .04em; }
.nc-sy-big-sign { font-family: 'IBM Plex Sans', system-ui, sans-serif; font-weight: 600; color: var(--dark); margin-top: .2rem; }
@media (max-width: 760px) {
  .nc-sy { grid-template-columns: 1fr; }
  .nc-sy-housegrid { grid-template-columns: repeat(2, minmax(0, 1fr)); }
  .nc-sy-card { min-width: 0; }
}
@media (max-width: 640px) {      /* телефон: сітка зв'язків вміщується в ширину екрана */
  .nc-sy-card.nc-sy-wide { padding: .6rem .45rem; }
  .nc-sy-grid { gap: 2px; grid-template-columns: 1.9rem repeat(var(--cols), minmax(0, 1fr)); }
  .nc-sy-cell { height: 1.65rem; min-width: 0; border-radius: 4px; }
  .nc-sy-colhead, .nc-sy-rowhead { font-size: .82rem; }
  .nc-sy-corner { font-size: .48rem; line-height: 1.1; }
  .nc-sy-dot { width: calc(var(--s) * .62); height: calc(var(--s) * .62); font-size: .5rem; }
  .nc-sy-bigrow { gap: .35rem; }
}
"""

SYNASTRY_CSS = _BASE_CSS + """
@keyframes ncSyIn { from { opacity: 0; transform: translateY(8px); } }
@keyframes ncSyGrow { from { width: 0; } }
@keyframes ncSyPop { from { transform: scale(0); opacity: 0; } 70% { transform: scale(1.15); } }
.nc-sy-card, .nc-sy-big { animation: ncSyIn .5s ease-out backwards; animation-delay: calc(var(--i, 0) * 90ms); }
.nc-sy-bar span, .nc-sy-split span { animation: ncSyGrow 1s cubic-bezier(.2,.7,.2,1) backwards;
  animation-delay: calc(var(--i, 0) * 90ms + .3s); }
.nc-sy-dot { animation: ncSyPop .45s ease-out backwards; animation-delay: calc(var(--i, 0) * 45ms + .2s);
  transition: transform .15s ease; cursor: default; }
.nc-sy-dot:hover { transform: scale(1.25); }
.nc-sy-house { animation: ncSyIn .4s ease-out backwards; animation-delay: calc(var(--i, 0) * 35ms); }
.nc-sy-big:hover { transform: translateY(-3px); box-shadow: 0 8px 20px rgba(43,47,58,.08);
  transition: transform .2s ease, box-shadow .2s ease; }
"""
SYNASTRY_CSS_STATIC = _BASE_CSS
