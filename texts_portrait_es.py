"""«Retrato de la carta» іспанською (етап 4 іспанської версії, частина 7, 27.12.2026).

Той самий блок, що український portrait.py і англійський texts_portrait_en: «портрет словами», ключові риси, Сонце,
Місяць і Асцендент з образами, три опори особистості з символами, смужки стихій, хрестів і півкуль. Дані ті самі
(chart_base.build_base); ключі таблиць — українські слова. Назви символів — з тими самими словами, що в «Bases de la
carta» (архетипи «el Soberano», «la Guardiana»; «Cuadratura en T», «Cometa», «Yod»). Нейтрально щодо роду читача.
"""

TITLE = "Retrato de la carta"

# «Retrato en palabras» (texts_base_art.PORTRAIT_*)
IMAGES = ("Si tu carta se describiera con unas pocas imágenes, tu fuerza vital sería como {sun}; tus sentimientos, como {moon}, "
          "y entrarías en el mundo como {asc}.")
IMAGES_TWO = ("Si tu carta se describiera con unas pocas imágenes, tu fuerza vital sería como {sun}, y tus "
              "sentimientos, como {moon}.")
IMAGES_SUN = "Si tu carta se describiera con una imagen, tu fuerza vital sería como {image}."
IMAGES_MOON = "Si tu carta se describiera con una imagen, tus sentimientos serían como {image}."
PILLARS = ("Los acentos más notorios son {pillars}: son los pilares de tu personalidad, aquello en lo que puedes "
           "apoyarte; cada uno se explica en detalle en «Bases de la carta».")
ELEMENT = "Predomina {the} ({n} de 10 planetas): {short}."
ELEMENT_EVEN = ("Tus elementos están repartidos de forma pareja, sin una inclinación marcada: ninguno apaga a los "
                "demás.")
MODALITY = "Y llevan la delantera los signos {adj} ({n} de 10): {short}."
MODALITY_EVEN = "Tus cruces están en equilibrio: sabes empezar, sostener un rumbo y adaptarte."
ELEMENT_SHORT = {
    "вогонь": "vives del entusiasmo, la acción y la fe en ti",
    "земля": "te apoyas en lo tangible: los resultados, la estabilidad y los pasos concretos",
    "повітря": "vives de los pensamientos, las ideas y las palabras",
    "вода": "vives de los sentimientos, la intuición y la compasión",
}
MODALITY_SHORT = {
    "кардинальний": "empiezas cosas con facilidad y tomas la iniciativa",
    "фіксований": "sabes sostener un rumbo y llevar las cosas hasta el final",
    "мутабельний": "tienes flexibilidad y te adaptas con facilidad a los cambios",
}
SUPPORT_TWICE = "Esta imagen aparece en tu carta más de una vez, así que suena con más fuerza."
KEYWORDS_TITLE = "Rasgos clave del retrato"
KEYWORDS_NOTE = "Las palabras que más se repiten en los acentos principales de tu carta."
BIG_THREE = "Sol, Luna y Ascendente"
BIG_THREE_TWO = "Sol y Luna"
POINT_LABEL = {"Сонце": "Sol", "Місяць": "Luna", "Асцендент": "Ascendente"}
PILLARS_TITLE = "Pilares de tu personalidad"
ELEMENTS_TITLE = "Elementos (10 planetas)"
MODALITIES_TITLE = "Cruces"
HEMISPHERES_TITLE = "Hemisferios"
ELEMENT_BAR = {"вогонь": "fuego", "земля": "tierra", "повітря": "aire", "вода": "agua"}
MODALITY_BAR = {"кардинальний": "cardinal", "фіксований": "fija", "мутабельний": "mutable"}
HEMI_BAR = {"above": "sobre el horizonte", "below": "bajo el horizonte", "east": "este: «por mi cuenta»",
            "west": "oeste: «a través de otros»"}

# Rasgos clave (texts_base.SIGN_KEYWORDS, PLANET_KEYWORDS, ELEMENT_KEYWORDS, MODALITY_KEYWORDS)
KEYWORD = {
    "сміливість": "valentía", "ініціатива": "iniciativa", "запал": "ardor",
    "стабільність": "estabilidad", "чуттєвість": "sensualidad", "наполегливість": "persistencia",
    "допитливість": "curiosidad", "комунікабельність": "sociabilidad", "гнучкість розуму": "mente flexible",
    "чутливість": "sensibilidad", "турбота": "cuidado", "родинність": "sentido de familia",
    "самовираження": "expresión propia", "щедрість": "generosidad", "гідність": "dignidad",
    "аналітичність": "mente analítica", "практичність": "sentido práctico", "сумлінність": "esmero",
    "дипломатичність": "diplomacia", "гармонія": "armonía", "партнерство": "vida en pareja",
    "глибина": "profundidad", "пристрасність": "pasión", "проникливість": "perspicacia",
    "оптимізм": "optimismo", "свобода": "libertad", "пошук сенсу": "búsqueda de sentido",
    "відповідальність": "responsabilidad", "цілеспрямованість": "determinación", "витримка": "aguante",
    "незалежність": "independencia", "оригінальність": "originalidad", "новаторство": "innovación",
    "емпатія": "empatía", "уява": "imaginación", "інтуїція": "intuición",
    "воля": "voluntad", "життєва сила": "fuerza vital",
    "емоційність": "calidez emocional", "чуйність": "ternura",
    "інтелект": "intelecto", "красномовність": "elocuencia",
    "чарівність": "encanto", "естетика": "sentido de la belleza",
    "енергійність": "energía", "рішучість": "decisión",
    "віра": "fe", "широта": "amplitud de miras",
    "зрілість": "madurez", "структура": "estructura",
    "свобода духу": "espíritu libre", "нестандартність": "lo poco convencional",
    "натхнення": "inspiración", "мрійливість": "ensoñación",
    "сила впливу": "influencia", "глибокі зміни": "cambios profundos",
    "ентузіазм": "entusiasmo", "реалістичність": "realismo", "інтелектуальність": "curiosidad intelectual",
    "емоційна глибина": "profundidad emocional",
    "ініціативність": "empuje", "стійкість": "firmeza", "пристосовність": "adaptabilidad",
}

