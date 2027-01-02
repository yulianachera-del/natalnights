"""« L’année mois par mois » en français (02.01.2027) : les textes de year.py. Seulement des textes ; fr_year.py les assemble.
Les tables ont les mêmes clés et le même nombre de variantes que texts_year.py et texts_year_es.py (un test le vérifie) :
toutes les langues choisissent donc la même variante au même endroit. Fragments (minuscule, sans point) — dans
FRAGMENT_TABLES. Une paire (maintenant, passé) : la première pour les mois à partir de la date choisie, la seconde pour
ceux qui sont passés. Sur la personne qui lit — sans genre ; maison 7 — « une autre personne ».
"""

TITLE = "L’année mois par mois"
OVERVIEW_LABEL = "Année et résumé"
LEAD = ("La révolution solaire et les transits dans un seul résumé : l’essentiel de chaque mois de l’année, d’un anniversaire "
        "au suivant.")
DAY_LABEL = "Année qui comprend la date"
DAY_HELP = "Le résumé couvre l’année d’un anniversaire au suivant : celle qui comprend cette date."
CITY_LABEL = "Ville de l’anniversaire"
CITY_HELP = "Les maisons de la révolution solaire dépendent du lieu où vous passez votre anniversaire."
BUTTON = "Préparer le résumé de l’année"
SPINNER = "Calcul de la révolution solaire, des transits, des stations des planètes et des éclipses..."
EMPTY = (f"Choisissez une date et cliquez sur « {BUTTON} ». Le résumé couvre l’année d’un anniversaire au suivant et calcule "
         "lui-même la révolution solaire et les transits : il n’est pas nécessaire de les calculer à part.")
INTRO = ("L’année d’un anniversaire au suivant, mois par mois : l’événement principal, ce qui continue et ce que vous pouvez "
         "faire. Toutes les dates et tous les événements sont calculés, et l’interprétation ne repose que sur eux.")
STRIP_HINT = "Cliquez sur un mois pour y aller."
PAST_SUMMARY = "Mois passés ({n}) : cliquez pour les ouvrir"
NOW_MARK = "maintenant"
QUIET_MARK = "un mois plus calme"
PDF_TITLE = "L’année mois par mois"
PERIOD = "D’un anniversaire au suivant : {period}."
PDF_PAST = "Le mois est passé : seulement l’essentiel."
LOCK = ("L’année mois par mois",
        "L’essentiel de chaque mois, son lien avec le sujet de l’année et ce que vous pouvez faire : dans le rapport complet. "
        "Vous voyez ici les dates et les noms des événements, et le mois en cours est ouvert en entier, comme exemple.")
FREE_SAMPLE = ("Un exemple du résumé complet : le mois en cours (sans les liens avec la révolution solaire, qui se trouve dans le "
               "rapport complet).")
NO_EVENTS = "Ce mois-ci, il n’y a ni date exacte de transit ni éclipse."
CITY_OTHER_QUERY = "Ville pour la révolution solaire"
CITY_NOT_CHOSEN = ("Écrivez le nom d’une ville. Tant qu’aucune n’est choisie, le résumé est calculé pour le lieu de naissance.")
PLACE = "ville : {place}"

MONTHS = ["janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août", "septembre", "octobre", "novembre",
          "décembre"]

# --- les points du thème ---------------------------------------------------------------------------------------------
NAME = {"Sun": "le Soleil", "Moon": "la Lune", "Mercury": "Mercure", "Venus": "Vénus", "Mars": "Mars", "Jupiter": "Jupiter",
        "Saturn": "Saturne", "Uranus": "Uranus", "Neptune": "Neptune", "Pluto": "Pluton", "Ascendant": "l’Ascendant",
        "Medium_Coeli": "le MC"}
NATAL = {"Sun": "votre Soleil natal", "Moon": "votre Lune natale", "Mercury": "votre Mercure natal", "Venus": "votre Vénus natale",
         "Mars": "votre Mars natal", "Jupiter": "votre Jupiter natal", "Saturn": "votre Saturne natal",
         "Uranus": "votre Uranus natal", "Neptune": "votre Neptune natal", "Pluto": "votre Pluton natal",
         "Ascendant": "votre Ascendant", "Medium_Coeli": "votre MC"}
NATAL_MANY = "{names}"
YOUR = {"Sun": "Votre Soleil", "Moon": "Votre Lune", "Mercury": "Votre Mercure", "Venus": "Votre Vénus", "Mars": "Votre Mars",
        "Jupiter": "Votre Jupiter", "Saturn": "Votre Saturne", "Uranus": "Votre Uranus", "Neptune": "Votre Neptune",
        "Pluto": "Votre Pluton"}
ASPECT_TO = {"conjunction": "une conjonction avec", "sextile": "un sextile avec", "square": "un carré avec",
             "trine": "un trigone avec", "opposition": "une opposition avec"}
SOLAR_POINT_NAME = {"Ascendant": "l’Ascendant", "Medium_Coeli": "le MC"}

# L’Ascendant et le MC n’ont pas de maison natale : à la place, ce qu’ils signifient (phrases entières)
POINT_GIST = {"Ascendant": "L’Ascendant décrit votre première réaction devant les gens et les circonstances nouvelles.",
              "Medium_Coeli": "Le MC montre votre but professionnel et la façon dont on vous voit au travail."}

