"""« Progressions » en français (02.01.2027) : la même lecture que progressions.progressions_reading et es_progressions — le
même thème progressé de la bibliothèque, les mêmes dates de changements, le même choix de points et de conseils — avec les
textes de texts_progressions_fr. Ce qui ne dépend pas de la langue vient de progressions.py. Le résultat a la même forme,
avec "lang": "fr".
"""
from datetime import date

import fr_base as EB
import fr_reading as R
import fr_transits as ET
import progressions as P
import texts_base_fr as TB
import texts_library_fr as L
import texts_progressions_fr as T

PLANETS = P.PLANETS
NAME = {"Sun": "Soleil", "Moon": "Lune", "Mercury": "Mercure", "Venus": "Vénus", "Mars": "Mars", "Jupiter": "Jupiter",
        "Saturn": "Saturne", "Uranus": "Uranus", "Neptune": "Neptune", "Pluto": "Pluton"}


def d(moment):
    return ET.fmt_day(P.day_of(moment))


def fmt_pos(point):
    return f"{R.deg(point.position)} {L.SIGN_NAME[point.sign]}"


def loc(sign):
    return L.SIGN_LOC[sign]


def sign(sign_key):
    return L.SIGN_NAME[sign_key]


def from_to(old, new):
    """« du Taureau », « aux Gémeaux »."""
    def join(prep, name, le, les):
        for art, short in (("le ", le), ("les ", les)):
            if name.startswith(art):
                return f"{short} {name[len(art):]}"
        return f"{prep} {name}"
    return join("de", TB.SIGN_THE[old], "du", "des"), join("à", TB.SIGN_THE[new], "au", "aux")


def nth(h):
    return EB.nth(h)


def make_item(title, paragraphs, steps, **data):
    paragraphs = [x for x in paragraphs if x]
    paragraphs = [EB.de(x) for x in paragraphs]
    return {"title": title, "text": ET.with_steps(" ".join(paragraphs), steps), "paragraphs": paragraphs,
            "steps": steps, **data}


def moon_relation(subject, sign_key):
    natal = subject.moon.sign
    where = loc(natal)
    if natal == sign_key:
        return T.MOON_SAME_SIGN.format(loc=where)
    a, b = P.ELEMENT[natal], P.ELEMENT[sign_key]
    if a == b:
        return T.MOON_SAME_ELEMENT.format(loc=where, element=T.ELEMENT_LOC[a])
    if frozenset((a, b)) in P.FRIENDLY:
        return T.MOON_FRIENDLY.format(loc=where)
    return T.MOON_OTHER.format(loc=where)


def why_base(data):
    eph = data["eph"]
    return [T.WHY_DATE.format(eph=ET.fmt_day(eph.date()), time=f"{eph:%H:%M}")]


def moon_sign_item(subject, data, mem):
    p, (since, nxt) = data["progressed"], data["sign_window"]
    s = p.moon.sign
    if since is None and data["searched_from"] <= data["birth"] and nxt:
        fact = T.MOON_SIGN_FACT_BIRTH.format(inst=sign(s), until=d(nxt[0]), next_acc=sign(nxt[2]))
    elif nxt:
        fact = T.MOON_SIGN_FACT.format(since=d(since or data["birth"]), inst=sign(s), until=d(nxt[0]),
                                       next_acc=sign(nxt[2]))
    else:
        fact = T.MOON_SIGN_FACT_OPEN.format(since=d(since or data["birth"]), inst=sign(s))
    body, step = T.MOON_SIGN[s]
    label = (T.MOON_SIGN_STEP_LABEL.format(loc=loc(s), until=d(nxt[0])) if nxt
             else T.MOON_SIGN_STEP_LABEL_OPEN.format(loc=loc(s)))
    item = make_item(T.MOON_SIGN_TITLE.format(loc=loc(s)), [" ".join([fact, body, moon_relation(subject, s)])],
                     mem.step(label, step), sign=s, key="prog-moon-sign")
    item["why"] = why_base(data) + [T.WHY_MOON.format(pos=fmt_pos(p.moon)),
                                    T.WHY_NATAL_MOON.format(pos=fmt_pos(subject.moon)), EB.rule(T.WHY_RULE_DAY)]
    return item


