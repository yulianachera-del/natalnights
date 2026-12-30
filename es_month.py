"""«Tu mes» en español (28.12.2026): el mismo calendario de 30 días que month.py, con los mismos sucesos de los mismos
datos de la biblioteca (month.month_events), y los textos de texts_month_es. El resultado tiene la misma forma que
month.month_reading, más "lang": "es" (cards.month_html y report lo leen; "en" no está, como en es_synastry).
Espejo de en_month.py.
"""
from datetime import datetime, timedelta

import es_base as EB
import es_reading as R
import interpret as it
import month as M
import notime
import texts_library_es as L
import texts_month_es as T
import texts_seo_es
import transits as tr
import why as W

NATURE = M.NATURE


def day_label(day):
    """«5 de marzo» (el año se ve en las fechas del calendario)."""
    return f"{day.day} de {texts_seo_es.MONTHS_LOW[day.month - 1]}"


def when(moment):
    """«18 de marzo de 2027, 23:45», hora de esta computadora (el mismo momento que month.local_time)."""
    local = datetime.strptime(M.local_time(moment), "%d.%m.%Y, %H:%M")
    return f"{texts_seo_es.day_text(local.date())}, {local:%H:%M}"


def the(point):
    """«el Sol», «Mercurio»: como sustantivo en la frase."""
    return T.THE.get(point, T.NAME[point])


def de(text):
    """«se trata de el estudio» → «se trata del estudio» (HOUSE_ABOUT empieza con artículo)."""
    return text.replace(" de el ", " del ")


def cap(text):
    return text[:1].upper() + text[1:]


def verb(aspect, point):
    key = "conjunction_angle" if aspect == "conjunction" and point in T.WHICH else aspect
    return T.VERB[key].format(point=T.POINT[point])


def which(point):
    return T.WHICH.get(point, "que muestra")


def title_of(planet, point, aspect):
    return f"{T.NAME[planet]} → {T.NAME[point]}: {T.ASPECT[aspect]}"


def mars_step(nature, used):
    """Un consejo sin repetir dentro del mes (used: conjunto común), como en en_month."""
    for step in T.MARS_STEP[nature]:
        if ("Mars", nature, step) not in used:
            used.add(("Mars", nature, step))
            return step + "."
    return T.MARS_STEP[nature][0] + "."


def transit_item(subject, data, day, planet, aspect, point, moment, seen, used, said, houses):
    nature = NATURE[aspect]
    sky = data["skies"].get(day)
    sky_house = M.house(subject, getattr(sky, planet.lower()).abs_pos) if sky is not None else None
    pair = (planet, aspect, point)
    label = T.STEPS_LABEL.format(day=day_label(day))
    if pair in seen:                                     # el mismo aspecto otra vez (bucle retrógrado)
        paragraphs = [T.AGAIN.format(planet=the(planet), verb=verb(aspect, point), prev=day_label(seen[pair]))]
        steps = []
    elif planet == "Mars":
        paragraphs = [T.MARS_TEXT[point][nature]]
        steps = [(label, mars_step(nature, used))]
    else:
        result, step = T.RESULT[planet][point][nature]
        parts = []
        house_said = bool(sky_house and planet in said)
        if house_said:                                   # la casa de este planeta ya se nombró ese día
            parts.append(T.SENTENCE_ASPECT_SAME.format(planet=the(planet), verb=verb(aspect, point),
                                                       which=which(point), role=T.POINT_ROLE[point]))
        if sky_house and not house_said:
            first = houses.get((planet, sky_house))
            if first is None or first == day:            # primera vez en el mes: completo; después, breve con fecha
                houses[(planet, sky_house)] = day
                parts.append(T.SENTENCE_HOUSE.format(Planet=cap(the(planet)), h=sky_house,
                                                     focus=T.HOUSE_FOCUS[planet][sky_house]))
            else:
                parts.append(T.SENTENCE_HOUSE_AGAIN.format(Planet=cap(the(planet)), h=sky_house,
                                                           first=day_label(first)))
        if not house_said:
            # sin la frase de la casa (sin hora de nacimiento) el sujeto se nombra: «Ese día Mercurio forma…»
            parts.append(T.SENTENCE_ASPECT.format(subject="" if sky_house else the(planet) + " ",
                                                  verb=verb(aspect, point), which=which(point),
                                                  role=T.POINT_ROLE[point]))
        said.add(planet)
        natal_house = it.point_house(subject, point) if point not in ("Ascendant", "Medium_Coeli") else None
        if natal_house and natal_house != sky_house:
            parts.append(T.SENTENCE_NATAL.format(point=the(point), h=natal_house, about=T.HOUSE_ABOUT[natal_house]))
        parts.append(T.SENTENCE_RESULT.format(result=result))
        paragraphs = [de(" ".join(parts))]
        steps = [(label, cap(step) + ".")]
    seen.setdefault(pair, day)
    why = [EB.pos(subject, point)]
    if sky is not None:
        p = getattr(sky, planet.lower())
        why.append(T.WHY_SKY.format(planet=T.NAME[planet], day=day_label(day),
                                    pos=f"{R.deg(p.position)} {L.SIGN_NAME[p.sign]}")
                   + (T.WHY_SKY_HOUSE.format(h=sky_house) if sky_house else ""))
    why.append(T.WHY_EXACT.format(aspect=T.ASPECT[aspect], when=when(moment)))
    why.append(EB.rule(T.WHY_RULE_TRANSIT.format(exact=str(M.EXACT_ORB).replace(".", ","),
                                                 orb=f"{tr.ORB:.1f}".replace(".", ","))))
    return {"title": title_of(planet, point, aspect), "kind": "transit", "nature": nature, "planet": planet,
            "point": point, "aspect": aspect, "paragraphs": paragraphs, "steps": steps, "why": W.dedupe(why),
            "text": " ".join(paragraphs)}


