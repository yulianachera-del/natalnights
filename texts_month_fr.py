"""« Votre mois » en français (02.01.2027) : les mêmes événements que texts_month (fr_month.py les compose avec les données
de month.py), écrits en français avec la même voix pratique : des textes courts, car les transits rapides durent d’un à
trois jours. On dit « vous », sans genre de qui lit.

fr_month.transit_item compose chaque événement ainsi :
  1) la maison que traverse la planète du ciel : « {Planète} traverse votre maison N : {HOUSE_FOCUS} » ;
  2) l’aspect à un point du thème : « Ce jour-là, {VERB} {POINT}, qui montre {POINT_ROLE} » ;
  3) la maison de ce point dans le thème natal : « … est en maison N : cela touche {HOUSE_ABOUT} » ;
  4) la conclusion « C’est pourquoi {RESULT} » et un conseil.
Mars a ses propres textes (MARS_TEXT, MARS_STEP), comme en anglais et en espagnol. Les tables en minuscules sont des
fragments de phrases (FRAGMENT_TABLES).
"""

TITLE = "Votre mois"
LEAD = "Un calendrier de 30 jours : où passe la Lune, et quels jours comptent pour votre thème."
BUTTON = "Calculer le mois"
DAY_LABEL = "Premier jour"
DAY_HELP = "Le calendrier commence ce jour-là et couvre 30 jours."
EMPTY = ("Choisissez le premier jour et cliquez sur « Calculer le mois ». Vous verrez un calendrier de 30 jours : la maison de votre thème "
         "que traverse la Lune, les aspects exacts du Soleil, de Mercure, de Vénus et de Mars à votre thème, la nouvelle et la pleine "
         "lune, et les jours où une planète change de direction.")
HINT = "Cliquez sur un jour pour voir ses événements sous le calendrier."
QUIET_DAY = "Ce jour-là, pas d’aspect particulier : la Lune poursuit simplement son chemin dans vos maisons."
QUIET_DAYS = "Jours sans aspect particulier, où la Lune poursuit simplement son chemin dans vos maisons : {days}."   # PDF
SLOW_NOTE = ("Les planètes lentes (de Jupiter à Pluton) agissent pendant des mois, et non des jours : elles sont expliquées à l’étape "
             "« Votre année · transits », dans « Le ciel à la date choisie ».")
SLOW_LINK = "« Votre année · transits »"
ACCURACY = ("Les jours suivent l’heure de votre ordinateur. La maison de la Lune est celle de midi UTC ; la nouvelle et la pleine lune "
            "sont données à un jour près. Le jour où une planète change de direction vient du moment exact calculé par la bibliothèque.")
STEPS_LABEL = "Autour du {day}"
WEEKDAYS = ["lun.", "mar.", "mer.", "jeu.", "ven.", "sam.", "dim."]
WEEKDAYS_FULL = ["lundi", "mardi", "mercredi", "jeudi", "vendredi", "samedi", "dimanche"]
LEGEND = [("soft", "soutien"), ("conj", "conjonction"), ("hard", "tension")]
LEGEND_MOON_HOUSE = "la maison de votre thème que traverse la Lune"
LEGEND_MOON_SIGN = "le signe où se trouve la Lune"
LEGEND_NEW, LEGEND_FULL, LEGEND_STATION = "nouvelle lune", "pleine lune", "une planète change de direction"
LEGEND_INGRESS = "le Soleil passe dans votre maison suivante"
MOON_IN_HOUSE = "La Lune dans votre maison {h}"
MOON_IN_SIGN = "La Lune {loc}"

NAME = {"Sun": "Soleil", "Moon": "Lune", "Mercury": "Mercure", "Venus": "Vénus", "Mars": "Mars", "Jupiter": "Jupiter",
        "Saturn": "Saturne", "Uranus": "Uranus", "Neptune": "Neptune", "Pluto": "Pluton", "Ascendant": "Ascendant",
        "Medium_Coeli": "MC"}
THE = {"Sun": "le Soleil", "Moon": "la Lune", "Ascendant": "l’Ascendant", "Medium_Coeli": "le MC"}   # « le Soleil traverse »
ASPECT = {"conjunction": "conjonction", "sextile": "sextile", "square": "carré", "trine": "trigone",
          "opposition": "opposition"}

POINT = {"Sun": "votre Soleil natal", "Moon": "votre Lune natale", "Mercury": "votre Mercure natal",
         "Venus": "votre Vénus natale", "Mars": "votre Mars natal", "Jupiter": "votre Jupiter natal",
         "Saturn": "votre Saturne natal", "Uranus": "votre Uranus natal", "Neptune": "votre Neptune natal",
         "Pluto": "votre Pluton natal", "Ascendant": "votre Ascendant", "Medium_Coeli": "votre MC"}
WHICH = {"Ascendant": "le point qui montre", "Medium_Coeli": "le point qui montre"}       # les autres : « qui montre »
POINT_ROLE = {
    "Sun": "où va votre énergie et ce que vous voulez pour vous",
    "Moon": "ce dont vous avez besoin pour être bien",
    "Mercury": "comment vous pensez et trouvez un accord",
    "Venus": "ce qui vous est agréable et précieux",
    "Mars": "comment vous agissez et vous défendez",
    "Jupiter": "où vous voulez grandir",
    "Saturn": "où vous prenez des responsabilités",
    "Uranus": "où il vous faut de la liberté et du changement",
    "Neptune": "où vous rêvez et percevez les choses avec plus de finesse",
    "Pluto": "où se trouvent vos sentiments les plus profonds et votre envie de contrôle",
    "Ascendant": "comment vous commencez les choses et quelle impression vous donnez",
    "Medium_Coeli": "votre direction professionnelle et votre place parmi les autres",
}

VERB = {"trine": "forme un angle harmonieux avec {point}", "sextile": "forme un angle harmonieux avec {point}",
        "square": "forme un angle tendu avec {point}", "opposition": "se place en face de {point}",
        "conjunction": "rejoint {point}", "conjunction_angle": "passe sur {point}"}
