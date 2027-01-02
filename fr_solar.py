"""Révolution solaire en français (02.01.2027) : la même lecture que solar.solar_reading (et es_solar) — le même moment du
retour, les maisons, les aspects et la roue de la bibliothèque, et le même ordre de raisonnement. Textes : texts_solar_fr,
texts_solar_art_fr, texts_solar_more_fr ; les circonstances natales — fr_links / texts_links_fr. Le résultat a la même
forme que solar.solar_reading, avec "lang": "fr".

Les circonstances supplémentaires se montrent seulement en « Complet » et dans le PDF (TM.EXTRA_MODE). Chaque décision sur
ce qu’il faut dire utilise le même Context et les mêmes clés que solar.py : toutes les lectures nomment donc les mêmes
circonstances.
"""
import re
from datetime import date

import chart_base as cb
import fr_base as EB
import fr_links as EL
import fr_reading as R
import fr_transits as ET
import interpret as it
import solar as so
import texts_base_fr as TB
import texts_library_fr as L
import texts_links_fr as TL
import texts_month_fr as TME
import texts_solar_art_fr as TA
import texts_solar_fr as T
import texts_solar_more_fr as TM
import texts_transits_ties_fr as TT
import why as W
from natal_links import ANGLES, others, pick, pick_link, ruled_houses, strain_of
from transits import NATURE

NAME = ET.NAME
the, cap, fmt_day, fmt_orb, with_steps = ET.the, ET.cap, ET.fmt_day, ET.fmt_orb, ET.with_steps
de = EB.de
MARK = "En pratique\u00a0: "
OF_SR = " de la révolution solaire"
START_HARD = "Pourtant, {point} de la révolution solaire est"      # le premier lien d’un point avec votre thème
START_OPEN = "En même temps, {point} de la révolution solaire est"


NATAL_NAME = {p: f"{n} {'natale' if p in ('Moon', 'Venus') else 'natal'}" for p, n in NAME.items()}


def nth(n):
    return str(n)


def decap(text):
    return text[:1].lower() + text[1:]


def lib(attr):
    """«mars» (el atributo de la biblioteca) → «Mars»."""
    return attr if attr[:1].isupper() else attr.capitalize()


def sr_name(point):
    """«la Luna de la revolución solar», «Marte de la revolución solar»."""
    return the(point) + OF_SR


def practical(text):
    """«En la práctica: Lleva una lista…» → «Lleva una lista…» (un consejo para el bloque «Qué puedes hacer:»)."""
    text = text.strip()
    text = text[len(MARK):] if text.startswith(MARK) else text
    text = cap(text)
    return text if text.endswith((".", "!", "?")) else text + "."


def split_step(text):
    """«Un año de acción… En la práctica: no pospongas…» → (texto, consejo)."""
    body, _, step = text.partition(MARK)
    return body.strip(), practical(step) if step.strip() else ""


def make_item(title, paragraphs, steps, **data):
    """Un punto de la revolución solar: párrafos y un bloque aparte «Qué puedes hacer:»; text — todo junto."""
    paragraphs = [de(x) for x in paragraphs if x]
    return {"title": title, "text": with_steps(" ".join(paragraphs), steps), "paragraphs": paragraphs,
            "steps": steps, "para_modes": [""] * len(paragraphs), **data}


def rich_item(title, main, extras, end, steps, **data):
    """Un punto con sus párrafos principales, las circunstancias adicionales (solo «Completo» y el PDF) y un cierre."""
    extras = [" ".join(x) for x in extras if x]
    item = make_item(title, main + extras + ([end] if end else []), steps, **data)
    item["para_modes"] = [""] * len(main) + [TM.EXTRA_MODE] * len(extras) + ([""] if end else [])
    return item


# --- las circunstancias adicionales: todo del cálculo de la biblioteca, cada una con su conclusión -----------------

WHEN = "cette année"


