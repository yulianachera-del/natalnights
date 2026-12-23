"""Основа карти: що насамперед кидається в око астрологу.

Усе виводиться з положень, які порахувала бібліотека, за чіткими правилами (скупчення, кути, управитель,
домінанта, форма карти, фігури аспектів, рецепції, стихії, півкулі, фаза Місяця). Кожен висновок називає
дані, на яких стоїть, пояснює, що це означає, і має образ-метафору. Тут немає астрономічних обчислень:
лише різниці між уже готовими довготами.
"""
import re
from itertools import combinations

import natal_core as nc
import interpret as it
import texts_figures as FIG
import texts_detail as D
import texts_practice as PR
import texts_base_art as ART
import texts_big3 as B3
import why as W
from texts_core import SIGN_STYLE
from interpret_texts import (
    SIGN_THEME, SIGN_KEYWORDS, PLANET_CORE, PLANET_KEYWORDS, ELEMENT_KEYWORDS, MODALITY_KEYWORDS, ELEMENT_GEN,
    ELEMENT_MISSING, ELEMENT_TRINE, ANGLE_TEXT, HEMISPHERE_TEXT, LUNAR_PHASES,
    PLANET_ARCHETYPE, SIGN_SYMBOL, STELLIUM_SIGN, STELLIUM_HOUSE, ANGLE_IMAGE, ANGLE_PLANET, DOMINANT_TEXT,
    RULER_HOUSE, PATTERN_IMAGE, LUNAR_IMAGES, ELEMENT_DOMINANT, ELEMENT_MISSING_IMAGE,
    MODALITY_DEEP, HEMISPHERE_IMAGE, UNASPECTED_TEXT, UNASPECTED_IMAGE, RETRO_IMAGE, RULER_IMAGE,
    CHART_SHAPES, RECEPTION_TEXT, SINGLETON_TEXT, SIGN_GEN,
)

TEN = it.TEN
ART_STEPS = "Що можна зробити:"
NAME = {attr: name for attr, name, _, _ in it.PLANETS}
CORE = [a.capitalize() for a in TEN] + ["Ascendant", "Medium_Coeli"]   # назви точок, як у бібліотеці
OUTER = {"Uranus", "Neptune", "Pluto"}

RULER_MODERN = {"Ari": "mars", "Tau": "venus", "Gem": "mercury", "Can": "moon", "Leo": "sun", "Vir": "mercury",
                "Lib": "venus", "Sco": "pluto", "Sag": "jupiter", "Cap": "saturn", "Aqu": "uranus", "Pis": "neptune"}
RULER_TRADITIONAL = {**RULER_MODERN, "Sco": "mars", "Aqu": "saturn", "Pis": "jupiter"}
OUTER_OWN_SIGN = {"uranus": "Aqu", "neptune": "Pis", "pluto": "Sco"}

ANGLE_ORB = 8.0          # планета ближче до кута — кутова (найсильніша)
TIGHT_ORB = 1.0          # найточніший аспект показуємо, якщо орб не більший
STELLIUM = 3             # стільки планет в одному знаку чи домі — скупчення
HEMISPHERE_MAJORITY = 7  # стільки з 10 планет в одній половині карти — акцент

ELEMENT_SYMBOL = {"вогонь": "вогнище", "земля": "родючий ґрунт", "повітря": "вітер", "вода": "глибока річка"}
HEMISPHERE_SYMBOL = {"below": "коріння", "above": "висока крона", "east": "капітан", "west": "танець удвох"}
SHAPE_SYMBOL = {"bundle": "лінза", "bowl": "чаша", "bucket": "відро з ручкою", "locomotive": "локомотив",
                "seesaw": "гойдалка", "splash": "зоряне небо"}


def point_name(kname):
    """Українська назва точки за назвою з бібліотеки («Sun» -> «Сонце»)."""
    return nc.PLANET_UK.get(kname, kname)


def arc(a, b):
    return abs((a - b + 180) % 360 - 180)


def plural_planets(n):
    if n % 10 == 1 and n % 100 != 11:
        return f"{n} планета"
    if 2 <= n % 10 <= 4 and not 12 <= n % 100 <= 14:
        return f"{n} планети"
    return f"{n} планет"


def house_of(point):
    return it._house_number(point)


def house_of_longitude(s, lon):
    """Номер дому, у який потрапляє довгота, за куспідами, що їх порахувала бібліотека."""
    cusps = [getattr(getattr(s, f"{h}_house", None), "abs_pos", None) for h in nc.HOUSE_ATTRS]
    if None in cusps:                   # карта без часу народження (notime.View): домів немає
        return None
    import notime
    if notime.of(s) is not None:        # та сама карта без часу, передана як є (полуденні куспіди — не її доми)
        return None
    for i in range(12):
        start, end = cusps[i], cusps[(i + 1) % 12]
        if (lon - start) % 360 < (end - start) % 360:
            return i + 1
    return None


def major_aspects(aspects):
    """Основні аспекти між 10 планетами, асцендентом і MC (без пари асцендент — MC)."""
    out = []
    for a in aspects:
        if a.aspect in it.ASPECT_TEXT and a.p1_name in CORE and a.p2_name in CORE \
                and {a.p1_name, a.p2_name} != {"Ascendant", "Medium_Coeli"}:
            out.append(a)
    return out


def house_suffix(point):
    """«, 4-й дім» — якщо дім відомий, інакше порожньо."""
    h = house_of(point)
    return f", {h}-й дім" if h else ""


def names_with_place(s, attrs, sign=True):
    """«Сонце (у Близнюках, 8-й дім), Місяць (…)» — планети з їхнім знаком і домом; sign=False — лише дім."""
    def place(p):
        if sign:
            return f" ({it.SIGN_LOC[p.sign]}{house_suffix(p)})"
        return f" ({house_suffix(p)[2:]})" if house_suffix(p) else ""
    return ", ".join(NAME[a] + place(getattr(s, a)) for a in attrs)


def gifts(attrs):
    return "Кожна планета додає свого: " + ", ".join(f"{NAME[a]} — {D.PLANET_GIFT[a]}" for a in attrs) + "."


def acts_in_sign(attr, sign):
    """«Марс у Козерозі діє зважено й витривало…» — як планета проявляється у своєму знаку."""
    return f"{NAME[attr]} {it.SIGN_LOC[sign]} діє {SIGN_STYLE[sign]}."


def finding(kind, weight, title, text, image, pillar=None, symbol=None, planets=(), keywords=(), paragraphs=None,
            steps=None, why=None):
    """Висновок «Основи». paragraphs/steps (28.11.2026) — художні абзаци й «Що можна зробити:»; text — усе разом
    (для тестів, читання вголос, хвилин читання)."""
    if paragraphs:
        text = " ".join(paragraphs) + (" " + ART_STEPS + " " + " ".join(f"{k}: {v}" for k, v in steps)
                                       if steps else "")
    return {"kind": kind, "weight": weight, "title": title, "text": text, "image": image, "pillar": pillar,
            "symbol": symbol, "planets": set(planets), "keywords": list(keywords),
            "paragraphs": [it.euphony(p) for p in paragraphs or []],
            "steps": [(it.euphony(f"{k}.")[:-1], it.euphony(v)) for k, v in steps or []],
            "why": W.dedupe(why or [])}       # «Чому так?» — з яких даних висновок (why.py, 06.12.2026)


def practical(text):
    """«Практично: ведіть список…» → «ведіть список…» (порада для блоку «Що можна зробити:»)."""
    text = re.sub(r"^(Практично|Як на це спиратися|Конкретний крок)\s*:\s*", "", text.strip())
    text = text[0].lower() + text[1:] if text and not text[:2].isupper() else text
    return text if text.endswith((".", "!", "?")) else text + "."


def count_planets(n):
    """«Чотири планети» — словами для вступу (3–10), інакше цифрою."""
    word = ART.COUNT_WORDS.get(n)
    return f"{word} {plural_planets(n).split(' ', 1)[1]}" if word else plural_planets(n).capitalize()


def tr_count(n, one, few, many):
    import transits
    return transits.count_word(n, one, few, many)


def swing_short(s, a, b):
    """Гойдалка між двома сферами без повторного переліку точок (вони вже названі у вступі)."""
    ha, hb = point_house(s, a), point_house(s, b)
    if ha and hb and ha != hb:
        area_a, area_b = it.HOUSE_AREA[ha], it.HOUSE_AREA[hb]
        return (f"Тож життя схоже на гойдалку: коли ви вкладаєтеся {v(area_a)} {area_a}, вас тягне {v(area_b)} "
                f"{area_b}, і навпаки.")
    return "Дві потреби тягнуть у різні боки, і рівновага між ними рідко буває сталою."


