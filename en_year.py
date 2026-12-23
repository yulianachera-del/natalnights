"""«Year by month» in English (22.12.2026): the same overview as year.year_reading — the same solar return, the same
transit periods, stations and eclipses from the library, the same months, the same order of importance and the same
choice of events, links and tips — with English texts from texts_year_en. What does not depend on a language
(year.year_data, transit_events, score, links_of, groups_of, members, Memory) is taken from year.py itself, so the two
languages cannot show different events; only the putting-together of the sentences is mirrored here. The result has
the same shape as year.year_reading, plus "en": True.
"""
import re
from datetime import date, datetime, timedelta

import en_base as EB
import en_reading as R
import en_transits as ET
import notime
import texts_library_en as L
import texts_month_en as TME
import texts_seo_en
import texts_transits_en as TT
import texts_year_en as TY
import transits as tr
import year as Y

NAME = TY.NAME
_SO = re.compile(r"\bso\b", re.IGNORECASE)


def cap(text):
    return text[:1].upper() + text[1:]


def a_an(phrase):
    return "an" if phrase[:1].lower() in "aeiou" else "a"


def nth(h):
    return EB.nth(h) if h else ""


def fmt_d(day):
    """«February 12»."""
    return f"{TY.MONTHS[day.month - 1]} {day.day}"


def fmt_d_year(day):
    return f"{TY.MONTHS[day.month - 1]} {day.day}, {day.year}"


def month_title(a, b):
    """«February 2027 · February 1–28»; a partial or merged month — «January 2027 · January 17–31» / «May 1 – June 1»."""
    last = b - timedelta(days=1)
    name = TY.MONTHS[a.month - 1]
    if Y.full_month(a, b):
        return f"{name} {a.year} · {name} 1–{last.day}"
    if a.month == last.month:
        return f"{name} {a.year} · {name} {a.day}–{last.day}"
    return f"{name} {a.year} · {fmt_d(a)} – {fmt_d(last)}"


def no_house(template, h):
    """Without a birth time (no house) the same template without the house: «… (your {h} house)» and
    «… in your {h} house» are removed."""
    return template if h else template.replace(" (your {h} house)", "").replace(" in your {h} house", "")


def title_of(pair):
    return ET.title_of(pair[0], pair[1], pair[2])


def inst_many(points):
    """«your natal Sun» / «your natal Sun and Mercury» / with the angles — each one separately."""
    if len(points) == 1:
        return TY.NATAL[points[0]]
    if any(p in Y.ANGLE_HOUSE for p in points):
        return EB.and_list([TY.NATAL[p] for p in points])
    return TY.NATAL_MANY.format(names=EB.and_list([TY.NAME[p] for p in points]))


def verb(planet, point, aspect, again, past):
    return TY.VERB[tr.NATURE[aspect]][past].format(again="again " if again else "", obj=TY.NATAL[point])


def where_sentence(subject, points, mem, data, use_solar):
    """Where in life: the house of a point is explained once per overview (only the explained points are marked); the
    house of the solar return Ascendant — as a separate conclusion. Points from different houses: the first."""
    new = [p for p in points if p not in mem.points]
    if not new:
        return ""
    if len(new) == 1 and new[0] in TY.POINT_GIST:
        mem.points.add(new[0])
        return TY.POINT_GIST[new[0]]
    named = [p for p in new if p not in TY.POINT_GIST]
    if not named:
        return ""
    h = Y.point_house(subject, named[0])
    if h is None:                        # without a birth time there are no houses
        return ""
    named = [p for p in named if Y.point_house(subject, p) == h]
    mem.points.update(named)
    if use_solar and h == data["tone_house"] and ("tone", h) not in mem.links and len(named) == 1:
        mem.links.add(("tone", h))
        return TY.TONE.format(Point=TY.YOUR[named[0]], h=nth(h), note=TY.TONE_NOTE[h])
    area = mem.pick(TY.HOUSE_AREA[h])
    if len(named) == 1:
        return TY.WHERE.format(Point=TY.YOUR[named[0]], h=nth(h), area=area)
    return TY.WHERE_MANY.format(count=TY.COUNT.get(len(named), TY.COUNT_OTHER), h=nth(h), area=area)