SENTENCE_ASPECT = "Ce jour-là, {subject}{verb}, {which} {role}."       # {subject} : « la planète » ou « Mercure »
SENTENCE_ASPECT_SAME = "Le même jour, {planet} {verb}, {which} {role}."   # deuxième événement de la même planète
SUBJECT_AGAIN = "la planète"                                            # après la phrase de la maison
SENTENCE_HOUSE = "{Planet} traverse votre maison {h} : {focus}."
SENTENCE_HOUSE_AGAIN = "{Planet} traverse toujours votre maison {h}, comme autour du {first}."
SENTENCE_NATAL = "Dans votre thème natal, {point} est en maison {h} : cela touche {about}."
SENTENCE_RESULT = "C’est pourquoi {result}."
AGAIN = ("Une nouvelle fois, {planet} {verb}, comme autour du {prev}. Vous pouvez donc revenir à ce qui s’est ouvert alors et terminer ce "
         "que vous avez commencé.")

HOUSE_ABOUT = {
    1: "ce que vous ressentez, votre image et les nouveaux départs", 2: "l’argent, les revenus et la valeur que vous vous accordez",
    3: "les conversations, les apprentissages et votre entourage", 4: "le foyer, la famille et votre base intérieure",
    5: "la création, les loisirs et ce qui vous donne de la joie", 6: "le travail quotidien, les habitudes et la santé",
    7: "le couple et les accords avec les autres", 8: "la confiance, l’intimité et l’argent partagé",
    9: "les études, les voyages et votre vision de la vie", 10: "la carrière et la réputation",
    11: "les amis, les groupes et les projets d’avenir", 12: "le repos, la solitude et votre monde intérieur",
}

HOUSE_FOCUS = {
    "Sun": {
        1: "l’attention se porte sur vous, sur vos désirs, votre image et votre forme",
        2: "l’attention se porte sur l’argent, les revenus et ce qui a de la valeur pour vous",
        3: "l’attention se porte sur les conversations, les apprentissages et ce qui est proche",
        4: "l’attention se porte sur le foyer, la famille et le repos",
        5: "l’attention se porte sur la création, les loisirs et ce qui vous rend la joie",
        6: "l’attention se porte sur les tâches de travail, les habitudes et la santé",
        7: "l’attention se porte sur le couple, les accords et les décisions communes",
        8: "l’attention se porte sur la confiance, l’intimité et l’argent partagé",
        9: "l’attention se porte sur les études, les voyages et les grandes questions de sens",
        10: "l’attention se porte sur la carrière, les buts et le regard des autres",
        11: "l’attention se porte sur les amis, les groupes et les projets d’avenir",
        12: "l’attention se porte sur le repos, le calme et le bilan de ce que vous avez vécu",
    },
    "Mercury": {
        1: "vos pensées tournent autour de vous et de la façon dont on vous voit",
        2: "vos pensées et vos conversations reviennent plus souvent à l’argent, aux achats et aux revenus",
        3: "il y a plus de conversations, de messages et de petites affaires, et votre esprit va vite",
        4: "les conversations reviennent plus souvent au foyer, à la famille et aux affaires de la maison",
        5: "vos pensées vont vers des idées créatives, des loisirs et ce qui vous plaît",
        6: "votre esprit s’occupe des détails du travail, des listes et des habitudes",
        7: "il y a plus de conversations et d’accords avec les autres",
        8: "vos pensées vont plus profond, vers l’argent partagé, la confiance et les sujets difficiles",
        9: "votre esprit cherche du neuf, des études, des voyages et un regard plus large",
        10: "vos pensées et vos conversations reviennent plus souvent au travail, aux projets et à la carrière",
        11: "il y a plus d’échanges avec les amis, les groupes et les esprits proches",
        12: "vos pensées se tournent vers le dedans, et il vous faut du calme pour y voir clair",
    },
    "Venus": {
        1: "il est plus facile de plaire, et l’envie vient de prendre soin de vous",
        2: "les achats agréables vous tentent, et vous pensez davantage à l’argent",
        3: "les conversations se réchauffent, et il est plus facile de s’entendre avec l’entourage",
        4: "vous voulez un foyer accueillant et de la chaleur en famille",
        5: "vous voulez plus de joie, de création et de loisirs",
        6: "les relations de travail s’adoucissent, et l’envie vient de mettre de l’ordre dans le quotidien",
        7: "les relations et le couple passent au premier plan",
        8: "l’intimité et la confiance comptent davantage, et l’argent partagé devient un sujet délicat",
        9: "le neuf vous attire, avec les voyages, les études et d’autres cultures",
        10: "il est plus facile de nouer des contacts de travail et de faire bonne impression",
        11: "les amis, les projets communs et la bonne compagnie vous attirent",
        12: "vous voulez du calme, du temps à part et des plaisirs simples et tranquilles",
    },
}

