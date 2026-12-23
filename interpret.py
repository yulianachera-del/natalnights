"""Шаблонне тлумачення натальної карти.

Тексти складаються з готових «цеглинок» (планета, знак, дім, аспект) за даними, які вже порахувала
бібліотека. Модуль нічого не обчислює астрономічно і не звертається до ШІ.
Самі тексти лежать у texts_*.py (див. interpret_texts.py); тут лише довідкові дані й логіка.
"""
import re

import natal_core as nc
import texts_figures as FIG
import texts_practice as PR
import texts_big3 as B3
import texts_big3_pairs as PAIRS
import why as W
from interpret_texts import (
    PLANET_IN, HOUSE_IN, ASPECT_PAIRS, ASPECT_POINT_ORDER, ASPECT_VARIANT,
    SIGN_STYLE, PLANET_ABOUT, HOUSE_AREA, DIGNITY_TEXT, GENERATIONAL_NOTE, RETRO_NOTE, ASPECT_TEXT,
    SUN_IN, MOON_IN, ASC_IN, ELEMENT_STRONG, ELEMENT_WEAK, MODALITY_TEXT, EVEN_ELEMENTS, DISCLAIMER,
    SECTION_INTRO, SIGN_GEN, BALANCE_INTRO,
)

SIGN_ORDER = ["Ari", "Tau", "Gem", "Can", "Leo", "Vir", "Lib", "Sco", "Sag", "Cap", "Aqu", "Pis"]
SIGN_LOC = {"Ari": "в Овні", "Tau": "у Тельці", "Gem": "у Близнюках", "Can": "у Раку", "Leo": "у Леві",
            "Vir": "у Діві", "Lib": "у Терезах", "Sco": "у Скорпіоні", "Sag": "у Стрільці",
            "Cap": "у Козерозі", "Aqu": "у Водолії", "Pis": "у Рибах"}
ELEMENT = {"Ari": "вогонь", "Leo": "вогонь", "Sag": "вогонь", "Tau": "земля", "Vir": "земля", "Cap": "земля",
           "Gem": "повітря", "Lib": "повітря", "Aqu": "повітря", "Can": "вода", "Sco": "вода", "Pis": "вода"}
MODALITY = {"Ari": "кардинальний", "Can": "кардинальний", "Lib": "кардинальний", "Cap": "кардинальний",
            "Tau": "фіксований", "Leo": "фіксований", "Sco": "фіксований", "Aqu": "фіксований",
            "Gem": "мутабельний", "Vir": "мутабельний", "Sag": "мутабельний", "Pis": "мутабельний"}

# (атрибут у даних, назва, речення про планету, теми для аспектів)
_THEMES = {"sun": "воля і самовираження", "moon": "емоції і потреби", "mercury": "мислення і мова",
           "venus": "любов і цінності", "mars": "дія і бажання", "jupiter": "ріст і віра",
           "saturn": "обов'язок і межі", "uranus": "свобода і зміни", "neptune": "мрії та інтуїція",
           "pluto": "глибинні перетворення", "mean_north_lunar_node": "напрям розвитку",
           "chiron": "вразливість і зцілення", "mean_lilith": "приховані бажання"}
_NAMES = {"sun": "Сонце", "moon": "Місяць", "mercury": "Меркурій", "venus": "Венера", "mars": "Марс",
          "jupiter": "Юпітер", "saturn": "Сатурн", "uranus": "Уран", "neptune": "Нептун", "pluto": "Плутон",
          "mean_north_lunar_node": "Північний вузол", "chiron": "Хірон", "mean_lilith": "Ліліт"}
PLANETS = [(a, _NAMES[a], PLANET_ABOUT[a], _THEMES[a]) for a in _NAMES]
GENERATIONAL = {"uranus", "neptune", "pluto"}
CLASSIC = ["sun", "moon", "mercury", "venus", "mars", "jupiter", "saturn"]
TEN = CLASSIC + ["uranus", "neptune", "pluto"]

# Назви з бібліотеки -> теми для аспектів
ASPECT_THEMES = {"Sun": "воля і самовираження", "Moon": "емоції і потреби", "Mercury": "мислення і мова",
                 "Venus": "любов і цінності", "Mars": "дія і бажання", "Jupiter": "ріст і віра",
                 "Saturn": "обов'язок і межі", "Uranus": "свобода і зміни", "Neptune": "мрії та інтуїція",
                 "Pluto": "глибинні перетворення", "Mean_North_Lunar_Node": "напрям розвитку",
                 "Chiron": "вразливість і зцілення", "Mean_Lilith": "приховані бажання",
                 "Ascendant": "манера триматися і перше враження", "Medium_Coeli": "покликання і місце у світі"}