def solar_sentences(data, subject, events, nature, mem):
    """The sentences about the solar return for the events of one planet (one or two points) — as
    year.solar_sentences: the same point in the solar return up to LINK_MAX times per pair, two points with the same
    link in one sentence, the ruler of the year up to RULER_MAX."""
    planet = events[0]["pair"][0]
    groups, out = {}, []
    for e in events:
        point = e["pair"][1]
        if point not in data["solar_hits"] or mem.link_count.get((planet, point), 0) >= TY.LINK_MAX:
            continue
        mem.link_count[(planet, point)] = mem.link_count.get((planet, point), 0) + 1
        sp, sp_nature, sp_aspect, _ = data["solar_hits"][point][0]
        if sp in tr.TRANSITING:
            sp_nature = Y.nature_of(sp, sp_aspect)
        groups.setdefault((sp, sp_nature), []).append(point)
    for (sp, sp_nature), points in groups.items():
        sp_name = TY.SOLAR_POINT_NAME.get(sp, TY.NAME.get(sp, sp))
        inst = inst_many(points)
        if sp == planet and sp_nature == nature:
            text = mem.pick(TY.LINK_SAME).format(SP=sp_name, state=TY.SOLAR_STATE[sp_nature], inst=inst)
            end = [x for x in TY.LINK_SAME_END if x not in mem.said]
            if end:                                  # a new closing line each time; when they run out — none
                mem.said.add(end[0])
                text += " " + end[0]
            out.append(text)
        elif nature == "hard" and sp_nature != "hard":
            # a second support in the same paragraph is worded differently (23.12.2026: «There is support too» twice)
            again = any(x.startswith(TY.LINK_SUPPORT.split("{")[0]) for x in out)
            out.append((TY.LINK_SUPPORT_MORE if again else TY.LINK_SUPPORT).format(SP=sp_name, inst=inst))
        elif nature != "hard" and sp_nature == "hard":
            out.append(TY.LINK_EASE.format(SP=sp_name, inst=inst))
        elif nature == "hard":
            subject_text = "your " + EB.and_list([TY.NAME[p] for p in points])
            out.append(TY.LINK_BOTH_HARD.format(subject=subject_text, be="is" if len(points) == 1 else "are",
                                                SP=sp_name))
        else:
            out.append(TY.LINK_BOTH_SOFT.format(SP=sp_name, inst=inst))
    out = [x for x in out if x not in mem.said]                 # the same sentence twice in an overview — no
    mem.said.update(out)
    month = events[0]["day"].month
    if planet == data["ruler"] and mem.ruler < TY.RULER_MAX and ("ruler", month) not in mem.links:
        mem.links.add(("ruler", month))
        mem.ruler += 1
        out.append(mem.pick(TY.RULER).format(Planet=TY.NAME[planet]))
    return out


def result_sentence(options, past, mem, strict=False, before=""):
    """The conclusion: the least used variant. strict — only a variant not used yet (for additional paragraphs); if
    there is none — None, and the paragraph isn't composed."""
    fresh = [o for o in options if o[past] not in mem.said]
    if strict and not fresh:
        return None
    text = mem.pick(fresh or options)[past]
    mem.said.add(text)
    # «So» not when «so» is already in the conclusion or in the previous sentence («…, so… So…»)
    leads = [x for x in TY.LEADS if not (x == "So" and (_SO.search(text) or _SO.search(before.split(". ")[-1])))]
    return TY.RESULT_LINE.format(lead=mem.pick(leads), result=text)


def targets(mates):
    """(an exact «square to your natal Sun», «a square to your natal Sun») for one or several near passes."""
    if len({m["pair"][2] for m in mates}) == 1:
        items = [f"{TY.ASPECT_TO[mates[0]['pair'][2]]} {inst_many([m['pair'][1] for m in mates])}"]
    else:
        items = [f"{TY.ASPECT_TO[m['pair'][2]]} {TY.NATAL[m['pair'][1]]}" for m in mates]
    exact = "an exact " + " and an exact ".join(items)
    form = " and ".join(f"{a_an(i)} {i}" for i in items)
    return exact, form


