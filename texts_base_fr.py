"""« Bases du thème » en français (étape 4 de la version française, partie 2, 02.01.2027).

Le pendant français de texts_base_es / texts_base_en (et, à travers eux, de texts_base, texts_base_art, texts_detail et des
parties de texts_figures et texts_core qu’utilise «Основа карти»). Écrit pour qui lit en français, pas traduit mot à mot ;
le sens de chaque texte est le même dans toutes les langues. Les clés sont celles des tables ukrainiennes (signes « Ari »,
planètes « sun », points « Sun », éléments «вогонь», modes «кардинальний»).

« vous », guillemets « … », sans accord de genre sur la personne qui lit. Les infinitifs de NEED et RELEASE_HOUSE portent
leur préposition (« de briller », « d’agir »), pour que l’élision soit toujours juste.
"""

TITLE = "Bases du thème"
INTRO = ("Ce qui ressort en premier : les accents les plus forts de votre thème, du plus important au moindre. Chaque point "
         "vient de la position des planètes, et une image l’accompagne pour vous aider à le sentir. Lisez sans vous presser, "
         "et remarquez ce qui résonne en vous.")
STEPS_TITLE = "Ce qui aide :"
IMAGE = "Image"

COUNT_WORDS = {1: "un", 2: "deux", 3: "trois", 4: "quatre", 5: "cinq", 6: "six", 7: "sept", 8: "huit", 9: "neuf", 10: "dix"}

# --- noms --------------------------------------------------------------------------------------------------------
POINT = {"Sun": "le Soleil", "Moon": "la Lune", "Mercury": "Mercure", "Venus": "Vénus", "Mars": "Mars",
         "Jupiter": "Jupiter", "Saturn": "Saturne", "Uranus": "Uranus", "Neptune": "Neptune", "Pluto": "Pluton",
         "Ascendant": "l’Ascendant", "Medium_Coeli": "le MC"}
ARCHETYPE = {"sun": "le Souverain", "moon": "la Gardienne", "mercury": "le Messager", "venus": "l’Artiste",
             "mars": "le Guerrier", "jupiter": "le Sage", "saturn": "l’Architecte", "uranus": "l’Inventeur",
             "neptune": "le Rêveur", "pluto": "l’Alchimiste"}
# « signes de feu », « majorité d’eau », « sans terre »
ELEMENT = {"вогонь": "feu", "земля": "terre", "повітря": "air", "вода": "eau"}
ELEMENT_THE = {"вогонь": "le feu", "земля": "la terre", "повітря": "l’air", "вода": "l’eau"}
MODALITY = {"кардинальний": "cardinaux", "фіксований": "fixes", "мутабельний": "mutables"}
# « le signe opposé (la Balance) »
SIGN_THE = {"Ari": "le Bélier", "Tau": "le Taureau", "Gem": "les Gémeaux", "Can": "le Cancer", "Leo": "le Lion",
            "Vir": "la Vierge", "Lib": "la Balance", "Sco": "le Scorpion", "Sag": "le Sagittaire", "Cap": "le Capricorne",
            "Aqu": "le Verseau", "Pis": "les Poissons"}

# « Mars (l’énergie, l’action et le courage) »
PLANET_CORE = {
    "sun": "volonté, expression de soi et force vitale",
    "moon": "sentiments, besoins et sensibilité",
    "mercury": "esprit, parole et échange d’idées",
    "venus": "amour, beauté et valeurs",
    "mars": "énergie, action et courage",
    "jupiter": "croissance, confiance et ouverture",
    "saturn": "responsabilité, structure et endurance",
    "uranus": "liberté, renouveau et imprévu",
    "neptune": "imagination, compassion et inspiration",
    "pluto": "force profonde, volonté de changer et influence",
}

# « Mars en Capricorne agit {style} », « la barre vous guide {style} »
SIGN_STYLE = {
    "Ari": "avec audace et sans détour, comme un premier pas vers du nouveau",
    "Tau": "avec calme et par le corps, grâce à la constance et au sentiment d’un sol ferme",
    "Gem": "avec légèreté et curiosité, par les mots, les questions et l’échange d’idées",
    "Can": "avec douceur et protection, par le soin et le besoin de sécurité",
    "Leo": "avec générosité et élan, par la création et le désir d’exister pleinement",
    "Vir": "avec attention et application, par le travail utile et l’œil pour le détail",
    "Lib": "avec tact et souci de l’autre, par la recherche d’équilibre et de beauté",
    "Sco": "en profondeur et avec concentration, avec le besoin d’aller au fond des choses",
    "Sag": "avec ouverture et espoir, par la recherche de sens et la liberté d’aller loin",
    "Cap": "avec mesure et endurance, par une construction patiente et de longue haleine",
    "Aqu": "avec indépendance et originalité, le regard tourné vers un avenir commun",
    "Pis": "avec finesse et imagination, par la compassion, le rêve et le sentiment d’unité",
}
ACTS_IN_SIGN = "{name} {loc} agit {style}."

# « votre énergie va vers {HOUSE_AREA} » — avec article ; jamais après « de » ou « à »
HOUSE_AREA = {
    1: "votre propre personne, votre image et votre façon de commencer",
    2: "l’argent, les biens et la valeur que vous vous accordez",
    3: "les conversations, les apprentissages, les petits trajets et la fratrie",
    4: "le foyer, la famille et les racines",
    5: "la création, l’amour naissant, les enfants et le plaisir",
    6: "le travail de chaque jour, la santé et les bonnes habitudes",
    7: "le couple, le mariage et les relations proches à deux",
    8: "les changements profonds, les ressources partagées et l’intimité",
    9: "votre vision du monde, les études, les voyages et la recherche de sens",
    10: "votre vocation, votre carrière et votre place dans le monde",
    11: "les amis, les esprits proches et les rêves d’avenir",
    12: "le silence, votre monde intérieur et la vie spirituelle",
}
# « la maison 7 (couple, mariage et relations à deux) »
HOUSE_TOPIC = {
    1: "personnalité, apparence et nouveaux départs",
    2: "argent, biens et valeur personnelle",
    3: "communication, apprentissages, petits trajets et fratrie",
    4: "foyer, famille et racines",
    5: "création, amour naissant, enfants et plaisir",
    6: "travail quotidien, santé et habitudes",
    7: "couple, mariage et relations à deux",
    8: "changements profonds, ressources partagées et intimité",
    9: "vision du monde, études, voyages et recherche de sens",
    10: "vocation, carrière et place dans le monde",
    11: "amis, esprits proches et rêves d’avenir",
    12: "silence, monde intérieur et vie spirituelle",
}
# « La plupart de vos événements se jouent {HOUSE_SCENE} »
HOUSE_SCENE = {
    1: "dans votre façon de vous présenter et de commencer",
    2: "autour de l’argent, des biens et de l’estime de soi",
    3: "dans les conversations, les études et les petits trajets",
    4: "à la maison, en famille",
    5: "dans la création, en amour, avec des enfants et pendant les loisirs",
    6: "dans le travail quotidien, les habitudes et le soin de la santé",
    7: "dans le couple, le mariage ou les partenariats",
    8: "dans l’intimité, l’argent partagé et les moments de crise",
    9: "dans les études, les voyages et la recherche de sens",
    10: "au travail, dans la carrière et là où l’on vous juge en public",
    11: "entre amis, en équipe et dans les groupes",
    12: "dans la solitude, le silence et le travail intérieur",
}

# --- stelliums ---------------------------------------------------------------------------------------------------
STELLIUM_TITLE = "Stellium {loc}"
STELLIUM_TITLE_HOUSE = "Stellium {loc}, en maison {h}"
STELLIUM_HOUSE_TITLE = "Stellium en maison {h}"
STELLIUM_LEAD = ("{count} planètes se sont réunies dans un même signe, {loc} : {names}. Quand autant de planètes se trouvent "
                 "ensemble, les thèmes du signe résonnent avec une force particulière dans votre vie, comme si tout le thème "
                 "parlait une seule langue.")
STELLIUM_GIFTS = "Chacune de ces planètes apporte sa nuance : {gifts}."
STELLIUM_LIFE_LINE = "Au quotidien, cela se voit ainsi : {life}."
STELLIUM_IN_HOUSE = "Toutes se trouvent en maison {h} : {text}"
STELLIUM_BALANCE_LINE = ("Le revers d’une telle concentration est le déséquilibre. L’équilibre vient du signe opposé ({opp}) : "
                         "il vous apprend à {balance}.")
STELLIUM_HOUSE_LEAD = ("{count} planètes se sont réunies dans une même maison, la {h} : {names}. Une maison est un domaine de "
                       "la vie, et quand elle compte autant de planètes, elle passe au premier plan : {text}")
STELLIUM_HOUSE_SCENE = "La plupart de vos événements et de vos décisions se jouent {scene}."
STELLIUM_HOUSE_BALANCE = ("Pour ne pas vivre de ce seul domaine, donnez consciemment du temps au domaine opposé, la maison {h} "
                          "({topic}) : elle équilibre le stellium et vous évite de vous épuiser.")
STEP_STELLIUM = "Stellium {loc}"
STEP_STELLIUM_HOUSE = "Stellium en maison {h}"
STEP_STELLIUM_HOUSE_TEXT = "portez cette force {apply}."
STEP_OPPOSITE_SIGN = "La qualité du signe opposé ({opp})"
STEP_OPPOSITE_SIGN_TEXT = "apprenez à {balance}."
STEP_OPPOSITE_HOUSE = "La maison opposée, la {h}"
STEP_OPPOSITE_HOUSE_TEXT = "chaque semaine, donnez aussi un peu de temps à ce domaine : {topic}."
STEP_STELLIUM_BOTH = "Stellium {loc} et qualité du signe opposé ({opp})"

