"""« Progressions » en français (02.01.2027) : les mêmes tables que texts_progressions.py et texts_progressions_es.py, avec les
mêmes clés et la même forme, écrites de nouveau en français (et non traduites à la machine) avec la voix de
.claude/skills/natal-texts-voice. Vouvoiement, guillemets « … » ; sur la personne qui lit, sans genre grammatical.

Manière pratique. Les conseils sont globaux — pour les années que dure une position : une habitude, un but, une règle
fixe. Un conseil pour un changement à venir n’apparaît que lorsqu’il reste moins d’un an. Les conseils commencent par une
majuscule et finissent par un point.
"""

TITLE = "Progressions"
OVERVIEW_LABEL = "Date et résumé"
LEAD = "Votre thème natal, avancé d’un jour par année de vie."
BUTTON = "Calculer les progressions"
SPINNER = "Calcul des progressions..."
DAY_LABEL = "Progressions pour le"
DAY_HELP = "Le thème progressé pour cette date : un jour après votre naissance correspond à une année de votre vie."
EMPTY = (f"Choisissez une date et cliquez sur « {BUTTON} ». Les parties — la Lune progressée et les changements de signe — "
         "apparaîtront dans le panneau de gauche.")
WHEEL_TAB = "Double roue"
DAYS_AFTER = "{days} après"
SAME_DAY = "le jour même de"
WHEEL_NOTE = "La roue intérieure est votre thème natal ; la roue extérieure, le thème progressé pour le {date}."
MOON_TAB = "Lune progressée"
INGRESS_TAB = "Changements de signe"

INTRO = ("Les progressions sont votre thème natal avancé d’un jour par année de vie. Pour le {day}, nous prenons le ciel du {eph}, "
         "{days} votre naissance. Un tel thème change lentement : il montre donc l’état d’esprit et les tâches de plusieurs "
         "années, et non les événements d’un seul jour. La Lune est la plus rapide, et c’est pourquoi il est bon de commencer par "
         "elle.")
ACCURACY = ("Le thème progressé est calculé par une bibliothèque astronomique selon la règle « un jour pour une année » (une année "
            "compte 365,24219 jours). La maison de la Lune progressée se compte d’après les maisons de votre thème natal. Les dates "
            "des changements sont précises à un jour près.")

# --- La Lune progressée --------------------------------------------------------------------------------------------
MOON_INTRO = ("La Lune progressée est la plus rapide : environ 12–15° par an. Elle montre ce dont vous avez besoin sur le plan "
              "affectif durant ces années précises, et change de signe à peu près tous les deux ans et demi.")
MOON_SIGN_TITLE = "Lune progressée {loc}"
MOON_SIGN_FACT = "Depuis le {since}, votre Lune progressée est en {inst}, et vers le {until} elle passera en {next_acc}."
MOON_SIGN_FACT_OPEN = "Depuis le {since}, votre Lune progressée est en {inst}."
MOON_SIGN_FACT_BIRTH = ("Depuis votre naissance, votre Lune progressée est en {inst}, et vers le {until} elle passera en {next_acc}.")
MOON_SIGN_STEP_LABEL = "Lune {loc}, jusqu’au {until}"
MOON_SIGN_STEP_LABEL_OPEN = "Lune {loc}"

