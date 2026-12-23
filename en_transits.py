"""Transits in English (22.12.2026): the same reading as transits.transits_reading — the same periods, aspects and
dates from the library (transits.periods_around, today_aspects, sky_on) and the same chain of reasons (transits.story):
the house the sky planet is moving through → which point of your chart it touches and which side of it → «So …» →
where it shows → waves, a repeat or what it means in practice. Texts come from texts_transits_en, _ties_en,
_scenes_en and _steps_en. The result has the same shape as transits.transits_reading, plus "en": True.

The extra circumstances of a transit (natal links of the point, the houses it rules, other transits to it at the
same time) — en_links.py, since 22.12.2026; as in Ukrainian, they are shown only in «Full» and in the PDF.
"""
import re
from datetime import date, datetime, timedelta, timezone

import chart_base as cb
import en_base as EB
import en_links
import en_reading as R
import interpret as it
import notime
import texts_library_en as L
import texts_month_en as TME
import texts_seo_en
import texts_transits_en as T
import texts_transits_scenes_en as TS
import texts_transits_steps_en as ST
import texts_transits_ties_en as TT
import transits as tr
import why as W
from natal_links import pick

NAME = {**TME.NAME, "Ascendant": "Ascendant", "Medium_Coeli": "MC"}
MAX_WORDS = 26          # a link sentence with the point's side longer than this — two sentences


def fmt_day(d):
    return texts_seo_en.day_text(d)


def fmt_orb(orb):
    return f"{orb:.1f}"


def join(items):
    items = list(items)
    return items[0] if len(items) == 1 else ", ".join(items[:-1]) + " and " + items[-1]


def cap(text):
    return text[:1].upper() + text[1:]


def the(point):
    """«the Sun», «Mercury», «the Ascendant», «the MC»."""
    return TME.THE.get(point, NAME[point])


def words(text):
    return len(text.split())


_SENT = re.compile(r"(?<=[.!?”])\s+(?=[A-Z“])")


def sentences(text):
    return [s for s in _SENT.split(text.strip()) if s]


def title_of(planet, point, aspect):
    return f"{NAME[planet]} → {NAME[point]}: {TME.ASPECT[aspect]}"


def transit_text(planet, point, nature):
    return T.TRANSIT_TEXT[planet][point][nature]


def core_text(planet, point, nature):
    """The author's text as a conclusion: (first sentence, the rest, whether the text stays whole).
    «Pluto presses on your Ascendant: difficult relationships … are possible.» → «So difficult relationships …»."""
    text = transit_text(planet, point, nature)
    first = sentences(text)[0]
    rest = text[len(first):].strip()
    whole = ": " not in first
    if not whole:
        first = TT.RESULT.format(text=first.split(": ", 1)[1].strip())
    return first.strip(), rest, whole


def link_facet(link, point, facet, planet):
    """The link and the point's side in one sentence («…your natal Mercury, which shows how…»); if it's too long —
    two («…your natal Mercury. Your Mercury shows how…»)."""
    whole = f"{link}, {TT.WHICH.get(point, 'which')} {facet}."
    if words(whole) <= MAX_WORDS:
        return whole
    owner = TT.OWNER_SAME.format(planet=NAME[point]) if point == planet else TT.OWNER[point]
    return f"{link}. {owner} {facet}."


def scene_sentence(subject, point, nature, sky_house, mem):
    """In which life situations it shows: the scene for this point in its house. The Ascendant and MC don't need
    one: their role is already named in the link sentence."""
    h = it.point_house(subject, point)
    if not h or point not in TS.SCENE:
        return ""
    scenes = TS.SCENE[point][h]
    scene = pick(scenes[2:] if nature == "hard" else scenes[:2], mem)
    lead = pick(TT.WHERE_LEAD[nature], mem)
    template = TT.WHERE_SAME if h == sky_house else pick(TT.WHERE, mem)
    return template.format(point=the(point), Point=cap(the(point)), h=R.nth(h), lead=lead, scene=scene)