def single_paragraph(data, subject, e, today, mem, use_solar, near_mates=()):
    planet, point, aspect = e["pair"]
    nature = Y.nature_of(planet, aspect)
    past = Y.tense_i(e["day"], today)
    parts = []
    if e["kind"] == "near":
        st_ = Y.station_near(data, e)
        mates = [e] + list(near_mates)
        exact, form = targets(mates)
        if st_:
            text = no_house(TY.NEAR_STATION[past], st_["house"]).format(
                d=fmt_d(e["day"]), Planet=NAME[planet], h=nth(st_["house"]), target=exact)
        elif e["orb"] <= TY.NEAR_CLOSE_ORB:
            text = TY.NEAR[past].format(d=fmt_d(e["day"]), Planet=NAME[planet], target=exact)
        else:
            text = TY.NEAR_FAR[past].format(d=fmt_d(e["day"]), Planet=NAME[planet], target=form)
        parts.append(text)
        points = [m["pair"][1] for m in mates]
    else:
        fact = TY.FACT_AGAIN if e.get("prev") else TY.FACT
        parts.append(fact.format(d=fmt_d(e["day"]), Planet=NAME[planet],
                                 prev=fmt_d_year(e["prev"]) if e.get("prev") else "",
                                 verb=verb(planet, point, aspect, bool(e.get("prev")), past)))
        points = [point]
    if e.get("prev") and e["kind"] == "near":
        parts.append(TY.PREV[Y.tense_i(e["prev"], today) == 0].format(prev=fmt_d_year(e["prev"])))
    where = where_sentence(subject, points, mem, data, use_solar)
    if where:
        parts.append(where)
    if use_solar:
        parts += solar_sentences(data, subject, [e] + list(near_mates), nature, mem)
    parts.append(result_sentence(TY.RESULT[planet][tr.NATURE[aspect]], past, mem, before=parts[-1] if parts else ""))
    return " ".join(parts)


def pair_paragraph(data, subject, e1, e2, today, mem, use_solar):
    """The same planet and nature, two points in one house: «On February 12 Saturn …, and on February 23, …»."""
    planet = e1["pair"][0]
    nature = Y.nature_of(planet, e1["pair"][2])
    past = Y.tense_i(e1["day"], today)
    prefix = TY.PAIR_OBJ[tr.NATURE[e1["pair"][2]]]
    again = bool(e1.get("prev")) and bool(e2.get("prev"))       # «again» — only when both repeat
    parts = [TY.FACT_PAIR.format(d=fmt_d(e1["day"]), Planet=NAME[planet],
                                 verb=verb(planet, e1["pair"][1], e1["pair"][2], again, past),
                                 d2=fmt_d(e2["day"]), obj2=prefix + TY.NATAL[e2["pair"][1]])]
    where = where_sentence(subject, [e1["pair"][1], e2["pair"][1]], mem, data, use_solar)
    if where:
        parts.append(where)
    if use_solar:
        parts += solar_sentences(data, subject, [e1, e2], nature, mem)
    parts.append(result_sentence(TY.RESULT[planet][tr.NATURE[e1["pair"][2]]], past, mem,
                                 before=parts[-1] if parts else ""))
    return " ".join(parts)


def both_paragraph(data, subject, e1, e2, today, mem, use_solar):
    """Two planets to the same point within a week: tension and support together — one conclusion."""
    point = e1["pair"][1]
    n1, n2 = Y.nature_of(e1["pair"][0], e1["pair"][2]), Y.nature_of(e2["pair"][0], e2["pair"][2])
    s1, s2 = TY.STATE[tr.NATURE[e1["pair"][2]]], TY.STATE[tr.NATURE[e2["pair"][2]]]
    past = Y.tense_i(e1["day"], today)
    if e1["day"] == e2["day"]:
        days = fmt_d(e1["day"])
    elif e1["day"].month == e2["day"].month:
        days = f"{TY.MONTHS[e1['day'].month - 1]} {e1['day'].day} and {e2['day'].day}"
    else:
        days = f"{fmt_d(e1['day'])} and {fmt_d(e2['day'])}"
    p1, p2 = NAME[e1["pair"][0]], NAME[e2["pair"][0]]
    parts = [TY.BOTH_FACT[past].format(d=days, point=TY.NATAL[point]),
             (TY.BOTH_SAME[past].format(P1=p1, P2=p2, s1=s1) if s1 == s2
              else TY.BOTH_STATE[past].format(P1=p1, s1=s1, P2=p2, s2=s2))]
    for e in (e1, e2):
        if e.get("prev"):
            parts.append(TY.BOTH_PREV.format(Planet=NAME[e["pair"][0]], was=TY.WAS[0 if e["prev"] < today else 1],
                                             prev=fmt_d_year(e["prev"])))
    where = where_sentence(subject, [point], mem, data, use_solar)
    if where:
        parts.append(where)
    if use_solar:
        for e, n in ((e1, n1), (e2, n2)):
            parts += solar_sentences(data, subject, [e], n, mem)
    key = tuple(sorted((n1 if n1 != "conj" else "soft", n2 if n2 != "conj" else "soft"), key=lambda x: x != "hard"))
    parts.append(result_sentence(TY.MIX[key], past, mem, before=parts[-1] if parts else ""))
    return " ".join(parts)