# --- les faits (les planètes du ciel) --------------------------------------------------------------------------------
VERB = {   # (futur, passé) ; {again} — « de nouveau » ou rien
    "soft": ("sera {again}en harmonie exacte avec {obj}", "a été {again}en harmonie exacte avec {obj}"),
    "hard": ("sera {again}en tension exacte avec {obj}", "a été {again}en tension exacte avec {obj}"),
    "conj": ("passera {again}exactement sur {obj}", "est passé {again}exactement sur {obj}"),
}
PAIR_OBJ = {"soft": "avec ", "hard": "avec ", "conj": "sur "}      # devant le deuxième point de « …, et le 3 mars, … »
FACT = "Le {d}, {Planet} {verb}."
FACT_AGAIN = "Le {d}, {Planet} {verb}, comme le {prev}."
FACT_PAIR = "Le {d}, {Planet} {verb}, et le {d2}, {obj2}."
NEAR = ("Le {d}, {Planet} sera tout près de former {target}, puis reculera avant que l’aspect devienne exact.",
        "Le {d}, {Planet} était tout près de former {target}, puis a reculé avant que l’aspect devienne exact.")
NEAR_FAR = ("Le {d}, {Planet} sera au plus près de former {target}, sans que l’aspect devienne exact.",
            "Le {d}, {Planet} était au plus près de former {target}, sans que l’aspect devienne exact.")
NEAR_CLOSE_ORB = 1.0     # degrés : plus près — « tout près »
NEAR_STATION = ("Le {d}, {Planet} s’arrêtera en maison {h} de votre thème et fera demi-tour, juste avant de former {target}.",
                "Le {d}, {Planet} s’est arrêté en maison {h} de votre thème et a fait demi-tour, juste avant de former {target}.")
PREV = ("La vague précédente de ce genre date du {prev}.", "La vague précédente de ce genre viendra le {prev}.")  # (passée, à venir)
BOTH_FACT = ("Le {d}, deux planètes formeront en même temps un aspect exact avec {point}.",
             "Le {d}, deux planètes ont formé en même temps un aspect exact avec {point}.")
STATE = {"soft": "en harmonie avec ce point", "hard": "en tension avec ce point", "conj": "tout près de ce point"}
BOTH_STATE = ("{P1} sera {s1}, et {P2}, {s2}.", "{P1} était {s1}, et {P2}, {s2}.")   # {s2} — sans « avec ce point »
BOTH_SAME = ("{P1} et {P2} seront tous deux {s1}.", "{P1} et {P2} étaient tous deux {s1}.")
BOTH_PREV = "Pour {Planet}, ce n’est pas la première vague : la précédente {was} le {prev}."
WAS = ("a eu lieu", "aura lieu")                                # (la vague précédente est passée, à venir)
WHERE = "{Point} est en maison {h} de votre thème : {area}."
WHERE_MANY = "{count} points sont en maison {h} de votre thème : {area}."
COUNT = {2: "Les deux", 3: "Les trois", 4: "Les quatre"}
COUNT_OTHER = "Tous les"
LEADS = ["C’est pourquoi", "De ce fait,", "Cela veut dire que"]
RESULT_LINE = "{lead} {result}."

# --- les liens avec la révolution solaire (seulement d’après les données) -----------------------------------------------------
SOLAR_STATE = {"soft": "en harmonie avec", "hard": "en tension avec", "conj": "tout près de"}
LINK_SAME = ["Le même lien se maintient toute l’année : {SP} de la révolution solaire est aussi {state} {inst}.",
             "Cela répète un lien de l’année : {SP} de la révolution solaire est aussi {state} {inst}."]
LINK_SAME_END = ["Ces jours-ci, la tendance principale de l’année se voit tout particulièrement.",
                 "Ces jours renforcent ce que promet l’année.",
                 "Ce que la révolution solaire promet pour l’année se remarque davantage ces jours-là."]
LINK_MAX = 2
LINK_SUPPORT = ("Il y a aussi un appui : {SP} de la révolution solaire est en harmonie avec {inst} toute l’année, et la tension de ces "
                "jours est donc plus facile à porter.")
LINK_SUPPORT_MORE = ("De plus, {SP} de la révolution solaire est en harmonie avec {inst} toute l’année, et cela donne aussi de la force.")
LINK_EASE = ("Cette année, {SP} de la révolution solaire est en tension avec {inst} : cet appui peut donc aider à alléger la tension de "
             "l’année.")
LINK_BOTH_HARD = ("Cette année, {subject} {be} déjà en tension avec {SP} de la révolution solaire : mieux vaut donc garder plus de forces "
                  "en réserve que d’habitude.")
LINK_BOTH_SOFT = ("{SP} de la révolution solaire est aussi en harmonie avec {inst} toute l’année, et le résultat de ces jours a donc des "
                  "chances de durer.")
RULER = ["{Planet} est le maître de votre année : ces jours sont donc très liés à la tâche principale de l’année.",
         "De plus, {Planet} est le maître de votre année : cet événement pèse donc plus que les autres transits du mois.",
         "{Planet} est aussi le maître de votre année : mieux vaut donc prévoir ces dates avec plus de soin."]
RULER_MAX = 3
TONE = "{Point} est en maison {h} de votre thème, là où tombe l’Ascendant de la révolution solaire : {note}."

# --- un mois calme ---------------------------------------------------------------------------------------------------
QUIET = ("En {mon}, aucun nouveau transit long ne commence, et {exact}. Le mois peut donc passer plus calmement, sans virage brusque.",
         "En {mon}, aucun nouveau transit long n’a commencé, et {exact_past}. Le mois a donc pu passer plus calmement, sans virage "
         "brusque.")
QUIET_EXACT = {0: ("il n’y a pas de date exacte des planètes lentes", "il n’y a pas eu de date exacte des planètes lentes")}

