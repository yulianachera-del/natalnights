"""«Your month» in English (22.12.2026): the same 30-day calendar as month.py — the same events from the same library
data (month.month_events: exact aspects of the Sun, Mercury, Venus and Mars, the Moon's house, the Sun's new house,
stations, new and full Moons) — with English texts from texts_month_en. The result has the same shape as
month.month_reading, plus "en": True (cards.month_html and report read it).
"""
from datetime import timedelta

import en_base as EB
import en_reading as R
import interpret as it
import month as M
import notime
import texts_library_en as L
import texts_month_en as T
import texts_seo_en
import transits as tr
import why as W

NATURE = M.NATURE


def day_label(day):
    """«March 5» (the year is clear from the calendar's dates)."""
    return f"{texts_seo_en.MONTHS_NOM[day.month - 1]} {day.day}"


def when(moment):
    """«March 18, 2027, 23:45» in this computer's time (the same moment as month.local_time)."""
    from datetime import datetime
    local = datetime.strptime(M.local_time(moment), "%d.%m.%Y, %H:%M")
    return f"{texts_seo_en.day_text(local.date())}, {local:%H:%M}"


def the(point):
    """«the Sun», «Mercury» — as a noun in a sentence."""
    return T.THE.get(point, T.NAME[point])


def cap(text):
    return text[:1].upper() + text[1:]


def verb(aspect, point):
    key = "conjunction_angle" if aspect == "conjunction" and point in T.WHICH else aspect
    return T.VERB[key].format(point=T.POINT[point])


def which(point):
    return T.WHICH.get(point, "which shows")


def title_of(planet, point, aspect):
    return f"{T.NAME[planet]} → {T.NAME[point]}: {T.ASPECT[aspect]}"


def mars_step(nature, used):
    """A tip without repeats within the month (used — shared set), as transits.step_sentence."""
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
    if pair in seen:                                     # the same aspect again (retrograde loop)
        paragraphs = [T.AGAIN.format(Planet=cap(the(planet)), verb=verb(aspect, point), prev=day_label(seen[pair]))]
        steps = []
    elif planet == "Mars":
        paragraphs = [T.MARS_TEXT[point][nature]]
        steps = [(label, mars_step(nature, used))]
    else:
        result, step = T.RESULT[planet][point][nature]
        parts = []
        house_said = bool(sky_house and planet in said)
        if house_said:                                   # this planet's house is already named that day
            parts.append(T.SENTENCE_ASPECT_SAME.format(Planet=the(planet), verb=verb(aspect, point),
                                                       which=which(point), role=T.POINT_ROLE[point]))
        if sky_house and not house_said:
            first = houses.get((planet, sky_house))
            if first is None or first == day:            # first time this month — in full, then briefly with a date
                houses[(planet, sky_house)] = day
                parts.append(T.SENTENCE_HOUSE.format(Planet=cap(the(planet)), h=R.nth(sky_house),
                                                     focus=T.HOUSE_FOCUS[planet][sky_house]))
            else:
                parts.append(T.SENTENCE_HOUSE_AGAIN.format(Planet=cap(the(planet)), h=R.nth(sky_house),
                                                           first=day_label(first)))
        if not house_said:
            # without the house sentence (no birth time) «it» would have nothing to refer to — name the planet
            parts.append(T.SENTENCE_ASPECT.format(pronoun="it" if sky_house else the(planet),
                                                  verb=verb(aspect, point), which=which(point),
                                                  role=T.POINT_ROLE[point]))
            parts[-1] = cap(parts[-1])
        said.add(planet)
        natal_house = it.point_house(subject, point) if point not in ("Ascendant", "Medium_Coeli") else None
        if natal_house and natal_house != sky_house:
            parts.append(T.SENTENCE_NATAL.format(point=the(point), h=R.nth(natal_house),
                                                 about=T.HOUSE_ABOUT[natal_house]))
        parts.append(T.SENTENCE_RESULT.format(result=result))
        paragraphs = [" ".join(parts)]
        steps = [(label, cap(step) + ".")]
    seen.setdefault(pair, day)
    why = [EB.pos(subject, point)]
    if sky is not None:
        p = getattr(sky, planet.lower())
        why.append(T.WHY_SKY.format(planet=T.NAME[planet], day=day_label(day),
                                    pos=f"{R.deg(p.position)} {L.SIGN_NAME[p.sign]}")
                   + (T.WHY_SKY_HOUSE.format(h=R.nth(sky_house)) if sky_house else ""))
    why.append(T.WHY_EXACT.format(aspect=T.ASPECT[aspect], when=when(moment)))
    why.append(EB.rule(T.WHY_RULE_TRANSIT.format(exact=M.EXACT_ORB, orb=f"{tr.ORB:.1f}")))
    return {"title": title_of(planet, point, aspect), "kind": "transit", "nature": nature, "planet": planet,
            "point": point, "aspect": aspect, "paragraphs": paragraphs, "steps": steps, "why": W.dedupe(why),
            "text": " ".join(paragraphs)}