RESULT = {
    "Sun": {
        "Sun": {
            "conj": ("votre énergie et vos désirs vont dans le même sens, et il est facile de sentir ce que vous voulez pour votre nouvelle "
                     "année de vie", "notez deux ou trois buts pour le temps qui reste jusqu’à votre prochain anniversaire"),
            "soft": ("il est plus facile d’agir avec assurance, car vos désirs et les circonstances du jour ne tirent pas dans des sens "
                     "opposés", "occupez-vous d’une chose qui compte pour vous, et non pour les autres"),
            "hard": ("les circonstances peuvent sembler vous éloigner de votre but, et il faudra choisir",
                     "nommez une chose que vous voulez maintenant et faites un petit pas vers elle"),
        },
        "Moon": {
            "conj": ("vos sentiments et vos intentions coïncident, et il est plus facile de savoir ce qu’il vous faut vraiment",
                     "prenez soin de vous comme vous en avez envie : du sommeil, du calme, un plat préféré ou une rencontre"),
            "soft": ("il est plus facile d’être en paix avec vous, car ce qu’il faut faire ne heurte pas votre humeur",
                     "faites pour votre foyer ou vos proches une chose qui vous plaît aussi"),
            "hard": ("le choc entre vos obligations et vos propres besoins peut s’aiguiser. La fatigue ou une blessure peuvent se sentir "
                     "plus que d’habitude", "ne prenez pas de décision importante à chaud ; dites d’abord à une personne de confiance ce qui "
                                            "vous inquiète"),
        },
        "Mercury": {
            "conj": ("vos pensées sont plus claires et vos mots portent mieux. C’est un bon jour pour expliquer votre position",
                     "ayez la conversation ou écrivez le message que vous remettez à plus tard"),
            "soft": ("il est plus facile de s’entendre et de faire passer votre idée sans discussions inutiles",
                     "notez l’idée qui vous tourne dans la tête et montrez-la à quelqu’un"),
            "hard": ("il est facile de parler plus durement que prévu, ou de s’accrocher à son opinion",
                     "avant de répondre dans une dispute, relisez votre message et enlevez les mots durs"),
        },
        "Venus": {
            "conj": ("l’envie vient d’une chose agréable, et les gens répondent plus volontiers avec chaleur",
                     "offrez-vous ou offrez un petit plaisir, ou passez la soirée comme vous l’aimez"),
            "soft": ("tout ce qui touche aux relations, à la beauté ou à l’argent coule mieux",
                     "organisez une rencontre agréable ou donnez du temps à votre image"),
            "hard": ("l’envie de plaisir peut heurter vos obligations, et la tentation de dépenser plus que prévu est là",
                     "avant un achat imprévu, remettez la décision à demain"),
        },
        "Mars": {
            "conj": ("il y a plus d’énergie, et aussi plus d’impatience ; il est facile de se presser ou de se disputer",
                     "mettez votre énergie dans l’exercice ou dans une chose que vous voulez commencer depuis longtemps"),
            "soft": ("vous avez assez de force et de décision pour mener une tâche jusqu’au bout",
                     "prenez une tâche qui demande un effort et menez-la à un résultat"),
            "hard": ("il est facile de s’irriter et de trop pousser, et les disputes s’allument plus vite",
                     "dépensez l’énergie dans le sport ou un travail physique, et laissez les conversations tendues pour demain"),
        },
        "Jupiter": {
            "conj": ("vous voyez les choses avec plus d’optimisme et voulez élargir vos possibilités",
                     "envoyez une candidature, proposez une idée ou demandez une chance qui vous semble grande"),
            "soft": ("il est plus facile de voir les occasions et de recevoir un appui",
                     "dites oui à une occasion d’apprendre quelque chose de nouveau"),
            "hard": ("il est facile de surestimer ses forces et de trop promettre",
                     "avant un nouvel engagement, vérifiez que vous avez du temps pour lui"),
        },
        "Saturn": {
            "conj": ("les exigences peuvent sembler plus grandes que les forces, mais on voit bien ce qui compte vraiment",
                     "choisissez une affaire à mettre en ordre et donnez-lui votre temps"),
            "soft": ("il est plus facile de garder un effort régulier et de bien faire les choses",
                     "planifiez une chose importante une semaine à l’avance et faites le premier pas"),
            "hard": ("le poids de vos obligations ou la critique de quelqu’un peut se faire sentir",
                     "ne portez pas ce qui n’est pas à vous ; faites l’essentiel et reposez-vous"),
        },
        "Uranus": {
            "conj": ("vous voulez du changement et de la liberté, et les limites habituelles peuvent vous sembler étroites",
                     "changez une petite chose dans votre journée habituelle"),
            "soft": ("il est plus facile d’essayer du neuf et de chercher des solutions inattendues",
                     "essayez une nouvelle façon de faire une chose connue"),
            "hard": ("les projets peuvent changer d’un coup, et l’envie de tout laisser peut venir",
                     "gardez du temps libre dans votre agenda pour l’imprévu, et ne cassez pas d’un geste ce qui marche déjà"),
        },
        "Neptune": {
            "conj": ("votre sensibilité est plus vive, et la limite entre le rêve et la réalité plus mince",
                     "faites une place à la musique, à la création ou à une promenade, et relisez deux fois les documents importants"),
            "soft": ("il est plus facile de sentir les gens et de créer",
                     "faites quelque chose de créatif ou aidez une personne qui en a besoin"),
            "hard": ("il est facile de se fatiguer, de s’embrouiller ou de croire à ce qui n’existe pas",
                     "vérifiez les promesses et les faits avant de vous y fier"),
        },
        "Pluto": {
            "conj": ("ce qui arrive peut vous toucher en profondeur, et l’envie de tout contrôler grandit",
                     "remarquez où vous cherchez à tout contrôler et lâchez au moins une petite chose"),
            "soft": ("vous avez la force de changer ce qui vous gêne depuis longtemps",
                     "débarrassez-vous d’un objet ou d’une habitude qui vous prend de l’énergie"),
            "hard": ("des heurts d’influence et de contrôle sont possibles, et la tension se sent plus fort",
                     "n’entrez pas dans une lutte pour savoir qui commande ; dites calmement et clairement ce que vous voulez"),
        },
        "Ascendant": {
            "conj": ("on vous voit davantage, et il est plus facile de vous faire connaître",
                     "montrez votre travail ou votre idée, ou commencez quelque chose de nouveau"),
            "soft": ("il est plus facile de faire bonne impression et de trouver un terrain commun",
                     "allez à une rencontre ou un événement où vous pouvez faire des connaissances"),
            "hard": ("vos désirs peuvent ne pas répondre à ce que les autres attendent de vous",
                     "avant d’accepter le plan de quelqu’un, vérifiez s’il vous convient"),
        },
        "Medium_Coeli": {
            "conj": ("la carrière et les buts passent au premier plan, et vos efforts se remarquent davantage",
                     "montrez les résultats de votre travail à ceux dont dépend votre évolution professionnelle"),
            "soft": ("il est plus facile de voir comment vos compétences mènent à votre but, et de le dire à voix haute",
                     "notez une compétence pour laquelle on vous paierait, et réfléchissez où la montrer"),
            "hard": ("le travail et la vie personnelle peuvent tirer dans des sens différents",
                     "notez combien de temps va au travail et combien à vous, et ajustez l’un des deux"),
        },
    },
    "Mercury": {
        "Sun": {
            "conj": ("il est plus facile de mettre en mots ce que vous voulez et de le dire à voix haute",
                     "parlez de vos projets à quelqu’un dont l’avis compte pour vous"),
            "soft": ("vos mots sont convaincants, et on vous écoute volontiers",
                     "réglez une chose dont vous voulez parler depuis longtemps"),
            "hard": ("vos pensées peuvent ne pas suivre vos désirs, et il est facile d’entendre des critiques dans les conversations",
                     "écoutez l’autre avis jusqu’au bout avant de défendre le vôtre"),
        },
        "Moon": {
            "conj": ("il est plus facile de mettre des mots sur les sentiments",
                     "dites à une personne de confiance ce qui vous inquiète, ou écrivez-le pour vous"),
            "soft": ("les conversations avec la famille et les proches coulent plus doucement",
                     "appelez un proche ou un ami simplement pour parler"),
            "hard": ("la tête et le cœur tirent dans des sens différents. Il est facile de dire une chose que l’on regrette ensuite",
                     "dans une conversation difficile, nommez d’abord vos sentiments, puis les faits"),
        },
        "Mercury": {
            "conj": ("votre esprit est très actif, et l’envie vient de tout faire à la fois",
                     "mettez toutes vos idées dans une liste et choisissez-en une"),
            "soft": ("il est facile d’apprendre, d’écrire et de trouver un accord",
                     "commencez le livre ou le cours qui vous attend"),
            "hard": ("des malentendus et des confusions sont possibles dans les messages ou les accords",
                     "relisez un message important avant de l’envoyer et confirmez les accords par écrit"),
        },
        "Venus": {
            "conj": ("il est plus facile de parler des sentiments, et les mots aimables touchent leur but",
                     "dites à quelqu’un le bien que vous pensez de lui depuis longtemps"),
            "soft": ("les conversations sur l’argent et les relations se passent calmement",
                     "parlez de projets ou d’achats communs tant que l’échange est facile"),
            "hard": ("des disputes sur l’argent ou les goûts peuvent surgir",
                     "avant un achat commun, mettez-vous d’accord sur la somme avec l’autre personne"),
        },
        "Mars": {
            "conj": ("les mots sortent vite et piquent, et la patience diminue",
                     "dans une dispute, faites une pause avant de répondre"),
            "soft": ("il est plus facile de décider vite et de passer des mots aux actes",
                     "terminez une affaire qui demande une conversation décidée"),
            "hard": ("il est facile de se disputer pour un détail ou de parler plus durement qu’il ne faut",
                     "remettez à demain une conversation qui s’échauffe, et redoublez de prudence sur la route, car la hâte est mauvaise "
                     "conseillère"),
        },
        "Jupiter": {
            "conj": ("vous pensez en grand, et des projets ambitieux apparaissent",
                     "notez une grande idée et le premier pas réaliste vers elle"),
            "soft": ("il est facile d’apprendre, de partager ce que vous savez et de conclure un bon accord",
                     "inscrivez-vous à un cours ou à un conseil qui vous aide à grandir"),
            "hard": ("il est facile de trop promettre ou de mal estimer le temps et l’argent que prendra une idée",
                     "avant d’accepter un nouveau projet, comptez combien d’heures et d’argent il prendra vraiment"),
        },
        "Saturn": {
            "conj": ("vos pensées deviennent plus sérieuses, et l’envie vient de tout bien peser",
                     "faites un plan pour le mois et mettez-y une tâche difficile"),
            "soft": ("il est facile de se concentrer sur un travail intellectuel exigeant",
                     "occupez-vous des papiers ou des comptes qui demandent du soin"),
            "hard": ("il peut sembler que personne ne vous écoute et que tout avance lentement",
                     "divisez une tâche difficile en petites parties et faites-en une aujourd’hui"),
        },
        "Uranus": {
            "conj": ("des idées et des solutions inattendues surgissent",
                     "notez une idée inattendue, même si elle vous paraît étrange"),
            "soft": ("il est facile de voir une issue peu courante",
                     "essayez de résoudre un vieux problème d’une façon tout à fait différente"),
            "hard": ("les pensées sautent d’un sujet à l’autre, et les plans changent au dernier moment",
                     "laissez une marge entre vos rendez-vous et vérifiez si quelque chose a changé"),
        },
        "Neptune": {
            "conj": ("l’imagination est plus riche, même si les pensées sont moins claires",
                     "gardez ce jour pour les idées créatives, et signez les papiers importants à un autre moment"),
            "soft": ("il est plus facile de sentir ce qui n’est pas dit et de trouver des mots pour le subtil",
                     "écrivez quelque chose de créatif ou ayez simplement une conversation à cœur ouvert"),
            "hard": ("il est facile de mal comprendre quelqu’un, ou que l’on vous comprenne mal",
                     "confirmez les accords par écrit et ne vous fiez pas à un « il me semble »"),
        },
        "Pluto": {
            "conj": ("les conversations vont au fond, et votre esprit touche le cœur des choses",
                     "posez la question que vous voulez éclaircir depuis longtemps"),
            "soft": ("il est facile d’aller au fond d’une affaire et de convaincre",
                     "prenez une question qui vous occupe depuis longtemps et menez-la jusqu’à une réponse"),
            "hard": ("les conversations peuvent tourner à la lutte pour avoir raison",
                     "si une conversation devient une pression, dites que vous la reprendrez plus tard"),
        },
        "Ascendant": {
            "conj": ("vous parlez de vous avec plus d’assurance, et on vous remarque",
                     "présentez votre idée ou votre travail à ceux que cela pourrait intéresser"),
            "soft": ("il est facile de trouver un terrain commun avec des gens nouveaux",
                     "écrivez à une personne que vous voulez mieux connaître depuis longtemps"),
            "hard": ("vos mots peuvent être reçus autrement que vous ne le vouliez",
                     "dans une conversation importante, demandez comment on vous a compris"),
        },
        "Medium_Coeli": {
            "conj": ("les conversations de travail pèsent davantage, et vos idées se remarquent",
                     "parlez de vos projets professionnels à quelqu’un qui peut vous aider"),
            "soft": ("il est plus facile de s’entendre au travail et de montrer ce que vous savez",
                     "présentez à vos collègues une idée à laquelle vous pensez"),
            "hard": ("les conversations de travail peuvent être tendues, et les affaires de la maison peuvent gêner le travail",
                     "gardez les conversations de travail importantes pour un moment où rien ne vous distrait"),
        },
    },
    "Venus": {
        "Sun": {
            "conj": ("vous voulez de la joie et de la chaleur, et votre compagnie est recherchée",
                     "passez du temps avec quelqu’un auprès de qui vous êtes bien"),
            "soft": ("il est plus facile de recevoir chaleur et soutien",
                     "demandez de l’aide ou un conseil : on vous répond volontiers en ce moment"),
            "hard": ("l’envie de plaire peut mettre de côté vos propres buts",
                     "remarquez quand vous dites oui seulement pour ne décevoir personne"),
        },
        "Moon": {
            "conj": ("vos sentiments s’adoucissent, et vous voulez une ambiance accueillante",
                     "rendez votre maison plus douce : des fleurs, un plat préféré, une soirée calme"),
            "soft": ("il est plus facile de montrer de la tendresse et d’accepter le soin des autres",
                     "faites une chose agréable pour votre famille ou pour vous"),
            "hard": ("votre sensibilité est plus vive, et une petite blessure peut gâcher votre humeur",
                     "si une chose vous a fait mal, dites-le avec douceur au lieu d’attendre que cela passe"),
        },
        "Mercury": {
            "conj": ("les conversations se réchauffent, et vos mots se font plus délicats",
                     "écrivez à quelqu’un des mots chaleureux ou remerciez-le"),
            "soft": ("il est facile de trouver un accord et de lever un malentendu",
                     "faites la paix avec quelqu’un après une dispute récente"),
            "hard": ("il peut être difficile de dire une vérité gênante, par crainte d’abîmer la relation",
                     "dites ce que vous pensez, avec des mots doux"),
        },
        "Venus": {
            "conj": ("ce qui vous est agréable et précieux se renouvelle, dans les goûts, les relations et le rapport à l’argent",
                     "demandez-vous ce qui vous plaît vraiment dans vos relations et vos dépenses, et changez une chose"),
            "soft": ("les relations et le plaisir de vivre viennent facilement",
                     "faites-vous plaisir sans culpabilité"),
            "hard": ("des doutes sur vos relations ou vos dépenses peuvent surgir",
                     "ne décidez pas à la hâte d’une relation ou d’un gros achat ; donnez-vous quelques jours"),
        },
        "Mars": {
            "conj": ("la passion et l’envie d’agir pour ce que vous aimez apparaissent",
                     "faites une chose créative ou sportive avec quelqu’un qui vous intéresse"),
            "soft": ("il est plus facile d’unir désir et action, et, dans les relations, tendresse et initiative",
                     "faites le premier pas dans un projet ou une relation où vous hésitiez"),
            "hard": ("dans les relations, des étincelles sont possibles, de la passion à la dispute",
                     "si la tension monte, passez à l’exercice ou à une tâche commune au lieu de discuter"),
        },
        "Jupiter": {
            "conj": ("la générosité et l’optimisme grandissent",
                     "invitez quelqu’un ou faites-vous plaisir, sans sortir de votre budget"),
            "soft": ("il est facile de recevoir un appui et de bonnes nouvelles",
                     "profitez d’une rencontre qui peut vous ouvrir de nouvelles possibilités"),
            "hard": ("il est facile d’exagérer les dépenses, la table ou les promesses",
                     "décidez à l’avance combien vous dépenserez en loisirs et en achats"),
        },
        "Saturn": {
            "conj": ("les sentiments se font plus réservés, et la confiance à long terme compte davantage dans les relations",
                     "faites une chose qui renforce la confiance : tenez une promesse ou convenez d’un projet commun"),
            "soft": ("il est facile de bâtir des relations stables et de gérer l’argent avec bon sens",
                     "faites un plan de dépenses simple pour le mois"),
            "hard": ("la joie peut céder la place au devoir ; on semble attendre de vous plus que vous ne pouvez donner",
                     "décidez à l’avance combien de temps et d’énergie vous pouvez donner aux autres, et dites-le calmement"),
        },
        "Uranus": {
            "conj": ("le neuf et l’insolite vous attirent dans les relations et les goûts",
                     "essayez un lieu, un style ou une façon de vous reposer que vous ne connaissez pas"),
            "soft": ("des rencontres inattendues et de bonnes surprises sont possibles",
                     "acceptez une invitation spontanée"),
            "hard": ("le besoin de liberté peut heurter l’envie de proximité",
                     "dites clairement combien d’espace il vous faut en ce moment"),
        },
        "Neptune": {
            "conj": ("l’humeur romantique et l’attrait de la beauté sont plus forts",
                     "allez à un concert ou à une exposition, ou faites quelque chose de créatif"),
            "soft": ("la sensibilité et la compassion vous aident à comprendre les autres",
                     "faites un geste aimable pour quelqu’un qui traverse un moment difficile"),
            "hard": ("il est facile d’idéaliser une personne ou un achat",
                     "avant une décision importante sur une relation ou de l’argent, demandez l’avis de quelqu’un qui a les pieds sur terre"),
        },
        "Pluto": {
            "conj": ("les sympathies et les antipathies se sentent très fort, et une petite blessure peut paraître plus grave qu’elle "
                     "n’est", "si une chose vous a fait mal, donnez-vous un jour avant de répondre"),
            "soft": ("les sentiments deviennent plus profonds, et il est plus facile de s’ouvrir",
                     "parlez à une personne proche de ce qui compte vraiment pour vous"),
            "hard": ("de la jalousie, une pression ou une lutte d’influence peuvent apparaître dans les relations",
                     "remarquez où vous voulez contrôler l’autre, et dites clairement ce dont vous avez besoin"),
        },
        "Ascendant": {
            "conj": ("les gens viennent plus facilement vers vous, et votre côté aimable se montre mieux",
                     "organisez la rencontre que vous remettez, ou changez dans votre image ce que vous voulez changer depuis longtemps"),
            "soft": ("il est facile de faire une impression agréable et de bien s’entendre",
                     "allez dans un lieu où vous pouvez faire des connaissances"),
            "hard": ("l’envie de plaire peut vous faire accepter ce que vous ne voulez pas",
                     "avant d’accepter par politesse, demandez-vous si vous en avez besoin"),
        },
        "Medium_Coeli": {
            "conj": ("il est plus facile de nouer des contacts de travail, et votre travail plaît",
                     "contactez quelqu’un qui peut vous aider dans vos affaires professionnelles"),
            "soft": ("les relations de travail s’adoucissent, et il est plus facile de trouver un accord",
                     "remerciez vos collègues de leur aide : cela renforce la relation"),
            "hard": ("la vie personnelle et le travail peuvent tirer dans des sens différents",
                     "partagez votre temps entre le travail et vos proches, sans tout donner à l’un des deux"),
        },
    },
}

