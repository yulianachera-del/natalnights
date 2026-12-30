"""Tránsitos en español (28.12.2026): la misma lectura que transits.transits_reading y en_transits — los mismos
periodos, aspectos y fechas de la biblioteca (transits.periods_around, today_aspects, sky_on) y la misma cadena de
causas (transits.story): la casa que recorre el planeta del cielo → qué punto de tu carta toca y qué lado de ese
punto → «Por eso …» → dónde se nota → olas, una repetición o qué significa en la práctica. Los textos vienen de
texts_transits_es, _ties_es, _scenes_es y _steps_es. El resultado tiene la misma forma que
transits.transits_reading, más "lang": "es" ("en" no está, como en es_month y es_synastry). Espejo de en_transits.py.

Las circunstancias adicionales de un tránsito (28.12.2026, etapa 5, parte 7; es_links.circumstances, como en_links en
inglés): los vínculos natales del punto, las casas que rige y otros tránsitos al mismo punto en las mismas fechas. Se
muestran solo en «Completo» y en el PDF, y no en una ola repetida.
"""
import re
from datetime import date, datetime, timedelta, timezone

import chart_base as cb
import es_base as EB
import es_links
import es_reading as R
import interpret as it
import notime
import texts_library_es as L
import texts_month_es as TME
import texts_seo_es
import texts_transits_es as T
import texts_transits_scenes_es as TS
import texts_transits_steps_es as ST
import texts_transits_ties_es as TT
import transits as tr
import why as W
from natal_links import pick

NAME = {**TME.NAME, "Ascendant": "Ascendente", "Medium_Coeli": "MC"}
MAX_WORDS = 26          # una frase de vínculo con el lado del punto más larga que esto — dos frases


def fmt_day(d):
    return texts_seo_es.day_text(d)


def fmt_orb(orb):
    return f"{orb:.1f}".replace(".", ",")


def join(items):
    """«a», «a y b», «a, b y c»."""
    items = list(items)
    return items[0] if len(items) == 1 else ", ".join(items[:-1]) + " y " + items[-1]


def join_days(days):
    """«5 de marzo de 2027 y el 9 de abril de 2027»: tras «el {d}» / «del {d}» cada fecha lleva su artículo."""
    days = [fmt_day(d) for d in days]
    return days[0] if len(days) == 1 else ", el ".join(days[:-1]) + " y el " + days[-1]


def cap(text):
    return text[:1].upper() + text[1:]


def the(point):
    """«el Sol», «Mercurio», «el Ascendente», «el MC»."""
    return TME.THE.get(point, NAME[point])


def words(text):
    return len(text.split())


_SENT = re.compile(r"(?<=[.!?»])\s+(?=[A-ZÁÉÍÓÚÑ¿¡«])")


def sentences(text):
    return [s for s in _SENT.split(text.strip()) if s]


def title_of(planet, point, aspect):
    return f"{NAME[planet]} → {NAME[point]}: {TME.ASPECT[aspect]}"


def transit_text(planet, point, nature):
    return T.TRANSIT_TEXT[planet][point][nature]


def core_text(planet, point, nature):
    """El texto de autor como conclusión: (primera frase, el resto, si el texto queda entero).
    «Plutón presiona tu Ascendente: son posibles relaciones difíciles…» → «Por eso son posibles relaciones…»."""
    text = transit_text(planet, point, nature)
    first = sentences(text)[0]
    rest = text[len(first):].strip()
    whole = ": " not in first
    if not whole:
        first = TT.RESULT.format(text=first.split(": ", 1)[1].strip())
    return first.strip(), rest, whole


def link_facet(link, point, facet, planet):
    """El vínculo y el lado del punto en una frase («…tu Mercurio natal, que muestra cómo…»); si es demasiado larga,
    dos («…tu Mercurio natal. Tu Mercurio muestra cómo…»)."""
    whole = f"{link}, {TT.WHICH.get(point, 'que')} {facet}."
    if words(whole) <= MAX_WORDS:
        return whole
    owner = TT.OWNER_SAME.format(planet=NAME[point]) if point == planet else TT.OWNER[point]
    return f"{link}. {owner} {facet}."


def scene_sentence(subject, point, nature, sky_house, mem):
    """En qué situaciones de la vida se nota: la escena de este punto en su casa. El Ascendente y el MC no la
    necesitan: su papel ya se nombró en la frase del vínculo."""
    h = it.point_house(subject, point)
    if not h or point not in TS.SCENE:
        return ""
    scenes = TS.SCENE[point][h]
    scene = pick(scenes[2:] if nature == "hard" else scenes[:2], mem)
    lead = pick(TT.WHERE_LEAD[nature], mem)
    template = TT.WHERE_SAME if h == sky_house else pick(TT.WHERE, mem)
    return template.format(point=the(point), Point=cap(the(point)), h=EB.nth(h), lead=lead, scene=scene)