MIRROR_POINTS = {"Descendant", "Imum_Coeli"}   # дзеркальні до асцендента й MC, щоб не повторюватись
ANGLES = {"Ascendant", "Medium_Coeli"}

DOMICILE = {"sun": ["Leo"], "moon": ["Can"], "mercury": ["Gem", "Vir"], "venus": ["Tau", "Lib"],
            "mars": ["Ari", "Sco"], "jupiter": ["Sag", "Pis"], "saturn": ["Cap", "Aqu"]}
EXALTATION = {"sun": "Ari", "moon": "Tau", "mercury": "Vir", "venus": "Pis", "mars": "Cap",
              "jupiter": "Can", "saturn": "Lib"}
MAX_ASPECTS = 12
ASPECTS_SHOW_FIRST = 6   # у застосунку спершу 6 найточніших, решта — за кнопкою «Показати всі»


def opposite(sign):
    return SIGN_ORDER[(SIGN_ORDER.index(sign) + 6) % 12]


def dignity(attr, sign):
    """Есенційна гідність класичної планети в знаку: обитель, екзальтація, вигнання, падіння або None."""
    if attr not in DOMICILE:
        return None
    if sign in DOMICILE[attr]:
        return "обитель"
    if EXALTATION[attr] == sign:
        return "екзальтація"
    if sign in [opposite(s) for s in DOMICILE[attr]]:
        return "вигнання"
    if opposite(EXALTATION[attr]) == sign:
        return "падіння"
    return None


def _house_number(point):
    return nc.HOUSE_NUM.get(str(getattr(point, "house", "") or ""))


def _title(name, point, with_house=True):
    sign = SIGN_LOC[point.sign]
    house = _house_number(point)
    return f"{name} {sign}" + (f", {house}-й дім" if with_house and house else "")


def house_sentence(attr, house, pronoun="це"):
    """Речення про дім: окремий текст для десяти планет, загальне для вузла, Хірона й Ліліт."""
    if attr in HOUSE_IN:
        return f"{house}-й дім: {_lower_first(HOUSE_IN[attr][house])}"
    return f"{house}-й дім спрямовує {pronoun} на {HOUSE_AREA[house]}."


def _lower_first(text):
    return text[0].lower() + text[1:]


def euphony(text):
    """Милозвучність у складених реченнях: після голосного — «в», а не «у». За правописом «у» лишається перед
    в, ф і перед сполученнями св, тв, хв, льв («у світі», «у твоїх», «у Львові»)."""
    return re.sub(r"(?<=[аеєиіїоуюя]) у (?=[^вфуВФУ\d])(?!(?:[сСтТхХдД]в|[лЛ]ьв|[сС]ф))", " в ", text)


def lib_name(attr):
    """«mean_north_lunar_node» → «Mean_North_Lunar_Node», як точки називає бібліотека в аспектах."""
    return "_".join(w.capitalize() for w in attr.split("_"))


def tight_sentence(attr, aspects):
    """Найтісніший аспект точки в карті (орб ≤ 6°) — з якою точкою і якого характеру."""
    me = lib_name(attr)
    found = [a for a in aspects or [] if me in (a.p1_name, a.p2_name) and a.aspect in ASPECT_TEXT
             and not ({a.p1_name, a.p2_name} & MIRROR_POINTS)
             and a.p1_name in ASPECT_THEMES and a.p2_name in ASPECT_THEMES and abs(a.orbit) <= 6]
    if not found:
        return ""
    a = min(found, key=lambda a: abs(a.orbit))
    other = a.p2_name if a.p1_name == me else a.p1_name
    nature = "conj" if a.aspect == "conjunction" else "soft" if a.aspect in ("trine", "sextile") else "hard"
    return PR.TIGHT_LINE.format(label=ASPECT_TEXT[a.aspect][0], other=nc.PLANET_UK.get(other, other),
                                orb=fmt_orb(a.orbit), tail=PR.TIGHT_TAIL[nature])


def rules_sentence(subject, attr, name):
    """Якими домами карти управляє планета (за знаком на куспіді; традиційне управління — з позначкою)."""
    from chart_base import RULER_MODERN, RULER_TRADITIONAL   # тут: chart_base сам імпортує цей модуль
    ruled = []
    for h in range(1, 13):
        cusp = getattr(subject, f"{nc.HOUSE_ATTRS[h - 1]}_house", None)
        sign = getattr(cusp, "sign", None)
        if sign is None:
            return ""
        if RULER_MODERN[sign] == attr:
            ruled.append((h, False))
        elif RULER_TRADITIONAL[sign] == attr:
            ruled.append((h, True))
    if not ruled:
        return ""
    if len(ruled) == 1:
        h, trad = ruled[0]
        topic = FIG.HOUSE_TOPIC[h] + (f", {PR.RULES_TRADITION}" if trad else "")
        return PR.RULES_ONE.format(planet=name, h=h, topic=topic)
    houses = [f"{h}-м ({FIG.HOUSE_TOPIC[h]}" + (f", {PR.RULES_TRADITION})" if trad else ")") for h, trad in ruled]
    return PR.RULES_MANY.format(planet=name, houses=", ".join(houses[:-1]) + " і " + houses[-1])