# Mars : textes et conseils propres
MARS_TEXT = {
    "Sun": {
        "conj": "Mars renforce votre Soleil : vous sentez un élan d’énergie, de courage et d’envie de vous montrer. C’est un bon moment pour "
                "commencer ce que vous remettez ; veillez seulement à ce que l’élan ne devienne ni hâte ni dispute.",
        "soft": "Mars soutient votre Soleil : vous avez plus de force et d’assurance que d’habitude, et les projets avancent mieux. Ces jours "
                "conviennent au sport, aux pas décidés et à tout ce qui demande de l’initiative.",
        "hard": "Mars met votre Soleil en tension : de l’impatience, de l’irritation ou un choc de volontés avec d’autres sont possibles. Cette "
                "énergie est utile quand elle a une issue : le mouvement, le travail ou une conversation sincère.",
    },
    "Moon": {
        "conj": "Mars touche votre Lune : les sentiments s’enflamment et les réactions viennent plus vite. Remarquer ce qui vous échauffe au "
                "juste et dépenser les émotions par le corps et le mouvement aide.",
        "soft": "Mars anime doucement votre Lune : vous trouvez la force de prendre soin de vous et de vos proches, et les tâches de la maison "
                "avancent mieux. L’énergie affective de ces jours sert aux pas pratiques.",
        "hard": "Mars presse votre Lune : de l’irritabilité, de la fatigue ou des frictions en famille sont possibles. Donnez-vous plus de "
                "repos, et ne réglez rien d’important en pleine colère.",
    },
    "Ascendant": {
        "conj": "Mars passe sur votre Ascendant : on vous voit davantage, vous agissez avec plus de décision et allez plus droit au but que "
                "d’habitude. C’est un temps de nouveaux départs et d’activité physique ; gardez seulement de la prudence quand vous "
                "vous pressez.",
        "soft": "Mars soutient votre Ascendant : il est plus facile de prendre l’initiative et de vous défendre. Les gens répondent plus "
                "volontiers à votre énergie ; profitez donc de ces jours pour agir.",
        "hard": "Mars met votre Ascendant à l’épreuve : des disputes, de la hâte ou l’impression qu’on vous presse sont possibles. L’exercice "
                "physique aide, ainsi que de ne pas répondre à chaque défi.",
    },
    "Medium_Coeli": {
        "conj": "Mars passe sur votre MC : au travail, vous sentez de la combativité, l’envie d’agir et de montrer vos efforts. C’est "
                "un bon moment pour des pas professionnels ; soignez la relation avec ceux qui décident.",
        "soft": "Mars soutient votre MC : le travail avance avec plus d’entrain, et vos efforts donnent des résultats plus visibles. Ces jours "
                "sont bons pour prendre une tâche ambitieuse.",
        "hard": "Mars met votre MC en tension : une pression au travail, de la concurrence ou un choc de priorités entre le travail et la "
                "maison sont possibles. Mettre l’énergie dans des actes concrets aide mieux que la course à la première place.",
    },
    "Mercury": {
        "conj": "Mars rejoint votre Mercure : les pensées s’accélèrent, les mots s’aiguisent et les décisions deviennent plus audacieuses. C’est "
                "un bon moment pour négocier et pour ce qui demande de la clarté ; surveillez seulement la dureté dans les conversations.",
        "soft": "Mars soutient votre Mercure : il est facile de s’occuper des études, des messages et des tâches complexes qui demandent de la "
                "concentration. La pensée et l’action vont de pair en ce moment.",
        "hard": "Mars met votre Mercure en tension : des disputes, des mots trop rapides ou une hâte nerveuse sont possibles. Relire vos "
                "messages aide, ainsi que de ne pas discuter seulement pour gagner.",
    },
    "Venus": {
        "conj": "Mars rejoint votre Vénus : la passion, le désir et l’envie de vivre grandissent. C’est un bon moment pour le romantisme et la "
                "création ; rappelez-vous seulement que l’intensité n’est pas toujours de la profondeur.",
        "soft": "Mars et votre Vénus sont en harmonie : il est plus facile de montrer vos sentiments, de séduire et de créer. Ces jours "
                "conviennent aux rendez-vous, à la beauté et aux choses agréables.",
        "hard": "Mars et votre Vénus sont en tension : dans les relations, des étincelles sont possibles, de passion comme d’irritation. Dites "
                "clairement ce que vous voulez, sans faire de la proximité une lutte.",
    },
    "Mars": {
        "conj": "Mars rejoint votre Mars natal : un nouveau cycle d’action de deux ans commence, avec une énergie fraîche et l’envie de lancer "
                "quelque chose. Choisissez un but dans lequel vous voulez mettre cette énergie.",
        "soft": "Mars soutient votre Mars natal : vous avez plus de force et de décision, et le corps aime le mouvement. C’est un bon moment pour "
                "le sport et pour ce qui attend un coup de pouce depuis longtemps.",
        "hard": "Mars met votre Mars natal à l’épreuve : de l’irritation, une fatigue due à la pression ou l’envie d’aller à contre-courant sont "
                "possibles. C’est le moment de voir où va votre énergie et de corriger le cap.",
    },
    "Jupiter": {
        "conj": "Mars renforce votre Jupiter : l’enthousiasme et le courage de viser grand apparaissent. C’est un bon moment pour des pas "
                "audacieux vers la croissance ; ne surestimez seulement pas vos forces.",
        "soft": "Mars soutient votre Jupiter : la foi dans la réussite s’appuie sur des actes, et les projets aboutissent bien. Ces jours sont "
                "bons pour les voyages, les études et les initiatives audacieuses.",
        "hard": "Mars secoue votre Jupiter : vous voulez tout à la fois, et trop de risque ou des promesses hâtives sont possibles. "
                "L’enthousiasme aide quand un plan l’accompagne.",
    },
    "Saturn": {
        "conj": "Mars rejoint votre Saturne : l’énergie se heurte à des limites, et les choses peuvent sembler avancer avec raideur. C’est un bon "
                "moment pour un travail constant et méthodique, sans hâte.",
        "soft": "Mars soutient votre Saturne : la discipline et la force vont ensemble, et il est facile d’aborder une tâche longue et difficile. "
                "L’effort de ces jours donne des résultats durables.",
        "hard": "Mars presse votre Saturne : des obstacles, une impression de frein ou de l’irritation face aux règles sont possibles. Au lieu "
                "de frapper à une porte fermée, cherchez patiemment un autre chemin.",
    },
    "Uranus": {
        "conj": "Mars touche votre Uranus : des élans soudains, une envie de liberté et des décisions inattendues peuvent surgir. Ces jours "
                "conviennent aux essais audacieux ; redoublez de prudence sur la route et avec les machines.",
        "soft": "Mars soutient votre Uranus : il est facile d’essayer du neuf et d’agir de façon peu courante. L’ingéniosité de ces jours aide à "
                "relancer ce qui était au point mort.",
        "hard": "Mars secoue votre Uranus : de la nervosité, de l’impulsivité et de brusques changements de plans sont possibles. La prudence "
                "aide, ainsi que de ne pas réagir à chaque secousse.",
    },
    "Neptune": {
        "conj": "Mars rejoint votre Neptune : l’énergie peut se disperser et la motivation faiblir. Gardez plutôt ces jours pour la création, la "
                "danse ou l’aide aux autres que pour forcer des résultats.",
        "soft": "Mars soutient votre Neptune : l’inspiration devient facilement un acte, dans l’art, le mouvement ou le soin. Votre intuition vous "
                "dit où mettre vos forces.",
        "hard": "Mars met votre Neptune en tension : de la fatigue, de la confusion ou des intentions peu claires sont possibles. Ménagez vos "
                "forces et vérifiez si vous voulez vraiment ce que vous allez entreprendre.",
    },
    "Pluto": {
        "conj": "Mars touche votre Pluton : une force puissante et concentrée apparaît, avec l’envie d’aller jusqu’au bout. Mettez cette énergie "
                "dans un travail profond, et non dans une lutte pour le contrôle.",
        "soft": "Mars soutient votre Pluton : la détermination et l’endurance grandissent, et vous pouvez faire bouger même une chose difficile. "
                "C’est un bon moment pour les tâches qui demandent une grande concentration.",
        "hard": "Mars presse votre Pluton : des émotions fortes, des luttes de pouvoir ou une pression des circonstances sont possibles. Ne "
                "répondez pas aux provocations, et choisissez les combats qui en valent vraiment la peine.",
    },
}
MARS_STEP = {
    "conj": ["commencez ces jours-ci une chose que vous remettez et menez-la à un premier résultat",
             "prévoyez de l’exercice physique pour que le trop-plein d’énergie ne devienne pas de l’irritation",
             "dites clairement ce que vous voulez, tant que le courage est plus grand que d’habitude"],
    "soft": ["occupez-vous de ce qui demande de l’initiative (appels, négociations, début d’un projet)",
             "profitez de ces jours pour le sport ou le travail physique : vous en avez la force",
             "défendez votre position avec calme : on vous entend plus facilement en ce moment"],
    "hard": ["ne prenez pas de décision importante sous le coup de la colère ; attendez au moins le lendemain matin",
             "dépensez l’irritation dans le mouvement, et non dans une dispute",
             "redoublez de prudence au volant, dans le sport et avec les objets tranchants, car la hâte joue contre vous"],
}