# Ce que cherche la Lune dans le signe (deux phrases) et un conseil pour ces années.
MOON_SIGN = {
    "Ari": ("Le Bélier cherche le mouvement et l’indépendance : vous pouvez donc vouloir agir plus vite et décider sans demander "
            "conseil. Ainsi, commencer du neuf vous coûte moins, et la patience pour les tâches lentes peut manquer.",
            "Fixez-vous pour ces deux ans un but personnel à votre portée, et faites chaque mois un pas visible vers lui."),
    "Tau": ("Le Taureau cherche la stabilité et les résultats concrets : une vie prévisible et confortable peut donc compter davantage "
            "pour vous. Ainsi, il vous est plus facile de ménager votre énergie et de mener les choses jusqu’au bout.",
            "Prenez une habitude hebdomadaire qui apaise votre corps — une promenade, un sommeil sans hâte ou une cuisine lente — et "
            "gardez-la tout ce temps."),
    "Gem": ("Les Gémeaux cherchent les savoirs nouveaux et la conversation : vous pouvez donc vouloir parler, lire et vous déplacer "
            "plus souvent. Ainsi, vos pensées vont plus vite, et l’attention se disperse aussi plus facilement.",
            "Choisissez un sujet à apprendre durant ces années et réservez-lui un moment fixe chaque semaine."),
    "Can": ("Le Cancer cherche la sécurité et la proximité : un lieu accueillant et des personnes sur qui compter peuvent donc importer "
            "davantage. Ainsi, le foyer et les liens proches vous donnent plus de force que d’habitude.",
            "Créez un rituel de repos à la maison, comme une soirée sans projets ou un repas avec des proches, et protégez-le chaque "
            "semaine."),
    "Leo": ("Le Lion cherche la reconnaissance et la joie : vous pouvez donc vouloir créer, vous montrer et recevoir une réponse "
            "sincère. Ainsi, il vous est plus facile de vous exprimer, et l’indifférence des autres peut blesser davantage.",
            "Commencez une activité créative rien que pour vous — dessin, musique ou danse — et montrez le résultat à d’autres "
            "personnes tous les quelques mois."),
    "Vir": ("La Vierge cherche l’ordre et l’utilité : mettre en ordre vos habitudes, votre travail et votre santé peut donc compter "
            "davantage. Ainsi, les petites améliorations se voient beaucoup, et vous pouvez aussi exiger plus de vous.",
            "Choisissez une habitude utile à votre santé ou à votre travail, installez-la peu à peu et notez une fois par mois ce que "
            "vous avez déjà réussi."),
    "Lib": ("La Balance cherche l’équilibre et les accords justes : des relations équitables et calmes peuvent donc importer "
            "davantage. Ainsi, il vous est plus facile de remarquer où vous donnez plus que vous ne recevez et d’en parler "
            "calmement.",
            "Prenez pour règle de convenir à l’avance des tâches partagées, et vérifiez une fois par mois si les obligations de vos "
            "relations sont réparties à égalité."),
    "Sco": ("Le Scorpion cherche la profondeur et la sincérité : les conversations en surface peuvent donc moins vous satisfaire, et des "
            "sentiments forts peuvent apparaître. Ainsi, il vous est plus facile de laisser partir ce qui a fait son temps et de faire "
            "confiance à ceux qui sont vraiment à vos côtés.",
            "Tenez un journal des émotions : notez une fois par semaine l’émotion la plus forte et sa cause, puis relisez vos notes "
            "après quelques mois."),
    "Sag": ("Le Sagittaire cherche du sens et de l’espace : vous pouvez donc vouloir voyager, étudier et regarder votre vie avec plus de "
            "hauteur. Ainsi, il vous est plus facile de trouver un but nouveau, et la routine peut peser davantage.",
            "Fixez-vous pour ces années un grand but lié aux études ou aux voyages, et faites un plan avec des étapes tous les six mois."),
    "Cap": ("Le Capricorne cherche la solidité et les résultats : prendre des responsabilités et construire à long terme peut donc "
            "compter davantage. Ainsi, la constance vous vient plus facilement, et le repos s’oublie facilement aussi.",
            "Fixez-vous un but de vie ou de métier pour deux ans, divisez-le en étapes et vérifiez vos progrès chaque mois ; prévoyez le "
            "repos comme vous prévoyez le travail."),
    "Aqu": ("Le Verseau cherche la liberté et les esprits proches : vous pouvez donc vouloir changer votre façon de vivre et être parmi "
            "des gens qui partagent vos idées. Ainsi, il vous est plus facile d’essayer du neuf, et les restrictions peuvent vous irriter "
            "davantage.",
            "Rejoignez une communauté ou un projet où l’on partage vos idées, et participez-y régulièrement, au moins une fois par mois."),
    "Pis": ("Les Poissons cherchent le calme et la compassion : du temps pour la solitude, les rêves et la création peut donc compter "
            "davantage. Ainsi, votre sensibilité grandit, et le bruit et la hâte peuvent vous fatiguer plus tôt.",
            "Installez chaque jour une pause de silence de 15–20 minutes, comme une promenade, de la musique ou une méditation, et "
            "gardez-la tout ce temps."),
}
# Le lien avec le signe de la Lune natale (éléments d’après les signes de la bibliothèque)
MOON_SAME_SIGN = ("Votre Lune natale est aussi {loc} : ces besoins vous sont donc familiers depuis l’enfance, et ils se font maintenant "
                  "entendre plus fort.")
MOON_SAME_ELEMENT = ("Dans votre thème natal, la Lune est {loc}, un signe de {element} elle aussi : le nouvel état d’esprit ne heurte donc "
                     "pas l’habituel, il le complète.")
MOON_FRIENDLY = ("Dans votre thème natal, la Lune est {loc}, et ces signes vont bien de pair : le nouvel état d’esprit s’accorde donc "
                 "facilement avec l’habituel.")
MOON_OTHER = ("Dans votre thème natal, la Lune est {loc} : le nouvel état d’esprit diffère donc de l’habituel, et il faut du temps pour s’y "
              "faire.")
ELEMENT_LOC = {"Fire": "feu", "Earth": "terre", "Air": "air", "Water": "eau"}

MOON_HOUSE_TITLE = "Lune progressée en maison {h}"
MOON_HOUSE_FACT = "Depuis le {since}, votre Lune progressée traverse votre maison {h}, et vers le {until} elle passera en maison {nxt}."
MOON_HOUSE_FACT_OPEN = "Depuis le {since}, votre Lune progressée traverse votre maison {h}."
MOON_HOUSE_FACT_BIRTH = ("Depuis votre naissance, votre Lune progressée traverse votre maison {h}, et vers le {until} elle passera en "
                         "maison {nxt}.")
