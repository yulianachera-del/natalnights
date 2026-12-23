"""The extra circumstances of a transit in English (22.12.2026): the same facts and the same order as
natal_links.natal_circumstances and transits.circumstances — the point's close links in the birth chart, a shared
influence on two points that are linked since birth, the houses the point rules, other transits to it on the same
days. Only the wording is English (texts_links_en). Decisions that depend on what was already said (Memory.once /
allow) use the same keys as the Ukrainian code, so both readings name the same circumstances.
"""
from datetime import date

import interpret as it
import natal_links as nl
import texts_links_en as T
import texts_transits_ties_en as TT
import transits as tr
from natal_links import ANGLES, others, pick, ruled_houses, strain_of

NAME = {"Sun": "the Sun", "Moon": "the Moon", "Mercury": "Mercury", "Venus": "Venus", "Mars": "Mars",
        "Jupiter": "Jupiter", "Saturn": "Saturn", "Uranus": "Uranus", "Neptune": "Neptune", "Pluto": "Pluto",
        "Ascendant": "the Ascendant", "Medium_Coeli": "the MC"}
PLANET = {k: v.replace("the ", "") for k, v in NAME.items()}


def cap(text):
    return text[:1].upper() + text[1:]


def nth(n):
    return f"{n}{'th' if 10 <= n % 100 <= 20 else {1: 'st', 2: 'nd', 3: 'rd'}.get(n % 10, 'th')}"


def pick_link(options, more, mem, here=()):
    fresh = [x for x in options if mem[x] < T.LINK_MAX and x not in here]
    return pick(fresh, mem) if fresh else more


def rel_with(nature, name):
    return f"{T.PAIR_REL[nature]} {name}"


def acc(point, actor=None):
    """«your natal Saturn» when the acting planet is the same one, so they can't be confused."""
    return TT.NATAL[point] if point == actor else NAME[point]


def rules_text(memory, houses, kind):
    """«the 4th and 9th houses» (traditional rule — marked) and the conclusions of these houses."""
    names = [nth(h) for h, _ in houses]
    if len(houses) == 1:
        where = f"the {names[0]} house"
    elif houses[1][1] and not houses[0][1]:
        where = f"the {names[0]} house{T.RULES_TRAD}the {names[1]}"
    else:
        where = f"the {names[0]} and {names[1]} houses"
    return {"houses": where, "rules": "traditionally rules" if houses[0][1] else "rules", "text": T.RULES_AND.join(pick(T.RULED[h][kind], memory.mem) for h, _ in houses)}


def natal_circumstances(memory, natal, nature, sharp, actor_id, actor, hits, when):
    """As natal_links.natal_circumstances, in English."""
    out, name, mem, count = [], NAME[natal], memory.mem, 0
    here, said_result = set(), False
    kind = "hard" if nature == "hard" else "open"
    for other, link in others(memory.in_natal, natal):
        if count >= 3:
            break
        pair, names = tuple(sorted((natal, other))), {}
        target = TT.NATAL[other] if other == actor_id else NAME[other]
        if {nature, hits.get(other)} <= {"soft", "hard"}:            # both linked points are touched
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
        if "{Result}" in template and not said_result and not text.startswith("this "):
            result, said_result = T.RESULT.format(text=text), True
        out.append(template.format(Result=result, lead=T.NATAL_LEAD[count], n=name, rel=rel_with(link, target),
                                   actor=actor, text=text, Text=cap(text), when=when, When=cap(when), **names))
        count += 1
    if natal not in ANGLES:
        strain = strain_of(nature, sharp)
        own = it.point_house(memory.subject, natal)
        rules = [x for x in ruled_houses(memory.subject, natal.lower()) if x[0] != own][:2]
        rules = [x for x in rules if memory.allow("natal house", strain, x[0])]
        if rules:
            out.append(T.RULES_NATAL.format(lead=T.NATAL_NEXT if out else T.NATAL_LEAD[0], point=name,
                                            **rules_text(memory, rules, strain)))
    return out


def with_bridge(memory, natal, links, more):
    """A bridge to the circumstances when there are several; a long set is split into two paragraphs."""
    if links and len(links) + len(more) > 1:
        links = [pick(T.BRIDGE, memory.mem).format(natal=TT.NATAL[natal])] + links
    return [links, more] if len(links) > 2 and more else [links + more]


def day_text(d):
    return f"{d.strftime('%B')} {d.day}, {d.year}"


def span_text(period, other, day):
    """As transits.span_text: the shared days of two periods — «From March 5 to 30, 2027, Jupiter»; a past start isn't
    named; fewer than MIN_SHARED days don't count."""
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
    if a and b and a.year == b.year:            # don't repeat the year (and the month)
        first = f"{a.strftime('%B')} {a.day}"
        if a.month == b.month:
            last = f"{b.day}, {b.year}"
    return T.SPAN[key], {"a": first, "b": last}, found[2]


def circumstances(memory, planet, point, nature, period, periods, sky_hits, day):
    """As transits.circumstances, in English."""
    if sky_hits is not None:
        hits, actor = {n: k for (p, n), k in sky_hits.items() if p == planet}, T.ACTOR_NOW
    else:
        hits, actor = {}, T.ACTOR_PART
        for p in periods if period else []:
            if p["planet"] == planet and p["point"] != point and tr.span_text(period, p, day):
                hits.setdefault(p["point"], p["nature"])
    links = natal_circumstances(memory, point, nature, planet in tr.HEAVY, planet,
                                actor.format(planet=PLANET[planet]), hits, T.WHEN)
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
        more.append((span[2], pick_link(T.MULTI[strain, kind], T.MULTI_MORE, memory.mem).format(
            q=span[0].format(planet=PLANET[p["planet"]], **span[1]),
            rel=rel_with(p["nature"], TT.NATAL[point]), text=text, Text=cap(text))))
    more = [text for _, text in sorted(more, key=lambda x: x[0] or date.min)]
    return with_bridge(memory, point, links, more)