def eclipse_name(e):
    """«a total solar eclipse», «an annular solar eclipse»."""
    adj = TY.ECL_TYPE[e["kind"]].get(e["type"], "")
    phrase = (adj + " " if adj else "") + f"{TY.ECL_KIND[e['kind']]} eclipse"
    return f"{a_an(phrase)} {phrase}"


def eclipse_paragraph(e, today, mem):
    past = Y.tense_i(e["day"], today)
    parts = [TY.ECL_FACT[past].format(d=fmt_d(e["day"]), name=eclipse_name(e))]
    near = TY.ECL_NEAR.format(inst=TY.NATAL[e["near"]]) if e["near"] else ""
    if e["house"]:
        parts.append(TY.ECL_WHERE[past].format(h=nth(e["house"]), near=near,
                                               area=mem.pick(TY.HOUSE_AREA[e["house"]])))
    elif e["near"]:                      # without a birth time — only the closeness to your planet
        parts.append(TY.ECL_NEAR_NOTIME[past].format(inst=TY.NATAL[e["near"]]))
    parts.append(mem.pick(TY.ECL_MEANS[e["kind"]]))
    parts.append(result_sentence(TY.ECL_RESULT[e["kind"]], past, mem, before=parts[-1] if parts else ""))
    return " ".join(parts)


def result_options(group):
    """The variants of the conclusion of a paragraph (the same ones the *_paragraph functions take)."""
    kind, e1, e2 = group
    if kind == "eclipse":
        return TY.ECL_RESULT[e1["kind"]]
    if kind == "both":
        n1, n2 = Y.nature_of(e1["pair"][0], e1["pair"][2]), Y.nature_of(e2["pair"][0], e2["pair"][2])
        return TY.MIX[tuple(sorted((n1 if n1 != "conj" else "soft", n2 if n2 != "conj" else "soft"),
                                   key=lambda x: x != "hard"))]
    return TY.RESULT[e1["pair"][0]][tr.NATURE[e1["pair"][2]]]


def has_fresh(group, today, mem):
    past = Y.tense_i(group[1]["day"], today)
    return any(o[past] not in mem.said for o in result_options(group))