def moon_house_item(subject, data, mem):
    p, h, (since, nxt) = data["progressed"], data["house"], data["house_window"]
    if since is None and data["searched_from"] <= data["birth"] and nxt:
        fact = T.MOON_HOUSE_FACT_BIRTH.format(h=nth(h), until=d(nxt[0]), nxt=nth(nxt[2]))
    elif nxt:
        fact = T.MOON_HOUSE_FACT.format(since=d(since or data["birth"]), h=nth(h), until=d(nxt[0]), nxt=nth(nxt[2]))
    else:
        fact = T.MOON_HOUSE_FACT_OPEN.format(since=d(since or data["birth"]), h=nth(h))
    body, step = T.MOON_HOUSE[h]
    need = T.MOON_SIGN_IN_HOUSE.format(loc=loc(p.moon.sign), need=T.SIGN_NEED[p.moon.sign])
    label = (T.MOON_HOUSE_STEP_LABEL.format(h=nth(h), until=d(nxt[0])) if nxt
             else T.MOON_HOUSE_STEP_LABEL_OPEN.format(h=nth(h)))
    item = make_item(T.MOON_HOUSE_TITLE.format(h=nth(h)), [" ".join([fact, body, need])], mem.step(label, step),
                     house=h, key="prog-moon-house")
    item["why"] = why_base(data) + [T.WHY_MOON.format(pos=fmt_pos(p.moon)), EB.cusp(subject, h),
                                    EB.rule(T.WHY_RULE_HOUSE)]
    return item


def phase_item(subject, data, mem):
    p, (since, nxt) = data["progressed"], data["phase_window"]
    i, angle = P.phase_of(p), P.angle_of(p)
    gen = T.PHASE_GEN[i]
    if since is None and data["searched_from"] <= data["birth"] and nxt:
        fact = T.PHASE_FACT_BIRTH.format(angle=f"{angle:.0f}", gen=gen, until=d(nxt[0]))
    elif nxt:
        fact = T.PHASE_FACT.format(angle=f"{angle:.0f}", gen=gen, since=d(since or data["birth"]), until=d(nxt[0]))
    else:
        fact = T.PHASE_FACT_OPEN.format(angle=f"{angle:.0f}", gen=gen, since=d(since or data["birth"]))
    if data["cycle_start"]:
        cycle = T.PHASE_CYCLE.format(start=d(data["cycle_start"]))
    elif data["searched_from"] <= data["birth"] and data["next_new"]:
        cycle = T.PHASE_CYCLE_BIRTH.format(next=d(data["next_new"]))
    else:
        cycle = T.PHASE_CYCLE_BIRTH_PAST
    body, step = T.PHASE[i]
    paras = [" ".join([fact, cycle, body] + ([T.PHASE_NEXT.format(until=d(nxt[0]), gen=T.PHASE_GEN[nxt[2]])]
                                            if nxt else []))]
    label = T.PHASE_STEP_LABEL.format(gen=gen, until=d(nxt[0])) if nxt else T.PHASE_STEP_LABEL_OPEN.format(gen=gen)
    item = make_item(T.PHASE_TITLE.format(name=T.PHASE_NAME[i]), paras, mem.step(label, step), phase=i,
                     key="prog-phase")
    item["why"] = why_base(data) + [T.WHY_SUN.format(pos=fmt_pos(p.sun)), T.WHY_MOON.format(pos=fmt_pos(p.moon)),
                                    T.WHY_ANGLE.format(angle=EB.deg(angle)), EB.rule(T.WHY_RULE_PHASE)]
    return item


def change_phrase(planet, sign_key):
    if planet in T.PLANET_SIGN:
        return T.PLANET_SIGN[planet][sign_key]
    return T.SLOW_PHRASE[planet].format(tone=T.SIGN_TONE[sign_key]), T.SLOW_STEP[sign_key]


