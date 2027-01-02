"""Коло, яке можна натискати (06.12.2026, вибір користувачки): планета, номер дому чи лінія аспекту на колі карти
відкриває свій текст у тлумаченні.

Нічого не рахує з астрономії: координати бере з малюнка бібліотеки. Центр значка точки бібліотека записує сама
(kr:cx, kr:cy); номер дому й середину лінії аспекту отримуємо, застосувавши до їхніх координат ті самі перетворення
(rotate / translate / scale), які стоять у SVG. Точка стає посиланням, лише якщо в тлумаченні є пункт із цим ключем.
"""
import math
import re
import xml.etree.ElementTree as ET

import natal_core as nc
import why as W

SVG = "{http://www.w3.org/2000/svg}"
KR = "{https://www.kerykeion.net/}"
HINT = "Натисніть на планету, номер дому чи лінію аспекту — відкриється її текст."
HOUSE_FONT = 2.5            # номери домів: у бібліотеки 1,5 (зі 100) — дрібно (правка користувачки 12.12.2026)
HOUSE_COLOR = "#8a3f16"     # теракота сайту: коло — картинка, змінних сторінки воно не бачить
POP_LOCKED = "Тлумачення квінтилів і напівсекстилів — у повному звіті."
# кути, яких немає окремими пунктами, ведуть на свій дім
ANGLE_HOUSE = {"Medium_Coeli": 10, "Imum_Coeli": 4, "Descendant": 7}


# --- перетворення SVG (афінні матриці a b c d e f) ------------------------------------------------------------

def _mul(m, n):
    a, b, c, d, e, f = m
    a2, b2, c2, d2, e2, f2 = n
    return (a * a2 + c * b2, b * a2 + d * b2, a * c2 + c * d2, b * c2 + d * d2, a * e2 + c * f2 + e, b * e2 + d * f2 + f)


def parse_transform(text):
    m = (1, 0, 0, 1, 0, 0)
    for name, args in re.findall(r"(\w+)\s*\(([^)]*)\)", text or ""):
        v = [float(x) for x in re.split(r"[\s,]+", args.strip()) if x]
        if name == "translate":
            step = (1, 0, 0, 1, v[0], v[1] if len(v) > 1 else 0)
        elif name == "scale":
            step = (v[0], 0, 0, v[1] if len(v) > 1 else v[0], 0, 0)
        elif name == "rotate":
            r = math.radians(v[0])
            rot = (math.cos(r), math.sin(r), -math.sin(r), math.cos(r), 0, 0)
            if len(v) == 3:
                step = _mul(_mul((1, 0, 0, 1, v[1], v[2]), rot), (1, 0, 0, 1, -v[1], -v[2]))
            else:
                step = rot
        else:                                   # matrix, skew — у колах бібліотеки не трапляються
            continue
        m = _mul(m, step)
    return m


def apply(m, x, y):
    a, b, c, d, e, f = m
    return a * x + c * y + e, b * x + d * y + f


def _walk(node, m, out):
    m = _mul(m, parse_transform(node.get("transform")))
    out.append((node, m))
    for child in node:
        _walk(child, m, out)


def elements(svg):
    """Усі елементи SVG разом із сумарним перетворенням від кореня (з власним transform елемента)."""
    root = ET.fromstring(re.sub(r"<!--.*?-->", "", svg, flags=re.S).strip())
    out = []
    _walk(root, (1, 0, 0, 1, 0, 0), out)
    return root, out


def viewbox(root):
    x, y, w, h = (float(v) for v in root.get("viewBox", "0 0 100 100").split())
    return x, y, w, h


# --- точки кола ---------------------------------------------------------------------------------------------------

