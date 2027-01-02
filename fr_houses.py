"""«Les maisons de votre thème» французькою (етап 4 французької версії, частина 5, 02.01.2027): дзеркало es_houses.

Факти — з тих самих функцій, що й український крок (houses.cusp_sign, planets_in_house, intercepted_signs,
house_level; управителі chart_base; interpret._house_number), тож усі мови називають той самий знак, планети,
перехоплені знаки, управителів і сильні доми; французькі лише слова (texts_houses_fr). Порядок абзаців український:
про дім (лише «Complet»; у «Bref» — перше речення) → знак на куспіді (+ перехоплені) → планети → управитель; далі
«Ce qui aide»: куспід, кожна планета, дім управителя. Перелік планет — через «;» («le Soleil en Gémeaux apporte … ; Mercure,
… ; et Vénus, …»), бо в кожній частині вже є кома.
"""
import fr_base as EB
import fr_big3 as E3
import houses as H
import interpret as it
import texts_base_fr as TB
import texts_houses_fr as T
import texts_library_fr as L
from chart_base import RULER_MODERN, RULER_TRADITIONAL


def the(sign):
    """«la Balance»: знак з артиклем — усередині речення."""
    return TB.SIGN_THE[sign]


PLURAL = ("Gem", "Pis")         # «les Gémeaux», «les Poissons» — дієслово в множині


def cusp_name(sign):
    """«le signe de la cuspide est le Lion», але «… est celui des Gémeaux»."""
    return "celui des " + L.SIGN_NAME[sign] if sign in PLURAL else the(sign)


def name(attr):
    return TB.POINT[EB.lib(attr)]


def ruler_text(house, ruler_house):
    texts = T.RULER_IN_HOUSE.get(house)
    if texts and ruler_house in texts:
        return texts[ruler_house]
    return T.RULER_FALLBACK.format(area=TB.HOUSE_AREA[ruler_house])


def first_sentence(text):
    head = text.split(". ", 1)[0]
    return head if head.endswith(".") else head + "."


def empty_short(subject, house):
    before = sum(1 for h in range(1, house) if not H.planets_in_house(subject, h))
    return T.EMPTY[before % len(T.EMPTY)]


def intercepted_text(subject, signs):
    info = []
    for sign in signs:
        ruler = RULER_MODERN[sign]
        r = getattr(subject, ruler)
        info.append(dict(sign=the(sign), style=TB.SIGN_STYLE[sign], planet=name(ruler),
                         sign_loc=EB.loc(r.sign), nth=EB.nth(it._house_number(r))))
    if len(info) != 2:                # one sign; three or more happen only at polar latitudes
        return " ".join(T.INTERCEPTED_LINE.format(**x) for x in info)
    a, b = info
    return T.INTERCEPTED_TWO.format(sign1=a["sign"], sign2=b["sign"], planet1=a["planet"], planet2=b["planet"],
                                    sign_loc1=a["sign_loc"], sign_loc2=b["sign_loc"], nth1=a["nth"], nth2=b["nth"])


def planets_adds(subject, inside, same):
    """«Le Soleil en Gémeaux apporte volonté… ; Mercure en Gémeaux, pensées et mots ; et Vénus …» (знак — раз, якщо
    спільний)."""
    parts = []
    for i, attr in enumerate(inside):
        loc = "" if same else " " + EB.loc(getattr(subject, attr).sign)
        if i == 0:
            parts.append(T.ADDS_FIRST.format(Planet=EB.cap(name(attr)), loc=loc, gift=TB.PLANET_GIFT[attr]))
        else:
            parts.append(T.ADDS_NEXT.format(planet=name(attr), loc=loc, gift=TB.PLANET_GIFT[attr]))
    return (parts[0] if len(parts) == 1 else "\u00a0; ".join(parts[:-1]) + "\u00a0; et " + parts[-1]) + "."


def planets_paragraph(subject, inside):
    signs = [getattr(subject, a).sign for a in inside]
    same = len(inside) > 1 and len(set(signs)) == 1
    if len(inside) == 1:
        a = inside[0]
        return T.PLANETS_ONE.format(planet=name(a), loc=EB.loc(signs[0]), gift=TB.PLANET_GIFT[a])
    if len(inside) >= H.MANY_PLANETS:
        lead = T.PLANETS_MANY.format(count=T.COUNT.get(len(inside), str(len(inside))))
        if same:
            lead += " " + T.PLANETS_MANY_SAME.format(loc=EB.loc(signs[0]))
        return lead + " " + planets_adds(subject, inside, same)
    lead = T.PLANETS_TWO_SAME.format(loc=EB.loc(signs[0])) if same else T.PLANETS_TWO
    return lead + " " + planets_adds(subject, inside, same)