def waves_text(period, day, mem):
    """The paragraph about waves: why there are several, what each brings (tense relative to the chosen date)."""
    stages = tr.stages_of(period)
    if len(stages) < 2:
        return ""
    planet, nature, aspect = NAME[period["planet"]], period["nature"], period["aspect"]
    exact = sum(1 for _, is_exact in stages if is_exact)
    known = period["start"] and period["end"]
    if exact >= 2:
        parts = [TT.REASON_EXACT.format(planet=planet, aspect=TT.ASPECT_EXACT[aspect], waves=TT.WAVES[nature],
                                        times=TT.TIMES.get(exact, TT.TIMES_OPEN) if known else TT.TIMES_OPEN)]
    else:
        parts = [TT.REASON_NEAR.format(planet=planet, waves=TT.WAVES[nature])]
    near_last = None if stages[-1][1] else stages[-1][0]
    days = [d for d, _ in (stages[:-1] if near_last else stages)]

    def add(pos, group):
        if group:
            when = tr.tense(group[0], day)
            parts.append(pick(TT.STAGE[nature][pos][when], mem).format(
                d=join([fmt_day(d) for d in group]), theme=TT.THEME[period["planet"]][nature]))

    add("first", days[:1])
    for when in ("past", "future"):
        add("again", [d for d in days[1:-1] if tr.tense(d, day) == when])
    if len(days) > 1:
        add("last", days[-1:])
    if near_last:
        when = tr.tense(near_last, day)
        parts.append(TT.NEAR_FACT[when].format(d=fmt_day(near_last), planet=planet, aspect=TT.ASPECT_NO[aspect]))
        parts.append(pick(TT.NEAR_MEANS[nature][when], mem).format(example=TT.NEAR_EXAMPLE[period["planet"]]))
    return " ".join(parts)


def ending(period, planet, nature, day, mem):
    """The end of an item with no waves or repeat: the influence is fading, or what it means in daily life."""
    stages = tr.stages_of(period) if period else []
    if len(stages) == 1 and period["end"] and tr.is_active(period, day) and tr.tense(stages[0][0], day) == "past":
        return pick(TT.FADING[nature], mem).format(planet=NAME[planet], d=fmt_day(stages[0][0]))
    fresh = [x for x in TT.PRACTICE[planet][nature] if mem[x] < TT.PRACTICE_MAX]
    return pick(fresh, mem) if fresh else ""


def story(subject, planet, point, nature, memory, period=None, sky=None, previous=None, day=None, periods=(),
         sky_hits=None):
    """The transit's reading: (paragraphs, modes) — the same chain as transits.story: the chain of reasons → the extra
    circumstances (only «Full» and the PDF) → waves, a repeat or what it means in practice."""
    mem = memory.mem
    first, rest, whole = core_text(planet, point, nature)
    chain, head, sky_house = [], [], None
    if sky is not None:
        sky_house = cb.house_of_longitude(subject, getattr(sky, planet.lower()).abs_pos)
    again = sky_house is not None and mem["en-house", planet] > 0
    if sky_house is not None and (whole or not again):
        text = TT.HOUSE_PASS.format(planet=NAME[planet], h=R.nth(sky_house), text=TT.HOUSE_PASS_TEXT[planet][sky_house])
        (head if len(sentences(text)) > 1 else chain).append(text)
        mem["en-house", planet] += 1
    if not whole:
        kind = "alone" if sky_house is None else "again" if again else "house"
        start = pick(TT.LINK_START[kind], mem).format(planet=NAME[planet], h=R.nth(sky_house) if sky_house else "")
        if previous is not None:
            chain.append(TT.LINK_AGAIN[nature].format(start=start, natal=TT.NATAL[point]))
        else:
            own = TT.FACET[point][planet]
            facet = pick([own] + [x for x in TT.FACET[point].values() if x != own], mem)
            link = TT.LINK[nature].format(start=start, natal=TT.NATAL[point])
            chain.append(link_facet(link, point, facet, planet))
    elif chain or head:
        first = TT.WHOLE_LEAD + first
    chain += [first, scene_sentence(subject, point, nature, sky_house, mem)]
    extras = []
    if previous is not None:                       # the circumstances were named with the previous wave
        when = tr.tense(previous, day)
        tail = TT.REPEAT[when].format(d=fmt_day(previous)) + pick(TT.REPEAT_MEANS[nature][when], mem)
    else:
        extras = en_links.circumstances(memory, planet, point, nature, period, periods, sky_hits, day)
        tail = waves_text(period, day, mem) if period else ""
    if tail:
        chain.append(rest)
    else:
        tail = (rest + " " + ending(period, planet, nature, day, mem)).strip()
    blocks = [(head, ""), (chain, "")] + [(x, tr.TM.EXTRA_MODE) for x in extras] + [([tail], "")]
    out = [(" ".join(x for x in part if x), mode) for part, mode in blocks if any(part)]
    return [x for x, _ in out], [mode for _, mode in out]


