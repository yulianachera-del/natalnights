"""Les liens entre les phrases d’un transit, en français (02.01.2027) : la même chaîne que texts_transits_ties et
texts_transits_ties_es.

Un paragraphe de transit est une chaîne de causes : HOUSE_PASS (quelle maison la planète traverse et ce qui y change) →
LINK + FACET (à quel point de votre thème elle se lie et quel côté de ce point entre en jeu) → « C’est pourquoi » + le
texte d’auteur (texts_transits_fr) → où cela se remarque (texts_transits_scenes_fr) → ce que cela veut dire en pratique.
Le deuxième paragraphe donne les vagues avec leurs dates, une répétition ou « En pratique, … ». Les temps des verbes
suivent la date choisie ; tout est possibilité, non prédiction. On dit « vous », sans genre de qui lit.
"""

# --- la planète du ciel traverse une maison de votre thème : « Pluton traverse votre maison 3 : … » ------------------
HOUSE_PASS = "{planet} traverse votre maison {h}, et {text}"
HOUSE_PASS_TEXT = {
    "Mars": {
        1: "vous voulez agir par vous-même, et les gens remarquent votre décision avant que vous ayez dit quoi que ce soit.",
        2: "vous cherchez avec plus d’ardeur des moyens de gagner de l’argent, et l’envie d’acheter va plus vite que la réflexion.",
        3: "vous répondez plus vite, vous discutez davantage et vous sortez plus souvent pour des démarches.",
        4: "vous voulez refaire quelque chose à la maison, et en famille il est aussi facile de lancer une tâche commune que de se disputer.",
        5: "vous voulez du jeu, de la compétition et du romantisme, et vos loisirs demandent de l’action plus que de la réflexion.",
        6: "vous avancez plus vite dans vos tâches quotidiennes, et il est facile de manquer le moment où votre corps a besoin de repos.",
        7: "les choses s’animent dans une relation ou dans le travail avec d’autres : quelqu’un prend plus souvent l’initiative, et les désaccords sortent plus tôt.",
        8: "vous voulez régler enfin les questions de dettes, de dépenses partagées ou de confiance que vous remettez à plus tard.",
        9: "les voyages, une nouvelle formation ou les discussions sur vos convictions vous attirent.",
        10: "au travail, vous prenez les tâches avec plus de décision et montrez plus ouvertement ce que vous voulez atteindre.",
        11: "vous prenez plus souvent l’initiative entre amis ou dans une équipe, et vous voulez passer plus vite des projets à l’action.",
        12: "votre force va à ce que les autres ne voient pas : clore des affaires, récupérer, travailler sur vous.",
    },
    "Jupiter": {
        1: "vous essayez du neuf avec plus d’audace, et les autres remarquent plus facilement vos points forts.",
        2: "de nouvelles façons de gagner de l’argent peuvent apparaître, et avec elles l’envie de dépenser plus librement.",
        3: "il y a autour de vous plus de conversations intéressantes, de contacts et d’occasions d’apprendre, et plus de raisons de petits trajets.",
        4: "vous voulez plus d’espace et de chaleur à la maison : on peut prévoir des travaux ou un déménagement, ou réunir plus souvent la famille.",
        5: "il est plus facile de trouver du temps pour ce que vous aimez : la création, les rendez-vous, le jeu avec des enfants ou une vieille passion.",
        6: "votre travail et vos horaires peuvent devenir plus commodes, et le nombre de tâches grandit facilement aussi.",
        7: "des propositions qui agrandissent votre monde peuvent venir par une personne proche, des clients ou de nouveaux contacts.",
        8: "il est plus facile que d’habitude de s’entendre sur l’argent partagé, l’appui ou la confiance.",
        9: "les études, les voyages ou d’autres regards vous attirent, et les occasions se présentent plus souvent.",
        10: "votre travail se remarque plus facilement, et un nouveau rôle, un projet ou une proposition intéressante peut apparaître.",
        11: "votre cercle d’amis et d’esprits proches peut s’agrandir, et les projets communs trouvent plus vite un appui.",
        12: "le besoin de calme et de repos vous fait du bien : loin du bruit, il est plus facile de récupérer et de comprendre ce que vous voulez ensuite.",
    },
    "Saturn": {
        1: "vous vous prenez plus au sérieux : vous revoyez vos habitudes, vos promesses et la façon dont vous voulez qu’on vous voie.",
        2: "l’argent demande des comptes et un plan : il importe de savoir combien vous gagnez, combien vous dépensez et combien vous mettez de côté.",
        3: "les mots et les études demandent de la précision : moins de sujets, chacun mené jusqu’au bout, et des accords sans rien de sous-entendu.",
        4: "votre foyer et votre famille demandent plus de responsabilité de votre part : ce peut être les tâches de la maison, le logement ou l’aide à des parents.",
        5: "l’amour, la création et le temps avec des enfants demandent non seulement de l’inspiration, mais aussi de la patience et de la régularité.",
        6: "votre travail, votre rythme et votre santé demandent de l’ordre : ce qui se faisait à la hâte réclame maintenant des horaires stables.",
        7: "dans une relation ou dans le travail avec d’autres, il importe de savoir qui se charge de quoi et à quoi chaque personne s’engage vraiment.",
        8: "les questions de dettes, de dépenses partagées et de confiance ne peuvent plus attendre : il faut en parler et y mettre de l’ordre.",
        9: "vos études et vos convictions sont mises à l’épreuve : reste ce qui vous sert vraiment dans la vie.",
        10: "vous pouvez avoir plus d’obligations au travail, et le résultat dépend de votre constance.",
        11: "vous choisissez avec plus de soin vos amitiés, vos activités et les projets à mener vraiment jusqu’au bout.",
        12: "c’est le temps de clore de vieilles affaires et de vous reposer plus souvent, même si, de l’extérieur, il semble ne rien se passer.",
    },
    "Uranus": {
        1: "vous voulez changer votre image, vos habitudes ou votre façon de vivre, et ce qu’on attend de vous compte moins.",
        2: "vos revenus, vos dépenses ou votre façon même de gagner de l’argent peuvent changer de manière inattendue.",
        3: "vous pouvez vous lancer d’un coup dans un nouveau sujet ou changer votre façon d’apprendre ou les gens à qui vous parlez chaque jour. Les trajets deviennent aussi moins prévisibles : ils surgissent à l’improviste ou changent au dernier moment.",
        4: "la vie habituelle à la maison peut changer : qui y habite, où vous vivez ou de combien d’espace à vous vous avez besoin.",
        5: "quelque chose de peu courant apparaît dans l’amour, la création ou les loisirs, et les vieilles règles ne semblent plus obligatoires.",
        6: "vos horaires, vos tâches ou votre façon de travailler peuvent changer, et il faudra adapter vos journées habituelles.",
        7: "dans une relation ou dans le travail avec d’autres, chaque partie peut avoir besoin de plus de liberté, et de nouvelles personnes apparaissent à l’improviste.",
        8: "ce que vous partagez avec d’autres peut changer de manière inattendue : un budget commun, les dettes ou le degré de confiance.",
        9: "vos idées, vos études ou vos projets de voyage peuvent changer d’un coup de direction.",
        10: "votre chemin professionnel peut tourner dans une direction nouvelle : votre poste, vos tâches ou votre idée même du succès changent.",
        11: "votre cercle d’amis et de groupes se renouvelle : certaines personnes s’éloignent, et des gens aux idées peu courantes apparaissent.",
        12: "les changements commencent au-dedans : les vieilles peurs ou l’habitude de tout garder pour vous cessent peu à peu de fonctionner.",
    },
    "Neptune": {
        1: "vous percevez les gens plus finement, même s’il est parfois plus difficile de dire ce que vous voulez, vous.",
        2: "dans les affaires d’argent, il est plus facile de suivre des impressions ; mieux vaut donc vérifier deux fois les conditions et les chiffres.",
        3: "il y a plus d’imagination dans les conversations et les études, et aussi plus de malentendus : chacun comprend facilement à sa façon. Les trajets peuvent vous inspirer davantage, même s’il est facile de confondre quelque chose dans les plans.",
        4: "vous voulez du calme et du confort à la maison, tandis que les questions de famille peuvent manquer de clarté.",
        5: "il y a plus d’inspiration dans la création et l’amour, et il est facile d’aimer non seulement une personne, mais aussi votre propre rêve sur elle.",
        6: "vos horaires habituels se dérèglent plus facilement, et votre forme dépend davantage du sommeil, du repos et de l’humeur.",
        7: "il y a plus de compassion dans une relation ou dans le travail avec d’autres, même si les limites et les promesses peuvent devenir vagues.",
        8: "l’intimité devient plus délicate, et l’argent partagé et les dettes demandent des accords particulièrement clairs.",
        9: "des sujets spirituels, des lieux lointains ou un nouvel enseignement peuvent vous captiver, et il importe donc de garder votre propre jugement.",
        10: "vous voulez plus de sens au travail, et votre but professionnel peut devenir moins clair pour un temps.",
        11: "entre amis et dans les groupes, vous cherchez surtout des rêves partagés, même si les gens ne sont pas toujours ce qu’ils paraissent.",
        12: "il vous faut plus de calme : les rêves, la musique ou la solitude vous aident à entendre ce qui se perd dans la journée.",
    },
    "Pluto": {
        1: "ce que vous sentez être change peu à peu : l’ancienne image devient étroite, et vous voulez agir à partir d’une plus grande force intérieure.",
        2: "votre rapport à l’argent change en profondeur : à quoi vous le dépensez, comment vous le gagnez et si vous y attachez votre propre valeur.",
        3: "votre façon de communiquer et d’apprendre change en profondeur ces années-ci. Les bavardages ne vous suffisent plus ; vous voulez aller au cœur des choses et, dans les études, comprendre vraiment au lieu de seulement retenir. Les trajets peuvent changer aussi : plus fréquents, avec un autre but ou, au contraire, plus rares si vous voyagiez beaucoup.",
        4: "votre rapport au foyer et à la famille change en profondeur : une vieille histoire familiale ou le besoin d’organiser votre vie autrement peut venir à la lumière.",
        5: "votre façon d’aimer, de créer et de profiter de la vie change en profondeur : les passions de surface ne vous retiennent plus, et les vraies comptent davantage.",
        6: "vos habitudes de travail et votre rapport au corps se reconstruisent peu à peu : ce qui vous prenait vos forces depuis des années devient plus difficile à supporter.",
        7: "dans une relation ou dans le travail avec d’autres surgissent des questions de confiance et d’influence : qui décide, qui cède, et si cela convient à chaque partie.",
        8: "de vieilles peurs et des questions de confiance ou d’argent partagé, dont on n’a pas parlé pendant des années, remontent à la surface.",
        9: "ce que vous croyez change en profondeur : les vieilles convictions sont mises à l’épreuve, et les études ou les voyages peuvent changer votre façon de voir la vie.",
        10: "votre rapport à votre métier change en profondeur : l’influence, le sens de votre travail et la trace qu’il laisse prennent de l’importance.",
        11: "votre cercle change en profondeur : restent les gens avec qui vous partagez quelque chose de vrai, et vos projets d’avenir changent.",
        12: "les changements se font au-dedans, sans que les autres les remarquent : des sentiments qu’il est temps de laisser partir reviennent.",
    },
}

