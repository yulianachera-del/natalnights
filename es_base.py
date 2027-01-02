"""«Bases de la carta» — «Основа карти» іспанською (етап 4 іспанської версії, частина 2, 26.12.2026).

Дзеркало en_base (а через нього — chart_base.build_base): ті самі правила, той самий порядок і ті самі пороги, тексти —
з texts_base_es. Тож мови знаходять у карті ті самі акценти; тести звіряють списки пункт за пунктом. Іспанські
особливості: «casa 7» без порядкового, градуси з комою, злиття «de el» → «del», «a el» → «al» (`de`), рід стихій
(`T.ELEMENT_THE`). Речення-посилання на «Balance de los elementos» і «Los aspectos más exactos» вмикають `LINK_BALANCE`
(частина 3) і `LINK_ASPECTS` (частина 6); з частини 6 текст пари найточнішого аспекту — власний (`es_aspects.pair_text`),
як у chart_base і en_base.
"""
import re
from itertools import combinations

import chart_base as cb
import interpret as it
import texts_base_es as T
import texts_library_es as L
import texts_big3_es as B3E
import texts_base as TB          # українські підписи образів: ключ для малюнка (emblems.picture_for)
import why as W
import es_reading as R

LINK_BALANCE = True             # частина 3: є крок «Balance de los elementos»
LINK_ASPECTS = True              # частина 6 (27.12.2026): є крок «Los aspectos más exactos»
IMAGE_LABEL = "Imagen"

TEN = it.TEN


def cap(text):
    return text[:1].upper() + text[1:]


def lib(attr):
    return attr if attr[:1].isupper() else attr.capitalize()


def nm(point):
    """«the Sun», «Mars», «the MC» — for the middle of a sentence; cap() at its start."""
    return T.POINT[lib(point)]


def and_list(items):
    items = list(items)
    if len(items) == 1:
        return items[0]
    y = "e" if re.match(r"(?i)h?i(?![aeou])", items[-1]) else "y"       # «y» → «e» перед звуком «і»
    return ", ".join(items[:-1]) + f" {y} " + items[-1]


_CONTRACT = re.compile(r"\b(de|De|a|A) el\b")


def de(text):
    """«de el dinero» → «del dinero», «a el MC» → «al MC» (обов'язкове злиття в іспанській)."""
    return _CONTRACT.sub(lambda m: {"de": "del", "De": "Del", "a": "al", "A": "Al"}[m.group(1)], text)


def nth(n):
    return str(n)


def loc(sign):
    return L.SIGN_LOC[sign]


def count_word(n):
    return T.COUNT_WORDS.get(n, str(n))


def deg(x):
    return f"{x:.1f}".replace(".", ",")


def dg(x):
    return deg(x) + "°"


def help_step(planet, house):
    """«Qué ayuda» для планети в домі — як українське texts_practice.HOUSE_STEP: texts_planets_es.HOUSE_STEP,
    а для Сонця й Місяця — поради домів texts_big3_es."""
    import texts_planets_es as TPE
    key = planet.lower()
    table = {"sun": B3E.SUN_HOUSE_STEP, "moon": B3E.MOON_HOUSE_STEP}.get(key) or TPE.HOUSE_STEP[key]
    return table[house] + "."


# ------------------------------------------------------------------ «Why this?» in English

def pos(s, attr):
    p = getattr(s, attr.lower(), None)
    if p is None:
        return ""
    name = short(attr if attr[:1].isupper() else W.lib(attr))
    h = cb.house_of(p) if attr.lower() not in W.ANGLE_ATTRS else None
    return R.POSITION.format(planet=name, deg=R.deg(p.position), sign=L.SIGN_NAME[p.sign],
                             house=f", casa {h}" if h else "",
                             retro=", retrógrado" if getattr(p, "retrograde", False) else "")


def short(point):
    return {"Ascendant": "Ascendente", "Medium_Coeli": "MC", "Descendant": "Descendente",
            "Imum_Coeli": "IC", "Mean_North_Lunar_Node": "Nodo Norte", "Mean_Lilith": "Lilith"}.get(point) or L.PLANET_NAME.get(lib(point), point)


def short_the(point):
    """У фразі кут — з артиклем: «Marte y el MC en oposición»."""
    name = short(point)
    return "el " + name if point in ("Ascendant", "Medium_Coeli", "Descendant", "Imum_Coeli") else name


def orb_text(x):
    return "menos de 0,1°" if abs(x) < 0.05 else dg(abs(x))


def asp(a):
    return f"{short(a.p1_name)} — {T.ASPECT_NAME.get(a.aspect, a.aspect)} — {short(a.p2_name)}, orbe {orb_text(a.orbit)}"


def among(aspects, points):
    pts = set(points)
    return [asp(a) for a in aspects if a.p1_name in pts and a.p2_name in pts]


def cusp(s, h):
    c = getattr(s, R.HOUSE_ATTR[h - 1])
    return f"Cúspide de la casa {h}: {R.deg(c.position)} {L.SIGN_NAME[c.sign]}"


def ruler_line(sign, attr, traditional=False):
    return (T.WHY_SIGN_RULER_TRAD if traditional else T.WHY_SIGN_RULER).format(sign=L.SIGN_NAME[sign],
                                                                               planet=short(attr))


def rule(text):
    return W.RULE + text


def count_line(label, attrs, s):
    names = ", ".join(f"{short(a)} ({L.SIGN_NAME[getattr(s, a).sign]})" for a in attrs)
    return f"{label}: {len(attrs)} de 10" + (f" — {names}" if names else "")


def houses_line(label, attrs, s):
    names = ", ".join(f"{short(a)} (casa {cb.house_of(getattr(s, a))})" for a in attrs)
    return f"{label}: {len(attrs)} de 10" + (f" — {names}" if names else "")


def finding(kind, weight, title, paragraphs, steps, image=None, image_key=None, planets=(), why=None, **extra):
    """Та сама будова, що chart_base.finding (вид, вага й планети — для звірки з українською)."""
    title, paragraphs, steps = de(title), [de(p) for p in paragraphs], [(de(k), de(v)) for k, v in steps]
    text = " ".join(paragraphs) + (" " + T.STEPS_TITLE + " " + " ".join(f"{k}: {v}" for k, v in steps)
                                   if steps else "")
    return {"kind": kind, "weight": weight, "title": title, "text": text, "image": image, "image_key": image_key,
            "planets": set(planets), "paragraphs": list(paragraphs), "steps": list(steps),
            "why": W.dedupe(why or []), **extra}