def concrete_parts(subject, attr, name, house, aspects):
    """Конкретика до планети: найтісніший аспект, управління домами, практичний крок (або сцена для вузла,
    Хірона й Ліліт)."""
    parts = [tight_sentence(attr, aspects)]
    if attr in PR.HOUSE_STEP:
        parts.append(rules_sentence(subject, attr, name))
        if house:
            parts.append(f"Практично: {PR.HOUSE_STEP[attr][house]}.")
    elif attr in PR.POINT_LIFE and house:
        life = PR.POINT_LIFE[attr].format(scene=FIG.HOUSE_SCENE[house])
        parts.append(euphony(f"{life[0].upper()}{life[1:]}."))
        parts.append(f"Практично: {PR.POINT_STEP[attr]}.")
    return [p for p in parts if p]


def tightest(attr, aspects):
    """Найтісніший аспект точки (орб ≤ 6°): (інша точка, назва аспекту, характер, орб) або None."""
    me = lib_name(attr)
    found = [a for a in aspects or [] if me in (a.p1_name, a.p2_name) and a.aspect in ASPECT_TEXT
             and not ({a.p1_name, a.p2_name} & MIRROR_POINTS)
             and a.p1_name in ASPECT_THEMES and a.p2_name in ASPECT_THEMES and abs(a.orbit) <= 6]
    if not found:
        return None
    a = min(found, key=lambda a: abs(a.orbit))
    other = a.p2_name if a.p1_name == me else a.p1_name
    return other, a.aspect, ASPECT_VARIANT[a.aspect], a.orbit


def _cap(text):
    return text[0].upper() + text[1:] if text else text


def ruled_houses(subject, attr):
    """Доми, на куспіді яких знак, яким править точка (Сонце — Лев, Місяць — Рак)."""
    from chart_base import RULER_MODERN      # тут: chart_base сам імпортує цей модуль
    out = []
    for h in range(1, 13):
        cusp = getattr(subject, f"{nc.HOUSE_ATTRS[h - 1]}_house", None)
        if getattr(cusp, "sign", None) and RULER_MODERN[cusp.sign] == attr:
            out.append((h, cusp.sign))
    return out


def _drop_repeat(text, other_uk):
    """Текст пари починається з «Уран стоїть до Сонця під напруженим кутом: …», а місток це вже сказав —
    прибираємо такий вступ (лише якщо він у першому реченні, називає іншу точку й не несе змісту на кшталт «тож…»)."""
    head, sep, rest = text.partition(": ")
    if sep and "." not in head and other_uk in head and "тож" not in head and len(head) < 70 and rest:
        return rest[0].upper() + rest[1:]
    return text


def big_three_aspect(subject, attr, aspects):
    """Найтісніший аспект однією думкою (texts_big3): місток → що це за точка → де вона → як працює пара.
    Повертає (абзаци, порада до пари, інша точка, її дім) або None."""
    found = tightest(attr, aspects)
    if found is None:
        return None
    other, aspect, nature, orb = found
    forms = B3.SELF_FORMS[attr]
    other_uk = nc.PLANET_UK.get(other, other)
    bridge = B3.BRIDGE[nature].format(other=other_uk, aspect=ASPECT_TEXT[aspect][0], orb=fmt_orb(orb), **forms)
    point = getattr(subject, other.lower(), None)
    sign = getattr(point, "sign", None)
    me = getattr(subject, attr)
    my_house = _house_number(me) if attr != "ascendant" else None
    oh = FIXED_HOUSE.get(other) or (_house_number(point) if point is not None else None)
    where = []
    if sign and oh:
        loc = SIGN_LOC[sign]
        if other in FIXED_HOUSE:
            where.append(B3.WHERE_ANGLE.format(other=other_uk, loc=loc, h=oh))
            where.append(B3.SIGN_ESSENCE[sign])
        elif sign == me.sign and oh == my_house:
            where.append(B3.WHERE_SAME.format(other=other_uk, loc=loc, h=oh))
        elif sign == me.sign:
            where.append(B3.WHERE_SAME_SIGN.format(other=other_uk, loc=loc, h=oh))
            where.append(B3.HOUSE_MEANS.format(h=oh, topic=FIG.HOUSE_TOPIC[oh]))
        else:
            where.append(B3.WHERE.format(other=other_uk, loc=loc, h=oh))
            where.append(B3.SIGN_ESSENCE[sign] + " " + B3.HOUSE_MEANS.format(h=oh, topic=FIG.HOUSE_TOPIC[oh]))
        if other == "Chiron":
            where.append(B3.CHIRON_LEAD + B3.CHIRON_QUESTION[sign])
    first = " ".join([bridge, B3.POINT_ABOUT.get(other, "")] + where).replace("  ", " ").strip()
    key = pair_key(lib_name(attr), other)
    deep = PAIRS.PAIR_DEEP.get(key, {}).get(nature)
    if deep:
        second, step = deep
        second = _drop_repeat(second, other_uk)
    else:
        short = ASPECT_PAIRS.get(key, {})
        second = " ".join(t for t in (short.get(nature) or short.get("all"), B3.LIVE[nature]) if t)
        step = B3.PAIR_STEP_SPARE[nature]
    return [first, second], step, other, (sign, oh)