# Los símbolos de los pilares (texts_base.PLANET_ARCHETYPE, SIGN_SYMBOL, chart_base.*_SYMBOL y las figuras); con
# artículo, como en el título de la tarjeta: «El roble», «La Guardiana»
SYMBOL = {
    "Правитель": "el Soberano", "Берегиня": "la Guardiana", "Вісник": "el Mensajero", "Митець": "la Artista",
    "Воїн": "el Guerrero", "Мудрець": "el Sabio", "Архітектор": "el Arquitecto", "Винахідник": "el Inventor",
    "Мрійник": "el Soñador", "Алхімік": "el Alquimista",
    "іскра": "la chispa", "дуб": "el roble", "перехрестя доріг": "el cruce de caminos",
    "мушля з перлиною": "la concha con una perla", "сонце на сцені": "el sol en el escenario",
    "майстерня": "el taller", "міст": "el puente", "глибокий колодязь": "el pozo profundo",
    "стріла в небо": "la flecha hacia el cielo", "гора": "la montaña", "мережа зірок": "la red de estrellas",
    "океан": "el océano",
    "вогнище": "la fogata", "родючий ґрунт": "la tierra fértil", "вітер": "el viento", "глибока річка": "el río profundo",
    "коріння": "las raíces", "висока крона": "la copa alta", "капітан": "el timonel", "танець удвох": "el baile en pareja",
    "лінза": "la lente", "чаша": "el cuenco", "відро з ручкою": "el cubo con asa", "локомотив": "la locomotora",
    "гойдалка": "el balancín", "зоряне небо": "el cielo estrellado",
    "порожня клітинка": "la casilla vacía", "єдиний голос": "la voz única", "двоє господарів": "los dos anfitriones",
    "замкнене коло": "el círculo cerrado", "камертон": "el diapasón", "кермо": "el timón",
    "натягнутий лук": "el arco tensado", "осередок сил": "el centro de fuerzas", "острів": "la isla",
    "повітряний змій": "la cometa", "стрілка компаса": "la aguja de la brújula", "чотири вітри": "los cuatro vientos",
}

# Las líneas propias de los pilares (chart_base: «pillar=…»)
SIGN_THEME = {
    "Ari": "valentía, iniciativa y ganas de ser primero",
    "Tau": "estabilidad, sensualidad y seguridad material",
    "Gem": "la mente, la comunicación, la curiosidad y el movimiento",
    "Can": "los sentimientos, la familia, el cuidado y la seguridad",
    "Leo": "la expresión propia, la creatividad, la dignidad y la generosidad",
    "Vir": "el análisis, la utilidad, el orden y la mejora",
    "Lib": "las relaciones, la armonía, la justicia y la belleza",
    "Sco": "la profundidad, la pasión, la fuerza y la transformación",
    "Sag": "la búsqueda de sentido, la libertad, la fe y una mirada amplia",
    "Cap": "la responsabilidad, las metas, la disciplina y los logros",
    "Aqu": "la independencia, la originalidad, las ideas y la comunidad",
    "Pis": "la sensibilidad, la imaginación, la compasión y la espiritualidad",
}
ANGLE_ON = {"Ascendant": "en el Ascendente", "Descendant": "en el Descendente", "Medium_Coeli": "en el MC",
            "Imum_Coeli": "en el IC"}
P_STELLIUM = "un stellium {loc} ({theme})"
P_STELLIUM_HOUSE = "un stellium en la casa {nth}"
P_ANGLE = "{name} {on} ({core})"
P_RULER = "el regente de la carta, {name}, en la casa {nth}"
P_DOMINANT = "el planeta dominante, {name} ({core})"
P_SHAPE_HANDLE = "{shape}, con {name} como asa"
P_CROSS = "una gran cruz"
P_TSQUARE = "una cuadratura en T con {name} en el vértice"
P_GTRINE = "un gran trígono ({theme})"
P_KITE = "una cometa sostenida por {names}"
P_YOD = "un yod con {name} en el vértice"
P_RECEPTION = "una recepción mutua entre {a} y {b}"
P_TIGHT = "{exact} entre {a} y {b}"
TIGHT_EXACT = {"conjunction": "una conjunción exacta", "sextile": "un sextil exacto", "square": "una cuadratura exacta",
               "trine": "un trígono exacto", "opposition": "una oposición exacta"}
P_ELEMENT = "predominio de {element}"
P_ELEMENT_MISSING = "sin planetas de {element}"
P_SINGLETON = "{name} como la única voz de {element}"
P_UNASPECTED = "{name} sin aspectos"

# La misma imagen varias veces: un solo pilar (chart_base.join_pillars)
J_STELLIUM = "stelliums {places}"
J_STELLIUM_HOUSE = "stelliums en las casas {nths}"
J_TSQUARE = "cuadraturas en T con {names} en el vértice"
J_TSQUARE_SAME = "{n} cuadraturas en T con {name} en el vértice"
J_YOD = "yods con {names} en el vértice"
J_YOD_SAME = "{n} yods con {name} en el vértice"
J_GTRINE = "{n} grandes trígonos ({themes})"
J_KITE = "{n} cometas sostenidas por {names}"