MOON_HOUSE = {
    1: "La Lune traverse votre maison 1 : votre humeur se voit tout de suite, et vous sentez plus fort vos propres besoins. De bons jours pour "
       "prendre soin de vous et commencer quelque chose de nouveau.",
    2: "La Lune traverse votre maison 2 : vous cherchez la stabilité et l’impression que tout est en ordre. De bons jours pour les affaires "
       "d’argent et les petits plaisirs.",
    3: "La Lune traverse votre maison 3 : l’envie vient de parler, d’écrire et de voir du monde. De bons jours pour les conversations, les "
       "petites sorties et les apprentissages.",
    4: "La Lune traverse votre maison 4 : le foyer et la famille vous attirent. De bons jours pour les tâches de la maison et le repos.",
    5: "La Lune traverse votre maison 5 : vous voulez de la joie, du jeu et de la création. De bons jours pour vos loisirs, le repos et ce qui "
       "vous inspire.",
    6: "La Lune traverse votre maison 6 : vous voulez de l’ordre dans vos affaires et du soin pour votre corps. De bons jours pour les tâches de "
       "travail, le rangement et les habitudes saines.",
    7: "La Lune traverse votre maison 7 : vos relations avec les autres comptent davantage. De bons jours pour les tâches communes et les "
       "accords.",
    8: "La Lune traverse votre maison 8 : les sentiments vont plus profond, et le besoin de confiance est plus fort. De bons jours pour une "
       "conversation sincère avec une personne de confiance, ou pour revoir calmement les dépenses partagées.",
    9: "La Lune traverse votre maison 9 : le neuf vous attire, avec des connaissances, des voyages, un regard plus large. De bons jours pour "
       "étudier et préparer des voyages.",
    10: "La Lune traverse votre maison 10 : le travail passe au premier plan, et votre humeur en dépend. De bons jours pour montrer les "
        "résultats de votre travail.",
    11: "La Lune traverse votre maison 11 : l’envie vient de voir vos amis et des esprits proches. De bons jours pour les rencontres et les "
        "projets communs.",
    12: "La Lune traverse votre maison 12 : vous avez moins d’énergie et besoin de plus de calme. De bons jours pour vous reposer, bien dormir et "
        "garder du temps pour vous.",
}