# --- le fond : le Soleil dans vos maisons --------------------------------------------------------------------------------
SUN_ALL = ("Tout le mois, le Soleil traverse votre maison {h} : {x} passent au premier plan.",
           "Tout le mois, le Soleil a traversé votre maison {h} : {x} ont occupé le premier plan.")
SUN_FROM = ("À partir du {d}, le Soleil traversera votre maison {h} : {x} passeront au premier plan.",
            "À partir du {d}, le Soleil a traversé votre maison {h} : {x} ont occupé le premier plan.")
SUN_NOW = "Depuis le {d}, le Soleil traverse votre maison {h} : {x} passent au premier plan."
SUN_TONE = "C’est aussi la maison où tombe l’Ascendant de la révolution solaire : {note}."

# --- les éclipses (bibliothèque) ---------------------------------------------------------------------------------------
ECL_TYPE = {"solar": {"total": "totale", "annular": "annulaire", "partial": "partielle", "annular-total": "hybride",
                      "hybrid": "hybride"},
            "lunar": {"total": "totale", "partial": "partielle", "penumbral": "pénombrale"}}
ECL_FACT = ("Le {d}, il y aura {name}.", "Le {d}, il y a eu {name}.")
ECL_KIND = {"solar": "solaire", "lunar": "lunaire"}
ECL_WHERE = ("Elle tombe en maison {h} de votre thème{near} : {area}.", "Elle est tombée en maison {h} de votre thème{near} : {area}.")
ECL_NEAR = ", près de {inst}"
ECL_NEAR_NOTIME = ("Elle a lieu près de {inst}.", "Elle a eu lieu près de {inst}.")
ECL_MEANS = {"solar": ["Les éclipses solaires ouvrent souvent une nouvelle étape.",
                       "Une éclipse solaire est un moment propice pour commencer quelque chose de nouveau."],
             "lunar": ["Les éclipses lunaires closent souvent ce qui a déjà commencé.",
                       "Une éclipse lunaire montre souvent ce qui est déjà mûr et ce qui n’est plus nécessaire."]}
ECL_RESULT = {"solar": [("une chose nouvelle commencée autour de cette date a des chances de prendre racine",
                         "une chose nouvelle commencée autour de cette date a eu des chances de prendre racine"),
                        ("il est bon de remarquer ce qui demande un nouveau départ, sans presser le premier pas",
                         "il était bon de remarquer ce qui demandait un nouveau départ, sans presser le premier pas")],
              "lunar": [("on voit clairement ce qu’il vaut la peine de terminer ou de laisser partir",
                         "on a vu clairement ce qu’il valait la peine de terminer ou de laisser partir"),
                        ("il est plus facile de faire le bilan et de reconnaître honnêtement ce qui ne marche plus",
                         "il a été plus facile de faire le bilan et de reconnaître honnêtement ce qui ne marchait plus")]}
ECL_NEAR_ORB = 3.0
ECL_STEP = {"solar": "notez une chose que vous voulez commencer dans les prochains mois et faites le premier pas dans la semaine qui "
                     "suit l’éclipse",
            "lunar": "faites la liste de ce qui a fait son temps parmi ce que vous avez commencé, et terminez l’une de ces choses"}
ECL_STEP_LABEL = "Éclipse du {d}"

# --- les listes en « Complet » --------------------------------------------------------------------------------------------
ALSO = "Ce mois-ci aussi : {items}."
ALSO_AGAIN = "{d} — {title}, de nouveau"
ALSO_NEAR = "{d} — {title}, au plus près"
ALSO_EXACT = "{d} — {title}"
ALSO_START = "{d} — début de {title}"
ALSO_END = "{d} — fin de {title}"
ALSO_STATION = {"SR": "{d} — {planet} devient rétrograde (votre maison {h})",
                "SD": "{d} — {planet} reprend son mouvement direct (votre maison {h})"}
ALSO_ECLIPSE = "{d} — éclipse {kind} {type} (votre maison {h})"
CONTINUE = "Toujours en cours : {items}."
POINTER = "Au début du mois prochain, le {d} : {title}."
LINKS_TEXT = ("Vous trouverez chaque transit en détail dans « Votre année · transits », et le sujet de l’année dans « Révolution "
              "solaire ».")
LINKS_TEXT_FREE = "Vous trouverez chaque transit en détail dans « Votre année · transits »."
LINK_TRANSITS = "« Votre année · transits »"
LINK_SOLAR = "« Révolution solaire »"

# --- « Ce que vous pouvez faire » -------------------------------------------------------------------------------------------
STEP_LABEL = "Autour du {d}"
SUN_STEP_LABEL = "Tant que le Soleil est en maison {h} de votre thème"

# --- « Pourquoi ? » ----------------------------------------------------------------------------------------------------
WHY_ECLIPSE = "Éclipse {kind} ({type}, bibliothèque) : {when}, {pos}"
WHY_HOUSE = ", maison {h} de votre thème"
WHY_SOLAR = "{SP} de la révolution solaire → {point} : {aspect}, orbe {orb}"
WHY_RULER = "Maître de l’année : {planet} (régit le signe de l’Ascendant de la révolution solaire)"
WHY_STATION = "{planet} : mouvement {motion} depuis le {when}, {pos}"
WHY_DIRECT, WHY_RETRO = "direct", "rétrograde"
WHY_COMPUTER_TIME = "{date}, {time}, heure de votre ordinateur"
WHY_SUN_RULE = "le Soleil dans le ciel : à midi UTC chaque jour, selon les cuspides de votre thème"
WHY_MAIN_RULE = ("l’essentiel est l’événement le plus important du mois : les dates exactes des planètes lentes et les transits vers le "
                 "Soleil, la Lune, l’Ascendant, le MC et le maître du thème{solar} passent d’abord ; une vague répétée, ensuite")
