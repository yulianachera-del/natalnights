"""«Chart portrait» in English (stage 4 of the English version, part 7, 21.12.2026).

The same block as the Ukrainian portrait.py: a «portrait in words», the key traits, the Sun, Moon and Ascendant with
their images, three pillars of the personality with their symbols, and the bars of elements, crosses and
hemispheres. The data are the same (chart_base.build_base); the tables are keyed with the Ukrainian words.
"""

TITLE = "Chart portrait"

# “Portrait in words” (texts_base_art.PORTRAIT_*)
IMAGES = ("If your chart were described in a few images, your vitality would be {sun}, your feelings {moon}, and "
          "you'd enter the world like {asc}.")
IMAGES_TWO = "If your chart were described in a few images, your vitality would be {sun}, and your feelings {moon}."
IMAGES_SUN = "If your chart were described in an image, your vitality would be {image}."
IMAGES_MOON = "If your chart were described in an image, your feelings would be {image}."
PILLARS = ("The most noticeable accents are {pillars}: these are the pillars of your personality, the things you can "
           "lean on; each is covered in detail in “Chart foundations”.")
ELEMENT = "You have the most {name} ({n} of 10 planets): {short}."
ELEMENT_EVEN = "Your elements are spread evenly, with no sharp tilt: none of them drowns out the others."
MODALITY = "And the {adj} cross leads ({n} of 10): {short}."
MODALITY_EVEN = "Your crosses are in balance: you can start things, hold a course and adapt."
ELEMENT_SHORT = {
    "вогонь": "you live by enthusiasm, action and belief in yourself",
    "земля": "you lean on what's tangible — results, stability and concrete steps",
    "повітря": "you live by thoughts, ideas and words",
    "вода": "you live by feelings, intuition and compassion",
}
MODALITY_SHORT = {
    "кардинальний": "you start things easily and take the initiative",
    "фіксований": "you can hold a course and see things through",
    "мутабельний": "you're flexible and adapt to change easily",
}
SUPPORT_TWICE = "This image appears in your chart more than once, and so it sounds stronger."
KEYWORDS_TITLE = "Key traits of the portrait"
KEYWORDS_NOTE = "The words heard most often in the main accents of your chart."
BIG_THREE = "Sun, Moon and Ascendant"
BIG_THREE_TWO = "Sun and Moon"
POINT_LABEL = {"Сонце": "Sun", "Місяць": "Moon", "Асцендент": "Ascendant"}
PILLARS_TITLE = "Pillars of your personality"
ELEMENTS_TITLE = "Elements (10 planets)"
MODALITIES_TITLE = "Crosses"
HEMISPHERES_TITLE = "Hemispheres"
ELEMENT_BAR = {"вогонь": "fire", "земля": "earth", "повітря": "air", "вода": "water"}
MODALITY_BAR = {"кардинальний": "cardinal", "фіксований": "fixed", "мутабельний": "mutable"}
HEMI_BAR = {"above": "above the horizon", "below": "below the horizon", "east": "east: “on my own”",
            "west": "west: “through others”"}

# The key traits (texts_base.SIGN_KEYWORDS, PLANET_KEYWORDS, ELEMENT_KEYWORDS, MODALITY_KEYWORDS)
KEYWORD = {
    "сміливість": "courage", "ініціатива": "initiative", "запал": "fire",
    "стабільність": "stability", "чуттєвість": "sensuality", "наполегливість": "persistence",
    "допитливість": "curiosity", "комунікабельність": "sociability", "гнучкість розуму": "a flexible mind",
    "чутливість": "sensitivity", "турбота": "care", "родинність": "family-mindedness",
    "самовираження": "self-expression", "щедрість": "generosity", "гідність": "dignity",
    "аналітичність": "an analytical mind", "практичність": "practicality", "сумлінність": "conscientiousness",
    "дипломатичність": "diplomacy", "гармонія": "harmony", "партнерство": "partnership",
    "глибина": "depth", "пристрасність": "passion", "проникливість": "insight",
    "оптимізм": "optimism", "свобода": "freedom", "пошук сенсу": "a search for meaning",
    "відповідальність": "responsibility", "цілеспрямованість": "purpose", "витримка": "endurance",
    "незалежність": "independence", "оригінальність": "originality", "новаторство": "innovation",
    "емпатія": "empathy", "уява": "imagination", "інтуїція": "intuition",
    "воля": "will", "життєва сила": "vitality",
    "емоційність": "emotional warmth", "чуйність": "tenderness",
    "інтелект": "intellect", "красномовність": "eloquence",
    "чарівність": "charm", "естетика": "a sense of beauty",
    "енергійність": "energy", "рішучість": "decisiveness",
    "віра": "faith", "широта": "breadth of vision",
    "зрілість": "maturity", "структура": "structure",
    "свобода духу": "a free spirit", "нестандартність": "unconventionality",
    "натхнення": "inspiration", "мрійливість": "dreaminess",
    "сила впливу": "influence", "глибокі зміни": "deep change",
    "ентузіазм": "enthusiasm", "реалістичність": "realism", "інтелектуальність": "intellectual curiosity",
    "емоційна глибина": "emotional depth",
    "ініціативність": "drive", "стійкість": "steadiness", "пристосовність": "adaptability",
}