MOON_SIGN_IN_HOUSE = "La Lune {loc} y ajoute {need}."
MOON_HOUSE_STEP_LABEL = "Lune en maison {h}, jusqu’au {until}"
MOON_HOUSE_STEP_LABEL_OPEN = "Lune en maison {h}"
# Ce que la Lune dans un signe ajoute à la maison (suite de « La Lune en Balance y ajoute … »)
SIGN_NEED = {
    "Ari": "l’envie d’agir par vous-même et sans attendre",
    "Tau": "le besoin de stabilité et de résultats concrets",
    "Gem": "la curiosité et l’envie de parler de tout",
    "Can": "le besoin de chaleur et de protection",
    "Leo": "l’envie qu’on vous voie et qu’on vous apprécie vraiment",
    "Vir": "le besoin d’ordre et d’un travail utile",
    "Lib": "le besoin de relations d’égal à égal et d’accords sincères",
    "Sco": "le besoin de profondeur et d’une confiance entière",
    "Sag": "l’envie d’espace, de mouvement et d’un sens nouveau",
    "Cap": "le besoin de solidité et de projets à long terme",
    "Aqu": "le besoin de liberté et d’esprits proches",
    "Pis": "le besoin de calme, de compassion et d’imagination",
}
# Ce que signifie la maison pour la Lune progressée (deux phrases) et un conseil pour tout le temps dans la maison.
MOON_HOUSE = {
    1: ("Cette maison parle de vous : de votre allure, de votre façon d’être et de vos premiers pas. En ce moment, l’appui affectif vient "
        "du fait d’être vous, et vous pouvez donc vouloir renouveler votre image, vos habitudes ou votre façon d’aborder les gens.",
        "Choisissez un changement en vous que vous voulez ancrer durant ces années — un rythme, un style ou un savoir-faire — et notez "
        "chaque mois comment il prend racine."),
    2: ("Cette maison parle de l’argent, de vos biens et de la valeur que vous vous donnez. En ce moment, votre tranquillité peut dépendre "
        "de la stabilité de vos finances, et il vous est donc plus facile de mettre de l’ordre dans vos dépenses et de remarquer ce que "
        "vous faites le mieux.",
        "Faites chaque mois le point sur vos revenus et vos dépenses, et fixez-vous un but d’argent pour ces années, comme une réserve "
        "qui couvre quelques mois de vie."),
    3: ("Cette maison parle de la communication, des études et de votre entourage. En ce moment, les conversations et les savoirs nouveaux "
        "peuvent vous manquer, et il vous est donc plus facile d’étudier, d’écrire et de créer des liens près de chez vous.",
        "Choisissez un cours court ou un sujet à étudier par vous-même, et donnez-lui du temps régulièrement, au moins deux fois par "
        "semaine."),
    4: ("Cette maison parle du foyer, des racines et de la paix intérieure. En ce moment, l’appui affectif vient de votre propre espace, et "
        "vous pouvez donc vouloir rendre votre logement plus confortable, y passer plus de temps ou mieux connaître l’histoire de votre "
        "famille.",
        "Faites un plan pour améliorer votre logement durant ces années, et réalisez-en une partie chaque mois."),
    5: ("Cette maison parle de la création, de la joie et des loisirs. En ce moment, ce qui vous donne du plaisir peut vous manquer, et il "
        "vous est donc plus facile de revenir à un loisir, de créer et de ne pas avoir honte de votre propre joie.",
        "Installez une activité régulière pour le seul plaisir, comme un loisir créatif, et réservez-lui du temps chaque semaine."),
    6: ("Cette maison parle du travail quotidien, des habitudes et de la santé. En ce moment, votre tranquillité peut dépendre de journées "
        "bien organisées, et il vous est donc plus facile de changer vos horaires et de prendre soin de votre corps.",
        "Installez une habitude pour votre santé — mouvement, sommeil ou alimentation — et gardez-la tout ce temps, en notant le résultat "
        "une fois par mois."),
    7: ("Cette maison parle de la collaboration et des relations à deux. En ce moment, il peut importer tout particulièrement de savoir qui "
        "est à vos côtés. Il vous est donc plus facile de créer des alliances et de trouver des accords, et la solitude peut aussi se "
        "sentir davantage.",
        "Passez une fois par mois une soirée avec une personne qui compte pour vous, dans la vie ou au travail, et parlez de vos projets "
        "communs."),
    8: ("Cette maison parle des changements profonds, de la confiance et des ressources partagées. En ce moment, des émotions fortes peuvent "
        "apparaître, et il vous est donc plus facile de laisser partir ce qui a fait son temps et de regarder vos peurs en face.",
        "Tous les quelques mois, voyez de quoi vous pouvez vous défaire — habitudes, objets ou engagements — et laissez-en partir un à la "
        "fois."),
    9: ("Cette maison parle des voyages, des études et de votre vision de la vie. En ce moment, les expériences nouvelles et le sens peuvent "
        "vous manquer, et il vous est donc plus facile de partir en voyage, de commencer des études sérieuses ou de repenser vos "
        "convictions.",
        "Fixez-vous pour ces années un but lié aux études ou aux voyages, et faites un pas vers lui chaque mois."),
    10: ("Cette maison parle de la carrière, de la position et des buts de vie. En ce moment, les réussites et la reconnaissance touchent vos "
         "sentiments, et il vous est donc plus facile de prendre des responsabilités et d’avancer dans votre métier.",
         "Formulez un but professionnel pour ces années, et vérifiez une fois par trimestre le chemin déjà parcouru."),
    11: ("Cette maison parle des amitiés, des communautés et des projets d’avenir. En ce moment, c’est là que vous cherchez un appui affectif, "
         "et les personnes qui partagent vos buts peuvent donc devenir plus proches.",
         "Écrivez un but pour les deux prochaines années, et passez régulièrement du temps, au moins une fois par mois, avec des gens qui "
         "partagent vos centres d’intérêt."),
    12: ("Cette maison parle du silence, du repos et de votre vie intérieure. En ce moment, le temps à part peut vous manquer, et il vous est "
         "donc plus facile de laisser partir l’ancien, de reprendre des forces et de vous écouter.",
         "Réservez un moment fixe à la solitude et à la récupération, au moins une soirée tranquille par semaine, et protégez-le des "
         "autres tâches."),
}

