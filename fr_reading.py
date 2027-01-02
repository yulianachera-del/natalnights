"""Тлумачення французькою для застосунку (етап 3 французької версії, 01.01.2027; повне тлумачення — етап 4, 02.01.2027).

З аспектами — повне тлумачення (fr_base, fr_big3, fr_balance, fr_planets, fr_houses, fr_aspects, fr_portrait; без часу
народження — fr_notime), як іншими мовами. Без аспектів — тексти «Бібліотеки»: планета в знаку
(texts_library_fr_combos), планета в домі (texts_library_houses_fr.PH), дім у знаку (texts_library_house_signs_fr.HS).
Будова — як interpret.build_reading. Положення — лише з розрахунку бібліотеки (subject); тут нічого не рахується,
крім номера дому, який бібліотека вже дає.
"""
import notime
import texts_library_fr as L
import texts_library_fr_combos as C
import texts_library_house_signs_fr as HS
import texts_library_houses_fr as PH
from es_reading import HOUSE_ATTR, PLANETS, deg, house_of          # спільне: порядок планет, градуси, номер дому

SUMMARY = ("Une première lecture de votre thème en français : ce que décrivent le signe et la maison de chaque planète, "
           "et le caractère de chaque maison de votre thème. L’interprétation complète est en cours de traduction et "
           "arrivera étape par étape.")
SUMMARY_FULL = ("Votre thème en quelques images, avec ses accents principaux. La lecture parcourt ensuite, étape par étape, les "
                "bases du thème, votre Soleil, votre Lune et votre Ascendant, les éléments, les planètes, les maisons et les "
                "aspects les plus exacts.")
SUMMARY_NOTIME = ("Votre thème en quelques images, avec ses accents principaux. La lecture parcourt ensuite, étape par étape, les "
                  "bases du thème, votre Soleil et votre Lune, les éléments, les planètes et les aspects les plus exacts.")
DISCLAIMER = ("L’astrologie est un outil de réflexion, pas une prédiction ni un diagnostic. Pour une décision de santé, "
              "d’argent ou de droit, consultez un spécialiste.")
PLANETS_TITLE = "Planètes en signes et en maisons"
PLANETS_INTRO = ("Le signe décrit la façon dont agit une planète : son style. La maison montre dans quelle partie de la "
                 "vie elle agit surtout. Lisez-les ensemble : la même planète se montre autrement d’un signe et d’une "
                 "maison à l’autre.")
HOUSES_TITLE = "Les maisons de votre thème"
HOUSES_INTRO = ("Chaque maison est un domaine de la vie. Le signe sur sa cuspide décrit le style de ce domaine, et les "
                "planètes qui s’y trouvent montrent ce qui passe au premier plan.")
STRENGTHS = "Points forts : {plus}."
WATCH = "À surveiller : {minus}."
IN_HOUSE = "Dans cette maison : {planets}."
IN_HOUSE_NONE = ("Aucune planète ici. Une maison vide n’est pas un domaine vide de la vie : elle fonctionne simplement "
                 "avec plus de calme, dans le style de son signe.")
POSITION = "{planet} : {deg} {sign}{house}{retro}"
RULE = "Правило: "             # префікс перекладає показ («Règle :»), як в інших мовах
RULE_PLANET = "le signe est celui où se trouve la planète ; la maison, celle dont les cuspides l’encadrent"
RULE_HOUSE = "le signe de la maison est le signe de sa cuspide"
NO_TIME_NOTE = ("Votre heure de naissance n’est pas connue : l’interprétation ne montre donc que les signes, car les "
                "maisons dépendent de l’heure exacte.")


