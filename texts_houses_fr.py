"""« Les maisons de votre thème » en français (étape 4 de la version française, partie 5, 02.01.2027).

Les mêmes parties que l’étape ukrainienne (houses.house_item, texts_houses_chart, texts_houses_art) et que texts_houses_es :
ce qu’est la maison (HOUSE_ABOUT + la ligne de la cuspide — seulement en « Complet »), le signe sur la cuspide et ce qu’il
signifie dans la vie (HOUSE_LIFE selon l’élément du signe : (la vie, le pas concret)), les signes interceptés, les planètes dans
la maison, le maître et l’endroit où il mène (RULER_IN_HOUSE[maison][maison du maître]), et « Ce qui aide » — cuspide, chaque
planète, maître. Clés ukrainiennes : maisons 1–12, éléments «вогонь», «земля», «повітря», «вода». « vous », sans accord de
genre sur la personne qui lit.
"""

TITLE = "Les maisons de votre thème"
INTRO = ("Les douze maisons sont les domaines de la vie, de la personnalité et de l’argent jusqu’à la vocation et au monde "
         "intérieur. La cuspide est le point où commence une maison : le signe qui s’y trouve montre comment vous entrez dans ce "
         "domaine. Les planètes présentes dans une maison la rendent plus visible, et le maître de la maison (la planète qui gouverne le "
         "signe de la cuspide) montre à quel autre domaine elle est liée.")
LEVELS = ("L’importance d’une maison dépend des planètes qu’elle contient (le Soleil et la Lune comptent davantage) et du fait d’être ou "
          "non angulaire : la 1, la 4, la 7 ou la 10. La maison la plus forte (ou les maisons fortes, s’il y en a plusieurs) porte un "
          "titre plus grand.")
STRONG_ONE = "la maison la plus forte"
STRONG_MANY = "maison forte"
ITEM_TITLE = "Maison {nth} — {sign}"

HOUSE_ABOUT = {
    1: "La maison 1 est votre façon de vous présenter au monde : votre corps, vos manières, la première impression que vous laissez et votre "
       "façon de commencer. Son don est le naturel : quand vous ne jouez pas un rôle, les gens le sentent sans un mot. Elle garde aussi "
       "une zone de croissance : remarquer quand vous agissez comme cela vient, et quand c’est par une habitude qui vous a servi autrefois. "
       "Tout ce qui vous ramène à votre corps et à votre propre rythme la soutient.",
    2: "La maison 2 parle de ce sur quoi vous vous appuyez : l’argent, les biens, les sensations du corps, les compétences et vos propres "
       "valeurs. Son don est de savoir créer de la stabilité de vos mains. La zone de croissance est de séparer votre valeur du chiffre "
       "sur votre compte ou de l’avis des autres, car l’impression « j’ai tout ce qu’il me faut » repose souvent sur autre chose que "
       "l’argent.",
    3: "La maison 3 est votre entourage proche : les pensées, les mots, l’apprentissage, le voisinage, la fratrie et les petits trajets. Elle "
       "garde le don de la curiosité et celui de relier les gens et les idées. La zone de croissance est de ne pas vous noyer dans le flot "
       "d’informations et d’entendre ce que vous pensez vraiment ; la conversation, l’écriture et l’habitude de vous étonner des choses "
       "ordinaires aident.",
    4: "La maison 4 est le point le plus profond du thème : le foyer, la famille, les racines et le sentiment d’un refuge intérieur. Son don "
       "est un appui qui peut vous porter même quand tout tremble au-dehors. La zone de croissance est de voir quelles habitudes familiales "
       "vous gardez par inertie et lesquelles vous choisissez. Il vaut donc la peine de protéger un lieu où être vous, sans aucun rôle.",
    5: "La maison 5 parle de la joie de s’exprimer : la création, le jeu, l’amour naissant, les enfants et tout ce que vous faites de bon "
       "cœur. Son don est une vitalité qui apparaît quand vous vous permettez d’exister au grand jour. La zone de croissance est de créer "
       "pour le plaisir de le faire, et pas seulement pour les applaudissements. Un bon indice : ce qui vous passionne au point de perdre la "
       "notion du temps.",
    6: "La maison 6 est la vie de tous les jours : le travail, le soin du corps, la routine et les petites tâches utiles. C’est ici que naît "
       "le don d’un savoir-faire qui grandit avec la répétition, et la capacité d’être utile. La zone de croissance est de ne pas changer le "
       "soin en autocritique, et de laisser de la place au repos. Votre corps est de bon conseil dans ce domaine : il est souvent le "
       "premier à signaler que le rythme de votre vie doit changer.",
    7: "La maison 7 est l’endroit où vous rencontrez l’Autre : le couple, le mariage, les accords étroits et aussi les désaccords ouverts. "
       "Son don est de savoir se voir dans le miroir d’une relation et de grandir à deux. La zone de croissance est donc de remarquer quels "
       "traits à vous vous préférez voir chez les autres plutôt qu’en vous. Un équilibre honnête entre le « je » et le « nous » aide.",
    8: "La maison 8 parle de la profondeur : l’intimité, la confiance, l’argent partagé, les pertes et le renouveau. Son don est la force de "
       "traverser les changements et d’en sortir avec plus d’expérience et de sagesse. La zone de croissance est de vous permettre de faire "
       "confiance sans vous perdre, et de laisser partir ce qui est fini. Peut-être avez-vous remarqué qu’après les changements les plus "
       "difficiles, vous aviez plus de force qu’avant.",
    9: "La maison 9 parle du regard large : votre vision du monde, la foi, les études supérieures, les voyages et la recherche de sens. Son "
       "don est de voir l’ensemble et d’inspirer les autres par votre image du monde. Le revers de cette force, et donc la zone de "
       "croissance, est la tendance à prendre votre vérité pour la vérité ; garder vos convictions ouvertes aide. Les voyages, les études et "
       "les conversations avec des gens qui pensent autrement la soutiennent.",
    10: "La maison 10 est le point le plus haut du thème : la vocation, la carrière, la réputation et ce que vous apportez au monde. Elle "
        "garde le don de prendre des responsabilités et de bâtir quelque chose qui dure plus d’un jour. La zone de croissance est de chercher "
        "une reconnaissance qui s’accorde avec vos propres valeurs, et pas seulement avec les attentes des autres. Un bon repère peut être un "
        "travail auquel vous aimeriez consacrer des années.",
    11: "La maison 11 parle de la communauté : les amis, les esprits proches, les équipes et les rêves d’avenir. Son don est de savoir réunir "
        "les gens autour d’une idée, et le sentiment de faire partie de plus grand. La zone de croissance est de rester vous au sein d’un "
        "groupe, et de choisir des rêves qui sont vraiment les vôtres. Il vaut la peine d’apprécier les personnes avec qui votre avenir paraît "
        "plus proche.",
    12: "La maison 12 est la partie la plus silencieuse du thème : le monde intérieur, les rêves, la solitude, la compassion et ce qui agit "
        "sans se voir. Son don est la sensibilité, l’imagination et la capacité de sentir ce qui n’est pas dit. La zone de croissance est de "
        "distinguer vos propres sentiments de ceux que vous avez absorbés chez les autres, et de ne pas vous dissoudre dans leur douleur. Le "
        "silence, la création et le temps en solitaire la soutiennent.",
}

# « Dans votre thème, le signe de la cuspide est {sign} : vous abordez donc d’ordinaire {HOUSE_ENTRY} {SIGN_STYLE}. »
HOUSE_ENTRY = {
    1: "chaque nouveau départ",
    2: "les questions d’argent et de valeurs",
    3: "l’apprentissage et la conversation",
    4: "la vie du foyer et la famille",
    5: "la création et l’amour",
    6: "le travail quotidien et le soin de vous",
    7: "la vie à deux",
    8: "l’intimité et les changements profonds",
    9: "la recherche de sens et les voyages lointains",
    10: "votre carrière et la vie publique",
    11: "l’amitié et les projets partagés",
    12: "le silence et votre vie intérieure",
}
CUSP_LINE = "Dans votre thème, le signe de la cuspide est {sign} : vous abordez donc d’ordinaire {entry} {style}."
CUSP = "{sign} sur la cuspide : {life}"
CUSP_DOT = "{sign} {be} sur la cuspide. {life}"        # quand le texte a déjà deux-points