def big_three(subject, aspects=None):
    """Сонце, Місяць і асцендент у художній манері (texts_big3, 27.11.2026): абзаци, образ з малюнком знака й
    окремий блок «Що можна зробити:» з порадами для різних поєднань."""
    items = []
    for attr, art, house_art, sign_step in (("sun", B3.SUN_ART, B3.SUN_HOUSE_ART, B3.SUN_SIGN_STEP),
                                            ("moon", B3.MOON_ART, B3.MOON_HOUSE_ART, B3.MOON_SIGN_STEP),
                                            ("ascendant", B3.ASC_ART, None, None)):
        if attr == "ascendant" and getattr(subject, "no_time", False):     # без часу народження (notime.py)
            continue
        point = getattr(subject, attr)
        forms = B3.SELF_FORMS[attr]
        name = forms["name"]
        text, image = art[point.sign]
        house = _house_number(point) if house_art else None
        paragraphs = [text]
        if house:
            paragraphs.append(house_art[house])
        steps = []
        used = set()

        def apply_for(h):
            """Порада для дому; удруге в тому самому пункті — інший варіант, щоб не повторюватись."""
            text = B3.HOUSE_APPLY_ALT[h] if h in used else B3.HOUSE_APPLY[h]
            used.add(h)
            return text
        if house:
            steps.append((B3.STEP_IN_HOUSE.format(name=name, h=house),
                          f"{PR.HOUSE_STEP[attr][house]}. {(B3.SUN_HOUSE_EXTRA if attr == 'sun' else B3.MOON_HOUSE_EXTRA)[house]}"))
            steps.append((B3.STEP_IN_SIGN.format(name=name, loc=SIGN_LOC[point.sign]), sign_step[point.sign]))
        elif sign_step:                                # дім невідомий (без часу народження) — порада за знаком
            steps.append((B3.STEP_IN_SIGN.format(name=name, loc=SIGN_LOC[point.sign]), sign_step[point.sign]))
        else:
            steps.append((B3.STEP_IN_SIGN.format(name=name, loc=SIGN_LOC[point.sign]), B3.ASC_STEP[point.sign]))
        aspect_part = big_three_aspect(subject, attr, aspects)
        ruled = ruled_houses(subject, attr) if attr != "ascendant" else []
        if aspect_part:
            paras, pair_step, other, (osign, oh) = aspect_part
            paragraphs += paras
        if ruled:
            if len(ruled) == 1:
                h, sign = ruled[0]
                paragraphs.append(B3.RULES_ART.format(name=name, h=h, sign=B3.SIGN_NOM[sign],
                                                      topic=FIG.HOUSE_TOPIC[h], link=B3.RULES_LINK[attr]))
            else:
                houses = ", ".join(f"{h}-м ({FIG.HOUSE_TOPIC[h]})" for h, _ in ruled)
                paragraphs.append(B3.RULES_ART_MANY.format(name=name, houses=houses, link=B3.RULES_LINK_MANY[attr]))
            for r, _ in ruled:
                if house and r != house:
                    steps.append((B3.STEP_HOUSES.format(h=house, r=r),
                                  B3.STEP_HOUSES_TEXT.format(h=house, gift=B3.HOUSE_GIFT[house], apply=apply_for(r))))
        if aspect_part:
            other_uk = nc.PLANET_UK.get(other, other)
            if other == "Chiron" and osign:
                steps.append((f"{other_uk} {SIGN_LOC[osign]}", B3.CHIRON_SIGN_STEP[osign]))
            if other in B3.TOOL:
                for h in [oh] + [r for r, _ in ruled if r != oh]:
                    if h:
                        steps.append((B3.STEP_OTHER_HOUSE.format(other=other_uk, h=h),
                                      B3.STEP_TOOL_TEXT.format(tool=B3.TOOL[other], apply=apply_for(h))))
            steps.append((B3.STEP_PAIR.format(name=name, other=other_uk), pair_step))
        flat = " ".join(paragraphs) + " " + B3.STEPS_TITLE + " " + " ".join(f"{k}: {v}" for k, v in steps)
        why = [W.pos(subject, attr)]
        if aspect_part:
            a_ = W.find_aspect(aspects or [], lib_name(attr), tightest(attr, aspects)[1], other)
            why += [W.asp(a_), W.pos(subject, other)] if a_ else [W.pos(subject, other)]
        for h, sign in ruled:
            why += [W.cusp(subject, h), W.ruler(sign, attr)]
        why.append(W.rule("найтісніший основний аспект точки, якщо орб до 6°; дім, яким точка управляє, — за "
                          "знаком на його куспіді"))
        items.append({"title": _title(name, point, with_house=attr != "ascendant"), "text": euphony(flat),
                      "paragraphs": [euphony(p) for p in paragraphs], "image": image,
                      "steps": [(euphony(f"{k}.")[:-1], euphony(v)) for k, v in steps], "why": W.dedupe(why),
                      "key": f"point-{attr}"})          # сюди веде клік по точці на колі (wheel_map)
    return items


