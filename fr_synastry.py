"""«Compatibilité» — «Сумісність» французькою (етап 5 французької версії, частина 2, 02.01.2027).

Дзеркало en_synastry (а через нього — synastry.synastry_reading): усе астрономічне — з synastry.py, а той бере його
в бібліотеки: аспекти між картами (synastry_aspects — той самий відбір, порядок і межа), доми одне одного
(stable_overlays), бал Чіро Дішеполо (score), композит (composite, sun_moon_aspect) і обидва кола. Тут — лише
французькі тексти (texts_synastry_fr.py) і «Pourquoi ?» французькою. Результат тієї самої будови, що й українське
тлумачення, тож застосунок, PDF і synastry_view (view["lang"] = "fr") працюють з ним так само.

Друга людина: ім'я карти (person=…) або «cette personne»; присвійне — «d’Emma» / «de cette personne»; займенників
роду немає («à ses côtés», «lui»). Пара — «vous deux», «ensemble» (див. texts_synastry_fr).
"""
import re

import fr_base as EB
import fr_reading as R
from es_reading import HOUSE_NUM
import interpret as it
import notime
import synastry as S
import texts_base_fr as TB
import texts_library_fr as L
import texts_synastry_fr as T
from transits import NATURE

ELEMENT_ORDER = ["вогонь", "земля", "повітря", "вода"]


class Who:
    """Як тексти називають іншу людину: «Emma» / «d’Emma» або «cette personne» / «de cette personne»."""

    def __init__(self, person):
        self.name = (person or "").strip()

    @property
    def other(self):
        return self.name or "cette personne"

    def fill(self, text, **kw):
        return text.format(other=self.other, Other=EB.cap(self.other), de_other=elide("de", self.other), **kw)


def elide(word, name):
    """«de Camille», «d’Emma», «d’Yves», «de Yann», «de Hugo»; «que Camille», «qu’Emma»."""
    return word[:-1] + "’" + name if re.match("[AEIOUÀÂÉÈÊËÎÏÔÖÙÛÜŒaeiouéèê]|[Yy][^aeiouyéè]", name) else word + " " + name


def nm(point):
    """«le Soleil», «Vénus», «l’Ascendant» — посеред речення."""
    return EB.nm(point)


def short(point):
    return EB.short(point)


def nm_of(point):
    """«le Saturne», «la Vénus» — перед «de Hugo» / «de votre thème» планета стоїть з артиклем."""
    return {"Sun": "le Soleil", "Moon": "la Lune", "Venus": "la Vénus", "Ascendant": "l’Ascendant",
            "Uranus": "l’Uranus"}.get(point) or "le " + short(point)


def and_list(items):
    return EB.and_list(items)


def sign_loc(sign):
    return L.SIGN_LOC[sign]


def place(s, point):
    """«le Soleil en Gémeaux» — знак з даних бібліотеки."""
    return f"{nm(point)} {sign_loc(getattr(s, point.lower()).sign)}"


def position(s, point, who, house=True):
    """«Soleil (vous) : 20°53′ Cancer, maison 11» — для «Pourquoi ?»."""
    p = getattr(s, point.lower())
    h = None
    if house and point != "Ascendant" and not notime.of(s):
        h = HOUSE_NUM.get(getattr(p, "house", None))
    return R.POSITION.format(planet=f"{short(point)} ({who})", deg=R.deg(p.position), sign=L.SIGN_NAME[p.sign],
                             house=f", maison {h}" if h else "",
                             retro=", rétrograde" if getattr(p, "retrograde", False) else "")


def aspect_word(aspect):
    return TB.ASPECT_NAME.get(aspect, aspect)


def orb(x):
    return f"{x:.1f}".replace(".", ",")


# --- vue d’ensemble ---------------------------------------------------------------------------------------