# Le signe de la cuspide selon son élément : (ce que cela donne dans la vie, un pas concret)
HOUSE_LIFE = {
    1: {
        "вогонь": ("Vous démarrez vite : la première impression que vous laissez est celle de l’énergie, les décisions se prennent en "
                   "chemin, et l’ennui vous épuise plus que la fatigue.",
                   "commencez la journée par du mouvement ou par une courte tâche que vous pouvez finir aussitôt : cela donne une direction "
                   "à votre énergie."),
        "земля": ("Vous entrez dans la nouveauté avec prudence : vous regardez bien d’abord, puis vous agissez avec constance et vous allez "
                  "jusqu’au bout ; on sent souvent en vous du calme et de la sérénité.",
                  "donnez-vous le temps de vous habituer à un lieu ou à des gens nouveaux, et ne comparez votre rythme à celui de personne."),
        "повітря": ("Vous liez facilement connaissance, par une conversation ou une plaisanterie, et la première impression que vous laissez "
                    "est celle de la vivacité et de l’aisance.",
                    "quand vous devez prendre une décision sur vous, parlez-en à quelqu’un ou écrivez-la : en mots, vous voyez plus clairement "
                    "ce que vous voulez."),
        "вода": ("Vous sentez d’abord l’ambiance, et vous ne vous montrez qu’ensuite ; l’humeur de ceux qui vous entourent vous gagne vite.",
                 "avant une rencontre importante ou un nouveau départ, offrez-vous quelques minutes de silence pour distinguer votre propre "
                 "humeur de celle des autres."),
    },
    2: {
        "вогонь": ("L’argent vient par l’initiative : un projet à vous, une proposition audacieuse, quelque chose que vous avez commencé avant "
                   "tout le monde ; et il repart tout aussi vite, sur un coup de tête.",
                   "avant un gros achat, attendez un jour, et pour gagner de l’argent, cherchez un travail où le résultat dépend de votre "
                   "propre énergie."),
        "земля": ("L’argent grandit lentement mais sûrement : par un travail régulier, un métier, des choses qu’on peut toucher.",
                  "tenez un suivi simple de vos dépenses et une petite réserve pour les imprévus : cela vous apaise plus que n’importe quelle "
                  "promesse."),
        "повітря": ("Vos revenus sont souvent liés aux mots, aux contacts et aux idées : conseil, enseignement, intermédiation, plusieurs "
                    "sources à la fois.",
                    "notez chaque accord d’argent, et vérifiez de temps en temps combien de vos sources de revenus fonctionnent vraiment."),
        "вода": ("Votre rapport à l’argent est très lié à ce que vous ressentez : vous dépensez plus dans l’inquiétude ou la tristesse, et "
                 "vous épargnez quand tout vous paraît sûr.",
                 "remarquez dans quelle humeur vous achetez, et choisissez des choses qui vous donnent vraiment le sentiment d’être à la "
                 "maison."),
    },
    3: {
        "вогонь": ("Vous parlez avec feu et conviction, les sujets nouveaux vous enthousiasment, et les détails ennuyeux vous lassent vite.",
                   "avant une conversation importante, notez vos trois idées principales, pour que l’enthousiasme ne laisse pas l’essentiel de "
                   "côté."),
        "земля": ("Vous pensez de façon pratique : vous apprenez mieux par l’exemple et l’expérience que par la théorie, et vous allez droit "
                  "au but.",
                  "ancrez ce que vous apprenez par l’action : essayez aussitôt ce que vous avez lu ou entendu."),
        "повітря": ("Les pensées et les mots sont votre élément : vous tenez facilement une conversation, vous apprenez vite et vous adorez "
                    "échanger des nouvelles.",
                    "ayez au moins une source que vous lisez avec attention et jusqu’au bout, et offrez-vous de temps en temps une pause loin "
                    "du flot de messages."),
        "вода": ("Vous retenez l’ambiance d’une conversation plus que les mots, et vous sentez bien quand quelqu’un ne dit pas tout.",
                 "pour les conversations importantes, choisissez un lieu calme et une personne de confiance, et écrivez d’abord les sentiments "
                 "difficiles."),
    },
    4: {
        "вогонь": ("Pour vous, la maison est un lieu de mouvement et de chaleur : des visites, des fêtes de famille, des travaux, des meubles "
                   "qui changent de place ; dans votre famille, on apprécie la franchise et l’enthousiasme.",
                   "aménagez chez vous un coin pour une passion ou pour bouger, et parlez des désaccords familiaux quand les émotions sont "
                   "retombées."),
        "земля": ("Un logement à vous, de l’ordre et une maison bien tenue comptent beaucoup ; votre famille transmet souvent des savoir-faire "
                  "pratiques et le sens du devoir.",
                  "investissez dans votre maison peu à peu et avec bon sens : dans ce que vous utilisez chaque jour et ce qui vous donne un "
                  "sentiment de stabilité."),
        "повітря": ("La maison est un lieu de conversations, de livres et de passage ; il vous faut un espace où penser, et des proches avec "
                    "qui parler de tout.",
                    "faites chez vous une place pour lire ou discuter, et de temps en temps, interrogez votre famille sur son histoire."),
        "вода": ("La maison est avant tout un refuge affectif : vous sentez finement l’humeur des vôtres, et les souvenirs d’enfance vous "
                 "accompagnent longtemps.",
                 "veillez à avoir chez vous un endroit où personne ne vous dérange, et remarquez quand d’anciens sentiments familiaux "
                 "reprennent vie dans le présent."),
    },
    5: {
        "вогонь": ("La joie vient par le jeu, l’émotion et la scène : vous aimez vous montrer, tomber en amour avec intensité et essayer du "
                   "nouveau.",
                   "cherchez une activité où vous montrer (sport, scène, prise de parole), et n’attendez pas le « moment parfait » pour "
                   "créer."),
        "земля": ("Vous créez avec les mains et le corps : cuisine, jardin, travaux manuels, danse ; en amour, la fiabilité et le contact "
                  "comptent plus que les grands mots.",
                  "réservez un temps fixe à une passion au résultat palpable, et permettez-vous le plaisir sans culpabilité."),
        "повітря": ("La joie vient par les idées, les conversations et la séduction légère ; votre créativité est souvent liée aux mots, à la "
                    "musique ou à l’image.",
                    "partagez ce que vous créez (publications, club, projet commun), car c’est la réponse des autres qui vous inspire le "
                    "plus."),
        "вода": ("La création et l’amour vous touchent très profondément : la musique, les images et les histoires vous émeuvent aux larmes, et "
                 "l’amour naissant va droit à l’âme.",
                 "donnez une forme à vos sentiments (un dessin, une chanson, un journal) et, en amour, ne vous pressez pas de tout donner d’un "
                 "coup."),
    },
    6: {
        "вогонь": ("Au travail, il vous faut du rythme et des tâches qui soient un défi : la routine lasse vite, et la forme de votre corps "
                   "dépend du mouvement.",
                   "découpez les tâches ennuyeuses en courtes tranches de 20 à 30 minutes, et donnez chaque jour un peu d’exercice à votre "
                   "corps."),
        "земля": ("Vous travaillez bien avec un plan et vous aimez le travail bien fait ; votre corps est sensible à vos habitudes de sommeil "
                  "et de repas.",
                  "gardez une routine stable, mais prévoyez votre repos avec autant de sérieux que votre travail."),
        "повітря": ("Votre journée est pleine de conversations, de messages et de passages d’une tâche à l’autre ; vos nerfs se fatiguent avant "
                    "vos muscles.",
                    "mettez vos tâches dans une liste pour libérer la tête, et prenez des pauses sans téléphone."),
        "вода": ("L’ambiance au travail compte pour vous : dans une équipe aimable, vous travaillez de bon cœur, et la tension autour de vous se "
                 "ressent vite dans votre forme.",
                 "remarquez comment votre corps réagit aux conflits, et ne prenez pas les tâches des autres par simple pitié."),
    },
    7: {
        "вогонь": ("Les personnes audacieuses et brillantes vous attirent, et les relations avancent vite et avec passion ; les disputes peuvent "
                   "être vives mais courtes.",
                   "dans une dispute, faites une pause avant de répondre, et n’oubliez pas de dire à voix haute à l’autre que vous "
                   "l’appréciez."),
        "земля": ("À deux, vous tenez à la fiabilité, aux projets partagés et à ce que l’on fait ensemble ; vous observez longtemps d’abord, "
                  "puis vous bâtissez une relation pour des années.",
                  "convenez avec l’autre de choses concrètes (argent, tâches de la maison, temps commun), et ne remettez pas la conversation sur "
                  "ce qui ne vous convient pas."),
        "повітря": ("Il vous faut quelqu’un avec qui parler : les intérêts communs, l’égalité et le respect de l’espace de chacun comptent "
                    "énormément.",
                    "dans votre relation, parlez non seulement d’idées mais aussi de sentiments, et dites honnêtement de combien de liberté vous "
                    "avez besoin."),
        "вода": ("Pour vous, une relation est une proximité affective : vous sentez l’autre en profondeur, et vous cherchez une personne auprès "
                 "de qui la sécurité est là.",
                 "dites clairement ce qu’il vous faut au lieu d’attendre qu’on le devine, et remarquez quand le soin de l’autre chasse le soin "
                 "de vous."),
    },
    8: {
        "вогонь": ("Vous traversez les crises en agissant : vous réagissez dès que quelque chose casse, et vous recommencez vite ; dans "
                   "l’intimité, vous aimez la passion et la franchise.",
                   "dans les moments difficiles, laissez d’abord sortir l’émotion par le mouvement, et ne décidez qu’ensuite de l’argent partagé "
                   "ou des relations."),
        "земля": ("L’argent partagé, les prêts, les héritages et les assurances vous demandent de la clarté et de l’ordre ; dans l’intimité, la "
                  "confiance grandit avec des actes fiables.",
                  "mettez par écrit ce qui concerne l’argent partagé, et revoyez-le tous les quelques mois ; si vous n’en avez pas, faites-le "
                  "pour vos contrats et vos assurances."),
        "повітря": ("Les changements passent plus facilement quand vous pouvez parler de ce qui est arrivé et trouver une explication ; l’argent "
                    "et l’intimité, vous les réglez avec des mots.",
                    "dans une crise, parlez à quelqu’un de confiance, et rappelez-vous que comprendre une chose n’est pas la même chose que la "
                    "ressentir et la laisser partir."),
        "вода": ("Les changements profonds vous touchent fort : les pertes et les adieux durent longtemps, et l’intimité est pour vous presque "
                 "une fusion.",
                 "donnez-vous le temps du deuil après une fin, et gardez un argent et un espace à vous, même dans vos relations les plus "
                 "proches."),
    },
    9: {
        "вогонь": ("Vous cherchez le sens par l’aventure : des voyages, de nouveaux maîtres, des idées audacieuses que vous avez envie de "
                   "partager.",
                   "prévoyez au moins un voyage ou une étude nouvelle par an, et mettez vos convictions à l’épreuve de la pratique."),
        "земля": ("Votre vision du monde est pratique : vous vous fiez à ce que l’expérience a prouvé, et vous appréciez les études quand elles "
                  "donnent un métier ou une compétence.",
                  "choisissez des cours au résultat concret, et lisez de temps en temps quelque chose qui sort de vos idées habituelles."),
        "повітря": ("Les idées, les livres, les langues et les conversations avec des gens d’autres pays vous inspirent ; votre vision du monde "
                    "prend forme dans l’échange.",
                    "apprenez une langue ou une culture qui vous intéresse, et discutez de vos lectures avec quelqu’un qui pense autrement."),
        "вода": ("Vous sentez le sens avec le cœur : la foi, la quête spirituelle, la musique et l’art d’autres peuples vous touchent plus "
                 "profondément que les théories.",
                 "en voyage, laissez du temps pour simplement être dans un lieu nouveau, et confrontez vos convictions à votre propre expérience, "
                 "pas seulement aux paroles des autres."),
    },
    10: {
        "вогонь": ("Dans votre carrière, il vous faut un but visible de loin et la liberté d’agir ; vous prenez naturellement l’initiative et "
                   "vous entraînez les autres.",
                   "fixez-vous des buts professionnels avec une échéance claire, et choisissez un travail où vous voyez le résultat de vos "
                   "propres décisions."),
        "земля": ("Votre carrière se construit pas à pas : vous tenez à une place gagnée par le travail, et à la stabilité plus qu’à une ascension "
                  "rapide.",
                  "faites un plan sur plusieurs années, et fêtez chaque étape accomplie, pas seulement le but final."),
        "повітря": ("Votre métier est souvent lié aux gens, à l’information et aux idées : négociation, médias, enseignement, conseil ; votre "
                    "réputation grandit par vos contacts.",
                    "entretenez vos contacts professionnels, et apprenez à expliquer en quelques mots en quoi vous pouvez être utile."),
        "вода": ("Il vous importe que votre travail ait un sens affectif : aider, prendre soin, créer ; votre réputation repose sur la confiance "
                 "des gens.",
                 "cherchez un travail qui parle à votre cœur, et protégez vos limites, pour qu’il ne prenne pas toutes vos forces."),
    },
    11: {
        "вогонь": ("Pour vous, les amis sont une équipe avec qui se lancer : sport, projets, voyages ; c’est souvent vous qui inspirez le "
                   "groupe.",
                   "rejoignez des projets communs où vous pouvez prendre les devants, et écoutez attentivement les idées des autres."),
        "земля": ("Vos amitiés sont peu nombreuses et durables : vous appréciez les gens sur qui l’on peut compter, et les groupes qui ont un but "
                  "concret.",
                  "consacrez votre temps à quelques liens éprouvés, et découpez vos rêves d’avenir en pas réels."),
        "повітря": ("Vous avez beaucoup de connaissances et de cercles : clubs, communautés en ligne, esprits proches venus de milieux "
                    "différents.",
                    "vérifiez de temps en temps quels groupes vous soutiennent vraiment, et quittez ceux qui ne font que vous prendre du temps."),
        "вода": ("Dans l’amitié, vous cherchez une proximité de cœur : un groupe est presque une famille, et la chaleur y compte beaucoup.",
                 "choisissez un cercle où vous pouvez montrer votre vulnérabilité, et remarquez quand vous portez les problèmes des autres par "
                 "simple sens du devoir."),
    },
    12: {
        "вогонь": ("Votre monde intérieur garde beaucoup de désirs que vous ne montrez pas toujours ; vos forces reviennent surtout par des "
                   "marches en solitaire, du sport à votre rythme ou une création tranquille.",
                   "prévoyez chaque semaine un temps rien qu’à vous, où vous pouvez bouger sans rien expliquer à personne."),
        "земля": ("Vous récupérez par le corps et le silence : le sommeil, la nature, un travail manuel simple, sans regard extérieur.",
                  "protégez un sommeil régulier et du temps dans la nature, et écrivez vos soucis : sur le papier, ils deviennent plus concrets "
                  "et plus petits."),
        "повітря": ("Dans le silence, vos pensées ne se taisent pas : vous réfléchissez beaucoup en solitaire, et vos meilleures idées arrivent "
                    "souvent avant le sommeil.",
                    "gardez un carnet près du lit, et offrez-vous de temps en temps des journées sans nouvelles ni réseaux sociaux."),
        "вода": ("Vous avez une grande sensibilité à ce qui ne se voit pas : les rêves, l’intuition, l’humeur des autres ; la solitude est pour "
                 "vous une façon de récupérer, pas une fuite.",
                 "après un lieu plein de monde, donnez-vous le temps de récupérer (une douche, de la musique, du silence), et apprenez à "
                 "distinguer vos sentiments de ceux que vous avez absorbés."),
    },
}