def by_sign(s, attrs):
    """«Marte, Saturno y Urano en Capricornio, y Venus en Tauro» — планети за знаками, у порядку карти."""
    groups = {}
    for a in attrs:
        groups.setdefault(getattr(s, a).sign, []).append(nm(a))
    parts = [f"{and_list(names)} {loc(sign)}" for sign, names in groups.items()]
    if len(parts) > 1 and any(len(n) > 1 for n in groups.values()):      # «la Luna y Júpiter en Leo, y …»
        return ", ".join(parts[:-1]) + ", y " + parts[-1]
    return and_list(parts)


def acts_in_sign(attr, sign):
    return T.ACTS_IN_SIGN.format(name=cap(nm(attr)), loc=loc(sign), style=T.SIGN_STYLE[sign])


# ------------------------------------------------------------------ the rules (as in chart_base)

def stelliums(s):
    out, sign_sets = [], []
    by_sign = {}
    for attr in TEN:
        by_sign.setdefault(getattr(s, attr).sign, []).append(attr)
    for sign, attrs in by_sign.items():
        if len(attrs) < cb.STELLIUM:
            continue
        houses = {cb.house_of(getattr(s, a)) for a in attrs}
        meaning, image = T.STELLIUM_SIGN[sign]
        title = T.STELLIUM_TITLE.format(loc=loc(sign))
        paras = [T.STELLIUM_LEAD.format(count=cap(count_word(len(attrs))), loc=loc(sign),
                                        names=and_list(nm(a) for a in attrs)) + " " + meaning,
                 T.STELLIUM_GIFTS.format(gifts="; ".join(f"{nm(a)} — {T.PLANET_GIFT[a]}" for a in attrs)) + " "
                 + T.STELLIUM_LIFE_LINE.format(life=T.STELLIUM_LIFE[sign])]
        opp = it.opposite(sign)
        both = sign in T.STELLIUM_BOTH
        steps = [] if both else [(T.STEP_STELLIUM.format(loc=loc(sign)), T.STELLIUM_STEP[sign])]
        in_house = len(houses) == 1 and None not in houses
        if in_house:
            house = houses.pop()
            paras.append(T.STELLIUM_IN_HOUSE.format(h=nth(house), text=T.STELLIUM_HOUSE[house]))
            title = T.STELLIUM_TITLE_HOUSE.format(loc=loc(sign), h=nth(house))
            steps.append((T.STEP_STELLIUM_HOUSE.format(h=nth(house)),
                          T.STEP_STELLIUM_HOUSE_TEXT.format(apply=B3E.HOUSE_APPLY[house])))
        paras.append(T.STELLIUM_BALANCE_LINE.format(opp=L.SIGN_NAME[opp], balance=T.STELLIUM_BALANCE[sign]))
        if both:
            steps.insert(0, (T.STEP_STELLIUM_BOTH.format(loc=loc(sign), opp=L.SIGN_NAME[opp]), T.STELLIUM_BOTH[sign]))
        else:
            steps.append((T.STEP_OPPOSITE_SIGN.format(opp=L.SIGN_NAME[opp]),
                          T.STEP_OPPOSITE_SIGN_TEXT.format(balance=T.STELLIUM_BALANCE[sign])))
        out.append(finding("stellium", 6 + len(attrs), title, paras, steps, image, TB.STELLIUM_SIGN[sign][1],
                           planets=attrs,
                           why=[pos(s, a) for a in attrs]
                           + [rule(T.RULE_STELLIUM.format(n=cb.STELLIUM)
                                   + (T.RULE_STELLIUM_SAME_HOUSE if in_house else ""))]))
        sign_sets.append(set(attrs))
    by_house = {}
    for attr in TEN:
        by_house.setdefault(cb.house_of(getattr(s, attr)), []).append(attr)
    for house, attrs in sorted(by_house.items(), key=lambda kv: kv[0] or 0):
        if house is None or len(attrs) < cb.STELLIUM or any(set(attrs) <= ss for ss in sign_sets):
            continue
        names = and_list(f"{nm(a)} ({loc(getattr(s, a).sign)})" for a in attrs)
        opp = (house + 5) % 12 + 1
        paras = [T.STELLIUM_HOUSE_LEAD.format(count=cap(count_word(len(attrs))), h=nth(house), names=names,
                                              text=T.STELLIUM_HOUSE[house]) + " "
                 + T.STELLIUM_HOUSE_SCENE.format(scene=T.HOUSE_SCENE[house]),
                 T.STELLIUM_HOUSE_BALANCE.format(h=nth(opp), topic=T.HOUSE_TOPIC[opp])]
        steps = [(T.STEP_STELLIUM_HOUSE.format(h=nth(house)),
                  T.STEP_STELLIUM_HOUSE_TEXT.format(apply=B3E.HOUSE_APPLY[house])),
                 (T.STEP_OPPOSITE_HOUSE.format(h=nth(opp)), T.STEP_OPPOSITE_HOUSE_TEXT.format(topic=T.HOUSE_TOPIC[opp]))]
        out.append(finding("stellium_house", 5 + len(attrs), T.STELLIUM_HOUSE_TITLE.format(h=nth(house)), paras,
                           steps, T.STELLIUM_HOUSE_IMAGE, "Осередок, де збирається найбільше сил.", planets=attrs,
                           why=[pos(s, a) for a in attrs] + [cusp(s, house), cusp(s, house % 12 + 1),
                                                             rule(T.RULE_STELLIUM_HOUSE.format(n=cb.STELLIUM))]))
    return out


def angle_why(s, attr, angle, orb):
    lines = [pos(s, attr)]
    if angle in ("Ascendant", "Medium_Coeli"):
        lines.append(pos(s, angle))
    else:
        base = s.ascendant.abs_pos if angle == "Descendant" else s.medium_coeli.abs_pos
        lon = (base + 180) % 360
        lines.append(f"{short(angle)}: {R.deg(lon % 30)} {L.SIGN_NAME[W.SIGN_ORDER[int(lon // 30)]]}")
    lines.append(T.WHY_ANGLE_DIST.format(a=short_the(attr), b=short_the(angle), deg=dg(orb)))     # «entre Saturno y el IC»
    lines.append(rule(T.RULE_ANGLE.format(orb=f"{cb.ANGLE_ORB:.0f}")))
    return lines