# --- La phase (8 phases de 45°, comme dans la révolution solaire) -----------------------------------------------------------
PHASE_NAME = ["nouvelle lune", "premier croissant", "premier quartier", "lune gibbeuse", "pleine lune", "lune disséminante",
              "dernier quartier", "lune balsamique"]
PHASE_GEN = ["de nouvelle lune", "de premier croissant", "de premier quartier", "de lune gibbeuse", "de pleine lune",
             "de lune disséminante", "de dernier quartier", "de lune balsamique"]
PHASE_TITLE = "Phase de la Lune progressée : {name}"
PHASE_FACT = ("L’angle entre le Soleil et la Lune progressés est maintenant de {angle}° : c’est la phase {gen}, qui va du {since} au "
              "{until}.")
PHASE_FACT_OPEN = ("L’angle entre le Soleil et la Lune progressés est maintenant de {angle}° : c’est la phase {gen}, qui dure depuis le "
                   "{since}.")
PHASE_FACT_BIRTH = ("L’angle entre le Soleil et la Lune progressés est maintenant de {angle}° : c’est la phase {gen}, celle de votre "
                    "naissance, et elle dure jusqu’au {until}.")
PHASE_CYCLE = ("Un cycle complet de phases dure environ 30 ans, et celui-ci a commencé par une nouvelle lune progressée vers le {start}.")
PHASE_CYCLE_BIRTH = ("Un cycle complet de phases dure environ 30 ans, et la première nouvelle lune progressée de votre vie viendra vers le "
                     "{next}.")
PHASE_CYCLE_BIRTH_PAST = "Un cycle complet de phases dure environ 30 ans, et celui-ci a commencé avant votre naissance."
PHASE_NEXT = "Vers le {until} commencera la phase {gen}."
PHASE_STEP_LABEL = "Phase {gen}, jusqu’au {until}"
PHASE_STEP_LABEL_OPEN = "Phase {gen}"
# Le sens de la phase pour ces années (deux phrases) et un conseil.
PHASE = [
    ("Ainsi commence un cycle nouveau : les vieux buts perdent de leur force, et les nouveaux prennent à peine forme. Ces années sont donc "
     "bonnes pour essayer des choses différentes et écouter les désirs nouveaux.",
     "Écrivez ce que vous aimeriez commencer dans les prochaines années, et revoyez la liste tous les six mois pour garder ce qui vous "
     "intéresse encore."),
    ("Ainsi, les projets nouveaux passent leur première épreuve face aux vieilles habitudes et aux doutes. Ces années sont donc bonnes pour "
     "protéger le nouveau et y travailler régulièrement, sans attendre de résultats rapides.",
     "Réservez chaque semaine un moment fixe à une chose commencée ces dernières années, et ne l’annulez pas pour des riens."),
    ("Ainsi vient le moment d’agir avec décision : vos projets doivent prendre forme, et les vieilles habitudes peuvent vous freiner. Ces "
     "années sont donc bonnes pour prendre des décisions et poser les bases du nouveau.",
     "Fixez-vous un but pour ces années, divisez-le en étapes et terminez-en au moins une chaque mois."),
    ("Ainsi, ce que vous avez fait demande des retouches : on voit déjà ce qui a marché et ce qui reste à polir. Ces années sont donc bonnes "
     "pour apprendre, affiner votre savoir-faire et vous préparer aux résultats.",
     "Une fois par trimestre, évaluez ce qui marche déjà dans votre projet principal et ce qui ne marche pas, et choisissez une chose à "
     "améliorer."),
    ("Ainsi, on voit où ont mené les efforts des dernières années, et les relations avec les gens passent au premier plan. Ces années "
     "apportent donc de la clarté : il est plus facile de comprendre ce qui a réussi ou non.",
     "Faites tous les six mois le bilan de ce que vous avez atteint, et notez ce qui compte maintenant le plus pour vous."),
    ("Ainsi vient le moment de partager votre expérience : ce que vous avez appris peut servir à d’autres. Ces années sont donc bonnes pour "
     "enseigner, raconter et transmettre ce que vous avez fait.",
     "Choisissez une façon de partager régulièrement vos connaissances, comme le mentorat, un blog ou des conférences, et faites-le au "
     "moins une fois par mois."),
    ("Ainsi, les vieux buts peuvent perdre leur sens, et votre façon de voir les choses peut changer. Ces années sont donc bonnes pour "
     "repenser vos priorités et vous libérer de ce qui ne convient plus.",
     "Revoyez tous les six mois vos engagements et vos habitudes, et laissez-en un qui ne correspond plus à vos buts."),
    ("Ainsi, le cycle touche à sa fin : ce sont des années de bilan, de repos et de préparation tranquille. Il est donc plus facile de "
     "laisser partir le passé, tandis que les projets nouveaux mûrissent au-dedans.",
     "Réservez un moment fixe au repos et à la réflexion, et notez les idées qui viennent : elles vous serviront au début du cycle "
     "nouveau."),
]

