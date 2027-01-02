"""Textes français des circonstances supplémentaires (02.01.2027) : ce qui s’active encore dans votre thème quand un point
est touché — ses liens proches dans le thème natal, les maisons qu’il régit, d’autres transits vers lui au même moment.
Logique : fr_links.py (miroir de natal_links.natal_circumstances) ; clés et variantes comme dans texts_links_es.py.

Rythme comme dans le modèle ukrainien : le fait et sa conclusion ensemble, le résultat à part ; deux ou trois phrases par
circonstance. Les phrases de ALSO, HELP, RULED, SUPPORT et CAUTION commencent par une minuscule : elles suivent les
deux-points ou « Ainsi, », ou prennent une majuscule comme phrase à part.
"""

# --- le pont vers les circonstances : pourquoi elles apparaissent ------------------------------------------------------
BRIDGE = ["À travers {natal}, cette influence atteint aussi d’autres domaines de votre vie.",
          "L’influence ne s’arrête pas à un seul côté de vous : à travers {natal}, elle va plus loin.",
          "En touchant {natal}, le transit atteint aussi d’autres parties de votre thème."]
WHEN = "pendant cette période"
ACTOR_NOW = "En ce moment, {planet}"
ACTOR_PART = "Pendant une partie de cette période, {planet}"

# --- les liens dans le thème natal -------------------------------------------------------------------------------------
NATAL_LEAD = ["Dans votre thème natal, ", "En même temps, depuis votre naissance, ", "Depuis votre naissance aussi, "]
NATAL_NEXT = "De plus, "                       # avant les maisons régies, quand des liens ont déjà été nommés
RESULT = "Ainsi, {text}"                       # {Result} : une fois par paragraphe et non devant « cela »
PAIR_REL = {"soft": "est en harmonie avec", "conj": "est tout près de", "hard": "est en tension avec"}
NATAL_ALSO = {          # (ce transit, le lien natal) ; {when} — « pendant cette période »
    ("open", "open"): ["{lead}{n} {rel}, et cet appui s’étend donc plus loin. {Result}.",
                       "{lead}{n} {rel} : ces deux côtés de vous s’entraident encore plus. {Text}."],
    ("open", "hard"): ["{lead}{n} {rel}, et {when} cette vieille tension est plus facile à apaiser. {Text}.",
                       "{lead}{n} {rel}, et {when} il leur est plus facile de trouver un terrain commun. {Result}."],
    ("hard", "open"): ["{lead}{n} {rel}, et c’est là votre appui intérieur. {Text}.",
                       "{lead}{n} {rel}, et ce lien vous aidera à supporter la tension. {Text}."],
    ("hard", "conj"): ["{lead}{n} {rel} : la tension touche donc ces deux côtés de vous. {Text}.",
                       "{lead}{n} {rel}, et ces deux côtés de vous n’agissent jamais séparément. C’est pourquoi {text}."],
    ("conj", "open"): ["{lead}{n} {rel}, et {when} ce lien se remarque davantage. {Text}.",
                       "{lead}{n} {rel} : {when}, ces côtés de vous apparaissent donc à la fois. {Result}."],
    ("conj", "hard"): ["{lead}{n} {rel}, et {when} cette contradiction intérieure se remarque davantage. {Text}."],
    ("hard", "hard"): ["{lead}{n} {rel} : une contradiction intérieure connue peut donc s’aiguiser. {Text}.",
                       "{lead}{n} {rel}, et {when} cela se remarque davantage. {Text}."],
}
NATAL_MORE = {("open", "open"): "{lead}{n} {rel} : {text}.", ("open", "hard"): "{lead}{n} {rel}, et {when} {text}.",
              ("hard", "open"): "{lead}{n} {rel} : {text}.", ("hard", "conj"): "{lead}{n} {rel} : {text}.",
              ("hard", "hard"): "{lead}{n} {rel} : {text}.", ("conj", "open"): "{lead}{n} {rel} : {text}.",
              ("conj", "hard"): "{lead}{n} {rel} : {text}."}