def solar_links(ctx, point, lights=False, limit=4):
    """Como solar.solar_links: los aspectos del planeta dentro de la revolución solar. Con lights=True, un aspecto al Sol
    o a la Luna dice cómo este planeta ayuda o estorba en el área principal del año y en tu ánimo."""
    out = []
    for other, nature in others(ctx.in_solar, point):
        if len(out) >= limit:
            break
        name, pair = the(point), tuple(sorted((point, other), key=so.NATAL_POINTS.index))
        if lights and other in TM.LIGHT_LINK and point in TM.LIGHT_THEME:
            if ctx.once("light", point, other):
                help_text = (TM.SUN_HELP if other == "Sun" else TM.MOON_HELP)[so.house_num(getattr(ctx.sr, other.lower()))]
                out.append(TM.LIGHT_LINK[other][nature].format(lead=TM.YEAR_LEAD[len(out)], planet=name,
                                                               theme=TM.LIGHT_THEME[point], text=help_text))
            continue
        if pair[1] in ANGLES:
            if point in ANGLES:
                continue
            text = TM.PAIR_ANGLE[pair[0]][pair[1]][nature == "hard"]
        elif pair in TM.PAIR and (point in so.LIGHTS or not set(pair) & so.LIGHTS):
            text = TM.PAIR[pair][nature]
        else:
            continue
        if ctx.once("pair", *pair):
            out.append(TM.PAIR_LINE.format(lead=TM.YEAR_LEAD[len(out)], a=name, rel=EL.rel_with(nature, the(other)),
                                           text=text))
    return out


def retro_line(ctx, point):
    if getattr(ctx.sr, point.lower()).retrograde and point in TM.RETRO and ctx.once("retro", point):
        return [TM.RETRO[point]]
    return []


def year_side(ctx, point, nature):
    """Como solar.year_side: qué más trae este punto de la revolución solar — sus vínculos en la revolución solar, el
    movimiento retrógrado, las casas del año que rige, el papel de regente del año."""
    if not ctx.once("year side", point):
        return []
    attr = point.lower()
    if point == "Medium_Coeli":
        ruler = cb.RULER_MODERN[ctx.sr.medium_coeli.sign]
        h = so.house_num(getattr(ctx.sr, ruler))
        return [TM.MC_RULER.format(planet=the(lib(ruler)), h=nth(h), text=TM.MC_RULER_TEXT[h])]
    if point == "Ascendant":
        return []                                  # el regente del Ascendente de la revolución solar — en «El tono del año»
    out = solar_links(ctx, point, lights=True)
    out += retro_line(ctx, point)
    kind = "hard" if nature == "hard" else "open"
    own = so.house_num(getattr(ctx.sr, attr))
    houses = [h for h, trad in ruled_houses(ctx.sr, attr) if not trad and h not in (1, own)]
    houses = [(h, False) for h in houses[:2] if ctx.once("year house", h)]
    if houses:
        out.append(TM.RULES_YEAR.format(lead=TM.YEAR_LEAD[min(len(out), 4)], planet=the(point),
                                        **EL.rules_text(ctx, houses, kind)))
    if point == ctx.ruler:
        out.append((TM.RULER_NOTE if out else TM.RULER_NOTE_ONLY).format(planet=cap(the(point))))
    if len(out) > 1:
        out.insert(0, pick(TM.YEAR_BRIDGE, ctx.mem).format(planet=the(point)))
    return out


def with_bridge(ctx, natal, links, more):
    """Un puente hacia las circunstancias cuando hay varias; un conjunto largo se divide en dos párrafos."""
    if links and len(links) + len(more) > 1:
        links = [pick(TM.NATAL_BRIDGE, ctx.mem).format(natal=TT.NATAL[natal])] + links
    return [links, more] if len(links) > 2 and more else [links + more]


def natal_side(ctx, point, natal, nature):
    """Como solar.natal_side: qué más se activa en tu carta — los vínculos natales del punto, las casas que rige, otros
    puntos de la revolución solar a él."""
    hits = {a.p2_name: NATURE[a.aspect] for a in ctx.to_natal if a.p1_name == point}
    links = EL.natal_circumstances(ctx, natal, nature, point in so.SHARP, point, cap(sr_name(point)), hits, WHEN)
    strain, more = strain_of(nature, point in so.SHARP), []
    for a in ctx.to_natal:
        q, q_nature = a.p1_name, NATURE[a.aspect]
        if a.p2_name != natal or q == point or ("multi", natal, point, q) in ctx.said or not ctx.once("multi", natal, q):
            continue
        ctx.said.add(("multi", natal, q, point))
        q_kind = strain_of(q_nature, q in so.SHARP)
        text = pick((TM.SUPPORT if q_kind == "open" else TM.CAUTION)[q], ctx.mem)
        more.append(pick_link(TL.MULTI[strain, q_kind], TL.MULTI_MORE, ctx.mem).format(
            q=f"{TM.MULTI_LEAD[min(len(more), 2)]}{sr_name(q)}",
            rel=EL.rel_with(q_nature, TT.NATAL[natal]), text=text, Text=cap(text)))
    return with_bridge(ctx, natal, links, more)


