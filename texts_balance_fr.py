"""« Équilibre des éléments » en français (étape 4 de la version française, partie 3, 02.01.2027).

Les mêmes parties que la section ukrainienne (interpret.balance_items et texts_core) et que texts_balance_es : ce qu’est chaque
élément, quelles planètes s’y trouvent, ce que signifie beaucoup, modérément ou peu ; éléments actifs et réceptifs ; modes.
Les clés sont ukrainiennes («вогонь»…, «кардинальний»…) : fr_balance prend donc les mêmes nombres et les mêmes seuils.
« vous », sans accord de genre sur la personne qui lit. Les étiquettes des cartes sont à la fin.
"""

TITLE = "Équilibre des éléments"
INTRO = ("Chaque signe appartient à l’un des quatre éléments. Le nombre de vos dix planètes dans les signes de chaque élément montre "
         "quelle énergie vous vient naturellement, et laquelle mérite d’être ajoutée exprès. L’équilibre parfait n’existe pas : un "
         "élément fort colore votre caractère, et un élément absent indique ce qu’il vaut la peine de nourrir.")

ELEMENT_NAME = {"вогонь": "Feu", "земля": "Terre", "повітря": "Air", "вода": "Eau"}
ITEM_TITLE = "{E} : {n} sur 10"

ELEMENT_ROLE = {
    "вогонь": "Le feu, c’est l’élan et l’envie d’agir : il donne le courage de commencer, la joie du mouvement et la conviction que les "
              "choses iront bien.",
    "земля": "La terre, c’est l’appui concret : le corps, l’argent, les habitudes et un travail dont on peut voir et toucher le "
             "résultat.",
    "повітря": "L’air, c’est la pensée et le lien : la conversation, l’apprentissage, l’échange d’idées et la capacité de regarder une "
               "situation de l’extérieur.",
    "вода": "L’eau, c’est le sentiment : l’empathie, l’intuition, la mémoire du cœur et le besoin de proximité et de sécurité "
            "affective.",
}
PLANETS_ONE = "Une de vos planètes est ici : {planets}."
PLANETS_MANY = "Vos planètes ici : {planets}."
NO_PLANETS = "Vous n’avez pas de planète dans les signes de cet élément."

# 4 planètes ou plus
ELEMENT_STRONG = {
    "вогонь": "Beaucoup de feu : enthousiasme, courage et besoin d’agir. Il vous faut des projets qui vous enflamment, et aussi du temps "
              "pour reprendre des forces.",
    "земля": "Beaucoup de terre : sens pratique, endurance et appui concret. Ce qui vous nourrit le plus, c’est un travail dont le "
             "résultat se voit.",
    "повітря": "Beaucoup d’air : esprit rapide, sociabilité et besoin d’idées. Les pensées s’envolent facilement ; il est donc bon de "
               "revenir parfois au corps et à ce que vous ressentez.",
    "вода": "Beaucoup d’eau : sensibilité, intuition et sentiments profonds. Il vous faut un lieu et un temps où ce que vous ressentez "
            "peut couler librement.",
}
STRONG_STEP = {
    "вогонь": "En pratique : prévoyez des pauses entre les tâches, et terminez au moins une idée commencée avant d’en prendre une "
              "nouvelle.",
    "земля": "En pratique : gardez dans votre semaine une place pour l’imprévu : un chemin nouveau, une rencontre inattendue, un jeu.",
    "повітря": "En pratique : faites chaque jour quelque chose avec les mains ou le corps (marcher, cuisiner, bouger), pour que les "
               "pensées aient où se poser.",
    "вода": "En pratique : après un lieu plein de monde, accordez-vous un temps de silence, et mettez des mots sur ce que vous ressentez : "
            "cela pèse moins.",
}
# 2–3 planètes
ELEMENT_MID = {
    "вогонь": "Vous avez du feu avec mesure : assez d’élan pour commencer et vous enthousiasmer, et il tourne rarement à la hâte.",
    "земля": "Vous avez de la terre avec mesure : vous pouvez vous occuper du concret sans que la routine vous enferme.",
    "повітря": "Vous avez de l’air avec mesure : vous échangez facilement des idées sans vous perdre dans des réflexions sans fin.",
    "вода": "Vous avez de l’eau avec mesure : vous sentez l’humeur des autres et vos propres sentiments sans vous y noyer.",
}
# 0–1 planète
ELEMENT_WEAK = {
    "вогонь": "Il est rare dans votre thème : l’élan et la confiance peuvent avoir besoin de soutien ; le mouvement, la création et les "
              "personnes qui vous inspirent aident.",
    "земля": "Elle est rare dans votre thème : les habitudes, l’argent et le soin du corps peuvent ne pas aller de soi ; quelques rituels "
             "quotidiens simples deviennent votre sol ferme.",
    "повітря": "Il est rare dans votre thème : prendre du recul sur une situation peut vous coûter ; en parler ou écrire ce que vous pensez "
               "aide à y voir clair.",
    "вода": "Elle est rare dans votre thème : il n’est pas toujours facile de reconnaître et de nommer ce que vous ressentez, même si les "
            "sentiments sont tout aussi profonds ; une pause et l’attention au corps aident.",
}
FEED_LINE = "En pratique, voici ce qui nourrit cet élément : {feed}."
ELEMENT_FEED = {
    "вогонь": "le mouvement et le sport, de nouveaux défis, des projets qui vous enflamment et des personnes qui donnent envie d’agir",
    "земля": "des habitudes régulières, le travail manuel, les promenades dans la nature et un suivi simple de l’argent et des tâches",
    "повітря": "les conversations, les livres, l’écriture de vos pensées, l’apprentissage et un regard extérieur sur la situation",
    "вода": "la musique, l’eau, la création, le silence et des personnes avec qui partager ce que vous ressentez",
}

