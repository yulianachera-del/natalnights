"""«Los aspectos más exactos» іспанською (етап 4 іспанської версії, частина 6, 27.12.2026): дзеркало en_aspects.

Ті самі аспекти в тому самому порядку (той самий відбір і сортування за орбом, та сама межа), той самий варіант
тексту пари, той самий вибір формулювання про доми й практичного кроку (interpret.STEP_PRIORITY, FIG.CHALLENGING,
без повторів у розділі); іспанські лише слова (texts_aspects_es). Квінтилі й напівсекстилі — підрозділ «minor»
(es_minor, частина 8, 27.12.2026), як українською й англійською.
"""
import es_base as EB
import es_big3 as E3
import es_minor
import interpret as it
import texts_base_es as TB
import texts_figures as FIG
import texts_aspects_es as T


def short(point):
    return E3.short_name(point)


def mid(point):
    """«el Sol», «Mercurio», «el Nodo Norte» — усередині речення."""
    return E3.other_name(point)


def pair_text(p1, aspect, p2):
    texts = T.PAIRS.get(it.pair_key(p1, p2), {})
    own = texts.get(it.ASPECT_VARIANT[aspect]) or texts.get("all")
    if own:
        return own
    return T.THEMES_LINE.format(a=TB.ASPECT_THEMES[p1], b=TB.ASPECT_THEMES[p2], general=TB.ASPECT_GENERAL[aspect])


def signs_sentence(subject, p1, p2, used=None):
    """As interpret.signs_sentence: how each point acts in its sign; the slow planets are left out, and so is a
    point already described in an earlier aspect of the section (used)."""
    pts = [p for p in (p1, p2) if p not in it.SLOW and it.point_sign(subject, p) in TB.SIGN_STYLE and p in TB.ACT
           and (used is None or ("sign", p) not in used)]
    if used is not None:
        used.update(("sign", p) for p in pts)
    if not pts:
        return ""
    signs = [it.point_sign(subject, p) for p in pts]
    if len(pts) == 2 and signs[0] == signs[1]:
        return TB.SAME_SIGN.format(loc=EB.loc(signs[0]), style=TB.SIGN_STYLE[signs[0]])
    said = [f"{mid(p)} {EB.loc(x)} {TB.ACT[p]} {TB.SIGN_STYLE[x]}" for p, x in zip(pts, signs)]
    return EB.cap(", mientras que ".join(said)) + "."


def places_sentence(aspect, p1, p2, h1, h2, variant):
    if not (h1 and h2):
        return None
    if h1 == h2:
        if aspect == "conjunction":
            options = T.CONJ_SAME_HOUSE
            return options[variant % len(options)].format(s=TB.HOUSE_SCENE[h1], nth=EB.nth(h1))
        return T.HOW[aspect] + " " + T.SAME_HOUSE.format(nth=EB.nth(h1), s=TB.HOUSE_SCENE[h1])

    def label(p, h):
        return (T.ANGLE_LABEL if p in it.FIXED_HOUSE else T.POINT_LABEL).format(n=short(p), nth=EB.nth(h))
    options = T.PLACES[aspect]
    return options[variant % len(options)].format(s1=TB.HOUSE_SCENE[h1], p1=label(p1, h1),
                                                  s2=TB.HOUSE_SCENE[h2], p2=label(p2, h2))


def aspect_step(aspect, p1, p2, variant, used):
    hard = aspect in ("square", "opposition") or (aspect == "conjunction" and {p1, p2} & FIG.CHALLENGING)
    table, lead = (T.STEP_HARD, T.STEP_LEAD_HARD) if hard else (T.STEP_SOFT, T.STEP_LEAD_SOFT)
    order = sorted((p for p in (p1, p2) if p in table), key=it.STEP_PRIORITY.index)
    if not hard:
        order.reverse()
    candidates = [table[p] for p in order] + (T.STEP_SPARE_HARD if hard else T.STEP_SPARE_SOFT)
    for step in candidates:
        if step not in used:
            used.add(step)
            return f"{lead[variant % len(lead)]}{step}."
    return ""


def details(a, subject, variant, used):
    p1, p2 = a.p1_name, a.p2_name
    parts = [pair_text(p1, a.aspect, p2), signs_sentence(subject, p1, p2, used)]
    generation = {p1, p2} <= it.SLOW
    places = places_sentence(a.aspect, p1, p2, it.point_house(subject, p1), it.point_house(subject, p2), variant)
    parts.append(places or T.HOW[a.aspect])
    if generation:
        parts.append(T.GENERATION_NOTE)
    orb = round(abs(a.orbit), 1)
    if orb <= 1:
        n = sum(1 for x in used if x[0] == "orb")
        used.add(("orb", n))
        parts.append(T.ORB_EXACT[n % len(T.ORB_EXACT)].format(orb=E3.orb(orb)))
    elif orb > 3:
        parts.append(T.ORB_WIDE.format(orb=E3.orb(orb)))
    if not generation:
        parts.append(aspect_step(a.aspect, p1, p2, variant, used))
    return EB.de(" ".join(p for p in parts if p))


def chosen(aspects, limit=it.MAX_ASPECTS):
    """The same aspects as interpret.aspects_reading, in the same order."""
    out = []
    for a in aspects:
        if a.aspect not in it.ASPECT_TEXT or a.p1_name in it.MIRROR_POINTS or a.p2_name in it.MIRROR_POINTS:
            continue
        if a.p1_name in it.ANGLES and a.p2_name in it.ANGLES:
            continue
        if a.p1_name not in it.ASPECT_THEMES or a.p2_name not in it.ASPECT_THEMES:
            continue
        out.append(a)
    out.sort(key=lambda a: abs(a.orbit))
    return out[:limit]


def items(subject, aspects, limit=it.MAX_ASPECTS):
    out, seen, used = [], {}, set()
    for a in chosen(aspects, limit):
        variant = seen.get(a.aspect, 0)
        seen[a.aspect] = variant + 1
        out.append({"title": T.ITEM_TITLE.format(p1=short(a.p1_name), label=T.LABEL[a.aspect], p2=short(a.p2_name),
                                                 orb=E3.orb(a.orbit)),
                    "text": details(a, subject, variant, used),
                    "key": it.aspect_key(a.p1_name, a.aspect, a.p2_name),
                    "why": [EB.asp(a), E3.position_line(subject, a.p1_name.lower()),
                            E3.position_line(subject, a.p2_name.lower()), EB.rule(T.RULE.format(n=limit))]})
    return out


def section(subject, aspects, found=None):
    """found — квінтилі й напівсекстилі, які показати (карта без часу: лише ті, що тримаються весь день)."""
    return {"title": T.TITLE, "intro": T.INTRO.format(n=it.MAX_ASPECTS), "items": items(subject, aspects),
            "show_first": it.ASPECTS_SHOW_FIRST, "minor": es_minor.section(subject, aspects, found)}