def neighbours(ctx, light):
    """Como solar.neighbours: los planetas en la misma casa de la revolución solar que el Sol o la Luna; cada uno una
    vez por lectura."""
    h, out = so.house_num(getattr(ctx.sr, light.lower())), []
    close = {o for o, nature in others(ctx.in_solar, light) if nature == "conj"}
    for planet in so.NATAL_POINTS[:10]:
        if planet != light and planet not in close and so.house_num(getattr(ctx.sr, planet.lower())) == h \
                and ctx.once("share", planet):
            template = TM.SHARE_MORE if out else TM.SHARE
            out.append(template.format(light=the(light), h=nth(h), planet=cap(the(planet)) if out else the(planet),
                                       text=TM.SHARE_TEXT[planet][h]))
    return out


# --- el tono del año -------------------------------------------------------------------------------------------------

def ruler_body(h):
    body, step = split_step(T.YEAR_RULER_HOUSE[h])
    body = body.split("\u00a0: ", 1)[1]               # «El regente del año en la casa 2 de la revolución solar: …»
    return (TA.RULER_FIRST_HOUSE + body if h == 1 else body), step


def year_ruler(sr):
    """El regente del año: el planeta que rige el signo del Ascendente de la revolución solar; su signo y su casa —
    de la revolución solar de la biblioteca. Devuelve (planeta, casa, párrafo, consejo)."""
    sign = sr.ascendant.sign
    modern, trad = cb.RULER_MODERN[sign], cb.RULER_TRADITIONAL[sign]
    p = getattr(sr, modern)
    h = so.house_num(p)
    body, step = ruler_body(h)
    text = TA.RULER.format(planet=the(lib(modern)), sign=TA.SIGN_INST[sign], loc=L.SIGN_LOC[p.sign], h=nth(h),
                           text=body)
    if trad != modern:
        q = getattr(sr, trad)
        qh = so.house_num(q)
        template = TM.TRAD_SAME if qh == h else TM.TRAD
        text += " " + template.format(planet=the(lib(trad)), loc=L.SIGN_LOC[q.sign], h=nth(qh),
                                      text=TM.TRAD_SAME_TEXT[h] if qh == h else ruler_body(qh)[0])
    return modern, h, text, step


def ruler_links(ctx, point):
    """Con qué puntos de tu carta se vincula el regente del año — una frase con una conclusión general."""
    found = [(NATURE[a.aspect], a.p2_name) for a in ctx.to_natal if a.p1_name == point]
    if not found:
        return ""
    groups = []
    for nature in ("soft", "conj", "hard"):
        names = [f"votre {NAME[n]}" for k, n in found if k == nature]
        if names:                          # « tout près de votre Mars et de votre Vénus » : la préposition se répète
            groups.append(f"{TM.PAIR_REL[nature]} {(' et de ' if nature == 'conj' else ' et ').join(names)}")
    natures = {k for k, _ in found}
    text = TM.TONE_LINKS_TEXT[natures.pop() if len(natures) == 1 else "mixed"]
    return TM.TONE_LINKS.format(planet=cap(the(point)), links=" et, en même temps, ".join(groups), text=text)