def angles(s):
    asc, mc = s.ascendant.abs_pos, s.medium_coeli.abs_pos
    points = {"Ascendant": asc, "Descendant": asc + 180, "Medium_Coeli": mc, "Imum_Coeli": mc + 180}
    out = []
    for attr in TEN:
        lon = getattr(s, attr).abs_pos
        angle, orb = min(((k, cb.arc(lon, v)) for k, v in points.items()), key=lambda kv: kv[1])
        if orb > cb.ANGLE_ORB:
            continue
        where, short_where, meaning = T.ANGLE_TEXT[angle]
        paras = [T.ANGLE_LEAD.format(name=cap(nm(attr)), core=T.PLANET_CORE[attr], where=where,
                                     near=T.ANGLE_NEAR[orb <= 3], orb=deg(orb)) + " " + meaning,
                 T.ANGLE_PLANET[angle][attr]
                 + ("" if lib(attr) in cb.OUTER else " " + acts_in_sign(attr, getattr(s, attr).sign))]
        steps = [(f"{cap(nm(attr))} {short_where}", T.ANGLE_USE[angle])]
        f = finding("angle", 7 if orb <= 3 else 5, f"{cap(nm(attr))} {where}", paras, steps, T.ANGLE_IMAGE[angle],
                    TB.ANGLE_IMAGE[angle], planets=[attr], why=angle_why(s, attr, angle, orb))
        f.update(attr=attr, angle=angle, orb=orb)
        out.append(f)
    return out


def chart_ruler(s):
    sign = s.ascendant.sign
    modern, trad = cb.RULER_MODERN[sign], cb.RULER_TRADITIONAL[sign]
    p = getattr(s, modern)
    house = cb.house_of(p)
    first = T.RULER_LEAD.format(loc=loc(sign), name=nm(modern), Name=cap(nm(modern)), ploc=loc(p.sign), h=nth(house),
                                house_text=T.RULER_HOUSE[house])
    dig = it.dignity(modern, p.sign)
    if dig:
        first += " " + T.DIGNITY_TEXT[dig]
    elif cb.OUTER_OWN_SIGN.get(modern) == p.sign:
        first += " " + T.RULER_OWN_OUTER
    first += " " + T.RULER_STYLE.format(style=T.SIGN_STYLE[p.sign])
    paras, steps = [first], []
    if house in T.RULER_RETURN:
        steps.append((T.RULER_STEP_RETURN, T.RULER_STEP_RETURN_TEXT.format(text=T.RULER_RETURN[house])))
    if house:
        steps.append((T.STEP_IN_HOUSE.format(name=cap(nm(modern)), h=nth(house)), help_step(modern, house)))
    planets = [modern]
    if trad != modern:
        q = getattr(s, trad)
        qh = cb.house_of(q)
        paras.append(T.RULER_TRAD.format(sign=L.SIGN_NAME[sign], trad=nm(trad), loc=loc(q.sign), h=nth(qh),
                                         area=T.HOUSE_AREA[qh]))
        if qh:
            steps.append((T.STEP_IN_HOUSE.format(name=cap(nm(trad)), h=nth(qh)), help_step(trad, qh)))
        planets.append(trad)
    return finding("ruler", 4.5, T.RULER_TITLE.format(name=nm(modern)), paras, steps,
                   T.RULER_IMAGE.format(archetype=T.ARCHETYPE[modern], planet=nm(modern)), "Кермо вашого корабля",
                   planets=planets,
                   why=[pos(s, "ascendant"), ruler_line(sign, modern), pos(s, modern)]
                   + ([ruler_line(sign, trad, True), pos(s, trad)] if trad != modern else [])
                   + [rule(T.RULE_RULER)])


def dominant(s, aspects, angle_findings=()):
    no_time = getattr(s, "no_time", False)
    asc_sign = None if no_time else s.ascendant.sign
    angle_points = {}
    if not no_time:
        asc, mc = s.ascendant.abs_pos, s.medium_coeli.abs_pos
        angle_points = {"Ascendant": asc, "Descendant": asc + 180, "Medium_Coeli": mc, "Imum_Coeli": mc + 180}
    counts = {a: 0 for a in TEN}
    for a in cb.major_aspects(aspects):
        if abs(a.orbit) <= 6:
            for name in (a.p1_name, a.p2_name):
                if name.lower() in counts:
                    counts[name.lower()] += 1
    best = None
    for attr in TEN:
        p = getattr(s, attr)
        score, why = 0.0, []
        if attr in ("sun", "moon"):
            score += 2
        if asc_sign and cb.RULER_MODERN[asc_sign] == attr:
            score += 3
            why.append(T.DOMINANT_WHY["ruler"])
        elif asc_sign and cb.RULER_TRADITIONAL[asc_sign] == attr:
            score += 2
            why.append(T.DOMINANT_WHY["trad"])
        angle, orb = min(((k, cb.arc(p.abs_pos, v)) for k, v in angle_points.items()), key=lambda kv: kv[1],
                         default=(None, 999))
        if orb <= cb.ANGLE_ORB:
            score += 5 if orb <= 3 else 3
            why.append(T.DOMINANT_WHY["angle"].format(angle=T.DOMINANT_WHY_ANGLE[angle], orb=deg(orb)))
        dig = it.dignity(attr, p.sign)
        if dig in ("обитель", "екзальтація"):
            score += 2
            why.append(T.DOMINANT_WHY["own" if dig == "обитель" else "exalted"])
        elif cb.OUTER_OWN_SIGN.get(attr) == p.sign:
            score += 1
            why.append(T.DOMINANT_WHY["own_outer"])
        if cb.RULER_MODERN[s.sun.sign] == attr and attr != "sun":
            score += 1
            why.append(T.DOMINANT_WHY["sun_sign"])
        if cb.RULER_MODERN[s.moon.sign] == attr and attr != "moon":
            score += 1
            why.append(T.DOMINANT_WHY["moon_sign"])
        if counts[attr]:
            score += 0.5 * counts[attr]
            n = counts[attr]
            why.append(T.DOMINANT_WHY["aspects"].format(n=count_word(n) if n < 11 else n, s="" if n == 1 else "s"))
        if best is None or score > best[0]:
            best = (score, attr, why)
    _, attr, why = best
    p = getattr(s, attr)
    meaning, image = T.DOMINANT_TEXT[attr]
    lead = T.DOMINANT_LEAD if why else T.DOMINANT_LEAD_PLAIN     # the Sun or Moon by weight alone: nothing to name
    paras = [lead.format(name=nm(attr), core=T.PLANET_CORE[attr], why=and_list(why) if why else ""),
             meaning + " " + T.DOMINANT_LIFE_LINE.format(life=T.DOMINANT_LIFE[attr])]
    steps = [(cap(T.STEP_DOMINANT.format(name=nm(attr))), T.DOMINANT_PRACTICE[attr] + ".")]
    title = T.DOMINANT_TITLE.format(name=nm(attr), archetype=T.ARCHETYPE[attr])
    merged = next((f for f in angle_findings if f.get("attr") == attr), None)
    if merged:
        ang = merged["angle"]
        _where, short_where, ang_meaning = T.ANGLE_TEXT[ang]
        paras.append(ang_meaning + " " + T.ANGLE_PLANET[ang][attr])
        steps.append((f"{cap(nm(attr))} {short_where}", T.ANGLE_USE[ang]))
        title = T.DOMINANT_TITLE_ANGLE.format(name=nm(attr), short=short_where, archetype=T.ARCHETYPE[attr])
    h = cb.house_of(p)
    if h:
        paras.append(T.DOMINANT_ARENA.format(acts=acts_in_sign(attr, p.sign), h=nth(h), topic=T.HOUSE_TOPIC[h]))
        steps.append((T.STEP_IN_HOUSE.format(name=cap(nm(attr)), h=nth(h)), help_step(attr, h)))
    me = lib(attr)
    f = finding("dominant", 6, title, paras, steps, image, TB.DOMINANT_TEXT[attr][1], planets=[attr],
                why=[pos(s, attr)] + [T.WHY_FEATURE.format(text=w) for w in why]
                + [asp(a) for a in cb.major_aspects(aspects) if me in (a.p1_name, a.p2_name) and abs(a.orbit) <= 6]
                + [rule(T.RULE_DOMINANT)])
    f["attr"] = attr
    f["merged_angle"] = merged is not None
    if merged:
        f["weight"] = max(f["weight"], merged["weight"])
    return f