WHY_MAIN_SOLAR = ", ainsi que les liens avec la révolution solaire,"
HEADLINE_ECLIPSE = "{d} · éclipse {kind}"
EVENT_ECLIPSE = "{d} · éclipse {kind} {type}"

NO_TIME_NOTE = ("Sans heure de naissance, le résumé repose seulement sur les transits, sans la révolution solaire : sans l’heure, on ne "
                "peut pas la calculer.")

RESULT = {   # [planète du ciel][nature] → [(maintenant, passé)] : la conclusion après « C’est pourquoi / De ce fait, / … »
    "Jupiter": {
        "soft": [("il est plus facile de saisir une possibilité que d’autres vous offrent",
                  "il a été plus facile de saisir une possibilité que d’autres vous offraient"),
                 ("un projet plus audacieux a plus de chances de se réaliser", "un projet plus audacieux a eu plus de chances de se réaliser"),
                 ("une demande d’aide ou une candidature reçoit plus souvent un oui",
                  "une demande d’aide ou une candidature a reçu plus souvent un oui"),
                 ("il est plus facile de croire en vous et de montrer ce que vous savez faire",
                  "il a été plus facile de croire en vous et de montrer ce que vous saviez faire")],
        "conj": [("l’envie vient de dépasser vos limites habituelles et d’embrasser davantage",
                  "l’envie venait de dépasser vos limites habituelles et d’embrasser davantage"),
                 ("les possibilités nouvelles se voient mieux si vous ne les refusez pas d’emblée",
                  "les possibilités nouvelles se voyaient mieux si vous ne les refusiez pas d’emblée"),
                 ("vous voulez davantage, et il est bon de mesurer ce que vous pouvez vraiment porter",
                  "vous vouliez davantage, et il était bon de mesurer ce que vous pouviez vraiment porter"),
                 ("un projet connu peut prendre une autre ampleur", "un projet connu a pu prendre une autre ampleur")],
        "hard": [("il est facile d’accepter plus que ne le permettent votre temps et vos forces",
                  "il a été facile d’accepter plus que ne le permettaient votre temps et vos forces"),
                 ("il est bon de vérifier les promesses, les vôtres et celles des autres, avec des chiffres",
                  "il était bon de vérifier les promesses, les vôtres et celles des autres, avec des chiffres"),
                 ("l’optimisme peut aller plus vite que vos moyens, et garder une marge aide",
                  "l’optimisme a pu aller plus vite que vos moyens, et garder une marge aidait"),
                 ("l’envie de tout faire à la fois peut disperser votre énergie",
                  "l’envie de tout faire à la fois a pu disperser votre énergie")]},
    "Saturn": {
        "soft": [("les projets pensés en mois, et non en jours, réussissent particulièrement bien",
                  "les projets pensés en mois, et non en jours, ont particulièrement bien réussi"),
                 ("les accords de ces semaines peuvent se révéler fiables", "les accords de ces semaines ont pu se révéler fiables"),
                 ("les petits pas réguliers donnent un résultat sur lequel vous appuyer",
                  "les petits pas réguliers ont donné un résultat sur lequel vous appuyer"),
                 ("il est plus facile de mettre de l’ordre dans vos affaires et de terminer ce qui est commencé",
                  "il a été plus facile de mettre de l’ordre dans vos affaires et de terminer ce qui était commencé")],
        "conj": [("il faut prendre plus au sérieux les obligations et les délais",
                  "il a fallu prendre plus au sérieux les obligations et les délais"),
                 ("ce qui ne tient que par habitude peut demander une révision",
                  "ce qui ne tenait que par habitude a pu demander une révision"),
                 ("la responsabilité grandit, et la solidité du résultat aussi",
                  "la responsabilité a grandi, et la solidité du résultat aussi"),
                 ("il est bon de vérifier honnêtement quelles promesses sont à votre portée",
                  "il était bon de vérifier honnêtement quelles promesses étaient à votre portée")],
        "hard": [("les choses peuvent avancer plus lentement que vous ne le voudriez et demander de la patience",
                  "les choses ont pu avancer plus lentement que vous ne le vouliez et demander de la patience"),
                 ("on voit où il manque un appui ou un plan", "on a vu où il manquait un appui ou un plan"),
                 ("les limites vous aident à voir ce qui compte vraiment", "les limites ont aidé à voir ce qui comptait vraiment"),
                 ("la fatigue s’accumule plus vite, et il est bon de prévoir le repos à l’avance",
                  "la fatigue s’accumulait plus vite, et il était bon de prévoir le repos à l’avance")]},
    "Uranus": {
        "soft": [("il est plus facile de changer une routine connue sans pertes inutiles",
                  "il a été plus facile de changer une routine connue sans pertes inutiles"),
                 ("une idée ou une rencontre inattendue peut ouvrir un nouveau chemin",
                  "une idée ou une rencontre inattendue a pu ouvrir un nouveau chemin"),
                 ("essayer du neuf est plus facile, et cela prend vite racine", "essayer du neuf était plus facile, et cela a vite pris racine"),
                 ("vous avez plus de liberté et pouvez la diriger vers ce que vous voulez changer depuis longtemps",
                  "vous aviez plus de liberté et pouviez la diriger vers ce que vous vouliez changer depuis longtemps")],
        "conj": [("des changements de plans soudains et un grand désir de liberté sont possibles",
                  "des changements de plans soudains et un grand désir de liberté étaient possibles"),
                 ("votre façon de vivre habituelle peut changer soudain", "votre façon de vivre habituelle a pu changer soudain"),
                 ("les cadres habituels deviennent étroits, et l’envie vient d’essayer autrement",
                  "les cadres habituels devenaient étroits, et l’envie venait d’essayer autrement"),
                 ("les décisions peuvent venir à l’improviste, et il est bon de les noter",
                  "les décisions pouvaient venir à l’improviste, et il était bon de les noter")],
        "hard": [("les plans peuvent changer au dernier moment, et un plan de secours est utile",
                  "les plans pouvaient changer au dernier moment, et un plan de secours était utile"),
                 ("l’envie vient de tout changer d’un coup, alors qu’il suffit souvent de changer une chose",
                  "l’envie venait de tout changer d’un coup, alors qu’il suffisait souvent de changer une chose"),
                 ("la tension nerveuse est plus forte que d’habitude et a besoin d’une issue",
                  "la tension nerveuse était plus forte que d’habitude et avait besoin d’une issue"),
                 ("les surprises demandent de la souplesse, et non des décisions hâtives",
                  "les surprises demandaient de la souplesse, et non des décisions hâtives")]},
    "Neptune": {
        "soft": [("il est plus facile de faire confiance à votre intuition et de voir ce que vous partagez avec les autres",
                  "il a été plus facile de faire confiance à votre intuition et de voir ce que vous partagiez avec les autres"),
                 ("l’imagination et la compassion deviennent un vrai appui", "l’imagination et la compassion sont devenues un vrai appui"),
                 ("les idées créatives viennent plus facilement que d’habitude", "les idées créatives sont venues plus facilement que d’habitude"),
                 ("il est plus facile de pardonner et de laisser partir une vieille rancune",
                  "il a été plus facile de pardonner et de laisser partir une vieille rancune")],
        "conj": [("les limites s’estompent, et il importe de demander plutôt que de deviner",
                  "les limites s’estompaient, et il importait de demander plutôt que de deviner"),
                 ("il y a plus de rêves et d’inspiration, et aussi plus de fatigue sans repos",
                  "il y a eu plus de rêves et d’inspiration, et aussi plus de fatigue sans repos"),
                 ("votre sensibilité grandit, et le silence et le repos sont plus souvent nécessaires",
                  "votre sensibilité a grandi, et le silence et le repos ont été plus souvent nécessaires"),
                 ("il est facile d’idéaliser des personnes ou des projets, et garder les faits sous les yeux aide",
                  "il a été facile d’idéaliser des personnes ou des projets, et garder les faits sous les yeux aidait")],
        "hard": [("il est facile de prendre ce que vous désirez pour la réalité, et il est bon de comparer les décisions aux faits",
                  "il a été facile de prendre ce que vous désiriez pour la réalité, et il était bon de comparer les décisions aux faits"),
                 ("vous pouvez avoir moins de forces que d’habitude, et il vaut la peine de les ménager",
                  "vous avez pu avoir moins de forces que d’habitude, et il valait la peine de les ménager"),
                 ("les choses deviennent plus confuses, et mieux vaut confirmer l’important par écrit",
                  "les choses sont devenues plus confuses, et mieux valait confirmer l’important par écrit"),
                 ("une déception est possible là où vous attendiez davantage", "une déception a été possible là où vous attendiez davantage")]},
    "Pluto": {
        "soft": [("vous avez la force de changer ce qui vous gêne depuis longtemps",
                  "vous aviez la force de changer ce qui vous gênait depuis longtemps"),
                 ("une conversation ou une décision de fond peut améliorer la situation",
                  "une conversation ou une décision de fond a pu améliorer la situation"),
                 ("il est plus facile d’aller au fond des choses et de vous défaire du superflu",
                  "il a été plus facile d’aller au fond des choses et de vous défaire du superflu"),
                 ("votre force intérieure grandit, et vous pouvez la mettre dans une chose importante",
                  "votre force intérieure a grandi, et vous avez pu la mettre dans une chose importante")],
        "conj": [("l’ancien s’en va, et il reste de la place pour le nouveau", "l’ancien s’en est allé, et il est resté de la place pour le nouveau"),
                 ("un renouvellement intérieur se fait, même s’il n’est pas toujours facile",
                  "un renouvellement intérieur s’est fait, même s’il n’était pas toujours facile"),
                 ("l’essentiel gagne en importance, et le secondaire perd du poids",
                  "l’essentiel a gagné en importance, et le secondaire a perdu du poids"),
                 ("quelque chose change en profondeur, et ces changements demandent du temps",
                  "quelque chose changeait en profondeur, et ces changements demandaient du temps")],
        "hard": [("il est plus facile de décider une fois pour toutes où vous ne cédez plus",
                  "il a été plus facile de décider une fois pour toutes où vous ne cédiez plus"),
                 ("une pression extérieure est possible, et il importe de ne pas renoncer à ce qui compte le plus",
                  "une pression extérieure a été possible, et il importait de ne pas renoncer à ce qui comptait le plus"),
                 ("la lutte d’influence coûte de l’énergie, et il est bon de choisir ce qui vaut vraiment un combat",
                  "la lutte d’influence coûtait de l’énergie, et il était bon de choisir ce qui valait vraiment un combat"),
                 ("les vieilles peurs peuvent se faire remarquer, et il est plus facile de les regarder calmement",
                  "les vieilles peurs ont pu se faire remarquer, et il était plus facile de les regarder calmement")]},
    "Mars": {
        "soft": [("il est plus facile de vous mettre à l’ouvrage et d’aller jusqu’au bout",
                  "il a été plus facile de vous mettre à l’ouvrage et d’aller jusqu’au bout"),
                 ("la détermination aide au lieu de gêner", "la détermination a aidé au lieu de gêner"),
                 ("vous avez de l’énergie pour ce que vous remettez d’ordinaire", "vous aviez de l’énergie pour ce que vous remettez d’ordinaire"),
                 ("votre initiative trouve un écho chez les gens", "votre initiative a trouvé un écho chez les gens")],
        "conj": [("votre énergie monte et demande une tâche claire", "votre énergie est montée et demandait une tâche claire"),
                 ("on vous voit davantage, et vous agissez avec plus de décision que d’habitude",
                  "on vous voyait davantage, et vous agissiez avec plus de décision que d’habitude"),
                 ("l’envie vient d’agir tout de suite, et avoir un plan aide", "l’envie venait d’agir tout de suite, et avoir un plan aidait"),
                 ("votre élan est fort, et il est bon de le diriger vers un seul projet",
                  "votre élan était fort, et il était bon de le diriger vers un seul projet")],
        "hard": [("la hâte tourne facilement à la dispute, et mieux vaut laisser passer une nuit avant les décisions importantes",
                  "la hâte tournait facilement à la dispute, et mieux valait laisser passer une nuit avant les décisions importantes"),
                 ("l’irritation naît de petits riens et a besoin de sortir par le mouvement",
                  "l’irritation naissait de petits riens et avait besoin de sortir par le mouvement"),
                 ("l’impatience vous pousse, tandis que la tâche demande du soin",
                  "l’impatience vous poussait, tandis que la tâche demandait du soin"),
                 ("une dispute peut s’allumer vite, et mieux vaut faire une pause avant",
                  "une dispute pouvait s’allumer vite, et mieux valait faire une pause avant")]},
}