def tone_section(subject, sr, ctx):
    """«El tono del año» como un solo punto: el signo del Ascendente de la revolución solar, su casa natal, el regente
    del año y sus vínculos."""
    asc = sr.ascendant
    natal_house = cb.house_of_longitude(subject, asc.abs_pos)
    ruler, ruler_house, ruler_text, ruler_step = year_ruler(sr)
    if ruler_house == natal_house:          # ambos signos señalan la misma casa — un consejo, con explicación
        steps = [(TA.STEP_TONE_BOTH.format(h=nth(natal_house)), TA.TONE_BOTH.format(step=decap(ruler_step)))]
    else:
        steps = [(TA.STEP_RULER.format(h=nth(ruler_house)), ruler_step),
                 (TA.STEP_TONE_HOUSE.format(h=nth(natal_house)), TA.TONE_HOUSE_STEP[natal_house])]
    point = lib(ruler)
    extra = solar_links(ctx, point, lights=True) if point not in so.LIGHTS else []
    extra += retro_line(ctx, point)
    links = ruler_links(ctx, point)
    item = rich_item(
        TA.TONE_TITLE.format(loc=L.SIGN_LOC[asc.sign], h=nth(natal_house)),
        [T.ASC_SIGN[asc.sign] + " " + TA.TONE_HOUSE.format(h=nth(natal_house), text=T.ASC_NATAL_HOUSE[natal_house]),
         ruler_text + (" " + links if links else "")], [extra], TM.TONE_END[ruler_house], steps,
        sign=asc.sign, house=natal_house, planet=ruler, ruler_house=ruler_house)
    return {"title": T.YEAR_TONE_TITLE, "intro": T.YEAR_TONE_INTRO, "items": [item]}


# --- el Sol, la Luna, los ángulos -------------------------------------------------------------------------------------

def sun_section(subject, sr, ctx):
    house = so.house_num(sr.sun)
    natal = it._house_number(subject.sun)
    template = TM.SUN_BASE_SAME if natal == house else TM.SUN_BASE
    link = template.format(natal=nth(natal), h=nth(house), habit=TM.SUN_HABIT[natal], Use=cap(TM.SUN_USE[house]))
    item = rich_item(TA.SUN_TITLE.format(h=nth(house)), [T.SUN_HOUSE[house] + " " + link],
                     [neighbours(ctx, "Sun"), solar_links(ctx, "Sun", limit=5)], "",
                     [(TA.STEP_SUN.format(h=nth(house)), practical(T.SUN_STEP[house]))],
                     house=house, natal_house=natal)
    return {"title": T.SUN_TITLE, "intro": T.SUN_INTRO, "items": [item]}