# --- Changements de signe ------------------------------------------------------------------------------------------------
INGRESS_INTRO = ("Dans les progressions, le Soleil avance d’environ 1° par an : il change donc de signe une fois tous les 30 ans. Mercure et "
                 "Vénus avancent de façon irrégulière, et Mars et les planètes lentes, plus lentement encore. C’est pourquoi chaque "
                 "changement de signe est un fond pour de nombreuses années.")
PROG = {"Sun": "Soleil progressé", "Mercury": "Mercure progressé", "Venus": "Vénus progressée", "Mars": "Mars progressé",
        "Jupiter": "Jupiter progressé", "Saturn": "Saturne progressé", "Uranus": "Uranus progressé",
        "Neptune": "Neptune progressé", "Pluto": "Pluton progressé"}
YOUR = {"Sun": "votre", "Venus": "votre"}                   # les autres — aussi « votre »
PAST_GO = {"Sun": "est passé", "Venus": "est passée"}       # les autres — « est passé »
PAST_BACK = {"Sun": "est revenu", "Venus": "est revenue"}   # les autres — « est revenu »
ING_TITLE = "{planet} {loc} à partir du {date}"
ING_PAST = "Vers le {date}, {your} {prog} {go} {old} {new}"
ING_PAST_BACK = "Vers le {date}, à cause de son mouvement rétrograde, {your} {prog} {back} {old} {new}"
ING_UNTIL = " et y reste jusqu’au {until}."
ING_STAYS = "pour ne plus changer de signe durant les 100 ans qui suivent votre naissance."
ING_FUTURE = "Vers le {date}, votre {prog} passera {old} {new}."
ING_FUTURE_BACK = "Vers le {date}, à cause de son mouvement rétrograde, votre {prog} reviendra {old} {new}."
ING_NOW = "C’est pourquoi, désormais, {phrase}."
ING_THEN = "Après ce changement, {phrase}."
ING_THEN_BACK = "Après ce retour, {phrase}."
ING_STEP_LABEL = "{planet} {loc}, jusqu’au {until}"
ING_STEP_LABEL_OPEN = "{planet} {loc}"
ING_STEP_LABEL_SOON = "{planet} {loc}, à partir du {date}"
NO_CHANGE = ("Durant les 100 ans qui suivent votre naissance, {names} ne {it} pas de signe : dans les progressions, {moves} très "
             "lentement.")
NO_CHANGE_TITLE = "Sans changement de signe"
TABLE_TITLE = "Tous les changements de signe en 100 ans"
TABLE_LINE = "{date} ({age}) — {planet} : {old} {new}{mark}"
TABLE_AHEAD = " — encore à venir"
TABLE_BACK = " (rétrograde)"
NONE_AT_ALL = "Durant les 100 ans qui suivent votre naissance, aucune planète progressée ne change de signe."

