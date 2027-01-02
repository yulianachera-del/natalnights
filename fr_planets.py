"""«Planètes en signes et en maisons» французькою (етап 4 французької версії, частина 4, 02.01.2027): дзеркало es_planets.

Факти — з тих самих функцій, що й український крок: дім (interpret._house_number), гідність (interpret.dignity),
найтісніший аспект до 6° (interpret.tightest) і доми, якими планета управляє (знак на куспіді й управителі
chart_base). Тож усі мови називають той самий аспект, ті самі доми й ту саму гідність; французькі лише слова
(texts_planets_fr). Порядок речень — український: знак → дім → гідність → ретроградність → найтісніший аспект →
доми правління → «En pratique».
"""
import fr_big3 as E3
import fr_base as EB
import interpret as it
import texts_base_fr as TB
import texts_planets_fr as T

ORDER = ["mercury", "venus", "mars", "jupiter", "saturn", "uranus", "neptune", "pluto", "mean_north_lunar_node",
         "chiron", "mean_lilith"]


def lower_first(text):
    return text[:1].lower() + text[1:]


def house_sentence(attr, house):
    if attr in T.HOUSE_IN:
        return T.HOUSE_LINE.format(nth=EB.nth(house), text=T.HOUSE_IN[attr][house])
    return T.HOUSE_AREA_LINE.format(nth=EB.nth(house), area=TB.HOUSE_AREA[house])


def tight_sentence(attr, aspects):
    found = it.tightest(attr, aspects)
    if not found:
        return ""
    other, aspect, nature, orb = found
    return T.TIGHT_LINE.format(whose=T.WHOSE.get(attr, "de " + T.NAME[attr]), a=T.ARTICLE.get(aspect, "un"),
                               label=TB.ASPECT_NAME[aspect], other=E3.other_name(other), orb=E3.orb(orb),
                               tail=T.TIGHT_TAIL[nature])


def ruled(subject, attr):
    """[(house, traditional)] — as interpret.rules_sentence: the sign on the cusp and its modern or traditional ruler."""
    from chart_base import RULER_MODERN, RULER_TRADITIONAL
    out = []
    for h in range(1, 13):
        sign = getattr(getattr(subject, f"{it.nc.HOUSE_ATTRS[h - 1]}_house", None), "sign", None)
        if sign is None:
            return []
        if RULER_MODERN[sign] == attr:
            out.append((h, False))
        elif RULER_TRADITIONAL[sign] == attr:
            out.append((h, True))
    return out


def rules_sentence(subject, attr):
    houses = ruled(subject, attr)
    if not houses:
        return ""
    name = T.NAME[attr]
    if len(houses) == 1:
        h, trad = houses[0]
        topic = TB.HOUSE_TOPIC[h] + (f", {T.RULES_TRADITION}" if trad else "")
        return T.RULES_ONE.format(planet=name, nth=EB.nth(h), topic=topic)
    parts = [f"{EB.nth(h)} ({TB.HOUSE_TOPIC[h]}" + (f", {T.RULES_TRADITION})" if trad else ")") for h, trad in houses]
    return T.RULES_MANY.format(planet=name, houses=EB.and_list(parts))


def concrete_parts(subject, attr, house, aspects):
    parts = [tight_sentence(attr, aspects)]
    if attr in T.HOUSE_STEP:
        parts.append(rules_sentence(subject, attr))
        if house:
            parts.append(T.PRACTICE.format(step=T.HOUSE_STEP[attr][house]))
    elif attr in T.POINT_LIFE and house:
        parts.append(EB.cap(T.POINT_LIFE[attr].format(scene=TB.HOUSE_SCENE[house])) + ".")
        parts.append(T.PRACTICE.format(step=T.POINT_STEP[attr]))
    return [p for p in parts if p]


def why(subject, attr, point, aspects):
    """As interpret.planet_why: position, dignity, the closest aspect, the cusps and rulers of the houses it rules."""
    out = [E3.position_line(subject, attr)]
    dig = it.dignity(attr, point.sign)
    if dig:
        out.append(T.WHY_DIGNITY.format(d=T.DIGNITY_NAME[dig]))
    found = it.tightest(attr, aspects)
    if found:
        a = it.W.find_aspect(aspects or [], it.lib_name(attr), found[1], found[0])
        if a:
            out.append(f"{E3.short_name(a.p1_name)} — {TB.ASPECT_NAME[a.aspect]} — {E3.short_name(a.p2_name)}, "
                       f"orbe {EB.orb_text(a.orbit)}")
    if attr in T.HOUSE_STEP:
        for h, trad in ruled(subject, attr):
            sign = getattr(subject, f"{it.nc.HOUSE_ATTRS[h - 1]}_house").sign
            out += [EB.cusp(subject, h), EB.ruler_line(sign, attr, trad)]
    out.append(EB.rule(T.RULE))
    return it.W.dedupe(out)


def item(subject, attr, aspects):
    point = getattr(subject, attr, None)
    if point is None:
        return None
    house = it._house_number(point)
    if attr in T.PLANET_IN:
        parts = [T.PLANET_IN[attr][point.sign]]
    else:
        parts = [T.ABOUT[attr], T.SIGN_LINE.format(Loc=EB.cap(EB.loc(point.sign)), style=TB.SIGN_STYLE[point.sign])]
        if attr in it.GENERATIONAL:
            parts.append(T.GENERATIONAL_NOTE)
    if house:
        parts.append(house_sentence(attr, house))
    dig = it.dignity(attr, point.sign)
    if dig:
        parts.append(TB.DIGNITY_TEXT[dig])
    if getattr(point, "retrograde", False) and attr in it.TEN:
        parts.append(T.RETRO_NOTE)
    parts += concrete_parts(subject, attr, house, aspects)
    title = (T.ITEM_TITLE_HOUSE if house else T.ITEM_TITLE).format(name=T.NAME[attr], loc=EB.loc(point.sign),
                                                                   nth=EB.nth(house) if house else "")
    return {"title": title, "text": EB.de(" ".join(parts)), "why": why(subject, attr, point, aspects),
            "key": f"point-{attr}"}


def items(subject, aspects):
    return [x for x in (item(subject, a, aspects) for a in ORDER) if x]


def section(subject, aspects):
    return {"title": T.TITLE, "intro": T.INTRO, "items": items(subject, aspects)}