def raw_spots(svg):
    """[(вид, дані, x, y)] у координатах viewBox: точки (kind='point', slug), доми ('house', n); для аспектів
    ('aspect', (from, aspect, to)) замість x, y — кінці лінії (точку на лінії обирає spots)."""
    root, items = elements(svg)
    parents = {}
    for node, _ in items:
        for child in node:
            parents[child] = node
    out = []
    for node, m in items:
        role = node.get(KR + "node")
        if role == "ChartPoint" and node.get(KR + "cx"):
            out.append(("point", node.get(KR + "slug"), float(node.get(KR + "cx")), float(node.get(KR + "cy"))))
        elif role == "HouseNumber":
            text = node.find(SVG + "text")
            if text is not None and text.get("x"):
                # власний transform тексту: перший rotate навколо центру кола пересуває, другий — лише повертає
                # напис навколо його ж точки, тож для положення достатньо всього ланцюжка, застосованого до (x, y)
                tm = _mul(m, parse_transform(text.get("transform")))
                x, y = apply(tm, float(text.get("x")), float(text.get("y")))
                out.append(("house", int(node.get(KR + "house")), x, y))
        elif role == "Aspect":
            line = node.find(SVG + "line")
            if line is not None:
                start = apply(m, float(line.get("x1")), float(line.get("y1")))
                end = apply(m, float(line.get("x2")), float(line.get("y2")))
                out.append(("aspect", (node.get(KR + "from"), node.get(KR + "aspectname"), node.get(KR + "to")),
                            start, end))
    return root, out


MIN_GAP = 0.03          # частка ширини кола: так точки не перекривають одна одну
LEAST_GAP = 0.02        # менше — точку аспекту не ставимо (його текст є в списку «Найточніші аспекти»)
STEPS = [0.5] + [0.5 + s * k / 20 for k in range(1, 8) for s in (-1, 1)]     # від середини до 15 % від кінців


def emphasize_houses(svg):
    """Більші, жирні й кольорові номери домів (лише на сайті; PDF і SVG — як у бібліотеки)."""
    def big(m):
        text = m.group(0)
        text = re.sub(r"font-size='[\d.]+'", f"font-size='{HOUSE_FONT}'", text, count=1)
        text = re.sub(r"font-weight='\d+'", "font-weight='700'", text, count=1)
        return re.sub(r"fill='[^']*'", f"fill='{HOUSE_COLOR}'", text, count=1)
    return re.sub(r"<g kr:node='HouseNumber'[^>]*><text [^>]*>", big, svg)


def free_point(x1, y1, x2, y2, placed, width):
    """Точка на лінії аспекту: середина, якщо вона вільна, інакше найвільніше місце на лінії; None — місця немає."""
    best = None
    for t in STEPS:
        x, y = x1 + (x2 - x1) * t, y1 + (y2 - y1) * t
        gap = min((math.hypot(x - px, y - py) for px, py in placed), default=width)
        if gap >= MIN_GAP * width:
            return x, y
        if best is None or gap > best[0]:
            best = (gap, x, y)
    return (best[1], best[2]) if best[0] >= LEAST_GAP * width else None


def _keys(reading):
    """Ключ пункту → назва кроку (розділу), де він стоїть."""
    out = {}
    for sec in reading["sections"]:
        for item in sec["items"] + sec.get("minor", {}).get("items", []):
            if item.get("key"):
                out.setdefault(item["key"], sec["title"])
    return out


def attr_of(slug):
    return slug.lower()


# Десцендент і IC лежать точно навпроти Асцендента й MC: аспект до них — дзеркало аспекту до Асцендента / MC
MIRROR = {"Descendant": "Ascendant", "Imum_Coeli": "Medium_Coeli"}
MIRROR_ASPECT = {"conjunction": "opposition", "opposition": "conjunction", "trine": "sextile", "sextile": "trine",
                 "square": "square"}
TO = {"Descendant": ("до Десцендента", "з Десцендентом"), "Imum_Coeli": ("до IC", "з IC"),
      "Ascendant": ("до Асцендента", "з Асцендентом"), "Medium_Coeli": ("до MC", "з MC")}
FACING = {"Descendant": "Десцендент лежить точно навпроти Асцендента",
          "Imum_Coeli": "IC лежить точно навпроти MC"}
MIRROR_NOTE = "{A} {x} — це водночас {b} {y}: {why}, тож і опис той самий."
ANGLES = {"Ascendant", "Medium_Coeli", "Descendant", "Imum_Coeli"}
ANGLE_NOTE = ("Це аспект між двома кутами карти. Він залежить лише від широти місця народження й системи домів, "
              "тож окремого тлумачення не має: про кожен кут розповідають доми, з яких він починається.")

