"""« Portrait du thème » en français (étape 4 de la version française, partie 7, 02.01.2027).

Le même bloc que portrait.py (ukrainien) et texts_portrait_es : « portrait en mots », traits clés, Soleil, Lune et Ascendant avec
leurs images, trois piliers avec leurs symboles, barres des éléments, des croix et des hémisphères. Les données sont les mêmes
(chart_base.build_base) ; les clés des tables sont les mots ukrainiens. Les noms des symboles sont ceux des « Bases du thème »
(« le Souverain », « la Gardienne » ; « Carré en T », « Cerf-volant », « Yod »). Sans accord de genre sur la personne qui lit.
"""

TITLE = "Portrait du thème"

# « Portrait en mots » (texts_base_art.PORTRAIT_*)
IMAGES = ("Si l’on décrivait votre thème en quelques images, votre force vitale serait comme {sun} ; vos sentiments, comme {moon} ; et vous "
          "entreriez dans le monde comme {asc}.")
IMAGES_TWO = ("Si l’on décrivait votre thème en quelques images, votre force vitale serait comme {sun}, et vos sentiments, comme {moon}.")
IMAGES_SUN = "Si l’on décrivait votre thème en une image, votre force vitale serait comme {image}."
IMAGES_MOON = "Si l’on décrivait votre thème en une image, vos sentiments seraient comme {image}."
PILLARS = ("Les accents les plus marqués sont {pillars} : ce sont les piliers de votre personnalité, ce sur quoi vous pouvez vous appuyer ; "
           "chacun est expliqué en détail dans « Bases du thème ».")
ELEMENT = "L’élément dominant est {the} ({n} planètes sur 10) : {short}."
ELEMENT_EVEN = "Vos éléments se répartissent de façon égale, sans penchant marqué : aucun n’étouffe les autres."
MODALITY = "Et ce sont les signes {adj} qui mènent ({n} sur 10) : {short}."
MODALITY_EVEN = "Vos croix sont en équilibre : vous savez commencer, tenir un cap et vous adapter."
ELEMENT_SHORT = {
    "вогонь": "vous vivez d’enthousiasme, d’action et de confiance en vous",
    "земля": "vous vous appuyez sur le tangible, c’est-à-dire les résultats, la stabilité et les pas concrets",
    "повітря": "vous vivez de pensées, d’idées et de mots",
    "вода": "vous vivez de sentiments, d’intuition et de compassion",
}
MODALITY_SHORT = {
    "кардинальний": "vous commencez facilement et vous prenez l’initiative",
    "фіксований": "vous savez tenir un cap et mener les choses jusqu’au bout",
    "мутабельний": "vous avez de la souplesse et vous vous adaptez facilement aux changements",
}
SUPPORT_TWICE = "Cette image apparaît plus d’une fois dans votre thème : elle résonne donc plus fort."
KEYWORDS_TITLE = "Traits clés du portrait"
KEYWORDS_NOTE = "Les mots qui reviennent le plus dans les accents principaux de votre thème."
BIG_THREE = "Soleil, Lune et Ascendant"
BIG_THREE_TWO = "Soleil et Lune"
POINT_LABEL = {"Сонце": "Soleil", "Місяць": "Lune", "Асцендент": "Ascendant"}
PILLARS_TITLE = "Piliers de votre personnalité"
ELEMENTS_TITLE = "Éléments (10 planètes)"
MODALITIES_TITLE = "Croix"
HEMISPHERES_TITLE = "Hémisphères"
ELEMENT_BAR = {"вогонь": "feu", "земля": "terre", "повітря": "air", "вода": "eau"}
MODALITY_BAR = {"кардинальний": "cardinale", "фіксований": "fixe", "мутабельний": "mutable"}
HEMI_BAR = {"above": "au-dessus de l’horizon", "below": "sous l’horizon", "east": "est : « par moi-même »",
            "west": "ouest : « à travers les autres »"}

# Traits clés (texts_base.SIGN_KEYWORDS, PLANET_KEYWORDS, ELEMENT_KEYWORDS, MODALITY_KEYWORDS)
KEYWORD = {
    "сміливість": "courage", "ініціатива": "initiative", "запал": "ardeur",
    "стабільність": "stabilité", "чуттєвість": "sensualité", "наполегливість": "persévérance",
    "допитливість": "curiosité", "комунікабельність": "sociabilité", "гнучкість розуму": "souplesse d’esprit",
    "чутливість": "sensibilité", "турбота": "soin", "родинність": "sens de la famille",
    "самовираження": "expression de soi", "щедрість": "générosité", "гідність": "dignité",
    "аналітичність": "esprit d’analyse", "практичність": "sens pratique", "сумлінність": "conscience du travail bien fait",
    "дипломатичність": "diplomatie", "гармонія": "harmonie", "партнерство": "goût du lien",
    "глибина": "profondeur", "пристрасність": "passion", "проникливість": "perspicacité",
    "оптимізм": "optimisme", "свобода": "liberté", "пошук сенсу": "quête de sens",
    "відповідальність": "sens des responsabilités", "цілеспрямованість": "détermination", "витримка": "endurance",
    "незалежність": "indépendance", "оригінальність": "originalité", "новаторство": "innovation",
    "емпатія": "empathie", "уява": "imagination", "інтуїція": "intuition",
    "воля": "volonté", "життєва сила": "force vitale",
    "емоційність": "chaleur affective", "чуйність": "tendresse",
    "інтелект": "intelligence", "красномовність": "éloquence",
    "чарівність": "charme", "естетика": "sens de la beauté",
    "енергійність": "énergie", "рішучість": "esprit de décision",
    "віра": "confiance", "широта": "largeur de vues",
    "зрілість": "maturité", "структура": "structure",
    "свобода духу": "esprit libre", "нестандартність": "goût de l’insolite",
    "натхнення": "inspiration", "мрійливість": "rêverie",
    "сила впливу": "influence", "глибокі зміни": "changements profonds",
    "ентузіазм": "enthousiasme", "реалістичність": "réalisme", "інтелектуальність": "vivacité d’esprit",
    "емоційна глибина": "profondeur des sentiments",
    "ініціативність": "élan", "стійкість": "fermeté", "пристосовність": "faculté d’adaptation",
}