# Deux de vos points, liés depuis la naissance, sont touchés à la fois ; {actor} — « En ce moment, Saturne ».
BOTH_HIT = {
    "open": ["{lead}{n} {rel}. {actor} soutient ces deux points, et il leur est donc plus facile d’agir de concert. {Result}."],
    "hard": ["{lead}{n} {rel}. {actor} est en tension avec ces deux points, et il faudra donc plus de patience. {Text}."],
    "mixed": ["{lead}{n} {rel}. {actor} aide l’un de ces points et se trouve en tension avec l’autre. Il faut de l’équilibre, et vous avez sur quoi vous appuyer : {text}."],
}
BOTH_MORE = {
    "open": "{lead}{n} {rel}. {actor} soutient {n_acc} et {m_acc} : {text}.",
    "hard": "{lead}{n} {rel}. {actor} met sous tension {n_acc} et {m_acc} : {text}.",
    "mixed": "{lead}{n} {rel}. {actor} soutient {calm_acc} et se trouve en tension avec {tense_inst} : {text}.",
}
LINK_MAX = 2            # liens généraux (« il leur est plus facile d’agir de concert ») — deux fois au plus

# Ce qu’ajoute l’autre point natal : (open, hard) × 2.
ALSO = {
    "Sun": {"open": ("il est plus facile de comprendre ce que vous voulez, vous", "vous avez plus d’assurance pour une décision importante"),
            "hard": ("il est plus difficile de défendre votre propre choix", "les doutes peuvent vous prendre la force nécessaire à l’essentiel")},
    "Moon": {"open": ("vous sentez plus de calme au-dedans, et vos besoins se remarquent plus facilement", "il est plus facile d’accepter l’appui de vos proches"),
             "hard": ("les sentiments réagissent plus fort, et le repos devient indispensable", "la rancune ou la fatigue peuvent aller plus profond que d’habitude")},
    "Mercury": {"open": ("il est plus facile de trouver les mots justes et de bien peser une décision", "une idée utile devient plus vite un plan"),
                "hard": ("il est plus difficile de parler calmement et d’écouter tous les arguments", "vos pensées tournent autour d’un même sujet, et les écrire aide")},
    "Venus": {"open": ("il est plus facile de soigner vos relations et de remarquer ce qui vous réjouit", "les relations chaleureuses vous donnent de la force"),
              "hard": ("les relations ou les dépenses peuvent demander une conversation honnête", "il est plus difficile de savoir si vous avez vraiment besoin de ce que vous voulez")},
    "Mars": {"open": ("il est plus facile de passer de la pensée à l’acte", "vous avez plus de force pour un pas difficile"),
             "hard": ("l’irritation peut vous pousser à un pas hâtif", "il vous faut bouger, sinon l’irritation devient facilement une dispute")},
    "Jupiter": {"open": ("il est plus facile de voir une occasion là où il n’y avait qu’un problème", "la foi dans le succès porte un projet à long terme"),
                "hard": ("il est facile de surestimer ce que vous pouvez faire ou de trop promettre", "les espoirs demandent un peu de calcul, sinon ils peuvent finir en déception")},
    "Saturn": {"open": ("il est plus facile de tenir une promesse et de faire durer un résultat", "la patience vous aide à mener une tâche à terme"),
               "hard": ("les obligations pèsent davantage, et il est bon d’en partager quelques-unes", "votre critique intérieur peut parler plus fort qu’il ne devrait")},
    "Uranus": {"open": ("il est plus facile de quitter une habitude qui gêne", "une idée inhabituelle vous aide à trouver une issue"),
               "hard": ("l’envie de changement grandit, et les changements réussissent mieux pas à pas", "les surprises vous déséquilibrent plus que d’habitude")},
    "Neptune": {"open": ("l’intuition vous dit ce que les faits ne montrent pas", "l’imagination vous aide à trouver une nouvelle approche"),
                "hard": ("il est facile de prendre un désir pour un fait, et l’important demande à être vérifié", "la fatigue peut effacer la limite entre une supposition et un fait")},
    "Pluto": {"open": ("vous trouvez la force de changer ce qui ne marche plus depuis longtemps", "il est plus facile de lâcher un contrôle dont vous n’avez pas besoin"),
              "hard": ("l’envie de tout contrôler peut grandir", "une vieille peur peut influencer davantage vos décisions")},
    "Ascendant": {"open": ("cela se verra même aux yeux de gens qui viennent de vous rencontrer", "il est plus facile de commencer quelque chose avec assurance"),
                  "hard": ("les autres peuvent remarquer votre tension intérieure", "la première impression que vous donnez peut être plus réservée ou plus brusque que vous ne le voudriez")},
    "Medium_Coeli": {"open": ("cela peut aider aussi dans votre travail", "il est plus facile de faire un pas vers un but important"),
                     "hard": ("cela peut influencer les décisions de travail", "avant un grand pas au travail, peser toutes les conséquences aide")},
}
# Quand le point touché est sous tension et que l’autre le soutient : ce qui aide.
HELP = {
    "Sun": ("rappelez-vous ce que vous voulez, vous", "appuyez-vous sur ce dont vous avez déjà la certitude"),
    "Moon": ("prendre soin de votre calme et parler avec vos proches vous aidera", "le repos vous rendra la clarté"),
    "Mercury": ("mettre le problème sur papier aidera", "une conversation sereine vous aidera à trouver une solution"),
    "Venus": ("la chaleur des proches et ce que vous aimez vous rendront des forces", "rappelez-vous ce qui compte vraiment pour vous"),
    "Mars": ("une action concrète ou l’exercice physique apaisera la tension", "vous aurez assez de force pour faire le premier pas"),
    "Jupiter": ("regarder plus loin vous aidera à voir d’autres possibilités", "le conseil de quelqu’un de plus expérimenté aidera"),
    "Saturn": ("un plan clair et la patience vous aideront à garder l’équilibre", "appuyez-vous sur ce qui a déjà passé l’épreuve du temps"),
    "Uranus": ("une solution inhabituelle peut être l’issue", "plus de liberté dans votre emploi du temps apaisera la tension"),
    "Neptune": ("la musique, le silence ou un travail créatif vous aideront à retrouver le calme", "écoutez votre intuition, puis comparez-la aux faits"),
    "Pluto": ("vous pouvez vous appuyer sur les crises déjà traversées", "vous aurez la force de laisser partir ce qui gêne"),
    "Ascendant": ("votre facilité à commencer aidera à mettre les choses en mouvement", "votre façon naturelle d’aller vers les gens aidera à se comprendre"),
    "Medium_Coeli": ("un but à long terme vous aidera à distinguer l’important du passager", "votre expérience du travail vous suggérera une décision sereine"),
}