STELLIUM_SIGN = {
    "Ari": ("Avec plusieurs planètes en Bélier, il vous est naturel de prendre feu en premier, d’agir vite et d’ouvrir des "
            "chemins neufs. Ce courage est votre ressource. Il est utile de voir ce qui vous porte jusqu’au bout quand la "
            "première étincelle retombe.",
            "Une allumette qui s’enflamme au premier frottement."),
    "Tau": ("Un stellium en Taureau donne une grande stabilité : vous construisez sans hâte, mais pour durer, et vous aimez ce "
            "qu’on peut toucher : le corps, la nature, le confort, la beauté. Vous appuyer sur votre rythme est votre force, "
            "et les changements se vivent mieux quand quelque chose de proche reste inchangé.",
            "Un chêne qui pousse lentement, mais survit aux tempêtes."),
    "Gem": ("Un stellium en Gémeaux fait de la curiosité et de l’esprit votre outil principal : il vous faut des idées neuves, "
            "des conversations et des rencontres, vous apprenez facilement et vous reliez des choses différentes. Gardez "
            "quelques sujets vers lesquels revenir toujours : la largeur devient alors profondeur.",
            "Un carrefour toujours plein de passage, de nouvelles et de rencontres."),
    "Can": ("Un stellium en Cancer met au centre les sentiments, la famille et la sécurité : vous ressentez profondément et vous "
            "prenez soin des vôtres. Ce soin est un cadeau, et il a besoin de vous revenir : permettez-vous aussi d’en "
            "recevoir.",
            "Un coquillage qui garde une perle."),
    "Leo": ("Un stellium en Lion apporte de la chaleur et du feu créatif : il vous faut vous montrer, créer et mettre du cœur "
            "dans ce que vous faites. Votre force est plus grande quand vous agissez par joie et non pour les "
            "applaudissements.",
            "Un soleil sur scène qui réchauffe toute la salle."),
    "Vir": ("Un stellium en Vierge vous donne la maîtrise du détail : vous remarquez ce qu’on peut améliorer et vous tenez à "
            "l’utilité et à la qualité. Tournez ce regard attentif vers ce qui est déjà réussi, et pas seulement vers ce qui "
            "cloche.",
            "Un atelier où chaque outil est à sa place."),
    "Lib": ("Un stellium en Balance met au centre les relations et l’harmonie : vous voyez les deux côtés et vous savez jeter "
            "des ponts. L’équilibre devient réel quand votre propre voix y trouve aussi sa place.",
            "Un pont qui relie deux rives."),
    "Sco": ("Un stellium en Scorpion donne de la profondeur et de l’intensité : vous vivez à fond, vous cherchez l’essence des "
            "choses et vous savez revenir à la vie. Cette puissance vous sert le mieux là où règne la confiance, et où vous "
            "n’avez pas à tout contrôler.",
            "Un puits profond à l’eau claire."),
    "Sag": ("Un stellium en Sagittaire vous appelle vers des horizons lointains : il vous faut de la liberté, du sens, des "
            "voyages et des découvertes, et vous savez inspirer les autres. Le sens se trouve dans le but lointain, et aussi "
            "dans le pas d’aujourd’hui.",
            "Une flèche lancée vers le ciel."),
    "Cap": ("Un stellium en Capricorne fait de vous quelqu’un qui bâtit : vous vous fixez des buts lointains et vous avancez "
            "vers eux avec patience. Rappelez-vous que vous valez plus que vos résultats, et que le repos fait aussi partie de "
            "l’ascension.",
            "Une montagne qu’on gravit pas à pas."),
    "Aqu": ("Un stellium en Verseau donne un esprit indépendant et inventif : l’avenir, les idées et les groupes d’esprits "
            "proches vous attirent. Votre différence est un don, et la chaleur avec vos proches vous évite de vous sentir à "
            "part.",
            "Un réseau d’étoiles : chacune brille seule, et ensemble elles dessinent une figure."),
    "Pis": ("Un stellium en Poissons remplit la personnalité d’imagination et de compassion : vous percevez le monde avec finesse "
            "et vous vous donnez facilement à l’art ou au service. Les limites qui protègent votre sensibilité empêchent ce "
            "don de vous épuiser.",
            "Un océan qui reflète le ciel."),
}
STELLIUM_HOUSE = {
    1: "l’essentiel de votre énergie va vers votre propre chemin et l’expression de soi ; il est bon de vous montrer, avec "
       "audace.",
    2: "l’essentiel de votre énergie va vers les ressources et la valeur que vous vous accordez ; la stabilité que vous créez "
       "devient votre sol ferme.",
    3: "l’essentiel de votre énergie va vers l’apprentissage, la conversation et l’entourage ; les échanges et le savoir vous "
       "nourrissent.",
    4: "l’essentiel de votre énergie va vers le foyer, la famille et les racines ; votre monde intérieur et vos proches sont "
       "votre premier appui.",
    5: "l’essentiel de votre énergie va vers la création, l’amour et la joie de vivre ; le jeu et l’inspiration ne sont pas un "
       "luxe pour vous, mais un besoin.",
    6: "l’essentiel de votre énergie va vers le travail, le service et le soin de la santé ; un bon rythme quotidien vous donne "
       "de l’ordre et du calme.",
    7: "l’essentiel de votre énergie va vers les relations et la vie à deux ; à travers les autres, vous apprenez beaucoup sur "
       "vous.",
    8: "l’essentiel de votre énergie va vers les changements profonds et l’intimité : la confiance, l’argent et les ressources "
       "partagées, la psychologie, tout ce qui se cache sous la surface ; les crises qui effraient les autres deviennent "
       "souvent vos moments de plus grande clarté.",
    9: "l’essentiel de votre énergie va vers la recherche de sens, les études et les voyages ; une vision large du monde vous "
       "donne de la force.",
    10: "l’essentiel de votre énergie va vers votre vocation et votre place dans le monde ; les réussites vous nourrissent quand "
        "elles s’accordent avec vos valeurs.",
    11: "l’essentiel de votre énergie va vers l’amitié, les groupes et les rêves d’avenir ; vous vous épanouissez parmi des "
        "esprits proches.",
    12: "l’essentiel de votre énergie va vers votre monde intérieur, le silence et la vie spirituelle ; la solitude n’est pas une "
        "fuite pour vous, c’est une façon de récupérer.",
}
STELLIUM_HOUSE_IMAGE = "Un foyer où se rassemble l’essentiel de vos forces."
PLANET_GIFT = {
    "sun": "volonté et désir de vous montrer", "moon": "sentiments et besoin de confort",
    "mercury": "pensées et mots", "venus": "goût et amour", "mars": "énergie et élan",
    "jupiter": "confiance et ampleur", "saturn": "endurance et sérieux",
    "uranus": "idées neuves et esprit de liberté", "neptune": "imagination et sensibilité",
    "pluto": "profondeur et force de changer",
}
STELLIUM_LIFE = {
    "Ari": "vous vous jetez en premier sur la nouveauté, vous vous enflammez vite et vous détestez attendre ; une routine "
           "ennuyeuse vous fatigue plus qu’un travail difficile",
    "Tau": "vous n’aimez pas qu’on vous presse, vous choisissez longuement, puis pour de bon ; le confort du corps agit "
           "directement sur votre humeur, et une réserve d’argent vous apaise",
    "Gem": "vous avez plusieurs affaires et conversations ouvertes à la fois, vous apprenez vite, le contact se fait tout seul, "
           "et sans information neuve l’ennui arrive aussitôt",
    "Can": "vous sentez l’humeur des gens dès le seuil, vous retenez les détails qui comptent pour ceux que vous aimez, et sans "
           "un foyer accueillant vous avez l’impression d’être sans abri",
    "Leo": "il vous importe que votre travail se voie et s’apprécie, vous vous réjouissez sincèrement des succès des autres et "
           "vous savez changer un jour ordinaire en fête",
    "Vir": "vous remarquez les erreurs et les inexactitudes avant tout le monde, vous aimez que tout tourne comme une horloge, "
           "et être utile vous fait du bien",
    "Lib": "il vous est difficile de décider en solitaire, vous ressentez l’injustice et la grossièreté presque dans le corps, et les "
           "disputes vous restent longtemps",
    "Sco": "vous faites entièrement confiance ou pas du tout, vous sentez les motifs cachés et vous ne supportez pas les "
           "relations superficielles",
    "Sag": "vous partez vite en voyage ou dans une nouvelle étude, il vous faut un grand but, et la routine vide de sens éteint "
           "votre feu",
    "Cap": "vous planifiez à l’avance, vous prenez des responsabilités même sans qu’on vous le demande, et vous vous reposez "
           "mieux une fois le travail fait",
    "Aqu": "vous avez votre propre avis sur presque tout, vous vous entendez avec des gens très différents, vous tenez à votre "
           "espace et vous ne supportez pas la pression",
    "Pis": "vous absorbez l’ambiance comme une éponge, l’empathie et la création vous viennent facilement, et le bruit et la hâte "
           "vous épuisent vite",
}
# « il vous apprend à {STELLIUM_BALANCE} » / « apprenez à … »
STELLIUM_BALANCE = {
    "Ari": "demander ce qu’en pensent les autres et à vous mettre d’accord avant de vous élancer",
    "Tau": "lâcher parfois ce qui est familier et à laisser le changement toucher ce qui semble immuable",
    "Gem": "choisir quelques sujets à approfondir et à vous demander à quoi vous sert cette information",
    "Can": "vous fixer des buts à vous, au-delà de la famille, et à poser des exigences autant qu’à prendre soin",
    "Leo": "vous voir comme une partie de l’équipe et à savourer une réussite commune autant que la vôtre",
    "Vir": "faire confiance au mouvement quand tout n’est pas sous contrôle et à laisser les choses imparfaites",
    "Lib": "dire d’abord « je veux » sans attendre que tout le monde soit d’accord",
    "Sco": "vous appuyer sur des plaisirs simples du corps et à laisser la vie être calme, sans drame",
    "Sag": "confronter les grandes idées aux faits et à écouter des avis différents du vôtre",
    "Cap": "vous reposer sans culpabilité et à montrer votre douceur à vos proches",
    "Aqu": "occuper le centre et à montrer vos sentiments avec chaleur, et pas seulement vos idées",
    "Pis": "donner à vos rêves une forme concrète : un horaire, une liste, un premier petit pas",
}
STELLIUM_STEP = {
    "Ari": "enflammez-vous en premier, mais décidez chaque fois à l’avance qui finira le travail quand l’étincelle sera "
           "retombée.",
    "Tau": "protégez votre rythme et bâtissez à long terme : un seul projet stable vous donnera plus que dix commencés.",
    "Gem": "choisissez deux ou trois sujets à approfondir, et pour le reste, permettez-vous la simple curiosité.",
    "Can": "organisez votre maison et votre entourage de façon qu’ils vous nourrissent, et ne fassent pas que prendre vos "
           "forces.",
    "Leo": "ayez une activité où votre création se voit, et n’attendez pas la permission de briller.",
    "Vir": "menez les choses jusqu’à « assez bien », pas jusqu’à la perfection, et fêtez ce qui est déjà fait.",
    "Lib": "avant de chercher un accord, mettez en mots ce que vous voulez, vous.",
    "Sco": "choisissez quelques personnes et activités à qui vous donner entièrement, et laissez partir honnêtement ce qui a "
           "fait son temps.",
    "Sag": "gardez un grand but et faites chaque jour un petit pas vers lui.",
    "Cap": "quand vous prévoyez les sommets, prévoyez aussi les haltes : le repos fait partie du chemin.",
    "Aqu": "trouvez un groupe ou un projet où l’on a besoin de vos idées peu communes.",
    "Pis": "gardez chaque jour un peu de temps pour le silence et la création, afin de distinguer vos sentiments de ceux des "
           "autres.",
}
# Signes où le conseil du stellium et celui du signe opposé se rejoignent : un seul conseil partagé.
STELLIUM_BOTH = {
    "Gem": "les deux indices mènent au même conseil : choisissez deux ou trois sujets à approfondir, permettez-vous pour le reste "
           "la simple curiosité, et demandez-vous chaque fois à quoi vous sert la nouvelle information.",
    "Vir": "les deux indices mènent au même conseil : menez les choses jusqu’à « assez bien », pas jusqu’à la perfection, faites "
           "confiance au mouvement quand tout n’est pas sous contrôle, et fêtez ce qui est déjà fait.",
    "Lib": "les deux indices mènent au même conseil : avant de chercher un accord, dites d’abord « je veux » : mettez en mots ce "
           "que vous voulez, sans attendre que tout le monde soit d’accord.",
    "Cap": "les deux indices mènent au même conseil : quand vous prévoyez les sommets, prévoyez aussi les haltes, reposez-vous "
           "sans culpabilité et montrez votre douceur à vos proches.",
}

# --- angles ------------------------------------------------------------------------------------------------------
# angle -> (où, forme courte pour les titres et les conseils, ce que cela signifie pour une planète proche)
ANGLE_TEXT = {
    "Ascendant": ("sur l’Ascendant", "sur l’Ascendant",
                  "Ces qualités se voient dans votre allure, vos manières et la première impression que vous laissez : on les "
                  "remarque tout de suite."),
    "Descendant": ("sur le Descendant", "sur le Descendant",
                   "Ces qualités vous arrivent souvent par les personnes qui partagent votre vie : ce que vous rencontrez chez "
                   "les autres parle aussi de vous."),
    "Medium_Coeli": ("au MC, le sommet du thème", "au MC",
                     "Ces qualités sont liées à votre vocation et à votre place dans le monde : elles veulent se montrer dans un "
                     "travail que les autres peuvent voir."),
    "Imum_Coeli": ("à l’IC, la base du thème", "à l’IC",
                   "Ces qualités vivent dans vos racines, votre famille et votre monde intérieur : c’est la profondeur d’où vous "
                   "tirez vos forces."),
}
ANGLE_LEAD = ("{name} ({core}) se trouve {where} ({near}{orb}° de ce point). Une planète proche d’un angle est celle qui s’entend "
              "le plus dans un thème, comme une voix sur le devant de la scène et non en coulisses.")
