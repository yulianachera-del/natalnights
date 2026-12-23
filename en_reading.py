"""English reading for the app (stage 3 of the English version, 21.12.2026).

The full Ukrainian interpretation (interpret.py and the texts_* modules) is not translated yet. Until it is, the
English app builds its reading from the Library texts that already exist in English: planet in a sign
(texts_library_en_combos), planet in a house (texts_library_houses_en) and a house in a sign
(texts_library_house_signs_en). The shape is the same as interpret.build_reading, so the app's cards draw it
as they are. Positions come only from the library calculation (subject); nothing is computed here except the
house a planet falls in, which the library already gives.
"""
import notime
import why as W
import texts_library_en as L
import texts_library_en_combos as C
import texts_library_house_signs_en as HS
import texts_library_houses_en as PH

PLANETS = ["Sun", "Moon", "Mercury", "Venus", "Mars", "Jupiter", "Saturn", "Uranus", "Neptune", "Pluto"]
HOUSE_ATTR = ["first_house", "second_house", "third_house", "fourth_house", "fifth_house", "sixth_house",
              "seventh_house", "eighth_house", "ninth_house", "tenth_house", "eleventh_house", "twelfth_house"]
HOUSE_NUM = {name: n for n, name in enumerate(
    ["First_House", "Second_House", "Third_House", "Fourth_House", "Fifth_House", "Sixth_House", "Seventh_House",
     "Eighth_House", "Ninth_House", "Tenth_House", "Eleventh_House", "Twelfth_House"], start=1)}

SUMMARY = ("A first reading of your chart in English: what each planet's sign and house describe, and what each "
           "house of your chart is like. The full interpretation is being translated and will appear step by step.")
SUMMARY_FULL = ("Your chart in a few images and its main accents. Step by step, the reading then goes through the "
                "chart's foundations, your Sun, Moon and Ascendant, the elements, the planets, the houses and the "
                "closest aspects.")
SUMMARY_NOTIME = ("Your chart in a few images and its main accents. Step by step, the reading then goes through the "
                  "chart's foundations, your Sun and Moon, the elements, the planets and the closest aspects.")
DISCLAIMER = ("Astrology is a tool for reflection, not a prediction or a diagnosis. For decisions about health, "
              "money or the law, talk to a specialist.")
PLANETS_TITLE = "Planets in signs and houses"
PLANETS_INTRO = ("A sign describes how a planet acts — its style. A house shows where in life it acts most of all. "
                 "Read them together: the same planet looks different in different signs and houses.")
HOUSES_TITLE = "Houses of your chart"
HOUSES_INTRO = ("Each house is an area of life. The sign on its cusp describes the style of that area, and the "
                "planets in the house show what comes to the fore there.")
STRENGTHS = "Strengths: {plus}."
WATCH = "Watch out for: {minus}."
IN_HOUSE_ONE = "In this house: {planets}."
IN_HOUSE_NONE = ("No planets here. An empty house isn't an empty part of life: it's simply an area that runs "
                 "more quietly, in the style of its sign.")
POSITION = "{planet}: {deg} {sign}{house}{retro}"
RULE_PLANET = "The sign is where the planet stands; the house — between which cusps it falls"
RULE_HOUSE = "The house's sign is the sign on its cusp"
NO_TIME_NOTE = ("Your birth time is unknown, so the reading shows signs only: houses depend on the exact time.")


def nth(n):
    return f"{n}{'th' if 10 <= n % 100 <= 20 else {1: 'st', 2: 'nd', 3: 'rd'}.get(n % 10, 'th')}"


def deg(position):
    d = int(position)
    m = int(round((position - d) * 60))
    if m == 60:
        d, m = d + 1, 0
    return f"{d}°{m:02d}′"


def house_of(point):
    return HOUSE_NUM.get(getattr(point, "house", None) or "")