GIST = {
    "Sun": "Le Soleil montre vers quoi vous dirigez votre force vitale.",
    "Mercury": "Mercure montre comment vous pensez et parlez.",
    "Venus": "Vénus montre ce que vous savourez et ce que vous attendez de vos proches.",
    "Mars": "Mars montre comment vous agissez et ce que vous poursuivez.",
    "Jupiter": "Jupiter montre où vous cherchez la croissance et le sens.",
    "Saturn": "Saturne montre où vous apprenez à prendre des responsabilités.",
    "Uranus": "Uranus montre où vous avez besoin de liberté et de renouveau.",
    "Neptune": "Neptune montre de quoi vous rêvez et où vous cherchez l’inspiration.",
    "Pluto": "Pluton montre où se font les changements profonds de votre vie.",
}
# Ce qui change avec le nouveau signe (suite de « C’est pourquoi, désormais, … » / « Après ce changement, … ») et un conseil.
PLANET_SIGN = {
    "Sun": {
        "Ari": ("l’audace et votre propre initiative passent au premier plan, et vous avez moins envie d’attendre une permission",
                "Fixez-vous un grand but personnel, et choisissez chaque année un pas audacieux vers lui."),
        "Tau": ("la stabilité, le calme du corps et les résultats concrets passent au premier plan, et la hâte vous fatigue plus tôt",
                "Créez un rythme stable avec du temps pour le travail et pour le repos, et revoyez-le une fois par an."),
        "Gem": ("la curiosité, les études et la conversation passent au premier plan, et la monotonie vous fatigue plus tôt",
                "Faites de l’apprentissage une part fixe de votre vie : maîtrisez chaque année un savoir-faire ou un sujet nouveau."),
        "Can": ("le foyer, les proches et le sentiment de sécurité passent au premier plan, et un appui solide compte plus que les "
                "impressions nouvelles",
                "Nommez un lieu ou une habitude où vous reprenez des forces, et gardez-lui du temps même dans les semaines chargées."),
        "Leo": ("la création, la générosité et l’envie d’être en vue passent au premier plan, et une vie sans joie semble vide",
                "Trouvez une activité où vous exprimer, et montrez-en le résultat aux gens chaque année."),
        "Vir": ("l’utilité, le savoir-faire et le soin de votre santé passent au premier plan, et le désordre vous gêne davantage",
                "Choisissez un métier ou un savoir-faire à maîtriser, et travaillez-y chaque semaine."),
        "Lib": ("les relations, la coopération et l’harmonie passent au premier plan, et les décisions viennent plus facilement à plusieurs",
                "Prenez l’habitude de parler régulièrement et sincèrement, avec ceux qui vivent ou travaillent avec vous, de ce qui compte."),
        "Sco": ("la profondeur, la confiance et la force intérieure passent au premier plan, et la surface ne vous suffit plus",
                "Une fois par an, voyez ce qui a fait son temps dans votre vie, et laissez partir une chose en conscience."),
        "Sag": ("la recherche de sens, les voyages et un regard plus large sur le monde passent au premier plan, et les limites étroites "
                "pèsent davantage",
                "Fixez-vous un but lié aux voyages ou aux études, et faites chaque année un grand pas vers lui."),
        "Cap": ("la responsabilité, les réussites et les projets à long terme passent au premier plan, et les résultats comptent plus que les "
                "compliments",
                "Faites un plan pour plusieurs années, et vérifiez une fois par an ce qui s’est déjà réalisé."),
        "Aqu": ("la liberté, les idées neuves et les esprits proches passent au premier plan, et les règles des autres pèsent davantage",
                "Trouvez une communauté ou un projet où vos idées sont utiles, et participez-y régulièrement."),
        "Pis": ("la compassion, l’imagination et la quête spirituelle passent au premier plan, et votre besoin de calme grandit",
                "Commencez une pratique régulière qui vous nourrit — création, bénévolat ou méditation — et gardez-lui du temps chaque "
                "semaine."),
    },
    "Mercury": {
        "Ari": ("vous pensez et parlez plus vite et plus directement, et vous décidez sans longues hésitations",
                "Prenez l’habitude de faire une courte pause et de vérifier les faits avant une réponse importante."),
        "Tau": ("vous pensez plus lentement et plus à fond, et le savoir pratique vous reste mieux que la théorie",
                "Maîtrisez chaque année un savoir-faire pratique qui donne un résultat concret."),
        "Gem": ("vos pensées deviennent plus vives et vos intérêts plus larges : vous voulez savoir et discuter beaucoup de choses "
                "différentes",
                "Tenez un carnet d’idées, et choisissez-en une par mois pour la développer."),
        "Can": ("vous pensez davantage avec le cœur, et les souvenirs et les sentiments pèsent plus dans vos décisions",
                "Tenez un journal et écrivez-y au moins une fois par semaine, pour séparer les sentiments des faits."),
        "Leo": ("votre façon de parler devient plus assurée et plus personnelle : vous voulez non seulement expliquer votre idée, mais aussi "
                "qu’on vous écoute",
                "Au moins tous les quelques mois, parlez de ce que vous faites à des gens qui ne vous connaissent pas encore."),
        "Vir": ("votre pensée devient plus précise et plus attentive aux détails, et le désordre dans vos idées et vos tâches vous gêne "
                "davantage",
                "Installez une planification hebdomadaire : notez à la fin de chaque semaine les tâches principales de la suivante."),
        "Lib": ("il vous est plus facile de voir plusieurs points de vue et de trouver des accords, et les décisions peuvent aussi prendre "
                "plus de temps",
                "Avant une décision importante, prenez l’habitude d’écrire les arguments pour et contre et d’en parler avec une personne de "
                "confiance."),
        "Sco": ("votre pensée devient plus profonde et plus pénétrante, et les explications simples ne vous suffisent plus",
                "Choisissez un sujet à explorer à fond, et donnez-lui un moment fixe chaque semaine."),
        "Sag": ("vos pensées vont vers les grandes idées, les études et d’autres cultures, et les petits détails vous intéressent moins",
                "Donnez-vous pour but d’apprendre une langue ou une matière, et travaillez-y régulièrement."),
        "Cap": ("votre pensée devient plus pratique et tournée vers les buts, et vos paroles, plus mesurées",
                "Faites un plan d’études ou de progression professionnelle pour plusieurs années, et revoyez-le une fois par trimestre."),
        "Aqu": ("votre pensée devient plus indépendante et plus audacieuse, et les idées peu courantes viennent plus facilement",
                "Échangez régulièrement des idées avec des gens d’autres domaines ou d’un autre avis, par exemple dans un club ou une "
                "communauté."),
        "Pis": ("votre pensée devient plus imagée et plus intuitive, et la logique cède parfois la place au sentiment",
                "Prenez l’habitude de noter les idées sur le moment, et relisez-les une fois par semaine avec un regard calme."),
    },
    "Venus": {
        "Ari": ("vous cherchez dans les relations plus de passion et de sincérité, et les expériences nouvelles vous donnent de la joie",
                "Offrez-vous chaque mois une aventure nouvelle : un lieu, une activité ou une personne à connaître."),
        "Tau": ("vous savourez le calme, le confort et les plaisirs du corps, et vous appréciez la solidité dans les relations",
                "Installez un rituel de plaisir régulier, comme une promenade dans la nature ou le soin de votre corps, et protégez-le chaque "
                "semaine."),
        "Gem": ("vous savourez la conversation légère, les rencontres et la variété, et il importe que les relations restent intéressantes",
                "Au moins une fois par mois, découvrez des lieux et des activités avec des amis ou des proches."),
        "Can": ("vous savourez l’attention, le confort et la proximité, et l’essentiel dans les relations est de sentir de la sécurité",
                "Créez avec vos proches une tradition durable, comme un repas ou une conversation chaque semaine."),
        "Leo": ("vous savourez les fêtes, la création et la reconnaissance sincère, et vous voulez de l’éclat et de la générosité dans les "
                "relations",
                "Lancez la tradition de fêter vos réussites et celles des autres, même petites, et gardez-la régulièrement."),
        "Vir": ("vous savourez les choses utiles et l’attention pratique, et l’affection se montre plus facilement par des actes que par des "
                "mots",
                "Prenez l’habitude de faire chaque semaine une chose utile pour vous ou pour un proche, et remarquez son effet sur votre "
                "humeur."),
        "Lib": ("vous savourez l’harmonie, la beauté et les relations d’égal à égal, et la grossièreté ou l’injustice blessent davantage",
                "Mettez régulièrement plus de beauté dans vos journées — fleurs, musique, art — et allez une fois par mois à une exposition ou "
                "à un concert."),
        "Sco": ("vos sentiments deviennent plus profonds et plus forts, et l’essentiel dans les relations est la confiance et la franchise",
                "Prenez l’habitude de parler ouvertement une fois par mois avec un proche de ce qui vous réjouit et de ce qui vous inquiète."),
        "Sag": ("vous savourez les voyages, la liberté et les découvertes partagées, et les relations ont besoin d’espace pour grandir",
                "Prévoyez chaque année au moins un voyage ou une autre grande expérience nouvelle."),
        "Cap": ("vous appréciez dans les relations la solidité et les intentions sérieuses, et la joie vient des réussites et de la qualité",
                "Fixez-vous chaque année un but qui rende votre vie plus agréable pour longtemps, comme améliorer votre logement, et avancez "
                "vers lui pas à pas."),
        "Aqu": ("vous savourez l’amitié, la liberté et les surprises, et les relations ont besoin d’espace pour l’indépendance",
                "Au moins une fois par mois, passez du temps avec des esprits proches : dans un club, un cours ou une action bénévole."),
        "Pis": ("vos sentiments deviennent plus doux et plus compatissants, et la joie vient de l’art, de la musique et des rêves",
                "Consacrez-vous à l’art ou à la musique rien que pour vous, et donnez-leur du temps chaque semaine."),
    },
    "Mars": {
        "Ari": ("vous agissez plus vite et avec plus de décision, et l’énergie ne manque pas pour les débuts",
                "Installez des entraînements intenses et réguliers, et dirigez chaque année votre énergie vers un but principal."),
        "Tau": ("vous agissez plus lentement et avec plus de ténacité, et les résultats viennent avec la patience",
                "Choisissez un but à long terme qui demande de l’endurance, et faites au moins un pas vers lui chaque semaine."),
        "Gem": ("votre énergie se partage entre beaucoup de tâches, et il est plus facile d’agir par les mots que par la force",
                "Chaque mois, choisissez trois tâches principales au plus et terminez-les avant d’en prendre de nouvelles."),
        "Can": ("vous agissez avec plus de prudence et plus souvent pour vos proches, et votre énergie dépend de votre humeur",
                "Commencez un mouvement qui apaise — natation, promenades ou yoga — et pratiquez-le régulièrement."),
        "Leo": ("vous agissez avec plus d’assurance et voulez montrer ce que vous savez faire, et la création et la reconnaissance vous donnent "
                "de l’énergie",
                "Prenez en charge une chose où vous pouvez guider d’autres personnes, et élevez le niveau chaque année."),
        "Vir": ("vous agissez avec plus de précision et de méthode, et il est plus facile de diriger votre énergie vers le travail et les "
                "habitudes utiles",
                "Installez un rythme clair de travail et de repos, tenez-le et revoyez-le une fois par trimestre."),
        "Lib": ("il est plus facile d’agir à plusieurs, et la détermination cède parfois devant l’envie de plaire à tout le monde",
                "Prenez l’habitude de régler les désaccords calmement et sur le moment, sans les remettre."),
        "Sco": ("vous agissez avec concentration et ténacité, et votre force se voit dans l’endurance et la capacité de ne pas abandonner",
                "Choisissez un but difficile pour plusieurs années, et mettez-y votre énergie régulièrement, sans vous disperser."),
        "Sag": ("votre énergie vous porte vers la route, le sport et de nouveaux horizons, et vous voulez agir pour un grand dessein",
                "Fixez-vous un but de sport ou de voyage pour l’année, et préparez-vous-y régulièrement."),
        "Cap": ("vous agissez avec discipline et en pensant au résultat, et votre énergie va à la carrière et aux longs projets",
                "Faites un plan pour l’année avec des étapes claires, vérifiez-le chaque mois et prévoyez le repos de la même façon."),
        "Aqu": ("vous agissez avec plus d’indépendance et de façon moins conventionnelle, et les projets partagés et les idées neuves vous "
                "donnent de l’énergie",
                "Rejoignez une cause ou une initiative partagée, et participez-y régulièrement."),
        "Pis": ("vous agissez avec plus de douceur et plus par inspiration, et l’énergie se dépense plus facilement qu’elle ne revient",
                "Réservez un moment fixe à la récupération — sommeil, eau, promenade tranquille — et prévoyez-le comme vous prévoyez le "
                "travail."),
    },
}
# Dans les progressions, les planètes lentes changent très rarement de signe : le côté général du signe et un conseil.
SIGN_TONE = {
    "Ari": "d’audace et d’initiative", "Tau": "de stabilité et de sens pratique", "Gem": "de curiosité et de souplesse",
    "Can": "d’attention et de sensibilité", "Leo": "d’assurance et de créativité", "Vir": "de précision et d’utilité",
    "Lib": "d’harmonie et de coopération", "Sco": "de profondeur et de force", "Sag": "d’ampleur et de recherche de sens",
    "Cap": "de responsabilité et d’endurance", "Aqu": "de liberté et de renouveau", "Pis": "de compassion et d’imagination",
}
# Suite de « C’est pourquoi, désormais, … » pour les planètes lentes (renvoie à GIST, pour ne pas le répéter)
SLOW_PHRASE = {
    "Jupiter": "cette recherche prend plus {tone}",
    "Saturn": "ces leçons viennent avec plus {tone}",
    "Uranus": "ce besoin prend plus {tone}",
    "Neptune": "vos rêves prennent plus {tone}",
    "Pluto": "ces changements viennent avec plus {tone}",
}
SLOW_STEP = {
    "Ari": "Choisissez chaque année une tâche où prendre l’initiative, et menez-la jusqu’au bout.",
    "Tau": "Créez un rythme stable qui protège votre énergie, et revoyez-le une fois par an.",
    "Gem": "Faites de l’apprentissage une habitude durable : commencez chaque année un sujet nouveau.",
    "Can": "Gardez un moment fixe pour vos proches et votre foyer, au moins une soirée par semaine.",
    "Leo": "Trouvez une activité créative durable, et montrez-en le résultat aux gens chaque année.",
    "Vir": "Installez une habitude utile à votre santé ou à votre travail, et gardez-la pendant des années.",
    "Lib": "Prenez l’habitude de convenir des choses à l’avance, et vérifiez tous les quelques mois si vos relations sont équilibrées.",
    "Sco": "Une fois par an, voyez ce qui a fait son temps dans votre vie, et laissez partir une chose.",
    "Sag": "Fixez-vous un but lointain lié aux études ou aux voyages, et faites un pas vers lui chaque année.",
    "Cap": "Faites un plan pour plusieurs années, et vérifiez une fois par an ce qui s’est déjà réalisé.",
    "Aqu": "Participez régulièrement à une communauté ou à un projet où l’on partage vos idées.",
    "Pis": "Commencez une pratique régulière de silence ou de création, et gardez-lui du temps chaque semaine.",
}