# Signes interceptés : un signe entier à l’intérieur de la maison, sans cuspide à lui
INTERCEPTED_LINE = ("Un signe de plus se trouve tout entier dans cette maison : {sign}. On le dit intercepté, parce qu’aucune cuspide n’y "
                    "tombe : dans ce domaine, c’est donc avec l’expérience que vous apprenez à agir {style}. Le maître de ce signe, {planet} "
                    "({sign_loc}, maison {nth}), influence aussi cette maison.")
INTERCEPTED_TWO = ("Deux signes de plus se trouvent tout entiers dans cette maison : {sign1} et {sign2}. On les dit interceptés, parce "
                   "qu’aucune cuspide n’y tombe : leurs qualités ne s’ouvrent pas tout de suite dans ce domaine, mais avec l’expérience. Les "
                   "maîtres de ces signes, {planet1} ({sign_loc1}, maison {nth1}) et {planet2} ({sign_loc2}, maison {nth2}), influencent aussi "
                   "cette maison.")

# Planètes dans la maison
PLANETS_ONE = "Ici se trouve {planet} {loc}, qui apporte à ce domaine {gift}."
PLANETS_TWO = "Il y a ici deux planètes."
PLANETS_TWO_SAME = "Il y a ici deux planètes, toutes deux {loc}."
PLANETS_MANY = ("{count} planètes se sont réunies ici : c’est l’un des domaines les plus peuplés de votre thème, et une bonne part de vos "
                "forces y coule.")