# --- le lien avec un point du thème : « Au même moment, Pluton est en tension avec votre Ascendant natal, … » ---------
LINK_START = {"house": ["Au même moment, {planet} est"],
              "again": ["{planet}, qui traverse votre maison {h}, est aussi"],     # deuxième paire de la même planète
              "alone": ["Pendant cette période, {planet} est", "En ce temps-là, {planet} est"]}
LINK = {"soft": "{start} en harmonie avec {natal}",
        "conj": "{start} tout près de {natal}",
        "hard": "{start} en tension avec {natal}"}
# Une vague qui se répète : le côté du point a déjà été nommé au point précédent, donc seulement « de nouveau ».
LINK_AGAIN = {"soft": "{start} de nouveau en harmonie avec {natal}.", "conj": "{start} de nouveau tout près de {natal}.",
              "hard": "{start} de nouveau en tension avec {natal}."}
NATAL = {"Sun": "votre Soleil natal", "Moon": "votre Lune natale", "Mercury": "votre Mercure natal",
         "Venus": "votre Vénus natale", "Mars": "votre Mars natal", "Jupiter": "votre Jupiter natal",
         "Saturn": "votre Saturne natal", "Uranus": "votre Uranus natal", "Neptune": "votre Neptune natal",
         "Pluto": "votre Pluton natal", "Ascendant": "votre Ascendant natal", "Medium_Coeli": "votre MC natal"}