def deg(x):
    """2.6 → «2,6»."""
    return f"{x:.1f}".replace(".", ",")


# ------------------------------------------------------------------ правила

def stelliums(s):
    out, sign_sets = [], []
    by_sign = {}
    for attr in TEN:
        by_sign.setdefault(getattr(s, attr).sign, []).append(attr)
    for sign, attrs in by_sign.items():
        if len(attrs) < STELLIUM:
            continue
        names = ", ".join(NAME[a] for a in attrs)
        houses = {house_of(getattr(s, a)) for a in attrs}
        meaning, image = STELLIUM_SIGN[sign]
        title = f"Скупчення планет {it.SIGN_LOC[sign]}"
        paras = [ART.STELLIUM_LEAD.format(count=count_planets(len(attrs)), loc=it.SIGN_LOC[sign],
                                          names=names) + " " + meaning,
                 ART.STELLIUM_GIFTS.format(gifts=", ".join(f"{NAME[a]} — {D.PLANET_GIFT[a]}" for a in attrs)) + " "
                 + ART.STELLIUM_LIFE.format(life=D.STELLIUM_LIFE[sign])]
        opp = it.opposite(sign)
        both = sign in ART.STELLIUM_BOTH          # поради знака й протилежного знака збігаються — одна спільна
        steps = [] if both else [(f"Скупчення {it.SIGN_LOC[sign]}", ART.STELLIUM_STEP[sign])]
        if len(houses) == 1 and None not in houses:
            house = houses.pop()
            paras.append(ART.STELLIUM_IN_HOUSE.format(h=house, text=STELLIUM_HOUSE[house]))
            title += f" і в {house}-му домі"
            steps.append((f"Скупчення у {house}-му домі", "спрямовуйте цю силу " + B3.HOUSE_APPLY[house] + "."))
        paras.append(ART.STELLIUM_BALANCE.format(opp=B3.SIGN_NOM[opp], balance=D.STELLIUM_BALANCE[sign]))
        if both:
            steps.insert(0, (ART.STEP_STELLIUM_BOTH.format(loc=it.SIGN_LOC[sign], opp=SIGN_GEN[opp]),
                             ART.STELLIUM_BOTH[sign]))
        else:
            steps.append((f"Якість протилежного знака, {SIGN_GEN[opp]}", "вчіться " + D.STELLIUM_BALANCE[sign] + "."))
        out.append(finding("stellium", 6 + len(attrs), title, "", image,
                           pillar=f"скупчення планет {it.SIGN_LOC[sign]} ({SIGN_THEME[sign]})",
                           symbol=SIGN_SYMBOL[sign], planets=attrs, keywords=SIGN_KEYWORDS[sign],
                           paragraphs=paras, steps=steps,
                           why=[W.pos(s, a) for a in attrs]
                           + [W.rule(f"скупчення — від {STELLIUM} з 10 планет в одному знаку"
                                     + (" (тут вони ще й в одному домі)" if " домі" in title else ""))]))
        sign_sets.append(set(attrs))
    by_house = {}
    for attr in TEN:
        by_house.setdefault(house_of(getattr(s, attr)), []).append(attr)
    for house, attrs in sorted(by_house.items(), key=lambda kv: kv[0] or 0):
        if house is None or len(attrs) < STELLIUM or any(set(attrs) <= ss for ss in sign_sets):
            continue
        names = ", ".join(f"{NAME[a]} ({it.SIGN_LOC[getattr(s, a).sign]})" for a in attrs)
        opp = (house + 5) % 12 + 1
        paras = [ART.STELLIUM_HOUSE_LEAD.format(count=count_planets(len(attrs)), h=house, names=names,
                                                text=STELLIUM_HOUSE[house]) + " "
                 + ART.STELLIUM_HOUSE_SCENE.format(scene=FIG.HOUSE_SCENE[house]),
                 D.STELLIUM_HOUSE_BALANCE.format(h=opp, topic=FIG.HOUSE_TOPIC[opp])]
        steps = [(f"Скупчення у {house}-му домі", "спрямовуйте цю силу " + B3.HOUSE_APPLY[house] + "."),
                 (f"Протилежний, {opp}-й дім", "щотижня давайте час і цій сфері: " + FIG.HOUSE_TOPIC[opp] + ".")]
        out.append(finding("stellium_house", 5 + len(attrs), f"Скупчення планет у {house}-му домі", "",
                           "Осередок, де збирається найбільше сил.",
                           pillar=f"скупчення планет у {house}-му домі", symbol="осередок сил", planets=attrs,
                           paragraphs=paras, steps=steps,
                           why=[W.pos(s, a) for a in attrs] + [W.cusp(s, house), W.cusp(s, house % 12 + 1),
                                W.rule(f"скупчення — від {STELLIUM} з 10 планет в одному домі")]))
    return out


def angles(s):
    asc, mc = s.ascendant.abs_pos, s.medium_coeli.abs_pos
    points = {"Ascendant": asc, "Descendant": asc + 180, "Medium_Coeli": mc, "Imum_Coeli": mc + 180}
    out = []
    for attr in TEN:
        lon = getattr(s, attr).abs_pos
        angle, orb = min(((k, arc(lon, v)) for k, v in points.items()), key=lambda kv: kv[1])
        if orb > ANGLE_ORB:
            continue
        where, meaning = ANGLE_TEXT[angle]
        paras = [ART.ANGLE_LEAD.format(name=NAME[attr], core=PLANET_CORE[attr], where=where,
                                       near=ART.ANGLE_NEAR[orb <= 3] + deg(orb)) + " "
                 + meaning,
                 ANGLE_PLANET[angle][attr]
                 + ("" if attr.capitalize() in OUTER else " " + acts_in_sign(attr, getattr(s, attr).sign))]
        steps = [(f"{NAME[attr]} {where.split(',')[0]}", practical(D.ANGLE_USE[angle]))]
        f = finding("angle", 7 if orb <= 3 else 5, f"{NAME[attr]} {where}", "", ANGLE_IMAGE[angle],
                    pillar=f"{NAME[attr]} {where.split(',')[0]} ({PLANET_CORE[attr]})", symbol=PLANET_ARCHETYPE[attr],
                    planets=[attr], keywords=PLANET_KEYWORDS[attr], paragraphs=paras, steps=steps,
                    why=angle_why(s, attr, angle, orb))
        f.update(attr=attr, angle=angle, orb=orb, where=where)
        out.append(f)
    return out


def angle_why(s, attr, angle, orb):
    """Планета біля кута: її положення, сам кут (Десцендент і IC — навпроти Асцендента й MC) і відстань."""
    lines = [W.pos(s, attr)]
    if angle in ("Ascendant", "Medium_Coeli"):
        lines.append(W.pos(s, angle))
    else:
        base = s.ascendant.abs_pos if angle == "Descendant" else s.medium_coeli.abs_pos
        lines.append(W.pos_lon(W.name(angle), base + 180))
    lines.append(f"Від {NAME[attr]} до {W.name(angle)}: {W.degrees(orb)}")
    lines.append(W.rule(f"планета ближче {ANGLE_ORB:.0f}° до кута — кутова, до 3° — найсильніша"))
    return lines