def near_fact(when, d, planet, aspect):
    """«…aunque la cuadratura no fue exacta» / «…aunque el trígono no fue exacto»."""
    table = TT.NEAR_FACT_MASC if aspect in TT.MASC_ASPECTS else TT.NEAR_FACT
    return table[when].format(d=fmt_day(d), planet=planet, aspect=TT.ASPECT_NO[aspect])


def waves_text(period, day, mem):
    """El párrafo de las olas: por qué hay varias y qué trae cada una (tiempo verbal según la fecha elegida)."""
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
                d=join_days(group), theme=TT.THEME[period["planet"]][nature]))

    add("first", days[:1])
    for when in ("past", "future"):
        add("again", [d for d in days[1:-1] if tr.tense(d, day) == when])
    if len(days) > 1:
        add("last", days[-1:])
    if near_last:
        when = tr.tense(near_last, day)
        parts.append(near_fact(when, near_last, planet, aspect))
        parts.append(pick(TT.NEAR_MEANS[nature][when], mem).format(example=TT.NEAR_EXAMPLE[period["planet"]]))
    return " ".join(parts)


def ending(period, planet, nature, day, mem):
    """El final de un punto sin olas ni repetición: la influencia se apaga, o qué significa en el día a día."""
    stages = tr.stages_of(period) if period else []
    if len(stages) == 1 and period["end"] and tr.is_active(period, day) and tr.tense(stages[0][0], day) == "past":
        return pick(TT.FADING[nature], mem).format(planet=NAME[planet], d=fmt_day(stages[0][0]))
    fresh = [x for x in TT.PRACTICE[planet][nature] if mem[x] < TT.PRACTICE_MAX]
    return pick(fresh, mem) if fresh else ""


def story(subject, planet, point, nature, memory, period=None, sky=None, previous=None, day=None, periods=(),
          sky_hits=None):
    """La lectura del tránsito: (párrafos, modos), la misma cadena que transits.story y en_transits.story: la cadena
    de causas → olas, una repetición o qué significa en la práctica."""
    mem = memory.mem
    first, rest, whole = core_text(planet, point, nature)
    chain, head, sky_house = [], [], None
    if sky is not None:
        sky_house = cb.house_of_longitude(subject, getattr(sky, planet.lower()).abs_pos)
    again = sky_house is not None and mem["es-house", planet] > 0
    if sky_house is not None and (whole or not again):
        text = TT.HOUSE_PASS.format(planet=NAME[planet], h=EB.nth(sky_house), text=TT.HOUSE_PASS_TEXT[planet][sky_house])
        (head if len(sentences(text)) > 1 else chain).append(text)
        mem["es-house", planet] += 1
    if not whole:
        kind = "alone" if sky_house is None else "again" if again else "house"
        start = pick(TT.LINK_START[kind], mem).format(planet=NAME[planet], h=EB.nth(sky_house) if sky_house else "")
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
    if previous is not None:                       # el lado del punto y las circunstancias ya se nombraron antes
        when = tr.tense(previous, day)
        tail = TT.REPEAT[when].format(d=fmt_day(previous)) + pick(TT.REPEAT_MEANS[nature][when], mem)
    else:
        # las circunstancias adicionales (28.12.2026, como en ucraniano e inglés): solo «Completo» y el PDF
        extras = es_links.circumstances(memory, planet, point, nature, period, periods, sky_hits, day)
        tail = waves_text(period, day, mem) if period else ""
    if tail:
        chain.append(rest)
    else:
        tail = (rest + " " + ending(period, planet, nature, day, mem)).strip()
    blocks = [(head, ""), (chain, "")] + [(x, tr.TM.EXTRA_MODE) for x in extras] + [([tail], "")]
    out = [(" ".join(x for x in part if x), mode) for part, mode in blocks if any(part)]
    out = [(es_links.vary_so(x) if mode else x, mode) for x, mode in out]
    return [x for x, _ in out], [mode for _, mode in out]


def main_step(planet, nature, used, mem, spare=True):
    """El consejo principal, como transits.main_step: uno nuevo mientras lo haya; cuando ya se usaron todos, ninguno
    si el punto ya tiene un consejo para la fecha exacta más cercana; si no, el menos usado."""
    options = [(planet, step) for step in T.TRANSIT_STEP[planet][nature]]
    options += [("spare", step) for step in T.TRANSIT_STEP_SPARE[nature]]
    for who, step in options:
        if ("es", who, nature, step) not in used:
            used.add(("es", who, nature, step))
            mem["es main step", step] += 1
            return cap(step) + "."
    if not spare:
        return None
    step = min((s for _, s in options), key=lambda s: mem["es main step", s])
    mem["es main step", step] += 1
    return cap(step) + "."


def near_step(subject, point, nature, period, day, mem, used):
    """El consejo para la fecha exacta más cercana (desde la fecha elegida): una acción concreta para este punto en
    su casa."""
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
        options = [own] if ("es-near", own) not in used else [own, *ST.HOUSE[h][nature]]
        used.add(("es-near", own))
    return T.STEP_NEAR.format(dates=join_days(ahead)), cap(pick(options, mem)) + "."