WHICH = {"Ascendant": "le point qui", "Medium_Coeli": "le point qui"}        # les autres : « qui »
OWNER = {"Sun": "Votre Soleil", "Moon": "Votre Lune", "Mercury": "Votre Mercure", "Venus": "Votre Vénus", "Mars": "Votre Mars",
         "Jupiter": "Votre Jupiter", "Saturn": "Votre Saturne", "Uranus": "Votre Uranus", "Neptune": "Votre Neptune",
         "Pluto": "Votre Pluton", "Ascendant": "Votre Ascendant", "Medium_Coeli": "Votre MC"}
OWNER_SAME = "Votre {planet} natal"      # Mars → Mars : pour ne pas confondre les deux
# Quel côté du point entre en jeu avec cette planète en particulier : FACET[point][planète du ciel].
FACET = {
    "Sun": {"Mars": "montre comment vous imposez votre volonté et vous affirmez",
            "Jupiter": "montre où vous cherchez le succès et la reconnaissance",
            "Saturn": "représente votre volonté et votre capacité de travailler vers un but",
            "Uranus": "montre quel chemin vous voulez prendre",
            "Neptune": "montre ce qui vous donne du sens et de la vitalité",
            "Pluto": "représente votre centre intérieur et votre droit de choisir votre propre chemin"},
    "Moon": {"Mars": "montre à quelle vitesse vous réagissez et ce qui vous touche",
             "Jupiter": "montre ce qui vous donne de la chaleur et un sentiment d’abondance",
             "Saturn": "montre ce qui vous aide à vous sentir en sécurité",
             "Uranus": "montre ce qui vous apaise quand tout bouge autour de vous",
             "Neptune": "montre avec quelle finesse vous captez l’ambiance autour de vous",
             "Pluto": "garde le souvenir de ce qui vous a le plus profondément touché"},
    "Mercury": {"Mars": "montre à quelle vitesse vous pensez et répondez",
                "Jupiter": "montre ce qui éveille votre curiosité",
                "Saturn": "montre comment vous pesez les décisions et trouvez un accord",
                "Uranus": "montre comment vous pensez quand il faut une solution peu courante",
                "Neptune": "montre comment vous recevez ce que vous entendez et lisez",
                "Pluto": "montre jusqu’où vous creusez ce qui vous intéresse"},
    "Venus": {"Mars": "montre ce qui vous attire chez les autres",
              "Jupiter": "montre ce qui vous est agréable et vous semble beau",
              "Saturn": "montre comment vous aimez et ce que vous appréciez chez vos proches",
              "Uranus": "montre qui et quoi vous choisissez avec le cœur",
              "Neptune": "montre comment vous imaginez l’amour et ce qui vous semble beau",
              "Pluto": "montre comment vous vous attachez aux gens et ce qui vous est cher"},
    "Mars": {"Mars": "montre comment vous agissez et obtenez ce que vous voulez",
             "Jupiter": "montre quelles tâches vous prenez avec enthousiasme",
             "Saturn": "montre comment vous dosez vos forces pour une longue tâche",
             "Uranus": "montre comment vous agissez quand il faut vite changer de cap",
             "Neptune": "montre ce qui vous donne envie d’agir",
             "Pluto": "montre comment vous luttez pour ce qui compte vraiment"},
    "Jupiter": {"Mars": "montre où vous voulez grandir",
                "Jupiter": "montre où vous croyez facilement au succès",
                "Saturn": "montre sur quels espoirs vous vous appuyez pour préparer l’avenir",
                "Uranus": "montre comment vous faites de grands projets et avec quelle aisance vous risquez",
                "Neptune": "montre en quoi vous croyez et à qui vous osez faire confiance",
                "Pluto": "montre ce qui vous donne de l’espoir et vous porte en avant"},
    "Saturn": {"Mars": "montre où vous vous retenez et agissez avec prudence",
               "Jupiter": "montre où vous mettez le plus de sérieux et de soin",
               "Saturn": "montre sur quelles règles repose votre vie",
               "Uranus": "montre quel ordre vous avez l’habitude de garder",
               "Neptune": "montre sur quoi vous vous appuyez quand les choses deviennent difficiles",
               "Pluto": "montre ce que vous bâtissez depuis des années et craignez de perdre"},
    "Uranus": {"Mars": "montre où il vous est le plus difficile de supporter des limites",
               "Jupiter": "montre ce qui vous distingue des autres",
               "Saturn": "montre où les règles des autres vous semblent étroites",
               "Uranus": "montre où la liberté vous est la plus précieuse",
               "Neptune": "montre quelle vie vous aimeriez créer à votre façon",
               "Pluto": "montre contre quoi vous avez envie de vous révolter"},
    "Neptune": {"Mars": "montre ce qui vous inspire et ce qui vous ôte de la clarté",
                "Jupiter": "montre de quoi vous rêvez avec le plus d’audace",
                "Saturn": "montre quels rêves vous aimeriez réaliser",
                "Uranus": "montre ce qui vous émerveille et vous donne du sens",
                "Neptune": "montre ce qui nourrit votre imagination",
                "Pluto": "montre quelle foi vous soutient dans les temps difficiles"},
    "Pluto": {"Mars": "montre où vous voulez le plus tout garder sous contrôle",
              "Jupiter": "montre où il vous importe d’avoir du poids et une voix",
              "Saturn": "montre comment vous quittez ce qui a fait son temps",
              "Uranus": "montre ce qui, en vous, demande un changement depuis longtemps",
              "Neptune": "garde des peurs et des désirs dont vous parlez rarement à voix haute",
              "Pluto": "montre où vous trouvez de la force après une crise"},
    "Ascendant": {"Mars": "montre comment vous entrez dans une conversation ou une tâche nouvelle",
                  "Jupiter": "montre la première impression que vous donnez",
                  "Saturn": "montre comment les gens ont l’habitude de vous voir",
                  "Uranus": "montre votre style habituel et votre façon de commencer",
                  "Neptune": "montre avec quelle facilité les autres lisent vos intentions",
                  "Pluto": "montre comment vous traitez avec les gens et protégez votre espace"},
    "Medium_Coeli": {"Mars": "montre quels sommets professionnels vous visez",
                     "Jupiter": "montre pourquoi on peut vous apprécier au travail",
                     "Saturn": "montre quel but vous poursuivez depuis des années",
                     "Uranus": "montre quel chemin professionnel vous imaginez pour vous",
                     "Neptune": "montre dans quel travail vous voyez votre vocation",
                     "Pluto": "montre quelle trace vous voulez que votre travail laisse"},
}