ANGLE_NEAR = {True: "à seulement ", False: "à "}
ANGLE_IMAGE = {
    "Ascendant": "Une vitrine : tout ce qu’elle contient se voit de la rue.",
    "Descendant": "Un miroir : vous vous voyez à travers les autres.",
    "Medium_Coeli": "Un projecteur sur la scène : ce qu’il éclaire, tout le monde le voit.",
    "Imum_Coeli": "Les racines d’un arbre : on ne les voit pas, mais elles portent toute la couronne.",
}
ANGLE_USE = {
    "Ascendant": "aux premières rencontres, en entretien et dans les lieux nouveaux, ne cachez pas cette qualité : elle joue en "
                 "votre faveur avant même que vous parliez.",
    "Descendant": "quand vous choisissez une personne pour un couple ou un projet, voyez laquelle de vos propres qualités vous "
                  "cherchez en elle, et développez-la aussi en vous.",
    "Medium_Coeli": "quand vous choisissez un travail ou un projet, demandez-vous si cette qualité y a sa place ; là où l’on en a "
                    "besoin, on vous remarque et l’on vous apprécie.",
    "Imum_Coeli": "organisez votre maison et votre quotidien pour que cette qualité ait où vivre : c’est ainsi que vous "
                  "récupérez le mieux.",
}
ANGLE_PLANET = {
    "Ascendant": {
        "sun": "Vous rayonnez de confiance et de vitalité, et l’on voit souvent en vous quelqu’un qui mène. Rappelez-vous que "
               "vous n’avez pas à montrer de la force en permanence.",
        "moon": "Vos sentiments se lisent sur votre visage ; vous dégagez de la douceur, de la chaleur et une sensibilité aux "
                "ambiances : veiller sur votre humeur fait donc partie du soin de vous.",
        "mercury": "Vous dégagez de la vivacité et de la curiosité ; la première impression est celle d’un esprit rapide, avec qui "
                   "l’on aime parler.",
        "venus": "Vous avez du charme au premier regard ; la beauté, le goût et l’amabilité sont votre carte de visite.",
        "mars": "Vous donnez l’impression d’une personne énergique, directe et décidée, qui ne craint pas le défi. Le calme, à "
                "côté de cette force, vous donne encore plus de poids que l’élan seul.",
        "jupiter": "Vous dégagez de l’ouverture, de la générosité et de l’optimisme ; près de vous, on respire mieux.",
        "saturn": "Vous dégagez du sérieux et de la réserve, plus d’années que vous n’en avez, et l’on se confie à vous comme à "
                  "quelqu’un de fiable. Avec le temps, la légèreté vient s’ajouter à ce sérieux.",
        "uranus": "Votre présence est peu commune et indépendante ; on sent que vous ne rentrez pas dans le moule, et c’est bien "
                  "ce qui attire.",
        "neptune": "Vous dégagez de la douceur, du rêve et un peu de mystère ; les autres voient en vous leurs propres rêves, il "
                   "importe donc que vous sachiez qui vous êtes, et pas seulement comment on vous imagine.",
        "pluto": "Vous faites une impression forte et magnétique ; il est difficile de ne pas vous remarquer, et difficile de vous "
                 "oublier.",
    },
    "Descendant": {
        "sun": "Les personnes brillantes et sûres d’elles vous attirent ; à travers les relations, vous découvrez votre propre "
               "force.",
        "moon": "Il vous faut des relations chaleureuses et proches sur le plan affectif ; le couple devient pour vous un foyer.",
        "mercury": "Il vous faut quelqu’un avec qui parler ; vos relations reposent sur la parole et les idées partagées.",
        "venus": "Les relations sont pour vous une source de joie et d’harmonie ; vous attirez des personnes aimables et belles.",
        "mars": "Les personnes fortes et entières vous attirent ; il y a de l’étincelle dans vos relations, et les disputes peuvent "
                "aider à mieux se comprendre.",
        "jupiter": "Les alliances élargissent votre monde ; vous avez de la chance avec ceux qui vous soutiennent et vous "
                   "apprennent quelque chose.",
        "saturn": "Vous prenez les relations au sérieux ; le couple peut venir plus tard, mais il devient un appui fiable.",
        "uranus": "Il vous faut de la liberté dans les relations ; les personnes peuvent être peu communes et les liens "
                  "inattendus.",
        "neptune": "Vous avez tendance à idéaliser la personne aimée ; les relations peuvent avoir une grande profondeur "
                   "spirituelle quand la clarté y règne.",
        "pluto": "Les relations vous changent en profondeur ; les fortes personnalités vous attirent, et le bonheur est plus grand "
                 "là où le pouvoir se partage à égalité.",
    },
    "Medium_Coeli": {
        "sun": "Être en vue vous est naturel ; votre vocation et votre carrière sont la scène principale où vous exprimer.",
        "moon": "Votre vocation est liée aux gens, au soin ou au public, et la société vous sent comme quelqu’un de proche.",
        "mercury": "Votre métier est lié aux mots, au savoir, à la communication ou au commerce.",
        "venus": "Votre vocation est liée à la beauté, à l’art, à la diplomatie ou au contact humain.",
        "mars": "Vous avez de l’ambition et de l’élan dans votre carrière ; il vous faut un travail où diriger et atteindre des "
                "buts.",
        "jupiter": "Vous avez de la chance dans votre carrière ; vous pouvez gagner en autorité, enseigner, diriger ou inspirer.",
        "saturn": "Vous bâtissez votre carrière lentement et solidement, et les années vous donnent une véritable autorité.",
        "uranus": "Votre carrière sort de l’ordinaire : il vous faut un métier où innover et changer les règles.",
        "neptune": "Une vocation créative, spirituelle ou d’aide vous attire ; le chemin vers elle peut être une longue recherche, "
                   "et c’est très bien ainsi.",
        "pluto": "Vous cherchez de l’influence et vous êtes capable de changements profonds dans votre domaine.",
    },
    "Imum_Coeli": {
        "sun": "Votre force se concentre dans le foyer et le monde intérieur ; la famille et les racines sont le cœur de votre "
               "vie.",
        "moon": "La maison et la famille sont sacrées pour vous ; des racines affectives profondes nourrissent toute votre vie.",
        "mercury": "Votre maison est pleine de livres, de conversations et de mouvement ; vous pensez beaucoup à la famille et au "
                   "passé.",
        "venus": "Vous créez un foyer beau et accueillant ; la famille est une source d’harmonie et de joie.",
        "mars": "Beaucoup d’énergie va vers la famille, l’installation du foyer et la protection des vôtres ; à la maison, les "
                "esprits peuvent s’échauffer, mais tout y est vivant.",
        "jupiter": "Votre maison est vaste et hospitalière ; la famille vous donne de la confiance et un appui.",
        "saturn": "Peut-être a-t-il fallu, dès l’enfance, grandir vite et prendre des responsabilités. Avec les années, ce sérieux "
                  "précoce peut devenir un appui intérieur, pour vous et pour les autres. De temps en temps, il vaut la peine de "
                  "vous donner la chaleur qui a peut-être manqué alors.",
        "uranus": "Votre vie à la maison est changeante et peu commune ; il vous faut de la liberté jusque chez vous.",
        "neptune": "Le foyer est un refuge calme pour vos rêves ; il peut y avoir des non-dits dans l’histoire de votre famille, et "
                   "vous pouvez les explorer avec curiosité.",
        "pluto": "L’histoire de votre famille est profonde et loin d’être simple ; vous transformez vos racines et vous y gagnez en "
                 "force.",
    },
}

# --- le maître du thème --------------------------------------------------------------------------------------------
RULER_TITLE = "Maître du thème : {name}"
RULER_LEAD = ("Tout thème a un gouvernail : la planète qui gouverne le signe de l’Ascendant. Votre Ascendant est {loc}, et c’est "
              "{name} qui tient la barre. {Name} se trouve {ploc}, dans votre maison {h} : {house_text}")
RULER_STYLE = "Autrement dit, la barre vous guide {style}."
RULER_OWN_OUTER = "La planète est dans le signe qu’elle gouverne : sa force se montre donc ici avec une clarté particulière."
RULER_TRAD = ("Le signe {sign} a aussi un maître plus ancien, le maître traditionnel : {trad}. Dans votre thème, cette planète est "
              "{loc}, en maison {h} ; une part de votre énergie va donc aussi vers {area}.")
RULER_IMAGE = "La barre de votre navire est tenue par {archetype} ({planet})."
RULER_STEP_RETURN = "Quand vous perdez le cap"
RULER_STEP_RETURN_TEXT = "revenez à l’essentiel : {text}."
STEP_IN_HOUSE = "{name} en maison {h}"
RULER_HOUSE = {
    1: "vous êtes votre premier projet, et il importe de vous développer, de prendre soin de votre corps et de votre chemin, et "
       "vous allez mieux quand vous choisissez la direction.",
    2: "la vie tourne autour des ressources et des valeurs, autour de ce que vous avez, de ce que vous savez faire et de ce que vous valez à vos "
       "propres yeux.",
    3: "la vie tourne autour du savoir, des mots et des échanges ; toute votre vie, vous apprenez et vous transmettez.",
    4: "la vie tourne autour du foyer, de la famille et de votre appui intérieur.",
    5: "la vie tourne autour de la création, de l’amour et de la joie.",
    6: "la vie tourne autour du travail, du métier et du fait d’être utile.",
    7: "la vie tourne autour de la relation à deux : vous vous ouvrez à travers les autres.",
    8: "la vie tourne autour des changements profonds, de l’intimité et des ressources partagées.",
    9: "la vie tourne autour de la recherche de sens, des études et des horizons lointains.",
    10: "la vie tourne autour de votre vocation, de votre carrière et de vos réussites.",
    11: "la vie tourne autour des amis, des groupes et de l’avenir.",
    12: "la vie tourne autour de votre monde intérieur, de la spiritualité et du service.",
}
# « revenez à l’essentiel : {RULER_RETURN}. »
RULER_RETURN = {
    1: "votre corps, vos propres désirs et ce que vous choisissez de commencer",
    2: "ce qu’on peut toucher ; mettez de l’ordre dans votre argent, faites quelque chose de vos mains, rappelez-vous ce que vous "
       "savez déjà faire",
    3: "la conversation et l’apprentissage ; parlez à un frère, une sœur ou une personne amie, écrivez ce que vous pensez, suivez "
       "un court cours",
    4: "la maison et la famille ; rangez votre espace, passez du temps avec vos proches, rappelez-vous vos racines",
    5: "la création et la joie ; faites quelque chose pour le seul plaisir de le faire, jouez, créez",
    6: "votre rythme quotidien ; remettez en ordre le sommeil, le mouvement et vos affaires, et prenez une tâche utile et précise",
    7: "les personnes à vos côtés ; parlez de la situation avec quelqu’un de confiance et cherchez une solution à deux",
    8: "la profondeur ; regardez honnêtement ce qu’il vaut la peine de laisser partir, et ouvrez-vous à un proche",
    9: "le sens ; lisez, voyagez, parlez avec un professeur ou un mentor",
    10: "votre but ; mettez en mots ce que vous voulez atteindre, et faites un pas visible dans votre travail",
    11: "les esprits proches ; retrouvez vos amis ou votre groupe, rappelez-vous l’avenir dont vous rêvez",
    12: "le silence ; passez du temps en solitaire, reposez-vous, notez vos rêves ou vos pensées avant de dormir",
}
DIGNITY_TEXT = {
    "обитель": "La planète est dans son propre signe : elle y est chez elle, et ses qualités s’expriment avec aisance et netteté.",
    "екзальтація": "La planète est en exaltation : ses meilleures qualités semblent ici éclairées.",
    "вигнання": "La planète est en exil, dans le signe opposé au sien : ses qualités s’expriment de façon peu habituelle, et cela "
                "peut devenir votre style.",
    "падіння": "La planète est en chute : ses qualités ne viennent pas toujours facilement ; la patience et la bienveillance envers "
               "vous-même aident, et la force arrive avec l’expérience.",
}

