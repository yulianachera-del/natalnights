"""«Lo esencial: Sol, Luna y Ascendente» — «Головне» іспанською (етап 4 іспанської версії, 26.12.2026).

Те саме складання, що interpret.big_three / big_three_aspect і en_big3, з іспанськими таблицями texts_big3_es і
texts_big3_pairs_es. Факти — знаки, доми, найтісніший аспект, доми, якими управляють Сонце чи Місяць, — беруться
тими самими функціями, що й українською (interpret.tightest, interpret.ruled_houses), тож усі мови описують те
саме. Різняться лише слова й граматика: «casa 7» без порядкового, орбіс з комою, рід SELF_FORMS.
"""
import interpret as I
import texts_big3 as B3            # українські підписи образів: ключ для малюнка (emblems.picture_for)
import texts_big3_es as E
import texts_big3_pairs_es as PE
import texts_library_es as L
import why as W
import es_reading as R

IMAGE_LABEL = "Imagen"


def orb(value):
    return f"{abs(value):.1f}".replace(".", ",")


def cap(text):
    return text[:1].upper() + text[1:]


def other_name(other, start=False):
    return E.OTHER.get(other, (other, other))[1 if start else 0]


def short_name(point):
    """«Sol», «Nodo Norte», «MC» — для рядків «¿Por qué?» і для пошуку повтору."""
    return other_name(point, True).removeprefix("El ").removeprefix("La ")


def drop_repeat(text, other):
    """«Marte forma un ángulo tenso con tu Sol: …» після містка, що вже сказав те саме, — без цього вступу
    (лише коротке перше речення, що називає іншу точку й не має висновку)."""
    head, sep, rest = text.partition(": ")
    names = {other_name(other), other_name(other, True), short_name(other)}
    if (sep and "." not in head and any(n in head for n in names) and " así que " not in head
            and " por eso " not in head and len(head) < 80 and rest):
        return cap(rest)
    return text


def de(text):
    """«de el dinero» → «del dinero» (обов'язкове злиття в іспанській)."""
    return text.replace(" de el ", " del ")


def houses_list(ruled):
    """«la casa 2 (…), la 5 (…) y la 9 (…)»."""
    names = [f"{'la casa' if i == 0 else 'la'} {h} ({E.HOUSE_TOPIC[h]})" for i, (h, _s) in enumerate(ruled)]
    return ", ".join(names[:-1]) + " y " + names[-1]


def aspect_part(subject, attr, aspects):
    """Найтісніший аспект однією думкою: місток → що це за точка → де вона → як працює пара.
    Повертає (абзаци, порада, інша точка, (її знак, її дім)) або None."""
    found = I.tightest(attr, aspects)
    if found is None:
        return None
    other, aspect, nature, orbit = found
    forms = E.SELF_FORMS[attr]
    bridge = E.BRIDGE[nature].format(self=forms["self"], Self=cap(forms["self"]), be=forms["be"],
                                     backed=forms["backed"], name=forms["name"], other=other_name(other),
                                     aspect=E.ASPECT_NAME.get(aspect, aspect), orb=orb(orbit))
    point = getattr(subject, other.lower(), None)
    sign = getattr(point, "sign", None)
    me = getattr(subject, attr)
    my_house = I._house_number(me) if attr != "ascendant" else None
    oh = I.FIXED_HOUSE.get(other) or (I._house_number(point) if point is not None else None)
    where = []
    if sign and oh:
        loc = L.SIGN_LOC[sign]
        means = de(E.HOUSE_MEANS.format(h=oh, topic=E.HOUSE_TOPIC[oh]))
        if other in I.FIXED_HOUSE:
            where += [E.WHERE_ANGLE.format(other=other_name(other), loc=loc, h=oh), E.SIGN_ESSENCE[sign]]
        elif sign == me.sign and oh == my_house:
            where.append(E.WHERE_SAME.format(Other=other_name(other, True), loc=loc, h=oh))
        elif sign == me.sign:
            where += [E.WHERE_SAME_SIGN.format(Other=other_name(other, True), loc=loc, h=oh), means]
        else:
            where += [E.WHERE.format(other=other_name(other), loc=loc, h=oh), E.SIGN_ESSENCE[sign] + " " + means]
        if other == "Chiron":
            where.append(E.CHIRON_LEAD + E.CHIRON_QUESTION[sign])
    first = " ".join(t for t in [bridge, E.POINT_ABOUT.get(other, "")] + where if t)
    deep = PE.PAIR_DEEP.get(I.pair_key(I.lib_name(attr), other), {}).get(nature)
    if deep:
        second, step = drop_repeat(deep[0], other), deep[1]
    else:                                  # тексту пари немає (українською — короткий з ASPECT_PAIRS)
        second, step = E.LIVE[nature], E.PAIR_STEP_SPARE[nature]
    return [first, second], step, other, (sign, oh)