# --- « C’est pourquoi » + le texte d’auteur après les deux-points ------------------------------------------------------
RESULT = "C’est pourquoi {text}"
WHOLE_LEAD = "Au même moment, "      # un texte entier après la phrase de la maison : « Au même moment, Saturne revient… »

# --- où cela se remarque (les scènes sont dans texts_transits_scenes_fr) -----------------------------------------------
WHERE = ["Dans votre thème natal, {point} est en maison {h} : {lead} {scene}.",
         "Dans votre thème, {point} est en maison {h} : {lead} {scene}.",
         "{Point} est en maison {h} de votre thème natal : {lead} {scene}."]
WHERE_SAME = "Dans votre thème natal, {point} est aussi en maison {h} : {lead} {scene}."
WHERE_LEAD = {
    "soft": ["cet appui aide surtout", "il est plus facile d’en profiter", "cet appui se remarque le plus"],
    "conj": ["cela se remarque surtout", "cela se sent plus fort", "on le remarque d’abord"],
    "hard": ["cette tension se sent surtout", "cette tension se remarque le plus", "la prudence est surtout utile"],
}

# --- les vagues : la phrase de la cause --------------------------------------------------------------------------------
ASPECT_EXACT = {"conjunction": "une conjonction exacte", "sextile": "un sextile exact", "square": "un carré exact",
                "trine": "un trigone exact", "opposition": "une opposition exacte"}
TIMES = {2: "deux fois", 3: "trois fois"}
TIMES_OPEN = "plus d’une fois"      # le début ou la fin de la période reste hors du calcul
WAVES = {"hard": "la tension vient par vagues", "soft": "l’appui vient par vagues",
         "conj": "le sujet revient par vagues"}