def rule_detail(details):
    """« (conjonction, 1,9°)» з пояснення бібліотеки, щоб два правила того самого виду відрізнялися."""
    m = re.search(r"(conjunction|opposition|trine|square|sextile)", details or "")
    o = re.search(r"orbit: ([\d.]+)", details or "")
    if not m:
        return ""
    return f" ({aspect_word(m.group(1))}" + (f", {orb(float(o.group(1)))}°" if o else "") + ")"


def score_item(a, b):
    r = S.score(a, b)
    values = sorted({S.score(x, y).score_value for x in S.variants(a) for y in S.variants(b)}) \
        if notime.of(a) or notime.of(b) else [r.score_value]
    rules = [T.SCORE_RULE[x.rule].format(points=x.points) for x in r.score_breakdown if x.rule in T.SCORE_RULE]
    text = T.SCORE_TEXT.format(level=T.SCORE_LEVEL.get(r.score_description, r.score_description))
    # після «;» наступне правило — з малої літери: «…(+4) ; le Soleil d’une personne…» (Vénus — назва, лишається)
    rules = rules[:1] + [r[:1].lower() + r[1:] if r.startswith(("Le ", "La ", "Les ")) else r for r in rules[1:]]
    text += " " + ("\u00a0; ".join(rules) + "." if rules else T.SCORE_NONE)
    short_rules = [(T.SCORE_RULE[x.rule].format(points=x.points).rsplit(" (+", 1)[0] + rule_detail(x.details),
                    x.points) for x in r.score_breakdown if x.rule in T.SCORE_RULE]
    if len(values) > 1:
        text += " " + T.SCORE_RANGE.format(low=values[0], high=values[-1])
    title = T.SCORE_TITLE.format(score=r.score_value if len(values) == 1 else f"{values[0]}–{values[-1]}")
    return {"title": title, "text": text, "score": r.score_value, "rules": short_rules,
            "why": [f"{t}\u00a0: +{p}" for t, p in short_rules] + [EB.rule(T.WHY_SCORE)]}


def elements_line(e):
    return ", ".join(f"{T.ELEMENT_WORD[k]} {n}" for k, n in e.items())


def elements_item(a, b, who):
    ea, eb = it.balance(a)["elements"], it.balance(b)["elements"]
    parts = [who.fill(T.ELEMENTS_LINE, a=elements_line(ea), b=elements_line(eb))]
    for el in ea:
        if ea[el] >= 4 and eb[el] >= 4:
            parts.append(T.ELEMENT_SHARE[el])
        elif abs(ea[el] - eb[el]) >= 3:
            mine = ea[el] > eb[el]
            more = T.YOU_HAVE if mine else who.fill(T.OTHER_HAS)
            less = who.fill(T.OTHER_LESS) if mine else T.YOU_LESS
            parts.append(T.ELEMENT_GIVE[el].format(More=more, less=less).replace("que " + less, elide("que", less)))
    if len(parts) == 1:
        parts.append(T.ELEMENTS_EVEN)

    def why_line(s):
        planets = it.balance(s)["planets"]
        return "\u00a0; ".join(f"{T.ELEMENT_WORD[el]} {len(ps)}" + (f"\u00a0: {', '.join(short(EB.lib(p)) for p in ps)}"
                                                               if ps else "") for el, ps in planets.items())
    return {"title": T.ELEMENTS_TITLE, "text": " ".join(parts), "mine": ea, "theirs": eb,
            "why": [T.WHY_ELEMENTS_YOU.format(line=why_line(a)), who.fill(T.WHY_ELEMENTS_OTHER, line=why_line(b))]}


# --- liens entre planètes ----------------------------------------------------------------------------------