def step_sentence(planet, nature, used):
    """The main tip without repeats within the reading (used — a shared set)."""
    options = [(planet, step) for step in T.TRANSIT_STEP[planet][nature]]
    options += [("spare", step) for step in T.TRANSIT_STEP_SPARE[nature]]
    for who, step in options:
        key = ("en", who, nature, step)
        if key not in used:
            used.add(key)
            return cap(step) + "."
    return cap(options[0][1]) + "."


def main_step(planet, nature, used, mem, spare=True):
    """The main tip, as transits.main_step: a fresh one while there is one; when all have been used, none if the
    item already has a tip for the nearest exact date, otherwise the least used one (not always the first)."""
    options = [(planet, step) for step in T.TRANSIT_STEP[planet][nature]]
    options += [("spare", step) for step in T.TRANSIT_STEP_SPARE[nature]]
    for who, step in options:
        if ("en", who, nature, step) not in used:
            used.add(("en", who, nature, step))
            mem["en main step", step] += 1
            return cap(step) + "."
    if not spare:
        return None
    step = min((s for _, s in options), key=lambda s: mem["en main step", s])
    mem["en main step", step] += 1
    return cap(step) + "."


def near_step(subject, point, nature, period, day, mem, used):
    """The tip for the nearest exact date (from the chosen date on): a concrete action for this point in its house."""
    if period is None:
        return None
    ahead = [d for d in tr.exact_days(period) if day is None or d >= day][:2]
    h = it.point_house(subject, point)
    if not ahead or not h:
        return None
    if point in ST.ANGLE:
        options = list(ST.ANGLE[point][nature])
    else:
        own = ST.NEAR[point][h][("soft", "conj", "hard").index(nature)]
        options = [own] if ("en-near", own) not in used else [own, *ST.HOUSE[h][nature]]
        used.add(("en-near", own))
    return T.STEP_NEAR.format(dates=join([fmt_day(d) for d in ahead])), cap(pick(options, mem)) + "."


def concrete(subject, planet, point, nature, used, memory, period=None, **extra):
    parts, modes = story(subject, planet, point, nature, memory, period=period, **extra)
    near = near_step(subject, point, nature, period, extra.get("day"), memory.mem, used)
    main = main_step(planet, nature, used, memory.mem, spare=near is None)
    steps = ([(T.STEP_MAIN, main)] if main else []) + ([near] if near else [])
    return parts, modes, steps


def with_steps(text, steps):
    return text + (" What you can do: " + " ".join(f"{k}: {v}" for k, v in steps) if steps else "")


def period_line(period):
    start, end = period["start"], period["end"]
    if start and end:
        line = T.PERIOD_BOTH.format(a=fmt_day(tr._local_day(start)), b=fmt_day(tr._local_day(end)))
    elif end:
        line = T.PERIOD_END.format(b=fmt_day(tr._local_day(end)))
    elif start:
        line = T.PERIOD_START.format(a=fmt_day(tr._local_day(start)))
    else:
        line = T.ALL_PERIOD
    exact = [fmt_day(tr._local_day(m)) for m, orb in period["exacts"] if orb <= tr.EXACT_ORB]
    near = [(m, orb) for m, orb in period["exacts"] if orb > tr.EXACT_ORB and m not in period.get("edge", ())]
    if exact:
        line += T.PERIOD_EXACT.format(dates=join(exact))
    for m, orb in near:
        line += T.PERIOD_NEAR.format(d=fmt_day(tr._local_day(m)), orb=fmt_orb(orb))
    return line


def today_link(planet, point, aspect):
    return {"text": T.SEE_TODAY_LINK, "step": T.TODAY_TITLE, "key": tr.today_key(planet, point, aspect)}


def today_section(subject, sky, periods, day, memory):
    items, used = [], set()
    found = tr.today_aspects(subject, sky)
    sky_hits = {(a.p1_name, a.p2_name): tr.NATURE[a.aspect] for a in found}
    for a in found:
        nature = tr.NATURE[a.aspect]
        period = next((p for p in periods if (p["planet"], p["point"], p["aspect"]) == (a.p1_name, a.p2_name, a.aspect)
                       and tr.is_active(p, day)), None)
        motion = T.MOTION.get(a.aspect_movement, "")
        head = T.NOW_ORB.format(orb=fmt_orb(a.orbit)) + (T.NOW_MOTION.format(motion=motion) if motion else ".")
        position = " ".join([head] + ([period_line(period)] if period else []))
        parts, modes, steps = concrete(subject, a.p1_name, a.p2_name, nature, used, memory, period=period, sky=sky,
                                       day=day, sky_hits=sky_hits, periods=periods)
        meaning = " ".join(parts)
        items.append({"title": title_of(a.p1_name, a.p2_name, a.aspect),
                      "text": with_steps(position + " " + meaning, steps),
                      "position": position, "meaning": meaning, "meaning_parts": parts, "part_modes": modes,
                      "steps": steps, "planet": a.p1_name, "point": a.p2_name, "aspect": a.aspect, "nature": nature,
                      "orb": a.orbit, "key": tr.today_key(a.p1_name, a.p2_name, a.aspect)})
    if not items:
        items = [{"title": "", "text": T.TODAY_NONE}]
    return {"title": T.TODAY_TITLE, "intro": T.TODAY_INTRO, "items": items}