REASON_EXACT = "À cause de son mouvement rétrograde, {planet} forme {aspect} {times} : {waves}."
REASON_NEAR = "À cause de son mouvement rétrograde, {planet} s’approche plus d’une fois de l’aspect exact : {waves}."

# Ce que vous pouvez remarquer autour de la première date : THEME[planète][nature].
THEME = {
    "Mars": {"hard": "de l’irritation ou de la hâte", "soft": "un élan de décision", "conj": "un élan d’énergie"},
    "Jupiter": {"hard": "l’envie d’en prendre trop", "soft": "une occasion heureuse", "conj": "une possibilité nouvelle"},
    "Saturn": {"hard": "des limites ou des retards",
               "soft": "l’occasion d’une conversation importante ou d’un accord fiable",
               "conj": "une responsabilité nouvelle"},
    "Uranus": {"hard": "l’envie de changements brusques", "soft": "une idée fraîche",
               "conj": "l’envie soudaine de vivre autrement"},
    "Neptune": {"hard": "des doutes ou de la confusion", "soft": "une vague d’inspiration", "conj": "une sensibilité peu commune"},
    "Pluto": {"hard": "de la pression ou une lutte d’influence", "soft": "la force de changer une chose importante",
              "conj": "les premiers signes d’un changement profond"},
}
# Les vagues dans l’ordre (première, de nouveau au milieu, dernière) et dans le temps (passé / avenir depuis la date choisie).
STAGE = {
    "hard": {
        "first": {"past": ["Autour du {d}, vous avez peut-être remarqué {theme}.",
                           "Autour du {d}, une situation a peut-être apporté {theme}."],
                  "future": ["Autour du {d}, vous remarquerez peut-être {theme}.",
                             "Autour du {d}, une situation peut apporter {theme}."]},
        "again": {"past": ["Autour du {d}, une situation connue s’est peut-être répétée et a montré ce qui vous touche au juste.",
                           "Autour du {d}, vous avez peut-être retrouvé la même chose et l’avez vue autrement."],
                  "future": ["Autour du {d}, une situation connue peut se répéter, et il sera alors plus facile de voir ce qui vous touche au juste.",
                             "Autour du {d}, vous pouvez retrouver la même chose, et c’est l’occasion de voir la situation autrement."]},
        "last": {"past": ["Autour du {d}, il y a eu l’occasion de décider quoi faire autrement. Si cela n’a pas réussi alors, vous pouvez encore y revenir avec calme, sans hâte.",
                          "Autour du {d}, on a peut-être vu clairement ce que vous acceptez et ce que vous n’acceptez pas. Vous pouvez continuer à vous appuyer sur cette décision."],
                 "future": ["Autour du {d}, il y aura l’occasion de décider quoi faire autrement : ce que vous acceptez, et où vous dites « non ».",
                            "Autour du {d}, il peut devenir clair ce que vous acceptez et ce que vous n’acceptez pas.",
                            "Autour du {d}, vous saurez déjà à quoi vous attendre, et il sera plus facile de réagir avec calme."]},
    },
    "soft": {
        "first": {"past": ["Autour du {d}, vous avez peut-être remarqué {theme}.", "Autour du {d}, la vie a peut-être apporté {theme}."],
                  "future": ["Autour du {d}, vous remarquerez peut-être {theme}.", "Autour du {d}, la vie peut apporter {theme}."]},
        "again": {"past": ["Autour du {d}, vous avez pu y revenir et voir ce qui vous convient vraiment.",
                           "Autour du {d}, une autre occasion s’est peut-être présentée, aussi pour ce qui n’avait pas réussi la première fois."],
                  "future": ["Autour du {d}, vous pourrez y revenir et voir ce qui vous convient vraiment.",
                             "Autour du {d}, une autre occasion peut se présenter, aussi pour ce qui n’a pas réussi la première fois."]},
        "last": {"past": ["Autour du {d}, il y a eu l’occasion de consolider ce qui vous convient ou de changer des conditions gênantes. Ce qui a marché mérite d’être gardé.",
                          "Autour du {d}, vous avez pu mener à un résultat ce qui était commencé. Si quelque chose est resté en suspens, reprenez-le tant que l’expérience est fraîche."],
                 "future": ["Autour du {d}, vous pourrez y revenir : confirmer ce qui vous convient ou changer des conditions gênantes.",
                            "Autour du {d}, ce sera un bon moment pour mener à un résultat ce qui est commencé ou corriger ce qui n’avait pas marché au début.",
                            "Autour du {d}, on verra ce qui a pris racine, et il sera plus facile d’en faire une part de votre vie."]},
    },
    "conj": {
        "first": {"past": ["Autour du {d}, vous avez peut-être remarqué {theme}."],
                  "future": ["Autour du {d}, vous remarquerez peut-être {theme}.", "Autour du {d}, la vie peut apporter {theme}."]},
        "again": {"past": ["Autour du {d}, le sujet est peut-être revenu et a montré ce qui change vraiment et ce qui n’était qu’une première impression."],
                  "future": ["Autour du {d}, le sujet peut revenir et montrer ce qui change vraiment et ce qui n’était qu’une première impression."]},
        "last": {"past": ["Autour du {d}, on a peut-être vu clairement quelle part du neuf est vraiment à vous. C’est elle qu’il est bon de continuer à développer.",
                          "Autour du {d}, il y a eu l’occasion de décider de votre prochain pas. Si vous ne l’avez pas encore fait, commencez par un petit."],
                 "future": ["Autour du {d}, on verra quelle part du neuf est vraiment à vous et comment vivre avec elle.",
                            "Autour du {d}, il y aura l’occasion de décider de votre prochain pas."]},
    },
}