def ingress_item(subject, data, e, following, mem):
    """Un cambio de signo: el que ya ocurrió y todavía dura, o el más cercano por venir."""
    planet, now = e["planet"], data["now"]
    name, where, date_text = NAME[planet], loc(e["new"]), d(e["when"])
    old, new = from_to(e["old"], e["new"])
    phrase, step = change_phrase(planet, e["new"])
    past = e["when"] <= now
    if past:
        template = T.ING_PAST_BACK if e["back"] else T.ING_PAST
        fact = template.format(date=date_text, your=T.YOUR.get(planet, "votre"), prog=T.PROG[planet],
                               go=T.PAST_GO.get(planet, "est passé"), back=T.PAST_BACK.get(planet, "est revenu"),
                               old=old, new=new)
        fact += T.ING_UNTIL.format(until=d(following["when"])) if following else " " + T.ING_STAYS
        tail = T.ING_NOW.format(phrase=phrase)
        label = (T.ING_STEP_LABEL.format(planet=name, loc=where, until=d(following["when"])) if following
                 else T.ING_STEP_LABEL_OPEN.format(planet=name, loc=where))
        steps = mem.step(label, step)
    else:
        template = T.ING_FUTURE_BACK if e["back"] else T.ING_FUTURE
        fact = template.format(date=date_text, prog=T.PROG[planet], old=old, new=new)
        tail = (T.ING_THEN_BACK if e["back"] else T.ING_THEN).format(phrase=phrase)
        steps = (mem.step(T.ING_STEP_LABEL_SOON.format(planet=name, loc=where, date=date_text), step)
                 if e["when"] - now < P.SOON else [])
    item = make_item(T.ING_TITLE.format(planet=name, loc=where, date=date_text), [" ".join([fact, T.GIST[planet], tail])],
                     steps, planet=planet, sign=e["new"], past=past, key=f"prog-{planet.lower()}-{e['when']:%Y%m%d}")
    p_now = data["progressed"]
    item["why"] = why_base(data) + [T.WHY_PLANET.format(planet=name, natal=fmt_pos(getattr(subject, planet.lower())),
                                                        prog=fmt_pos(getattr(p_now, planet.lower()))),
                                    EB.rule(T.WHY_RULE_INGRESS)]
    return item


def age_text(data, moment):
    n = int(P.years_between(data["birth"], moment))
    return f"{n} an" if n < 2 else f"{n} ans"


def ingress_items(subject, data, mem):
    now, items, ing = data["now"], [], data["ingresses"]
    by_planet = {p: [e for e in ing if e["planet"] == p] for p in PLANETS}
    for planet in PLANETS:                                  # lo que cambió y todavía dura
        done = [e for e in by_planet[planet] if e["when"] <= now]
        if done:
            ahead = [e for e in by_planet[planet] if e["when"] > now]
            items.append(ingress_item(subject, data, done[-1], ahead[0] if ahead else None, mem))
    for e in sorted((next((e for e in by_planet[p] if e["when"] > now), None) for p in PLANETS),
                    key=lambda e: e["when"] if e else data["end"]):     # el cambio más cercano de cada planeta
        if e:
            items.append(ingress_item(subject, data, e, None, mem))
    still = [NAME[p] for p in PLANETS if not by_planet[p]]
    if still and len(still) < len(PLANETS):
        one = len(still) == 1
        items.append(make_item(T.NO_CHANGE_TITLE, [T.NO_CHANGE.format(names=ET.join(still),
                                                                      it="change" if one else "changent",
                                                                      moves="elle avance" if one else "elles avancent")],
                               [], key="prog-still"))
    if ing:
        lines = [T.TABLE_LINE.format(date=d(e["when"]), age=age_text(data, e["when"]), planet=NAME[e["planet"]],
                                     old=from_to(e["old"], e["new"])[0], new=from_to(e["old"], e["new"])[1],
                                     mark=(T.TABLE_BACK if e["back"] else "") + (T.TABLE_AHEAD if e["when"] > now else ""))
                 for e in ing]
        table = make_item(T.TABLE_TITLE, lines, [], key="prog-table")
        table["list"] = True
        items.append(table)
    else:
        items.append(make_item(T.NO_CHANGE_TITLE, [T.NONE_AT_ALL], [], key="prog-still"))
    return items


