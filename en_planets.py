"""«Planets in signs and houses» in English (stage 4, part 4, 21.12.2026): mirrors interpret.planets_reading.

The facts come from the same functions the Ukrainian step uses: the house (interpret._house_number), dignity
(interpret.dignity), the closest aspect up to 6° (interpret.tightest) and the houses a planet rules (the sign on each
cusp and chart_base's rulers). So both languages name the same aspect, the same houses and the same dignity; only
the words are English (texts_planets_en). The order of the sentences is the Ukrainian one: sign → house → dignity →
retrograde → closest aspect → houses ruled → «In practice».
"""
import en_big3 as E3
import en_base as EB
import interpret as it
import texts_base_en as TB
import texts_planets_en as T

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
    return T.TIGHT_LINE.format(Whose=T.WHOSE.get(attr, T.NAME[attr] + "'s"), a=T.ARTICLE.get(aspect, "a"),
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
                       f"orb {EB.orb_text(a.orbit)}")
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
    return {"title": title, "text": " ".join(parts), "why": why(subject, attr, point, aspects),
            "key": f"point-{attr}"}


def items(subject, aspects):
    return [x for x in (item(subject, a, aspects) for a in ORDER) if x]


def section(subject, aspects):
    return {"title": T.TITLE, "intro": T.INTRO, "items": items(subject, aspects)}