MIX = {   # deux planètes vers le même point en une semaine : la conclusion selon leurs natures
    ("hard", "soft"): [("une dispute est possible, et un accord trouvé calmement ces jours-là peut aussi bien tenir",
                        "une dispute était possible, et un accord trouvé calmement ces jours-là a aussi pu bien tenir"),
                       ("la tension et l’appui arrivent en même temps, et la hâte fait plus de mal que la patience",
                        "la tension et l’appui sont arrivés en même temps, et la hâte faisait plus de mal que la patience"),
                       ("une question difficile peut se régler si vous ne la tranchez pas à chaud",
                        "une question difficile a pu se régler si vous ne la tranchiez pas à chaud")],
    ("soft", "soft"): [("l’appui est double, et ce qui est prévu se fait plus facilement",
                        "l’appui était double, et ce qui était prévu s’est fait plus facilement"),
                       ("ces jours sont bons pour un pas important", "ces jours étaient bons pour un pas important"),
                       ("les gens et les circonstances viennent plus facilement à votre rencontre",
                        "les gens et les circonstances sont venus plus facilement à votre rencontre")],
    ("hard", "hard"): [("la charge est plus grande, et il est bon de prévoir ces jours avec une marge",
                        "la charge était plus grande, et il était bon de prévoir ces jours avec une marge"),
                       ("il y a plus de pression que d’habitude, et il importe de ne pas tout porter",
                        "il y a eu plus de pression que d’habitude, et il importait de ne pas tout porter"),
                       ("mieux vaut laisser les décisions pour un jour plus calme", "mieux valait laisser les décisions pour un jour plus calme")],
}

