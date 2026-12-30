"""Тлумачення іспанською для застосунку (етап 3 іспанської версії, 26.12.2026).

Повне українське тлумачення (interpret.py і texts_*) іспанською ще не перекладено (етап 4). Доти іспанський
застосунок складає тлумачення з текстів «Бібліотеки», що вже є іспанською: планета в знаку
(texts_library_es_combos), планета в домі (texts_library_houses_es.PH), дім у знаку (texts_library_house_signs_es.HS).
Так само починала англійська версія (en_reading без аспектів, 21.12.2026). Будова — як interpret.build_reading,
тож картки застосунку малюють її як є. Положення — лише з розрахунку бібліотеки (subject); тут нічого не
рахується, крім номера дому, який бібліотека вже дає.
"""
import notime
import texts_library_es as L
import texts_library_es_combos as C
import texts_library_house_signs_es as HS
import texts_library_houses_es as PH

PLANETS = ["Sun", "Moon", "Mercury", "Venus", "Mars", "Jupiter", "Saturn", "Uranus", "Neptune", "Pluto"]
HOUSE_ATTR = ["first_house", "second_house", "third_house", "fourth_house", "fifth_house", "sixth_house",
              "seventh_house", "eighth_house", "ninth_house", "tenth_house", "eleventh_house", "twelfth_house"]
HOUSE_NUM = {name: n for n, name in enumerate(
    ["First_House", "Second_House", "Third_House", "Fourth_House", "Fifth_House", "Sixth_House", "Seventh_House",
     "Eighth_House", "Ninth_House", "Tenth_House", "Eleventh_House", "Twelfth_House"], start=1)}

SUMMARY = ("Una primera lectura de tu carta en español: qué describen el signo y la casa de cada planeta, y cómo es "
           "cada casa de tu carta. La interpretación completa se está traduciendo y aparecerá paso a paso.")
SUMMARY_FULL = ("Tu carta en unas pocas imágenes y sus acentos principales. Después, paso a paso, la lectura "
                "recorre las bases de la carta, tu Sol, tu Luna y tu Ascendente, los elementos, los planetas, las casas y "
                "los aspectos más exactos.")
SUMMARY_NOTIME = ("Tu carta en unas pocas imágenes y sus acentos principales. Después, paso a paso, la lectura "
                  "recorre las bases de la carta, tu Sol y tu Luna, los elementos, los planetas y los aspectos más "
                  "exactos.")
DISCLAIMER = ("La astrología es una herramienta para reflexionar, no una predicción ni un diagnóstico. Para "
              "decisiones de salud, dinero o asuntos legales, consulta a un especialista.")
PLANETS_TITLE = "Planetas en signos y casas"
PLANETS_INTRO = ("El signo describe cómo actúa un planeta: su estilo. La casa muestra en qué parte de la vida actúa "
                 "sobre todo. Léelos juntos: el mismo planeta se ve distinto en distintos signos y casas.")
HOUSES_TITLE = "Las casas de tu carta"
HOUSES_INTRO = ("Cada casa es un área de la vida. El signo en su cúspide describe el estilo de esa área, y los "
                "planetas que hay en la casa muestran qué pasa a primer plano allí.")
STRENGTHS = "Fortalezas: {plus}."
WATCH = "A tener en cuenta: {minus}."
IN_HOUSE = "En esta casa: {planets}."
IN_HOUSE_NONE = ("Aquí no hay planetas. Una casa vacía no es un área vacía de la vida: simplemente funciona con más "
                 "calma, al estilo de su signo.")