# The symbols of the pillars (texts_base.PLANET_ARCHETYPE, SIGN_SYMBOL, chart_base.*_SYMBOL and the figures)
SYMBOL = {
    "Правитель": "the Sovereign", "Берегиня": "the Guardian", "Вісник": "the Messenger", "Митець": "the Artist",
    "Воїн": "the Warrior", "Мудрець": "the Sage", "Архітектор": "the Architect", "Винахідник": "the Inventor",
    "Мрійник": "the Dreamer", "Алхімік": "the Alchemist",
    "іскра": "a spark", "дуб": "an oak", "перехрестя доріг": "a crossroads", "мушля з перлиною": "a shell with a pearl",
    "сонце на сцені": "the sun on stage", "майстерня": "a workshop", "міст": "a bridge",
    "глибокий колодязь": "a deep well", "стріла в небо": "an arrow into the sky", "гора": "a mountain",
    "мережа зірок": "a web of stars", "океан": "the ocean",
    "вогнище": "a campfire", "родючий ґрунт": "fertile soil", "вітер": "the wind", "глибока річка": "a deep river",
    "коріння": "roots", "висока крона": "a tall treetop", "капітан": "the captain", "танець удвох": "a dance for two",
    "лінза": "a lens", "чаша": "a bowl", "відро з ручкою": "a bucket with a handle", "локомотив": "a locomotive",
    "гойдалка": "a seesaw", "зоряне небо": "a starry sky",
    "порожня клітинка": "an empty square", "єдиний голос": "a lone voice", "двоє господарів": "two hosts",
    "замкнене коло": "a closed circle", "камертон": "a tuning fork", "кермо": "the helm",
    "натягнутий лук": "a drawn bow", "осередок сил": "a powerhouse", "острів": "an island",
    "повітряний змій": "a kite", "стрілка компаса": "a compass needle", "чотири вітри": "the four winds",
}

# The pillars' own lines (chart_base: “pillar=…”)
SIGN_THEME = {
    "Ari": "courage, initiative and the drive to be first",
    "Tau": "stability, sensuality and material security",
    "Gem": "the mind, communication, curiosity and movement",
    "Can": "feelings, family, care and safety",
    "Leo": "self-expression, creativity, dignity and generosity",
    "Vir": "analysis, usefulness, order and improvement",
    "Lib": "relationships, harmony, fairness and beauty",
    "Sco": "depth, passion, strength and transformation",
    "Sag": "the search for meaning, freedom, faith and a broad outlook",
    "Cap": "responsibility, goals, discipline and achievement",
    "Aqu": "independence, originality, ideas and community",
    "Pis": "sensitivity, imagination, compassion and spirituality",
}
ANGLE_ON = {"Ascendant": "on the Ascendant", "Descendant": "on the Descendant", "Medium_Coeli": "on the MC",
            "Imum_Coeli": "on the IC"}
P_STELLIUM = "a stellium {loc} ({theme})"
P_STELLIUM_HOUSE = "a stellium in the {nth} house"
P_ANGLE = "{name} {on} ({core})"
P_RULER = "the chart ruler, {name}, in the {nth} house"
P_DOMINANT = "the dominant planet, {name} ({core})"
P_SHAPE_HANDLE = "{shape}, with {name} as the handle"
P_CROSS = "a grand cross"
P_TSQUARE = "a T-square with {name} at the apex"
P_GTRINE = "a grand trine ({theme})"
P_KITE = "a kite anchored by {names}"
P_YOD = "a yod with {name} at the apex"
P_RECEPTION = "a mutual reception between {a} and {b}"
P_TIGHT = "an exact {label} between {a} and {b}"
P_ELEMENT = "a predominance of {element}"
P_ELEMENT_MISSING = "no planets in {element}"
P_SINGLETON = "{name} as the lone voice of {element}"
P_UNASPECTED = "{name} standing apart"

# The same image several times — one pillar (chart_base.join_pillars)
J_STELLIUM = "stelliums {places}"
J_STELLIUM_HOUSE = "stelliums in the {nths} houses"
J_TSQUARE = "T-squares with {names} at the apex"
J_TSQUARE_SAME = "{n} T-squares with {name} at the apex"
J_YOD = "yods with {names} at the apex"
J_YOD_SAME = "{n} yods with {name} at the apex"
J_GTRINE = "{n} grand trines ({themes})"
J_KITE = "{n} kites anchored by {names}"