def phase_item(sr):
    angle = (sr.moon.abs_pos - sr.sun.abs_pos) % 360
    index = int(angle // 45)
    name, text = T.SR_PHASE[index]
    body, step = split_step(text)
    return make_item(T.SR_PHASE_TITLE.format(name=name), [f"{T.SR_PHASE_LINE.format(angle=f'{angle:.0f}')} {body}"],
                     [(TA.STEP_PHASE, step)], phase=index)


def moon_section(subject, sr, ctx):
    moon, house = sr.moon, so.house_num(sr.moon)
    loc = L.SIGN_LOC[moon.sign]
    return {"title": T.MOON_TITLE, "intro": T.MOON_INTRO,
            "items": [make_item(f"La Lune de la révolution solaire {loc}", [T.MOON_SIGN[moon.sign]],
                                [(TA.STEP_MOON_SIGN.format(loc=loc), TA.MOON_SIGN_STEP[moon.sign])], sign=moon.sign),
                      rich_item(f"La Lune de la révolution solaire en maison {nth(house)}", [T.MOON_HOUSE[house]],
                                [neighbours(ctx, "Moon"), solar_links(ctx, "Moon", limit=5)], "",
                                [(TA.STEP_MOON_HOUSE.format(h=nth(house)), practical(T.MOON_STEP[house]))],
                                house=house),
                      phase_item(sr)]}


def angles_section(subject, sr, ctx):
    found = [(planet, so.house_num(getattr(sr, planet.lower()))) for planet in so.ANGULAR_PLANETS]
    found = [(p, h) for p, h in found if h in so.ANGULAR_HOUSES]
    found.sort(key=lambda ph: (so.ANGULAR_HOUSES.index(ph[1]), so.ANGULAR_PLANETS.index(ph[0])))
    items = []
    for p, h in found:
        sign = getattr(sr, p.lower()).sign
        loc = L.SIGN_LOC[sign]
        style = TA.ANGULAR_STYLE[p].format(Loc=cap(loc), style=TB.SIGN_STYLE[sign])
        extra = solar_links(ctx, p) + retro_line(ctx, p)
        items.append(rich_item(TA.ANGULAR_TITLE.format(planet=NAME[p], h=nth(h), loc=loc),
                               [T.ANGULAR[p][h] + " " + style], [extra], TM.ANGULAR_END[p][h],
                               [(TA.STEP_ANGULAR.format(planet=NAME[p], h=nth(h)), practical(T.ANGULAR_STEP[p]))],
                               planet=p, house=h, sign=sign))
    if not items:
        items = [{"title": "", "text": T.ANGLES_NONE}]
    return {"title": T.ANGLES_TITLE, "intro": T.ANGLES_INTRO, "items": items}


# --- aspectos de la revolución solar a la carta natal ----------------------------------------------------------------

def stems(text):
    return {w[:6] for w in re.findall(r"[a-zàâçéèêëîïôûùœ]+", text.lower()) if len(w) > 4}


def facet_of(point, natal, effect, mem):
    """El lado de tu punto: el que encaja con el punto de la revolución solar; no uno cuyas palabras se repitan en la
    conclusión."""
    own = TM.FACET.get((natal, point)) or TT.FACET[natal][TM.FACET_LIKE.get(point, point)]
    options = [own] + [x for x in TT.FACET[natal].values() if x != own]
    return pick([x for x in options if not stems(x) & stems(effect)] or options, mem)


def aspect_story(ctx, point, natal, nature):
    """El párrafo principal de un aspecto — una cadena de causas: qué trae el punto de la revolución solar a su casa →
    con cuál de tus puntos se vincula y qué representa ese punto → «Por eso, cuando…, …» → en qué situaciones de la
    vida se nota."""
    sr = ctx.sr
    p = getattr(sr, point.lower())
    again = not ctx.once("source", point)
    sr_house = None if point in ANGLES else so.house_num(p)
    effect = TA.EFFECT[natal][nature]
    parts = []
    if again:
        start = TM.SOURCE_AGAIN_ANGLE.get(point) or TM.SOURCE_AGAIN.format(planet=cap(the(point)), h=nth(sr_house))
    else:
        if point in ANGLES:
            parts.append(TA.SOURCE_ANGLE[point].format(loc=L.SIGN_LOC[p.sign], style=TB.SIGN_STYLE[p.sign]))
        else:
            parts.append(TM.SOURCE.format(planet=the(point), h=nth(sr_house), text=TM.SOURCE_TEXT[point][sr_house]))
        start = (START_HARD if nature == "hard" else START_OPEN).format(point=the(point))
    parts.append(ET.link_facet(f"{start} {TM.PAIR_REL[nature]} {TT.NATAL[natal]}", natal,
                               facet_of(point, natal, effect, ctx.mem), point))
    cause = pick([TA.CAUSE[point][nature], TM.CAUSE_MORE[point][nature]], ctx.mem)
    parts.append(TA.RESULT.format(cause=cause, effect=effect))
    parts.append(ET.scene_sentence(ctx.subject, natal, nature, sr_house, ctx.mem))
    return de(" ".join(x for x in parts if x))


def aspect_end(ctx, point, natal, nature):
    """Un cierre en palabras sencillas: primero según el planeta de la revolución solar y su casa, después según tu
    punto."""
    hard = nature == "hard"
    if point not in ANGLES:
        text = TM.PRACTICE[point][so.house_num(getattr(ctx.sr, point.lower()))][hard]
        if ctx.once("practice", text):
            return text
    for text in sorted(TM.PRACTICE_NATAL[natal]["hard" if hard else "open"], key=lambda x: ctx.mem[x]):
        if ctx.mem[text] < 2:
            ctx.mem[text] += 1
            return text
    return ""


def aspect_step(point, natal, nature, used):
    """El consejo de un aspecto sin repeticiones en la sección: el propio → el de reserva del mismo punto → dos de tu
    punto natal."""
    kind = "hard" if nature == "hard" else "open"
    own = TA.MAIN_STEP.get(point, {}).get(nature)
    options = [own + "." if own else practical(T.SR_STEP[point][nature]), TA.SPARE_STEP[point][nature] + ".",
               TA.NATAL_STEP[natal][kind] + ".", TA.NATAL_SPARE[natal][kind] + "."]
    step = next((x for x in options if x not in used), options[-1])
    used.add(step)
    return step


def natal_section(subject, sr, ctx):
    used, items = set(), []
    for a in ctx.to_natal:
        point, natal, nature = a.p1_name, a.p2_name, NATURE[a.aspect]
        steps = [(TA.STEP_MAIN, aspect_step(point, natal, nature, used))]
        position = f"Orbe {fmt_orb(a.orbit)}°."
        main = aspect_story(ctx, point, natal, nature)
        extras = [de(" ".join(x))
                  for x in [year_side(ctx, point, nature), *natal_side(ctx, point, natal, nature)] if x]
        end = aspect_end(ctx, point, natal, nature)
        parts = [main] + extras + ([end] if end else [])
        modes = [""] + [TM.EXTRA_MODE] * len(extras) + ([""] if end else [])
        meaning = " ".join(parts)
        items.append({"title": f"{NAME[point]}{OF_SR} → {NATAL_NAME[natal]}\u00a0: {TME.ASPECT[a.aspect]}",
                      "text": with_steps(position + " " + meaning, steps), "position": position, "meaning": meaning,
                      "meaning_parts": parts, "part_modes": modes, "steps": steps, "point": point,
                      "natal": natal, "aspect": a.aspect, "orb": a.orbit})
    if not items:
        items = [{"title": "", "text": T.NATAL_NONE}]
    return {"title": T.NATAL_TITLE, "intro": T.NATAL_INTRO, "items": items}


def solar_sections(subject, sr):
    """Las secciones en el orden en que se muestran. Se arman en otro orden, como en ucraniano: un hecho compartido va
    a la sección donde más se necesita — el Sol y la Luna, después los aspectos a la carta, los ángulos y «El tono del
    año»."""
    ctx = so.Context(subject, sr)
    sun, moon = sun_section(subject, sr, ctx), moon_section(subject, sr, ctx)
    natal = natal_section(subject, sr, ctx)
    angles = angles_section(subject, sr, ctx)
    return [tone_section(subject, sr, ctx), sun, moon, angles, natal]


# --- «Pourquoi ?» ------------------------------------------------------------------------------------------------------

WHY_TONE_RULE = ("l’Ascendant de la révolution solaire donne le ton de l’année\u00a0; le maître de son signe est le maître de "
                 "l’année\u00a0; la maison de votre thème se détermine par les cuspides de votre thème natal")
WHY_PHASE_RULE = "la phase est l’angle du Soleil à la Lune de la révolution solaire, 8 phases de 45°"
WHY_ANGLE_RULE = "une planète à un angle de l’année est en maison 1, 4, 7 ou 10 de la révolution solaire"
WHY_ASPECT_RULE = "aspects des planètes et des angles de la révolution solaire à votre thème, avec un orbe de 3° au plus"


def label(attr):
    return f"{EB.short(lib(attr))}{OF_SR}"


def pos_in(s, attr, name, house=None, natal=None, solar_house=False):
    """«Saturno de la revolución solar: 18°29′ Acuario, casa 4 de tu carta, retrógrado»."""
    p = getattr(s, attr.lower(), None)
    if p is None:
        return ""
    parts = [f"{R.deg(p.position)} {L.SIGN_NAME[p.sign]}"]
    angle = attr.lower() in W.ANGLE_ATTRS
    if natal is not None:
        h = cb.house_of_longitude(natal, p.abs_pos)
        if h:
            parts.append(f"maison {nth(h)} de votre thème")
    elif not angle:
        h = house if house is not None else W.house_no(p)
        if h:
            parts.append(f"maison {nth(h)}" + (OF_SR if solar_house else ""))
    if getattr(p, "retrograde", False) and not angle:
        parts.append("rétrograde")
    return f"{name}\u00a0: " + ", ".join(parts)


def in_chart(subject, point):
    line, name = EB.pos(subject, point.lower()), EB.short(point)
    return line.replace(f"{name}\u00a0:", f"{name} dans votre thème\u00a0:", 1) if line else ""


def cusps(s, h, of=""):
    return [EB.cusp(s, h) + of, EB.cusp(s, h % 12 + 1) + of]


def add_why(subject, sr, sections, moment):
    tone, sun, moon, angles, natal = sections
    for item in tone["items"]:
        if item.get("planet"):
            lines = [moment, pos_in(sr, "ascendant", "Ascendant" + OF_SR, natal=subject),
                     *cusps(subject, item["house"]), EB.ruler_line(sr.ascendant.sign, item["planet"]),
                     pos_in(sr, item["planet"], label(item["planet"]), solar_house=True)]
            item["why"] = W.dedupe(lines + [EB.rule(WHY_TONE_RULE)])
    for item in sun["items"]:
        if item.get("house"):
            item["why"] = W.dedupe([pos_in(sr, "sun", "Soleil" + OF_SR, house=item["house"], solar_house=True),
                                    in_chart(subject, "sun")])
    for item in moon["items"]:
        if "phase" in item:
            angle = (sr.moon.abs_pos - sr.sun.abs_pos) % 360
            item["why"] = [pos_in(sr, "sun", "Soleil" + OF_SR, solar_house=True),
                           pos_in(sr, "moon", "Lune" + OF_SR, solar_house=True),
                           f"Angle du Soleil à la Lune\u00a0: {R.deg(angle)}", EB.rule(WHY_PHASE_RULE)]
        elif item.get("title"):
            item["why"] = [pos_in(sr, "moon", "Lune" + OF_SR, house=so.house_num(sr.moon), solar_house=True)]
    for item in angles["items"]:
        if item.get("planet"):
            item["why"] = W.dedupe([pos_in(sr, item["planet"], label(item["planet"]), house=item["house"],
                                           solar_house=True),
                                    *cusps(sr, item["house"], " (révolution solaire)"), EB.rule(WHY_ANGLE_RULE)])
    for item in natal["items"]:
        if item.get("aspect"):
            point, other = item["point"], item["natal"]
            house = None if point in ANGLES else so.house_num(getattr(sr, point.lower()))
            item["why"] = W.dedupe([
                pos_in(sr, point, label(point), house=house, solar_house=True),
                in_chart(subject, other),
                f"{label(point)} — {TME.ASPECT[item['aspect']]} — {EB.short(other)} de votre thème, "
                f"orbe {EB.orb_text(item['orb'])}",
                EB.rule(WHY_ASPECT_RULE)])
    return sections


# --- la lectura ------------------------------------------------------------------------------------------------------

GLANCE = ("Ascendant de la révolution solaire", "Soleil de la révolution solaire", "Lune de la révolution solaire",
          "Aspects à votre thème")
TILE_TABS = dict(zip(GLANCE, (T.YEAR_TONE_TITLE, T.SUN_TITLE, T.MOON_TITLE, T.NATAL_TITLE)))
WHEEL_NOTE = "La roue de la révolution solaire\u00a0: les planètes au moment du retour du Soleil\u00a0; les maisons sont calculées pour {place}."
PERIOD = "Elle va {period}."


def glance(reading):
    """Un resumen breve arriba del paso: (etiqueta, valor) — solo lo que ya se calculó."""
    sr = reading["subject"]
    natal = [i for i in reading["sections"][4]["items"] if i.get("aspect")]
    return [(GLANCE[0], L.SIGN_NAME[sr.ascendant.sign]), (GLANCE[1], f"maison {nth(so.house_num(sr.sun))}"),
            (GLANCE[2], L.SIGN_NAME[sr.moon.sign]), (GLANCE[3], str(len(natal)))]


def solar_reading(subject, day=None, city=None, lang="EN", theme="site", with_wheel=True):
    day = day or date.today()
    sr, following = so.returns_for(subject, day, city)
    start, end = so.local_moment(sr), so.local_moment(following)
    place_name = so.place_of(subject, city)[0]
    moment = (f"Le Soleil revient à sa place dans votre thème le {fmt_day(start.date())} à {start:%H:%M}, heure locale "
              f"(ville\u00a0: {place_name}).")
    return {
        "title": f"Révolution solaire {start.year}–{end.year}",
        "period_text": f"du {fmt_day(start.date())} au {fmt_day(end.date())}",
        "moment_text": moment, "place": place_name, "summary": T.SOLAR_SUMMARY, "place_note": T.SOLAR_PLACE,
        "start": start, "end": end, "subject": sr, "lang": "fr",
        "sections": add_why(subject, sr, solar_sections(subject, sr), moment),
        "svg": so.solar_wheel(sr, lang, theme) if with_wheel else None,
    }