# Англійською (22.12.2026, «перевір розбіжності»): ті самі картки на колі, тексти — з en_aspects / en_minor
POP_LOCKED_EN = "The reading of quintiles and semi-sextiles is in the full report."
TO_EN = {"Descendant": ("to the Descendant", "with the Descendant"), "Imum_Coeli": ("to the IC", "with the IC"),
         "Ascendant": ("to the Ascendant", "with the Ascendant"), "Medium_Coeli": ("to the MC", "with the MC")}
FACING_EN = {"Descendant": "the Descendant lies exactly opposite the Ascendant",
             "Imum_Coeli": "the IC lies exactly opposite the MC"}
MIRROR_NOTE_EN = "{A} {x} is also {b} {y}: {why}, so the reading is the same."
ANGLE_NOTE_EN = ("This is an aspect between two angles of the chart. It depends only on the latitude of the birthplace "
                 "and the house system, so it has no reading of its own: each angle is described by the house it "
                 "begins.")


# Іспанською (28.12.2026, етап 6 — звірка будови мов): ті самі картки на колі, тексти — з es_aspects / es_minor
POP_LOCKED_ES = "La lectura de quintiles y semisextiles está en el informe completo."
TO_ES = {"Descendant": ("al Descendente", "con el Descendente"), "Imum_Coeli": ("al IC", "con el IC"),
         "Ascendant": ("al Ascendente", "con el Ascendente"), "Medium_Coeli": ("al MC", "con el MC")}
FACING_ES = {"Descendant": "el Descendente está justo enfrente del Ascendente",
             "Imum_Coeli": "el IC está justo enfrente del MC"}
MIRROR_NOTE_ES = "{A} {x} es al mismo tiempo {b} {y}: {why}, así que la lectura es la misma."
ANGLE_NOTE_ES = ("Es un aspecto entre dos ángulos de la carta. Depende solo de la latitud del lugar de nacimiento y "
                 "del sistema de casas, así que no tiene lectura propia: cada ángulo lo describe la casa que comienza "
                 "en él.")
ARTICLE_ES = {"conjunction": "una conjunción", "opposition": "una oposición", "trine": "un trígono",
              "sextile": "un sextil", "square": "una cuadratura"}


# Французькою (02.01.2027, етап 6): ті самі картки, тексти — з fr_aspects / fr_minor
POP_LOCKED_FR = "L’interprétation des quintiles et des semi-sextiles est dans le rapport complet."
TO_FR = {"Descendant": ("au Descendant", "avec le Descendant"), "Imum_Coeli": ("à l’IC", "avec l’IC"),
         "Ascendant": ("à l’Ascendant", "avec l’Ascendant"), "Medium_Coeli": ("au MC", "avec le MC")}
FACING_FR = {"Descendant": "le Descendant est juste en face de l’Ascendant",
             "Imum_Coeli": "l’IC est juste en face du MC"}
MIRROR_NOTE_FR = "{A} {x} est en même temps {b} {y} : {why}, et l’interprétation est donc la même."
ANGLE_NOTE_FR = ("C’est un aspect entre deux angles du thème. Il dépend seulement de la latitude du lieu de naissance et du "
                 "système de maisons : il n’a donc pas d’interprétation propre. Chaque angle est décrit par la maison "
                 "qu’il commence.")
ARTICLE_FR = {"conjunction": "une conjonction", "opposition": "une opposition", "trine": "un trigone",
              "sextile": "un sextile", "square": "un carré"}


def _en_aspect(aspect):
    """«a square», «an opposition»."""
    import texts_aspects_en as TA
    word = TA.LABEL.get(aspect, aspect)
    return ("an " if word[0] in "aeiou" else "a ") + word


def _to(point, aspect):
    return TO[point][1 if aspect == "conjunction" else 0]