PLANETS_MANY_SAME = "Toutes sont {loc}."
COUNT = {3: "Trois", 4: "Quatre", 5: "Cinq", 6: "Six", 7: "Sept", 8: "Huit", 9: "Neuf", 10: "Dix"}
ADDS_FIRST = "{Planet}{loc} apporte {gift}"
ADDS_NEXT = "{planet}{loc}, {gift}"

# Une maison vide, en bref ; les variantes alternent entre les maisons vides du thème
EMPTY = (
    "Il n’y a pas de planète ici : ce domaine vit plus calmement, et c’est son maître qui en raconte l’histoire.",
    "Il n’y a pas de planète ici : ce domaine s’ouvre peu à peu, avec l’expérience, et c’est le maître qui donne l’indice.",
    "Cette maison est vide, ce qui est courant dans n’importe quel thème : c’est le maître qui révèle son sujet.",
    "Sans planète, ce domaine devient rarement le centre des événements ; le maître montre vers où coule son énergie.",
)

RULER = "Son maître est {planet} {sign_loc}, en maison {nth}. {text}"
RULER_SAME = "Son maître est {planet}, ici même, en maison {nth}. {text}"
RULER_TRAD = "Son maître traditionnel est {planet} {sign_loc}, en maison {nth}. {text}"
RULER_TRAD_SAME = ("Son maître traditionnel est {planet} {sign_loc}, aussi en maison {nth} : le lien entre ces domaines est donc "
                   "particulièrement fort.")
RULER_FALLBACK = "L’énergie de cette maison va vers {area}."