HOUSE_AREA = {   # après « maison N de votre thème : » : où, dans la vie (plusieurs formes, pour varier)
    1: ["il s’agit de la façon dont vous vous présentez et dont vous vous sentez",
        "cela se remarque surtout dans votre initiative et votre manière d’agir", "il s’agit de votre bien-être et de vos projets personnels"],
    2: ["il s’agit de votre argent, de vos revenus et de vos affaires", "cela se remarque surtout dans ce que vous gagnez et dépensez",
        "il s’agit de l’estime de soi et du prix que vous donnez à votre travail"],
    3: ["il s’agit de conversations, d’études et de petits déplacements",
        "cela se remarque surtout dans les messages, les accords et les échanges avec le voisinage ou la fratrie",
        "il s’agit de votre façon d’apprendre et d’échanger des nouvelles"],
    4: ["il s’agit du foyer, de la famille et de la vie de tous les jours",
        "cela se remarque surtout dans les affaires de la maison et les relations avec vos parents proches",
        "il s’agit de votre sentiment d’appui et de votre logement"],
    5: ["il s’agit de la création, des loisirs et de la joie", "cela se remarque surtout en amour, dans les loisirs et le temps pour vous",
        "il s’agit de ce qui vous donne du plaisir"],
    6: ["il s’agit du travail quotidien, des habitudes et de la santé", "cela se remarque surtout dans vos tâches de travail et vos habitudes",
        "il s’agit de vos horaires et du soin de votre corps"],
    7: ["il s’agit des relations à deux et de la collaboration",
        "cela se remarque surtout dans les accords avec une autre personne ou quelqu’un du travail",
        "il s’agit des personnes avec qui vous faites les choses"],
    8: ["il s’agit de la confiance et de l’argent que vous partagez avec quelqu’un",
        "cela se remarque surtout dans les papiers, les comptes et les accords remis depuis longtemps",
        "il s’agit de la proximité et des conversations qui demandent de la franchise"],
    9: ["il s’agit des études, des voyages et de vos idées sur le monde", "cela se remarque surtout dans les projets lointains et les expériences nouvelles",
        "il s’agit de ce en quoi vous croyez et de ce que vous voulez apprendre"],
    10: ["il s’agit du travail, de la réputation et des buts professionnels",
         "cela se remarque surtout dans votre carrière et dans le regard des autres", "il s’agit de votre but et des résultats de votre travail"],
    11: ["il s’agit d’amitiés, d’esprits proches et de projets d’avenir",
         "cela se remarque surtout dans les projets partagés avec des amis ou des collègues",
         "il s’agit de vos espoirs et des personnes qui les partagent"],
    12: ["il s’agit du repos, de la solitude et du calme intérieur", "cela se remarque surtout dans ce qui se passe en coulisses",
         "il s’agit du temps de récupération et des occupations tranquilles"],
}