def aspect_item(a, b, x, other_name, who):
    nature = NATURE[x.aspect]
    outer = next((p for p in (x.p1_name, x.p2_name) if p in S.OUTER), None)
    text = T.OUTER_TEXT[outer][nature] if outer else T.SYN_PAIRS[S.pair_key(x.p1_name, x.p2_name)][nature]
    whose = who.fill(T.ASPECT_WHO, a=place(a, x.p1_name), b=place(b, x.p2_name))
    return {"title": T.ASPECT_TITLE.format(a=short(x.p1_name), b=short(x.p2_name), other=other_name,
                                           aspect=aspect_word(x.aspect)),
            "text": f"{T.ORB.format(orb=orb(x.orbit))} {EB.cap(whose)} {text}",
            "mine": x.p1_name, "theirs": x.p2_name, "aspect": x.aspect, "orb": x.orbit, "nature": nature,
            "why": [position(a, x.p1_name, T.WHY_YOU), position(b, x.p2_name, other_name),
                    f"{short(x.p1_name)} ({T.WHY_YOU}) — {aspect_word(x.aspect)} — {short(x.p2_name)} "
                    f"({other_name}), orbe {EB.orb_text(x.orbit)}", EB.rule(T.WHY_RULE_ASPECT)]}


def aspects_section(a, b, other_name, who):
    items = [aspect_item(a, b, x, other_name, who) for x in S.synastry_aspects(a, b)[:S.MAX_ASPECTS]]
    return {"title": T.ASPECTS_TITLE, "intro": T.ASPECTS_INTRO,
            "items": items or [{"title": "", "text": T.ASPECTS_NONE}], "show_first": S.SHOW_FIRST}


# --- les maisons ----------------------------------------------------------------------------------

def cusp_text(s, h):
    c = getattr(s, R.HOUSE_ATTR[h - 1])
    return f"{R.deg(c.position)} {L.SIGN_NAME[c.sign]}"


def gifts(planets):
    """«Le Soleil apporte ici … Vénus y ajoute …» — кожна планета своїм реченням, дієслова чергуються."""
    out = []
    for n, p in enumerate(planets):
        pattern = T.OVERLAY_ADDS_FIRST if n == 0 else T.OVERLAY_ADDS_NEXT[(n - 1) % len(T.OVERLAY_ADDS_NEXT)]
        out.append(pattern.format(Planet=EB.cap(nm(p)), gift=T.GIFT[p.lower()]))
    return " ".join(out)


def overlay_items(owner, guest, yours, who, other_name):
    """yours=False: планети іншої людини у ваших домах; True: ваші планети в її домах."""
    if notime.of(owner):
        return [{"title": "", "text": who.fill(T.HOUSES_NONE_NOTIME[yours])}]
    items = []
    for h, planets in S.stable_overlays(owner, guest).items():
        names = [short(p) for p in planets]
        verb = T.VERB[len(names) > 1]
        line = who.fill(T.OVERLAY_LINE_YOURS if yours else T.OVERLAY_LINE,
                        Planets=EB.cap(and_list([nm_of(p) for p in planets])), verb=verb, nth=h)
        about = who.fill((T.OVERLAY_YOURS if yours else T.OVERLAY_THEIRS)[h])
        nxt = h % 12 + 1
        guest_who, owner_label = (T.WHY_YOU, other_name) if yours else (other_name, T.WHY_YOU)
        why = [position(guest, p, guest_who, house=False) for p in planets]
        why.append(T.WHY_CUSP.format(h=h, owner=owner_label, cusp=cusp_text(owner, h)))
        why.append(T.WHY_CUSP.format(h=nxt, owner=owner_label, cusp=cusp_text(owner, nxt)))
        why.append(EB.rule(T.WHY_RULE_HOUSE))
        items.append({"title": f"Maison {h}\u00a0: {', '.join(names)}", "text": f"{line} {about} {gifts(planets)}",
                      "house": h, "planets": planets, "why": why})
    return items or [{"title": "", "text": T.HOUSES_NONE}]


# --- le thème composite ---------------------------------------------------------------------------------------