# La dernière vague, quand la planète s’approche seulement : d’abord le fait, puis ce que cela veut dire pour vous.
# L’accord de l’aspect : « la conjonction n’était pas exacte », « le carré n’était pas exact » (NEAR_FACT_MASC).
NEAR_FACT = {"past": "Autour du {d}, {planet} s’est de nouveau approché, même si la {aspect} n’était pas exacte.",
             "future": "Autour du {d}, {planet} s’approchera de nouveau, même si la {aspect} ne sera pas exacte."}
NEAR_FACT_MASC = {"past": "Autour du {d}, {planet} s’est de nouveau approché, même si le {aspect} n’était pas exact.",
                  "future": "Autour du {d}, {planet} s’approchera de nouveau, même si le {aspect} ne sera pas exact."}
MASC_ASPECTS = ("sextile", "trine", "square")
ASPECT_NO = {"conjunction": "conjonction", "sextile": "sextile", "square": "carré", "trine": "trigone",
             "opposition": "opposition"}        # « l’opposition » : l’élision vient de fr_transits.near_fact
NEAR_MEANS = {
    "hard": {
        "past": ["En pratique, cela vous a peut-être rappelé une situation connue, le plus souvent en plus doux. Si vous avez réagi avec plus de calme qu’avant, la nouvelle façon marche déjà.",
                 "En pratique, c’était plutôt un test : pouviez-vous agir autrement qu’avant ? Sinon, rien n’est perdu, car vous voyez maintenant ce qui reste à changer."],
        "future": ["En pratique, cela peut vous rappeler une situation connue, le plus souvent en plus doux. Par exemple, {example}",
                   "En pratique, c’est plus un test qu’un nouveau défi : une situation semblable peut se présenter, et vous verrez si ce que vous avez déjà changé vous aide."]},
    "soft": {
        "past": ["En pratique, une occasion connue est peut-être revenue, avec moins d’éclat. Si vous ne l’avez pas saisie, vous pouvez encore continuer par votre propre effort."],
        "future": ["En pratique, une occasion connue peut revenir, avec moins d’éclat. Si vous remettez quelque chose à plus tard, c’est un bon moment pour faire un pas de plus au lieu d’attendre le moment parfait.",
                   "En pratique, l’appui sera plus discret, et il se remarque davantage si vous faites un pas de vous-même : écrire à quelqu’un, demander ou reprendre une chose inachevée."]},
    "conj": {
        "past": ["En pratique, le sujet est peut-être revenu un moment. S’il vous occupe encore, il y a là quelque chose à changer ou à terminer."],
        "future": ["En pratique, le sujet peut revenir un moment. C’est une bonne occasion de terminer ce qui est commencé ou de décider de continuer sans cela.",
                   "En pratique, vous pourrez voir combien vous avez changé depuis la première fois et décider de ce qui reste à faire."]},
}
# Un exemple pour la dernière vague tendue, propre à chaque planète.
NEAR_EXAMPLE = {
    "Mars": "vous voudrez peut-être de nouveau répondre durement ou tout faire à la hâte. Si vous savez déjà faire une pause, elle vous aidera encore cette fois ; sinon, c’est l’occasion d’essayer.",
    "Jupiter": "vous voudrez peut-être de nouveau accepter plus que vous ne pouvez porter. Si vous avez déjà appris à compter votre temps, le choix sera facile ; sinon, commencez par un « non ».",
    "Saturn": "une tâche peut de nouveau prendre du retard, ou vos obligations s’accumuler. Si vous avez déjà réparti la charge, cela passera plus calmement ; sinon, vous verrez quoi confier à d’autres ou remettre à plus tard.",
    "Uranus": "vous voudrez peut-être de nouveau tout changer d’un coup, ou un plan peut tomber à l’eau. Si vous vous êtes déjà donné plus de liberté, cela vous gênera moins ; sinon, commencez par un petit changement.",
    "Neptune": "des doutes peuvent revenir, ou la clarté manquer. Si vous avez déjà l’habitude de vérifier les faits, appuyez-vous sur eux ; sinon, ne vous pressez pas de décider et demandez des précisions.",
    "Pluto": "quelqu’un peut mettre à l’épreuve une limite que vous avez posée. Si vous avez déjà appris à dire « non » avec calme, tenez simplement votre décision. Si c’est encore difficile, vous aurez l’occasion de vous entendre autrement.",
}