def planets_reading(subject, aspects=None):
    """Меркурій — Плутон, вузол, Хірон, Ліліт: планета + знак + дім (+ гідність, ретроградність)
    + найтісніший аспект, управління домами й практичний крок."""
    items = []
    for attr, name, about, _ in PLANETS:
        if attr in ("sun", "moon"):
            continue
        point = getattr(subject, attr, None)
        if point is None:
            continue
        house = _house_number(point)
        if attr in PLANET_IN:
            # окремий текст саме для цієї планети в цьому знаку
            parts = [PLANET_IN[attr][point.sign]]
            if house:
                parts.append(house_sentence(attr, house, "це"))
        else:
            # складений текст: планета + стиль знака + сфера дому
            where = SIGN_LOC[point.sign]
            parts = [about, f"{where[0].upper()}{where[1:]} ця енергія проявляється {SIGN_STYLE[point.sign]}."]
            if attr in GENERATIONAL:
                parts.append(GENERATIONAL_NOTE)
            if house:
                parts.append(house_sentence(attr, house, "її"))
        dig = dignity(attr, point.sign)
        if dig:
            parts.append(DIGNITY_TEXT[dig])
        if getattr(point, "retrograde", False) and attr in TEN:
            parts.append(RETRO_NOTE)
        parts += concrete_parts(subject, attr, name, house, aspects)
        items.append({"title": _title(name, point), "text": " ".join(parts),
                      "why": planet_why(subject, attr, point, aspects), "key": f"point-{attr}"})
    return items


def planet_why(subject, attr, point, aspects):
    """«Чому так?» для «Планет у знаках і домах»: положення, гідність, найтісніший аспект, доми, якими управляє."""
    from chart_base import RULER_MODERN, RULER_TRADITIONAL
    why = [W.pos(subject, attr)]
    dig = dignity(attr, point.sign)
    if dig:
        why.append(f"Гідність у знаку: {W.DIGNITY.get(dig, dig)}")
    found = tightest(attr, aspects)
    if found:
        a_ = W.find_aspect(aspects or [], lib_name(attr), found[1], found[0])
        if a_:
            why.append(W.asp(a_))
    if attr in PR.HOUSE_STEP:
        for h in range(1, 13):
            sign = getattr(getattr(subject, f"{nc.HOUSE_ATTRS[h - 1]}_house", None), "sign", None)
            if sign and RULER_MODERN[sign] == attr:
                why += [W.cusp(subject, h), W.ruler(sign, attr)]
            elif sign and RULER_TRADITIONAL[sign] == attr:
                why += [W.cusp(subject, h), W.ruler(sign, attr, True)]
    why.append(W.rule("найтісніший основний аспект точки, якщо орб до 6°; дім, яким планета управляє, — за знаком "
                      "на його куспіді"))
    return W.dedupe(why)


SLOW = {"Uranus", "Neptune", "Pluto"}
# Чий практичний крок брати для напруженого аспекту: важча, повільніша точка зазвичай і задає виклик
STEP_PRIORITY = ["Chiron", "Mean_Lilith", "Mean_North_Lunar_Node", "Pluto", "Neptune", "Uranus", "Saturn", "Jupiter",
                 "Mars", "Venus", "Mercury", "Moon", "Sun", "Ascendant", "Medium_Coeli"]
FIXED_HOUSE = {"Ascendant": 1, "Medium_Coeli": 10}


def point_house(subject, name):
    if name in FIXED_HOUSE:
        return FIXED_HOUSE[name]
    point = getattr(subject, name.lower(), None) if subject is not None else None
    return _house_number(point) if point is not None else None