# --- les maisons qu’un point régit dans le thème natal -------------------------------------------------------------------
RULES_NATAL = "{lead}{point} {rules} {houses} : {text}."
RULES_TRAD = ", et traditionnellement aussi "       # « régit la maison 2, et traditionnellement aussi la maison 5 »
RULES_AND = ". De plus, "                           # les conclusions de deux maisons — des phrases séparées
RULED = {
    1: {"open": ("il est plus facile de commencer quelque chose en votre propre nom", "les gens remarquent plus vite votre assurance"),
        "hard": ("il peut sembler que les gens ne vous voient pas comme vous êtes", "commencer quelque chose peut coûter plus que d’habitude")},
    2: {"open": ("gagner ou épargner peut être plus facile", "il est plus facile de donner un prix juste à votre travail"),
        "hard": ("des dépenses de trop ou des doutes sur votre propre valeur peuvent apparaître", "avant un gros achat, revoir encore une fois votre budget aide")},
    3: {"open": ("les études, ou une conversation que vous remettez depuis longtemps, avancent plus facilement", "une nouvelle utile peut venir de parents, de voisins ou de connaissances"),
        "hard": ("les messages ou les conversations avec des parents peuvent mener à des malentendus", "une formation ou un petit trajet peut prendre plus de temps que prévu")},
    4: {"open": ("il peut y avoir plus de calme à la maison, et il est plus facile de s’entendre en famille", "c’est un bon moment pour les affaires de votre foyer"),
        "hard": ("la tension peut passer dans les affaires de la maison ou les conversations en famille", "le logement ou les tâches de la maison peuvent vous prendre la force nécessaire à autre chose")},
    5: {"open": ("il est plus facile de trouver de l’inspiration et du temps pour la joie", "votre relation avec un être cher ou des enfants peut gagner en chaleur"),
        "hard": ("il est facile de remettre la joie, la création ou un rendez-vous, alors que c’est justement ce qui vous donne des forces", "l’amour ou le temps avec des enfants peut demander plus de patience")},
    6: {"open": ("il est plus facile de mettre vos tâches en ordre et d’ancrer une habitude utile", "votre travail quotidien peut couler plus aisément"),
        "hard": ("les petites tâches du travail peuvent s’accumuler, et il importe de protéger votre sommeil et votre énergie", "la tension peut facilement dérégler vos journées, et y laisser une place au repos aide")},
    7: {"open": ("il est plus facile de s’entendre avec une autre personne ou de trouver avec qui travailler", "les relations proches peuvent devenir plus stables et plus sereines"),
        "hard": ("dans une relation ou une collaboration, il peut falloir reparler de ce que chaque partie attend", "l’autre peut réagir plus durement à ce qu’il laissait passer")},
    8: {"open": ("il est plus facile de parler de l’argent partagé, des dettes ou de la confiance", "il peut être plus facile de quitter une vieille peur"),
        "hard": ("l’argent partagé ou la confiance peut devenir un sujet sensible, dont il vaut mieux parler à l’avance", "une vieille peur ou une histoire non close peut de nouveau se faire sentir")},
    9: {"open": ("il est plus facile de trouver un cours, un livre ou un voyage qui élargit votre regard", "quelqu’un qui a une autre expérience peut vous aider à voir une issue"),
        "hard": ("les projets d’études ou de voyage peuvent demander des ajustements", "dans les discussions d’idées, il peut être difficile d’écouter l’autre partie")},
    10: {"open": ("il est plus facile de montrer les résultats de votre travail et d’obtenir l’appui de ceux qui décident", "un but de carrière peut se rapprocher"),
         "hard": ("au travail, la reconnaissance peut prendre plus de temps", "avant de changer votre plan de carrière, mieux vaut savoir ce qu’on attend de vous")},
    11: {"open": ("des amis ou des collègues peuvent vous donner une piste ou un coup de main au bon moment", "il est plus facile de trouver des gens aux projets semblables"),
         "hard": ("les attentes peuvent diverger dans une amitié ou une équipe", "un projet commun peut demander à être repensé")},
    12: {"open": ("le repos et le temps à part vous aideront à récupérer plus vite", "il est plus facile de terminer ce qui vous use depuis longtemps"),
         "hard": ("la tension peut s’accumuler sans que vous le remarquiez, et il importe de vous reposer à temps", "ce que vous taisez peut prendre plus de force qu’il ne semble")},
}