# Les symboles des piliers (texts_base.PLANET_ARCHETYPE, SIGN_SYMBOL, chart_base.*_SYMBOL et les figures) ; avec article, comme
# dans le titre de la carte : « Le chêne », « La Gardienne »
SYMBOL = {
    "Правитель": "le Souverain", "Берегиня": "la Gardienne", "Вісник": "le Messager", "Митець": "l’Artiste",
    "Воїн": "le Guerrier", "Мудрець": "le Sage", "Архітектор": "l’Architecte", "Винахідник": "l’Inventeur",
    "Мрійник": "le Rêveur", "Алхімік": "l’Alchimiste",
    "іскра": "l’étincelle", "дуб": "le chêne", "перехрестя доріг": "la croisée des chemins",
    "мушля з перлиною": "le coquillage et sa perle", "сонце на сцені": "le soleil sur scène",
    "майстерня": "l’atelier", "міст": "le pont", "глибокий колодязь": "le puits profond",
    "стріла в небо": "la flèche vers le ciel", "гора": "la montagne", "мережа зірок": "le réseau d’étoiles",
    "океан": "l’océan",
    "вогнище": "le feu de camp", "родючий ґрунт": "la terre fertile", "вітер": "le vent", "глибока річка": "la rivière profonde",
    "коріння": "les racines", "висока крона": "la haute couronne", "капітан": "la barre du navire", "танець удвох": "la danse à deux",
    "лінза": "la lentille", "чаша": "le bol", "відро з ручкою": "le seau et son anse", "локомотив": "la locomotive",
    "гойдалка": "la balançoire", "зоряне небо": "le ciel étoilé",
    "порожня клітинка": "la case vide", "єдиний голос": "la voix unique", "двоє господарів": "les deux hôtes",
    "замкнене коло": "le cercle fermé", "камертон": "le diapason", "кермо": "le gouvernail",
    "натягнутий лук": "l’arc bandé", "осередок сил": "le foyer des forces", "острів": "l’île",
    "повітряний змій": "le cerf-volant", "стрілка компаса": "l’aiguille de la boussole", "чотири вітри": "les quatre vents",
}

# Les lignes propres aux piliers (chart_base : « pillar=… »)
SIGN_THEME = {
    "Ari": "courage, initiative et envie d’ouvrir la voie",
    "Tau": "stabilité, sensualité et sécurité matérielle",
    "Gem": "pensée, parole, curiosité et mouvement",
    "Can": "sentiments, famille, soin et sécurité",
    "Leo": "expression de soi, création, dignité et générosité",
    "Vir": "analyse, utilité, ordre et amélioration",
    "Lib": "relations, harmonie, justice et beauté",
    "Sco": "profondeur, passion, force et changement",
    "Sag": "quête de sens, liberté, confiance et regard large",
    "Cap": "responsabilité, buts, discipline et réussites",
    "Aqu": "indépendance, originalité, idées et communauté",
    "Pis": "sensibilité, imagination, compassion et vie spirituelle",
}
ANGLE_ON = {"Ascendant": "sur l’Ascendant", "Descendant": "sur le Descendant", "Medium_Coeli": "sur le MC", "Imum_Coeli": "sur l’IC"}
P_STELLIUM = "un stellium {loc} ({theme})"
P_STELLIUM_HOUSE = "un stellium en maison {nth}"
P_ANGLE = "{name} {on} ({core})"
P_RULER = "le maître du thème, {name}, en maison {nth}"
P_DOMINANT = "la planète dominante, {name} ({core})"
P_SHAPE_HANDLE = "{shape}, avec {name} pour anse"
P_CROSS = "une grande croix"
P_TSQUARE = "un carré en T avec {name} au sommet"
P_GTRINE = "un grand trigone ({theme})"
P_KITE = "un cerf-volant tenu par {names}"
P_YOD = "un yod avec {name} au sommet"
P_RECEPTION = "une réception mutuelle entre {a} et {b}"
P_TIGHT = "{exact} entre {a} et {b}"
TIGHT_EXACT = {"conjunction": "une conjonction exacte", "sextile": "un sextile exact", "square": "un carré exact",
               "trine": "un trigone exact", "opposition": "une opposition exacte"}
P_ELEMENT = "une majorité de {element}"
P_ELEMENT_MISSING = "aucune planète de {element}"
P_SINGLETON = "{name}, unique planète de {element}"
P_UNASPECTED = "{name} sans aspect"

# La même image plusieurs fois : un seul pilier (chart_base.join_pillars)
J_STELLIUM = "des stelliums {places}"
J_STELLIUM_HOUSE = "des stelliums en maisons {nths}"
J_TSQUARE = "des carrés en T avec {names} au sommet"
J_TSQUARE_SAME = "{n} carrés en T avec {name} au sommet"
J_YOD = "des yods avec {names} au sommet"
J_YOD_SAME = "{n} yods avec {name} au sommet"
J_GTRINE = "{n} grands trigones ({themes})"
J_KITE = "{n} cerfs-volants tenus par {names}"