NEW_TITLE = "Nouvelle lune {loc}, votre maison {h}"
FULL_TITLE = "Pleine lune {loc}, votre maison {h}"
NEW_LEAD = "La nouvelle lune est le début du cycle lunaire, et cette fois elle tombe dans votre maison {h}."
NEW_START = {
    1: "pour vous : un rythme, une image, un projet personnel",
    2: "du côté de l’argent et de vos ressources : un plan d’épargne, une nouvelle source de revenus ou une formation qui les augmente",
    3: "dans les échanges et les apprentissages : un cours, des messages en attente, de nouvelles connaissances",
    4: "à la maison : des aménagements, des habitudes, de douces traditions familiales",
    5: "dans la création et les loisirs : un passe-temps, un projet créatif, ce qui vous donne de la joie",
    6: "dans les habitudes et le travail : un nouveau rythme, de l’exercice, de l’ordre dans vos affaires",
    7: "dans les relations et le couple : un nouvel accord ou un projet commun",
    8: "du côté de l’argent partagé et de la confiance : mettre au clair un budget commun, des dettes ou de vieilles peurs",
    9: "dans les études et les voyages : un cours, un voyage, un nouveau livre",
    10: "dans votre carrière : un nouveau but, un projet ou un pas vers la croissance",
    11: "dans l’amitié et les groupes : un nouveau cercle, un projet commun avec des amis",
    12: "dans le repos et le travail intérieur : du calme, un journal, la fin de ce qui est ancien",
}
NEW_THEN = "C’est pourquoi il est bon de commencer une chose {start}."
NEW_STEP = {
    1: "fixez-vous un but personnel pour le mois qui commence", 2: "fixez-vous un but d’argent pour le mois qui commence",
    3: "inscrivez-vous à un cours ou reprenez les messages que vous remettez",
    4: "choisissez une chose à faire à la maison ce mois-ci", 5: "commencez un projet créatif qui vous donne de la joie",
    6: "prenez une habitude utile et gardez-la un mois", 7: "proposez un projet commun à quelqu’un",
    8: "à part ou avec une personne proche, notez les dépenses partagées ou importantes",
    9: "choisissez ce que vous allez apprendre ce mois-ci", 10: "notez un but professionnel pour le mois et le premier pas",
    11: "écrivez à vos amis et proposez un projet commun", 12: "réservez une soirée au calme et au bilan",
}
FULL_LEAD = "La pleine lune est le point culminant du cycle lunaire, et cette fois elle éclaire votre maison {h}."
FULL_SEE = {
    1: "dans vos projets personnels", 2: "du côté de l’argent et des dépenses", 3: "dans les conversations et les apprentissages",
    4: "à la maison et en famille", 5: "dans la création et ce qui vous rend la joie", 6: "au travail et dans les habitudes",
    7: "dans les relations et les accords", 8: "du côté de l’argent partagé et de la confiance",
    9: "dans les études et les projets de voyage", 10: "dans votre carrière", 11: "dans l’amitié et les projets communs",
    12: "dans le repos et votre monde intérieur",
}
FULL_THEN = ("C’est pourquoi on voit clairement où en sont les choses {see}. Les émotions peuvent être à fleur de peau ; mieux vaut donc "
             "prendre les décisions importantes avec calme.")