def chart_shape(s):
    lons = sorted((getattr(s, a).abs_pos % 360, a) for a in TEN)
    values = [v for v, _ in lons]
    gaps = [((values[(i + 1) % 10] - values[i]) % 360, i) for i in range(10)]
    biggest, after = max(gaps)
    span = 360 - biggest
    key, planet = None, None
    if span <= 120:
        key = "bundle"
    elif span <= 180:
        key = "bowl"
    else:
        for i, (lon, attr) in enumerate(lons):
            rest = [v for j, (v, _) in enumerate(lons) if j != i]
            rest_gaps = [(rest[(k + 1) % 9] - rest[k]) % 360 for k in range(9)]
            if 360 - max(rest_gaps) <= 180 and min(cb.arc(lon, v) for v in rest) >= 30:
                key, planet = "bucket", attr
                break
        if key is None:
            big = sorted(gaps, reverse=True)
            (g1, i1), (g2, i2) = big[0], big[1]
            group = (i2 - i1) % 10
            if g1 >= 60 and g2 >= 60 and 3 <= group <= 7:
                key = "seesaw"
            elif biggest >= 120:
                key = "locomotive"
            elif biggest <= 60 and len({getattr(s, a).sign for a in TEN}) >= 7:
                key = "splash"
    if key is None:
        return []
    title, label, text, image = T.CHART_SHAPES[key]
    if planet:
        text = text.format(planet=nm(planet), core=T.PLANET_CORE[planet])
        title = T.SHAPE_BUCKET_TITLE.format(title=title, planet=nm(planet))
    paras = [text]
    if key in ("bundle", "bowl", "locomotive"):
        lead = lons[(after + 1) % 10][1]
        extra = T.SHAPE_LEAD.format(planet=nm(lead), core=T.PLANET_CORE[lead])
        empty = cb.empty_houses(s, values[after], biggest)
        if empty:
            houses = ("las casas " if len(empty) > 1 else "la casa ") + and_list(nth(h) for h in empty)
            extra += " " + T.SHAPE_EMPTY.format(houses=houses, topics="; ".join(T.HOUSE_TOPIC[h] for h in empty))
        paras.append(extra)
    steps = [(label, T.SHAPE_STEP[key])]
    first, last = lons[(after + 1) % 10], lons[after]
    lines = [T.WHY_SPAN.format(deg=dg(span), a=short(first[1]), b=short(last[1])),
             T.WHY_GAP.format(deg=dg(biggest))]
    if planet:
        lines += [pos(s, planet), T.WHY_HANDLE.format(
            a=short(planet), deg=dg(min(cb.arc(getattr(s, planet).abs_pos, v_) for v_, a_ in lons if a_ != planet)))]
    if key in ("bundle", "bowl", "locomotive"):
        lines.append(T.WHY_LEADING.format(a=short(lons[(after + 1) % 10][1])))
    lines.append(rule(T.RULE_SHAPE[key]))
    return [finding("shape", 4, title, paras, steps, image, TB.CHART_SHAPES[key][2],
                    planets=[planet] if planet else [], why=lines)]


# ------------------------------------------------------------------ aspect patterns

def at(s, p):
    sign, house = cb.point_sign(s, p), cb.point_house(s, p)
    if sign is None:
        return ""
    return f" ({loc(sign)})" if p in cb.FIXED_HOUSE or not house else f" ({loc(sign)}, casa {house})"


def swing(s, a, b):
    ha, hb = cb.point_house(s, a), cb.point_house(s, b)
    A, B = cap(nm(a)) + at(s, a), nm(b) + at(s, b)
    if ha and hb and ha != hb:
        return T.SWING.format(a=A, b=B, area_a=T.HOUSE_AREA[ha], area_b=T.HOUSE_AREA[hb])
    return T.SWING_PLAIN.format(a=A, b=B)


def swing_short(s, a, b):
    ha, hb = cb.point_house(s, a), cb.point_house(s, b)
    if ha and hb and ha != hb:
        return T.SWING_SHORT.format(area_a=T.HOUSE_AREA[ha], area_b=T.HOUSE_AREA[hb])
    return T.SWING_SHORT_PLAIN