def composite_section(c, a, b, other_name):
    sun, moon, asc = c.sun, c.moon, c.ascendant
    h_sun, h_moon = S.comp_house(sun), S.comp_house(moon)
    items = [
        {"title": T.COMP_SUN_TITLE.format(sign_loc=sign_loc(sun.sign), nth=h_sun),
         "text": f"{T.COMP_SUN[sun.sign]} {T.COMP_HOUSE_LINE.format(nth=h_sun)} {T.COMP_HOUSE[h_sun]}",
         "point": "Sun", "sign": sun.sign, "house": h_sun},
        {"title": T.COMP_MOON_TITLE.format(sign_loc=sign_loc(moon.sign), nth=h_moon),
         "text": f"{T.COMP_MOON[moon.sign]} {T.COMP_MOON_HOUSE.format(scene=T.COUPLE_SCENE[h_moon])}",
         "point": "Moon", "sign": moon.sign, "house": h_moon},
        {"title": T.COMP_ASC_TITLE.format(sign_loc=sign_loc(asc.sign)), "text": T.COMP_ASC[asc.sign],
         "point": "Ascendant", "sign": asc.sign},
    ]
    found = S.sun_moon_aspect(c)
    if found:
        aspect, o = found
        items.append({"title": T.COMP_SUN_MOON_TITLE.format(aspect=aspect_word(aspect)),
                      "text": f"{T.ORB.format(orb=orb(o))} {T.COMP_SUN_MOON[NATURE[aspect]]}", "aspect": aspect,
                      "orb": o})
    for planet in S.COMP_PLANETS:
        p = getattr(c, planet.lower())
        h = S.comp_house(p)
        items.append({"title": T.COMP_PLANET_TITLE.format(planet=short(planet), sign_loc=sign_loc(p.sign), nth=h),
                      "text": T.COMP_PLANET_LINE[planet].format(style=T.COUPLE_STYLE[p.sign],
                                                                scene=T.COUPLE_SCENE[h]),
                      "point": planet, "sign": p.sign, "house": h})
    by_house = {}
    for attr in it.TEN:
        by_house.setdefault(S.comp_house(getattr(c, attr)), []).append(attr)
    full = [(h, ps) for h, ps in by_house.items() if len(ps) >= 3]
    if full:
        h, ps = max(full, key=lambda x: (len(x[1]), -x[0]))
        names = [nm(it.lib_name(x)) for x in ps]
        items.append({"title": T.COMP_FULL_TITLE.format(nth=h),
                      "text": f"{T.COMP_FULL_LINE.format(nth=h, planets=and_list(names))} {T.COMP_HOUSE[h]}",
                      "house": h, "planets": ps})
    import why as W
    for item in items:                            # «Pourquoi ?»: le point du duo et les deux points d’origine
        points = [item["point"]] if item.get("point") else ["Sun", "Moon"] if item.get("aspect") else \
            [W.lib(x) for x in item.get("planets", [])]
        lines = []
        for p in points:
            lines += [position(c, p, T.WHY_COMPOSITE), position(a, p, T.WHY_YOU, house=False),
                      position(b, p, other_name, house=False)]
        item["why"] = W.dedupe(lines + [EB.rule(T.WHY_RULE_COMP)])
    return {"title": T.COMPOSITE_TITLE, "intro": T.COMPOSITE_INTRO, "items": items}


# --- toute la lecture ------------------------------------------------------------------------------------------

def link_houses(sections):
    """Немає тісних аспектів — текст називає два кроки домів і веде на них (як synastry.link_houses)."""
    theirs, yours = sections[2]["title"], sections[3]["title"]
    for item in sections[1]["items"]:
        if item["text"] == T.ASPECTS_NONE:
            item["text"] = T.ASPECTS_NONE_HOUSES.format(theirs=theirs, yours=yours)
            item["links"] = [{"text": f"«\u00a0{t}\u00a0»", "step": t, "key": None} for t in (theirs, yours)]


def glance(reading):
    aspects = [i for i in reading["sections"][1]["items"] if i.get("aspect")]
    soft = sum(i["nature"] == "soft" for i in aspects)
    hard = sum(i["nature"] == "hard" for i in aspects)
    return list(zip(T.GLANCE, (str(reading["score"]), str(len(aspects)), f"{soft} / {hard}",
                               str(sum(i["nature"] == "conj" for i in aspects)))))