def lunation_item(day, kind, sign, h):
    loc = L.SIGN_LOC[sign]
    label = T.STEPS_LABEL.format(day=day_label(day))
    what = T.NEW_WORD if kind == "new" else T.FULL_WORD
    if h is None:                     # no birth time: the house is unknown, only the event itself
        title, text, step = ((T.NOTIME_NEW_TITLE, T.NOTIME_NEW_TEXT, T.NOTIME_NEW_STEP) if kind == "new"
                             else (T.NOTIME_FULL_TITLE, T.NOTIME_FULL_TEXT, T.NOTIME_FULL_STEP))
        return {"title": title.format(loc=loc), "kind": "lunation", "nature": None, "lunation": kind,
                "paragraphs": [text], "steps": [(label, cap(step))], "text": text,
                "why": [T.WHY_LUNATION.format(what=what, loc=loc), EB.rule(T.WHY_LUNATION_RULE_NOTIME)]}
    if kind == "new":
        title = T.NEW_TITLE.format(loc=loc, h=R.nth(h))
        text = T.NEW_LEAD.format(h=R.nth(h)) + " " + T.NEW_THEN.format(start=T.NEW_START[h])
        step = T.NEW_STEP[h]
    else:
        title = T.FULL_TITLE.format(loc=loc, h=R.nth(h))
        text = T.FULL_LEAD.format(h=R.nth(h)) + " " + T.FULL_THEN.format(see=T.FULL_SEE[h])
        step = T.FULL_STEP[h]
    why = [T.WHY_LUNATION.format(what=what, loc=loc) + T.WHY_SKY_HOUSE.format(h=R.nth(h)),
           EB.rule(T.WHY_LUNATION_RULE)]
    return {"title": title, "kind": "lunation", "nature": None, "lunation": kind, "paragraphs": [text],
            "steps": [(label, cap(step) + ".")], "why": why, "text": text}


def ingress_item(subject, h):
    text = T.INGRESS.format(h=R.nth(h), focus=T.HOUSE_FOCUS["Sun"][h])
    return {"title": T.INGRESS_TITLE.format(h=R.nth(h)), "kind": "ingress", "nature": None,
            "paragraphs": [text], "steps": [], "text": text,
            "why": [EB.cusp(subject, h), EB.rule(T.WHY_INGRESS_RULE)]}


def station_item(day, planet, kind, h, moment=None):
    title = T.STATION_TITLE[kind].format(planet=T.NAME[planet])
    template = T.STATION_RETRO if kind == "retro" else T.STATION_DIRECT
    if h is None:                     # no birth time — no sentence about the house
        template = template.split(" It's moving")[0]
    text = template.format(planet=T.NAME[planet], meaning=T.STATION_MEANING[planet], h=R.nth(h) if h else "",
                           about=T.HOUSE_ABOUT[h] if h else "")
    why = []
    if moment is not None:
        why.append(T.WHY_STATION.format(when=when(moment)) + (T.WHY_SKY_HOUSE.format(h=R.nth(h)) if h else ""))
    why.append(EB.rule(T.WHY_STATION_RULE))
    return {"title": title, "kind": "station", "nature": None, "station": kind, "planet": planet,
            "paragraphs": [text], "steps": [(T.STEPS_LABEL.format(day=day_label(day)), cap(T.STATION_STEP[kind]) + ".")],
            "text": text, "why": why}


def month_reading(subject, start, days=M.DAYS):
    """The calendar in English: {"start", "end", "title", "days", "no_time", "date_text", "en": True}."""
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
    return {"start": data["start"], "end": data["end"], "title": T.TITLE, "days": out, "en": True,
            "no_time": T.NOTIME_NOTE if unknown else "",
            "date_text": f"{texts_seo_en.day_text(start)} — {texts_seo_en.day_text(last)}"}