# --- la planète dominante ------------------------------------------------------------------------------------------
DOMINANT_TITLE = "Planète dominante : {name} ({archetype})"
DOMINANT_TITLE_ANGLE = "Planète dominante : {name} {short} ({archetype})"
DOMINANT_LEAD = ("Si l’on écoute votre thème comme un orchestre, la voix la plus forte est celle-ci : {name} ({core}). Cette planète "
                 "{why}. Elle est donc la dominante, l’instrument principal de votre thème : sa mélodie s’entend à travers "
                 "toutes les autres.")
DOMINANT_LEAD_PLAIN = ("Si l’on écoute votre thème comme un orchestre, la voix la plus forte est celle-ci : {name} ({core}). C’est "
                       "l’instrument principal de votre thème, et sa mélodie s’entend à travers toutes les autres.")
DOMINANT_WHY = {
    "ruler": "gouverne votre thème",
    "trad": "est le maître traditionnel de votre Ascendant",
    "angle": "se trouve {angle} ({orb}°)",
    "own": "est dans son propre signe",
    "exalted": "est en exaltation",
    "own_outer": "est dans le signe qu’elle gouverne",
    "sun_sign": "gouverne le signe de votre Soleil",
    "moon_sign": "gouverne le signe de votre Lune",
    "aspects": "a {n} aspect{s} serré{s}",
}
DOMINANT_WHY_ANGLE = {"Ascendant": "sur l’Ascendant", "Descendant": "sur le Descendant", "Medium_Coeli": "au MC",
                      "Imum_Coeli": "à l’IC"}
DOMINANT_LIFE_LINE = "Au quotidien, cela se remarque ainsi : {life}."
DOMINANT_ARENA = "{acts} Sa scène principale est la maison {h} ({topic})."
STEP_DOMINANT = "{name} en dominante"
DOMINANT_TEXT = {
    "sun": ("Quand le Soleil domine, la personnalité se construit autour de la volonté et de l’expression de soi : il importe "
            "d’être l’auteur de sa vie et d’avoir quelque chose bien à soi. Votre zone de croissance est de ne pas dépendre de la "
            "reconnaissance : votre lumière est à vous, même sans applaudissements.",
            "Le Soleil au centre de son système : tout le reste tourne autour de lui."),
    "moon": ("Une Lune dominante met au centre de la vie les sentiments, les proches et l’impression d’être chez soi : les décisions "
             "se prennent avec le cœur, et votre force est de sentir et de prendre soin. Votre zone de croissance est de protéger "
             "votre propre sensibilité avec autant d’attention que celle des autres.",
             "Une Lune qui reflète la lumière : vous reflétez finement ce qui vous entoure."),
    "mercury": ("Un Mercure dominant met au centre l’esprit et les mots : vous connaissez le monde par les questions, les "
                "conversations et l’information, et votre force grandit là où il faut expliquer, relier ou s’accorder. Votre zone "
                "de croissance est de reposer l’esprit, pour que les pensées ne tournent pas sans fin.",
                "Un messager entre les mondes : vous portez les idées des uns aux autres."),
    "venus": ("Une Vénus dominante fait de l’amour, de la beauté et de l’harmonie vos valeurs principales : vous voulez une vie "
              "agréable et des relations chaleureuses. Votre zone de croissance est de ne pas éviter les conflits à vos dépens, "
              "car l’honnêteté aussi sert l’harmonie.",
              "Une artiste qui embellit n’importe quel espace."),
    "mars": ("Un Mars dominant donne à la personnalité un esprit de lutte : il vous faut un but, du mouvement et un défi, et votre "
             "force se montre dans l’action. Votre zone de croissance est de choisir pour quoi il vaut la peine de se battre, et "
             "de se reposer entre deux batailles.",
             "Un guerrier que réveille le son de la trompette : vous êtes au mieux en mouvement."),
    "jupiter": ("Un Jupiter dominant donne à la personnalité de l’ampleur et de l’optimisme : il vous importe de grandir, "
                "d’apprendre et de voir un sens, et votre confiance dans le meilleur attire. Votre zone de croissance est la "
                "juste mesure, pour que l’ampleur ne devienne pas dispersion.",
                "Un sage en voyage, pour qui l’horizon est toujours un peu plus loin."),
    "saturn": ("Un Saturne dominant met au centre la responsabilité, la patience et la structure : vous bâtissez votre vie pour "
               "durer, brique après brique, et avec les années on s’appuie sur vous. Votre zone de croissance est la douceur "
               "envers vous-même : vous avez le droit de vous tromper et de vous reposer.",
               "Un architecte qui élève une maison solide : lentement, mais pour longtemps."),
    "uranus": ("Un Uranus dominant donne à la personnalité de l’indépendance et de l’originalité : il vous faut de la liberté, de la "
               "nouveauté et le droit de faire à votre manière. Votre zone de croissance est de changer sans détruire ce qui vous "
               "est cher.",
               "Un éclair qui illumine le ciel, soudain et puissant."),
    "neptune": ("Un Neptune dominant remplit la personnalité d’imagination, de compassion et de sens du subtil : vous percevez plus "
                "que vous ne pouvez expliquer. Votre zone de croissance, ce sont des limites claires qui donnent une forme à "
                "l’inspiration.",
                "La brume sur la mer : tout est doux, mystérieux et profond à la fois."),
    "pluto": ("Un Pluton dominant donne à la personnalité de la profondeur, du pouvoir et la capacité de se renouveler : la surface "
              "ne vous suffit pas, vous traversez des crises et vous en sortez avec de vrais changements. Votre zone de "
              "croissance est de faire confiance à la vie et de lâcher le besoin de tout contrôler.",
              "Un phénix qui renaît de ses cendres."),
}
DOMINANT_LIFE = {
    "sun": "vous allez mieux là où vous décidez et où votre apport se voit, et votre énergie retombe vite quand il faut suivre des "
           "règles qui n’ont pas de sens pour vous",
    "moon": "votre humeur agit nettement sur votre énergie, vous vous rappelez comment on vous a traité, et vous sentez fortement "
            "l’ambiance à la maison ou au travail",
    "mercury": "vous lisez, écrivez ou discutez toujours quelque chose, vous expliquez facilement ce qui est compliqué, et sans "
               "information neuve l’ennui vient vite",
    "venus": "l’aspect du lieu où vous vous trouvez compte pour vous, vous savez adoucir les conflits, et la grossièreté vous ôte "
             "longtemps votre équilibre",
    "mars": "vous décidez vite, vous entrez en compétition même là où personne d’autre ne le fait, et sans mouvement l’irritation "
            "monte",
    "jupiter": "les nouveaux projets vous enthousiasment facilement, vous aimez apprendre et voyager, et l’on vient chercher près de "
               "vous un conseil ou de l’espoir",
    "saturn": "vous prenez des responsabilités avant tout le monde, vous n’aimez pas compter sur le hasard, et vous exigez de "
              "vous-même plus que de quiconque",
    "uranus": "les cadres rigides vous serrent, vous essayez la nouveauté parmi les premiers, et votre vie connaît plus de virages "
              "inattendus que celle des autres",
    "neptune": "vous sentez l’humeur des gens et des lieux, vous plongez facilement dans la musique, l’art ou le rêve, et il vous "
               "est difficile de dire « non » à quelqu’un qui va mal",
    "pluto": "les bavardages ne vous intéressent pas, vous sentez les motifs cachés et vous traversez des crises qui vous changent "
             "vraiment",
}
DOMINANT_PRACTICE = {
    "sun": "ayez au moins un domaine où c’est vous qui décidez (un projet, une passion, une activité), et faites-y chaque semaine "
           "quelque chose que vous pouvez montrer",
    "moon": "veillez sur vos besoins de base (sommeil, repas, chaleur) avec la même attention que sur votre travail, et gardez un "
            "lieu où vous pouvez simplement être vous",
    "mercury": "notez vos pensées pour qu’elles cessent de tourner, et prenez des pauses sans écran ni conversation",
    "venus": "faites chaque jour une chose pour le seul plaisir, et dites honnêtement ce que vous voulez, même si cela trouble la "
             "paix générale",
    "mars": "prévoyez une activité physique régulière, et choisissez pour chaque saison une seule bataille qui mérite vos forces",
    "jupiter": "confrontez les grands projets à votre agenda et à votre budget, et portez votre générosité là où l’on en a vraiment "
               "besoin",
    "saturn": "planifiez le repos comme une tâche obligatoire, et notez chaque semaine ce qui est déjà fait, pas seulement ce qui "
              "reste",
    "uranus": "gardez pour vous une zone de pleine liberté, et introduisez les changements peu à peu, pour ne pas casser ce qui "
              "compte",
    "neptune": "donnez à votre imagination une forme régulière (la création, une pratique, le service) et vérifiez les faits avant "
               "les décisions importantes",
    "pluto": "trouvez un espace sûr pour la profondeur (une thérapie, un journal, une amitié honnête) et voyez où vous pourriez "
             "relâcher le contrôle",
}

# --- formes du thème (Marc Edmund Jones) --------------------------------------------------------------------------
CHART_SHAPES = {
    "bundle": ("Forme du thème : Faisceau", "La forme en Faisceau",
               "Les dix planètes se réunissent dans un tiers du cercle. Marc Edmund Jones, qui a décrit les formes des thèmes, y "
               "voyait de la concentration : vos forces se portent sur quelques sujets, et vous pouvez y atteindre une vraie "
               "profondeur. Il vaut la peine de jeter parfois un œil aux domaines vides : des ressources inattendues peuvent vous "
               "y attendre.",
               "Un rayon de lumière rassemblé par une lentille."),
    "bowl": ("Forme du thème : Bol", "La forme en Bol",
             "Toutes les planètes sont dans une moitié du cercle, et l’autre est vide. Un tel thème parle d’autonomie et de "
             "plénitude intérieure : vous portez en vous un bol d’expérience. La moitié vide n’est pas un manque, c’est l’espace "
             "où votre expérience peut se verser quand vous la partagez.",
             "Un bol qui se remplit, puis s’offre aux autres."),
    "bucket": ("Forme du thème : Seau", "La forme en Seau",
               "Neuf planètes se réunissent dans une moitié du cercle, et la dixième reste à part, comme l’anse d’un seau : "
               "{planet}. C’est par cette planète que votre énergie sort dans le monde : ses thèmes ({core}) deviennent le levier "
               "qui soulève tout le reste. Elle mérite votre attention : c’est votre canal particulier.",
               "Un seau avec son anse : tout le poids se soulève d’un seul point."),
    "locomotive": ("Forme du thème : Locomotive", "La forme en Locomotive",
                   "Les planètes occupent deux tiers du cercle, et un tiers reste vide. Un tel thème donne de l’élan et de la "
                   "ténacité : vous semblez avancer toujours vers un but. Le tiers vide rappelle que la force aussi a besoin de "
                   "repos.",
                   "Un train qui tire ses wagons avec assurance."),
    "seesaw": ("Forme du thème : Balançoire", "La forme en Balançoire",
               "Les planètes forment deux groupes qui se font face. La vie se joue souvent entre deux pôles, et vous voyez bien les "
               "deux côtés. Votre force n’est pas de choisir l’un des deux, mais de trouver le mouvement entre eux et de les "
               "relier.",
               "Une balançoire qui bouge justement parce qu’elle a deux bouts."),
    "splash": ("Forme du thème : Éclaboussure", "La forme en Éclaboussure",
               "Les planètes sont réparties sur tout le cercle, sans grands vides. Presque tout vous intéresse, et vous pouvez vous "
               "déployer dans beaucoup de domaines. Quelques directions principales aident à rassembler vos forces au lieu de les "
               "disperser.",
               "Un ciel étoilé où la lumière est partout."),
}
SHAPE_BUCKET_TITLE = "{title}, avec {planet} pour anse"
SHAPE_LEAD = ("La planète qui mène est {planet} ({core}) : elle se trouve au bord avant du groupe et entraîne les autres ; les "
              "nouvelles étapes de votre vie commencent donc souvent par ses thèmes.")