def chart_ruler(s):
    sign = s.ascendant.sign
    modern, trad = RULER_MODERN[sign], RULER_TRADITIONAL[sign]
    p = getattr(s, modern)
    house = house_of(p)
    first = ART.RULER_LEAD.format(loc=it.SIGN_LOC[sign], name=NAME[modern], ploc=it.SIGN_LOC[p.sign], h=house,
                                  house_text=RULER_HOUSE[house])
    dig = it.dignity(modern, p.sign)
    if dig:
        first += " " + it.DIGNITY_TEXT[dig]
    elif OUTER_OWN_SIGN.get(modern) == p.sign:
        first += " Планета стоїть у знаку, яким сама управляє, тож її сила тут виражена особливо чисто."
    first += " " + ART.RULER_STYLE.format(style=SIGN_STYLE[p.sign])
    paras = [first]
    steps = []
    if house in D.RULER_RETURN:
        steps.append((ART.RULER_STEP_RETURN, "повертайтеся до " + D.RULER_RETURN[house].replace(": ", " — ", 1) + "."))
    if modern in PR.HOUSE_STEP and house:
        steps.append((f"{NAME[modern]} у {house}-му домі", PR.HOUSE_STEP[modern][house] + "."))
    planets = [modern]
    if trad != modern:
        q = getattr(s, trad)
        qh = house_of(q)
        paras.append(ART.RULER_TRAD.format(sign_gen=SIGN_GEN[sign], trad=NAME[trad], loc=it.SIGN_LOC[q.sign], h=qh,
                                           area=it.HOUSE_AREA[qh]))
        if qh:
            steps.append((f"{NAME[trad]} у {qh}-му домі", PR.HOUSE_STEP[trad][qh] + "."))
        planets.append(trad)
    return finding("ruler", 4.5, f"Управитель карти: {NAME[modern]}", "",
                   RULER_IMAGE.format(archetype=PLANET_ARCHETYPE[modern], planet=NAME[modern]),
                   pillar=f"управитель карти {NAME[modern]} у {house}-му домі", symbol="кермо",
                   planets=planets, keywords=PLANET_KEYWORDS[modern], paragraphs=paras, steps=steps,
                   why=[W.pos(s, "ascendant"), W.ruler(sign, modern), W.pos(s, modern)]
                   + ([W.ruler(sign, trad, True), W.pos(s, trad)] if trad != modern else [])
                   + [W.rule("управитель карти — планета, що управляє знаком Асцендента")])


def dominant(s, aspects, angle_findings=()):
    """Найсильніша планета за сумою ознак, кожна з яких названа в поясненні. Якщо вона ж стоїть на куті —
    пункт про кут вливається сюди (angle_findings), щоб не повторювати ту саму планету двічі (28.11.2026)."""
    no_time = getattr(s, "no_time", False)       # без часу народження (notime.py): кутів і управителя карти немає
    asc_sign = None if no_time else s.ascendant.sign
    angle_points = {}
    if not no_time:
        asc, mc = s.ascendant.abs_pos, s.medium_coeli.abs_pos
        angle_points = {"асценденті": asc, "десценденті": asc + 180, "MC": mc, "IC": mc + 180}
    counts = {a: 0 for a in TEN}
    for a in major_aspects(aspects):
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
        if asc_sign and RULER_MODERN[asc_sign] == attr:
            score += 3
            why.append("це управитель карти")
        elif asc_sign and RULER_TRADITIONAL[asc_sign] == attr:
            score += 2
            why.append("це традиційний управитель асцендента")
        angle, orb = min(((k, arc(p.abs_pos, v)) for k, v in angle_points.items()), key=lambda kv: kv[1],
                         default=(None, 999))
        if orb <= ANGLE_ORB:
            score += 5 if orb <= 3 else 3
            why.append(f"стоїть на {angle} ({deg(orb)}°)")
        dig = it.dignity(attr, p.sign)
        if dig in ("обитель", "екзальтація"):
            score += 2
            why.append("у власному знаку" if dig == "обитель" else "в екзальтації")
        elif OUTER_OWN_SIGN.get(attr) == p.sign:
            score += 1
            why.append("у знаку, яким управляє")
        if RULER_MODERN[s.sun.sign] == attr and attr != "sun":
            score += 1
            why.append("управляє знаком Сонця")
        if RULER_MODERN[s.moon.sign] == attr and attr != "moon":
            score += 1
            why.append("управляє знаком Місяця")
        if counts[attr]:
            score += 0.5 * counts[attr]
            why.append("має " + tr_count(counts[attr], "тісний аспект", "тісні аспекти", "тісних аспектів"))
        if best is None or score > best[0]:
            best = (score, attr, why)
    _, attr, why = best
    p = getattr(s, attr)
    meaning, image = DOMINANT_TEXT[attr]
    lead = ART.DOMINANT_LEAD_F if ART.PRONOUN[attr] == "вона" else ART.DOMINANT_LEAD
    paras = [lead.format(name=NAME[attr], core=PLANET_CORE[attr], why=", ".join(why)),
             meaning + " " + ART.DOMINANT_LIFE.format(life=D.DOMINANT_LIFE[attr])]
    steps = [(f"{NAME[attr]}-домінанта", D.DOMINANT_PRACTICE[attr] + ".")]
    title = f"Домінанта карти: {NAME[attr]} ({PLANET_ARCHETYPE[attr]})"
    merged = next((f for f in angle_findings if f.get("attr") == attr), None)
    if merged:                                     # та сама планета на куті — один пункт
        where, ang = merged["where"], merged["angle"]
        paras.append(ANGLE_TEXT[ang][1] + " " + ANGLE_PLANET[ang][attr])
        steps.append((f"{NAME[attr]} {where.split(',')[0]}", practical(D.ANGLE_USE[ang])))
        title = f"Домінанта карти: {NAME[attr]} {where.split(',')[0]} ({PLANET_ARCHETYPE[attr]})"
    h = house_of(p)
    if h:
        paras.append(ART.DOMINANT_ARENA.format(acts=acts_in_sign(attr, p.sign), h=h, topic=FIG.HOUSE_TOPIC[h]))
        if attr in PR.HOUSE_STEP:
            steps.append((f"{NAME[attr]} у {h}-му домі", PR.HOUSE_STEP[attr][h] + "."))
    me = attr.capitalize()
    f = finding("dominant", 6, title, "", image, pillar=f"домінанта {NAME[attr]} ({PLANET_CORE[attr]})",
                symbol=PLANET_ARCHETYPE[attr], planets=[attr], keywords=PLANET_KEYWORDS[attr], paragraphs=paras,
                steps=steps,
                why=[W.pos(s, attr)] + [f"Ознака: {w}" for w in why]
                + [W.asp(a) for a in major_aspects(aspects) if me in (a.p1_name, a.p2_name) and abs(a.orbit) <= 6]
                + [W.rule("домінанта — планета з найбільшою сумою ознак: управитель карти, кут (до 8°), власний "
                          "знак чи екзальтація, управління знаком Сонця чи Місяця, тісні аспекти (до 6°); "
                          "Сонце й Місяць мають додаткову вагу")])
    f["attr"] = attr
    f["merged_angle"] = merged is not None
    if merged:
        f["weight"] = max(f["weight"], merged["weight"])
    return f


def empty_houses(s, start, span):
    """Доми без жодної з десяти планет, що лежать у порожній дузі (від start довжиною span)."""
    if not hasattr(s, "first_house"):
        return []
    occupied = {house_of(getattr(s, a)) for a in TEN}
    if None in occupied:                       # доми планет невідомі — нічого не стверджуємо
        return []
    found = []
    for k in range(5, int(span) - 4, 5):
        h = house_of_longitude(s, (start + k) % 360)
        if h and h not in occupied and h not in found:
            found.append(h)
    return found