# --- Le résumé du haut ------------------------------------------------------------------------------------------------
TILE_MOON = "Lune progressée"
TILE_HOUSE = "Maison de la Lune"
TILE_PHASE = "Phase"
TILE_NEXT = "Prochain changement de signe"
TILE_TABS = {TILE_MOON: MOON_TAB, TILE_HOUSE: MOON_TAB, TILE_PHASE: MOON_TAB, TILE_NEXT: INGRESS_TAB}
NEXT_TILE = "{planet} : {sign}, {date}"
HOUSE_TILE = "maison {h}"

# --- Sans heure de naissance (notime.py) : seulement le signe de la Lune progressée ------------------------------------------
NOTIME_MOON = ("Sans l’heure exacte de naissance, la Lune progressée n’est connue que de façon approximative : chaque heure inconnue déplace "
               "les dates des progressions d’environ deux semaines. C’est pourquoi on ne montre ici que son signe, sans dates, ni "
               "maison, ni phase.")
NOTIME_IF = "pour une naissance à {time}"
NOTIME_RULE = ("sans heure de naissance — seulement ce qui coïncide au début et à la fin de l’heure possible de naissance")

# --- « Pourquoi ? » ------------------------------------------------------------------------------------------------------
WHY_DATE = "Thème progressé : le ciel du {eph}, {time} UTC"
WHY_MOON = "Lune progressée : {pos}"
WHY_SUN = "Soleil progressé : {pos}"
WHY_NATAL_MOON = "Lune de votre thème natal : {pos}"
WHY_ANGLE = "Angle du Soleil progressé à la Lune : {angle}°"
WHY_PLANET = "{planet} : {natal} dans votre thème natal, {prog} dans le thème progressé"
WHY_RULE_DAY = "un jour après la naissance correspond à une année de vie"
WHY_RULE_HOUSE = "la maison se compte d’après les cuspides de votre thème natal"
WHY_RULE_PHASE = "8 phases de 45° de l’angle du Soleil à la Lune, comme dans la révolution solaire"
WHY_RULE_INGRESS = "la date d’un changement est le premier jour où la planète progressée est déjà dans le nouveau signe"

# Fragments de phrase (minuscule, sans point) — pour le test de ton
FRAGMENT_TABLES = ("SIGN_NEED", "SIGN_TONE", "ELEMENT_LOC", "ING_STAYS", "SLOW_PHRASE", "DAYS_AFTER", "SAME_DAY",
                   "PHASE_NAME", "PHASE_GEN", "PROG", "YOUR", "PAST_GO", "PAST_BACK", "PLANET_SIGN",
                   "WHY_RULE_DAY", "WHY_RULE_HOUSE", "WHY_RULE_PHASE", "WHY_RULE_INGRESS", "NOTIME_IF", "NOTIME_RULE")