TONE_NOTE = {   # la maison de l’Ascendant de la révolution solaire : ce qui pèse le plus cette année
    1: "cette année, les projets personnels et le bien-être passent d’abord",
    2: "cette année, les revenus demandent plus d’attention",
    3: "cette année, les conversations et les études prennent plus de place",
    4: "cette année, le foyer et la famille ont davantage besoin de vous",
    5: "cette année, la création et la joie comptent plus que d’habitude",
    6: "cette année, le rythme quotidien et les habitudes de travail décident de beaucoup",
    7: "cette année, les relations et la collaboration sont au centre de l’attention",
    8: "cette année, l’argent partagé et la confiance demandent de la franchise",
    9: "cette année, les études et les voyages ouvrent plus de possibilités",
    10: "cette année, la carrière et la réputation sont bien en vue",
    11: "cette année, les amitiés et les projets partagés comptent beaucoup",
    12: "cette année, le repos et le silence sont plus souvent nécessaires",
}

SUN_FOCUS = {   # le Soleil dans une maison : ce qui passe au premier plan (au pluriel)
    1: "vos projets personnels et votre bien-être", 2: "vos propres revenus et dépenses",
    3: "les conversations, les études et les petits déplacements", 4: "le foyer, la famille et la vie de tous les jours",
    5: "la création, les loisirs et le temps libre", 6: "le travail quotidien, les habitudes et la santé",
    7: "la collaboration et les projets communs", 8: "l’argent partagé, les papiers et la confiance",
    9: "les études, les voyages et les idées nouvelles", 10: "le travail, les buts et la réputation",
    11: "les amitiés, les esprits proches et les projets d’avenir", 12: "le repos, le silence et le bilan",
}

SUN_STEP = {   # un conseil pour le temps où le Soleil est dans une maison
    1: "réservez une demi-heure par jour à ce qui nourrit votre bien-être : une promenade, le sommeil ou l’exercice",
    2: "revoyez les dépenses du mois passé et choisissez un poste que vous pourriez réduire",
    3: "inscrivez-vous à un cours court ou lisez le livre que vous remettez toujours",
    4: "rangez un coin de votre logement, celui qui vous gêne depuis longtemps",
    5: "réservez une soirée par semaine à un loisir ou à une rencontre agréable, et à rien d’autre",
    6: "choisissez une habitude utile et répétez-la chaque jour pendant deux semaines",
    7: "convenez avec une autre personne ou quelqu’un du travail d’une tâche commune et de qui fait quoi",
    8: "faites la liste des comptes et des papiers qui demandent de l’attention, et réglez le premier point",
    9: "préparez le voyage ou le cours auquel vous pensez depuis longtemps : renseignez-vous sur le prix ou les dates",
    10: "notez un but professionnel pour les six prochains mois et le premier pas vers lui",
    11: "renouez par un message avec une connaissance perdue de vue depuis longtemps, et proposez une rencontre",
    12: "réservez une soirée par semaine au repos, sans tâches ni écrans",
}