def position_line(subject, attr):
    p = getattr(subject, attr)
    name = E.SELF_FORMS.get(attr, {}).get("name") or short_name(I.lib_name(attr))
    h = I._house_number(p) if attr not in ("ascendant", "medium_coeli") else None
    return R.POSITION.format(planet=name, deg=R.deg(p.position), sign=L.SIGN_NAME[p.sign],
                             house=f", casa {h}" if h else "",
                             retro=", retrógrado" if getattr(p, "retrograde", False) else "")


def big_three(subject, aspects=None):
    """Сонце, Місяць і Асцендент: абзаци, образ із малюнком і «Qué ayuda» — та сама будова, що
    interpret.big_three («image_key» — для малюнка, бо підпис іспанський)."""
    items = []
    for attr, art, uk_art, house_art, sign_step, house_step, house_extra in (
            ("sun", E.SUN_ART, B3.SUN_ART, E.SUN_HOUSE_ART, E.SUN_SIGN_STEP, E.SUN_HOUSE_STEP, E.SUN_HOUSE_EXTRA),
            ("moon", E.MOON_ART, B3.MOON_ART, E.MOON_HOUSE_ART, E.MOON_SIGN_STEP, E.MOON_HOUSE_STEP,
             E.MOON_HOUSE_EXTRA),
            ("ascendant", E.ASC_ART, B3.ASC_ART, None, None, None, None)):
        if attr == "ascendant" and getattr(subject, "no_time", False):
            continue
        point = getattr(subject, attr)
        forms = E.SELF_FORMS[attr]
        name = forms["name"]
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
            steps.append((E.STEP_IN_HOUSE.format(name=name, h=house),
                          f"{house_step[house]}. {house_extra[house]}"))
        steps.append((in_sign, sign_step[point.sign] if sign_step else E.ASC_STEP[point.sign]))
        part = aspect_part(subject, attr, aspects)
        ruled = I.ruled_houses(subject, attr) if attr != "ascendant" else []
        if part:
            paragraphs += part[0]
        if ruled:
            if len(ruled) == 1:
                h, sign = ruled[0]
                paragraphs.append(de(E.RULES_ART.format(name=name, h=h, sign=L.SIGN_NAME[sign],
                                                        topic=E.HOUSE_TOPIC[h], link=E.RULES_LINK[attr])))
            else:
                paragraphs.append(E.RULES_ART_MANY.format(name=name, houses=houses_list(ruled),
                                                          link=E.RULES_LINK_MANY[attr]))
            for r, _ in ruled:
                if house and r != house:
                    steps.append((E.STEP_HOUSES.format(h=min(house, r), r=max(house, r)),
                                  E.STEP_HOUSES_TEXT.format(h=house, gift=E.HOUSE_GIFT[house],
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
                        steps.append((E.STEP_OTHER_HOUSE.format(other=label, h=h),
                                      E.STEP_TOOL_TEXT.format(tool=E.TOOL[other], apply=apply_for(h))))
            steps.append((E.STEP_PAIR.format(the=forms["the"], other=other_name(other)), pair_step))
            _o, aspect, _n, orbit = I.tightest(attr, aspects)
            why.append(f"{name} — {E.ASPECT_NAME.get(aspect, aspect)} — {short_name(other)}, orbe {orb(orbit)}°")
            if getattr(subject, other.lower(), None) is not None:
                why.append(position_line(subject, other.lower()))
        for h, sign in ruled:
            cusp = getattr(subject, R.HOUSE_ATTR[h - 1])
            why += [f"Cúspide de la casa {h}: {R.deg(cusp.position)} {L.SIGN_NAME[cusp.sign]}",
                    f"Regente de {L.SIGN_NAME[sign]}: {name}"]
        why.append(W.RULE + E.RULE)
        title = f"{name} {L.SIGN_LOC[point.sign]}" + (f", casa {house}" if house else "")
        items.append({"title": title, "text": " ".join(paragraphs + [E.STEPS_TITLE] + [f"{k}: {v}" for k, v in steps]),
                      "paragraphs": paragraphs, "image": image, "image_key": uk_art[point.sign][1],
                      "image_label": IMAGE_LABEL, "steps": steps, "why": W.dedupe(why), "key": f"point-{attr}"})
    return items


def section(subject, aspects):
    return {"title": E.TITLE, "intro": E.INTRO, "items": big_three(subject, aspects)}