def month_item(data, subject, a, b, today, mem, use_solar=True, first_open=False):
    """An item of a month: title, paragraphs (the main one — for all modes, the rest — «Full»), tips, «Why this?»."""
    past_month = b <= today
    inside = lambda d: a <= d < b                                                    # noqa: E731
    evs = [e for e in data["events"] if inside(e["day"])]
    stage = [e for e in evs if e["kind"] in ("exact", "near")]
    for e in stage:
        e["score"] = Y.score(data, subject, e)
    stage.sort(key=lambda e: (-e["score"], e["day"]))
    slow_exact = [e for e in stage if e["pair"][0] in Y.SLOW]
    slow_start = [e for e in evs if e["kind"] == "start" and e["pair"][0] in Y.SLOW]
    ecl = [e for e in data["eclipses"] if inside(e["day"])]
    quiet = not slow_start and not slow_exact
    cands = [(max(x["score"] for x in Y.members(g)) + (Y.GROUP_BONUS if len(Y.members(g)) > 1 else 0), g)
             for g in Y.groups_of(stage, subject)]
    cands += [(Y.ECLIPSE_SCORE + (2 if e["near"] else 0), ("eclipse", e, None)) for e in ecl]
    cands.sort(key=lambda c: (-c[0], c[1][1]["day"]))
    chosen = []
    paras, modes, steps, why, described = [], [], [], [], set()
    for _, g in cands:                           # an additional paragraph — only with a conclusion not seen yet
        if len(chosen) >= Y.MAIN_LIMIT:
            break
        if chosen and not has_fresh(g, today, mem):
            continue                             # the event stays in «Also this month»
        n = len(chosen)
        chosen.append(g)
        kind, e1, e2 = g
        if kind == "eclipse":
            text = eclipse_paragraph(e1, today, mem)
            described.add(("eclipse", e1["day"]))
        elif kind == "both":
            text = both_paragraph(data, subject, e1, e2, today, mem, use_solar)
        elif kind == "pair":
            text = pair_paragraph(data, subject, e1, e2, today, mem, use_solar)
        elif kind == "near":
            text = single_paragraph(data, subject, e1, today, mem, use_solar, near_mates=e2)
        else:
            text = single_paragraph(data, subject, e1, today, mem, use_solar)
        if kind != "eclipse":
            described.update(id(x) for x in Y.members(g))
        paras.append(text)
        modes.append("" if n == 0 else "full")
        why += why_lines(data, subject, g, use_solar)
    q_exact = TY.QUIET_EXACT.get(len(slow_exact))
    if quiet and q_exact:
        lead = TY.QUIET[past_month].format(mon=TY.MONTHS[a.month - 1], exact=q_exact[0], exact_past=q_exact[1])
        if paras:
            paras[0] = lead + " " + paras[0]
        else:
            paras.append(lead)
            modes.append("")
    sun_text, sun_house = sun_sentence(data, a, b, today, use_solar, mem)
    if sun_text:
        paras.append(sun_text)
        modes.append("full" if paras[:-1] else "")
        why.append(EB.rule(TY.WHY_SUN_RULE))
    also = also_items(data, evs, ecl, described, a, b)
    if also:
        paras.append(TY.ALSO.format(items=" · ".join(also)))
        modes.append("full")
    cont = continuing(data, evs, a, b)
    if cont:
        paras.append(TY.CONTINUE.format(items=", ".join(cont)))
        modes.append("full")
    pointer = pointer_line(data, b)
    if pointer:
        paras.append(pointer)
        modes.append("full")
    links = []
    if first_open:
        paras.append(TY.LINKS_TEXT if use_solar else TY.LINKS_TEXT_FREE)
        modes.append("full")
        links = [{"text": TY.LINK_TRANSITS, "step": TT.STEP_TITLE, "key": None}]
        if use_solar:
            links.append({"text": TY.LINK_SOLAR, "step": "Solar return", "key": None})
    if not past_month:
        steps = month_steps(data, subject, chosen, sun_house, today, b, mem)
    title = month_title(a, b) + (f" — {TY.QUIET_MARK}" if quiet else "")
    why.append(EB.rule(TY.WHY_MAIN_RULE.format(solar=TY.WHY_MAIN_SOLAR if use_solar else "")))
    item = {"title": title, "paragraphs": paras, "para_modes": modes, "steps": steps, "why": dedupe(why),
            "text": " ".join(paras), "start": a, "end": b, "past": past_month, "now": a <= today < b,
            "quiet": quiet, "key": f"year-{a:%Y%m%d}",
            "events": event_titles(evs, ecl, data, a, b), "headline": headline(chosen)}
    if links:
        item["links"] = links
    return item


def dedupe(lines):
    import why as W
    return W.dedupe(lines)


def sun_sentence(data, a, b, today, use_solar, mem):
    """The background of a month: the Sun through your houses. Returns (text, the house of the Sun for the tip)."""
    days = [(d, h) for d, h in sorted(data["sun"].items()) if a <= d < b and h]
    if not days:
        return "", None
    changes = [(d, h) for i, (d, h) in enumerate(days) if i and h != days[i - 1][1]]
    if not changes:
        h = days[0][1]
        text = TY.SUN_ALL[b <= today].format(h=nth(h), x=TY.SUN_FOCUS[h])
    else:
        d, h = changes[-1]
        if d <= today < b:
            text = TY.SUN_NOW.format(d=fmt_d(d), h=nth(h), x=TY.SUN_FOCUS[h])
        else:
            text = TY.SUN_FROM[d < today].format(d=fmt_d(d), h=nth(h), x=TY.SUN_FOCUS[h])
    if use_solar and h == data["tone_house"] and ("tone", h) not in mem.links:
        mem.links.add(("tone", h))
        text += " " + TY.SUN_TONE.format(note=TY.TONE_NOTE[h])
    return text, h