def glance(reading):
    data = reading["data"]
    p, nxt = data["progressed"], data["sign_window"][1]
    tiles = [(T.TILE_MOON, sign(p.moon.sign)), (T.TILE_HOUSE, T.HOUSE_TILE.format(h=nth(data["house"]))),
             (T.TILE_PHASE, T.PHASE_NAME[P.phase_of(p)])]
    upcoming = [e for e in data["ingresses"] if e["when"] > data["now"]]
    if nxt and (not upcoming or nxt[0] < upcoming[0]["when"]):
        tiles.append((T.TILE_NEXT, T.NEXT_TILE.format(planet="Lune", sign=sign(nxt[2]), date=d(nxt[0]))))
    elif upcoming:
        e = upcoming[0]
        tiles.append((T.TILE_NEXT, T.NEXT_TILE.format(planet=NAME[e["planet"]], sign=sign(e["new"]),
                                                      date=d(e["when"]))))
    return tiles


def notime_reading(subject, info, day):
    """Sin hora de nacimiento (notime.py): solo el signo de la Luna progresada en las cartas para el principio y el
    final de la hora posible de nacimiento; sin fechas, casa, fase, cambios de signo ni rueda. Si los signos son
    distintos — los dos."""
    import texts_notime_fr as TN
    now = P.moment_of(day)
    edges = [P.Progressed(s).at(now) for s in (info["subjects"][0], info["subjects"][-1])]
    signs = list(dict.fromkeys(p.moon.sign for p in edges))
    natal_same = subject.moon.sign == info["subjects"][-1].moon.sign == info["subjects"][0].moon.sign
    mem = P.Memory()
    paras, steps = [], []
    for s in signs:
        body, step = T.MOON_SIGN[s]
        text = body + (" " + moon_relation(subject, s) if natal_same else "")
        if len(signs) > 1:
            text = TN.IF_SIGN.format(name="Lune progressée", sign=loc(s)) + " " + text
        paras.append(text)
        steps += mem.step(T.MOON_SIGN_STEP_LABEL_OPEN.format(loc=loc(s)), step)
    title = (T.MOON_SIGN_TITLE.format(loc=loc(signs[0])) if len(signs) == 1 else
             TN.TWO_TITLE.format(name="Lune progressée", sign1=loc(signs[0]), sign2=sign(signs[1])))
    item = make_item(title, paras, steps, sign=signs[0], key="prog-moon-sign")
    item["why"] = [T.WHY_MOON.format(pos=fmt_pos(p.moon)) + f" ({T.NOTIME_IF.format(time=lbl)})"
                   for p, lbl in zip(edges, (f"{info['start']:%H:%M}", f"{info['end']:%H:%M}"))]
    item["why"].append(EB.rule(T.NOTIME_RULE))
    return {"title": f"{T.TITLE} pour le {ET.fmt_day(day)}", "date_text": ET.fmt_day(day), "intro": T.NOTIME_MOON,
            "accuracy": T.ACCURACY, "data": None, "no_time": "",       # se explica una vez, en la introducción
            "sections": [{"title": T.MOON_TAB, "intro": T.MOON_INTRO, "items": [item]}], "svg": None,
            "glance": [(T.TILE_MOON, " ou ".join(sign(s) for s in signs))], "lang": "fr"}


def progressions_reading(subject, day=None, lang="FR", theme="site", with_wheel=True):
    day = day or date.today()
    import notime
    info = notime.of(subject)
    if info is not None:
        return notime_reading(info["subjects"][1], info, day)
    data = P.progression_data(subject, day)
    mem = P.Memory()
    eph = data["eph"]
    days = round((eph - data["birth"]).total_seconds() / 86400)
    intro = T.INTRO.format(day=ET.fmt_day(day), eph=ET.fmt_day(eph.date()),
                           days=T.DAYS_AFTER.format(days="un jour" if days == 1 else f"{days} jours") if days >= 1
                           else T.SAME_DAY)
    sections = [{"title": T.MOON_TAB, "intro": T.MOON_INTRO,
                 "items": [moon_sign_item(subject, data, mem), moon_house_item(subject, data, mem),
                           phase_item(subject, data, mem)]},
                {"title": T.INGRESS_TAB, "intro": T.INGRESS_INTRO, "items": ingress_items(subject, data, mem)}]
    reading = {"title": f"{T.TITLE} pour le {ET.fmt_day(day)}", "date_text": ET.fmt_day(day), "intro": intro,
               "accuracy": T.ACCURACY, "data": data, "sections": sections,
               "svg": P.progression_wheel(subject, data["progressed"], lang, theme) if with_wheel else None,
               "lang": "fr"}
    reading["glance"] = glance(reading)
    return reading