def tsquare_text(s, a, b, c):
    paras = [T.TSQUARE_LEAD.format(a=nm(a) + at(s, a), b=nm(b) + at(s, b), c=nm(c) + at(s, c)) + " "
             + T.TSQUARE_NEEDS.format(need_a=T.NEED[a], need_b=T.NEED[b], c=nm(c), need_c=T.NEED[c])]
    hc = cb.point_house(s, c)
    where = T.TSQUARE_OUT_WHERE.format(area=T.HOUSE_AREA[hc]) if hc else ""
    paras.append(swing_short(s, a, b) + " " + T.TSQUARE_OUT.format(where=where) + " "
                 + T.TSQUARE_APEX.format(stress=T.STRESS[c]))
    cross = cb.common_cross(s, (a, b, c))
    paras.append((T.CROSS_STYLE[cross] + " " if cross else "") + T.TSQUARE_MATURE.format(mature=T.MATURE[c]))
    steps = []
    apex = getattr(s, cb.POINT_ATTR.get(c, ""), None)
    if apex is not None and hasattr(s, "first_house"):
        release = (apex.abs_pos + 180) % 360
        house = cb.house_of_longitude(s, release)
        if house:
            sign = it.SIGN_ORDER[int(release // 30)]
            paras.append(T.TSQUARE_RELEASE.format(h=nth(house), topic=T.HOUSE_TOPIC[house], sign=L.SIGN_NAME[sign]))
            steps.append((T.STEP_RELEASE_HOUSE.format(h=nth(house)),
                          T.STEP_RELEASE_HOUSE_TEXT.format(text=T.RELEASE_HOUSE[house])))
            steps.append((T.STEP_RELEASE_SIGN.format(sign=L.SIGN_NAME[sign]),
                          T.STEP_RELEASE_SIGN_TEXT.format(text=T.RELEASE_SIGN[sign])))
    steps.append((T.STEP_APEX.format(c=cap(nm(c))), T.STEP[c] + "."))
    ha, hb = cb.point_house(s, a), cb.point_house(s, b)
    if ha and hb and ha != hb:
        steps.append((T.STEP_SWING.format(a=cap(nm(a)), b=nm(b)), T.SWING_STEP))
    return paras, steps


def cross_text(s, a, b, c, d):
    names = and_list(nm(x) for x in sorted({a, b, c, d}, key=cb.CORE.index))
    paras = [T.CROSS_LEAD.format(names=names)]
    for nth_, (x, y) in zip(T.CROSS_PAIR_NTH, ((a, b), (c, d))):
        paras.append(T.CROSS_PAIR.format(nth=nth_, need_a=T.NEED[x], need_b=T.NEED[y], swing=swing(s, x, y)))
    cross = cb.common_cross(s, (a, b, c, d))
    paras.append((T.CROSS_STYLE[cross] + " " if cross else "") + T.CROSS_STRESS)
    return paras, [(T.CROSS_STEP_LABEL, T.CROSS_STEP)]


def trine_text(s, a, b, c, element):
    theme = T.ELEMENT_TRINE[element] if element else T.TRINE_MIXED
    links = and_list(f"{nm(p)}{at(s, p)}" for p in (a, b, c))
    paras = [T.TRINE_LEAD.format(links=links, theme=theme)]
    houses = []
    for p in (a, b, c):
        h = cb.point_house(s, p)
        if h and h not in houses:
            houses.append(h)
    second = T.TRINE_AREAS.format(areas="; ".join(T.HOUSE_AREA[h] for h in houses)) if len(houses) >= 2 else ""
    paras.append(second + T.TRINE_TRAP)
    return paras, [(T.TRINE_STEP_LABEL, T.TRINE_STEP[element or "mixed"] + ".")]


def kite_text(s, ds):
    houses = []
    for x in ds:
        h = cb.point_house(s, x)
        if h and h not in houses:
            houses.append(h)
    where = T.KITE_WHERE.format(areas="; ".join(T.HOUSE_AREA[h] for h in houses)) if houses else ""
    if len(ds) == 1:
        first = T.KITE_LEAD.format(d=nm(ds[0]) + at(s, ds[0])) + " " + T.KITE_NEED.format(need=T.NEED[ds[0]])
        return [first + where], [(T.KITE_STEP_LABEL, T.KITE_STEP)]
    places = {at(s, x) for x in ds}
    if len(places) == 1:
        listed = and_list(nm(x) for x in ds) + places.pop()
    else:
        listed = and_list(nm(x) + at(s, x) for x in ds)
    needs = "; ".join(T.NEED[x] for x in ds)
    first = (T.KITE_LEAD_MANY.format(n=count_word(len(ds)), ds=listed) + " " + T.KITE_NEED_MANY.format(needs=needs))
    return [first + where], [(T.KITE_STEP_LABEL, T.KITE_STEP_MANY)]


def figure_why(s, aspects, points, text):
    return ([pos(s, p) for p in points] + among(cb.major_aspects(aspects), points)
            + [rule(text + T.RULE_FIGURE_TAIL)])


def patterns(s, aspects):
    kinds = {}
    for a in cb.major_aspects(aspects):
        kinds[frozenset((a.p1_name, a.p2_name))] = a.aspect

    def is_(x, y, kind):
        return kinds.get(frozenset((x, y))) == kind

    points = [p for p in cb.CORE if any(p in pair for pair in kinds)]
    out, crosses = [], []
    oppositions = [tuple(sorted(pair, key=cb.CORE.index)) for pair, k in kinds.items() if k == "opposition"]
    for (a, b), (c, d) in combinations(oppositions, 2):
        if len({a, b, c, d}) == 4 and all(is_(x, y, "square") for x in (a, b) for y in (c, d)):
            crosses.append({a, b, c, d})
            names = ", ".join(short(x) for x in sorted({a, b, c, d}, key=cb.CORE.index))
            paras, steps = cross_text(s, a, b, c, d)
            out.append(finding("cross", 6, T.CROSS_TITLE.format(names=names), paras, steps, T.PATTERN_IMAGE["cross"],
                               TB.PATTERN_IMAGE["cross"], planets=[x.lower() for x in (a, b, c, d)],
                               why=figure_why(s, aspects, (a, b, c, d), T.RULE_CROSS)))
    for a, b in oppositions:
        for c in points:
            if c in (a, b) or not (is_(a, c, "square") and is_(b, c, "square")):
                continue
            if any({a, b, c} <= cross for cross in crosses):
                continue
            paras, steps = tsquare_text(s, a, b, c)
            out.append(finding("tsquare", 5, T.TSQUARE_TITLE.format(a=short_the(a), b=short_the(b), c=short_the(c)), paras, steps,
                               T.PATTERN_IMAGE["tsquare"], TB.PATTERN_IMAGE["tsquare"],
                               planets=[x.lower() for x in (a, b, c)],
                               why=figure_why(s, aspects, (a, b, c), T.RULE_TSQUARE)))
    for a, b, c in combinations(points, 3):
        if is_(a, b, "trine") and is_(b, c, "trine") and is_(a, c, "trine"):
            signs = [cb.point_sign(s, x) for x in (a, b, c)]
            elements = {it.ELEMENT[x] for x in signs if x}
            element = elements.pop() if len(elements) == 1 and None not in signs else None
            names = ", ".join(short(x) for x in (a, b, c))
            kites = [d for d in points if d not in (a, b, c) and any(
                is_(d, v_, "opposition") and all(is_(d, w, "sextile") for w in (a, b, c) if w != v_)
                for v_ in (a, b, c))]
            paras, steps = trine_text(s, a, b, c, element)
            out.append(finding("gtrine", 5, T.TRINE_TITLE.format(names=names), paras, steps,
                               T.PATTERN_IMAGE["gtrine"], TB.PATTERN_IMAGE["gtrine"],
                               planets=[x.lower() for x in (a, b, c)],
                               why=figure_why(s, aspects, (a, b, c), T.RULE_TRINE)))
            if kites:
                paras, steps = kite_text(s, kites)
                tails = and_list(short(d) for d in kites)
                title = (T.KITE_TITLE if len(kites) == 1 else T.KITE_TITLE_MANY).format(names=names, tails=tails)
                out.append(finding("kite", 5.5, title, paras, steps, T.PATTERN_IMAGE["kite"], TB.PATTERN_IMAGE["kite"],
                                   planets=[x.lower() for x in (a, b, c, *kites)],
                                   why=figure_why(s, aspects, (a, b, c, *kites), T.RULE_KITE)))
    return out


def yods(s, aspects):
    planets = [a.capitalize() for a in TEN]
    out = []
    for a_ in cb.major_aspects(aspects):
        if a_.aspect != "sextile" or a_.p1_name not in planets or a_.p2_name not in planets:
            continue
        a, b = sorted((a_.p1_name, a_.p2_name), key=cb.CORE.index)
        for c in planets:
            if c in (a, b) or not (cb.is_quincunx(s, a, c) and cb.is_quincunx(s, b, c)):
                continue
            hc = cb.point_house(s, c)
            where = T.YOD_WHERE.format(area=T.HOUSE_AREA[hc]) if hc else ""
            paras = [T.YOD_LEAD.format(c=nm(c) + at(s, c), need=T.NEED[c]) + " "
                     + T.YOD_INTRO.format(a=cap(nm(a)) + at(s, a), b=nm(b) + at(s, b), c=nm(c)) + where,
                     T.YOD_STRESS.format(stress=T.STRESS[c], mature=T.MATURE[c])]
            out.append(finding("yod", 5, T.YOD_TITLE.format(a=short(a), b=short(b), c=short(c)), paras,
                               [(T.STEP_YOD.format(c=cap(nm(c))), T.STEP[c] + ".")], T.PATTERN_IMAGE["yod"],
                               TB.PATTERN_IMAGE["yod"], planets=[x.lower() for x in (a, b, c)],
                               why=[pos(s, x) for x in (a, b, c)] + [asp(a_)]
                               + [T.WHY_QUINCUNX.format(a=short(x), b=short(c), deg=(
                                   dg(cb.arc(cb.point_longitude(s, x), cb.point_longitude(s, c)))))
                                  for x in (a, b)]
                               + [rule(T.RULE_YOD.format(orb=f"{cb.QUINCUNX_ORB:.0f}"))]))
    return out


def receptions(s):
    out, seen = [], set()
    for rulers in (cb.RULER_MODERN, cb.RULER_TRADITIONAL):
        for a, b in combinations(TEN, 2):
            if {a, b} in [set(x) for x in seen]:
                continue
            if rulers[getattr(s, a).sign] == b and rulers[getattr(s, b).sign] == a:
                seen.add((a, b))
                paras = [cap(T.RECEPTION_LEAD.format(a=nm(a), b=nm(b), ta=T.PLANET_CORE[a], tb=T.PLANET_CORE[b],
                                                     la=loc(getattr(s, a).sign), lb=loc(getattr(s, b).sign)))]
                steps = []
                ha, hb = cb.house_of(getattr(s, a)), cb.house_of(getattr(s, b))
                if ha and hb and ha != hb:
                    paras.append(cap(T.RECEPTION_WHERE.format(a=nm(a), b=nm(b), ha=nth(ha), hb=nth(hb),
                                                              ta=T.HOUSE_TOPIC[ha], tb=T.HOUSE_TOPIC[hb])))
                    steps = [(T.STEP_RECEPTION.format(h=nth(ha)), T.RECEPTION_STEP.format(area=T.HOUSE_AREA[hb])),
                             (T.STEP_RECEPTION.format(h=nth(hb)), T.RECEPTION_STEP.format(area=T.HOUSE_AREA[ha]))]
                elif ha and ha == hb:
                    paras.append(T.RECEPTION_SAME.format(h=nth(ha), t=T.HOUSE_TOPIC[ha]))
                    steps = [(T.STEP_RECEPTION_SAME.format(h=nth(ha)),
                              T.RECEPTION_SAME_STEP.format(ta=T.PLANET_CORE[a], tb=T.PLANET_CORE[b]))]
                trad = rulers is cb.RULER_TRADITIONAL
                out.append(finding("reception", 3.5, T.RECEPTION_TITLE.format(a=short(a), b=short(b)), paras, steps,
                                   T.PATTERN_IMAGE["reception"], TB.PATTERN_IMAGE["reception"], planets=[a, b],
                                   why=[pos(s, a), pos(s, b),
                                        ruler_line(getattr(s, a).sign, b,
                                                   trad and cb.RULER_MODERN[getattr(s, a).sign] != b),
                                        ruler_line(getattr(s, b).sign, a,
                                                   trad and cb.RULER_MODERN[getattr(s, b).sign] != a),
                                        rule(T.RULE_RECEPTION)]))
    return out


def signs_sentence(s, p1, p2):
    pts = [p for p in (p1, p2) if p not in it.SLOW and cb.point_sign(s, p) in T.SIGN_STYLE and p in T.ACT]
    if not pts:
        return ""
    signs = [cb.point_sign(s, p) for p in pts]
    if len(pts) == 2 and signs[0] == signs[1]:
        return T.SAME_SIGN.format(loc=loc(signs[0]), style=T.SIGN_STYLE[signs[0]])
    said = [f"{nm(p)} {loc(x)} {T.ACT[p]} {T.SIGN_STYLE[x]}" for p, x in zip(pts, signs)]
    return cap(", mientras que ".join(said)) + "."


def tightest(aspects, s=None):
    candidates = [a for a in cb.major_aspects(aspects) if not {a.p1_name, a.p2_name} <= cb.OUTER]
    if not candidates:
        return []
    a = min(candidates, key=lambda x: abs(x.orbit))
    if abs(a.orbit) > cb.TIGHT_ORB:
        return []
    import es_aspects                  # тут: es_aspects імпортує цей модуль
    pair = es_aspects.pair_text(a.p1_name, a.aspect, a.p2_name)        # як chart_base: власний текст пари
    paras = [" ".join(x for x in (T.TIGHT_LEAD, pair, signs_sentence(s, a.p1_name, a.p2_name) if s is not None else "",
                                  T.TIGHT_MORE if LINK_ASPECTS else "") if x)]
    title = T.TIGHT_TITLE.format(a=short(a.p1_name), aspect=T.ASPECT_NAME[a.aspect], b=short(a.p2_name),
                                 orb=deg(abs(a.orbit)))
    return [finding("tight", 4.5 if abs(a.orbit) <= 0.5 else 4, title, paras, [], T.PATTERN_IMAGE["tight"],
                    TB.PATTERN_IMAGE["tight"], planets=[a.p1_name.lower(), a.p2_name.lower()],
                    why=[asp(a)] + ([pos(s, a.p1_name), pos(s, a.p2_name)] if s is not None else [])
                    + [rule(T.RULE_TIGHT.format(orb=f"{cb.TIGHT_ORB:.0f}"))],
                    **({"links": [{"text": T.ASPECTS_QUOTED, "step": T.ASPECTS_STEP,
                                   "key": it.aspect_key(a.p1_name, a.aspect, a.p2_name)}]} if LINK_ASPECTS else {}))]


def elements(s):
    b = it.balance(s)
    out = []
    in_element = {e: [a for a in TEN if it.ELEMENT[getattr(s, a).sign] == e] for e in b["elements"]}
    paras, steps, titles, planets = [], [], [], []
    weight, image, image_key = 0, None, None
    for e, n in sorted(b["elements"].items(), key=lambda kv: -kv[1]):
        if n >= 5:
            meaning, image = T.ELEMENT_DOMINANT[e]
            image_key = TB.ELEMENT_DOMINANT[e][1]
            paras.append(T.ELEMENT_LEAD.format(N=cap(count_word(n)), e=T.ELEMENT[e],
                                               names=and_list(nm(a) for a in in_element[e]), meaning=meaning))
            steps.append((T.STEP_ELEMENT_DOM.format(e=T.ELEMENT[e]), T.ELEMENT_DOM_STEP[e]))
            titles.append(T.ELEMENT_T_DOMINANT.format(e=T.ELEMENT[e]))
            weight = 4
    for e, n in b["elements"].items():
        if n == 0:
            paras.append(T.ELEMENT_NONE.format(text=T.ELEMENT_MISSING[e]))
            steps.append((T.STEP_ELEMENT_NONE.format(e=T.ELEMENT[e]), T.ELEMENT_FEED_STEP.format(feed=T.ELEMENT_FEED[e])))
            titles.append(T.ELEMENT_T_NONE.format(e=T.ELEMENT[e]))
            weight = max(weight, 4)
            if image is None:
                image, image_key = T.ELEMENT_MISSING_IMAGE[e], TB.ELEMENT_MISSING_IMAGE[e]
    singles = [(e, in_element[e][0]) for e, n in b["elements"].items() if n == 1]
    for e, attr in singles:
        p = getattr(s, attr)
        h = cb.house_of(p)
        paras.append(T.ELEMENT_SINGLE.format(E=cap(T.ELEMENT_THE[e]), planet=nm(attr), loc=loc(p.sign),
                                             house=T.ELEMENT_SINGLE_HOUSE.format(h=nth(h)) if h else "",
                                             trine=T.ELEMENT_TRINE[e],
                                             scene=T.ELEMENT_SINGLE_SCENE.format(scene=T.HOUSE_SCENE[h]) if h else ""))
        steps.append((T.STEP_ELEMENT_ONE.format(E=cap(T.ELEMENT_THE[e]), planet=nm(attr)),
                      T.ELEMENT_FEED_STEP.format(feed=T.ELEMENT_FEED[e])))
        planets.append(attr)
        weight = max(weight, 3)
        if image is None:
            image, image_key = T.SINGLETON_IMAGE, TB.PATTERN_IMAGE["singleton"]
    if len(singles) == 1:
        titles.append(T.ELEMENT_T_ONE.format(e=T.ELEMENT[singles[0][0]], planet=nm(singles[0][1])))
    elif singles:
        titles.append(T.ELEMENT_T_SINGLES.format(es=and_list(T.ELEMENT[e] for e, _ in singles)))
    if paras:
        moderate = [e for e, n in b["elements"].items() if 2 <= n <= 4]
        for e in moderate:
            n = b["elements"][e]
            names = by_sign(s, in_element[e])
            paras.append(T.ELEMENT_MODERATE_LEAD.format(E=cap(T.ELEMENT_THE[e]), n=count_word(n), s="s" if n > 1 else "",
                                                        names=names) + " "
                         + T.ELEMENT_MODERATE[e] + (" " + T.ELEMENT_MODERATE_TAIL if len(moderate) == 1 else ""))
        if moderate:
            titles.append(T.ELEMENT_T_MODERATE.format(es=and_list(T.ELEMENT[e] for e in moderate)))
        if LINK_BALANCE:                              # як chart_base: ART.ELEMENT_BALANCE_NOTE
            import texts_balance_es as TBE
            paras[-1] += " " + TBE.BALANCE_NOTE
        kind = "element" if any(n >= 5 for n in b["elements"].values()) else (
            "element_missing" if 0 in b["elements"].values() else "singleton")
        out.append(finding(kind, weight, T.ELEMENTS_TITLE.format(parts="; ".join(titles)), paras, steps, image,
                           image_key, planets=planets,
                           why=[count_line(cap(T.ELEMENT[e]), in_element[e], s) for e in b["elements"]]
                           + [rule(T.RULE_ELEMENTS)]))
        if LINK_BALANCE:
            out[-1]["links"] = [{"text": TBE.BALANCE_QUOTED, "step": TBE.TITLE, "key": None}]
    top = max(b["modalities"].values())
    leaders = [m for m, n in b["modalities"].items() if n == top]
    if len(leaders) == 1 and top >= 5:
        m = leaders[0]
        meaning, image = T.MODALITY_DEEP[m]
        members = [a for a in TEN if it.MODALITY[getattr(s, a).sign] == m]
        paras = [T.MODALITY_LEAD.format(N=cap(count_word(top)), adj=T.MODALITY[m], names=and_list(nm(a) for a in members),
                                        meaning=meaning)]
        out.append(finding("modality", 2, T.MODALITY_TITLE.format(adj=T.MODALITY[m], n=top), paras,
                           [(T.STEP_MODALITY.format(adj=T.MODALITY[m], Adj=cap(T.MODALITY[m])), T.MODALITY_PRACTICE[m])], image,
                           TB.MODALITY_DEEP[m][1],
                           why=[count_line(cap(T.MODALITY[x]), [a for a in TEN if it.MODALITY[getattr(s, a).sign] == x], s)
                                for x in b["modalities"]] + [rule(T.RULE_MODALITY)]))
    return out


def hemispheres(s):
    out = []
    for key, n in cb.hemisphere_counts(s).items():
        if n >= cb.HEMISPHERE_MAJORITY:
            title, text = T.HEMISPHERE_TEXT[key]
            members = [a for a in TEN if cb.house_of(getattr(s, a)) in cb.HEMISPHERE_HOUSES[key]]
            paras = [T.HEMISPHERE_LEAD.format(N=cap(count_word(n)), where=T.HEMISPHERE_WHERE[key],
                                              names=and_list(nm(a) for a in members), text=text)]
            out.append(finding("hemisphere", 3.5, T.HEMISPHERE_TITLE.format(title=title, n=n), paras,
                               [(title, T.HEMISPHERE_PRACTICE[key])], T.HEMISPHERE_IMAGE[key], TB.HEMISPHERE_IMAGE[key],
                               why=[houses_line(title, members, s),
                                    rule(T.RULE_HEMISPHERE.format(n=cb.HEMISPHERE_MAJORITY,
                                                                  where=T.HEMISPHERE_RULE[key]))]))
    return out


def lunar_phase(s):
    angle = (s.moon.abs_pos - s.sun.abs_pos) % 360
    index = int(angle // 45)
    title, text = T.LUNAR_PHASES[index]
    paras = [T.PHASE_LEAD.format(angle=f"{angle:.0f}", phase=T.PHASE_NAMES[index], text=text)]
    if s.sun.sign == s.moon.sign:
        paras.append(T.PHASE_SAME_SIGN.format(loc=loc(s.sun.sign)))
    else:
        def where(p):
            h = cb.house_of(p)
            return loc(p.sign) + (f", en la casa {h}" if h else "")
        paras[0] += " " + T.PHASE_DATA.format(sun=where(s.sun), moon=where(s.moon))
    return [finding("phase", 3.5 if index in (0, 4) else 3, title, paras,
                    [(T.STEP_PHASE, T.LUNAR_PRACTICE[index])], T.LUNAR_IMAGES[index], TB.LUNAR_IMAGES[index],
                    planets=["sun", "moon"],
                    why=[pos(s, "sun"), pos(s, "moon"), T.WHY_PHASE.format(deg=dg(angle)),
                         rule(T.RULE_PHASE.format(a=index * 45, b=index * 45 + 45))])]


def unaspected(aspects, s=None):
    linked = {n for a in cb.major_aspects(aspects) for n in (a.p1_name, a.p2_name)}
    out = []
    for attr in TEN:
        if lib(attr) in linked:
            continue
        paras = [T.UNASPECTED_LEAD.format(name=cap(nm(attr)), core=T.PLANET_CORE[attr], text=T.UNASPECTED_TEXT[attr])]
        p = getattr(s, attr, None) if s is not None else None
        h = cb.house_of(p) if p is not None else None
        if h:
            paras.append(T.UNASPECTED_WHERE.format(loc=loc(p.sign), house=f", casa {h}", scene=T.HOUSE_SCENE[h]))
        out.append(finding("unaspected", 4, T.UNASPECTED_TITLE.format(name=nm(attr)), paras,
                           [(cap(T.STEP_UNASPECTED.format(name=nm(attr))), T.UNASPECTED_PRACTICE[attr])],
                           T.UNASPECTED_IMAGE, TB.UNASPECTED_IMAGE, planets=[attr],
                           why=([pos(s, attr)] if s is not None else []) + [rule(T.RULE_UNASPECTED)]))
    return out


def retro_personal(s):
    retro = [a for a in ("mercury", "venus", "mars") if getattr(s, a).retrograde]
    if not retro:
        return []
    names = and_list(nm(a) for a in retro)
    many = len(retro) > 1
    paras = [T.RETRO_LEAD.format(names=names, are=T.RETRO_ARE[many], they=T.RETRO_THEY[many]),
             " ".join(T.RETRO_PLANET[a] for a in retro)]
    return [finding("retro", 1, T.RETRO_TITLE.format(names=names), paras, [(T.STEP_RETRO, T.RETRO_PRACTICE)],
                    T.RETRO_IMAGE, TB.RETRO_IMAGE, why=[pos(s, a) for a in retro] + [rule(T.RULE_RETRO)])]


def findings(subject, aspects):
    """Усі пункти, найважчі першими — той самий список і порядок, що chart_base.build_base."""
    no_time = getattr(subject, "no_time", False)
    angle_findings = [] if no_time else angles(subject)
    dom = dominant(subject, aspects, angle_findings)
    if dom.get("merged_angle"):
        angle_findings = [f for f in angle_findings if f.get("attr") != dom["attr"]]
    out = (stelliums(subject) + angle_findings + [dom] + ([] if no_time else [chart_ruler(subject)])
           + chart_shape(subject) + patterns(subject, aspects) + yods(subject, aspects) + receptions(subject)
           + tightest(aspects, subject) + elements(subject) + hemispheres(subject) + lunar_phase(subject)
           + unaspected(aspects, subject) + retro_personal(subject))
    out.sort(key=lambda f: -f["weight"])
    return out


def section(subject, aspects):
    items = [{"title": f["title"], "text": f["text"], "image": f["image"], "image_key": f["image_key"],
              "image_label": IMAGE_LABEL,
              "paragraphs": f["paragraphs"], "steps": f["steps"], "why": f["why"],
              **({"links": f["links"]} if f.get("links") else {})}
             for f in findings(subject, aspects)]
    return {"title": T.TITLE, "intro": T.INTRO, "show_first": cb.SHOW_FIRST, "items": items}