def mirrored(a, lib_aspects, en=False):
    """Аспект до Десцендента чи IC → (той самий аспект до Асцендента чи MC, примітка); інакше (None, "")."""
    end = next((p for p in (a.p1_name, a.p2_name) if p in MIRROR), None)
    if end is None or a.aspect not in MIRROR_ASPECT:
        return None, ""
    other = a.p2_name if a.p1_name == end else a.p1_name
    if other in MIRROR or other in MIRROR.values():
        return None, ""                       # кут — кут: окремого тексту немає
    aspect = MIRROR_ASPECT[a.aspect]
    twin = W.find_aspect(lib_aspects, other, aspect, MIRROR[end]) or a.model_copy(
        update={"p1_name": other, "p2_name": MIRROR[end], "aspect": aspect})
    if en in ("es", "fr"):
        names, article, template, facing = ((TO_ES, ARTICLE_ES, MIRROR_NOTE_ES, FACING_ES) if en == "es" else
                                            (TO_FR, ARTICLE_FR, MIRROR_NOTE_FR, FACING_FR))

        def to(point, asp):
            return names[point][1 if asp == "conjunction" else 0]
        note = template.format(A=article[a.aspect].capitalize(), x=to(end, a.aspect),
                               b=article[aspect], y=to(MIRROR[end], aspect), why=facing[end])
        return twin, note
    if en:
        def to(point, asp):
            return TO_EN[point][1 if asp == "conjunction" else 0]
        note = MIRROR_NOTE_EN.format(A=_en_aspect(a.aspect).capitalize(), x=to(end, a.aspect),
                                     b=_en_aspect(aspect), y=to(MIRROR[end], aspect), why=FACING_EN[end])
        return twin, note
    note = MIRROR_NOTE.format(A=nc.ASPECTS_UK[a.aspect].capitalize(), x=_to(end, a.aspect),
                              b=nc.ASPECTS_UK[aspect], y=_to(MIRROR[end], aspect), why=FACING[end])
    return twin, note


def _end(point, words, en):
    """Назва точки в заголовку картки; IC і Десцендент таблиці назв не знають (було «Imum_Coeli», 02.01.2027)."""
    if point == "Imum_Coeli":
        return "IC"
    if point == "Descendant":
        return "Descendente" if en == "es" else "Descendant"
    return words.short_name(point)


def pop_title(a, en=False):
    """Назва аспекту, як у заголовках пунктів: «Сонце — з'єднання — Місяць (орб 5,8°)»."""
    if en == "es":
        import es_big3 as E3
        import es_minor
        import texts_aspects_es as TA
        if a.aspect not in nc.MAJOR:
            return es_minor.title(a)
        return TA.ITEM_TITLE.format(p1=_end(a.p1_name, E3, en), label=TA.LABEL.get(a.aspect, a.aspect),
                                    p2=_end(a.p2_name, E3, en), orb=E3.orb(a.orbit))
    if en == "fr":
        import fr_big3 as E3
        import fr_minor
        import texts_aspects_fr as TA
        if a.aspect not in nc.MAJOR:
            return fr_minor.title(a)
        return TA.ITEM_TITLE.format(p1=_end(a.p1_name, E3, en), label=TA.LABEL.get(a.aspect, a.aspect),
                                    p2=_end(a.p2_name, E3, en), orb=E3.orb(a.orbit))
    if en:
        import en_big3 as E3
        import en_minor
        import texts_aspects_en as TA
        if a.aspect not in nc.MAJOR:
            return en_minor.title(a)
        return TA.ITEM_TITLE.format(p1=_end(a.p1_name, E3, en), label=TA.LABEL.get(a.aspect, a.aspect),
                                    p2=_end(a.p2_name, E3, en), orb=E3.orb(a.orbit))
    import interpret
    import minor_reading
    if a.aspect not in nc.MAJOR:
        return minor_reading.title(a)
    label = interpret.ASPECT_TEXT[a.aspect][0] if a.aspect in interpret.ASPECT_TEXT else nc.ASPECTS_UK[a.aspect]
    return (f"{nc.PLANET_UK.get(a.p1_name, a.p1_name)} — {label} — {nc.PLANET_UK.get(a.p2_name, a.p2_name)} "
            f"(орб {interpret.fmt_orb(a.orbit)}°)")


def pop_text_en(subject, a, aspects, free):
    """pop_text англійською: ті самі частини, що в пункті «The closest aspects» (en_aspects.details)."""
    import en_aspects
    title = pop_title(a, en=True)
    if a.aspect in nc.MAJOR:
        try:
            return title, en_aspects.details(a, subject, 0, set())
        except Exception:
            try:
                return title, en_aspects.pair_text(a.p1_name, a.aspect, a.p2_name)
            except Exception:
                return title, ""
    if free:
        return title, POP_LOCKED_EN
    import en_minor
    import minor_reading
    try:
        item = en_minor.item(subject, a, aspects, minor_reading.Memory())
        return title, " ".join(item["paragraphs"])
    except Exception:
        return title, ""


