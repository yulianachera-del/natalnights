"""Révolution solaire dans la manière pratique, en français (02.01.2027) : les textes de texts_solar_art.py que montre la
lecture, avec les mêmes clés et la même forme que texts_solar_art_es.py.

Le paragraphe d’un aspect est une seule chaîne de causes : où est le point de la révolution solaire et ce qu’il y apporte
(texts_solar_more_fr.SOURCE_TEXT) → à quel de vos points il se lie → « C’est pourquoi, quand {CAUSE}, {EFFECT} » → où cela
se remarque. CAUSE et EFFECT se combinent dans n’importe quelle paire : minuscule, sans point.
"""

SOURCE_ANGLE = {
    "Ascendant": "L’Ascendant de la révolution solaire {loc} donne le style de l’année : vous agissez {style}.",
    "Medium_Coeli": "Le MC de la révolution solaire {loc} montre votre chemin vers les buts de cette année. Vous avancez vers eux {style}.",
}
RESULT = "C’est pourquoi, quand {cause}, {effect}."
CAUSE = {
    "Moon": {"conj": "vous écoutez vos sentiments", "soft": "vous protégez votre calme intérieur",
             "hard": "votre humeur oscille et que vos propres besoins passent après"},
    "Mercury": {"conj": "vous lisez, pensez et parlez beaucoup", "soft": "vous apprenez, questionnez et trouvez des accords",
                "hard": "vos pensées se dispersent ou qu’on vous comprend mal"},
    "Venus": {"conj": "il y a plus de chaleur et de beauté dans votre vie", "soft": "vous vous permettez la joie et la proximité",
              "hard": "vos désirs et vos relations tirent dans des sens différents"},
    "Mars": {"conj": "vous agissez avec décision", "soft": "vous vous mettez à l’ouvrage sans doutes inutiles",
             "hard": "vous vous pressez ou vous laissez prendre dans des disputes"},
    "Jupiter": {"conj": "vous vous ouvrez à de nouvelles possibilités", "soft": "vous saisissez les occasions avec audace", "hard": "vous en prenez trop"},
    "Saturn": {"conj": "vous prenez plus de responsabilité", "soft": "vous agissez avec constance et selon un plan",
               "hard": "vous vous heurtez à des limites ou à des retards"},
    "Ascendant": {"conj": "vous adoptez le nouveau style de l’année", "soft": "vous agissez dans l’esprit de cette année",
                  "hard": "le nouveau style de l’année ne va pas avec votre façon habituelle"},
    "Medium_Coeli": {"conj": "vous prenez un rôle nouveau ou vous fixez un but professionnel",
                     "soft": "vous montrez ouvertement les résultats de votre travail",
                     "hard": "votre travail vous demande autre chose que d’habitude"},
}
EFFECT = {
    "Sun": {"conj": "votre volonté et votre envie de vous montrer passent au premier plan",
            "soft": "il vous est plus facile de vous montrer et de tenir fermement vos choix",
            "hard": "il vous est plus difficile de défendre vos propres choix et de rester vous"},
    "Moon": {"conj": "votre besoin de chaleur, de sécurité et de foyer se remarque tout particulièrement",
             "soft": "vous sentez plus de calme au-dedans et trouvez plus facilement un appui",
             "hard": "il vous est plus difficile de retrouver le calme et de sentir un appui"},
    "Mercury": {"conj": "votre esprit et votre parole deviennent particulièrement vifs",
                "soft": "il vous est plus facile de penser clairement et de trouver les mots justes",
                "hard": "il vous est plus difficile de vous concentrer et de prendre une décision équilibrée"},
    "Venus": {"conj": "l’amour et le sentiment de votre propre valeur prennent une importance particulière",
              "soft": "il vous est plus facile d’aller vers les gens et de vous apprécier",
              "hard": "il vous est plus difficile de comprendre ce que vous voulez dans les relations et ce qui compte pour vous"},
    "Mars": {"conj": "votre envie d’obtenir ce que vous voulez grandit",
             "soft": "il vous est plus facile d’aller vers ce que vous voulez et de ne pas abandonner à mi-chemin",
             "hard": "il vous est plus difficile de retenir l’irritation et de diriger votre énergie vers votre but"},
    "Jupiter": {"conj": "votre foi en vous et votre envie de grandir se renforcent",
                "soft": "il vous est plus facile de grandir et de croire au succès",
                "hard": "il vous est plus difficile de juger les occasions avec sobriété et de vous arrêter à temps"},
    "Saturn": {"conj": "votre besoin de limites claires et de projets à long terme se remarque tout particulièrement",
               "soft": "il vous est plus facile de tenir vos limites et de mener les longues tâches jusqu’au bout",
               "hard": "il vous est plus difficile de porter la charge et de garder vos plans"},
    "Uranus": {"conj": "votre envie de liberté et de changement grandit",
               "soft": "il vous est plus facile d’essayer du neuf et de vivre à votre manière",
               "hard": "vous sentez plus fort l’élan de vous libérer et de tout changer d’un coup"},
    "Neptune": {"conj": "votre imagination et votre sensibilité s’aiguisent",
                "soft": "il vous est plus facile d’entendre votre intuition et de trouver l’inspiration",
                "hard": "il vous est plus difficile de distinguer un rêve ou un pressentiment de la réalité"},
    "Pluto": {"conj": "ce qui attend un changement depuis longtemps remonte à la surface",
              "soft": "il vous est plus facile de laisser partir l’ancien et de faire place au neuf",
              "hard": "il vous est plus difficile de relâcher le contrôle et d’accepter les changements"},
    "Ascendant": {"conj": "cela se voit aussitôt dans votre façon de vous présenter",
                  "soft": "il vous est plus facile de vous montrer et de commencer quelque chose",
                  "hard": "il vous est plus difficile de vous montrer comme vous le voudriez"},
    "Medium_Coeli": {"conj": "cela influence aussitôt votre carrière et vos buts",
                     "soft": "il vous est plus facile d’avancer vers vos buts professionnels",
                     "hard": "il vous est plus difficile de voir où aller dans votre métier"},
}