def house_item(subject, house):
    sign = H.cusp_sign(subject, house)
    sign_name = L.SIGN_NAME[sign]
    life, practical = T.HOUSE_LIFE[house][it.ELEMENT[sign]]
    full_intro = T.HOUSE_ABOUT[house] + " " + T.CUSP_LINE.format(sign=cusp_name(sign), entry=T.HOUSE_ENTRY[house],
                                                                 style=TB.SIGN_STYLE[sign])
    cusp = (T.CUSP_DOT.format(sign=EB.cap(the(sign)), be="sont" if sign in PLURAL else "est", life=life) if ":" in life
            else T.CUSP.format(sign=EB.cap(the(sign)), life=life[:1].lower() + life[1:]))
    intercepted = H.intercepted_signs(subject, house)
    if intercepted:
        cusp += " " + intercepted_text(subject, intercepted)
    paragraphs = [full_intro, first_sentence(T.HOUSE_ABOUT[house]), cusp]
    modes = ["full", "short", ""]
    steps = [(T.STEP_CUSP.format(sign=sign_name), practical)]

    inside = H.planets_in_house(subject, house)
    paragraphs.append(planets_paragraph(subject, inside) if inside else empty_short(subject, house))
    modes.append("")
    for attr in inside:
        steps.append((T.STEP_PLANET.format(Planet=EB.cap(name(attr)), nth=EB.nth(house)), EB.help_step(attr, house)))

    modern, trad = RULER_MODERN[sign], RULER_TRADITIONAL[sign]
    p = getattr(subject, modern)
    p_house = it._house_number(p)
    if p_house == house:
        ruler_par = T.RULER_SAME.format(planet=name(modern), nth=EB.nth(p_house), text=ruler_text(house, p_house))
    else:
        ruler_par = T.RULER.format(planet=name(modern), sign_loc=EB.loc(p.sign), nth=EB.nth(p_house),
                                   text=ruler_text(house, p_house))
        if p_house:
            steps.append((T.STEP_RULER.format(nth=EB.nth(p_house)), EB.cap(T.RULER_STEP[p_house])))
    rulers = [modern]
    if trad != modern:
        q = getattr(subject, trad)
        q_house = it._house_number(q)
        if q_house == p_house:
            ruler_par += " " + T.RULER_TRAD_SAME.format(planet=name(trad), sign_loc=EB.loc(q.sign),
                                                        nth=EB.nth(q_house))
        else:
            ruler_par += " " + T.RULER_TRAD.format(planet=name(trad), sign_loc=EB.loc(q.sign), nth=EB.nth(q_house),
                                                   text=ruler_text(house, q_house))
        rulers.append(trad)
    paragraphs.append(ruler_par)
    modes.append("")

    steps = [(EB.de(k), EB.de(EB.cap(v))) for k, v in steps]
    paragraphs = [EB.de(x) for x in paragraphs]
    full = [x for x, m in zip(paragraphs, modes) if m != "short"]
    text = " ".join(full) + " " + TB.STEPS_TITLE + " " + " ".join(f"{k}\u00a0: {v}" for k, v in steps)
    why = [EB.cusp(subject, house), EB.cusp(subject, house % 12 + 1)]
    why += [T.WHY_INTERCEPTED.format(sign=L.SIGN_NAME[x]) for x in intercepted]
    why += [E3.position_line(subject, a) for a in inside] or [T.WHY_EMPTY]
    why += [EB.ruler_line(sign, modern), E3.position_line(subject, modern)]
    if trad != modern:
        why += [EB.ruler_line(sign, trad, True), E3.position_line(subject, trad)]
    why.append(EB.rule(T.RULE))
    return {"title": T.ITEM_TITLE.format(nth=EB.nth(house), sign=sign_name), "text": text,
            "paragraphs": paragraphs, "para_modes": modes, "steps": steps,
            "house": house, "sign": sign, "planets": inside, "rulers": rulers, "intercepted": intercepted,
            "key": f"house-{house}", "why": it.W.dedupe(why), "level": H.house_level(house, inside)}


def items(subject):
    out = [house_item(subject, h) for h in range(1, 13)]
    strong = [i for i in out if i["level"] == "strong"]
    label = T.STRONG_ONE if len(strong) == 1 else T.STRONG_MANY
    for i in strong:
        i["title"] += f" ({label})"
    return out


def section(subject):
    return {"title": T.TITLE, "intro": f"{T.INTRO} {T.LEVELS}", "items": items(subject)}