def planet_item(subject, planet, with_houses):
    point = getattr(subject, planet.lower())
    sign, house = point.sign, house_of(point) if with_houses else None
    name = L.PLANET_NAME[planet]
    pis = C.PLANET_IN_SIGN[planet][sign]
    title = f"{name} {L.SIGN_LOC[sign]}" + (f", maison {house}" if house else "")
    paragraphs = [pis["how"]]
    steps = []
    if house:
        essence, _life, mature, helps = PH.PH[planet][house]
        paragraphs += [essence, mature]
        steps = [(f"{name} en maison {house}" if i == 0 else "", h) for i, h in enumerate(helps)]
    paragraphs.append(STRENGTHS.format(plus=pis["plus"]) + " " + WATCH.format(minus=pis["minus"]))
    why = [POSITION.format(planet=name, deg=deg(point.position), sign=L.SIGN_NAME[sign],
                           house=f", maison {house}" if house else "",
                           retro=", rétrograde" if getattr(point, "retrograde", False) else ""), RULE + RULE_PLANET]
    return {"title": title, "paragraphs": paragraphs, "text": " ".join(paragraphs), "steps": steps, "why": why,
            "key": f"point-{planet.lower()}"}


def house_item(subject, n):
    cusp = getattr(subject, HOUSE_ATTR[n - 1])
    sign = cusp.sign
    essence, life, helps = HS.HS[n][sign]
    inside = [L.PLANET_NAME[p] for p in PLANETS if house_of(getattr(subject, p.lower())) == n]
    paragraphs = [L.HOUSES[n]["text"], essence, " ".join(life),
                  IN_HOUSE.format(planets=", ".join(inside)) if inside else IN_HOUSE_NONE]
    return {"title": f"Maison {n} {L.SIGN_LOC[sign]} : {L.HOUSES[n]['spheres']}",
            "paragraphs": paragraphs, "text": " ".join(paragraphs),
            "steps": [(f"{L.SIGN_NAME[sign]} sur la cuspide" if i == 0 else "", h) for i, h in enumerate(helps)],
            "why": [f"Cuspide de la maison {n} : {deg(cusp.position)} {L.SIGN_NAME[sign]}", RULE + RULE_HOUSE],
            "key": f"house-{n}"}


def build(subject, aspects=None):
    """Та сама будова, що interpret.build_reading: підсумок, застереження, розділи з пунктами. З аспектами — повне
    тлумачення (етап 4, 02.01.2027): «Основа», «Головне», баланс, планети, доми, аспекти й портрет; без часу народження —
    fr_notime. Без аспектів — як на етапі 3: тексти «Бібліотеки» (планети й, коли відомий час, доми)."""
    with_houses = notime.of(subject) is None
    if aspects is None:
        sections = [{"title": PLANETS_TITLE, "intro": PLANETS_INTRO,
                     "items": [planet_item(subject, p, with_houses) for p in PLANETS]}]
        if with_houses:
            sections.append({"title": HOUSES_TITLE, "intro": HOUSES_INTRO,
                             "items": [house_item(subject, n) for n in range(1, 13)]})
        return {"summary": SUMMARY, "disclaimer": DISCLAIMER, "keywords": [], "portrait": None,
                "no_time": "" if with_houses else NO_TIME_NOTE, "sections": sections}
    if not with_houses:
        import fr_notime                 # імпорти тут: ці модулі імпортують fr_reading
        sections, portrait = fr_notime.build(subject)
        return {"summary": SUMMARY_NOTIME, "disclaimer": DISCLAIMER, "keywords": [], "portrait": portrait,
                "no_time": fr_notime.banner(notime.of(subject)), "sections": sections}
    import fr_aspects
    import fr_balance
    import fr_base
    import fr_big3
    import fr_houses
    import fr_planets
    import fr_portrait
    return {"summary": SUMMARY_FULL, "disclaimer": DISCLAIMER, "keywords": [],
            "portrait": fr_portrait.data(subject, aspects), "no_time": "",
            "sections": [fr_base.section(subject, aspects), fr_big3.section(subject, aspects),
                         fr_balance.section(subject), fr_planets.section(subject, aspects),
                         fr_houses.section(subject), fr_aspects.section(subject, aspects)]}