SHAPE_EMPTY = ("La partie vide du cercle tombe sur {houses} : {topics}. Ces domaines ne disparaissent pas de votre vie ; vous y "
               "venez simplement exprès et non par habitude, et des découvertes inattendues vous y attendent souvent.")
SHAPE_STEP = {
    "bundle": "tous les deux ou trois mois, offrez-vous quelque chose d’un domaine « vide » : des ressources peuvent vous y attendre.",
    "bowl": "voyez vers quoi pointe la moitié vide du cercle, et cherchez-y consciemment des personnes et des activités qui vous "
            "complètent.",
    "bucket": "donnez à la planète de l’anse une tâche où elle peut mener : toute votre énergie passe par elle.",
    "locomotive": "faites chaque jour un pas vers votre but principal : votre force est dans un mouvement qui ne s’arrête pas.",
    "seesaw": "ne choisissez pas un côté pour toujours : cherchez comment faire travailler ensemble les deux groupes de planètes.",
    "splash": "choisissez chaque année quelques sujets principaux, pour que la largeur de vos intérêts ne disperse pas vos forces.",
}

# --- figures d’aspects ---------------------------------------------------------------------------------------------
# « d’un côté, le besoin {NEED} » — la préposition fait partie du texte
NEED = {
    "Sun": "de vous montrer et qu’on vous remarque",
    "Moon": "de sentir la sécurité et un soutien affectif",
    "Mercury": "de comprendre, d’expliquer et d’avoir votre propre avis",
    "Venus": "d’aimer, de recevoir de l’amour et de vivre en harmonie",
    "Mars": "d’agir, de gagner et de défendre ce qui est à vous",
    "Jupiter": "de grandir, d’avoir de l’espace et de croire à un sens",
    "Saturn": "d’être fiable, de garder l’ordre et de tenir vos engagements",
    "Uranus": "d’avoir de la liberté et de vivre à votre manière",
    "Neptune": "de rêver, de compatir et de sentir un lien avec plus grand que vous",
    "Pluto": "d’avoir prise sur votre propre vie et d’aller au fond des choses",
    "Ascendant": "d’être vous-même dans votre façon de vous présenter",
    "Medium_Coeli": "de recevoir de la reconnaissance et d’avoir votre place dans le monde",
}
STRESS = {
    "Sun": "vous prouvez votre valeur au-delà de vos forces, ou bien vous vous cachez pour ne pas risquer un jugement",
    "Moon": "l’humeur change d’un coup, l’inquiétude monte, et l’envie vient de vous cacher chez vous ou de « manger » vos soucis",
    "Mercury": "les pensées tournent en rond et les disputes s’allument vite, ou au contraire vous craignez de dire ce que vous "
               "pensez",
    "Venus": "vous cédez pour avoir la paix, la jalousie monte, ou vous essayez de « mériter » l’amour par des cadeaux et des "
             "services",
    "Mars": "viennent l’irritation, les mots durs et les décisions hâtives, ou bien la colère reste serrée au-dedans",
    "Jupiter": "vous prenez trop de projets et de promesses à la fois, vous surestimez vos forces et vous vivez en « tout ou rien »",
    "Saturn": "viennent la peur de l’erreur, une autocritique sévère et l’habitude de tout porter sans demander d’aide",
    "Uranus": "viennent les ruptures brusques et la révolte contre les règles, et vous vous sentez à l’étroit même là où il n’y a "
              "pas de limites",
    "Neptune": "viennent la confusion et la déception, et la tentation de fuir dans le rêve, les séries ou le sauvetage des autres",
    "Pluto": "vous voulez tout contrôler, les réactions passent au « tout ou rien », des luttes de pouvoir apparaissent et les "
             "crises obligent à changer",
    "Ascendant": "vous surveillez trop votre image, ou vous vous cachez derrière un masque qui ne laisse pas voir ce que vous "
                 "ressentez",
    "Medium_Coeli": "le travail prend tout, et vous craignez l’échec public ou commencez à dépendre de l’avis des autres",
}
# « alors apparaît {MATURE}. »
MATURE = {
    "Sun": "une assurance qui n’a rien à prouver",
    "Moon": "la capacité de vous donner de la sécurité",
    "Mercury": "une parole claire et convaincante, et l’art de se mettre d’accord",
    "Venus": "une proximité où vos désirs ont aussi leur place",
    "Mars": "un courage tourné vers un but et non contre les gens",
    "Jupiter": "une générosité et une confiance soutenues par des pas réels",
    "Saturn": "une fiabilité tranquille et la capacité de mener les choses à leur terme",
    "Uranus": "une liberté qui ne détruit rien",
    "Neptune": "une créativité, une compassion et une intuition aux limites claires",
    "Pluto": "une force profonde : la capacité de lâcher, de vous renouveler et d’accompagner les autres dans leurs crises",
    "Ascendant": "l’aisance avec laquelle vous entrez dans n’importe quelle situation",
    "Medium_Coeli": "une vocation vraiment à vous, et non celle d’un autre",
}
STEP = {
    "Sun": "chaque semaine, faites une chose rien que pour vous et montrez le résultat à une personne au moins",
    "Moon": "créez un rituel simple qui vous apaise (une marche, une douche tiède, quelques lignes dans un journal), et les jours "
            "tendus, demandez-vous : « Qu’est-ce qui me manque en ce moment ? »",
    "Mercury": "avant une conversation importante, écrivez votre point de vue en trois phrases, et à la fin convenez d’une prochaine "
               "étape précise",
    "Venus": "avant d’accepter, demandez-vous ce que vous voulez, et pas seulement ce qui préservera la paix",
    "Mars": "donnez à votre énergie une issue physique (sport, marche rapide, un grand coup au travail) avant qu’elle n’éclate sur "
            "les autres",
    "Jupiter": "choisissez un grand but par an, et passez chaque projet à l’épreuve de la question : « combien de temps et de forces "
               "cela me prendra-t-il vraiment ? »",
    "Saturn": "découpez les grandes tâches en petites étapes, fêtez ce qui est fait et confiez consciemment une part des "
              "responsabilités à d’autres",
    "Uranus": "gardez dans votre agenda un espace rien qu’à vous, et changez les choses peu à peu plutôt que d’un coup",
    "Neptune": "vérifiez les faits avant de décider, et donnez une forme à vos rêves : la création, le bénévolat, une pratique "
               "spirituelle",
    "Pluto": "repérez les moments où vous voulez tout contrôler, et lâchez-en au moins une part ; une thérapie ou une conversation "
             "honnête avec un proche aide à traverser la crise au lieu de la combattre",
    "Ascendant": "permettez-vous de vous montrer sans perfection : dans votre allure, vos manières, vos premiers pas dans quelque "
                 "chose de nouveau",
    "Medium_Coeli": "séparez votre valeur de votre poste et des notes des autres, et fixez-vous des buts qui vous vont à vous, pas aux "
                    "attentes d’autrui",
}
CROSS_STYLE = {
    "кардинальний": "La figure est cardinale : la tension s’allume avec les crises et demande d’agir aussitôt. Vous réagissez vite et "
                    "vous prenez la situation en main, avec le risque de vous précipiter et de tout porter à la fois.",
    "фіксований": "La figure est fixe : la tension s’accumule lentement et dure longtemps. Vous avez de l’endurance et vous ne "
                  "renoncez pas, avec le risque de vous accrocher à ce qui ne marche plus et de ne changer que sous une forte "
                  "pression.",
    "мутабельний": "La figure est mutable : la tension se disperse en mille petites tâches et soucis. Vous avez de la souplesse et de "
                   "l’ingéniosité, avec le risque de courir d’une option à l’autre ; une priorité claire vous aide.",
}
# « quand la pression monte, ce qui vous aide, c’est {RELEASE_HOUSE}. »
RELEASE_HOUSE = {
    1: "de prendre les choses en main et de choisir par où commencer, sans attendre la permission",
    2: "de vous appuyer sur vos propres ressources (argent, compétences, corps) et de faire quelque chose de concret de vos mains",
    3: "de parler et d’écrire ce qui se passe, de demander l’avis de vos proches, et d’apprendre quelque chose de nouveau",
    4: "de revenir à la maison, à votre famille et à vos racines, et d’aménager un lieu où récupérer",
    5: "de créer, de jouer et de faire quelque chose pour la joie et non pour le résultat",
    6: "de remettre en ordre votre rythme : le sommeil, le mouvement, vos affaires et de petites actions utiles",
    7: "d’aller vers une personne proche : parler de ce qui se passe, demander du soutien et chercher une solution à deux plutôt "
       "que dans la solitude",
    8: "de regarder honnêtement ce qu’il vaut la peine de laisser partir, et de vous confier à quelqu’un de sûr",
    9: "de chercher un sens plus large : étudier, voyager, consulter ceux qui vous guident",
    10: "de vous fixer un but clair et de faire des pas visibles dans le travail dont vous répondez",
    11: "de vous appuyer sur vos amis et sur des esprits proches, et de vous rappeler pour quel avenir vous faites tout cela",
    12: "de vous retirer, de vous reposer et de vous offrir du silence pour vous entendre",
}
# « apprenez à {RELEASE_SIGN}. »
RELEASE_SIGN = {
    "Ari": "agir tout de suite et sans détour, sans remettre à plus tard",
    "Tau": "prendre votre temps et à vous appuyer sur le corps (sommeil, repas, marche) et sur ce qui a fait ses preuves",
    "Gem": "parler, questionner, réunir des avis différents et garder plusieurs options ouvertes",
    "Can": "prendre soin des sentiments, les vôtres et ceux des autres, et à créer un climat de sécurité",
    "Leo": "agir avec sincérité et élan, sans vous cacher ni cacher ce que vous voulez",
    "Vir": "découper la situation en étapes concrètes et à faire la première qui soit utile",
    "Lib": "chercher un équilibre juste, écouter l’autre côté et trouver un accord",
    "Sco": "parler honnêtement des choses profondes, même si elles dérangent, et à refuser les demi-vérités",
    "Sag": "regarder l’ensemble, chercher du sens et accueillir l’expérience nouvelle",
    "Cap": "prendre vos responsabilités, planifier et construire peu à peu",
    "Aqu": "regarder la situation de l’extérieur, laisser de la liberté, à vous et aux autres, et essayer ce qui sort de l’ordinaire",
    "Pis": "faire confiance à votre intuition, laisser de la place à la compassion et au silence, et ne pas exiger une clarté immédiate",
}

TSQUARE_TITLE = "Carré en T : {a} et {b} en opposition, {c} au sommet"
TSQUARE_LEAD = ("Votre thème contient une figure qui ressemble à un arc bandé : trois points liés par la tension. Les deux bouts de "
                "l’arc, {a} et {b}, se font face, et la flèche est tenue par {c} : toute la tension se rassemble à ce sommet.")
TSQUARE_NEEDS = ("La tension principale se joue entre deux besoins : d’un côté, celui {need_a} ; de l’autre, celui {need_b}. Elle "
                 "cherche une issue par {c} : le besoin {need_c}.")
TSQUARE_OUT = "Cette tension se manifeste{where}."
TSQUARE_OUT_WHERE = " à travers {area}"
TSQUARE_APEX = "Sous pression, cela se voit ainsi : {stress}."
TSQUARE_MATURE = "Quand vous travaillez cette tension consciemment, apparaît {mature}."
TSQUARE_RELEASE = ("L’arc a aussi un point vide : en face du sommet, dans votre maison {h} ({topic}), {loc}. Il n’y a pas de planètes "
                   "à cet endroit de la figure, et c’est bien pour cela que ce domaine devient votre clé d’équilibre : il vous aide "
                   "à vivre plus calmement la tension que vous portez.")