FULL_STEP = {
    1: "faites le bilan de ce que vous avez réussi à faire pour vous ce mois-ci",
    2: "revoyez les dépenses du mois et réglez une dette ou une facture",
    3: "terminez une conversation ou un échange de messages qui traîne",
    4: "débarrassez la maison d’une chose qui gêne depuis longtemps",
    5: "montrez à quelqu’un ce que vous avez créé", 6: "voyez quelles habitudes ont tenu et lesquelles il est temps de laisser",
    7: "dites à un proche ou à un collègue ce que vous avez réussi en commun",
    8: "dites sincèrement à une personne proche ce qui vous préoccupe",
    9: "notez ce que vous avez appris ce mois-ci", 10: "voyez ce qui a réussi au travail et fêtez-le",
    11: "remerciez vos amis de leur soutien", 12: "offrez-vous une soirée de repos sans rien à faire",
}

INGRESS_TITLE = "Le Soleil passe dans votre maison {h}"
INGRESS = "Le Soleil passe dans votre maison {h} et y restera environ un mois. C’est pourquoi, ces prochaines semaines, {focus}."

STATION_TITLE = {"retro": "{planet} devient rétrograde", "direct": "{planet} reprend sa marche directe"}
STATION_MEANING = {"Mercury": "les conversations, les démarches et les accords",
                   "Venus": "les relations et les décisions d’argent",
                   "Mars": "les affaires qui demandent de la force et de la décision",
                   "Jupiter": "les projets de croissance et les études",
                   "Saturn": "les tâches de longue haleine et les obligations"}