def chart_shape(s):
    """Форма карти за Марком Едмундом Джонсом. Показуємо лише чіткі випадки, без «розкиду» (splay)."""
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
        for i, (lon, attr) in enumerate(lons):          # «Відро»: дев'ять у півколі, одна окремо
            rest = [v for j, (v, _) in enumerate(lons) if j != i]
            rest_gaps = [(rest[(k + 1) % 9] - rest[k]) % 360 for k in range(9)]
            if 360 - max(rest_gaps) <= 180 and min(arc(lon, v) for v in rest) >= 30:
                key, planet = "bucket", attr
                break
        if key is None:
            big = sorted(gaps, reverse=True)
            (g1, i1), (g2, i2) = big[0], big[1]
            group = (i2 - i1) % 10
            if g1 >= 60 and g2 >= 60 and 3 <= group <= 7:       # дві групи по 3+ планети з двома порожнечами
                key = "seesaw"
            elif biggest >= 120:
                key = "locomotive"
            elif biggest <= 60 and len({getattr(s, a).sign for a in TEN}) >= 7:
                key = "splash"
    if key is None:
        return []
    title, text, image = CHART_SHAPES[key]
    if planet:
        text = text.format(planet=NAME[planet], core=PLANET_CORE[planet])
        title = f"{title}: ручка — {NAME[planet]}"
    paras = [text]
    if key in ("bundle", "bowl", "locomotive"):
        # провідна планета — перша після порожнечі за ходом знаків: вона «веде» групу в добовому русі неба
        lead = lons[(after + 1) % 10][1]
        extra = D.SHAPE_LEAD.format(planet=NAME[lead], core=PLANET_CORE[lead])
        empty = empty_houses(s, values[after], biggest)
        if empty:
            listed = ", ".join(f"{h}-й" for h in empty[:-1]) + (" і " if len(empty) > 1 else "") + f"{empty[-1]}-й"
            extra += " " + D.SHAPE_EMPTY.format(houses=f"{listed} {'доми' if len(empty) > 1 else 'дім'}",
                                                topics="; ".join(FIG.HOUSE_TOPIC[h] for h in empty))
        paras.append(extra)
    steps = [(title.split(":")[0].replace("Форма карти ", "Форма "), ART.SHAPE_STEP[key])]
    first, last = lons[(after + 1) % 10], lons[after]
    lines = [f"Усі 10 планет займають {W.degrees(span)} кола: від {NAME[first[1]]} до {NAME[last[1]]}",
             f"Найбільший порожній проміжок: {W.degrees(biggest)}"]
    if planet:
        lines += [W.pos(s, planet), f"Від {NAME[planet]} до найближчої планети: "
                  f"{W.degrees(min(arc(getattr(s, planet).abs_pos, v_) for v_, a_ in lons if a_ != planet))}"]
    if key in ("bundle", "bowl", "locomotive"):
        lines.append(f"Перша планета після порожнечі (провідна): {NAME[lons[(after + 1) % 10][1]]}")
    lines.append(W.rule(SHAPE_RULE[key]))
    return [finding("shape", 4, title, "", image, pillar=title[0].lower() + title[1:],
                    symbol=SHAPE_SYMBOL[key], planets=[planet] if planet else [], paragraphs=paras, steps=steps,
                    why=lines)]


SHAPE_RULE = {
    "bundle": "в'язка — усі 10 планет у межах 120°",
    "bowl": "чаша — усі 10 планет у межах 180°",
    "bucket": "відро — 9 планет у межах 180°, а одна окремо, щонайменше за 30° від інших",
    "seesaw": "гойдалка — дві групи по 3+ планети, між ними дві порожнечі від 60°",
    "locomotive": "локомотив — одна порожнеча від 120°, решта кола заповнена",
    "splash": "розсип — жодної порожнечі понад 60°, планети щонайменше в 7 знаках",
}


# ------------------------------------------------------------------ фігури аспектів
# Текст фігури складається з конкретних частин (texts_figures.py): які потреби стикаються, у яких сферах життя
# (доми), як це виглядає під тиском, стиль хреста, зрілий прояв, противага й один практичний крок.

POINT_ATTR = {**{a.capitalize(): a for a in TEN}, "Ascendant": "ascendant", "Medium_Coeli": "medium_coeli"}
FIXED_HOUSE = {"Ascendant": 1, "Medium_Coeli": 10}       # кути самі починають ці доми


def point_sign(s, p):
    return getattr(getattr(s, POINT_ATTR.get(p, ""), None), "sign", None)


def point_house(s, p):
    if p in FIXED_HOUSE:
        return FIXED_HOUSE[p]
    obj = getattr(s, POINT_ATTR.get(p, ""), None)
    try:
        return house_of(obj) if obj is not None and getattr(obj, "house", None) else None
    except (KeyError, AttributeError, ValueError, TypeError):
        return None


def at(s, p):
    """« (у Водолії, 4-й дім)» — де стоїть точка; для асцендента й MC — лише знак; якщо даних немає — порожньо."""
    sign, house = point_sign(s, p), point_house(s, p)
    if sign is None:
        return ""
    return f" ({it.SIGN_LOC[sign]})" if p in FIXED_HOUSE or not house else f" ({it.SIGN_LOC[sign]}, {house}-й дім)"


def v(words):
    """Прийменник «в» / «у» перед словом (милозвучність: «у власну», «в дім»)."""
    return "у" if words[:1].lower() in ("в", "ф") else "в"


def swing(s, a, b):
    """Речення про опозицію як гойдалку між двома сферами життя (якщо доми відомі й різні)."""
    ha, hb = point_house(s, a), point_house(s, b)
    if ha and hb and ha != hb:
        area_a, area_b = it.HOUSE_AREA[ha], it.HOUSE_AREA[hb]
        return (f"{point_name(a)}{at(s, a)} і {point_name(b)}{at(s, b)} стоять навпроти одне одного, тож життя "
                f"схоже на гойдалку: коли ви вкладаєтеся {v(area_a)} {area_a}, вас тягне {v(area_b)} {area_b}, "
                f"і навпаки.")
    return (f"{point_name(a)}{at(s, a)} і {point_name(b)}{at(s, b)} стоять навпроти одне одного: дві потреби тягнуть "
            f"у різні боки, і рівновага між ними рідко буває сталою.")


def common_cross(s, pts):
    """Хрест (кардинальний / фіксований / мутабельний), якщо всі точки фігури в ньому; інакше None."""
    signs = [point_sign(s, p) for p in pts]
    if None in signs:
        return None
    crosses = {it.MODALITY[x] for x in signs}
    return crosses.pop() if len(crosses) == 1 else None