def planet_item(subject, planet, with_houses):
    point = getattr(subject, planet.lower())
    sign, house = point.sign, house_of(point) if with_houses else None
    name = L.PLANET_NAME[planet]
    pis = C.PLANET_IN_SIGN[planet][sign]
    title = f"{name} {L.SIGN_LOC[sign]}" + (f", {nth(house)} house" if house else "")
    paragraphs = [pis["how"]]
    steps = []
    if house:
        essence, _life, mature, helps = PH.PH[planet][house]
        paragraphs += [essence, mature]
        steps = [(f"{name} in the {nth(house)} house" if i == 0 else "", h) for i, h in enumerate(helps)]
    paragraphs.append(STRENGTHS.format(plus=pis["plus"]) + " " + WATCH.format(minus=pis["minus"]))
    why = [POSITION.format(planet=name, deg=deg(point.position), sign=L.SIGN_NAME[sign],
                           house=f", {nth(house)} house" if house else "",
                           retro=", retrograde" if getattr(point, "retrograde", False) else ""), W.RULE + RULE_PLANET]
    return {"title": title, "paragraphs": paragraphs, "text": " ".join(paragraphs), "steps": steps, "why": why,
            "key": f"point-{planet.lower()}"}


def house_item(subject, n):
    cusp = getattr(subject, HOUSE_ATTR[n - 1])
    sign = cusp.sign
    essence, life, helps = HS.HS[n][sign]
    inside = [L.PLANET_NAME[p] for p in PLANETS if house_of(getattr(subject, p.lower())) == n]
    paragraphs = [L.HOUSES[n]["text"], essence, " ".join(life),
                  IN_HOUSE_ONE.format(planets=", ".join(inside)) if inside else IN_HOUSE_NONE]
    return {"title": f"{nth(n)} house {L.SIGN_LOC[sign]} — {L.HOUSES[n]['spheres']}",
            "paragraphs": paragraphs, "text": " ".join(paragraphs),
            "steps": [(f"{L.SIGN_NAME[sign]} on the cusp" if i == 0 else "", h) for i, h in enumerate(helps)],
            "why": [f"Cusp of the {nth(n)} house: {deg(cusp.position)} {L.SIGN_NAME[sign]}", W.RULE + RULE_HOUSE],
            "key": f"house-{n}"}


def build(subject, aspects=None):
    """The same shape as interpret.build_reading: summary, disclaimer, sections with items.
    With aspects (and a known birth time) the reading opens with «Chart foundations» (en_base) and «The core: Sun,
    Moon and Ascendant» (en_big3), «Balance of elements» (en_balance) and «Planets in signs and houses» (en_planets)
    «Houses of your chart» (en_houses), «The closest
    aspects» (en_aspects) and the «Chart portrait» data (en_portrait), stage 4; the Sun and Moon then aren't repeated among the planets, as in Ukrainian. Without them — the Library
    texts of stage 3."""
    import en_big3          # here: en_big3 imports this module
    import en_base
    import en_balance
    with_houses = notime.of(subject) is None
    if not with_houses and aspects is not None:       # stage 4, part 10: as notime_reading in Ukrainian
        import en_notime
        sections, portrait = en_notime.build(subject)
        return {"summary": SUMMARY_NOTIME, "disclaimer": DISCLAIMER, "keywords": [], "portrait": portrait,
                "no_time": en_notime.banner(notime.of(subject)), "sections": sections}
    core = with_houses and aspects is not None
    sections = [en_base.section(subject, aspects), en_big3.section(subject, aspects),
                en_balance.section(subject)] if core else []
    if core:                # stage 4: the reading's own planet texts (en_planets), as in Ukrainian
        import en_planets
        sections.append(en_planets.section(subject, aspects))
    else:
        sections.append({"title": PLANETS_TITLE, "intro": PLANETS_INTRO,
                         "items": [planet_item(subject, p, with_houses) for p in PLANETS]})
    if core:                # stage 4: the reading's own house texts (en_houses), as in Ukrainian
        import en_houses
        sections.append(en_houses.section(subject))
        import en_aspects
        sections.append(en_aspects.section(subject, aspects))
    elif with_houses:
        sections.append({"title": HOUSES_TITLE, "intro": HOUSES_INTRO,
                         "items": [house_item(subject, n) for n in range(1, 13)]})
    portrait = None
    if core:                # stage 4: «Chart portrait» (en_portrait), as the Ukrainian step r0
        import en_portrait
        portrait = en_portrait.data(subject, aspects)
    return {"summary": SUMMARY_FULL if core else SUMMARY, "disclaimer": DISCLAIMER, "keywords": [], "portrait": portrait,
            "no_time": "" if with_houses else NO_TIME_NOTE, "sections": sections}