def pop_text_es(subject, a, aspects, free):
    """pop_text іспанською: ті самі частини, що в пункті «Los aspectos más exactos» (es_aspects.details)."""
    import es_aspects
    title = pop_title(a, en="es")
    if a.aspect in nc.MAJOR:
        try:
            return title, es_aspects.details(a, subject, 0, set())
        except Exception:
            try:
                return title, es_aspects.pair_text(a.p1_name, a.aspect, a.p2_name)
            except Exception:
                return title, ""
    if free:
        return title, POP_LOCKED_ES
    import es_minor
    import minor_reading
    try:
        item = es_minor.item(subject, a, aspects, minor_reading.Memory())
        return title, " ".join(item["paragraphs"])
    except Exception:
        return title, ""


def pop_text_fr(subject, a, aspects, free):
    """pop_text французькою: ті самі частини, що в пункті «Les aspects les plus exacts» (fr_aspects.details)."""
    import fr_aspects
    title = pop_title(a, en="fr")
    if a.aspect in nc.MAJOR:
        try:
            return title, fr_aspects.details(a, subject, 0, set())
        except Exception:
            try:
                return title, fr_aspects.pair_text(a.p1_name, a.aspect, a.p2_name)
            except Exception:
                return title, ""
    if free:
        return title, POP_LOCKED_FR
    import fr_minor
    import minor_reading
    try:
        item = fr_minor.item(subject, a, aspects, minor_reading.Memory())
        return title, " ".join(item["paragraphs"])
    except Exception:
        return title, ""


def pop_text(subject, a, aspects, free):
    """Опис аспекту, якого немає серед пунктів тлумачення («Найточніші аспекти» описують лише 12 основних і
    6 мінорних): та сама будова тексту, що й у пункту, — показується карткою просто на колі (12.12.2026)."""
    import interpret
    title = pop_title(a)
    if a.aspect in nc.MAJOR:
        try:
            return title, interpret.aspect_details(a, subject)
        except Exception:                 # точка без тем (вузол, Хірон…) чи карта без часу — лише назва й загальне
            try:
                return title, interpret.aspect_text(a.p1_name, a.aspect, a.p2_name)
            except Exception:
                return title, ""
    import minor_reading
    if free:                              # мінорні тексти в безкоштовній версії закриті
        return title, POP_LOCKED
    try:
        item = minor_reading.item(subject, a, aspects, minor_reading.Memory())
        return title, " ".join(item["paragraphs"])
    except Exception:
        return title, ""