def houses_now_section(subject, sky):
    if notime.no_time(subject):        # without a birth time there are no houses
        links = [{"text": T.NOTIME_LINKS[0], "step": T.TODAY_TITLE, "key": None},
                 {"text": T.NOTIME_LINKS[1], "step": T.NEXT_YEAR_TAB, "key": None}]
        return {"title": T.HOUSES_NOW_TITLE, "intro": "",
                "items": [{"title": "", "text": T.NOTIME_HOUSES, "links": links}]}
    items = []
    for planet in tr.TRANSITING:
        p = getattr(sky, planet.lower())
        house = cb.house_of_longitude(subject, p.abs_pos)
        title = T.HOUSE_NOW_TITLE.format(planet=NAME[planet], loc=L.SIGN_LOC[p.sign],
                                         retro=T.RETRO_MARK if p.retrograde else "", h=R.nth(house))
        items.append({"title": title, "text": T.TRANSIT_HOUSE[planet][house], "planet": planet, "house": house,
                      "fact_in_title": True})
    return {"title": T.HOUSES_NOW_TITLE, "intro": T.HOUSES_NOW_INTRO, "items": items}


def year_section(periods, day, subject, memory, mars=False, today_pairs=()):
    last_day = day + timedelta(days=tr.AHEAD_DAYS)
    ahead = [p for p in periods
             if (p["planet"] == "Mars") == mars
             and (p["end"] is None or tr._local_day(p["end"]) >= day)
             and (p["start"] is None or tr._local_day(p["start"]) <= last_day)]
    ahead.sort(key=lambda p: (p["start"] or datetime.min.replace(tzinfo=timezone.utc), p["exacts"][0][0]))
    items, used, previous = [], set(), {}
    for p in ahead:
        pair = (p["planet"], p["point"], p["aspect"])
        steps, modes, links = [], [""], []
        if pair in today_pairs and tr.is_active(p, day):      # already explained in «The sky on the chosen date»
            parts = [T.SEE_TODAY]
            links = [today_link(*pair)]
        else:
            parts, modes, steps = concrete(subject, p["planet"], p["point"], p["nature"], used, memory, period=p,
                                           previous=previous.get(pair), day=day, periods=periods)
        meaning = " ".join(parts)
        if tr.stages_of(p):
            previous[pair] = tr.stages_of(p)[-1][0]
        items.append({"title": title_of(*pair[:2], p["aspect"]), "text": with_steps(period_line(p) + " " + meaning, steps),
                      "position": period_line(p), "meaning": meaning, "meaning_parts": parts, "part_modes": modes,
                      "steps": steps, "planet": p["planet"], "point": p["point"], "aspect": p["aspect"],
                      "nature": p["nature"], "period": p, "key": tr.period_key(p), **({"links": links} if links else {})})
    if not items:
        items = [{"title": "", "text": T.MARS_NONE if mars else T.YEAR_NONE}]
    if mars:
        return {"title": T.MARS_TITLE, "intro": T.MARS_INTRO, "items": items}
    return {"title": T.YEAR_TITLE, "intro": T.YEAR_INTRO, "items": items}


def count(n, kind):
    one, many = T.COUNT[kind]
    return f"{n} {one if n == 1 else many}"


def glance(reading):
    """Summary tiles: (label, value) — only from the sections already worked out."""
    day = reading["date"]
    today = [i for i in reading["sections"][0]["items"] if i["title"]]
    year = [i for sec in reading["sections"][2:4] for i in sec["items"] if i.get("period")]
    exacts = sorted((tr._local_day(m), i["title"]) for i in year for m, orb in i["period"]["exacts"]
                    if orb <= tr.EXACT_ORB and tr._local_day(m) >= day)
    slow = sum(1 for i in year if i["planet"] != "Mars")
    out = [(T.GLANCE_NOW, count(len(today), "transit"))]
    if exacts:
        when, title = exacts[0]
        out.append((T.GLANCE_NEXT, f"{fmt_day(when)}: {title}"))
    out.append((T.GLANCE_SLOW, count(slow, "period")))
    return out