STEP_MAIN = "L’essentiel"
MAIN_STEP = {
    "Moon": {"conj": "Mettez en mots ce que vous ressentez et ne le cachez pas à vos proches",
             "soft": "Quand la fatigue vient, revenez aux personnes et aux activités qui vous apaisent",
             "hard": "Quand il y a trop d’émotions, faites une pause et veillez d’abord à votre sommeil et à votre calme"},
    "Mercury": {"conj": "Notez les pensées et les idées dès qu’elles viennent : cette année, elles tombent particulièrement juste"},
    "Venus": {"conj": "Apportez de la beauté et des rencontres agréables dans vos journées ; cette année, elles vous nourrissent"},
    "Mars": {"conj": "Entreprenez avec énergie, et donnez-vous une issue physique pour que l’élan ne devienne pas de l’irritation",
             "soft": "Commencez la tâche que vous remettez depuis longtemps : cette année, la détermination porte ses fruits"},
    "Jupiter": {"conj": "Dites oui aux possibilités nouvelles, et ne promettez pas plus que vous ne pouvez tenir",
                "soft": "Dites « oui » aux occasions que vous sentez vôtres ; cette année, elles réussissent souvent",
                "hard": "Fixez à l’avance une limite aux dépenses et aux promesses, et ne la dépassez pas"},
    "Saturn": {"conj": "Prenez la nouvelle responsabilité peu à peu et planifiez avec de la marge",
               "soft": "Choisissez un projet à long terme et donnez-lui du temps chaque semaine : la régularité apportera un résultat durable"},
    "Ascendant": {"conj": "Ne cachez pas vos points forts : cette année, on les remarque au premier regard",
                  "soft": "Lancez-vous et montrez ce que vous savez faire ; cette année, cela vous vient facilement"},
    "Medium_Coeli": {"conj": "Cherchez lequel de vos talents pourrait entrer dans votre carrière, et faites le premier pas",
                     "hard": "Décidez ce que vous ne sacrifierez pas au travail, et tenez cette décision"},
}
SPARE_STEP = {
    "Moon": {"conj": "Chaque soir, notez en une phrase ce que vous avez ressenti dans la journée",
             "soft": "Répétez ce qui vous apaise et faites-en une habitude de la semaine",
             "hard": "Avant de répondre sous l’émotion, vérifiez si vous avez dormi et mangé"},
    "Mercury": {"conj": "Choisissez un sujet pour l’année et lisez au moins trois livres dessus",
                "soft": "Préparez la conversation que vous remettez et notez trois points principaux",
                "hard": "Confirmez par écrit les accords importants"},
    "Venus": {"conj": "Dites plus souvent à vos proches ce que vous appréciez au juste chez eux",
              "soft": "Prévoyez cette année quelques rencontres avec des personnes qui vous font du bien",
              "hard": "Avant un achat ou une promesse de taille, attendez un jour"},
    "Mars": {"conj": "Choisissez un but et notez vos autres idées audacieuses pour plus tard",
             "soft": "Fixez-vous une date limite et dites-la à une personne de confiance",
             "hard": "Gardez du temps en réserve dans vos plans pour ne pas agir dans la hâte"},
    "Jupiter": {"conj": "Cette année, essayez une chose que vous n’aviez jamais osé faire",
                "soft": "Faites la liste des occasions de l’année et choisissez-en une par trimestre",
                "hard": "Avant d’accepter du nouveau, décidez à quoi vous renoncerez"},
    "Saturn": {"conj": "Écrivez vos engagements et gardez ceux que vous pouvez vraiment tenir",
               "soft": "Fixez-vous des buts pour toute l’année et divisez-les en étapes mensuelles",
               "hard": "Déplacez les délais qui ne sont pas réalistes, et demandez de l’aide"},
    "Ascendant": {"conj": "Renouvelez un détail de votre image pour qu’il aille avec l’année nouvelle",
                  "soft": "Rencontrez des gens : cette année, il vous est facile de faire bonne impression",
                  "hard": "Demandez à un proche ce qui a changé en vous cette année"},
    "Medium_Coeli": {"conj": "Écrivez votre but professionnel de l’année en une phrase et gardez-la sous les yeux",
                     "soft": "Parlez de vos résultats à quelqu’un dont dépend votre progression",
                     "hard": "Parlez avec la personne avec qui ou pour qui vous travaillez de ce qu’on attend de vous cette année"},
}
NATAL_STEP = {
    "Sun": {"open": "Choisissez une tâche où l’on voit qui vous êtes vraiment, et menez-la jusqu’à un résultat",
            "hard": "Une fois par mois, comparez vos plans à ce que vous voulez, vous"},
    "Moon": {"open": "Aménagez chez vous un coin où vous trouvez le calme",
             "hard": "Convenez avec les gens qui vivent avec vous d’un moment où personne ne vous dérange"},
    "Mercury": {"open": "Suivez un cours court et mettez aussitôt en pratique ce que vous apprenez",
                "hard": "Prenez les décisions difficiles sur papier : notez tous les pour et les contre"},
    "Venus": {"open": "Réservez dans votre budget une somme pour ce qui vous réjouit",
              "hard": "Notez ce qui n’est pas négociable pour vous dans les relations et où vous pouvez céder"},
    "Mars": {"open": "Choisissez une forme d’exercice régulier qui vous plaît",
             "hard": "Quand la colère monte, allez d’abord marcher et revenez à la conversation ensuite"},
    "Jupiter": {"open": "Préparez un voyage ou un cours qui élargisse votre regard",
                "hard": "Comparez les grands projets aux chiffres : combien ils coûtent en argent et en temps"},
    "Saturn": {"open": "Décidez à quoi vous dites « non » cette année, et tenez bon",
               "hard": "Répartissez votre charge de travail et gardez une soirée libre par semaine"},
    "Uranus": {"open": "Une fois par mois, essayez une chose tout à fait inhabituelle pour vous",
               "hard": "Commencez les changements par un petit pas facile à défaire"},
    "Neptune": {"open": "Trouvez du temps pour la musique, le dessin ou une autre création sans but précis",
                "hard": "Avant de croire une promesse, demandez des faits et des délais"},
    "Pluto": {"open": "Débarrassez-vous d’un objet ou d’une habitude qui ne vous sert plus depuis longtemps",
              "hard": "Nommez une chose que vous ne pouvez pas contrôler et essayez de la laisser aller"},
    "Ascendant": {"open": "Lancez un projet nouveau en votre propre nom",
                  "hard": "Avant une rencontre importante, décidez quelle impression vous voulez laisser"},
    "Medium_Coeli": {"open": "Mettez à jour votre CV ou votre portfolio et montrez-le aux bonnes personnes",
                     "hard": "Notez ce qui compte vraiment pour vous dans votre travail et ce qui n’est qu’habitude"},
}
NATAL_SPARE = {
    "Sun": {"open": "Notez ce dont vous tirez de la fierté cette année et racontez-le à vos proches",
            "hard": "Avant d’accepter une demande, demandez-vous si vous le voulez vraiment"},
    "Moon": {"open": "Commencez une tradition de famille ou de maison qu’il fait bon attendre",
             "hard": "Demandez sans détour à vos proches l’appui dont vous avez besoin"},
    "Mercury": {"open": "Racontez à quelqu’un une chose apprise récemment : vous la retiendrez mieux",
                "hard": "Coupez les notifications quand vous avez besoin de concentration"},
    "Venus": {"open": "Invitez quelqu’un dont vous aimeriez vous rapprocher",
              "hard": "Faites la liste de ce que vous appréciez en vous et relisez-la dans les moments de doute"},
    "Mars": {"open": "Notez un but pour le mois et faites un pas vers lui chaque semaine",
             "hard": "Prenez les tâches une par une : terminez-en une avant d’en commencer une autre"},
    "Jupiter": {"open": "Cherchez quelqu’un qui a déjà atteint ce que vous voulez et demandez-lui quel a été son chemin",
                "hard": "Mettez de côté une petite somme au cas où un grand projet coûterait plus cher"},
    "Saturn": {"open": "Terminez une tâche qui attend sa fin depuis longtemps",
               "hard": "Revoyez les délais de vos plans et donnez-vous plus de temps pour chacun"},
    "Uranus": {"open": "Changez une habitude de vos journées et regardez si cela marche mieux",
               "hard": "Avant une décision brusque, attendez une semaine et vérifiez si l’envie est toujours là"},
    "Neptune": {"open": "Notez vos rêves et vos pressentiments, et vérifiez plus tard lesquels se sont réalisés",
                "hard": "Parlez d’une idée importante avec quelqu’un qui a les pieds sur terre"},
    "Pluto": {"open": "Triez de vieux objets ou papiers et ne gardez que ce dont vous avez besoin",
              "hard": "Confiez à quelqu’un une tâche que vous contrôlez d’habitude, et ne vérifiez pas chaque étape"},
    "Ascendant": {"open": "Engagez vous-même la conversation avec des gens nouveaux",
                  "hard": "Demandez à un proche quelle première impression vous donnez"},
    "Medium_Coeli": {"open": "Parlez de la prochaine étape de votre métier avec quelqu’un dont vous appréciez l’expérience",
                     "hard": "Comparez deux directions possibles pour votre travail : notez ce que chacune vous donnerait en un an"},
}