STEP = {   # [maison natale du point][nature] → deux conseils (l’Ascendant compte comme maison 1, le MC comme maison 10)
    1: {"soft": ["prenez un petit projet en votre nom et montrez le résultat",
                 "demandez ce que vous voulez depuis longtemps, directement et sans vous excuser"],
        "conj": ["changez une chose dans votre façon de commencer les projets ou les conversations",
                 "notez ce que vous voulez pour vous et faites le premier pas"],
        "hard": ["quand quelqu’un vous presse, répondez le lendemain et non sur le moment",
                 "nommez une limite que vous ne voulez plus franchir, et tenez-la"]},
    2: {"soft": ["demandez un prix juste pour le travail que vous faites bien",
                 "mettez de côté une petite somme et décidez à quoi elle servira"],
        "conj": ["faites la liste de vos sources de revenus et voyez laquelle vous pourriez renforcer",
                 "décidez ce qu’il vaut la peine d’acheter pour longtemps et à quoi renoncer"],
        "hard": ["n’achetez rien de cher sans comparer au moins trois offres",
                 "fixez une somme que vous ne dépenserez en aucun cas ce mois-ci, et respectez-la"]},
    3: {"soft": ["écrivez la lettre ou le message que vous remettez toujours",
                 "inscrivez-vous à un cours qui vous aidera au travail ou dans la vie"],
        "conj": ["vérifiez que tous les accords importants sont par écrit",
                 "choisissez un sujet que vous voulez comprendre et lisez un peu dessus chaque jour"],
        "hard": ["relisez les messages importants avant de les envoyer",
                 "avant une conversation qui pourrait tourner à la dispute, notez vos trois idées principales"]},
    4: {"soft": ["invitez votre famille à un repas ou à une promenade",
                 "changez chez vous une chose qui rendra le lieu plus accueillant"],
        "conj": ["réglez une question de la maison que tout le monde remet",
                 "parlez avec votre famille des projets qui touchent au logement"],
        "hard": ["avant de discuter à la maison, donnez-vous une heure pour retrouver votre calme",
                 "répartissez par écrit les tâches de la maison, pour ne pas tout porter"]},
    5: {"soft": ["commencez le projet créatif ou le loisir que vous voulez essayer depuis longtemps",
                 "prévoyez un rendez-vous ou une rencontre qui vous réjouira"],
        "conj": ["consacrez un jour libre entier à ce qui vous donne de la joie",
                 "montrez à quelqu’un votre travail créatif, même inachevé"],
        "hard": ["ne promettez à personne plus de temps que vous n’en avez, même pour une chose agréable",
                 "si la joie est devenue une obligation, changez pendant une semaine la forme de votre loisir"]},
    6: {"soft": ["occupez-vous de la tâche de travail que vous remettez toujours",
                 "prenez le rendez-vous de contrôle médical que vous prévoyez depuis longtemps"],
        "conj": ["réorganisez votre journée pour qu’elle laisse du temps au mouvement",
                 "retirez de votre journée une chose qui prend du temps et n’apporte rien"],
        "hard": ["n’acceptez pas de tâches en plus avant d’avoir terminé celles d’aujourd’hui",
                 "prévoyez la journée avec une marge et faites une pause chaque heure"]},
    7: {"soft": ["proposez à une autre personne ou à quelqu’un du travail un projet commun utile aux deux",
                 "remerciez la personne avec qui vous travaillez ou vivez pour une chose précise"],
        "conj": ["parlez avec une autre personne ou quelqu’un du travail de ce que chaque partie attend de la collaboration",
                 "revoyez les conditions d’un projet commun et notez ce qui devrait changer"],
        "hard": ["dans une discussion, redites d’abord avec vos mots la position de l’autre, puis donnez la vôtre",
                 "ne signez pas d’accord commun dans la hâte : prenez un jour pour y penser"]},
    8: {"soft": ["réglez une question d’argent en attente ou mettez vos papiers en ordre",
                 "parlez franchement avec un proche de ce qui compte pour vous"],
        "conj": ["faites la liste de vos dépenses ou engagements partagés et voyez ce qui a changé",
                 "décidez de quelle vieille habitude ou de quel objet vous pouvez déjà vous séparer"],
        "hard": ["remettez les décisions sur l’argent partagé jusqu’à ce que vous ayez toutes les données",
                 "si une conversation sur l’argent ou la confiance approche, commencez par les points d’accord"]},
    9: {"soft": ["inscrivez-vous au cours ou au voyage auquel vous pensez depuis longtemps",
                 "parlez avec quelqu’un qui en sait plus que vous sur un sujet qui vous intéresse"],
        "conj": ["choisissez un nouveau domaine d’étude et réservez-lui une heure par semaine",
                 "revoyez vos vieilles croyances et notez lesquelles ne correspondent plus à la réalité"],
        "hard": ["vérifiez vos documents et vos billets bien avant un voyage",
                 "ne discutez pas d’idées si le but de la conversation est de trouver un accord"]},
    10: {"soft": ["montrez aux personnes dont dépend votre travail un résultat dont vous tirez de la fierté",
                  "envoyez le CV, la candidature ou la proposition que vous préparez depuis longtemps"],
         "conj": ["notez le but professionnel que vous voulez atteindre dans un an et le premier pas",
                  "prenez une tâche qui montre de quoi vous êtes capable"],
         "hard": ["ne promettez pas au travail plus que vous ne pouvez rendre à temps",
                  "avant une conversation de travail importante, préparez des faits et des chiffres"]},
    11: {"soft": ["proposez un projet commun à vos amis ou à des esprits proches",
                  "rejoignez un groupe ou une communauté proche de vos centres d’intérêt"],
         "conj": ["revoyez vos projets pour l’année et rayez ceux qui ne sont plus les vôtres",
                  "donnez rendez-vous à quelqu’un qui partage vos buts"],
         "hard": ["n’acceptez pas une sortie de groupe qui ne vous plaît pas seulement pour suivre les autres",
                  "s’il y a de la tension dans un groupe, parlez du sujet et non des personnes"]},
    12: {"soft": ["prévoyez une journée de repos sans tâches ni messages", "aidez quelqu’un en silence, sans attendre de merci"],
         "conj": ["notez le soir les pensées qui vous empêchent de dormir",
                  "réservez un moment à part pour penser à ce qui compte maintenant pour vous"],
         "hard": ["couchez-vous à l’heure et ne remettez pas le repos à plus tard",
                  "si l’inquiétude ne passe pas, parlez-en à une personne de confiance"]},
}

FRAGMENT_TABLES = ("RESULT", "MIX", "HOUSE_AREA", "TONE_NOTE", "SUN_FOCUS", "SUN_STEP", "STEP", "ECL_RESULT",
                   "ECL_STEP", "NATAL", "ASPECT_TO", "STATE", "SOLAR_STATE", "ECL_TYPE", "ECL_KIND", "QUIET_EXACT",
                   "SOLAR_POINT_NAME", "VERB", "NEAR", "NEAR_STATION", "ECL_NEAR", "COUNT", "LEADS", "PREV",
                   "NEAR_FAR", "BOTH_SAME", "ECL_WHERE", "LINK_SAME_END", "PAIR_OBJ", "WAS")
