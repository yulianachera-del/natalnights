"""«Quintiles et semi-sextiles» французькою (етап 4, частина 8, 02.01.2027): дзеркало fr_minor (а той — minor_reading).

Ті самі аспекти в тому самому порядку, та сама пам'ять про сказане (minor_reading.Memory), той самий вибір
варіантів, текстів домів, обставин і порад; французькі лише слова (texts_minor_fr). Нічого не рахується понад те, що
рахує minor_reading. Абзаци й поради проходять fr_base.de («tout près de le Soleil» → «tout près du Soleil»).
"""
import fr_base as EB
import fr_big3 as E3
import interpret as it
import minor_reading as M
import natal_core as nc
import texts_minor_fr as T


def mid(point):
    """«le Soleil», «Mars» — inside a sentence; cap() at its start."""
    return EB.nm(point)


def big(point):
    return EB.cap(EB.nm(point))


def orb_text(x):
    return T.ORB_TINY if abs(x) < 0.05 else E3.orb(x)


def title(a):
    return (f"{EB.short(a.p1_name)} — {T.NAME[a.aspect]} — {EB.short(a.p2_name)} "
            f"(orbe {orb_text(a.orbit)}°)")


def first_paragraph(subject, a, p1, p2, mem):
    aspect = a.aspect
    again = p1 in mem.points and p2 not in mem.points or p2 in mem.points and p1 not in mem.points
    if again:                                   # a point already named: «Saturn also forms a quintile with …»
        known, new = (p1, p2) if p1 in mem.points else (p2, p1)
        fact = T.AGAIN.format(A=big(known), aspect=T.NAME[aspect], b=mid(new))
    else:
        fact = EB.cap(mem.pick(("fact", aspect), T.FACT[aspect]).format(A=big(p1), a=mid(p1), b=mid(p2)))
    known = [p for p in (p1, p2) if p in mem.points]
    if len(known) == 1:                         # the role of a named point isn't repeated
        new = p2 if known[0] == p1 else p1
        roles = T.ROLE_ONE.format(A=big(new), ra=T.ROLE[new])
    elif known:
        roles = ""
    else:
        roles = T.ROLES.format(A=big(p1), B=mid(p2), ra=T.ROLE[p1], rb=T.ROLE[p2])
    parts = [fact]
    signs = frozenset(getattr(subject, p.lower()).sign for p in (p1, p2))
    if aspect == "semi-sextile":
        if M.neighbours(subject, p1, p2) and signs not in mem.signs:
            mem.signs.add(signs)
            n1, n2 = (EB.L.SIGN_NAME[getattr(subject, p.lower()).sign] for p in (p1, p2))
            parts.append(mem.pick("signs", T.NEIGHBOUR_SIGNS).format(n1=n1, n2=n2))
            parts.append(roles)
        else:
            parts += how_parts(aspect, roles, known, M.new_point(p1, p2, known), mem)
    else:
        parts += how_parts(aspect, roles, known, M.new_point(p1, p2, known), mem)
    mem.explained.add(aspect)
    parts.append(T.CORE[M.pair(p1, p2)][M.INDEX[aspect]])
    return EB.de(" ".join(p for p in parts if p))


def how_parts(aspect, roles, known, new, mem):
    """As minor_reading.how_parts."""
    if known and aspect in mem.explained:
        return [roles]
    if new:
        return [T.ROLE_ONE_HOW[aspect].format(A=big(new), ra=T.ROLE[new])]
    return [roles, mem.pick(("how", aspect), T.HOW[aspect])]


def join(x, y):
    """Two needs in one sentence, or two sentences when together they'd be long."""
    if len(x.split()) + len(y.split()) > 20:
        return T.NEED_ALSO.format(x=EB.cap(x), y=y)
    return T.NEED_JOIN.format(x=EB.cap(x), y=y)


def second_paragraph(subject, a, p1, p2, mem):
    """Where it shows in life: the planets' houses, the sign of the Ascendant or MC."""
    aspect = a.aspect
    fresh = [p for p in (p1, p2) if p not in mem.points]
    out = []
    for p in fresh:
        if p in M.ANGLES:
            sign = getattr(subject, p.lower()).sign
            out.append(T.ANGLE_LINE.format(A=big(p), loc=EB.loc(sign), x=T.ANGLE[p][sign]))
    planets = [p for p in fresh if p not in M.ANGLES and M.house(subject, p)]
    if aspect == "quintile":
        for n, p in enumerate(planets):
            h = M.house(subject, p)
            if n == 0:
                line = T.SCENE_FIRST
            else:
                line = T.SCENE_SAME if h == M.house(subject, planets[0]) else T.SCENE_SECOND
            out.insert(n, line.format(A=big(p), nth=EB.nth(h), scene=T.SCENE[p][h]))
    elif len(planets) == 2:
        (x, y), (hx, hy) = planets, (M.house(subject, p) for p in planets)
        if hx == hy:
            out = [T.NEED_SAME.format(A=big(x), b=mid(y), nth=EB.nth(hx)),
                   T.NEED_ALSO.format(x=EB.cap(T.NEED[x][hx]), y=T.NEED[y][hy])] + out
        else:
            out = [T.NEED_HOUSES.format(A=big(x), b=mid(y), n1=EB.nth(hx), n2=EB.nth(hy)),
                   join(T.NEED[x][hx], T.NEED[y][hy])] + out
    elif planets:
        p = planets[0]
        h = M.house(subject, p)
        out.insert(0, T.NEED_ONE.format(A=big(p), nth=EB.nth(h), need=T.NEED[p][h]))
    mem.points |= {p1, p2}
    return EB.de(" ".join(out))


