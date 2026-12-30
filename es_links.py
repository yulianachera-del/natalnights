"""Las circunstancias adicionales en español (28.12.2026): los mismos hechos y el mismo orden que
natal_links.natal_circumstances (y en_links) — los vínculos cercanos del punto en la carta natal, una influencia
compartida sobre dos puntos vinculados desde el nacimiento, las casas que rige el punto. Solo cambia la redacción
(texts_links_es). Las decisiones que dependen de lo ya dicho (Memory.once / allow) usan las mismas claves que el código
ucraniano, así que ambas lecturas nombran las mismas circunstancias.

Por ahora lo usa la revolución solar (es_solar); los tránsitos en español todavía no muestran circunstancias.
"""
import es_base as EB
import interpret as it
import texts_links_es as T
import texts_transits_ties_es as TT
from natal_links import ANGLES, others, pick, ruled_houses, strain_of

NAME = {"Sun": "el Sol", "Moon": "la Luna", "Mercury": "Mercurio", "Venus": "Venus", "Mars": "Marte",
        "Jupiter": "Júpiter", "Saturn": "Saturno", "Uranus": "Urano", "Neptune": "Neptuno", "Pluto": "Plutón",
        "Ascendant": "el Ascendente", "Medium_Coeli": "el MC"}


def cap(text):
    return text[:1].upper() + text[1:]


def pick_link(options, more, mem, here=()):
    fresh = [x for x in options if mem[x] < T.LINK_MAX and x not in here]
    return pick(fresh, mem) if fresh else more


def rel_with(nature, name):
    """«está en armonía con Marte», «está justo al lado del Sol»."""
    return EB.de(f"{T.PAIR_REL[nature]} {name}")


def acc(point, actor=None):
    """«tu Saturno natal» cuando el planeta que actúa es el mismo, para no confundirlos."""
    return TT.NATAL[point] if point == actor else NAME[point]


def rules_text(memory, houses, kind):
    """«la casa 4», «las casas 4 y 9», «la casa 2, y tradicionalmente también la 5» y las conclusiones de esas casas."""
    names = [str(h) for h, _ in houses]
    if len(houses) == 1:
        where = f"la casa {names[0]}"
    elif houses[1][1] and not houses[0][1]:
        where = f"la casa {names[0]}{T.RULES_TRAD}la {names[1]}"
    else:
        where = f"las casas {names[0]} y {names[1]}"
    return {"houses": where, "rules": "rige tradicionalmente" if houses[0][1] else "rige",
            "text": T.RULES_AND.join(pick(T.RULED[h][kind], memory.mem) for h, _ in houses)}


def natal_circumstances(memory, natal, nature, sharp, actor_id, actor, hits, when):
    """Como natal_links.natal_circumstances, en español."""
    out, name, mem, count = [], NAME[natal], memory.mem, 0
    here, said_result = set(), False
    kind = "hard" if nature == "hard" else "open"
    for other, link in others(memory.in_natal, natal):
        if count >= 3:
            break
        pair, names = tuple(sorted((natal, other))), {}
        target = TT.NATAL[other] if other == actor_id else NAME[other]
        if {nature, hits.get(other)} <= {"soft", "hard"}:            # se tocan los dos puntos vinculados
            if not memory.once("both", actor_id, *pair):
                continue
            natures = {nature, hits[other]}
            how = "open" if natures == {"soft"} else "hard" if natures == {"hard"} else "mixed"
            calm = other if hits[other] == "soft" else natal
            text = pick(T.HELP[calm] if how == "mixed" else T.ALSO[other][how], mem)
            template = pick_link(T.BOTH_HIT[how], T.BOTH_MORE[how], mem, here)
            tense_point = natal if calm == other else other
            names.update(n_acc=acc(natal, actor_id), m_acc=acc(other, actor_id), calm_acc=acc(calm, actor_id),
                         tense_inst=NAME[tense_point])
        else:
            if not memory.allow("natal", nature if nature == "conj" else kind, *pair):
                continue
            strained = "hard" if link == "hard" else "open"
            if nature == "conj":
                key, pool = ("conj", strained), T.ALSO[other][strained]
            elif kind == "open":
                key, pool = ("open", strained), T.ALSO[other]["open"]
            else:
                key = ("hard", {"soft": "open"}.get(link, link))
                pool = T.HELP[other] if link == "soft" else T.ALSO[other]["hard"]
            template, text = pick_link(T.NATAL_ALSO[key], T.NATAL_MORE[key], mem, here), pick(pool, mem)
        here.add(template)
        result = cap(text)
        if "{Result}" in template and not said_result and not text.startswith("esto "):
            result, said_result = T.RESULT.format(text=text), True
        out.append(EB.de(template.format(Result=result, lead=T.NATAL_LEAD[count], n=name, rel=rel_with(link, target),
                                         actor=actor, text=text, Text=cap(text), when=when, When=cap(when), **names)))
        count += 1
    if natal not in ANGLES:
        strain = strain_of(nature, sharp)
        own = it.point_house(memory.subject, natal)
        rules = [x for x in ruled_houses(memory.subject, natal.lower()) if x[0] != own][:2]
        rules = [x for x in rules if memory.allow("natal house", strain, x[0])]
        if rules:
            lead = T.NATAL_NEXT if out else T.NATAL_LEAD[0]
            out.append(T.RULES_NATAL.format(lead=lead, point=name, **rules_text(memory, rules, strain)))
    return out