def lunation_item(day, kind, sign, h):
    loc = L.SIGN_LOC[sign]
    label = T.STEPS_LABEL.format(day=day_label(day))
    what = T.NEW_WORD if kind == "new" else T.FULL_WORD
    if h is None:                     # sin hora de nacimiento: la casa no se sabe, solo el suceso
        title, text, step = ((T.NOTIME_NEW_TITLE, T.NOTIME_NEW_TEXT, T.NOTIME_NEW_STEP) if kind == "new"
                             else (T.NOTIME_FULL_TITLE, T.NOTIME_FULL_TEXT, T.NOTIME_FULL_STEP))
        return {"title": title.format(loc=loc), "kind": "lunation", "nature": None, "lunation": kind,
                "paragraphs": [text], "steps": [(label, cap(step))], "text": text,
                "why": [T.WHY_LUNATION.format(what=what, loc=loc), EB.rule(T.WHY_LUNATION_RULE_NOTIME)]}
    if kind == "new":
        title = T.NEW_TITLE.format(loc=loc, h=h)
        text = T.NEW_LEAD.format(h=h) + " " + T.NEW_THEN.format(start=T.NEW_START[h])
        step = T.NEW_STEP[h]
    else:
        title = T.FULL_TITLE.format(loc=loc, h=h)
        text = T.FULL_LEAD.format(h=h) + " " + T.FULL_THEN.format(see=T.FULL_SEE[h])
        step = T.FULL_STEP[h]
    why = [T.WHY_LUNATION.format(what=what, loc=loc) + T.WHY_SKY_HOUSE.format(h=h), EB.rule(T.WHY_LUNATION_RULE)]
    return {"title": title, "kind": "lunation", "nature": None, "lunation": kind, "paragraphs": [text],
            "steps": [(label, cap(step) + ".")], "why": why, "text": text}


def ingress_item(subject, h):
    text = T.INGRESS.format(h=h, focus=T.HOUSE_FOCUS["Sun"][h])
    return {"title": T.INGRESS_TITLE.format(h=h), "kind": "ingress", "nature": None,
            "paragraphs": [text], "steps": [], "text": text,
            "why": [EB.cusp(subject, h), EB.rule(T.WHY_INGRESS_RULE)]}


def station_item(day, planet, kind, h, moment=None):
    title = T.STATION_TITLE[kind].format(planet=T.NAME[planet])
    template = T.STATION_RETRO if kind == "retro" else T.STATION_DIRECT
    if h is None:                     # sin hora de nacimiento: sin la frase de la casa
        template = template.split(T.STATION_HOUSE_SPLIT)[0]
    text = de(template.format(planet=T.NAME[planet], meaning=T.STATION_MEANING[planet], h=h or "",
                              about=T.HOUSE_ABOUT[h] if h else ""))
    why = []
    if moment is not None:
        why.append(T.WHY_STATION.format(when=when(moment)) + (T.WHY_SKY_HOUSE.format(h=h) if h else ""))
    why.append(EB.rule(T.WHY_STATION_RULE))
    return {"title": title, "kind": "station", "nature": None, "station": kind, "planet": planet,
            "paragraphs": [text], "steps": [(T.STEPS_LABEL.format(day=day_label(day)), cap(T.STATION_STEP[kind]) + ".")],
            "text": text, "why": why}


def month_reading(subject, start, days=M.DAYS):
    """El calendario en español: {"start", "end", "title", "days", "no_time", "date_text", "lang": "es"}."""
    if notime.of(subject) is not None:
        subject = notime.View(subject)
    unknown = isinstance(subject, notime.View)
    data = M.month_events(subject, start, days)
    by_day = {d: [] for d in data["days"]}
    seen, used, said, houses = {}, set(), {}, {}
    for day, planet, aspect, point, moment in data["transits"]:
        by_day[day].append(transit_item(subject, data, day, planet, aspect, point, moment, seen, used,
                                        said.setdefault(day, set()), houses))
    for day, kind, sign, h in data["lunations"]:
        if h or unknown:
            by_day[day].append(lunation_item(day, kind, sign, h))
    for day, h in data["ingress"]:
        if h:
            by_day[day].append(ingress_item(subject, h))
    for day, planet, kind, h, moment in data["stations"]:
        if h or unknown:
            by_day[day].append(station_item(day, planet, kind, h, moment))
    order = {"lunation": 0, "station": 1, "ingress": 2, "transit": 3}
    out = []
    for d, info in sorted(data["days"].items()):
        events = sorted(by_day[d], key=lambda e: order[e["kind"]])
        out.append({"day": d, "moon_house": info["moon_house"], "moon_sign": info["moon_sign"],
                    "moon": T.MOON_HOUSE.get(info["moon_house"], ""), "events": events})
    last = data["end"] - timedelta(days=1)
    return {"start": data["start"], "end": data["end"], "title": T.TITLE, "days": out, "lang": "es",
            "no_time": T.NOTIME_NOTE if unknown else "",
            "date_text": f"{texts_seo_es.day_text(start)} — {texts_seo_es.day_text(last)}"}