# Le maître de la maison X est en maison Y : RULER_IN_HOUSE[X][Y]
RULER_IN_HOUSE = {
    1: {
        1: "Votre énergie revient vers vous : votre personnalité, votre corps et votre propre chemin sont l’un des grands thèmes de votre vie. "
           "Cela donne un sens fort de qui vous êtes ; remarquez seulement, de temps en temps, où l’indépendance devient solitude.",
        2: "Vous vous affirmez sans doute par ce que vous créez et possédez : vos compétences, l’argent, les choses. L’estime de soi se "
           "renforce quand vous vous appuyez sur vos propres ressources, et il est utile de voir que votre valeur n’est pas votre fortune.",
        3: "Vous vous trouvez souvent par les mots, l’apprentissage et les liens avec votre entourage. Une conversation, un texte ou une "
           "nouvelle compétence devient votre façon de dire au monde qui vous êtes.",
        4: "Votre personnalité pousse depuis vos racines : la maison, la famille et un refuge intérieur influencent beaucoup votre aisance dans "
           "le monde. Peut-être avez-vous remarqué que la force vient quand, chez vous, tout est à sa place.",
        5: "Vous vous ouvrez le plus pleinement par la création, le jeu et l’amour. Quand vous faites quelque chose de bon cœur, vous vous "
           "ressemblez davantage ; la joie peut donc être pour vous un vrai guide.",
        6: "Vous pouvez bien vous montrer par votre travail, votre savoir-faire et votre utilité. Le métier et le rythme quotidien façonnent "
           "votre personnalité, et il vaut la peine de veiller à ce que ce rythme laisse une place au soin de vous.",
        7: "Vous vous connaissez à travers les autres : le couple et les accords étroits semblent jouer un grand rôle dans votre vie. Votre "
           "ressource est l’art de s’entendre ; votre zone de croissance est de ne pas laisser aux autres le droit de décider qui vous devriez "
           "être.",
        8: "Votre chemin passe par la profondeur : les crises, l’intimité et le renouveau peuvent vous donner plus de force et de sagesse. Il "
           "est utile de voir que chaque fin fait de la place à une nouvelle étape.",
        9: "Vous grandissez par la recherche de sens, les études et les voyages. Il vous faut un horizon large, et plus votre image du monde "
           "s’élargit, plus votre confiance en lui grandit.",
        10: "Votre personnalité tend vers une vocation et un rôle visible. Les réussites comptent pour vous, et celles qui réjouissent le plus "
            "sont celles où vous vous reconnaissez, pas seulement celles qui répondent aux attentes d’autrui.",
        11: "Vous vous trouvez facilement parmi des esprits proches et dans les rêves d’avenir. L’amitié et les projets partagés vous donnent "
            "de la force, et la zone de croissance est de garder votre propre voix même dans l’équipe la plus proche.",
        12: "Une part de votre force peut être cachée : beaucoup de choses importantes se passent au-dedans, dans le silence et l’imagination. "
            "Il vaut la peine de vous donner du temps en solitaire, car c’est là que vient souvent la réponse à la question « qui suis-je ? ».",
    },
    2: {
        1: "Vos ressources sont très liées à vous : l’argent et les valeurs viennent souvent par votre initiative et vos talents. Il est utile "
           "de voir que vous gagnez mieux votre vie quand vous agissez à votre manière.",
        2: "Le thème des ressources se porte lui-même : vous savez créer votre stabilité et prendre soin de ce que vous avez bâti. C’est un "
           "grand appui ; ne confondez simplement pas la sécurité avec le refus de changer quoi que ce soit.",
        3: "Les ressources peuvent venir par les mots, le savoir et les contacts : enseignement, écriture, commerce, intermédiation. Vos idées "
           "et votre art d’expliquer ont une valeur réelle, et il vaut la peine de la reconnaître.",
        4: "Le sentiment de votre valeur est lié au foyer et à la famille : un bien, une affaire familiale ou simplement un endroit accueillant "
           "à vous. Peut-être avez-vous remarqué qu’une maison sûre compte plus pour vous que n’importe quelle somme.",
        5: "L’argent et les valeurs se mêlent à la création et à la joie : ce que vous adorez faire peut devenir une source de revenus. La zone "
           "de croissance est de distinguer la générosité du cœur et le risque pris pour l’émotion.",
        6: "Les ressources viennent surtout par le travail quotidien et le savoir-faire. Vous savez gagner votre vie avec application, et il est "
           "bon de se rappeler que la santé et le repos font aussi partie de votre capital.",
        7: "Vos ressources sont liées aux personnes avec qui vous vous associez : une affaire à deux, des clients ou le mariage peuvent beaucoup "
           "compter pour votre aisance. Veillez à ce que vos propres valeurs ne se perdent pas dans les accords d’argent.",
        8: "Votre argent devient souvent partagé : prêts, héritages, argent du couple ou confiance en affaires. Votre ressource est de savoir "
           "gérer les moyens des autres ; la zone de croissance est de garder des limites claires entre ce qui est à vous et ce qui est commun.",
        9: "Vos valeurs sont très liées à votre vision du monde, aux études et aux horizons lointains : la formation, les liens avec l’étranger "
           "ou l’enseignement peuvent rapporter. Votre impression d’avoir assez se mesure souvent plus en sens qu’en argent.",
        10: "Les ressources viennent surtout par votre carrière et votre réputation. Vous pouvez bien gagner votre vie par votre métier, et le "
            "revenu qui satisfait le plus est celui qui s’accorde avec vos valeurs.",
        11: "Les ressources sont liées aux amis, aux groupes et aux projets d’avenir : une équipe ou un cercle de connaissances peut soutenir "
            "votre aisance. Il vaut la peine d’investir dans ce qui rapproche vos rêves.",
        12: "Votre rapport à l’argent et aux valeurs a un côté silencieux, intérieur : les ressources peuvent venir par la création, l’aide aux "
            "autres ou un travail qui ne se voit pas. Il est utile de remarquer quand la générosité devient renoncement à soi.",
    },
    3: {
        1: "Votre esprit et vos mots font partie de votre image : on vous reconnaît souvent à votre façon de parler et de penser. C’est un don "
           "pour convaincre ; laissez simplement de la place pour écouter.",
        2: "Vos idées et vos connaissances veulent un usage pratique : vous savez faire d’une idée une ressource. Il est utile de voir "
           "lesquelles de vos connaissances valent déjà plus que vous ne le croyez.",
        3: "Le thème de la communication et de l’apprentissage se renforce : vous avez sans doute un don naturel pour parler, étudier et faire "
           "passer les messages. Le don est une curiosité vive ; la zone de croissance est de finir ce qui est commencé avant de vous "
           "passionner pour autre chose.",
        4: "Vos pensées et vos conversations sont très liées à la maison et à la famille : beaucoup d’échanges importants ont lieu entre les "
           "vôtres. Peut-être avez-vous remarqué que vous pensez mieux là où vous êtes chez vous.",
        5: "Les mots et l’esprit deviennent une façon de créer : vous savez raconter, jouer avec les mots et capter l’attention. Il vaut la "
           "peine de donner une scène à vos idées : l’écriture, l’enseignement ou simplement des histoires pour vos proches.",
        6: "Votre esprit se tourne vers le concret : l’analyse, l’organisation, le travail quotidien avec l’information. C’est un don pour être "
           "utile ; la zone de croissance est de ne pas ressasser les petits soucis.",
        7: "Vous semblez penser mieux dans le dialogue : les personnes avec qui vous parlez affinent vos idées. Votre ressource est l’art de "
           "s’accorder par les mots ; remarquez quand vous acceptez quelque chose seulement pour garder la paix.",
        8: "Votre esprit cherche la profondeur : les secrets, la psychologie, les conversations difficiles. Vous pouvez parler de ce que "
           "d’autres taisent, et ceux qui vous entourent sentent que vous les écoutez vraiment.",
        9: "Les pensées de tous les jours mènent aux grandes questions : de la conversation et de la lecture, vous passez à une vision du monde "
           "et à la philosophie. Le don est de savoir expliquer ce qui est compliqué ; confrontez vos conclusions à d’autres regards.",
        10: "Les mots et le savoir travaillent pour votre carrière : la communication, l’écriture, l’enseignement ou les médias peuvent devenir "
            "un appui professionnel. Votre voix a du poids quand vos propres convictions la portent.",
        11: "Vos pensées et vos conversations sont liées aux amis et aux groupes : vous trouvez facilement des esprits proches et vous échangez "
            "des idées en cercle. Il est utile de voir quelles conversations vous rapprochent de votre propre avenir.",
        12: "Une grande part de votre pensée se passe au-dedans : l’imagination, les rêves, la réflexion silencieuse. Les mots viennent de très "
            "loin, et écrire ou tenir un journal peut vous aider à vous entendre.",
    },
    4: {
        1: "La famille et les racines se voient dans votre personnalité : vous semblez porter votre maison avec vous, et les gens le sentent "
           "souvent dans votre façon d’être. Il est utile de voir quels traits familiaux vous choisissez, et lesquels vous vivez par habitude.",
        2: "Le foyer et la famille sont très liés à vos ressources : un bien, le soutien des vôtres ou un logement à vous donnent un sentiment "
           "de stabilité. Il vaut la peine d’investir dans un lieu où vous trouvez une vraie paix.",
        3: "La vie à la maison se mêle à la conversation, à l’apprentissage et aux plus proches : la fratrie, le voisinage et la parenté y "
           "jouent un rôle visible. Il se peut bien que votre maison soit toujours pleine de discussions, de livres et de visites.",
        4: "Le thème du foyer se porte lui-même, et il est fort : vos racines vous donnent un appui profond. Il vaut la peine de prendre soin de "
           "votre refuge, car c’est là que vous puisez la force pour tout le reste.",
        5: "La maison peut être pour vous un lieu de joie, de création et d’enfance. La force vient surtout quand, chez vous, on peut jouer, "
           "créer et aimer, et pas seulement remplir ses devoirs.",
        6: "La vie à la maison est liée au travail quotidien et au soin : votre logement peut être à la fois un lieu de travail et un espace de "
           "bonnes habitudes. Remarquez quand le soin de tous laisse peu de place au soin de vous.",
        7: "Votre sentiment d’être chez vous est lié à la vie à deux : une personne proche devient souvent votre refuge. Votre ressource est de "
           "savoir créer un bien-être partagé ; la zone de croissance est de ne pas chercher en l’autre tout votre appui.",
        8: "Vos racines peuvent avoir une histoire profonde et difficile : des secrets de famille, des héritages ou des pertes agissent sur votre "
           "sentiment d’être chez vous. Travailler ce passé peut devenir une source de grande force.",
        9: "Votre sentiment d’être chez vous est lié aux horizons lointains : un autre pays, une autre culture ou votre propre vision du monde "
           "peuvent devenir un vrai refuge. Remarquez où vous êtes chez vous, même loin de l’endroit où vous avez grandi.",
        10: "Le foyer et la carrière sont très mêlés : la famille peut influencer le choix de votre vocation, et vos réussites, votre sentiment "
            "d’appui. Il vaut la peine de trouver un équilibre, pour qu’un domaine ne prenne pas toute la force de l’autre.",
        11: "Les amis et les esprits proches peuvent devenir pour vous une seconde famille. Le foyer, pour vous, est là où l’on partage des "
            "valeurs et des rêves, et ce cercle mérite d’être apprécié.",
        12: "Vos racines ont un côté silencieux et caché : des sentiments et des histoires de famille dont on ne parle pas toujours. Le temps en "
            "solitaire, la mémoire et le travail intérieur aident à trouver un appui profond et solide.",
    },
    5: {
        1: "La création et la joie font partie de votre personnalité : on remarque votre vitalité et votre goût du jeu. Vous vous ouvrez mieux "
           "quand vous vous permettez d’exister au grand jour, et pour cela, nul besoin d’attendre une grande occasion.",
        2: "La création et le plaisir peuvent devenir une ressource : une passion qui rapporte, ou l’art de savourer les choses simples. "
           "Remarquez quand une dépense de plaisir vous comble vraiment, et quand elle ne fait que vous distraire.",
        3: "La joie vient souvent par les mots, l’apprentissage et la conversation : des histoires, des lettres, des jeux d’esprit. Votre "
           "créativité sort peut-être plus facilement par l’écriture ou en parlant avec vos proches.",
        4: "La création et la joie sont très liées à la maison : les enfants, les fêtes de famille ou un atelier accueillant chez vous. Il vous "
           "est sans doute plus facile de créer là où règne la sécurité.",
        5: "La création et la joie tiennent une place très visible dans votre vie : il vous faut de l’espace pour le jeu, l’amour et "
           "l’expression. Ce don mérite d’être nourri régulièrement, et pas seulement quand il reste du temps.",
        6: "Votre créativité veut devenir un savoir-faire : vous pouvez changer l’inspiration en compétence de tous les jours. La zone de "
           "croissance est de ne pas faire de ce que vous aimez un devoir de plus, et d’y garder une place pour le jeu.",
        7: "La joie et la création fleurissent à deux : l’amour, un projet commun ou une alliance créative peuvent vous inspirer plus que tout. "
           "Remarquez quand vous créez pour vous, et quand c’est pour plaire à l’autre.",
        8: "Votre création et votre amour ont de la profondeur et de la force : vous pouvez y mettre tout votre cœur. Vos passions peuvent être "
           "intenses, et cette intensité devient une ressource quand elle laisse une place à la confiance et à la légèreté.",
        9: "La joie est liée aux horizons larges : les voyages, les études, les cultures et les idées nouvelles donnent envie de créer. "
           "Peut-être avez-vous remarqué que vous tombez sous le charme de ce qui agrandit votre monde.",
        10: "La création peut faire partie de votre vocation : ce que vous faites de bon cœur peut être reconnu. Il vaut la peine de garder dans "
            "votre métier la joie qui vous y a mené un jour.",
        11: "La joie vient par les amis et les groupes : création, jeux et fêtes avec des esprits proches. Les amis peuvent devenir à la fois le "
            "public et les coauteurs de vos projets, et ce cercle mérite d’être apprécié.",
        12: "Votre créativité a un côté silencieux et intérieur : l’imagination, les rêves et les heures en solitaire donnent souvent vie à vos "
            "meilleures idées. Offrez-vous du temps pour créer sans public, rien que pour vous.",
    },
    6: {
        1: "Le travail quotidien et le soin du corps se voient dans votre image : on peut voir en vous quelqu’un qui fait avancer les choses. "
           "Votre forme dépend beaucoup du rythme de la journée ; il vaut donc la peine de lui donner une allure qui vous va.",
        2: "Le travail et les ressources sont très liés : vous pouvez gagner votre vie avec application et savoir-faire. Rappelez-vous que la "
           "santé aussi est une ressource, et investissez-y autant que dans votre travail.",
        3: "Votre travail quotidien est lié aux mots et aux contacts : correspondance, apprentissage, déplacements, échange d’informations. Vous "
           "travaillez peut-être mieux quand la routine laisse une place au mouvement et aux conversations nouvelles.",
        4: "Le travail et la maison sont très mêlés : travail à distance, affaire familiale ou soin des proches. La zone de croissance est de "
           "séparer le temps de travail du temps de la maison, pour que le foyer reste un lieu de repos.",
        5: "Les tâches de tous les jours réussissent mieux quand il y a de la joie et de la création. Il vous faut un travail où jouer et "
           "inventer, et pas seulement suivre des consignes.",
        6: "Le thème du travail et du soin de vous se renforce : vous savez construire de bonnes habitudes. Ce don vous porte quand la routine "
           "laisse une place au repos, et pas seulement aux devoirs.",
        7: "Votre travail est souvent lié à d’autres personnes : associés, collègues, clients. Vous pouvez bien travailler à deux ; remarquez "
           "quand l’aide apportée à quelqu’un prend la force de vos propres tâches.",
        8: "Le travail quotidien peut toucher des sujets profonds : psychologie, finances, gestion de crise. Votre corps peut ressentir fortement "
           "le stress ; prenez donc la récupération aussi au sérieux que le travail.",
        9: "Votre travail cherche un sens et un horizon large : études, enseignement, liens avec l’étranger. Il vous importe de comprendre "
           "pourquoi vous faites ce que vous faites, et cette compréhension donne de la force au quotidien.",
        10: "Le travail de chaque jour mène à une carrière : votre application et votre savoir-faire peuvent devenir visibles. Veillez "
            "simplement à ce que l’ambition ne vole pas à votre corps son temps de repos.",
        11: "Votre travail est lié aux équipes et aux groupes : projets communs, bénévolat, collègues proches d’esprit. Cherchez un cercle où le "
            "travail de chaque jour rapproche un rêve partagé.",
        12: "Votre travail a souvent un côté silencieux : dans les coulisses, dans un rôle de soutien ou là où il faut de la compassion. Il vaut "
            "la peine d’écouter votre corps, car il peut vous dire tout bas quand une pause est nécessaire.",
    },
    7: {
        1: "La vie à deux est très liée à votre personnalité : les relations façonnent nettement votre façon de vous montrer. Vous pouvez mettre "
           "beaucoup d’initiative dans un couple ; laissez aussi de la place à la voix de l’autre.",
        2: "Les relations sont liées aux ressources et aux valeurs : argent commun, soutien mutuel, regards proches sur ce qui compte. Vous "
           "trouvez sans doute plus de sécurité auprès de quelqu’un qui partage vos valeurs.",
        3: "Vos relations vivent de conversation : il vous importe que la personne proche soit intéressante à écouter, et qu’on puisse penser "
           "ensemble. Une rencontre peut se faire dans le voisinage, pendant les études ou en voyage.",
        4: "Les relations sont très liées au foyer et à la famille : la personne aimée devient souvent une part de vos racines. On peut bâtir à "
           "deux un vrai refuge ; remarquez quels modèles familiaux vous apportez dans la relation.",
        5: "La vie à deux s’épanouit quand il y a de la joie, du jeu et du romantisme. Il vous importe qu’une relation garde, avec les années, sa "
           "légèreté et son étincelle créative.",
        6: "Les relations sont liées au quotidien et au travail commun : la personne proche peut aussi être collègue, et le soin peut être le "
           "langage ordinaire de l’amour. Remarquez quand l’aide devient un devoir qu’on ne vous rend pas.",
        7: "Le thème du couple se porte lui-même, et il est fort : les relations tiennent une place visible dans votre vie. Vous savez prendre "
           "soin de la personne à vos côtés, et la zone de croissance est de garder votre propre voix dans toute relation.",
        8: "La vie à deux cherche la profondeur : les relations peuvent vous changer, et elles touchent la confiance, les ressources partagées et "
           "l’intimité. Cette profondeur devient une ressource quand chacun a droit à ses propres limites.",
        9: "Les relations sont liées aux horizons lointains : la personne proche peut venir d’une autre culture ou d’un autre pays, ou partager "
           "votre quête de sens. Il vous importe de grandir à deux et de voir le monde plus large à ses côtés.",
        10: "La vie à deux est liée à votre carrière et à la vie publique : les relations peuvent influencer votre réputation, et les "
            "associations professionnelles peuvent très bien réussir. Veillez à ce que le couple garde un espace privé.",
        11: "Les relations naissent souvent de l’amitié : l’amour peut devenir une grande amitié, et le couple, une part d’un cercle plus large. "
            "La liberté et les rêves partagés comptent pour vous, et c’est une bonne base.",
        12: "La vie à deux a un côté silencieux et caché : beaucoup de choses se passent sans mots, au niveau du sentiment. Vous pouvez ressentir "
            "une compassion profonde pour l’autre ; remarquez où elle devient renoncement à soi.",
    },
    8: {
        1: "La profondeur et la force de renouveau se voient dans votre personnalité : on peut sentir en vous de l’intensité et de la "
           "perspicacité. Les changements vécus semblent vous façonner plus visiblement que bien d’autres personnes.",
        2: "Les ressources partagées sont liées aux vôtres : l’argent du couple, un héritage ou des prêts peuvent compter pour votre aisance. "
           "Vous savez gérer les moyens avec habileté ; gardez des limites claires entre ce qui est à vous et ce qui est commun.",
        3: "Les sujets profonds prennent vie dans les mots : vous pouvez dire et écrire ce que d’autres évitent. La psychologie, la recherche ou "
           "les conversations après lesquelles quelque chose change dans la vie peuvent vous attirer.",
        4: "Le thème de la profondeur est lié à la famille et aux racines : un héritage, des secrets de famille ou l’expérience d’une perte "
           "peuvent faire partie de votre histoire. Travailler ce passé peut donner un appui intérieur profond.",
        5: "La passion et la profondeur se voient dans la création et en amour : vous pouvez vous donner entièrement à ce qui vous passionne. "
           "Remarquez quand l’intensité inspire, et quand elle commence à épuiser.",
        6: "Les sujets profonds touchent votre travail quotidien : recherche, finances, psychologie, gestion de crise. Votre corps répond souvent "
           "avec sensibilité aux changements intérieurs ; soignez donc une récupération douce.",
        7: "La profondeur et la confiance se vivent à deux : les relations proches deviennent le lieu principal de vos changements. Votre "
           "ressource est la capacité d’une vraie intimité ; la zone de croissance est de rester vous tout en faisant confiance à l’autre.",
        8: "Le thème de la profondeur se concentre en lui-même : vous savez traverser les crises et vous renouveler. Ce don fonctionne mieux "
           "quand vous vous permettez non seulement de supporter le changement, mais aussi de vous reposer après.",
        9: "Les expériences profondes mènent à la recherche de sens : une crise peut vous pousser vers une nouvelle vision du monde. La "
           "philosophie, les pratiques spirituelles ou les voyages lointains qui changent le regard vous attirent.",
        10: "La profondeur est liée à votre vocation : la gestion de crise, les finances, la psychologie ou l’exercice du pouvoir peuvent faire "
            "partie de votre carrière. Vous savez prendre des responsabilités dans les moments difficiles, et cette force mérite d’être "
            "reconnue.",
        11: "Le thème de la profondeur touche l’amitié et les groupes : les ressources communes d’une équipe ou des liens profonds avec des "
            "esprits proches. Remarquez quelles amitiés vous portent pendant les changements, et appréciez-les.",
        12: "La profondeur a un côté silencieux : beaucoup de changements se font au-dedans, sans témoins. Le temps en solitaire, les rêves et le "
            "travail intérieur peuvent aider à vivre les pertes et à vous renouveler.",
    },
    9: {
        1: "La recherche de sens se voit dans votre personnalité : on peut sentir en vous de l’ouverture, de la foi et une soif de nouveauté. "
           "Votre vision peut inspirer les autres ; laissez aussi de la place à leur vérité.",
        2: "Votre vision du monde est liée aux valeurs et aux ressources : la formation, l’enseignement ou les liens avec l’étranger peuvent "
           "rapporter. Peut-être avez-vous remarqué que l’argent compte plus pour vous quand il ouvre de nouveaux horizons.",
        3: "Les grandes idées viennent par la conversation de tous les jours, la lecture et les petits voyages. Vous savez expliquer simplement "
           "ce qui est compliqué, et cette capacité mérite d’être développée.",
        4: "Votre vision du monde est très liée à votre famille : les valeurs, la foi ou les traditions de la maison semblent avoir beaucoup "
           "marqué votre regard. Il est utile de voir quelles convictions viennent des vôtres, et lesquelles vous avez trouvées par vous-même.",
        5: "La recherche de sens se voit dans la création, le jeu et l’amour : les cultures et les idées nouvelles peuvent vous inspirer. La plus "
           "grande joie vient peut-être avec des voyages et des études qui vous prennent comme un jeu.",
        6: "Votre vision du monde veut se traduire en pratique : vous savez faire des idées un travail de tous les jours. Il vous importe que le "
           "travail ait un sens, et que les études servent à quelque chose.",
        7: "Vous trouvez souvent le sens à deux : la personne proche peut vous apprendre beaucoup, voyager avec vous ou venir d’une autre "
           "culture. Remarquez où un regard partagé sur le monde unit, et où il vaut la peine de garder le vôtre.",
        8: "Votre vision du monde cherche la profondeur : les secrets, la psychologie, les pratiques spirituelles. Vous pouvez trouver du sens "
           "même dans une crise, et ce sont peut-être les crises qui ont le plus changé votre regard.",
        9: "Le thème du sens se renforce : les études, les voyages et une philosophie à vous tiennent une place visible dans votre vie. Ce don "
           "fleurit quand vous gardez vos convictions ouvertes à l’expérience nouvelle.",
        10: "Votre vision du monde mène à une vocation : l’enseignement, la science, le droit, l’édition ou le travail international peuvent "
            "devenir une carrière. Un rôle professionnel vous comble davantage quand il a un sens plus profond.",
        11: "La recherche de sens est liée aux amis et aux groupes : des esprits proches partagent vos idées et vos rêves. Vous savez réunir les "
            "gens autour d’une idée, et un cercle où l’on pense librement mérite d’être apprécié.",
        12: "Votre vision du monde a un côté silencieux et intérieur : la quête spirituelle, la méditation, les rêves et la réflexion solitaire. "
            "Vos réponses les plus importantes viennent peut-être non dans les débats, mais dans le silence.",
    },
    10: {
        1: "Votre vocation est très liée à votre personnalité : votre façon de vous montrer peut devenir elle-même votre travail. Vous pouvez "
           "guider les autres ; remarquez où le rôle professionnel prend votre place, celle de vos sentiments, de vos désirs et de votre "
           "repos.",
        2: "Votre carrière est liée aux ressources et aux valeurs : les finances, le travail concret ou vos propres compétences peuvent devenir "
           "l’appui de votre métier. Il vous importe que le travail donne de la stabilité et s’accorde avec vos valeurs.",
        3: "Votre vocation est liée aux mots et aux contacts : communication, enseignement, écriture, médias ou commerce. Votre voix peut devenir "
           "un outil professionnel, et elle mérite d’être travaillée.",
        4: "La carrière et la maison sont très mêlées : affaire familiale, travail à domicile, ou métier lié au logement et au soin. Cherchez un "
           "équilibre où les réussites ne vous privent pas de refuge.",
        5: "Votre vocation est liée à la création, au jeu et à la joie : l’art, le travail avec les enfants, le spectacle ou tout ce qui se fait "
           "de bon cœur. La plus belle reconnaissance viendra probablement de ce que vous faites avec plaisir.",
        6: "Votre carrière se construit par le savoir-faire quotidien et l’utilité : vous pouvez grandir dans votre métier grâce à votre "
           "application. Rappelez-vous que la santé est la base de toute réussite.",
        7: "Votre vocation est liée aux autres : associations, conseil, travail avec des clients. Une carrière à plusieurs réussit souvent mieux ; "
           "remarquez quels buts sont les vôtres, et lesquels sont ceux de l’autre.",
        8: "Votre carrière touche des sujets profonds : finances, psychologie, recherche, gestion de crise ou moyens confiés par d’autres. Vous "
           "pouvez prendre des responsabilités là où d’autres hésitent, et cette force peut devenir un appui professionnel.",
        9: "Votre vocation est liée aux horizons larges : la formation, la science, le droit, les voyages ou les liens internationaux. Il vous "
           "importe que votre parcours ait un sens et agrandisse votre image du monde.",
        10: "Le thème de la vocation se porte lui-même, et il est fort : votre carrière et votre place dans le monde comptent beaucoup dans votre "
            "vie. Vous savez bâtir à long terme, et la zone de croissance est de vous rappeler que votre valeur ne se réduit pas à un poste.",
        11: "Votre carrière est liée aux équipes, aux groupes et à l’avenir : travail social, réseaux, idées nouvelles. Les amis et les esprits "
            "proches peuvent ouvrir des portes professionnelles, et ce cercle mérite d’être apprécié.",
        12: "Votre vocation a un côté silencieux : travail en coulisses, métiers du soutien, de la création ou de la vie spirituelle. Ce que vous "
            "apportez de plus grand au monde ne se voit peut-être pas de l’extérieur, et n’en a pas moins de valeur.",
    },
    11: {
        1: "L’amitié et les rêves d’avenir se voient dans votre personnalité : on peut voir en vous une personne de groupe et d’idées nouvelles. "
           "Vous trouvez facilement des esprits proches ; gardez parmi eux votre propre chemin.",
        2: "Vos rêves sont liés aux ressources : les amis et les groupes peuvent soutenir votre aisance, et l’argent peut rapprocher l’avenir que "
           "vous voulez. Il vaut la peine d’investir dans ce qui répond à vos vraies valeurs.",
        3: "Vos amitiés vivent de conversation : les amis viennent souvent du voisinage, de l’école ou des études. Vous savez relier les gens par "
           "les mots, et les idées communes naissent d’un échange vivant.",
        4: "Les amis et la famille peuvent se mêler : des parents deviennent des amis, et des amis, une part du foyer. Remarquez comment vos rêves "
           "se lient au désir d’un refuge sûr.",
        5: "L’amitié est liée à la joie, au jeu et à la création : fêtes, passions et projets créatifs en bonne compagnie. C’est peut-être entre "
           "amis que vous vous montrez le plus facilement.",
        6: "Les amis viennent souvent par le travail et les tâches partagées : des collègues peuvent devenir des esprits proches. Le travail de "
           "chaque jour peut rapprocher vos rêves ; gardez aussi du temps pour la simple compagnie.",
        7: "L’amitié et la vie à deux sont très liées : l’amour peut être une grande amitié, et les amis peuvent vous mener à des relations "
           "importantes. Veillez à ce que le couple laisse une place à votre propre cercle.",
        8: "L’amitié cherche la profondeur : vous tenez à quelques vraies amitiés avec qui traverser les changements. Ces liens peuvent devenir "
           "un appui dans les temps difficiles.",
        9: "Vos amitiés sont liées aux horizons larges : des esprits proches d’autres pays, des groupes unis par une idée ou un cercle d’études. "
           "Vous trouvez les vôtres là où l’on partage votre quête de sens.",
        10: "Les rêves et l’amitié travaillent pour votre vocation : les liens avec un groupe peuvent ouvrir des occasions professionnelles. Votre "
            "carrière semble vous combler davantage quand elle sert un but commun.",
        11: "L’amitié et les rêves d’avenir comptent énormément pour vous : les groupes et les esprits proches tiennent une place visible dans "
            "votre vie. Vous savez réunir les gens, et la zone de croissance est de rester vous, même dans le cercle le plus proche.",
        12: "Vos rêves et vos amitiés ont un côté silencieux : certains liens importants ne se voient pas de l’extérieur, et vos rêves peuvent "
            "être intimes. Remarquez quels désirs vous gardez pour vous, et faites-leur peu à peu une place dans votre vie.",
    },
    12: {
        1: "Votre monde intérieur agit beaucoup sur votre personnalité : on peut sentir en vous de la sensibilité et de la profondeur, même quand "
           "vous vous taisez. Vous captez finement l’humeur des autres, et il vaut la peine de protéger vos propres limites.",
        2: "Votre monde intérieur est lié aux ressources : la création, l’aide aux autres ou le travail spirituel peuvent donner du sens, et aussi "
           "un revenu. Remarquez quand la générosité devient excessive.",
        3: "Votre vie intérieure sort en pensées et en mots : l’imagination, l’écriture, un journal ou la poésie. Il est peut-être plus facile "
           "pour vous de dire le plus important sur le papier qu’à voix haute.",
        4: "Votre monde intérieur est très lié à la maison et à la famille : votre logement peut être votre lieu de silence et de récupération. "
           "Remarquez les sentiments et les histoires de famille qui agissent sur vous sans mots.",
        5: "Une profondeur silencieuse se voit dans votre création : l’imagination et l’inspiration peuvent sembler venir de nulle part. Vous "
           "pouvez créer avec un sentiment profond, et cette création mérite un espace.",
        6: "Votre monde intérieur est lié au travail quotidien : le service, l’aide aux autres, le travail qui demande de la compassion. Votre "
           "corps répond souvent avec sensibilité à la fatigue ; les pauses et le repos comptent donc particulièrement pour vous.",
        7: "Votre monde intérieur s’ouvre davantage à deux : beaucoup de choses, dans une relation, se passent sans mots. Vous pouvez ressentir "
           "une compassion profonde pour l’autre, et la zone de croissance est de ne pas vous y dissoudre.",
        8: "Le silence et la profondeur se rejoignent : la psychologie, les secrets et le travail avec l’inconscient peuvent vous attirer. Les "
           "rêves et l’intuition semblent vous dire plus qu’il n’y paraît.",
        9: "Votre monde intérieur mène à la recherche de sens : pratiques spirituelles, voyages vers des lieux particuliers ou philosophie. Vos "
           "réponses les plus profondes viennent peut-être quand vous vous accordez un tête-à-tête avec les grandes questions.",
        10: "Votre monde intérieur est lié à votre vocation : les métiers de la création, du soutien ou de la vie spirituelle peuvent devenir "
            "votre travail. Vous pouvez apporter au monde de la finesse et de la compassion, et c’est une grande force.",
        11: "Le silence est lié aux groupes : la solidarité, les groupes de soutien ou un cercle d’amis avec qui l’on peut se taire. Appréciez les "
            "personnes auprès de qui votre monde intérieur est en sécurité.",
        12: "Le thème du monde intérieur se concentre en lui-même : la solitude, l’imagination et la compassion tiennent une place visible dans "
            "votre vie. Ce don vous porte quand vous prenez du temps pour le silence sans oublier de revenir au monde.",
    },
}