def spots(svg, reading, subject, aspects, everything=False, en=False):
    """Точки для накладання на картинку кола: [{x, y (у % ширини), kind, label, step, key}].
    everything=True (12.12.2026, «не всі аспекти клікабельні») — ще й кожна лінія аспекту на всю довжину (kind
    «line»: x, y — початок, length — довжина у % ширини, angle — кут) і точки аспектів без власного пункту
    (kind «pop»: замість step — pop = (назва, текст), показується карткою на колі)."""
    root, found = raw_spots(svg)
    vx, vy, vw, vh = viewbox(root)
    keys = _keys(reading)
    lib_aspects = list(aspects) + list(nc.minor_aspects(subject))
    out, lines = [], []
    placed = [(x, y) for kind, _, x, y in found if kind != "aspect"]
    def has_item(data):
        a = W.find_aspect(lib_aspects, *data)
        kind = "aspect" if a is not None and a.aspect in nc.MAJOR else "minor"
        return a is not None and any(f"{kind}-{p}-{a.aspect}-{q}" in keys
                                     for p, q in ((a.p1_name, a.p2_name), (a.p2_name, a.p1_name)))
    # аспекти — після точок; спершу ті, що мають свій пункт (місця на лінії — як і без карток), картки — після
    found = ([f for f in found if f[0] != "aspect"] + [f for f in found if f[0] == "aspect" and has_item(f[1])]
             + [f for f in found if f[0] == "aspect" and not has_item(f[1])])
    for kind, data, x, y in found:
        key = label = None
        if kind == "point":
            if data in ANGLE_HOUSE:
                key = f"house-{ANGLE_HOUSE[data]}"
            else:
                key = f"point-{attr_of(data)}"
            label = W.pos(subject, attr_of(data)) if data not in ("Descendant", "Imum_Coeli") else \
                W.pos_lon(W.name(data), (subject.ascendant.abs_pos if data == "Descendant"
                                         else subject.medium_coeli.abs_pos) + 180)
        elif kind == "house":
            key, label = f"house-{data}", W.cusp(subject, data)
        else:
            p1, aspect, p2 = data
            a = W.find_aspect(lib_aspects, p1, aspect, p2)
            if a is None:
                continue
            key = (f"aspect-{a.p1_name}-{a.aspect}-{a.p2_name}" if a.aspect in nc.MAJOR
                   else f"minor-{a.p1_name}-{a.aspect}-{a.p2_name}")
            if key not in keys:                  # пункт міг бути записаний у зворотному порядку точок
                alt = (f"aspect-{a.p2_name}-{a.aspect}-{a.p1_name}" if a.aspect in nc.MAJOR
                       else f"minor-{a.p2_name}-{a.aspect}-{a.p1_name}")
                key = alt if alt in keys else key
            if en == "es":                       # «Luna — oposición — IC, orbe 3,6°» (es_base.asp)
                import es_base
                label = es_base.asp(a)
            elif en == "fr":                     # «Lune — opposition — IC, orbe 3,6°» (fr_base.asp)
                import fr_base
                label = fr_base.asp(a)
            elif en:                             # «Moon — opposition — IC, orb 3.6» (en_base.asp)
                import en_base
                label = en_base.asp(a)
            else:
                label = W.asp(a)
            (x1, y1), (x2, y2) = x, y
            pop = None
            if key not in keys:
                if not everything:
                    continue
                twin, note = mirrored(a, lib_aspects, en)
                twin_key = None
                if twin is not None:
                    for k in (f"aspect-{twin.p1_name}-{twin.aspect}-{twin.p2_name}",
                              f"aspect-{twin.p2_name}-{twin.aspect}-{twin.p1_name}"):
                        twin_key = k if k in keys else twin_key
                if twin_key:                  # дзеркальний аспект має свій пункт — лінія веде на нього
                    key, kind = twin_key, "mirror"
                else:
                    title, text = (pop_text_es if en == "es" else pop_text_fr if en == "fr" else pop_text_en if en
                                   else pop_text)(
                        subject, twin or a, aspects, reading.get("free"))
                    if twin is not None:
                        title = pop_title(a, en)
                        text = note + (" " + text if text else "")
                    if {a.p1_name, a.p2_name} <= ANGLES:
                        title, text = pop_title(a, en), (ANGLE_NOTE_ES if en == "es" else ANGLE_NOTE_FR if en == "fr"
                                                         else ANGLE_NOTE_EN if en
                                                         else ANGLE_NOTE)
                    pop = (title, text)
                    key = "pop-" + key.split("-", 1)[1]
            if everything:
                dx, dy = (x2 - x1) / vw * 100, (y2 - y1) / vw * 100           # у відсотках ширини
                lines.append({"x": (x1 - vx) / vw * 100, "y": (y1 - vy) / vh * 100, "kind": "line",
                              "length": math.hypot(dx, dy), "angle": math.degrees(math.atan2(dy, dx)),
                              "label": label, "step": keys.get(key), "key": key, "pop": pop})
            spot = free_point(x1, y1, x2, y2, placed, vw)
            if spot is None:
                continue
            x, y = spot
            placed.append((x, y))
            if pop is not None or kind == "mirror":
                out.append({"x": (x - vx) / vw * 100, "y": (y - vy) / vh * 100, "kind": kind if pop is None else "pop",
                            "label": label, "step": keys.get(key), "key": key, "pop": pop})
                continue
        if not label or key not in keys:
            continue
        out.append({"x": (x - vx) / vw * 100, "y": (y - vy) / vh * 100, "kind": kind, "label": label,
                    "step": keys[key], "key": key})
    # лінії — під точками (у HTML раніше), довші — нижче: коротку лінію біля кільця не перекриє довга
    return sorted(lines, key=lambda l: -l["length"]) + out