def month_steps(data, subject, chosen, sun_house, today, b, mem):
    """Up to STEPS_LIMIT tips: for each described event that hasn't passed, and for the time the Sun is in a house."""
    steps = []
    for kind, e1, e2 in chosen:
        if len(steps) >= Y.STEPS_LIMIT - 1:
            break
        e = e1 if e1["day"] >= today or kind not in ("both", "pair") else e2
        if e["day"] < today:
            continue
        if kind == "eclipse":
            steps.append((e["day"], TY.ECL_STEP_LABEL.format(d=fmt_d(e["day"])), cap(TY.ECL_STEP[e["kind"]]) + "."))
            continue
        planet, point, aspect = e["pair"]
        h = Y.point_house(subject, point)
        # without a birth time (no house) — the author's tips of the transits for the sky planet itself
        pool = TY.STEP[h][tr.NATURE[aspect]] if h else TT.TRANSIT_STEP[planet][tr.NATURE[aspect]]
        options = [s for s in pool if s not in mem.steps]
        if not options:
            continue
        text = options[0]
        mem.steps.add(text)
        steps.append((e["day"], TY.STEP_LABEL.format(d=fmt_d(e["day"])), cap(text) + "."))
    if sun_house and TY.SUN_STEP[sun_house] not in mem.steps:
        mem.steps.add(TY.SUN_STEP[sun_house])
        steps.append((b, TY.SUN_STEP_LABEL.format(h=nth(sun_house)), cap(TY.SUN_STEP[sun_house]) + "."))
    return [(k, v) for _, k, v in sorted(steps, key=lambda x: x[0])]


def ecl_label(e):
    adj = TY.ECL_TYPE[e["kind"]].get(e["type"], "")
    return f"{adj} {TY.ECL_KIND[e['kind']]} eclipse".strip()


def also_items(data, evs, ecl, described, a, b):
    """The rest of the events of the month — dates and names, by date."""
    rows = []
    for e in evs:
        if id(e) in described:
            continue
        d, title = fmt_d(e["day"]), title_of(e["pair"])
        if e["kind"] == "exact":
            rows.append((e["day"], (TY.ALSO_AGAIN if e.get("prev") else TY.ALSO_EXACT).format(d=d, title=title)))
        elif e["kind"] == "near":
            rows.append((e["day"], TY.ALSO_NEAR.format(d=d, title=title)))
        elif e["kind"] == "start":
            rows.append((e["day"], TY.ALSO_START.format(d=d, title=title)))
        elif e["kind"] == "end":
            rows.append((e["day"], TY.ALSO_END.format(d=d, title=title)))
    for s in data["stations"]:
        if a <= s["day"] < b and Y.show_station(data, s):
            rows.append((s["day"], no_house(TY.ALSO_STATION[s["type"]], s["house"]).format(
                d=fmt_d(s["day"]), planet=NAME[s["planet"]], h=nth(s["house"]))))
    for e in ecl:
        if ("eclipse", e["day"]) not in described:
            adj = TY.ECL_TYPE[e["kind"]].get(e["type"], "")
            text = no_house(TY.ALSO_ECLIPSE, e["house"]).format(
                d=fmt_d(e["day"]), type=adj, kind=TY.ECL_KIND[e["kind"]], h=nth(e["house"]))
            rows.append((e["day"], text.replace("  ", " ")))
    return [r for _, r in sorted(rows, key=lambda r: r[0])]


def continuing(data, evs, a, b):
    """Long transits of slow planets that last the whole month without an event in it — only the names."""
    with_events = {id(e["period"]) for e in evs}
    out = []
    for p in data["periods"]:
        if p["planet"] == "Mars" or id(p) in with_events:
            continue
        if (p["start"] is None or tr._local_day(p["start"]) < a) and \
                (p["end"] is None or tr._local_day(p["end"]) >= b - timedelta(days=1)):
            out.append(ET.title_of(p["planet"], p["point"], p["aspect"]))
    return sorted(out)


def pointer_line(data, b):
    """The exact date of a slow planet in the first POINTER_DAYS days of the next month — a line without explanation."""
    soon = [e for e in data["events"] if e["kind"] == "exact" and e["pair"][0] in Y.SLOW
            and b <= e["day"] < b + timedelta(days=Y.POINTER_DAYS) and e["day"] < data["s1"]]
    if not soon:
        return ""
    e = min(soon, key=lambda e: e["day"])
    return TY.POINTER.format(d=fmt_d(e["day"]), title=title_of(e["pair"]))


def event_titles(evs, ecl, data, a, b):
    """For the strip and the free version: dates and names of the events of the month (without interpretation)."""
    rows = [(e["day"], f"{fmt_d(e['day'])} · {title_of(e['pair'])}") for e in evs if e["kind"] in ("exact", "near")]
    rows += [(e["day"], TY.EVENT_ECLIPSE.format(d=fmt_d(e["day"]), type=TY.ECL_TYPE[e["kind"]].get(e["type"], ""),
                                                kind=TY.ECL_KIND[e["kind"]]).replace("  ", " "))
             for e in ecl]
    return [t for _, t in sorted(rows)]