STATION_RETRO = ("{planet} devient rétrograde : pour {meaning}, mieux vaut donc revoir et terminer que partir de zéro. {planet} traverse "
                 "votre maison {h} : cela touche {about}.")
STATION_DIRECT = ("Après son mouvement rétrograde, {planet} reprend sa marche directe : {meaning} recommencent donc peu à peu à avancer. "
                  "{planet} traverse votre maison {h} : cela touche {about}.")
STATION_HOUSE_SPLIT = " {planet} traverse"        # sans heure de naissance, la phrase de la maison s’enlève (fr_month)
STATION_STEP = {"retro": "revenez à une tâche en attente avant d’en commencer une nouvelle",
                "direct": "reprenez la tâche que vous aviez laissée pendant que la planète était rétrograde"}

NOTIME_NEW_TITLE = "Nouvelle lune {loc}"
NOTIME_NEW_TEXT = ("La nouvelle lune est le début d’un nouveau cycle lunaire : le Soleil et la Lune se rencontrent dans un même signe. Sans "
                   "heure de naissance, on ne sait pas quel domaine de votre vie elle touche ; seul le jour est donc indiqué ici.")
NOTIME_NEW_STEP = "notez une chose que vous voulez commencer ce mois-ci et faites un premier petit pas."
NOTIME_FULL_TITLE = "Pleine lune {loc}"
NOTIME_FULL_TEXT = ("La pleine lune est le point culminant du cycle lunaire : la Lune se place en face du Soleil. C’est souvent alors qu’on "
                    "voit où mène ce que vous avez commencé à la nouvelle lune. Sans heure de naissance, on ne sait pas dans quel domaine de "
                    "votre vie cela se remarque le plus.")
NOTIME_FULL_STEP = "faites le bilan de ce qui a marché ces deux dernières semaines et laissez une tâche dont vous n’avez plus besoin."
NOTIME_NOTE = ("Sans heure de naissance, le calendrier n’a ni maisons ni Lune de votre thème : il montre seulement les aspects aux planètes dont "
               "la position est sûre.")

WHY_SKY = "{planet} dans le ciel à midi le {day} : {pos}"
WHY_SKY_HOUSE = ", votre maison {h}"
WHY_EXACT = "Aspect exact ({aspect}) : {when}, heure de votre ordinateur"
WHY_RULE_TRANSIT = "le jour de l’aspect exact (orbe au point jusqu’à {exact}°), orbe de transit {orb}°, comme dans les transits"
WHY_LUNATION = "{what} : la Lune {loc}"
WHY_LUNATION_RULE = ("le moment se cherche entre deux midis d’après l’angle entre le Soleil et la Lune (0° : nouvelle lune, 180° : pleine "
                     "lune), à un jour près")
WHY_LUNATION_RULE_NOTIME = WHY_LUNATION_RULE + " ; sans heure de naissance, il n’y a pas de maisons"
WHY_INGRESS_RULE = "la maison du Soleil est celle de midi UTC, d’après les cuspides de votre thème"
WHY_STATION = "Moment de la station : {when}, heure de votre ordinateur"
WHY_STATION_RULE = ("le moment du changement de direction vient du calcul exact de la bibliothèque ; le jour suit l’heure de votre "
                    "ordinateur")
NEW_WORD, FULL_WORD = "Nouvelle lune", "Pleine lune"

FREE_TEXT = "Les textes et les conseils de chaque jour se trouvent dans le rapport complet."

FRAGMENT_TABLES = ("POINT_ROLE", "HOUSE_ABOUT", "HOUSE_FOCUS", "RESULT", "NEW_START", "NEW_STEP", "FULL_SEE",
                   "FULL_STEP", "STATION_MEANING", "STATION_STEP", "POINT", "WHICH", "VERB", "MARS_STEP", "THE")