# Un seul point au plus près, et il est passé : l’influence s’éteint.
FADING = {
    "hard": ["{planet} est passé au plus près le {d} : la tension s’adoucit donc peu à peu. En pratique, il est maintenant plus facile de revoir avec sobriété ce qui semblait alors urgent et de décider ce qu’il faut vraiment changer.",
             "{planet} est passé au plus près le {d} : la tension s’adoucit donc peu à peu. En pratique, il est maintenant plus facile de reprendre avec calme une conversation ou une décision pour laquelle les forces manquaient alors."],
    "soft": ["{planet} est passé au plus près le {d} : cet appui s’éteint donc peu à peu. En pratique, il est bon de terminer bientôt ce que vous avez commencé alors, tant que cela vient encore facilement.",
             "{planet} est passé au plus près le {d} : cet appui s’éteint donc peu à peu. En pratique, les bons changements ne disparaîtront pas, et c’est désormais à vos propres actes de les porter."],
    "conj": ["{planet} est passé au plus près le {d} : l’influence s’éteint donc peu à peu. En pratique, vous pouvez maintenant mesurer avec calme ce qui a changé et choisir ce que vous gardez dans votre vie.",
             "{planet} est passé au plus près le {d} : l’influence s’éteint donc peu à peu. En pratique, les premières impressions sont retombées, et l’on voit mieux quelle part du neuf vous est vraiment nécessaire."],
}

# La répétition de la même paire : la date de la vague précédente ; le temps du verbe suit la date choisie.
REPEAT = {"past": "La vague précédente de ce genre a eu lieu autour du {d}. ",
          "future": "La vague précédente de ce genre vient autour du {d}. "}
REPEAT_MEANS = {
    "hard": {
        "past": ["Si quelque chose est resté sans solution alors, vous savez cette fois à quoi vous attendre et pouvez agir avec plus de calme.",
                 "Rappelez-vous ce qui a été utile alors et ce qui n’a fait qu’ajouter de la tension : cette expérience vous servira encore.",
                 "Si la même dispute revient, essayez de répondre autrement que la fois précédente."],
        "future": ["Remarquez alors ce qui vous touche le plus : il sera plus facile de vous préparer cette fois-ci.",
                   "Notez alors ce qui vous aide et ce qui ne fait qu’ajouter de la tension : la note vous servira cette fois-ci.",
                   "Si quelque chose reste alors sans solution, vous pourrez y revenir cette fois-ci avec plus de calme."]},
    "soft": {
        "past": ["Si quelque chose a marché alors, vous pouvez cette fois faire le pas suivant ; sinon, essayez de nouveau.",
                 "Rappelez-vous ce qui venait facilement alors : c’est sans doute là qu’il est bon de profiter encore de l’appui.",
                 "Si vous avez hésité alors et laissé passer l’occasion, vous pouvez y revenir maintenant."],
        "future": ["Si vous commencez alors quelque chose, vous pourrez le continuer cette fois-ci ; et si cela ne réussit pas, vous aurez une autre occasion.",
                   "Remarquez alors ce qui vient facilement : vous pourrez faire de même cette fois-ci avec plus d’audace.",
                   "Vous pouvez alors essayer un peu, et développer cette fois-ci ce qui vous a plu."]},
    "conj": {
        "past": ["Si vous avez commencé alors quelque chose de nouveau, vous pouvez cette fois faire le pas suivant. Par exemple, développer ce qui a marché ou changer ce qui n’a pas marché.",
                 "Comparez ce qui a changé depuis : il est ainsi plus facile de voir où mettre vos forces maintenant."],
        "future": ["Si vous commencez alors quelque chose de nouveau, vous pourrez cette fois-ci faire le pas suivant. Par exemple, développer ce qui a marché ou changer ce qui n’a pas marché.",
                   "C’est alors un bon moment pour commencer et, cette fois-ci, pour regarder ce qui a réussi et décider de la suite."]},
}