def headline(chosen):
    """In short for the strip: the date and name of the main event."""
    if not chosen:
        return ""
    kind, e, _ = chosen[0]
    if kind == "eclipse":
        return TY.HEADLINE_ECLIPSE.format(d=fmt_d(e["day"]), kind=TY.ECL_KIND[e["kind"]])
    return f"{fmt_d(e['day'])} · {title_of(e['pair'])}"


def _when(iso):
    t = datetime.fromisoformat(iso.replace("Z", "+00:00")).astimezone()
    return TY.WHY_COMPUTER_TIME.format(date=texts_seo_en.day_text(t.date()), time=t.strftime("%H:%M"))


def _pos(sign, pos, house):
    return f"{R.deg(pos)} {L.SIGN_NAME[sign]}" + (TY.WHY_HOUSE.format(h=nth(house)) if house else "")


def why_lines(data, subject, group, use_solar=True):
    """The data for «Why this?». Without the solar return (the free sample) — without the lines about it."""
    kind, e1, e2 = group
    if kind == "eclipse":
        e = e1
        lines = [TY.WHY_ECLIPSE.format(kind=cap(TY.ECL_KIND[e["kind"]]), type=e["type"], when=_when(e["iso"]),
                                       pos=_pos(e["sign"], e["pos"], e["house"]))]
        if e["near"]:
            lines.append(ET.in_chart(subject, e["near"]))
        return lines
    lines = []
    for e in Y.members(group):
        planet, point, aspect = e["pair"]
        lines.append(ET.in_chart(subject, point))
        lines.append(f"{title_of(e['pair'])}: {ET.period_line(e['period'])}")
        for sp, _, sp_aspect, orb in (data["solar_hits"].get(point, [])[:1] if use_solar else []):
            lines.append(TY.WHY_SOLAR.format(SP=TY.SOLAR_POINT_NAME.get(sp, TY.NAME.get(sp, sp)), point=NAME[point],
                                             aspect=TME.ASPECT[sp_aspect], orb=EB.orb_text(orb)))
        if use_solar and planet == data["ruler"]:
            lines.append(TY.WHY_RULER.format(planet=NAME[planet]))
        if e["kind"] == "near":
            st_ = Y.station_near(data, e)
            if st_:
                lines.append(TY.WHY_STATION.format(
                    planet=NAME[planet], motion=TY.WHY_RETRO if st_["type"] == "SR" else TY.WHY_DIRECT,
                    when=_when(st_["iso"]), pos=_pos(st_["sign"], st_["pos"], st_["house"])))
    return lines


def year_reading(subject, day=None, city=None):
    """The overview of the year: {"title", "period_text", "place", "months": [an item of a month], "sample": the current
    month without the solar return, "intro", "tone"}, as year.year_reading, plus "en": True."""
    day = day or date.today()
    data = dict(Y.year_data(subject, day, city))
    data["events"] = Y.transit_events(data)
    # without a birth time: no solar return — the months are from transits alone, the texts are without houses
    unknown = notime.of(subject) is not None
    if unknown:
        subject = notime.View(subject)
    mem = Y.Memory()
    months, first_open = [], True
    for a, b in data["months"]:
        open_now = first_open and b > day
        months.append(month_item(data, subject, a, b, day, mem, use_solar=not unknown, first_open=open_now))
        if open_now:
            first_open = False
    cur = next(((a, b) for a, b in data["months"] if a <= day < b), data["months"][0])
    sample = month_item(data, subject, cur[0], cur[1], day, Y.Memory(), use_solar=False, first_open=True)
    sr = data["sr"]
    return {"title": f"{TY.TITLE} {data['start'].year}–{data['end'].year}", "date": day,
            "period_text": f"from {texts_seo_en.day_text(data['s0'])} to {texts_seo_en.day_text(data['s1'])}",
            "place": data["place"], "intro": TY.INTRO, "months": months, "sample": sample,
            "start": data["start"], "end": data["end"],
            "tone": None if unknown else {"sign": sr.ascendant.sign, "house": data["tone_house"],
                                          "ruler": data["ruler"]},
            "no_time": TY.NO_TIME_NOTE if unknown else "", "en": True}