def concrete(subject, planet, point, nature, used, memory, period=None, **extra):
    parts, modes = story(subject, planet, point, nature, memory, period=period, **extra)
    near = near_step(subject, point, nature, period, extra.get("day"), memory.mem, used)
    main = main_step(planet, nature, used, memory.mem, spare=near is None)
    steps = ([(T.STEP_MAIN, main)] if main else []) + ([near] if near else [])
    return parts, modes, steps


def with_steps(text, steps):
    return text + (" " + T.STEPS_LEAD + " " + " ".join(f"{k}: {v}" for k, v in steps) if steps else "")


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
    exact = [tr._local_day(m) for m, orb in period["exacts"] if orb <= tr.EXACT_ORB]
    near = [(m, orb) for m, orb in period["exacts"] if orb > tr.EXACT_ORB and m not in period.get("edge", ())]
    if exact:
        line += T.PERIOD_EXACT.format(dates=join_days(exact))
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
    if notime.no_time(subject):        # sin hora de nacimiento no hay casas
        links = [{"text": T.NOTIME_LINKS[0], "step": T.TODAY_TITLE, "key": None},
                 {"text": T.NOTIME_LINKS[1], "step": T.NEXT_YEAR_TAB, "key": None}]
        return {"title": T.HOUSES_NOW_TITLE, "intro": "",
                "items": [{"title": "", "text": T.NOTIME_HOUSES, "links": links}]}
    items = []
    for planet in tr.TRANSITING:
        p = getattr(sky, planet.lower())
        house = cb.house_of_longitude(subject, p.abs_pos)
        title = T.HOUSE_NOW_TITLE.format(planet=NAME[planet], loc=L.SIGN_LOC[p.sign],
                                         retro=T.RETRO_MARK if p.retrograde else "", h=EB.nth(house))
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
        if pair in today_pairs and tr.is_active(p, day):      # ya se interpretó en «El cielo en la fecha elegida»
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
    """Fichas del resumen: (etiqueta, valor), solo de las secciones ya calculadas."""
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


# ------------------------------------------------------------------ «¿Por qué?»

def sky_pos(sky, planet, subject, day=None):
    p = getattr(sky, planet.lower())
    pos = f"{R.deg(p.position)} {L.SIGN_NAME[p.sign]}"
    h = None if notime.no_time(subject) else cb.house_of_longitude(subject, p.abs_pos)
    if h:
        pos += T.WHY_HOUSE.format(h=EB.nth(h))
    if p.retrograde:
        pos += T.WHY_RETRO
    if day is None:
        return T.WHY_SKY_ONLY.format(planet=NAME[planet], pos=pos)
    return T.WHY_SKY.format(planet=NAME[planet], day=fmt_day(day), pos=pos)


def in_chart(subject, point):
    line, name = EB.pos(subject, point), EB.short(point)
    return line.replace(f"{name}:", f"{name}{T.WHY_IN_CHART}", 1) if line else ""


def exact_lines(period):
    out = []
    for moment, orb in period["exacts"]:
        if moment in period.get("edge", ()):
            continue
        tpl = T.WHY_EXACT if orb <= tr.EXACT_ORB else T.WHY_NEAREST
        out.append(tpl.format(d=fmt_day(tr._local_day(moment)), orb=EB.orb_text(orb)))
    start, end = period["start"], period["end"]
    if start or end:
        a = fmt_day(tr._local_day(start)) if start else ""
        b = fmt_day(tr._local_day(end)) if end else ""
        span = (f"{T.WHY_FROM.format(d=a)} {T.WHY_TO.format(d=b)}" if a and b
                else T.WHY_SINCE.format(d=a) if a else T.WHY_UNTIL.format(d=b))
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
                if item.get("orb") is not None and "period" not in item:          # «El cielo en la fecha elegida»
                    lines.append(sky_pos(sky, planet, subject, day))
                    lines.append(in_chart(subject, point))
                    lines.append(T.WHY_ASPECT.format(planet=NAME[planet], aspect=TME.ASPECT[item["aspect"]],
                                                     point=the(point), orb=EB.orb_text(item["orb"])))
                    period = next((p for p in periods if (p["planet"], p["point"], p["aspect"]) ==
                                   (planet, point, item["aspect"]) and tr.is_active(p, day)), None)
                else:
                    lines.append(in_chart(subject, point))
                    period = item.get("period")
                if period:
                    lines += exact_lines(period)
                lines.append(EB.rule(T.WHY_RULE))
                item["why"] = W.dedupe([x for x in lines if x])
            elif item.get("house"):                       # «Dónde están ahora los planetas lentos»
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
        "sections": sections, "lang": "es",
        "timeline": {"slow": timeline.timeline_svg(periods, day, today_pairs=pairs, en="es"),
                     "mars": timeline.timeline_svg(periods, day, True, today_pairs=pairs, en="es")},
        "svg": tr.transit_wheel(subject, sky, lang, theme) if with_wheel else None,
        "no_time": T.NOTIME_NOTE if isinstance(subject, notime.View) else "",
    }
