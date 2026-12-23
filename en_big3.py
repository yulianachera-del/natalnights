"""«The core: Sun, Moon and Ascendant» in English (stage 4 of the English version, 21.12.2026).

The same assembly as interpret.big_three / big_three_aspect, with the English tables of texts_big3_en and
texts_big3_pairs_en. The data — signs, houses, the tightest aspect, the houses the Sun or Moon rules — come from the
same functions as in Ukrainian (interpret.tightest, interpret.ruled_houses), so both languages always describe
the same facts. Only the words differ.
"""
import interpret as I
import texts_big3 as B3            # Ukrainian image captions: the key for the picture (emblems.picture_for)
import texts_big3_en as E
import texts_big3_pairs_en as PE
import texts_app_en as A
import texts_library_en as L
import why as W
import en_reading as R


def orb(value):
    return f"{abs(value):.1f}"


def cap(text):
    return text[:1].upper() + text[1:]


def other_name(other, start=False):
    return E.OTHER.get(other, (other, other))[1 if start else 0]


def short_name(point):
    """«MC», «North Node», «Ascendant» — for the «Why this?» lines and for spotting a repeat."""
    return other_name(point, True).removeprefix("The ")


def drop_repeat(text, other):
    """«Mars stands at a tense angle to your Sun: …» after a bridge that has said the same — drop the opening
    (only a short first clause that names the other point and carries no conclusion)."""
    head, sep, rest = text.partition(": ")
    names = {other_name(other), other_name(other, True), short_name(other)}
    if (sep and "." not in head and any(n in head for n in names) and " so " not in head
            and len(head) < 80 and rest):
        return cap(rest)
    return text


def aspect_part(subject, attr, aspects):
    """The tightest aspect as one thought: bridge → what the other point is → where it is → how the pair works.
    Returns (paragraphs, step, other point, (its sign, its house)) or None."""
    found = I.tightest(attr, aspects)
    if found is None:
        return None
    other, aspect, nature, orbit = found
    forms = E.SELF_FORMS[attr]
    bridge = E.BRIDGE[nature].format(self=forms["self"], Self=cap(forms["self"]), be=forms["be"],
                                     name=forms["name"], other=other_name(other),
                                     aspect=E.ASPECT_NAME.get(aspect, aspect), orb=orb(orbit))
    point = getattr(subject, other.lower(), None)
    sign = getattr(point, "sign", None)
    me = getattr(subject, attr)
    my_house = I._house_number(me) if attr != "ascendant" else None
    oh = I.FIXED_HOUSE.get(other) or (I._house_number(point) if point is not None else None)
    where = []
    if sign and oh:
        loc, h = L.SIGN_LOC[sign], R.nth(oh)
        means = E.HOUSE_MEANS.format(h=h, topic=A.HOUSE_TOPIC_EN[oh])
        if other in I.FIXED_HOUSE:
            where += [E.WHERE_ANGLE.format(other=other_name(other), loc=loc, h=h), E.SIGN_ESSENCE[sign]]
        elif sign == me.sign and oh == my_house:
            where.append(E.WHERE_SAME.format(Other=other_name(other, True), loc=loc, h=h))
        elif sign == me.sign:
            where += [E.WHERE_SAME_SIGN.format(Other=other_name(other, True), loc=loc, h=h), means]
        else:
            where += [E.WHERE.format(other=other_name(other), loc=loc, h=h), E.SIGN_ESSENCE[sign] + " " + means]
        if other == "Chiron":
            where.append(E.CHIRON_LEAD + E.CHIRON_QUESTION[sign])
    first = " ".join(t for t in [bridge, E.POINT_ABOUT.get(other, "")] + where if t)
    deep = PE.PAIR_DEEP.get(I.pair_key(I.lib_name(attr), other), {}).get(nature)
    if deep:
        second, step = drop_repeat(deep[0], other), deep[1]
    else:                                  # no pair text (the Ukrainian has a short one from ASPECT_PAIRS)
        second, step = E.LIVE[nature], E.PAIR_STEP_SPARE[nature]
    return [first, second], step, other, (sign, oh)


def position_line(subject, attr):
    p = getattr(subject, attr)
    name = E.SELF_FORMS.get(attr, {}).get("name") or short_name(I.lib_name(attr))
    h = I._house_number(p) if attr not in ("ascendant", "medium_coeli") else None
    return R.POSITION.format(planet=name, deg=R.deg(p.position), sign=L.SIGN_NAME[p.sign],
                             house=f", {R.nth(h)} house" if h else "",
                             retro=", retrograde" if getattr(p, "retrograde", False) else "")