def with_bridge(memory, natal, links, more):
    """Un puente hacia las circunstancias cuando hay varias; un conjunto largo se divide en dos párrafos."""
    if links and len(links) + len(more) > 1:
        links = [pick(T.BRIDGE, memory.mem).format(natal=TT.NATAL[natal])] + links
    return [links, more] if len(links) > 2 and more else [links + more]


def span_text(period, other, day):
    """Como transits.span_text: los días comunes de dos periodos — «Del 5 al 30 de marzo de 2027, Júpiter»; un comienzo
    pasado no se nombra; menos de MIN_SHARED días no cuentan."""
    import transits as tr
    from texts_seo_es import day_text
    found = tr.span_text(period, other, day)
    if found is None:
        return None
    starts = [tr._local_day(p["start"]) for p in (period, other) if p["start"]]
    ends = [tr._local_day(p["end"]) for p in (period, other) if p["end"]]
    a, b = max(starts, default=None), min(ends, default=None)
    if a and day and a <= day:
        a = None
    key = "both" if a and b else "end" if b else "start" if a else "open"
    first, last = a and day_text(a), b and day_text(b)
    if a and b and a.year == b.year:            # el año (y el mes) no se repiten
        first = str(a.day) if a.month == b.month else day_text(a, a.year)
    return T.SPAN[key], {"a": first, "b": last}, found[2]


def circumstances(memory, planet, point, nature, period, periods, sky_hits, day):
    """Como transits.circumstances (y en_links.circumstances), en español: los vínculos natales del punto, las casas que
    rige y otros tránsitos al mismo punto al mismo tiempo."""
    from datetime import date
    import transits as tr
    if sky_hits is not None:
        hits, actor = {n: k for (p, n), k in sky_hits.items() if p == planet}, T.ACTOR_NOW
    else:
        hits, actor = {}, T.ACTOR_PART
        for p in periods if period else []:
            if p["planet"] == planet and p["point"] != point and tr.span_text(period, p, day):
                hits.setdefault(p["point"], p["nature"])
    links = natal_circumstances(memory, point, nature, planet in tr.HEAVY, planet,
                                actor.format(planet=NAME[planet]), hits, T.WHEN)
    more, strain = [], strain_of(nature, planet in tr.HEAVY)
    together = [p for p in periods if period and p["point"] == point and p["planet"] != planet]
    together.sort(key=lambda p: -tr.TRANSITING.index(p["planet"]))
    for p in together:
        span = span_text(period, p, day)
        if len(more) >= 2 or span is None or not memory.once("multi", point, tr.period_key(period), p["planet"]):
            continue
        if not memory.allow("multi", tr.period_key(p)):
            continue
        kind = strain_of(p["nature"], p["planet"] in tr.HEAVY)
        text = pick((T.SUPPORT if kind == "open" else T.CAUTION)[p["planet"]], memory.mem)
        more.append((span[2], EB.de(pick_link(T.MULTI[strain, kind], T.MULTI_MORE, memory.mem).format(
            q=span[0].format(planet=NAME[p["planet"]], **span[1]),
            rel=rel_with(p["nature"], TT.NATAL[point]), text=text, Text=cap(text)))))
    more = [text for _, text in sorted(more, key=lambda x: x[0] or date.min)]
    return with_bridge(memory, point, links, more)


SO_NEXT = ("de modo que", "por eso")


def vary_so(paragraph):
    """Un párrafo de circunstancias junta varias tablas, y cada una explica con «, así que»: el primero se queda, los
    siguientes alternan con «de modo que» y «por eso», para que el párrafo no repita el mismo nexo tres veces."""
    parts = paragraph.split(", así que ")
    out = parts[0]
    for n, part in enumerate(parts[1:]):
        out += ", " + ("así que" if n == 0 else SO_NEXT[(n - 1) % len(SO_NEXT)]) + " " + part
    return out