# Actifs (feu + air) et réceptifs (terre + eau)
POLARITY_TITLE = "Éléments actifs et réceptifs"
POLARITY_LINE = ("Éléments actifs (feu et air) : {active} sur 10 ; éléments réceptifs (terre et eau) : {receptive} sur 10.")
POLARITY_TEXT = {
    "active": "Le côté actif domine : il vous est naturel d’agir, de parler et d’aller au-devant des gens et des événements. L’équilibre "
              "vient avec du temps de silence, du repos et l’attention à ce que sent votre corps.",
    "receptive": "Le côté réceptif domine : vous ressentez profondément, vous accumulez de l’expérience et vous agissez quand vous sentez "
                 "un sol ferme. L’équilibre vient avec de petits pas courageux et la capacité de parler pour vous à temps.",
    "equal": "Les côtés actif et réceptif s’équilibrent : vous pouvez agir, et aussi vous arrêter pour sentir ce qui se passe. Voyez "
             "lequel des deux vous manque en ce moment.",
}

# Modes (en ukrainien, «хрести»)
MODALITY_TITLE = "Modes : votre façon d’agir"
MODALITY_NAME = {"кардинальний": "cardinaux", "фіксований": "fixes", "мутабельний": "mutables"}
MODALITY_LINE = "Par mode : cardinaux {кардинальний}, fixes {фіксований}, mutables {мутабельний}."
MODALITY_ROLE = ("Le mode décrit votre façon d’agir : les signes cardinaux commencent, les signes fixes maintiennent et mènent à terme, les "
                 "signes mutables s’adaptent et changent.")
MODALITY_TEXT = {
    "кардинальний": "Les signes cardinaux dominent : commencer et prendre l’initiative vous est facile ; voyez ce qui vous aide à aller "
                    "jusqu’au bout.",
    "фіксований": "Les signes fixes dominent : vous avez de la constance et de la fidélité à vos choix ; vérifiez de temps en temps que les "
                  "anciennes façons vous servent encore.",
    "мутабельний": "Les signes mutables dominent : vous avez de la souplesse et vous vous adaptez facilement ; quelques choses qui ne "
                   "changent jamais évitent de trop vous disperser.",
}
MODALITY_MID = {
    "кардинальний": "Vous avez un peu plus de planètes dans les signes cardinaux : commencer vous est plus facile qu’attendre.",
    "фіксований": "Vous avez un peu plus de planètes dans les signes fixes : la stabilité compte pour vous, et vous appréciez ce qui est déjà "
                  "construit.",
    "мутабельний": "Vous avez un peu plus de planètes dans les signes mutables : vous vous adaptez facilement aux changements et vous voyez "
                   "plusieurs options.",
}
MODALITY_EVEN = ("Les modes sont répartis presque également : vous pouvez commencer, garder le cap et changer de plan.")
MODALITY_WEAK = {
    "кардинальний": "Vous avez peu de planètes dans les signes cardinaux : le premier pas peut donc coûter davantage ; des délais clairs et des "
                    "personnes qui aiment démarrer aident.",
    "фіксований": "Vous avez peu de planètes dans les signes fixes : finir ce qui est commencé et garder des habitudes peut donc coûter "
                  "davantage ; de petits rituels quotidiens aident.",
    "мутабельний": "Vous avez peu de planètes dans les signes mutables : un changement de plan peut donc vous déstabiliser ; une solution de "
                   "rechange préparée à l’avance aide.",
}

# « Pourquoi ? »
WHY_ACTIVE = "Feu et air (actifs)"
WHY_RECEPTIVE = "Terre et eau (réceptifs)"
WHY_MODALITY = "Signes {m}"
RULE_ELEMENTS = ("on compte les 10 planètes selon l’élément de leur signe ; fort veut dire 4 ou plus, faible veut dire 1 ou aucune")
RULE_MODALITY = "on compte les 10 planètes selon le mode de leur signe ; un mode domine avec 5 ou plus"

# Cartes au-dessus du texte (elements_view.elements_html avec labels=CARDS)
CARDS = {
    "name": ELEMENT_NAME,
    "keys": {"вогонь": "action, inspiration, confiance", "земля": "corps, sens pratique, résultats",
             "повітря": "pensées, mots, liens", "вода": "sentiments, intuition, proximité"},
    "of": "sur 10",
    "leading": "domine",
    "quietest": "le moindre",
    "none": "sans planète",
    "active": "Éléments actifs",
    "receptive": "Réceptifs",
    "polarity_note": "feu et air : action et mouvement vers l’extérieur ; terre et eau : ressentir et accumuler",
    "modality": {"кардинальний": "Cardinaux", "фіксований": "Fixes", "мутабельний": "Mutables"},
    "modality_short": {"кардинальний": "commencer", "фіксований": "maintenir", "мутабельний": "s’adapter"},
    "planet": {"Sun": "Soleil", "Moon": "Lune", "Mercury": "Mercure", "Venus": "Vénus", "Mars": "Mars", "Jupiter": "Jupiter",
               "Saturn": "Saturne", "Uranus": "Uranus", "Neptune": "Neptune", "Pluto": "Pluton"},
}

# La note dans « Bases du thème » (texts_base_art.ELEMENT_BALANCE_NOTE)
BALANCE_NOTE = "Vous trouverez la suite à l’étape « Équilibre des éléments »."
BALANCE_QUOTED = "« Équilibre des éléments »"