STEP_RELEASE_HOUSE = "La maison {h}, votre appui"
STEP_RELEASE_HOUSE_TEXT = "quand la pression monte, ce qui vous aide, c’est {text}."
STEP_RELEASE_SIGN = "Le signe {sign}"
STEP_RELEASE_SIGN_TEXT = "apprenez à {text}."
STEP_APEX = "{c} au sommet"
STEP_SWING = "{a} et {b}"
SWING_STEP = ("organisez votre semaine pour donner du temps aux deux domaines : la balançoire n’aura plus besoin d’osciller si "
              "fort.")
SWING = ("{a} et {b} se font face, et la vie ressemble à une balançoire : quand votre énergie va vers {area_a}, quelque chose vous "
         "ramène vers {area_b}, et inversement.")
SWING_PLAIN = ("{a} et {b} se font face : deux besoins tirent dans des directions différentes, et l’équilibre entre eux est rarement "
               "stable.")
SWING_SHORT = ("La vie ressemble donc à une balançoire : quand votre énergie va vers {area_a}, quelque chose vous ramène vers "
               "{area_b}, et inversement.")
SWING_SHORT_PLAIN = "Deux besoins tirent dans des directions différentes, et l’équilibre entre eux est rarement stable."

CROSS_TITLE = "Grande croix : {names}"
CROSS_LEAD = ("Quatre points de votre thème ({names}) forment une grande croix : deux paires de besoins qui tirent en sens opposés, "
              "comme quatre vents venus des quatre points cardinaux.")
CROSS_PAIR = "{nth} paire : d’un côté, le besoin {need_a} ; de l’autre, celui {need_b}. {swing}"
CROSS_PAIR_NTH = ("La première", "La seconde")
CROSS_STRESS = ("Sous pression, vous essayez de tout tenir à la fois, vous « éteignez les incendies » l’un après l’autre et vous vous "
                "épuisez. Une croix travaillée donne une endurance rare : vous pouvez porter plusieurs domaines de la vie sans "
                "rompre.")
CROSS_STEP_LABEL = "Grande croix"
CROSS_STEP = ("pour chaque période (un mois, une saison), faites d’un côté de la croix le principal et laissez les autres en « mode "
              "entretien », au lieu de tirer les quatre à la fois.")

TRINE_TITLE = "Grand trigone : {names}"
TRINE_LEAD = ("Trois points de votre thème, {links}, sont reliés par des trigones en un cercle fermé, comme trois rivières qui se "
              "jettent l’une dans l’autre. Votre talent naturel touche {theme} : ce qui coûte beaucoup d’efforts aux autres semble "
              "vous venir tout seul.")
TRINE_MIXED = "l’art de relier des domaines différents de la vie"
TRINE_AREAS = "Vous reliez donc facilement plusieurs domaines : {areas}. "
TRINE_TRAP = ("Le piège d’un grand trigone est l’inertie : ce qui vient facilement se sous-estime facilement, et un talent peut rester "
              "des années « un trait agréable, rien de plus ».")
TRINE_STEP_LABEL = "Grand trigone"
ELEMENT_TRINE = {
    "вогонь": "l’inspiration, la confiance et le feu créatif",
    "земля": "le sens pratique, l’argent et le monde matériel",
    "повітря": "la pensée, l’apprentissage et la communication",
    "вода": "les sentiments, l’intuition et la compassion",
}
TRINE_STEP = {
    "вогонь": "prenez un projet où votre enthousiasme doit donner un résultat à une date fixe : une prise de parole, un lancement, une "
              "compétition",
    "земля": "faites d’une compétence un produit ou un service pour lequel on paie, et tenez un suivi simple des résultats",
    "повітря": "donnez à vos idées une forme achevée : un cours, un article, une conférence ou des rencontres régulières",
    "вода": "donnez à votre sensibilité une forme et des limites : la création, ou l’aide aux autres à des heures fixes et non à toute "
            "heure",
    "mixed": "choisissez un projet où vos trois points forts travaillent ensemble, et menez-le jusqu’à un résultat visible",
}

KITE_TITLE = "Cerf-volant : {names} et {tails}"
KITE_TITLE_MANY = "Cerf-volant : {names} ; les fils sont {tails}"
KITE_LEAD = ("Le grand trigone de votre thème a aussi un fil : un quatrième point, {d}, fait face à l’un des sommets et forme un "
             "sextile avec les deux autres. Il donne une direction à l’aisance du trigone, comme une main qui tient un "
             "cerf-volant.")
KITE_NEED = "Vos talents se déploient le mieux à travers le besoin {need}."
KITE_LEAD_MANY = ("Le grand trigone de votre thème a aussi {n} fils : {ds}. Chacun de ces points fait face à l’un des sommets et forme "
                  "un sextile avec les deux autres. Ils donnent une direction à l’aisance du trigone, comme un cerf-volant tenu par "
                  "plusieurs fils.")
KITE_NEED_MANY = "Vos talents se déploient le mieux à travers plusieurs besoins : {needs}."
KITE_WHERE = " Ils donnent le meilleur quand cela touche {areas}."
KITE_STEP_LABEL = "Cerf-volant"
KITE_STEP = ("choisissez un but lié à ce point, et faites chaque semaine un pas vers lui, en vous appuyant justement sur ce qui vous "
             "vient facilement.")
KITE_STEP_MANY = ("choisissez un but lié à ces points, et faites chaque semaine un pas vers lui, en vous appuyant justement sur ce qui "
                  "vous vient facilement.")

YOD_TITLE = "Yod (« le Doigt de Dieu ») : {a}, {b} → {c}"
YOD_LEAD = ("Votre thème contient une figure rare, le yod ou « Doigt de Dieu » : deux points en désignent un troisième, {c}, comme "
            "l’aiguille d’une boussole. C’est là que vit votre tâche particulière : le besoin {need}.")
YOD_INTRO = ("{a} et {b} sont reliés par un sextile, et le troisième point, {c}, forme un quinconce (150°) avec les deux. Le quinconce "
             "unit des choses qui se comprennent mal : il n’y a donc ni aisance ni conflit ouvert, seulement l’impression qu’il reste "
             "toujours quelque chose à ajuster.")
YOD_WHERE = " Vous le sentez surtout quand cela touche {area}."
YOD_STRESS = ("Sous pression, cela se voit ainsi : {stress}. Quand vous acceptez cet inconfort comme votre chemin, apparaît {mature}.")
STEP_YOD = "{c} au sommet du yod"

PATTERN_IMAGE = {
    "tsquare": "Un arc bandé avant le tir : une tension qui donne la force d’avancer.",
    "gtrine": "Un cercle fermé où l’énergie coule sans obstacle.",
    "cross": "Quatre vents qui apprennent à tenir debout.",
    "tight": "Un diapason qui donne le ton à toute la mélodie.",
    "kite": "Un cerf-volant : la légèreté reçoit un fil et une direction.",
    "yod": "L’aiguille d’une boussole : un signe discret mais insistant du cap.",
    "reception": "Deux hôtes, chacun invité chez l’autre.",
}

# --- réception mutuelle ------------------------------------------------------------------------------------------------
RECEPTION_TITLE = "Réception mutuelle : {a} et {b}"
RECEPTION_LEAD = ("{a} et {b} semblent avoir échangé leurs maisons dans votre thème : {a} séjourne {la}, le signe que gouverne {b}, et "
                  "{b} se trouve {lb}, le signe que gouverne {a}. En astrologie, cela s’appelle une réception mutuelle : les planètes "
                  "s’aident volontiers, comme de bons voisins. Dans votre vie, les thèmes « {ta} » et « {tb} » sont donc "
                  "entrelacés, et quand l’un se bloque, l’autre vient à son secours.")
RECEPTION_WHERE = ("{a} est en maison {ha} ({ta}), et {b} en maison {hb} ({tb}). Quand vous restez en panne dans l’un de ces domaines, "
                   "l’issue vient donc souvent par l’autre.")
RECEPTION_SAME = "Les deux planètes sont en maison {h} ({t}) : dans ce domaine, vous avez donc deux alliés à la fois."
STEP_RECEPTION = "En cas de blocage en maison {h}"
RECEPTION_STEP = "passez par {area}."
STEP_RECEPTION_SAME = "Les deux en maison {h}"
RECEPTION_SAME_STEP = ("quand quelque chose ne marche pas dans ce domaine, appuyez-vous sur l’autre thème : là où « {ta} » manque, « {tb} » "
                       "aide, et inversement.")

# --- l’aspect le plus exact --------------------------------------------------------------------------------------------
TIGHT_TITLE = "L’aspect le plus exact : {a} — {aspect} — {b} (orbe {orb}°)"
TIGHT_LEAD = ("Plus l’orbe est petit, plus un aspect sonne juste : un aspect presque exact, comme un diapason, donne le ton à toute "
              "votre vie.")
ASPECTS_STEP = "Les aspects les plus exacts"          # le titre de l’étape
ASPECTS_QUOTED = f"« {ASPECTS_STEP} »"
TIGHT_MORE = f"Vous trouverez la suite sur cet aspect à l’étape {ASPECTS_QUOTED}."
ASPECT_NAME = {"conjunction": "conjonction", "sextile": "sextile", "square": "carré", "trine": "trigone",
               "opposition": "opposition"}
# « Vénus en Verseau {ACT} {SIGN_STYLE} »
ACT = {"Sun": "s’exprime", "Moon": "ressent", "Mercury": "pense et parle", "Venus": "aime", "Mars": "agit",
       "Jupiter": "cherche du sens", "Saturn": "construit", "Ascendant": "va à la rencontre du monde",
       "Medium_Coeli": "vous mène vers vos buts", "Chiron": "guérit d’anciennes blessures",
       "Mean_Lilith": "révèle sa force cachée", "Mean_North_Lunar_Node": "vous appelle à grandir"}
SAME_SIGN = "Les deux points sont {loc} et agissent donc {style}."

# --- éléments (un seul point) ------------------------------------------------------------------------------------------
ELEMENTS_TITLE = "Éléments : {parts}"
ELEMENT_T_DOMINANT = "majorité de {e}"
ELEMENT_T_NONE = "sans {e}"
ELEMENT_T_ONE = "{e} par une seule planète, {planet}"
ELEMENT_T_SINGLES = "{es} avec une seule planète chacun"
ELEMENT_T_MODERATE = "{es} avec mesure"
ELEMENT_LEAD = "{N} de vos dix planètes sont dans des signes de {e} ({names}). {meaning}"
ELEMENT_SINGLE = ("{E} parle dans votre thème d’une seule voix, {planet} {loc}{house} : cette unique planète porte toutes les qualités "
                  "de l’élément ({trine}), et c’est par elle que vous touchez le plus facilement ce qui est rare dans votre "
                  "thème.{scene}")
ELEMENT_SINGLE_HOUSE = ", en maison {h}"
ELEMENT_SINGLE_SCENE = " Cet élément s’éveille le plus facilement {scene}."
ELEMENT_NONE = ("{text} Ce qui manque dès la naissance devient souvent ce que l’on cherche et apprécie consciemment chez les autres et "
                "dans ses activités.")
ELEMENT_MODERATE_LEAD = "{E} a une place mesurée dans votre thème, avec {n} planète{s} : {names}."
ELEMENT_MODERATE = {
    "вогонь": "Il y a assez de feu et de confiance pour commencer et s’enthousiasmer, sans trop de hâte.",
    "земля": "Il y a assez de sens pratique et d’appui concret pour mener les choses à un résultat, sans tomber dans la routine.",
    "повітря": "Il y a assez de curiosité et d’aisance dans l’échange pour s’accorder et voir une situation de l’extérieur.",
    "вода": "Il y a assez de sentiment et de compassion pour comprendre les autres sans se dissoudre dans leurs humeurs.",
}
ELEMENT_MODERATE_TAIL = ("Cet élément ne demande pas d’attention particulière : il fonctionne régulièrement, comme un fond fiable pour "
                         "le reste.")