POSITION = "{planet}: {deg} {sign}{house}{retro}"
RULE = "Regla: "
RULE_PLANET = "el signo es donde está el planeta; la casa, entre qué cúspides cae"
RULE_HOUSE = "el signo de la casa es el signo de su cúspide"
NO_TIME_NOTE = ("No se conoce tu hora de nacimiento, así que la lectura muestra solo los signos: las casas dependen "
                "de la hora exacta.")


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
    title = f"{name} {L.SIGN_LOC[sign]}" + (f", casa {house}" if house else "")
    paragraphs = [pis["how"]]
    steps = []
    if house:
        essence, _life, mature, helps = PH.PH[planet][house]
        paragraphs += [essence, mature]
        steps = [(f"{name} en la casa {house}" if i == 0 else "", h) for i, h in enumerate(helps)]
    paragraphs.append(STRENGTHS.format(plus=pis["plus"]) + " " + WATCH.format(minus=pis["minus"]))
    why = [POSITION.format(planet=name, deg=deg(point.position), sign=L.SIGN_NAME[sign],
                           house=f", casa {house}" if house else "",
                           retro=", retrógrado" if getattr(point, "retrograde", False) else ""), RULE + RULE_PLANET]
    return {"title": title, "paragraphs": paragraphs, "text": " ".join(paragraphs), "steps": steps, "why": why,
            "key": f"point-{planet.lower()}"}


def house_item(subject, n):
    cusp = getattr(subject, HOUSE_ATTR[n - 1])
    sign = cusp.sign
    essence, life, helps = HS.HS[n][sign]
    inside = [L.PLANET_NAME[p] for p in PLANETS if house_of(getattr(subject, p.lower())) == n]
    paragraphs = [L.HOUSES[n]["text"], essence, " ".join(life),
                  IN_HOUSE.format(planets=", ".join(inside)) if inside else IN_HOUSE_NONE]
    return {"title": f"Casa {n} {L.SIGN_LOC[sign]}: {L.HOUSES[n]['spheres']}",
            "paragraphs": paragraphs, "text": " ".join(paragraphs),
            "steps": [(f"{L.SIGN_NAME[sign]} en la cúspide" if i == 0 else "", h) for i, h in enumerate(helps)],
            "why": [f"Cúspide de la casa {n}: {deg(cusp.position)} {L.SIGN_NAME[sign]}", RULE + RULE_HOUSE],
            "key": f"house-{n}"}


def build(subject, aspects=None):
    """Та сама будова, що interpret.build_reading: підсумок, застереження, розділи з пунктами.
    Без часу народження — лише знаки планет (доми залежать від точного часу).
    Етап 4 (26.12.2026): з аспектами й часом народження першим іде «Lo esencial: Sol, Luna y Ascendente»
    (es_big3), а Сонця й Місяця серед планет тоді немає — як українською й англійською. Частина 2: перед ним —
    «Bases de la carta» (es_base), як «Основа карти» українською."""
    with_houses = notime.of(subject) is None
    if not with_houses and aspects is not None:       # частина 10: як notime_reading українською й en_notime
        import es_notime
        sections, portrait = es_notime.build(subject)
        return {"summary": SUMMARY_NOTIME, "disclaimer": DISCLAIMER, "keywords": [], "portrait": portrait,
                "no_time": es_notime.banner(notime.of(subject)), "sections": sections}
    core = with_houses and aspects is not None
    sections = []
    if core:
        import es_base, es_big3          # тут: вони імпортують цей модуль
        import es_balance
        sections += [es_base.section(subject, aspects), es_big3.section(subject, aspects),
                     es_balance.section(subject)]
    if core:                # частина 4: власні тексти тлумачення (es_planets), як українською й англійською
        import es_planets
        sections.append(es_planets.section(subject, aspects))
    else:
        sections.append({"title": PLANETS_TITLE, "intro": PLANETS_INTRO,
                         "items": [planet_item(subject, p, with_houses) for p in PLANETS]})
    if core:                # частина 5: власні тексти тлумачення (es_houses), як українською й англійською
        import es_houses
        sections.append(es_houses.section(subject))
        import es_aspects            # частина 6: «Los aspectos más exactos», як українською й англійською
        sections.append(es_aspects.section(subject, aspects))
    elif with_houses:
        sections.append({"title": HOUSES_TITLE, "intro": HOUSES_INTRO,
                         "items": [house_item(subject, n) for n in range(1, 13)]})
    portrait = None
    if core:                # частина 7: «Retrato de la carta» (es_portrait), як український крок r0
        import es_portrait
        portrait = es_portrait.data(subject, aspects)
    return {"summary": SUMMARY_FULL if core else SUMMARY, "disclaimer": DISCLAIMER, "keywords": [], "portrait": portrait,
            "no_time": "" if with_houses else NO_TIME_NOTE, "sections": sections}