# Quand il n’y a ni vagues ni répétition : ce que cela veut dire dans la vie de tous les jours. Ce n’est pas un conseil.
PRACTICE_MAX = 2       # pas plus souvent dans une lecture de transits ; après, le point se termine par le texte d’auteur
PRACTICE = {
    "Mars": {
        "soft": ["En pratique, ce qui demande d’habitude un coup de pouce est plus facile : il suffit d’y aller et de le faire.",
                 "En pratique, ce peut être un jour ordinaire où vous osez enfin faire le premier pas.",
                 "En pratique, vous remarquerez peut-être que vous hésitez moins avant de commencer."],
        "conj": ["En pratique, l’énergie monte vite et demande une tâche claire, faute de quoi elle part en agitation.",
                 "En pratique, vous aurez peut-être du mal à rester sans rien faire avant de vous mettre à l’ouvrage.",
                 "En pratique, vous passez de l’idée à l’action plus vite que d’habitude."],
        "hard": ["En pratique, des détails que vous ne remarqueriez même pas un autre jour peuvent vous agacer.",
                 "En pratique, il peut sembler que tout le monde traîne ou vous gêne exprès, alors que ce n’est souvent que votre fatigue.",
                 "En pratique, une dispute peut s’allumer pour une broutille, même si la vraie cause est ailleurs."],
    },
    "Jupiter": {
        "soft": ["En pratique, ce peut être des choses simples : un conseil au bon moment, un bon contact ou un « oui » facile à votre demande.",
                 "En pratique, la chance vient plus souvent quand vous demandez ou allez vers quelqu’un de vous-même.",
                 "En pratique, vous remarquerez peut-être que les gens acceptent plus volontiers de vous aider."],
        "conj": ["En pratique, il y a plus de possibilités que d’habitude, et l’essentiel est de choisir celles qui sont vraiment à vous.",
                 "En pratique, ce peut être une invitation ou une idée après laquelle vos projets habituels semblent trop petits.",
                 "En pratique, vous voudrez peut-être plus que ce qui semblait possible jusqu’ici."],
        "hard": ["En pratique, il est facile de dire « oui » à tout à la fois et de découvrir ensuite que le temps et les forces manquent.",
                 "En pratique, une très bonne idée peut se révéler plus chère ou plus longue qu’il ne semblait au début.",
                 "En pratique, il peut être difficile de s’arrêter à temps : dans les achats, les promesses ou le nombre de tâches."],
    },
    "Saturn": {
        "soft": ["En pratique, des pas petits et réguliers sont les plus utiles : ils donneront un résultat sur lequel vous pourrez vous appuyer ensuite.",
                 "En pratique, il est plus facile de tenir un plan, et ce que vous faites maintenant ne sera pas à refaire.",
                 "En pratique, vous remarquerez peut-être qu’une tâche compliquée est devenue une simple suite d’étapes claires."],
        "conj": ["En pratique, vos obligations peuvent augmenter, et l’on voit lesquelles valent vraiment vos forces.",
                 "En pratique, le résultat vient lentement, et ce que vous faites avec soin durera longtemps.",
                 "En pratique, il faudra peut-être renoncer au superflu pour mener l’essentiel jusqu’au bout."],
        "hard": ["En pratique, une tâche connue peut prendre plus de temps que prévu. Cela ne veut pas dire que vous faites quelque chose de travers.",
                 "En pratique, il peut sembler que personne ne vous soutient, alors que souvent les gens ne savent simplement pas que vous avez besoin d’aide.",
                 "En pratique, les points faibles de vos projets deviennent visibles, et mieux vaut les corriger maintenant que plus tard."],
    },
    "Uranus": {
        "soft": ["En pratique, une solution nouvelle peut apparaître là où vous faites tout de la même façon depuis des années.",
                 "En pratique, un changement que vous craigniez peut se révéler plus simple qu’il ne semblait.",
                 "En pratique, vous croiserez peut-être une personne ou une idée qui suggère une autre façon de vivre votre vie habituelle."],
        "conj": ["En pratique, ce qui vous convenait depuis des années peut soudain devenir trop étroit.",
                 "En pratique, les plans peuvent changer plus vite que vous ne vous y habituez.",
                 "En pratique, une chose que vous n’auriez jamais attendue de vous peut vous attirer."],
        "hard": ["En pratique, vous voudrez peut-être tout laisser d’un coup, alors qu’il suffit en réalité de changer une seule chose.",
                 "En pratique, les plans peuvent tomber à l’eau au dernier moment : une solution de secours protégera votre tranquillité.",
                 "En pratique, des règles qui semblaient normales jusqu’ici peuvent vous agacer."],
    },
    "Neptune": {
        "soft": ["En pratique, une bonne idée peut venir pendant une promenade, en musique ou en rêve, et non au bureau.",
                 "En pratique, vous comprendrez peut-être mieux les gens, même quand ils ne disent pas tout.",
                 "En pratique, il peut être plus facile de reposer votre âme et de voir la beauté d’un jour ordinaire."],
        "conj": ["En pratique, la limite entre ce que vous voulez et ce qui est réel s’amincit : comparer les sentiments aux faits aide.",
                 "En pratique, vous absorberez peut-être davantage l’humeur des autres : il vous faut donc plus de calme.",
                 "En pratique, des choses sans utilité visible peuvent vous inspirer davantage : la musique, l’art, la prière."],
        "hard": ["En pratique, la clarté peut manquer malgré vos efforts : parfois, la réponse n’a pas encore mûri.",
                 "En pratique, vous entendrez peut-être une promesse là où l’autre a seulement voulu dire « peut-être ».",
                 "En pratique, la fatigue peut venir plus vite que d’habitude, et c’est un signe qu’il faut vous reposer plus souvent."],
    },
    "Pluto": {
        "soft": ["En pratique, une chose que vous craigniez d’entreprendre depuis des années peut se révéler tout à fait faisable.",
                 "En pratique, vous parlerez peut-être plus calmement et plus brièvement, et l’on vous écoutera davantage.",
                 "En pratique, il peut devenir plus facile de quitter ce qui vous prend des forces depuis longtemps."],
        "conj": ["En pratique, le retour à l’ancienne façon de vivre n’est peut-être plus possible, et la nouvelle prend forme peu à peu.",
                 "En pratique, vous verrez peut-être à quoi vous vous accrochez seulement par peur.",
                 "En pratique, les changements peuvent être lents, et ils touchent ce qui n’a pas bougé depuis longtemps."],
        "hard": ["En pratique, il peut sembler qu’il faut gagner ou se rendre, alors qu’il y a souvent une troisième voie.",
                 "En pratique, plus vous essayez de tout contrôler, plus vite vient la fatigue.",
                 "En pratique, il faudra peut-être lâcher ce qui ne marche plus, même si c’est une habitude de longue date."],
    },
}

FRAGMENT_TABLES = ("HOUSE_PASS_TEXT", "LINK_START", "LINK", "LINK_AGAIN", "NATAL", "WHICH", "OWNER", "FACET",
                   "WHERE_LEAD", "ASPECT_EXACT", "ASPECT_NO", "TIMES", "TIMES_OPEN", "WAVES", "THEME", "NEAR_EXAMPLE",
                   "WHOLE_LEAD")