def fmt_orb(orb):
    return f"{abs(orb):.1f}".replace(".", ",")


def point_sign(subject, name):
    point = getattr(subject, name.lower(), None) if subject is not None else None
    return getattr(point, "sign", None)


def signs_sentence(subject, p1, p2, used=None):
    """Як кожна точка діє у своєму знаку. Повільні планети пропускаємо: їхній знак спільний для покоління.
    used — спільна множина розділу: точку, вже описану в попередньому аспекті, вдруге не описуємо (23.12.2026,
    рішення користувачки: «Юпітер у Водолії діє…» стояло в чотирьох пунктах поспіль)."""
    pts = [p for p in (p1, p2) if p not in SLOW and point_sign(subject, p) in SIGN_STYLE and p in FIG.ACT
           and (used is None or ("sign", p) not in used)]
    if used is not None:
        used.update(("sign", p) for p in pts)
    if not pts:
        return ""
    signs = [point_sign(subject, p) for p in pts]
    if len(pts) == 2 and signs[0] == signs[1]:
        return FIG.SAME_SIGN.format(loc=SIGN_LOC[signs[0]], style=SIGN_STYLE[signs[0]])
    said = [f"{nc.PLANET_UK.get(p, p)} {SIGN_LOC[s]} {FIG.ACT[p]} {SIGN_STYLE[s]}" for p, s in zip(pts, signs)]
    return ", а ".join(said) + "."


def places_sentence(aspect, p1, p2, h1, h2, variant):
    """Як працює аспект і в яких сферах життя (доми); None, якщо домів немає."""
    n1, n2 = nc.PLANET_UK.get(p1, p1), nc.PLANET_UK.get(p2, p2)
    if not (h1 and h2):
        return None
    if h1 == h2:
        if aspect == "conjunction":
            options = FIG.CONJ_SAME_HOUSE
            return options[variant % len(options)].format(s=FIG.HOUSE_SCENE[h1], h=h1)
        return FIG.ASPECT_HOW[aspect] + " " + FIG.ASPECT_SAME_HOUSE.format(h=h1, s=FIG.HOUSE_SCENE[h1])

    def label(p, n, h):
        return (FIG.ANGLE_LABEL if p in FIXED_HOUSE else FIG.POINT_LABEL).format(n=n, h=h)
    options = FIG.ASPECT_PLACES[aspect]
    text = options[variant % len(options)].format(s1=FIG.HOUSE_SCENE[h1], p1=label(p1, n1, h1),
                                                  s2=FIG.HOUSE_SCENE[h2], p2=label(p2, n2, h2))
    return text.replace(" і у ", " і в ")         # милозвучність: «і в стосунках», а не «і у стосунках»


def aspect_step(aspect, p1, p2, variant, used):
    """Практичний крок без повторів у межах розділу: used — множина вже використаних кроків (оновлюється)."""
    hard = aspect in ("square", "opposition") or (aspect == "conjunction" and {p1, p2} & FIG.CHALLENGING)
    table, lead = (FIG.STEP_HARD, FIG.STEP_LEAD_HARD) if hard else (FIG.STEP_SOFT, FIG.STEP_LEAD_SOFT)
    order = sorted((p for p in (p1, p2) if p in table), key=STEP_PRIORITY.index)
    if not hard:
        order.reverse()                     # для ресурсу — крок особистішої, «швидшої» точки
    # спершу крок однієї з двох точок; якщо обидва вже були в розділі — запасні формулювання, без повторів
    candidates = [table[p] for p in order]
    candidates += FIG.STEP_SPARE_HARD if hard else FIG.STEP_SPARE_SOFT
    for step in candidates:
        if step not in used:
            used.add(step)
            return f"{lead[variant % len(lead)]}{step}."
    return ""


def aspect_details(a, subject=None, variant=0, used=None):
    """Повний текст аспекту: окремий текст пари + як діє кожна точка у своєму знаку + як працює аспект і в яких
    сферах життя (доми) + орб, якщо він щось додає + практичний крок.
    variant — порядковий номер аспекту цього виду в розділі (щоб сусідні не звучали однаково);
    used — спільна для розділу множина вже використаних практичних кроків."""
    used = set() if used is None else used
    p1, p2 = a.p1_name, a.p2_name
    parts = [aspect_text(p1, a.aspect, p2)]
    generation = {p1, p2} <= SLOW
    if subject is not None:
        parts.append(signs_sentence(subject, p1, p2, used))
    places = places_sentence(a.aspect, p1, p2, point_house(subject, p1), point_house(subject, p2), variant)
    parts.append(places or FIG.ASPECT_HOW[a.aspect])
    if generation:
        parts.append(FIG.GENERATION_NOTE)
    orb = round(abs(a.orbit), 1)                # як у заголовку: межі 1° і 3° збігаються з показаним числом
    if orb <= 1:
        n = sum(1 for x in used if x[0] == "orb")          # формулювання орбу чергуються в межах розділу
        used.add(("orb", n))
        parts.append(FIG.ORB_EXACT[n % len(FIG.ORB_EXACT)].format(orb=fmt_orb(orb)))
    elif orb > 3:
        parts.append(FIG.ORB_WIDE.format(orb=fmt_orb(orb)))
    if not generation:                        # аспект покоління: особистий крок тут був би натяжкою
        parts.append(aspect_step(a.aspect, p1, p2, variant, used))
    return " ".join(p for p in parts if p)