ELEMENT_DOMINANT = {
    "вогонь": ("Vous vivez d’enthousiasme, d’action et de confiance : vous prenez feu vite, vous inspirez les autres et le risque ne "
               "vous effraie pas. Remarquez quand il vaut la peine de ralentir et d’écouter les sentiments, les vôtres et ceux des "
               "autres.",
               "Un feu de camp qui réchauffe et appelle à l’action."),
    "земля": ("Vous regardez les choses avec bon sens et vous vous fiez à ce qu’on peut voir et toucher : vous tenez aux résultats, à "
              "la stabilité et aux pas concrets. Gardez aussi une place pour l’intuition et les surprises.",
              "Une terre fertile où tout pousse."),
    "повітря": ("Vous vivez de pensées, d’idées et de conversations : vous voyez facilement une situation de l’extérieur, vous "
                "expliquez et vous trouvez des accords. Revenez parfois des pensées vers le corps et les sentiments : il y a là "
                "aussi beaucoup de sagesse.",
                "Un vent qui sème les graines des idées."),
    "вода": ("Vous vivez de sentiments et d’intuition : vous percevez finement les gens, vous ressentez profondément et l’empathie vous "
             "vient sans effort. Votre sensibilité est un don qui a besoin de limites et de temps pour récupérer.",
             "Une rivière profonde aux courants puissants."),
}
ELEMENT_MISSING = {
    "вогонь": "Aucune planète n’est dans un signe de feu. L’enthousiasme et la confiance peuvent ne pas s’allumer tout seuls, et ce "
              "n’est pas un défaut mais un trait : vous pouvez les raviver exprès, par le mouvement, la création et des personnes "
              "qui donnent envie d’agir.",
    "земля": "Aucune planète n’est dans un signe de terre. La routine, l’argent et le soin du corps peuvent ne pas aller de soi ; des "
             "rituels quotidiens simples deviennent donc un appui particulièrement précieux.",
    "повітря": "Aucune planète n’est dans un signe d’air. Prendre du recul et mettre une situation en mots peut vous coûter ; une "
               "conversation amicale ou quelques notes vous aident à retrouver de la distance et de la clarté.",
    "вода": "Aucune planète n’est dans un signe d’eau. Les sentiments ne sont pas toujours faciles à reconnaître et à nommer, et ils "
            "n’en sont pas moins réels ; une pause, la musique ou l’attention au corps vous aident à les entendre.",
}
ELEMENT_MISSING_IMAGE = {
    "вогонь": "Un feu qu’on allume de ses propres mains.",
    "земля": "Un navire qui doit jeter l’ancre exprès.",
    "повітря": "Une pièce dont on ouvre les fenêtres exprès.",
    "вода": "Un puits dont il faut trouver le chemin.",
}
SINGLETON_IMAGE = "Une seule voix dans le chœur, qu’on entend avec une clarté particulière."
ELEMENT_FEED = {
    "вогонь": "le mouvement et le sport, les nouveaux défis, les projets qui vous enflamment et les personnes qui donnent envie d’agir",
    "земля": "des habitudes régulières, le travail manuel, les promenades dans la nature, un suivi simple de l’argent et des tâches",
    "повітря": "la conversation, les livres, l’écriture de vos pensées, l’apprentissage et un regard extérieur sur la situation",
    "вода": "la musique, l’eau, la création, le silence et les personnes avec qui partager ce que vous ressentez",
}
ELEMENT_FEED_STEP = "nourrissez cet élément : {feed}."
ELEMENT_DOM_STEP = {
    "вогонь": "gardez chaque jour une place pour le silence et les sentiments, les vôtres et ceux des autres, pour que votre feu ne se "
              "consume pas.",
    "земля": "permettez-vous des essais et des joies imprévues, pour que le sens pratique ne devienne pas routine.",
    "повітря": "chaque jour, revenez de vos pensées vers le corps : une marche, du sport, un travail manuel.",
    "вода": "donnez à vos sentiments une forme (des mots, une création) et veillez sur vos limites, pour ne pas vous dissoudre dans ceux "
            "des autres.",
}
STEP_ELEMENT_DOM = "Majorité de {e}"
STEP_ELEMENT_ONE = "{E} par {planet}"
STEP_ELEMENT_NONE = "Sans {e}"

# --- mode, hémisphères, phase de la Lune, sans aspect, rétrogrades ------------------------------------------------------
MODALITY_TITLE = "Majorité de signes {adj} : {n} planètes sur 10"
MODALITY_LEAD = "{N} de vos dix planètes sont dans des signes {adj} ({names}). {meaning}"
STEP_MODALITY = "Signes {adj}"
MODALITY_DEEP = {
    "кардинальний": ("Vous avez le don de démarrer : vous commencez facilement, vous prenez l’initiative et vous entraînez les autres. "
                     "Voyez ce qui vous porte jusqu’au bout quand la nouveauté est passée.",
                     "Un moteur qui démarre au quart de tour."),
    "фіксований": ("Vous savez tenir et approfondir : vous menez les choses à leur terme et vous restez fidèle à ce que vous avez "
                   "choisi. Vérifiez de temps en temps que les anciennes façons vous servent encore.",
                   "Une ancre qui retient le navire dans la tempête."),
    "мутабельний": ("Vous avez de la souplesse et vous vous adaptez facilement ; vous combinez des choses différentes et vous passez "
                    "vite d’une tâche à l’autre. Quelques points d’appui fixes évitent que cette souplesse ne disperse vos forces.",
                    "L’eau qui contourne les pierres et trouve toujours un chemin."),
}
MODALITY_PRACTICE = {
    "кардинальний": "tenez la liste de ce que vous avez commencé, et ne prenez rien de nouveau avant d’avoir terminé, ou fermé "
                    "consciemment, au moins un ancien projet.",
    "фіксований": "une fois par saison, passez en revue vos habitudes, vos projets et vos engagements, et demandez-vous lesquels ne "
                  "tiennent que par inertie.",
    "мутабельний": "choisissez deux ou trois points d’appui fixes (un rituel du matin, un but principal, une personne de confiance) et "
                   "revenez-y quand tout change autour de vous.",
}

HEMISPHERE_TITLE = "{title} : {n} sur 10"
HEMISPHERE_LEAD = "{N} de vos dix planètes sont {where} ({names}). {text}"
HEMISPHERE_WHERE = {"below": "sous l’horizon, dans la moitié nocturne du thème",
                    "above": "au-dessus de l’horizon, dans la moitié diurne du thème",
                    "east": "dans la moitié orientale du thème, celle du « par moi-même »",
                    "west": "dans la moitié occidentale du thème, celle du « à travers les autres »"}
HEMISPHERE_TEXT = {
    "below": ("La plupart des planètes sous l’horizon",
              "Votre force mûrit au-dedans : la vie personnelle, les proches et le monde intérieur comptent plus que la reconnaissance "
              "extérieure. Faites confiance à ce rythme : ce qui a mûri au-dedans finit aussi par se voir au-dehors."),
    "above": ("La plupart des planètes au-dessus de l’horizon",
              "Votre énergie va vers l’extérieur : la société, le travail, les gens. Il vous importe que vos efforts trouvent un écho "
              "dans le monde, et il vaut la peine de garder du temps pour vous, en dehors de vos rôles."),
    "east": ("La plupart des planètes dans la moitié orientale du thème",
             "Vous créez beaucoup de votre propre initiative. C’est une force ; remarquez seulement quand vous pouvez laisser les autres "
             "vous donner un coup de main."),
    "west": ("La plupart des planètes dans la moitié occidentale du thème",
             "Votre force est dans la coopération et l’attention aux autres ; n’oubliez pas pour autant vos propres désirs."),
}
HEMISPHERE_IMAGE = {
    "below": "Des racines qui descendent avant que l’arbre ne monte.",
    "above": "Un arbre à la haute couronne qu’on voit de loin.",
    "east": "Quelqu’un à la barre de son propre bateau.",
    "west": "Une danse à deux : le mouvement naît avec l’autre.",
}
HEMISPHERE_PRACTICE = {
    "below": "ne vous mesurez pas aux succès publics des autres ; votre progrès est souvent intérieur : notez donc ce qui a changé dans "
             "la compréhension de vous-même et dans vos relations avec vos proches.",
    "above": "prévoyez un temps où vous ne devez rien à personne : sans rôle, sans notes et sans public.",
    "east": "chaque semaine, confiez à quelqu’un une tâche que vous portez d’habitude, et remarquez que rien ne s’écroule.",
    "west": "avant d’accepter le projet de quelqu’un d’autre, demandez-vous ce que vous voulez, et dites votre réponse à voix haute.",
}

PHASE_LEAD = ("À votre naissance, la Lune s’était éloignée de {angle}° du Soleil : c’est {phase}. Dane Rudhyar, qui a décrit huit types "
              "lunaires de personnalité, voyait la phase de naissance comme une saison du cycle lunaire : votre rythme naturel. "
              "{text}")
PHASE_SAME_SIGN = ("Et comme le Soleil et la Lune sont dans le même signe ({loc}), votre volonté et vos sentiments agissent d’un seul "
                   "bloc, et les qualités de ce signe sont très fortes.")
PHASE_DATA = "Le Soleil est {sun}, et la Lune {moon}."
STEP_PHASE = "Votre rythme lunaire"
PHASE_NAMES = ["la nouvelle lune, le début du cycle lunaire", "une jeune lune, un mince croissant qui grandit",
               "le premier quartier", "une lune gibbeuse, qui grandit vers la pleine lune", "la pleine lune",
               "une lune juste après la pleine lune, qui commence à décroître", "le dernier quartier",
               "une lune balsamique, les derniers jours du cycle avant la nouvelle lune"]