# --- d’autres transits vers le même point au même moment ------------------------------------------------------------------
# {q} — « Du 5 au 30 mars 2027, Jupiter » ou « Jusqu’au 9 février 2027, Mars ».
SPAN = {"both": "Du {a} au {b}, {planet}", "end": "Jusqu’au {b}, {planet}", "start": "À partir du {a}, {planet}",
        "open": "En même temps, {planet}"}
MULTI = {          # (ce transit, l’autre transit)
    ("open", "open"): ["{q} {rel}, et c’est un appui de plus. {Text}.", "{q} {rel} : l’aide est encore plus grande. {Text}."],
    ("open", "hard"): ["{q} {rel}, et tout peut donc ne pas avancer du même pas. {Text}.", "{q} {rel} : tout ne réussira pas du premier coup. {Text}."],
    ("hard", "open"): ["{q} {rel} : les difficultés ont aussi une issue. {Text}.", "{q} {rel}, et cela aidera à adoucir la tension. {Text}."],
    ("hard", "hard"): ["{q} {rel}, et il faut donc plus d’attention. {Text}.", "{q} {rel} : gardez un peu de temps et d’énergie en réserve. {Text}."],
}
MULTI_MORE = "{q} {rel} : {text}."
SUPPORT = {
    "Mars": ("un pas décidé et bien pensé portera ses fruits", "vous aurez la force de passer à l’action"),
    "Jupiter": ("une possibilité nouvelle peut vous montrer un choix plus large", "le conseil de quelqu’un d’expérimenté peut aider"),
    "Saturn": ("la patience et un plan vous aideront à garder le résultat", "des pas réguliers rendront l’appui fiable"),
    "Uranus": ("une solution inhabituelle peut se révéler la plus simple", "il est plus facile d’essayer un nouveau chemin"),
    "Neptune": ("l’intuition peut montrer le chemin", "la création ou le silence vous aideront à récupérer"),
    "Pluto": ("vous aurez la force d’un changement profond", "il est plus facile de laisser partir ce qui gêne"),
}
CAUTION = {
    "Mars": ("avant un geste brusque, faites une pause", "mettez votre élan dans la tâche, et non dans une dispute"),
    "Jupiter": ("comptez le temps et l’argent avant d’accepter davantage", "ne mesurez pas le succès à sa seule taille"),
    "Saturn": ("surveillez votre fatigue et gardez du temps en réserve", "ne prenez pas les responsabilités des autres"),
    "Uranus": ("gardez un plan de secours au cas où les choses changent", "changez une chose, et non tout à la fois"),
    "Neptune": ("vérifiez les faits et les promesses", "ne décidez rien d’important dans la fatigue"),
    "Pluto": ("n’essayez pas de tout contrôler", "si vous sentez une pression, faites une pause"),
}

FRAGMENT_TABLES = ("ALSO", "HELP", "RULED", "SUPPORT", "CAUTION", "PAIR_REL", "SPAN", "NATAL_LEAD", "NATAL_NEXT",
                   "RULES_TRAD", "RULES_AND", "WHEN", "ACTOR_NOW", "ACTOR_PART")