TILE_TABS = {T.GLANCE_NOW: T.YEAR_GRAPH, T.GLANCE_NEXT: T.TODAY_TITLE, T.GLANCE_SLOW: T.NEXT_YEAR_TAB}


# ------------------------------------------------------------------ «Why this?»

def sky_pos(sky, planet, subject, day=None):
    p = getattr(sky, planet.lower())
    pos = f"{R.deg(p.position)} {L.SIGN_NAME[p.sign]}"
    h = None if notime.no_time(subject) else cb.house_of_longitude(subject, p.abs_pos)
    if h:
        pos += T.WHY_HOUSE.format(h=R.nth(h))
    if p.retrograde:
        pos += ", retrograde"
    if day is None:
        return T.WHY_SKY_ONLY.format(planet=NAME[planet], pos=pos)
    return T.WHY_SKY.format(planet=NAME[planet], day=fmt_day(day), pos=pos)


def in_chart(subject, point):
    line, name = EB.pos(subject, point), EB.short(point)
    return line.replace(f"{name}:", f"{name} in your chart:", 1) if line else ""


def exact_lines(period):
    out = []
    for moment, orb in period["exacts"]:
        if moment in period.get("edge", ()):
            continue
        tpl = T.WHY_EXACT if orb <= tr.EXACT_ORB else T.WHY_NEAREST
        out.append(tpl.format(d=fmt_day(tr._local_day(moment)), orb=EB.orb_text(orb)))
    start, end = period["start"], period["end"]
    if start or end:
        span = " ".join(x for x in (f"from {fmt_day(tr._local_day(start))}" if start else "",
                                    f"to {fmt_day(tr._local_day(end))}" if end else "") if x)
        out.append(T.WHY_SPAN.format(span=span))
    return out


def add_why(subject, sky, sections, day, periods):
    for section in sections:
        for item in section["items"]:
            planet = item.get("planet")
            if not planet:
                continue
            if item.get("point"):
                point = item["point"]
                lines = []
                if item.get("orb") is not None and "period" not in item:          # «The sky on the chosen date»
                    lines.append(sky_pos(sky, planet, subject, day))
                    lines.append(in_chart(subject, point))
                    lines.append(T.WHY_ASPECT.format(planet=NAME[planet], aspect=TME.ASPECT[item["aspect"]],
                                                     point=NAME[point], orb=EB.orb_text(item["orb"])))
                    period = next((p for p in periods if (p["planet"], p["point"], p["aspect"]) ==
                                   (planet, point, item["aspect"]) and tr.is_active(p, day)), None)
                else:
                    lines.append(in_chart(subject, point))
                    period = item.get("period")
                if period:
                    lines += exact_lines(period)
                lines.append(EB.rule(T.WHY_RULE))
                item["why"] = W.dedupe([x for x in lines if x])
            elif item.get("house"):                       # «Where the slow planets are now»
                h = item["house"]
                item["why"] = W.dedupe([sky_pos(sky, planet, subject), EB.cusp(subject, h),
                                        EB.cusp(subject, h % 12 + 1), EB.rule(T.WHY_HOUSE_RULE)])
    return sections


def transits_reading(subject, day=None, lang="EN", theme="site", with_wheel=True):
    import timeline
    day = day or date.today()
    sky = tr.sky_on(subject, day)
    periods = tr.periods_around(subject, day)
    if notime.of(subject) is not None:
        subject = notime.View(subject)
    memory = tr.memory_for(subject)
    today = today_section(subject, sky, periods, day, memory)
    pairs = {(i["planet"], i["point"], i["aspect"]) for i in today["items"] if i.get("planet")}
    sections = [today, houses_now_section(subject, sky),
                year_section(periods, day, subject, memory, today_pairs=pairs),
                year_section(periods, day, subject, memory, mars=True, today_pairs=pairs)]
    add_why(subject, sky, sections, day, periods)
    return {
        "title": T.TRANSITS_TITLE, "date": day, "date_text": fmt_day(day), "summary": T.TRANSITS_SUMMARY,
        "sections": sections, "en": True,
        "timeline": {"slow": timeline.timeline_svg(periods, day, today_pairs=pairs, en=True),
                     "mars": timeline.timeline_svg(periods, day, True, today_pairs=pairs, en=True)},
        "svg": tr.transit_wheel(subject, sky, lang, theme) if with_wheel else None,
        "no_time": T.NOTIME_NOTE if isinstance(subject, notime.View) else "",
    }