LUNAR_PHASES = [
    ("Naissance à la nouvelle lune",
     "Vous abordez la vie directement, comme pour la première fois : vous faites beaucoup par élan intérieur, avant d’avoir eu le temps "
     "de l’expliquer. Voyez de temps en temps comment vos actions apparaissent aux autres : votre élan trouvera alors un écho."),
    ("Naissance sous une lune croissante",
     "Vous semblez percer à travers la terre : vous avez l’élan de vous libérer du poids du passé et d’affirmer ce qui est à vous. "
     "L’ancien tire parfois en arrière, et c’est justement en dépassant cette résistance que vous gagnez en assurance."),
    ("Naissance au premier quartier",
     "L’action est au centre : il vous importe de construire, de décider et de franchir les obstacles. Une crise est pour vous un signal "
     "d’agir, et la force vient avec chaque pas."),
    ("Naissance sous une lune gibbeuse",
     "Vous voulez affiner, comprendre et bien faire, et il vous importe que vos efforts aient un sens. Remarquez le moment où c’est déjà "
     "assez bien, pour laisser votre travail sortir dans le monde."),
    ("Naissance à la pleine lune",
     "Votre vie se déploie à travers les relations et la conscience : vous voyez les choses par contrastes et vous cherchez un équilibre "
     "entre vous et les autres. C’est souvent dans la rencontre que vous vous découvrez."),
    ("Naissance après la pleine lune",
     "Il vous est naturel de partager ce que vous avez compris : enseigner, raconter, transmettre une expérience. Votre force est de "
     "porter les idées vers les gens."),
    ("Naissance au dernier quartier",
     "Vous remettez en question les anciennes convictions et vous en cherchez de nouvelles. Les tournants intérieurs peuvent être "
     "difficiles, et ce sont eux qui ouvrent votre propre regard sur la vie."),
    ("Naissance sous une lune balsamique",
     "Vous sentez finement ce qui s’en va et ce qui naît à peine : les fins de cycle et le pressentiment de l’avenir vous sont naturels. "
     "Le silence, les bilans et la solitude sont l’espace où le nouveau mûrit en vous."),
]
LUNAR_IMAGES = [
    "Une graine plantée en terre : toute sa force est encore au-dedans, tendue vers le haut.",
    "La première pousse qui perce la terre.",
    "Quelqu’un qui monte des murs contre le vent.",
    "Un sculpteur qui polit son œuvre avant de la montrer.",
    "Une pleine lune sur l’eau : tout est éclairé, on voit les deux rives.",
    "Un maître qui partage la récolte.",
    "Un jardin en automne : le temps de laisser l’ancien et de garder l’essentiel.",
    "Le silence avant l’aube.",
]
LUNAR_PRACTICE = [
    "commencez les choses importantes dès que l’élan vient, expliquez ensuite, et demandez à vos proches comment vos actions se voient de "
    "l’extérieur.",
    "quand les anciennes habitudes vous tirent en arrière, faites chaque jour un petit pas en avant au lieu d’attendre un grand bond.",
    "découpez les grands changements en décisions que vous pouvez prendre aujourd’hui, et ne remettez pas une conversation difficile.",
    "fixez une date à laquelle le travail compte comme fini, et montrez-le avant qu’il soit parfait.",
    "dans les relations, parlez de ce que vous voyez et de ce que voit l’autre, et cherchez une solution qui tienne compte des deux.",
    "partagez régulièrement votre expérience (enseignez, écrivez, racontez) : vous comprenez mieux ainsi ce que vous avez vécu.",
    "une fois par an, passez honnêtement en revue vos convictions et vos engagements, et laissez ceux qui ne sont plus les vôtres.",
    "prévoyez du temps pour le silence et pour clore les affaires avant chaque nouvelle étape, et notez vos pressentiments pour les "
    "vérifier plus tard.",
]

UNASPECTED_TITLE = "Planète sans aspect : {name}"
UNASPECTED_LEAD = ("{name} ({core}) ne forme aucun aspect majeur avec les autres planètes ni avec les angles de votre thème : c’est comme "
                   "une île en pleine mer. Une telle planète agit à part : ses qualités sonnent avec éclat et netteté, mais les mêler au "
                   "reste du caractère peut demander un effort. {text}")
UNASPECTED_WHERE = "Sa place dans le thème : {loc}{house} ; cette séparation se remarque donc surtout {scene}."
UNASPECTED_IMAGE = "Une île : séparée du continent, et qui se suffit à elle-même."
STEP_UNASPECTED = "{name} comme une île"
UNASPECTED_TEXT = {
    "sun": "La volonté et l’expression de soi semblent vivre à part du reste : vous pouvez chercher longtemps qui vous êtes, et une fois "
           "trouvé, vous brillez de votre propre lumière.",
    "moon": "Vos sentiments vivent leur propre vie : ils peuvent être difficiles à expliquer, et votre monde affectif est vraiment à vous.",
    "mercury": "Votre esprit travaille de son côté : les pensées peuvent être inattendues, indépendantes de votre humeur et de vos désirs.",
    "venus": "L’amour et le goût vivent à part : vous aimez à votre manière, sans plier vos sentiments aux circonstances.",
    "mars": "Votre énergie semble s’allumer et s’éteindre toute seule : un accès d’action, puis une pause ; voyez ce qui la réveille.",
    "jupiter": "La confiance et la chance semblent venir de nulle part : vous avez une philosophie à vous, qui ne ressemble à aucune autre.",
    "saturn": "La discipline et le devoir vivent à part : tantôt vous exigez énormément de vous, tantôt les règles semblent ne pas vous "
              "concerner, et l’équilibre entre les deux est votre recherche.",
    "uranus": "Votre besoin de liberté surgit à l’improviste, sans toujours être lié au reste de votre vie.",
    "neptune": "Les rêves et l’intuition vivent dans un monde à eux, où vous revenez reprendre des forces.",
    "pluto": "Une force profonde dort et s’éveille dans les crises, comme indépendante de votre volonté.",
}
UNASPECTED_PRACTICE = {
    "sun": "reliez consciemment ce que vous êtes et ce que vous faites, et choisissez des activités où être vous-même.",
    "moon": "nommez vos sentiments à voix haute ou sur le papier, pour qu’ils ne vivent pas à part de vos décisions.",
    "mercury": "notez les pensées inattendues, et avant de décider, vérifiez qu’elles s’accordent avec ce que vous voulez.",
    "venus": "demandez-vous si vos relations et vos achats répondent vraiment à votre goût, et non à l’habitude ou aux attentes des "
             "autres.",
    "mars": "voyez ce qui allume votre énergie, et créez consciemment ces conditions quand vous avez besoin d’agir.",
    "jupiter": "mettez en mots votre philosophie de vie, et vérifiez que vos actes de tous les jours la portent.",
    "saturn": "donnez-vous des cadres extérieurs (des délais, des accords), pour que la discipline arrive à temps et non par à-coups.",
    "uranus": "prévoyez de petits changements réguliers, pour que le besoin de liberté n’éclate pas d’un coup.",
    "neptune": "réservez un temps à part pour les rêves et la création, afin qu’ils vous nourrissent au lieu de vous éloigner de la "
               "réalité.",
    "pluto": "dans une crise, appuyez-vous sur des proches et des professionnels, pas seulement sur vous : la force profonde travaille alors "
             "en votre faveur.",
}

RETRO_TITLE = "Planètes personnelles rétrogrades : {names}"
RETRO_LEAD = ("Dans votre thème, {names} {are} en mouvement rétrograde : vue de la Terre, {they} reculer dans le ciel. Ce mouvement tourne "
              "les thèmes vers le dedans : vous pensez, ressentez et revoyez les choses plus longtemps avant d’agir. Ce rythme n’est pas "
              "un retard, c’est de la profondeur, et les conclusions auxquelles vous arrivez sont vraiment les vôtres.")
RETRO_ARE = {False: "est", True: "sont"}
RETRO_THEY = {False: "la planète semble", True: "chaque planète semble"}
RETRO_IMAGE = "Une rivière qui revient à son ancien lit pour le remplir de nouveau."
RETRO_PLANET = {
    "mercury": "Mercure rétrograde : vous pensez en profondeur et non en ligne droite, vous revenez souvent sur ce qui a été dit, et vos "
               "meilleures idées viennent quand vous relisez et repensez.",
    "venus": "Vénus rétrograde : vous formez vos propres valeurs et votre goût au lieu de suivre la mode, et dans les relations il vous faut "
             "du temps pour comprendre ce que vous ressentez.",
    "mars": "Mars rétrograde : l’énergie s’accumule d’abord au-dedans, vous pesez longtemps les choses avant d’agir, puis vous agissez avec "
            "une profonde conviction.",
}
STEP_RETRO = "Planètes rétrogrades"
RETRO_PRACTICE = ("donnez-vous le temps de réfléchir avant de répondre, et ne comparez pas votre rythme à celui des autres : il est "
                  "différent, pas plus lent.")

# --- règles de « Pourquoi ? » ----------------------------------------------------------------------------------------
RULE_STELLIUM = "un stellium, c’est {n} planètes ou plus, sur les 10, dans un même signe"
RULE_STELLIUM_SAME_HOUSE = " (ici, elles sont aussi dans une même maison)"
RULE_STELLIUM_HOUSE = "un stellium, c’est {n} planètes ou plus, sur les 10, dans une même maison"
RULE_ANGLE = "une planète à moins de {orb}° d’un angle est angulaire ; à moins de 3°, elle a sa plus grande force"
RULE_RULER = "le maître du thème est la planète qui gouverne le signe de l’Ascendant"
RULE_DOMINANT = ("la planète dominante est celle qui réunit le plus de ces indices : maître du thème, un angle (jusqu’à 8°), son propre "
                 "signe ou l’exaltation, maître du signe du Soleil ou de la Lune, aspects serrés (jusqu’à 6°) ; le Soleil et la Lune ont "
                 "un poids supplémentaire")
RULE_SHAPE = {
    "bundle": "Faisceau : les 10 planètes dans 120°",
    "bowl": "Bol : les 10 planètes dans 180°",
    "bucket": "Seau : 9 planètes dans 180°, et une à part, à 30° ou plus des autres",
    "seesaw": "Balançoire : deux groupes de 3 planètes ou plus, séparés par deux vides de 60° ou plus",
    "locomotive": "Locomotive : un vide de 120° ou plus, et le reste du cercle occupé",
    "splash": "Éclaboussure : aucun vide de plus de 60°, et des planètes dans au moins 7 signes",
}
RULE_CROSS = ("une grande croix, ce sont deux oppositions, où chaque point forme un carré avec les deux points de l’autre opposition")
RULE_TSQUARE = "un carré en T, c’est une opposition dont les deux points forment un carré avec un troisième (le sommet)"
RULE_TRINE = "un grand trigone, ce sont trois points, chacun en trigone avec les deux autres"
RULE_KITE = ("un cerf-volant, c’est un grand trigone plus un point en opposition à l’un de ses sommets et en sextile avec les deux autres")
RULE_FIGURE_TAIL = " ; les aspects et les orbes viennent de la bibliothèque de calcul"
RULE_YOD = ("un yod, ce sont deux planètes en sextile, toutes deux en quinconce (150° ± {orb}°) avec une troisième ; le quinconce se mesure "
            "avec les longitudes calculées")
RULE_RECEPTION = "réception mutuelle : chacune des deux planètes est dans le signe que gouverne l’autre"
RULE_TIGHT = ("le plus exact des aspects majeurs, si l’orbe ne dépasse pas {orb}° ; les aspects entre Uranus, Neptune et Pluton ne comptent "
              "pas (ils concernent toute une génération)")
RULE_ELEMENTS = ("un élément domine avec 5 planètes ou plus sur 10, manque s’il n’en a aucune, parle « d’une seule voix » avec une seule, et "
                 "reste mesuré avec 2 à 4")
RULE_MODALITY = "un mode domine s’il réunit 5 planètes ou plus sur 10"
RULE_HEMISPHERE = "un accent, c’est {n} planètes ou plus sur 10 dans une moitié du thème ; {where}"
HEMISPHERE_RULE = {"below": "sous l’horizon : les maisons 1 à 6", "above": "au-dessus de l’horizon : les maisons 7 à 12",
                   "east": "à l’est : les maisons 10 à 3", "west": "à l’ouest : les maisons 4 à 9"}
RULE_PHASE = "huit phases de 45° chacune (d’après Dane Rudhyar) ; celle-ci va de {a}° à {b}°"
RULE_UNASPECTED = ("aucun des cinq aspects majeurs (avec les orbes de la bibliothèque) avec les autres planètes, l’Ascendant ou le MC")
RULE_RETRO = "le mouvement rétrograde vient de la bibliothèque de calcul ; on compte Mercure, Vénus et Mars"
WHY_ANGLE_DIST = "Distance entre {a} et {b} : {deg}"
WHY_SIGN_RULER = "Maître du signe {sign} : {planet}"
WHY_SIGN_RULER_TRAD = "Maître traditionnel du signe {sign} : {planet}"
WHY_FEATURE = "Indice : {text}"
WHY_SPAN = "Les 10 planètes occupent {deg} du cercle ; première : {a}, dernière : {b}"
WHY_GAP = "Le plus grand vide : {deg}"
WHY_HANDLE = "{a} : {deg} jusqu’à la planète la plus proche"
WHY_LEADING = "La première planète après le vide (celle qui mène) : {a}"
WHY_QUINCUNX = "{a} — quinconce — {b} : {deg} entre leurs longitudes"
WHY_COUNT = "{label} : {n} — {names}"
WHY_PHASE = "La Lune par rapport au Soleil, dans l’ordre des signes : {deg}"