def more_paragraph(a, p1, p2, majors, mem):
    """Only «Full»: major aspects within 4° of one of the two points, each with its own conclusion."""
    parts = []
    if {p1, p2} <= M.SHARED_POINTS and not mem.shared:
        parts.append(T.SHARED)
        mem.shared = True
    found = []
    for m in sorted(majors, key=lambda m: abs(m.orbit)):
        ends = {m.p1_name, m.p2_name}
        if (m.aspect not in M.NATURE or abs(m.orbit) > M.MORE_ORB or not ends & {p1, p2} or ends == {p1, p2}
                or not ends <= set(M.ORDER) or ends <= M.SLOW or ends == M.ANGLES):
            continue
        target = p1 if p1 in ends else p2
        other = (ends - {target}).pop()
        if other in {p1, p2} or other in {o for o, _, _ in found} or frozenset(ends) in mem.facts:
            continue
        mem.facts.add(frozenset(ends))
        found.append((other, target, M.NATURE[m.aspect]))
        mem.used.append(m)
        if len(found) == M.MAX_MORE:
            break
    if found:
        lead = T.MORE_LEAD if len(found) > 1 else T.MORE_LEAD_ONE
        parts.append(mem.pick(("lead", len(found) > 1), lead, once=True))
        for other, target, nature in found:
            parts.append(T.MORE_LINE.format(other=big(other), rel=T.REL[nature], target=mid(target),
                                            text=T.OTHER[other][nature]))
    return EB.de(" ".join(p for p in parts if p))        # the lead is empty once all leads are used


def steps_for(subject, a, p1, p2, mem):
    steps = []
    text = T.STEP[M.pair(p1, p2)][M.INDEX[a.aspect]]
    if text not in mem.steps:
        mem.steps.add(text)
        steps.append((T.STEP_PAIR.format(A=EB.short(p1), b=EB.short(p2)), EB.de(EB.cap(text))))
    for p in (p1, p2):
        h = M.house(subject, p)
        if h:
            text = T.HOUSE_STEP[a.aspect][h]
            if text not in mem.steps:
                mem.steps.add(text)
                steps.append((T.STEP_HOUSE.format(A=EB.short(p), nth=EB.nth(h)), EB.de(EB.cap(text))))
                break
    return steps


def why_lines(subject, a, p1, p2, used=()):
    return EB.W.dedupe([EB.asp(a), E3.position_line(subject, p1.lower()), E3.position_line(subject, p2.lower())]
                       + [EB.asp(m) for m in used] + [EB.rule(T.RULE.format(orb=EB.deg(nc.MINOR_ORB)))])


def item(subject, a, majors, mem):
    p1, p2 = M.pair(a.p1_name, a.p2_name)
    base = {"title": title(a), "aspect": a.aspect, "points": (p1, p2), "orb": abs(a.orbit),
            "key": f"minor-{p1}-{a.aspect}-{p2}"}
    mem.used = []
    if {p1, p2} <= M.SLOW:                      # a generational aspect: no personal text or advice
        text = EB.de(T.SLOW.format(A=big(p1), b=mid(p2)))
        return {**base, "text": text, "paragraphs": [text], "steps": [], "why": why_lines(subject, a, p1, p2)}
    pairs = [(first_paragraph(subject, a, p1, p2, mem), ""), (second_paragraph(subject, a, p1, p2, mem), ""),
             (more_paragraph(a, p1, p2, majors, mem), "full")]
    paragraphs = [p for p, _ in pairs if p]
    modes = [m for p, m in pairs if p]
    steps = steps_for(subject, a, p1, p2, mem)
    flat = " ".join(paragraphs)
    if steps:
        flat += " " + EB.T.STEPS_TITLE + " " + " ".join(f"{k}\u00a0: {v}" for k, v in steps)
    return {**base, "text": flat, "paragraphs": paragraphs, "para_modes": modes, "steps": steps,
            "whole": True, "why": why_lines(subject, a, p1, p2, mem.used)}


def section(subject, majors, found=None):
    """The subsection for «Les aspects les plus exacts»: {title, intro, items}."""
    found = (nc.minor_aspects(subject) if found is None else found)[:M.MAX_ITEMS]
    mem = M.Memory()
    items = [item(subject, a, majors, mem) for a in found]
    intro = T.INTRO if items else T.EMPTY.format(orb=EB.deg(nc.MINOR_ORB))
    return {"title": T.TITLE, "intro": intro, "items": items}