def tsquare_text(s, a, b, c):
    """Тау-квадрат: (абзаци, поради)."""
    paras = [ART.TSQUARE_LEAD.format(a=point_name(a) + at(s, a), b=point_name(b) + at(s, b), c=point_name(c) + at(s, c))
             + " " + ART.TSQUARE_NEEDS.format(need_a=FIG.NEED[a], need_b=FIG.NEED[b], c=point_name(c),
                                             need_c=FIG.NEED[c])]
    hc = point_house(s, c)
    second = swing_short(s, a, b)
    where = f" саме через {it.HOUSE_AREA[hc]}" if hc else ""
    second += f" Ця напруга проривається назовні{where}. " + ART.TSQUARE_APEX.format(stress=FIG.STRESS[c])
    paras.append(second)
    cross = common_cross(s, (a, b, c))
    paras.append((FIG.CROSS_STYLE[cross] + " " if cross else "") + ART.TSQUARE_MATURE.format(mature=FIG.MATURE[c]))
    steps = []
    apex = getattr(s, POINT_ATTR.get(c, ""), None)
    if apex is not None and hasattr(s, "first_house"):
        release = (apex.abs_pos + 180) % 360
        house = house_of_longitude(s, release)
        if house:
            sign = it.SIGN_ORDER[int(release // 30)]
            paras.append(ART.TSQUARE_RELEASE.format(h=house, topic=FIG.HOUSE_TOPIC[house], sign_gen=SIGN_GEN[sign]))
            steps.append((ART.STEP_RELEASE_HOUSE.format(h=house),
                          f"коли тиск зростає, вам допомагає {FIG.RELEASE_HOUSE[house]}."))
            steps.append((ART.STEP_RELEASE_SIGN.format(sign_gen=SIGN_GEN[sign]), "вчіться " + FIG.RELEASE_SIGN[sign] + "."))
    steps.append((ART.STEP_APEX.format(c=point_name(c)), FIG.STEP[c] + "."))
    ha, hb = point_house(s, a), point_house(s, b)
    if ha and hb and ha != hb:
        steps.append((ART.STEP_SWING.format(a=point_name(a), b=point_name(b)), ART.SWING_STEP))
    return paras, steps


def cross_text(s, a, b, c, d):
    names = ", ".join(point_name(x) for x in sorted({a, b, c, d}, key=CORE.index))
    paras = [ART.CROSS_LEAD.format(names=names),
             f"Перша пара: з одного боку, {FIG.NEED[a]}, з другого — {FIG.NEED[b]}. {swing(s, a, b)}",
             f"Друга пара: з одного боку, {FIG.NEED[c]}, з другого — {FIG.NEED[d]}. {swing(s, c, d)}"]
    cross = common_cross(s, (a, b, c, d))
    paras.append((FIG.CROSS_STYLE[cross] + " " if cross else "") + ART.CROSS_STRESS)
    return paras, [("Великий хрест", ART.CROSS_STEP)]


def trine_text(s, a, b, c, element):
    theme = ELEMENT_TRINE[element] if element else "уміння поєднувати різні сфери життя"
    links = ", ".join(f"{point_name(p)}{at(s, p)}" for p in (a, b, c))
    paras = [ART.TRINE_LEAD.format(links=links, theme=theme)]
    houses = []
    for p in (a, b, c):
        h = point_house(s, p)
        if h and h not in houses:
            houses.append(h)
    second = (f"Тому ви легко поєднуєте різні сфери життя: {'; '.join(it.HOUSE_AREA[h] for h in houses)}. "
              if len(houses) >= 2 else "")
    paras.append(second + FIG.TRINE_TRAP)
    return paras, [("Великий тригон", FIG.TRINE_STEP[element or 'mixed'] + ".")]


def kite_text(s, d):
    """Повітряний змій: d — одна точка-нитка або список (кілька зміїв на тому самому тригоні — один пункт)."""
    ds = [d] if isinstance(d, str) else list(d)
    houses = []
    for x in ds:
        h = point_house(s, x)
        if h and h not in houses:
            houses.append(h)
    where = (f" Найкраще вони працюють, коли йдеться про {'; '.join(it.HOUSE_AREA[h] for h in houses)}."
             if houses else "")
    if len(ds) == 1:
        first = ART.KITE_LEAD.format(d=point_name(ds[0]) + at(s, ds[0])) + " " + ART.KITE_NEED.format(need=FIG.NEED[ds[0]])
    else:
        places = {at(s, x) for x in ds}
        if len(places) == 1:                  # усі нитки в одному знаку й домі — місце один раз
            listed = ", ".join(point_name(x) for x in ds[:-1]) + " і " + point_name(ds[-1]) + places.pop()
        else:
            listed = ", ".join(point_name(x) + at(s, x) for x in ds[:-1]) + " і " + point_name(ds[-1]) + at(s, ds[-1])
        needs = "; ".join(FIG.NEED[x] for x in ds)
        first = (ART.KITE_LEAD_MANY.format(n=ART.KITE_COUNT.get(len(ds), str(len(ds))), ds=listed) + " "
                 + ART.KITE_NEED_MANY.format(needs=needs))
        return [first + where], [("Повітряний змій", ART.KITE_STEP_MANY)]
    return [first + where], [("Повітряний змій", FIG.KITE_STEP + ".")]


def figure_why(s, aspects, points, text):
    """Фігура аспектів: положення її точок і всі основні аспекти між ними (з розрахунку бібліотеки)."""
    return ([W.pos(s, p) for p in points] + W.among(major_aspects(aspects), points)
            + [W.rule(text + "; аспекти й орбіси — бібліотеки")])


def patterns(s, aspects):
    kinds = {}
    for a in major_aspects(aspects):
        kinds[frozenset((a.p1_name, a.p2_name))] = a.aspect

    def is_(x, y, kind):
        return kinds.get(frozenset((x, y))) == kind

    points = [p for p in CORE if any(p in pair for pair in kinds)]
    out = []
    crosses = []
    oppositions = [tuple(sorted(pair, key=CORE.index)) for pair, k in kinds.items() if k == "opposition"]
    for (a, b), (c, d) in combinations(oppositions, 2):
        if len({a, b, c, d}) == 4 and all(is_(x, y, "square") for x in (a, b) for y in (c, d)):
            crosses.append({a, b, c, d})
            names = ", ".join(point_name(x) for x in sorted({a, b, c, d}, key=CORE.index))
            paras, steps = cross_text(s, a, b, c, d)
            out.append(finding("cross", 6, f"Великий хрест: {names}", "", PATTERN_IMAGE["cross"],
                               pillar="великий хрест", symbol="чотири вітри",
                               planets=[x.lower() for x in (a, b, c, d)], paragraphs=paras, steps=steps,
                               why=figure_why(s, aspects, (a, b, c, d), "великий хрест — дві опозиції, кожна точка "
                                              "в квадраті до обох точок іншої опозиції")))
    for a, b in oppositions:
        for c in points:
            if c in (a, b) or not (is_(a, c, "square") and is_(b, c, "square")):
                continue
            if any({a, b, c} <= cross for cross in crosses):
                continue
            paras, steps = tsquare_text(s, a, b, c)
            out.append(finding(
                "tsquare", 5, f"Тау-квадрат: {point_name(a)} і {point_name(b)} в опозиції, {point_name(c)} на вершині",
                "", PATTERN_IMAGE["tsquare"], pillar=f"тау-квадрат, вершина якого — {point_name(c)}",
                symbol="натягнутий лук", planets=[x.lower() for x in (a, b, c)], paragraphs=paras, steps=steps,
                why=figure_why(s, aspects, (a, b, c), "тау-квадрат — опозиція, обидві точки якої в квадраті до "
                               "третьої (вершини)")))
    for a, b, c in combinations(points, 3):
        if is_(a, b, "trine") and is_(b, c, "trine") and is_(a, c, "trine"):
            signs = [point_sign(s, x) for x in (a, b, c)]
            elements = {it.ELEMENT[x] for x in signs if x}
            element = elements.pop() if len(elements) == 1 and None not in signs else None
            theme = ELEMENT_TRINE[element] if element else "уміння поєднувати різні сфери життя"
            names = ", ".join(point_name(x) for x in (a, b, c))
            kites = [d for d in points if d not in (a, b, c) and any(
                is_(d, v_, "opposition") and all(is_(d, w, "sextile") for w in (a, b, c) if w != v_)
                for v_ in (a, b, c))]
            paras, steps = trine_text(s, a, b, c, element)
            out.append(finding("gtrine", 5, f"Великий тригон: {names}", "", PATTERN_IMAGE["gtrine"],
                               pillar=f"великий тригон ({theme})", symbol="замкнене коло",
                               planets=[x.lower() for x in (a, b, c)], paragraphs=paras, steps=steps,
                               why=figure_why(s, aspects, (a, b, c), "великий тригон — три точки, кожна в тригоні "
                                              "до двох інших")))
            if kites:                       # кілька ниток на одному тригоні — один пункт (28.11.2026)
                paras, steps = kite_text(s, kites)
                tails = " і ".join(point_name(d) for d in kites)
                title = (f"Повітряний змій: {names} і {tails}" if len(kites) == 1
                         else f"Повітряний змій: {names}; нитки — {tails}")
                out.append(finding("kite", 5.5, title, "", PATTERN_IMAGE["kite"],
                                   pillar=f"повітряний змій із точкою {tails}",
                                   symbol="повітряний змій", planets=[x.lower() for x in (a, b, c, *kites)],
                                   paragraphs=paras, steps=steps,
                                   why=figure_why(s, aspects, (a, b, c, *kites), "повітряний змій — великий тригон і "
                                                  "точка в опозиції до однієї з його вершин, у секстилі до двох інших")))
    return out


QUINCUNX_ORB = 3.0   # бібліотека не рахує квінконс, тож визначаємо його за готовими довготами


def point_longitude(s, kname):
    return getattr(s, kname.lower()).abs_pos


def is_quincunx(s, x, y):
    return abs(arc(point_longitude(s, x), point_longitude(s, y)) - 150) <= QUINCUNX_ORB


def yod_text(s, a, b, c):
    hc = point_house(s, c)
    where = (f" Найчастіше це відчувається, коли йдеться про {it.HOUSE_AREA[hc]}." if hc else "")
    paras = [ART.YOD_LEAD.format(c=point_name(c) + at(s, c), need=FIG.NEED[c]) + " "
             + FIG.YOD_INTRO.format(a=point_name(a) + at(s, a), b=point_name(b) + at(s, b), c=point_name(c)) + where,
             f"Під тиском це виглядає так: {FIG.STRESS[c]}. Коли ви приймаєте цю незручність як свій шлях, з'являється "
             f"{FIG.MATURE[c]}."]
    return paras, [(f"{point_name(c)} на вершині йода", FIG.STEP[c] + ".")]


def yods(s, aspects):
    """Йод: дві планети в секстилі (з розрахунку бібліотеки), обидві в квінконсі (150° ± 3°) до третьої.
    Рахуємо лише між десятьма планетами, без кутів карти: так обережніше."""
    planets = [a.capitalize() for a in TEN]
    out = []
    for a_ in major_aspects(aspects):
        if a_.aspect != "sextile" or a_.p1_name not in planets or a_.p2_name not in planets:
            continue
        a, b = sorted((a_.p1_name, a_.p2_name), key=CORE.index)
        for c in planets:
            if c in (a, b):
                continue
            if is_quincunx(s, a, c) and is_quincunx(s, b, c):
                paras, steps = yod_text(s, a, b, c)
                out.append(finding("yod", 5, f"Йод («палець Бога»): {point_name(a)}, {point_name(b)} → {point_name(c)}",
                                   "", PATTERN_IMAGE["yod"], pillar=f"йод із вершиною {point_name(c)}",
                                   symbol="стрілка компаса", planets=[x.lower() for x in (a, b, c)],
                                   paragraphs=paras, steps=steps,
                                   why=[W.pos(s, x) for x in (a, b, c)] + [W.asp(a_)]
                                   + [f"{point_name(x)} — квінконс — {point_name(c)}: "
                                      f"{W.degrees(arc(point_longitude(s, x), point_longitude(s, c)))} між довготами"
                                      for x in (a, b)]
                                   + [W.rule(f"йод — дві планети в секстилі, обидві в квінконсі (150° ± "
                                             f"{QUINCUNX_ORB:.0f}°) до третьої; квінконс — за готовими довготами")]))
    return out


def receptions(s):
    """Взаємна рецепція: кожна з двох планет стоїть у знаку, яким управляє інша."""
    out, seen = [], set()
    for rulers in (RULER_MODERN, RULER_TRADITIONAL):
        for a, b in combinations(TEN, 2):
            if {a, b} in [set(x) for x in seen]:
                continue
            if rulers[getattr(s, a).sign] == b and rulers[getattr(s, b).sign] == a:
                seen.add((a, b))
                paras = [ART.RECEPTION_LEAD.format(a=NAME[a], b=NAME[b], ta=PLANET_CORE[a], tb=PLANET_CORE[b],
                                                   la=it.SIGN_LOC[getattr(s, a).sign], lb=it.SIGN_LOC[getattr(s, b).sign])]
                steps = []
                ha, hb = house_of(getattr(s, a)), house_of(getattr(s, b))
                if ha and hb and ha != hb:
                    paras.append(ART.RECEPTION_WHERE.format(a=NAME[a], b=NAME[b], ha=ha, hb=hb,
                                                            ta=FIG.HOUSE_TOPIC[ha], tb=FIG.HOUSE_TOPIC[hb]))
                    steps = [(ART.STEP_RECEPTION.format(h=ha),
                              ART.RECEPTION_STEP.format(area=it.HOUSE_AREA[hb])),
                             (ART.STEP_RECEPTION.format(h=hb),
                              ART.RECEPTION_STEP.format(area=it.HOUSE_AREA[ha]))]
                elif ha and ha == hb:
                    paras.append(ART.RECEPTION_SAME.format(h=ha, t=FIG.HOUSE_TOPIC[ha]))
                    steps = [(ART.STEP_RECEPTION_SAME.format(h=ha),
                              ART.RECEPTION_SAME_STEP.format(ta=PLANET_CORE[a], tb=PLANET_CORE[b]))]
                out.append(finding("reception", 3.5, f"Взаємна рецепція: {NAME[a]} і {NAME[b]}", "",
                                   PATTERN_IMAGE["reception"], pillar=f"взаємна рецепція {NAME[a]} — {NAME[b]}",
                                   symbol="двоє господарів", planets=[a, b], paragraphs=paras, steps=steps,
                                   why=[W.pos(s, a), W.pos(s, b),
                                        W.ruler(getattr(s, a).sign, b, rulers is RULER_TRADITIONAL
                                                and RULER_MODERN[getattr(s, a).sign] != b),
                                        W.ruler(getattr(s, b).sign, a, rulers is RULER_TRADITIONAL
                                                and RULER_MODERN[getattr(s, b).sign] != a),
                                        W.rule("взаємна рецепція — кожна з двох планет стоїть у знаку, яким "
                                               "управляє інша")]))
    return out


def tightest(aspects, s=None):
    candidates = [a for a in major_aspects(aspects) if not {a.p1_name, a.p2_name} <= OUTER]
    if not candidates:
        return []
    a = min(candidates, key=lambda x: abs(x.orbit))
    if abs(a.orbit) > TIGHT_ORB:
        return []
    label = it.ASPECT_TEXT[a.aspect][0]
    paras = [" ".join(x for x in ("Що менший орб, то виразніше звучить аспект: майже точний, як камертон, задає тон "
                                  "усьому життю.", it.aspect_text(a.p1_name, a.aspect, a.p2_name),
                                  it.signs_sentence(s, a.p1_name, a.p2_name) if s is not None else "",
                                  D.TIGHT_MORE) if x)]
    out = finding("tight", 4.5 if abs(a.orbit) <= 0.5 else 4,
                  f"Найточніший аспект: {point_name(a.p1_name)} — {label} — {point_name(a.p2_name)} "
                  f"(орб {it.fmt_orb(a.orbit)}°)", "", PATTERN_IMAGE["tight"],
                  pillar=f"точний аспект {point_name(a.p1_name)} — {point_name(a.p2_name)} ({label})",
                  symbol="камертон", planets=[a.p1_name.lower(), a.p2_name.lower()], paragraphs=paras,
                  why=[W.asp(a)] + ([W.pos(s, a.p1_name), W.pos(s, a.p2_name)] if s is not None else [])
                  + [W.rule(f"найточніший з основних аспектів, якщо орб до {TIGHT_ORB:.0f}°; пари Урана, Нептуна "
                            "й Плутона між собою не беремо (це аспекти поколінь)")])
    out["links"] = [{"text": ASPECTS_STEP_QUOTED, "step": ASPECTS_STEP,
                     "key": it.aspect_key(a.p1_name, a.aspect, a.p2_name)}]   # посилання на сам аспект
    return [out]


ASPECTS_STEP = "Найточніші аспекти"          # назва кроку, як у interpret.build_reading
ASPECTS_STEP_QUOTED = f"«{ASPECTS_STEP}»"
BALANCE_STEP = "Баланс стихій"


def elements(s):
    """Стихії одним пунктом (28.11.2026): переважна стихія, відсутня і «одна планета в стихії» — разом, бо окремо
    вони повторювали одне одного й крок «Баланс стихій». Хрест — окремо."""
    b = it.balance(s)
    out = []
    in_element = {e: [a for a in TEN if it.ELEMENT[getattr(s, a).sign] == e] for e in b["elements"]}
    paras, steps, titles, planets = [], [], [], []
    weight, image, symbol, pillar, words = 0, None, None, None, []
    for e, n in sorted(b["elements"].items(), key=lambda kv: -kv[1]):
        if n >= 5:
            meaning, image = ELEMENT_DOMINANT[e]
            paras.append(ART.ELEMENT_LEAD.format(n=ART.COUNT_WORDS.get(n, str(n)), gen=ELEMENT_GEN[e], names=", ".join(NAME[a] for a in in_element[e]),
                                                 meaning=meaning))
            steps.append((ART.STEP_ELEMENT_DOM.format(gen=ELEMENT_GEN[e]), ART.ELEMENT_DOM_STEP[e]))
            titles.append(f"переважає {ART.ELEMENT_NAME[e]}")
            weight, symbol, pillar, words = 4, ELEMENT_SYMBOL[e], f"переважання стихії {ELEMENT_GEN[e]}", ELEMENT_KEYWORDS[e]
    for e, n in b["elements"].items():
        if n == 0:
            paras.append(ART.ELEMENT_NONE.format(text=ELEMENT_MISSING[e]))
            steps.append((ART.STEP_ELEMENT_NONE.format(gen=ELEMENT_GEN[e]), ART.ELEMENT_FEED_STEP.format(feed=D.ELEMENT_FEED[e])))
            titles.append(f"немає {ELEMENT_GEN[e]}")
            weight = max(weight, 4)
            image = image or ELEMENT_MISSING_IMAGE[e]
            symbol = symbol or "порожня клітинка"
            pillar = pillar or f"відсутність стихії {ELEMENT_GEN[e]}"
    singles = [(e, in_element[e][0]) for e, n in b["elements"].items() if n == 1]
    for e, attr in singles:
        p = getattr(s, attr)
        h = house_of(p)
        paras.append(ART.ELEMENT_SINGLE.format(element_cap=ART.ELEMENT_NOM_CAP[e], planet=NAME[attr],
                                               loc=it.SIGN_LOC[p.sign], house=f", у {h}-му домі" if h else "",
                                               trine=ELEMENT_TRINE[e],
                                               scene=ART.ELEMENT_SINGLE_SCENE.format(scene=FIG.HOUSE_SCENE[h]) if h else ""))
        steps.append((ART.STEP_ELEMENT_ONE.format(element_cap=ART.ELEMENT_NOM_CAP[e], planet=NAME[attr]),
                      ART.ELEMENT_FEED_STEP.format(feed=D.ELEMENT_FEED[e])))
        planets.append(attr)
        weight = max(weight, 3)
        image = image or PATTERN_IMAGE["singleton"]
        symbol = symbol or "єдиний голос"
        pillar = pillar or f"{NAME[attr]} — єдиний голос стихії {ELEMENT_GEN[e]}"
    if len(singles) == 1:
        titles.append(f"{ART.ELEMENT_NAME[singles[0][0]]} — лише {NAME[singles[0][1]]}")
    elif singles:
        titles.append(" і ".join(ART.ELEMENT_NAME[e] for e, _ in singles) + " — по одному голосу")
    if paras:
        moderate = [e for e, n in b["elements"].items() if 2 <= n <= 4]
        for e in moderate:                    # помірні стихії теж названо — щоб не здавалося, що їх немає
            n = b["elements"][e]
            names = ", ".join(f"{NAME[x]} {it.SIGN_LOC[getattr(s, x).sign]}" for x in in_element[e])
            paras.append(ART.ELEMENT_MODERATE_LEAD.format(element_cap=ART.ELEMENT_NOM_CAP[e], n=plural_planets(n),
                                                          names=names) + " "
                         + ART.ELEMENT_MODERATE[e] + (" " + ART.ELEMENT_MODERATE_TAIL if len(moderate) == 1 else ""))
        if moderate:
            titles.append(", ".join(ART.ELEMENT_NAME[e] for e in moderate[:-1]) + " й "
                          + ART.ELEMENT_NAME[moderate[-1]] + " — помірно" if len(moderate) > 1
                          else f"{ART.ELEMENT_NAME[moderate[0]]} — помірно")
        paras[-1] += " " + ART.ELEMENT_BALANCE_NOTE
        title = "Стихії: " + "; ".join(titles)
        kind = "element" if any(n >= 5 for n in b["elements"].values()) else (
            "element_missing" if 0 in b["elements"].values() else "singleton")
        out.append(finding(kind, weight, title, "", image, pillar=pillar, symbol=symbol, planets=planets,
                           keywords=words, paragraphs=paras, steps=steps,
                           why=[W.count_line(e.capitalize(), in_element[e], s) for e in b["elements"]]
                           + [W.rule("переважна стихія — від 5 з 10 планет, відсутня — жодної, «один голос» — одна "
                                     "планета, помірна — 2–4")]))
        out[-1]["links"] = [{"text": f"«{BALANCE_STEP}»", "step": BALANCE_STEP, "key": None}]
    top = max(b["modalities"].values())
    leaders = [m for m, n in b["modalities"].items() if n == top]
    if len(leaders) == 1 and top >= 5:
        meaning, image = MODALITY_DEEP[leaders[0]]
        members = [a for a in TEN if it.MODALITY[getattr(s, a).sign] == leaders[0]]
        paras = [ART.MODALITY_LEAD.format(n=ART.COUNT_WORDS.get(top, str(top)), adj=ART.MODALITY_ADJ[leaders[0]],
                                          names=", ".join(NAME[a] for a in members), meaning=meaning)]
        out.append(finding("modality", 2, f"Переважає {leaders[0]} хрест: {top} з 10 планет", "", image,
                           keywords=MODALITY_KEYWORDS[leaders[0]], paragraphs=paras,
                           steps=[(f"{leaders[0].capitalize()} хрест", practical(D.MODALITY_PRACTICE[leaders[0]]))],
                           why=[W.count_line(m.capitalize() + " хрест",
                                             [a for a in TEN if it.MODALITY[getattr(s, a).sign] == m], s)
                                for m in b["modalities"]]
                           + [W.rule("хрест переважає, якщо в ньому від 5 з 10 планет")]))
    return out


def hemisphere_counts(s):
    houses = [house_of(getattr(s, a)) for a in TEN]
    return {"below": sum(1 for h in houses if h and h <= 6), "above": sum(1 for h in houses if h and h >= 7),
            "east": sum(1 for h in houses if h in (10, 11, 12, 1, 2, 3)),
            "west": sum(1 for h in houses if h in (4, 5, 6, 7, 8, 9))}


HEMISPHERE_INTRO = {
    "below": "Горизонт ділить карту на видиму, денну, і приховану, нічну, половини. Коли більшість планет під "
             "горизонтом, життя розгортається насамперед усередині, а не на публіці.",
    "above": "Горизонт ділить карту на видиму, денну, і приховану, нічну, половини. Коли більшість планет над "
             "горизонтом, енергія спрямована назовні, і ваше життя багато хто бачить.",
    "east": "Вертикаль карти ділить її на східну половину («я сам») і західну («через інших»). Коли більшість "
            "планет на сході, ініціатива переважно ваша, і ви рідко чекаєте, поки обставини складуться самі.",
    "west": "Вертикаль карти ділить її на східну половину («я сам») і західну («через інших»). Коли більшість "
            "планет на заході, важливе часто приходить через людей, партнерів і обставини.",
}


HEMISPHERE_HOUSES = {"below": range(1, 7), "above": range(7, 13), "east": (10, 11, 12, 1, 2, 3),
                     "west": (4, 5, 6, 7, 8, 9)}


HEMISPHERE_RULE = {"below": "під горизонтом — доми 1–6", "above": "над горизонтом — доми 7–12",
                   "east": "схід — доми 10–3", "west": "захід — доми 4–9"}


def hemispheres(s):
    out = []
    for key, n in hemisphere_counts(s).items():
        if n >= HEMISPHERE_MAJORITY:
            title, text = HEMISPHERE_TEXT[key]
            members = [a for a in TEN if house_of(getattr(s, a)) in HEMISPHERE_HOUSES[key]]
            paras = [ART.HEMISPHERE_LEAD.format(n=ART.COUNT_WORDS.get(n, str(n)), where=ART.HEMISPHERE_WHERE[key],
                                                names=", ".join(NAME[a] for a in members), text=text)]
            out.append(finding("hemisphere", 3.5, f"{title}: {n} з 10", "", HEMISPHERE_IMAGE[key],
                               pillar=title[0].lower() + title[1:], symbol=HEMISPHERE_SYMBOL[key], paragraphs=paras,
                               steps=[(title, practical(D.HEMISPHERE_PRACTICE[key]))],
                               why=[W.houses_line(title, members, s),
                                    W.rule(f"акцент — від {HEMISPHERE_MAJORITY} з 10 планет в одній половині; "
                                           + HEMISPHERE_RULE[key])]))
    return out


def lunar_phase(s):
    angle = (s.moon.abs_pos - s.sun.abs_pos) % 360
    index = int(angle // 45)
    title, text = LUNAR_PHASES[index]
    phase = ART.PHASE_NAMES[index]
    paras = [ART.PHASE_LEAD.format(angle=f"{angle:.0f}", phase=phase, text=text)]
    if s.sun.sign == s.moon.sign:
        paras.append(ART.PHASE_SAME_SIGN.format(loc=it.SIGN_LOC[s.sun.sign]))
    else:
        paras[0] += " " + D.PHASE_DATA.format(sun=it.SIGN_LOC[s.sun.sign] + house_suffix(s.sun),
                                              moon=it.SIGN_LOC[s.moon.sign] + house_suffix(s.moon))
    return [finding("phase", 3.5 if index in (0, 4) else 3, title, "", LUNAR_IMAGES[index], planets=["sun", "moon"],
                    paragraphs=paras, steps=[("Ваш місячний ритм", practical(D.LUNAR_PRACTICE[index]))],
                    why=[W.pos(s, "sun"), W.pos(s, "moon"),
                         f"Місяць від Сонця за ходом знаків: {W.degrees(angle)}",
                         W.rule(f"вісім фаз по 45° (за Дейном Радьяром); ця — від {index * 45}° до {index * 45 + 45}°")])]


def unaspected(aspects, s=None):
    linked = {n for a in major_aspects(aspects) for n in (a.p1_name, a.p2_name)}
    out = []
    for attr in TEN:
        if attr.capitalize() not in linked:
            lead = {"вона": ART.UNASPECTED_LEAD_F, "воно": ART.UNASPECTED_LEAD_N}.get(ART.PRONOUN[attr], ART.UNASPECTED_LEAD)
            paras = [lead.format(name=NAME[attr], core=PLANET_CORE[attr], text=UNASPECTED_TEXT[attr])]
            p = getattr(s, attr, None) if s is not None else None
            h = house_of(p) if p is not None else None
            if h:
                paras.append(D.UNASPECTED_WHERE.format(loc=it.SIGN_LOC[p.sign], house=house_suffix(p),
                                                       scene=FIG.HOUSE_SCENE[h]))
            out.append(finding("unaspected", 4, f"Неаспектована планета: {NAME[attr]}", "",
                               UNASPECTED_IMAGE, pillar=f"відокремлений {NAME[attr]}", symbol="острів",
                               planets=[attr], paragraphs=paras,
                               steps=[(f"{NAME[attr]}-острів", practical(D.UNASPECTED_PRACTICE[attr]))],
                               why=([W.pos(s, attr)] if s is not None else [])
                               + [W.rule("жодного з п'яти основних аспектів (орбіси бібліотеки) до інших планет, "
                                         "Асцендента й MC")]))
    return out


def retro_personal(s):
    retro = [a for a in ("mercury", "venus", "mars") if getattr(s, a).retrograde]
    if not retro:
        return []
    names = ", ".join(NAME[a] for a in retro)
    paras = [ART.RETRO_LEAD.format(names=names), " ".join(D.RETRO_PLANET[a] for a in retro)]
    return [finding("retro", 1, "Ретроградні особисті планети: " + names, "", RETRO_IMAGE, paragraphs=paras,
                    steps=[("Ретроградні планети", practical(D.RETRO_PRACTICE))],
                    why=[W.pos(s, a) for a in retro]
                    + [W.rule("ретроградність — за даними бібліотеки; беремо Меркурій, Венеру й Марс")])]


# ------------------------------------------------------------------ збирання

def keywords(findings, s, limit=7):
    """Ключові слова: по черзі з найвагоміших джерел, без повторів."""
    sources = [(f["weight"], f["keywords"]) for f in findings if f["keywords"]]
    sources += [(4.2, SIGN_KEYWORDS[s.sun.sign]), (3.9, SIGN_KEYWORDS[s.moon.sign])]
    if not getattr(s, "no_time", False):            # без часу народження Асцендента немає (notime.py)
        sources.append((3.9, SIGN_KEYWORDS[s.ascendant.sign]))
    sources.sort(key=lambda x: -x[0])
    picked = []
    for round_ in range(3):
        for _, words in sources:
            if round_ < len(words) and words[round_] not in picked:
                picked.append(words[round_])
            if len(picked) == limit:
                return picked
    return picked


def join_pillars(first, second):
    """Дві опори з тим самим образом — одним реченням без повтору спільного початку:
    «скупчення планет у 1-му домі» + «… у 4-му домі» → «скупчення планет у 1-му домі і в 4-му домі»."""
    a, b = first.split(" "), second.split(" ")
    k = 0
    while k < min(len(a), len(b)) - 1 and a[k] == b[k]:
        k += 1
    if k < 2:
        return f"{first}; {second}"
    joint = " і в " if a[k - 1] in ("у", "в") else " і "
    return first + joint + " ".join(b[k:])


COUNT_PLURAL = {2: "два", 3: "три", 4: "чотири"}


def joined_pillar(group):
    """Той самий образ кілька разів — один рядок із фактів кожного висновку (21.12.2026, правка користувачки):
    раніше спільний початок обрізався механічно, і виходило «великий тригон (почуття…) і співчуття)» чи
    «повітряний змій із точкою Уран і Уран». Скупчення й решта — як і раніше, через join_pillars."""
    lines = [f["pillar"] for f in group]
    if len(lines) == 1:
        return lines[0]
    kind, n = group[0]["kind"], COUNT_PLURAL.get(len(lines), str(len(lines)))

    def unique(items):
        out = []
        for x in items:
            if x not in out:
                out.append(x)
        return out

    def listed(items):
        return items[0] if len(items) == 1 else ", ".join(items[:-1]) + " і " + items[-1]
    if kind == "tsquare":
        apex = unique(x.split("— ")[-1] for x in lines)
        return (f"тау-квадрати, вершини яких — {listed(apex)}" if len(apex) > 1
                else f"{n} тау-квадрати, вершина яких — {apex[0]}")
    if kind == "yod":
        apex = unique(x.split("вершиною ")[-1] for x in lines)
        return f"йоди з вершинами {listed(apex)}" if len(apex) > 1 else f"{n} йоди з вершиною {apex[0]}"
    if kind == "gtrine":
        themes = unique(x[x.index("(") + 1:-1] for x in lines)
        return f"{n} великі тригони ({'; '.join(themes)})"
    if kind == "kite":
        tails = unique(d for x in lines for d in x.split("із точкою ")[-1].split(" і "))
        return f"{n} повітряні змії з {'точками' if len(tails) > 1 else 'точкою'} {listed(tails)}"
    if kind == "stellium_house":
        houses = sorted(int(re.search(r"у (\d+)-му домі", x).group(1)) for x in lines)
        return f"скупчення планет у {listed([f'{h}-му' for h in houses])} домах"
    text = lines[0]
    for line in lines[1:]:
        text = join_pillars(text, line)
    return text


def pillars(findings, count=3):
    """Три опори: найвагоміші акценти, не повторюючи ті самі планети. Кожна — з образом-символом.
    Той самий образ двічі (два скупчення, два тау-квадрати) — одна підсилена опора: "count" і спільний текст
    (08.12.2026, рішення користувачки: не дві однакові картки, а один підсилений блок)."""
    chosen, used = [], set()
    for f in findings:
        if not f["pillar"] or (f["planets"] and f["planets"] <= used):
            continue
        same = next((c for c in chosen if f.get("symbol") and c["symbol"] == f["symbol"]), None)
        if same:
            same["group"].append(f)
            same["count"] += 1
            used |= f["planets"]
            continue
        chosen.append({"symbol": f.get("symbol"), "group": [f], "count": 1})
        used |= f["planets"]
        if len(chosen) == count:
            break
    return [{"symbol": c["symbol"], "text": joined_pillar(c["group"]), "count": c["count"]} for c in chosen]


def pillar_line(p):
    return f"«{p['symbol'][0].upper()}{p['symbol'][1:]}» — {p['text']}" if p.get("symbol") else p["text"]


SHOW_FIRST = 5


def build_base(subject, aspects):
    no_time = getattr(subject, "no_time", False)     # без часу народження (notime.py): без кутів і управителя
    angle_findings = [] if no_time else angles(subject)
    dom = dominant(subject, aspects, angle_findings)
    if dom.get("merged_angle"):                  # планета на куті, що є й домінантою, — один пункт
        angle_findings = [f for f in angle_findings if f.get("attr") != dom["attr"]]
    findings = (stelliums(subject) + angle_findings + [dom] + ([] if no_time else [chart_ruler(subject)])
                + chart_shape(subject) + patterns(subject, aspects) + yods(subject, aspects) + receptions(subject)
                + tightest(aspects, subject) + elements(subject) + hemispheres(subject) + lunar_phase(subject)
                + unaspected(aspects, subject) + retro_personal(subject))
    findings.sort(key=lambda f: -f["weight"])
    words = keywords(findings, subject)
    supports = pillars(findings)
    # Ключові слова й опори тут не повторюються: вони вже є в «Портреті карти» (і в застосунку, і в PDF).
    items = [{"title": f["title"], "text": f["text"], "image": f["image"], "paragraphs": f["paragraphs"],
              "steps": f["steps"], "why": f["why"], **({"links": f["links"]} if f.get("links") else {})}
             for f in findings]
    b = it.balance(subject)
    return {"title": "Основа карти",
            "intro": ART.INTRO,
            "show_first": SHOW_FIRST,        # у застосунку спершу найважливіші, решта — за кнопкою «Показати всі»
            "items": items, "keywords": words, "pillars": supports, "findings": findings,
            "portrait": {"keywords": words, "pillars": [pillar_line(p) for p in supports], "supports": supports,
                         "big_three": [("Сонце", subject.sun.sign), ("Місяць", subject.moon.sign)]
                         + ([] if no_time else [("Асцендент", subject.ascendant.sign)]),
                         "images": {"sun": B3.SUN_ART[subject.sun.sign][1], "moon": B3.MOON_ART[subject.moon.sign][1],
                                    **({} if no_time else {"ascendant": B3.ASC_ART[subject.ascendant.sign][1]})},
                         "elements": b["elements"], "modalities": b["modalities"],
                         "hemispheres": hemisphere_counts(subject)}}