def big_three(subject, aspects=None):
    """Sun, Moon and Ascendant: paragraphs, an image with its picture and «What helps» — the same shape as
    interpret.big_three (with «image_key» for the picture, since the caption itself is English)."""
    items = []
    for attr, art, uk_art, house_art, sign_step, house_step, house_extra in (
            ("sun", E.SUN_ART, B3.SUN_ART, E.SUN_HOUSE_ART, E.SUN_SIGN_STEP, E.SUN_HOUSE_STEP, E.SUN_HOUSE_EXTRA),
            ("moon", E.MOON_ART, B3.MOON_ART, E.MOON_HOUSE_ART, E.MOON_SIGN_STEP, E.MOON_HOUSE_STEP,
             E.MOON_HOUSE_EXTRA),
            ("ascendant", E.ASC_ART, B3.ASC_ART, None, None, None, None)):
        if attr == "ascendant" and getattr(subject, "no_time", False):
            continue
        point = getattr(subject, attr)
        name = E.SELF_FORMS[attr]["name"]
        text, image = art[point.sign]
        house = I._house_number(point) if house_art else None
        paragraphs = [text] + ([house_art[house]] if house else [])
        steps, used = [], set()

        def apply_for(h):
            text_ = E.HOUSE_APPLY_ALT[h] if h in used else E.HOUSE_APPLY[h]
            used.add(h)
            return text_
        in_sign = E.STEP_IN_SIGN.format(name=name, loc=L.SIGN_LOC[point.sign])
        if house:
            steps.append((E.STEP_IN_HOUSE.format(name=name, h=R.nth(house)),
                          f"{house_step[house]}. {house_extra[house]}"))
        steps.append((in_sign, sign_step[point.sign] if sign_step else E.ASC_STEP[point.sign]))
        part = aspect_part(subject, attr, aspects)
        ruled = I.ruled_houses(subject, attr) if attr != "ascendant" else []
        if part:
            paragraphs += part[0]
        if ruled:
            if len(ruled) == 1:
                h, sign = ruled[0]
                paragraphs.append(E.RULES_ART.format(name=name, h=R.nth(h), sign=L.SIGN_NAME[sign],
                                                     topic=A.HOUSE_TOPIC_EN[h], link=E.RULES_LINK[attr]))
            else:
                names = [f"the {R.nth(h)} ({A.HOUSE_TOPIC_EN[h]})" for h, _ in ruled]
                houses = ", ".join(names[:-1]) + " and " + names[-1]
                paragraphs.append(E.RULES_ART_MANY.format(name=name, houses=houses, link=E.RULES_LINK_MANY[attr]))
            for r, _ in ruled:
                if house and r != house:
                    steps.append((E.STEP_HOUSES.format(h=R.nth(house), r=R.nth(r)),
                                  E.STEP_HOUSES_TEXT.format(h=R.nth(house), gift=E.HOUSE_GIFT[house],
                                                            apply=apply_for(r))))
        why = [position_line(subject, attr)]
        if part:
            _paras, pair_step, other, (osign, oh) = part
            label = other_name(other, True)
            if other == "Chiron" and osign:
                steps.append((f"{label} {L.SIGN_LOC[osign]}", E.CHIRON_SIGN_STEP[osign]))
            if other in E.TOOL:
                for h in [oh] + [r for r, _ in ruled if r != oh]:
                    if h:
                        steps.append((E.STEP_OTHER_HOUSE.format(other=label, h=R.nth(h)),
                                      E.STEP_TOOL_TEXT.format(tool=E.TOOL[other], apply=apply_for(h))))
            steps.append((E.STEP_PAIR.format(name=name, other=other_name(other)), pair_step))
            _o, aspect, _n, orbit = I.tightest(attr, aspects)
            why.append(f"{name} — {E.ASPECT_NAME.get(aspect, aspect)} — {short_name(other)}, orb {orb(orbit)}°")
            if getattr(subject, other.lower(), None) is not None:
                why.append(position_line(subject, other.lower()))
        for h, sign in ruled:
            cusp = getattr(subject, R.HOUSE_ATTR[h - 1])
            why += [f"Cusp of the {R.nth(h)} house: {R.deg(cusp.position)} {L.SIGN_NAME[cusp.sign]}",
                    f"Ruler of {L.SIGN_NAME[sign]}: {name}"]
        why.append(W.RULE + E.RULE)
        title = f"{name} {L.SIGN_LOC[point.sign]}" + (f", {R.nth(house)} house" if house else "")
        items.append({"title": title, "text": " ".join(paragraphs + [E.STEPS_TITLE] + [f"{k}: {v}" for k, v in steps]),
                      "paragraphs": paragraphs, "image": image, "image_key": uk_art[point.sign][1],
                      "steps": steps, "why": W.dedupe(why), "key": f"point-{attr}"})
    return items


def section(subject, aspects):
    return {"title": E.TITLE, "intro": E.INTRO, "items": big_three(subject, aspects)}