def synastry_reading(a, b, other_name, person=None, lang="FR", theme="site", with_wheel=True):
    """a — ваша карта, b — карта іншої людини; other_name — назва карти (заголовки), person — ім'я для текстів
    (None чи порожнє — «cette personne»). lang — мова підписів на колі (вбудована французька бібліотеки)."""
    who = Who(person)
    first = score_item(a, b)
    elements = elements_item(a, b, who)
    comp = S.composite(a, b)
    aspects = aspects_section(a, b, other_name, who)
    aspects["view"] = {"kind": "aspects", "points": S.PERSONAL + S.OUTER,
                       "aspects": [{k: i[k] for k in ("mine", "theirs", "aspect", "orb", "nature")}
                                   for i in aspects["items"] if i.get("aspect")]}
    if comp is None:
        comp_sec = {"title": T.COMPOSITE_TITLE, "intro": T.COMPOSITE_INTRO,
                    "items": [{"title": "", "text": T.COMP_NOTIME if notime.of(a) or notime.of(b)
                               else T.COMP_UNAVAILABLE}]}
    else:
        comp_sec = composite_section(comp, a, b, other_name)
        comp_sec["view"] = {"kind": "composite", "cards": [
            (T.COMP_CARDS["Sun"], "Sun", comp.sun.sign, S.comp_house(comp.sun)),
            (T.COMP_CARDS["Moon"], "Moon", comp.moon.sign, S.comp_house(comp.moon)),
            (T.COMP_CARDS["Ascendant"], "Ascendant", comp.ascendant.sign, None)]}
    houses_theirs = overlay_items(a, b, False, who, other_name)
    houses_yours = overlay_items(b, a, True, who, other_name)
    unknown = [k for k, s in (("you", a), ("other", b)) if notime.of(s)]
    reading = {
        "title": f"{T.SYNASTRY_TITLE}\u00a0: {other_name}", "summary": T.SYNASTRY_SUMMARY, "other": other_name,
        "score": first["score"], "subject": b, "lang": "fr",
        "sections": [
            {"title": T.OVERVIEW_TITLE, "intro": T.OVERVIEW_INTRO, "items": [first, elements],
             "view": {"kind": "overview", "score": first["score"], "rules": first["rules"],
                      "mine": elements["mine"], "theirs": elements["theirs"], "name": other_name}},
            aspects,
            {"title": who.fill(T.HOUSES_THEIRS_TITLE), "intro": T.HOUSES_THEIRS_INTRO, "items": houses_theirs,
             "view": {"kind": "houses", "placements": S.stable_overlays(a, b),
                      "head": who.fill(T.HOUSES_THEIRS_GRID_TITLE)}},
            {"title": who.fill(T.HOUSES_YOURS_TITLE), "intro": T.HOUSES_YOURS_INTRO, "items": houses_yours,
             "view": {"kind": "houses", "placements": S.stable_overlays(b, a),
                      "head": who.fill(T.HOUSES_YOURS_GRID_TITLE)}},
            comp_sec,
        ],
        "composite": comp, "composite_note": who.fill(T.COMPOSITE_WHEEL_NOTE),
        "no_time": T.NO_TIME_NOTE.format(who=who.fill(T.NO_TIME_WHO["both" if len(unknown) == 2 else unknown[0]]))
        if unknown else "",
        "svg": S.synastry_wheel(a, b, lang, theme) if with_wheel else None,
        "composite_svg": S.composite_wheel(comp, lang, theme) if with_wheel and comp is not None else None,
    }
    for section in reading["sections"]:           # французькі підписи в картинках (synastry_view)
        if section.get("view"):
            section["view"]["lang"] = "fr"
    link_houses(reading["sections"])
    for section in reading["sections"]:
        for item in section["items"]:
            item["text"] = EB.de(item["text"])
    return reading