def aspects_reading(aspects, limit=MAX_ASPECTS, subject=None):
    """Найточніші основні аспекти (за орбом), без дзеркальних точок і пар «кут — кут».
    subject — карта: тоді в текст додаються доми обох точок (без неї — лише загальна частина)."""
    chosen = []
    for a in aspects:
        if a.aspect not in ASPECT_TEXT or a.p1_name in MIRROR_POINTS or a.p2_name in MIRROR_POINTS:
            continue
        if a.p1_name in ANGLES and a.p2_name in ANGLES:
            continue
        if a.p1_name not in ASPECT_THEMES or a.p2_name not in ASPECT_THEMES:
            continue
        chosen.append(a)
    chosen.sort(key=lambda a: abs(a.orbit))
    items, seen, used = [], {}, set()
    for a in chosen[:limit]:
        label, _ = ASPECT_TEXT[a.aspect]
        p1, p2 = nc.PLANET_UK.get(a.p1_name, a.p1_name), nc.PLANET_UK.get(a.p2_name, a.p2_name)
        variant = seen.get(a.aspect, 0)
        seen[a.aspect] = variant + 1
        items.append({"title": f"{p1} — {label} — {p2} (орб {fmt_orb(a.orbit)}°)",
                      "text": aspect_details(a, subject, variant, used),
                      "key": aspect_key(a.p1_name, a.aspect, a.p2_name),
                      "why": ([W.asp(a)] + ([W.pos(subject, a.p1_name), W.pos(subject, a.p2_name)]
                                            if subject is not None else [])
                              + [W.rule(f"{limit} основних аспектів із найменшим орбом (орбіси бібліотеки), без "
                                        "Десцендента, IC і пари Асцендент — MC")])})
    return items


def aspect_key(p1, aspect, p2):
    """Ключ пункту «Найточніших аспектів»: на нього веде посилання з «Основи карти»."""
    return f"aspect-{p1}-{aspect}-{p2}"


def pair_key(p1, p2):
    """Пара точок у сталому порядку (як у ASPECT_PAIRS) або None, якщо точка не з основного списку."""
    if p1 not in ASPECT_POINT_ORDER or p2 not in ASPECT_POINT_ORDER:
        return None
    return tuple(sorted((p1, p2), key=ASPECT_POINT_ORDER.index))


def aspect_text(p1, aspect, p2):
    """Окремий текст для пари планет; якщо варіанта немає — загальний шаблон за темами."""
    texts = ASPECT_PAIRS.get(pair_key(p1, p2), {})
    own = texts.get(ASPECT_VARIANT[aspect]) or texts.get("all")
    if own:
        return own
    _, general = ASPECT_TEXT[aspect]
    return f"Теми: «{ASPECT_THEMES[p1]}» та «{ASPECT_THEMES[p2]}». {general}"


def balance(subject):
    """Розподіл десяти планет за стихіями та хрестами."""
    elements = {e: 0 for e in ("вогонь", "земля", "повітря", "вода")}
    modalities = {m: 0 for m in ("кардинальний", "фіксований", "мутабельний")}
    planets = {e: [] for e in elements}
    for attr in TEN:
        sign = getattr(subject, attr).sign
        elements[ELEMENT[sign]] += 1
        modalities[MODALITY[sign]] += 1
        planets[ELEMENT[sign]].append(attr)
    lines = ["Десять планет за стихіями: " + ", ".join(f"{e} {n}" for e, n in elements.items()) + "."]
    lines += [ELEMENT_STRONG[e] for e, n in elements.items() if n >= 4]
    lines += [ELEMENT_WEAK[e] for e, n in elements.items() if n <= 1]
    if not any(n >= 4 or n <= 1 for n in elements.values()):
        lines.append(EVEN_ELEMENTS)
    lines.append("За хрестами: " + ", ".join(f"{m} {n}" for m, n in modalities.items()) + ".")
    top = max(modalities.values())
    leaders = [m for m, n in modalities.items() if n == top]
    if len(leaders) == 1 and top >= 5:
        lines.append(MODALITY_TEXT[leaders[0]])
    return {"elements": elements, "modalities": modalities, "lines": lines, "planets": planets}