# --- « Le ton de l’année » en un seul point ---------------------------------------------------------------------------
TONE_TITLE = "L’Ascendant de la révolution solaire {loc}, dans votre maison natale {h}"
TONE_HOUSE = "L’Ascendant de la révolution solaire tombe dans votre maison natale {h}. {text}"
SIGN_INST = {"Ari": "le Bélier", "Tau": "le Taureau", "Gem": "les Gémeaux", "Can": "le Cancer", "Leo": "le Lion", "Vir": "la Vierge",
             "Lib": "la Balance", "Sco": "le Scorpion", "Sag": "le Sagittaire", "Cap": "le Capricorne", "Aqu": "le Verseau", "Pis": "les Poissons"}
RULER = ("Le maître de l’année est {planet}, qui régit {sign}, le signe de l’Ascendant de la révolution solaire. Dans la révolution solaire, "
         "{planet} est {loc}, en maison {h} : {text}")
RULER_FIRST_HOUSE = "l’attention revient à vous, et "        # la maison 1
STEP_RULER = "Le maître de l’année en maison {h}"
STEP_TONE_BOTH = "Le maître de l’année et l’Ascendant montrent tous deux la maison {h}"
TONE_BOTH = "Un même conseil sert pour les deux : {step}"      # la maison du maître = la maison natale de l’Ascendant
STEP_TONE_HOUSE = "L’Ascendant en maison natale {h}"
TONE_HOUSE_STEP = {
    1: "Renouvelez un détail de votre image et lancez un projet nouveau en votre propre nom.",
    2: "Choisissez une compétence qui pourrait vous rapporter, et faites-la payer au moins une fois dans l’année.",
    3: "Choisissez un cours ou une compétence de communication (écrire, parler en public, une langue) et menez-la jusqu’à un résultat.",
    4: "Prévoyez un changement concret à la maison et un temps régulier avec votre famille.",
    5: "Mettez dans votre agenda un temps hebdomadaire pour un loisir ou la création.",
    6: "Choisissez une habitude saine et gardez-la au moins trois mois.",
    7: "Une fois par mois, parlez avec quelqu’un qui partage votre vie ou votre travail de ce qui va bien entre vous et de ce qu’il vaut mieux changer.",
    8: "Faites la liste de l’argent partagé, des dettes et des accords, et mettez-la en ordre.",
    9: "Préparez un voyage ou un cours et fixez la date tout de suite.",
    10: "Décidez d’un résultat professionnel pour l’année et de la personne à qui vous le montrerez.",
    11: "Rejoignez une communauté ou une équipe et allez-y au moins quelques fois.",
    12: "Gardez une soirée par semaine libre de tâches, et notez ce que vous voulez terminer cette année.",
}