# « Ce qui aide »
STEP_CUSP = "{sign} sur la cuspide"
STEP_PLANET = "{Planet} en maison {nth}"
STEP_RULER = "Maître en maison {nth}"
# Selon la maison où se trouve le maître : comment soutenir ce domaine à travers celui où mène le maître
RULER_STEP = {
    1: "développez ce domaine par votre propre initiative : prenez-le en main, sans attendre qu’on vous le propose.",
    2: "soutenez ce domaine par une base matérielle : les revenus et les compétences qui rapportent sont ici ses meilleurs alliés.",
    3: "développez ce domaine par l’apprentissage et la conversation : cours, livres, échanges d’idées avec vos proches.",
    4: "soutenez ce domaine par le foyer et la famille : ici, l’important se décide souvent entre les vôtres.",
    5: "vivez ce domaine avec création et joie : plus il y a de jeu, plus il s’ouvre facilement.",
    6: "construisez ce domaine par des habitudes quotidiennes : ici, les petits pas réguliers obtiennent plus que tout le reste.",
    7: "développez ce domaine à deux : cherchez une personne alliée avec qui avancer.",
    8: "approfondissez ce domaine par la confiance et des conversations honnêtes : la psychologie et l’ouverture au changement aident ici.",
    9: "élargissez ce domaine par les études et les voyages : ici, un savoir nouveau ouvre des occasions nouvelles.",
    10: "développez ce domaine par votre métier et votre réputation : investissez dans votre progression professionnelle.",
    11: "développez ce domaine par les amis et les groupes : ici, les esprits proches ouvrent des portes.",
    12: "soutenez ce domaine par le silence et le travail intérieur : un journal, les rêves, du temps en solitaire.",
}

# « Pourquoi ? »
WHY_INTERCEPTED = "Signe intercepté (tout entier dans la maison) : {sign}"
WHY_EMPTY = "Aucune des 10 planètes n’est dans cette maison"
RULE = ("une maison va de sa cuspide à la cuspide de la suivante ; le signe de la cuspide donne le ton, et le maître de ce signe montre où mène "
        "le domaine")