def balance_items(subject):
    """Докладні пункти «Балансу стихій»: кожна стихія з планетами, активні/сприйнятливі стихії, хрести."""
    import texts_core as C
    from texts_detail import ELEMENT_FEED
    b = balance(subject)
    items = []
    for element, n in b["elements"].items():
        names = [f"{nc.PLANET_UK[lib_name(a)]} {SIGN_LOC[getattr(subject, a).sign]}" for a in b["planets"][element]]
        parts = [C.ELEMENT_ROLE[element],
                 C.ELEMENT_PLANETS[len(names) > 1].format(planets=", ".join(names)) if names
                 else C.ELEMENT_NO_PLANETS]
        if n >= 4:
            parts += [ELEMENT_STRONG[element], C.ELEMENT_STRONG_STEP[element]]
        elif n <= 1:
            parts += [ELEMENT_WEAK[element], C.ELEMENT_FEED_LINE.format(feed=ELEMENT_FEED[element])]
        else:
            parts.append(C.ELEMENT_MID[element])
        items.append({"title": f"{element.capitalize()}: {n} з 10", "text": euphony(" ".join(parts)),
                      "element": element, "count": n,
                      "why": [W.count_line(element.capitalize(), b["planets"][element], subject),
                              W.rule("рахуємо 10 планет за стихією знака; сильна — від 4, слабка — до 1")]})
    active = b["elements"]["вогонь"] + b["elements"]["повітря"]
    receptive = 10 - active
    key = "active" if active > receptive else "receptive" if receptive > active else "equal"
    items.append({"title": C.POLARITY_TITLE, "polarity": key,
                  "text": f"{C.POLARITY_LINE.format(active=active, receptive=receptive)} {C.POLARITY_TEXT[key]}",
                  "why": [W.count_line("Вогонь і повітря (активні)", b["planets"]["вогонь"] + b["planets"]["повітря"],
                                       subject),
                          W.count_line("Земля й вода (сприйнятливі)", b["planets"]["земля"] + b["planets"]["вода"],
                                       subject)]})
    m = b["modalities"]
    top = max(m.values())
    leaders = [k for k, v in m.items() if v == top]
    parts = [C.MODALITY_LINE.format(**m), C.MODALITY_ROLE]
    if len(leaders) > 1 or top - min(m.values()) <= 1:
        parts.append(C.MODALITY_EVEN)
    elif top >= 5:
        parts.append(MODALITY_TEXT[leaders[0]])
    else:
        parts.append(C.MODALITY_MID[leaders[0]])
    parts += [C.MODALITY_WEAK[k] for k, v in m.items() if v <= 1]
    items.append({"title": C.MODALITY_TITLE, "text": " ".join(parts), "modalities": m,
                  "why": [W.count_line(k.capitalize() + " хрест", [a for a in TEN if MODALITY[getattr(subject, a).sign] == k],
                                       subject) for k in m]
                  + [W.rule("рахуємо 10 планет за хрестом знака; переважає — від 5")]})
    return b, items


def build_reading(subject, aspects):
    """Повне тлумачення: список розділів {title, intro, items: [{title, text}]}."""
    import notime
    if notime.of(subject) is not None:          # без часу народження — окреме складання (notime_reading.py)
        import notime_reading
        return notime_reading.build_reading(subject)
    import chart_base   # тут, а не вгорі: chart_base і houses самі використовують цей модуль
    import houses
    import minor_reading

    three = big_three(subject, aspects)
    summary = ", ".join(i["title"] for i in three)
    base = chart_base.build_base(subject, aspects)
    bal, bal_items = balance_items(subject)
    return {
        "summary": summary,
        "keywords": base["keywords"],
        "portrait": base["portrait"],
        "disclaimer": DISCLAIMER,
        "sections": [
            {"title": base["title"], "intro": base["intro"], "items": base["items"],
             "show_first": base["show_first"]},
            {"title": "Головне: Сонце, Місяць і асцендент", "intro": B3.INTRO, "items": three},
            {"title": "Баланс стихій", "intro": BALANCE_INTRO, "items": bal_items, "balance": bal},
            {"title": "Планети в знаках і домах", "intro": SECTION_INTRO["planets"],
             "items": planets_reading(subject, aspects)},
            houses.houses_section(subject),
            {"title": "Найточніші аспекти", "intro": SECTION_INTRO["aspects"].format(n=MAX_ASPECTS),
             "items": aspects_reading(aspects, subject=subject), "show_first": ASPECTS_SHOW_FIRST,
             # квінтилі й напівсекстилі (02.12.2026) — окремим підрозділом після основних, окремим списком
             "minor": minor_reading.section(subject, aspects)},
        ],
    }