# --- le Soleil, la Lune, les angles --------------------------------------------------------------------------------------
SUN_TITLE = "Le Soleil de la révolution solaire en maison {h}"
STEP_SUN = "Le Soleil de la révolution solaire en maison {h}"

STEP_MOON_SIGN = "La Lune de la révolution solaire {loc}"
STEP_MOON_HOUSE = "La Lune de la révolution solaire en maison {h}"
STEP_PHASE = "Le rythme de l’année"
MOON_SIGN_STEP = {
    "Ari": "Quand la tension s’accumule, lâchez-la par le mouvement avant de parler ou de décider.",
    "Tau": "Notez trois choses simples qui vous apaisent, et trouvez du temps pour au moins une chaque jour.",
    "Gem": "Une fois par semaine, voyez ou appelez quelqu’un avec qui vous pouvez parler de tout librement.",
    "Can": "Prévoyez à l’avance les soirées à la maison et le temps avec les personnes qui vous mettent à l’aise.",
    "Leo": "Partagez ce que vous créez avec des gens qui savent se réjouir avec vous.",
    "Vir": "Quand l’inquiétude vient, rangez une petite chose et arrêtez-vous là.",
    "Lib": "Quand quelque chose vous gêne dans une relation, dites-le calmement, sans attendre le moment parfait.",
    "Sco": "Choisissez une personne avec qui parler franchement, et ne portez pas sans aide ce qui est lourd.",
    "Sag": "Prévoyez au moins un voyage ou une expérience nouvelle à chaque saison.",
    "Cap": "Planifiez le repos aussi sérieusement que le travail, et laissez vos proches vous aider.",
    "Aqu": "Gardez un espace libre dans votre semaine et voyez les amis qui vous acceptent comme vous êtes.",
    "Pis": "Après des journées intenses, récupérez au calme : la musique, l’eau ou le silence vous aideront le plus.",
}

ANGULAR_TITLE = "{planet} de la révolution solaire en maison {h}, {loc}"
STEP_ANGULAR = "{planet} de la révolution solaire en maison {h}"
ANGULAR_STYLE = {
    "Mercury": "{Loc}, cette année, vous pensez et parlez {style}.",
    "Venus": "{Loc}, cette chaleur s’exprime {style}.",
    "Mars": "{Loc}, cette énergie s’exprime {style}.",
    "Jupiter": "{Loc}, cette croissance se fait {style}.",
    "Saturn": "{Loc}, vous portez cette responsabilité {style}.",
    "Uranus": "{Loc}, ces changements se font {style}.",
    "Neptune": "{Loc}, cette sensibilité s’exprime {style}.",
    "Pluto": "{Loc}, ces changements profonds se font {style}.",
}

FRAGMENT_TABLES = ("CAUSE", "EFFECT", "SPARE_STEP", "NATAL_STEP", "NATAL_SPARE", "MAIN_STEP", "TONE_BOTH",
                   "SIGN_INST", "RULER_FIRST_HOUSE", "TONE_HOUSE_STEP", "MOON_SIGN_STEP", "STEP_RULER", "STEP_PHASE")
