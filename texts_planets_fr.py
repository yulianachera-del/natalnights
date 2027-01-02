"""« Planètes en signes et en maisons » en français (étape 4 de la version française, parties 2 et 4, 02.01.2027).

Les mêmes parties que texts_planets_es / texts_planets_en : la planète en signe (PLANET_IN — Mercure…Saturne et le Nœud Nord ;
pour Uranus, Neptune, Pluton, Chiron et Lilith — ce qu’est le point, plus le style du signe), la maison (HOUSE_IN —
Mercure…Pluton ; pour les autres points — le domaine de la maison), la dignité, le mouvement rétrograde, l’aspect le plus
serré, les maisons gouvernées et le pas concret (HOUSE_STEP, utilisé aussi par « Bases du thème »). Clés ukrainiennes :
planètes par attribut (« mercury »), signes « Ari »…, maisons 1–12. « vous », sans accord de genre sur la personne qui lit.
"""

TITLE = "Planètes en signes et en maisons"
INTRO = ("Le signe décrit la façon dont agit une planète : son style. La maison montre dans quelle partie de la vie elle agit "
         "surtout. Lisez-les ensemble : la même planète se montre autrement d’un signe et d’une maison à l’autre.")

NAME = {"mercury": "Mercure", "venus": "Vénus", "mars": "Mars", "jupiter": "Jupiter", "saturn": "Saturne",
        "uranus": "Uranus", "neptune": "Neptune", "pluto": "Pluton", "mean_north_lunar_node": "Nœud Nord",
        "chiron": "Chiron", "mean_lilith": "Lilith"}
ITEM_TITLE = "{name} {loc}"
ITEM_TITLE_HOUSE = "{name} {loc}, maison {nth}"

ABOUT = {
    "uranus": "Uranus est le besoin de liberté, de renouveau et du droit d’être soi, même quand cela sort de l’ordinaire.",
    "neptune": "Neptune, c’est l’imagination, la compassion et une sensibilité fine à ce qui ne se mesure pas.",
    "pluto": "Pluton est la force profonde et la capacité de se renouveler après les changements les plus difficiles.",
    "chiron": "Chiron est un point sensible dont la douleur, avec le temps, peut devenir une source de sagesse et de compassion.",
    "mean_lilith": "Lilith (la Lune noire) parle de désirs et de parts de vous que vous avez peut-être pris l’habitude de cacher.",
}
SIGN_LINE = "{Loc}, cette énergie se montre {style}."
GENERATIONAL_NOTE = ("Cette planète reste longtemps dans un même signe : le signe décrit donc votre génération plus que vous, et c’est la "
                     "maison qui porte le sens personnel.")
RETRO_NOTE = ("La planète est rétrograde : son énergie se tourne davantage vers le dedans ; vous revenez souvent à ces thèmes et vous les "
              "repensez à votre rythme.")

# La maison : « En maison 3, … » + HOUSE_IN ; pour le Nœud Nord, Chiron et Lilith — HOUSE_AREA
HOUSE_LINE = "En maison {nth}, {text}"
HOUSE_AREA_LINE = "La maison {nth} oriente cela vers {area}."

# L’aspect le plus serré (orbe jusqu’à 6°)
TIGHT_LINE = "Dans votre thème, l’aspect le plus serré {whose} est {a} {label} avec {other} (orbe {orb}°) : {tail}."
WHOSE = {"mean_north_lunar_node": "du Nœud Nord"}              # les autres : « de » + NAME
ARTICLE = {"conjunction": "une", "opposition": "une"}          # les autres : « un »
TIGHT_TAIL = {"conj": "les deux énergies agissent comme une seule",
              "soft": "vous avez là un appui naturel sur lequel compter",
              "hard": "ce thème se vit avec tension et grandit par des décisions conscientes"}
RULES_ONE = ("{planet} gouverne aussi votre maison {nth} ({topic}) : ce domaine dépend donc, lui aussi, de l’état de cette planète.")
RULES_MANY = ("{planet} gouverne aussi vos maisons {houses} : ces domaines dépendent donc, eux aussi, de l’état de cette planète.")
RULES_TRADITION = "maîtrise traditionnelle"
PRACTICE = "En pratique : {step}."

# Le Nœud Nord, Chiron et Lilith : la scène de la maison + un pas
POINT_LIFE = {
    "mean_north_lunar_node": "vous grandissez surtout {scene} : les pas nouveaux y semblent étranges, mais ils vous font avancer",
    "chiron": "le point sensible est touché le plus souvent {scene}, et c’est là aussi que votre expérience aide ensuite le plus les "
              "autres",
    "mean_lilith": "la force cachée se remarque le plus facilement {scene} : vous y voulez plus que ce qui « se fait »",
}
POINT_STEP = {
    "mean_north_lunar_node": "dans ce domaine, faites chaque fois un pas qui ne vous est pas habituel, même si une vieille habitude tire en "
                             "arrière",
    "chiron": "parlez de ce qui vous fait mal dans ce domaine avec des personnes de confiance, au lieu de le supporter en silence",
    "mean_lilith": "remarquez ici les désirs qui vous font honte, et demandez-vous quel besoin réel ils portent",
}

# Une planète en signe
PLANET_IN = {
    "mercury": {
        "Ari": "Vous pensez vite et vous parlez sans détour : les décisions viennent en un instant, et la discussion vous enflamme. "
               "Laissez parfois à une idée quelques minutes pour rattraper vos mots ; votre franchise n’en sera que plus "
               "convaincante.",
        "Tau": "Vous pensez sans hâte et à fond. Il vous faut du temps pour tout peser, mais vos conclusions sont pratiques et fiables. "
               "Votre rythme de pensée n’est pas de la lenteur, c’est de la profondeur.",
        "Gem": "Vous avez un esprit vif et curieux : vous apprenez facilement, vous passez d’un sujet à l’autre, vous aimez la "
               "conversation et les nouvelles. Ayez un endroit où garder vos idées, pour que de leur nombre naisse quelque chose "
               "d’entier.",
        "Can": "Vous pensez avec le cœur et vous vous souvenez de ce qui vous a touché l’âme. Vos mots sont chaleureux et vivants, et "
               "l’humeur colore vos jugements. Remarquez quand l’inquiétude nourrit vos pensées, et donnez-vous alors le temps de "
               "vous apaiser.",
        "Leo": "Vous parlez avec assurance et couleur, et vous savez raconter de façon qu’on vous écoute. Laissez aussi, dans la "
               "conversation, de la place aux histoires des autres : votre voix n’y perdra rien.",
        "Vir": "Vous avez un esprit précis et analytique : vous remarquez les détails et vous expliquez simplement ce qui est compliqué. "
               "Veillez à ce que l’œil pour les erreurs ne tourne pas à l’inquiétude : tout n’a pas besoin d’être réparé.",
        "Lib": "Vous pesez le pour et le contre et vous cherchez une solution juste ; vous parlez avec tact et vous négociez bien. Quand "
               "un choix est difficile, demandez-vous non pas « qu’est-ce qui est correct ? », mais « qu’est-ce qui me fera du bien ? ».",
        "Sco": "Votre esprit est pénétrant : vous voyez les motifs cachés, vous savez garder un secret, et vos mots touchent juste. Cette "
               "profondeur aide les autres quand vous la partagez avec chaleur.",
        "Sag": "Vous pensez en grand, vous aimez les idées vastes, les études et les voyages ; vous parlez franchement et vous inspirez. "
               "Descendez parfois du tableau d’ensemble vers les détails : il y a là aussi des découvertes.",
        "Cap": "Vous pensez avec sobriété et méthode, vous aimez le concret et vous planifiez à l’avance ; vos mots ont donc du poids. "
               "Permettez-vous aussi des conversations légères et sans but : elles nourrissent l’esprit.",
        "Aqu": "Vous pensez de façon originale et indépendante ; la nouveauté et l’insolite vous attirent, et votre propre vérité compte "
               "plus que n’importe quelle autorité. Partagez vos idées de façon que les autres puissent suivre votre pensée.",
        "Pis": "Vous pensez en images et en sentiments ; vous avez une imagination riche et une bonne intuition. Notez l’important et "
               "vérifiez les faits : votre sensibilité devient alors un outil précis.",
    },
    "venus": {
        "Ari": "Vous tombez vite en amour et vous aimez conquérir ; dans une relation, il vous faut de l’étincelle et de l’honnêteté. "
               "Voyez ce qui vient après le premier élan : une autre joie y commence, plus profonde.",
        "Tau": "Vous aimez fidèlement et avec le corps, par le toucher, le confort, la bonne table et les cadeaux ; la stabilité et la "
               "beauté comptent pour vous. Cette fidélité est un don tant qu’elle ne devient pas une peur du changement.",
        "Gem": "En amour, la conversation compte avant tout : les personnes intelligentes et spirituelles vous attirent. Remarquez que, "
               "outre un échange passionnant, il vous faut aussi du silence et de la chaleur à vos côtés.",
        "Can": "Vous aimez avec tendresse et attention ; il vous faut de la proximité et un sentiment de famille, et les blessures durent "
               "longtemps. Il vaut la peine d’apprendre à dire ce que vous ressentez avant que cela ne pèse trop.",
        "Leo": "Vous aimez généreusement et avec panache ; il vous faut admirer l’autre et sentir sa fierté d’être avec vous. "
               "Rappelez-vous que l’amour se montre aussi dans les petites choses que personne ne voit.",
        "Vir": "Vous montrez l’amour par l’attention et les actes plus que par les grands mots, et vous pouvez exiger beaucoup de vous et "
               "des autres. Laissez-vous aimer non pour votre utilité, mais simplement ainsi.",
        "Lib": "La vie à deux est votre élément : vous aimez l’harmonie, les belles manières et la beauté, et vous savez plaire. Remarquez "
               "où vous vous oubliez pour garder la paix, car la vraie harmonie repose sur l’honnêteté des deux.",
        "Sco": "Vous aimez en profondeur et jamais à moitié ; il vous faut une confiance totale, et une trahison se pardonne très "
               "difficilement. Cette force de sentiment devient un appui là où vous pouvez montrer votre vulnérabilité sans danger.",
        "Sag": "En amour, il vous faut de la liberté et des aventures partagées, et vous êtes sous le charme de qui vous fait grandir. "
               "Remarquez que la proximité n’enlève pas la liberté : elle peut lui offrir un espace de plus.",
        "Cap": "Vous prenez les sentiments au sérieux et vous ne vous pressez pas de vous ouvrir ; vous tenez à la fiabilité et aux "
               "relations bâties pour durer. Accordez-vous aussi des moments insouciants : l’amour n’est pas qu’un devoir.",
        "Aqu": "Dans les relations, il vous faut de l’amitié et votre espace ; les personnes peu communes vous attirent, et le contrôle "
               "vous éloigne. Remarquez que la proximité et la liberté peuvent vivre ensemble.",
        "Pis": "Vous aimez avec don de soi et romantisme ; la compassion vient facilement, et vous avez tendance à idéaliser. Il importe "
               "de voir la personne telle qu’elle est, et de ne pas oublier vos propres besoins.",
    },
    "mars": {
        "Ari": "Vous agissez vite, avec audace et sans détour ; vous avez beaucoup d’énergie et vous aimez passer en premier. Ayez des "
               "activités où cet élan peut se déverser, et remarquez quand il a besoin de repos.",
        "Tau": "Le démarrage est lent, mais une fois en route vous allez au bout avec ténacité ; il est difficile de vous mettre en "
               "colère, et difficile de vous arrêter. Votre endurance est une ressource, à condition de voir à temps quand "
               "l’obstination ne vous sert plus.",
        "Gem": "Votre énergie va vers les mots, les idées et plusieurs choses à la fois ; vous avez de la rapidité et de l’esprit. Menez "
               "de temps en temps une seule chose jusqu’au bout : vos forces se disperseront moins.",
        "Can": "Vous agissez selon l’humeur et vous défendez surtout les vôtres ; la colère, elle, reste souvent au-dedans. Trouvez des "
               "façons sûres de l’exprimer, pour que cette force ne se retourne pas contre vous.",
        "Leo": "Vous agissez en grand et avec cœur, et l’occasion de guider les autres vous enflamme. Remarquez quand vous agissez par "
               "élan et quand vous le faites pour prouver quelque chose : l’élan vous donne plus de force.",
        "Vir": "Vous travaillez avec soin et méthode, sans bruit, et vous mettez votre énergie dans l’utile et la qualité. Surveillez la "
               "fatigue : votre application aussi a besoin de repos.",
        "Lib": "Vous agissez par l’accord et la coopération, vous défendez la justice et vous évitez le conflit ouvert. Rappelez-vous "
               "qu’un « non » honnête peut, lui aussi, montrer du respect pour la relation.",
        "Sco": "Vous avez une grande force intérieure et de la résistance : vous agissez avec stratégie et vous ne renoncez pas. Cette "
               "force vous sert le mieux quand vous choisissez ce qui mérite un combat et ce que vous pouvez laisser.",
        "Sag": "L’enthousiasme et un grand but vous portent ; vous aimez le mouvement, le sport et l’aventure. Découpez les grands "
               "projets en étapes : l’inspiration ira jusqu’au résultat.",
        "Cap": "Vous agissez avec discipline et bon sens, et vous pouvez travailler longtemps pour un but. Rappelez-vous que le repos "
               "n’enlève pas de forces : il les rend.",
        "Aqu": "Vous faites les choses à votre manière et vous ne supportez pas la contrainte ; votre énergie est au plus haut là où il y a "
               "une idée et des esprits proches. Voyez la différence entre lutter pour la liberté et résister pour résister.",
        "Pis": "Votre énergie est changeante et dépend de l’inspiration : vous agissez avec douceur et intuition, surtout pour un rêve ou "
               "pour aider quelqu’un. Ménagez vos forces, et remarquez quand un « oui » aux autres veut dire « non » à vous.",
    },
    "jupiter": {
        "Ari": "Vous grandissez par les débuts audacieux et l’initiative, et la confiance vous ouvre des portes. Voyez quand il vaut la "
               "peine de vous arrêter et de peser les choses avant de sauter.",
        "Tau": "Vous grandissez par la patience et l’art de savourer la vie. L’abondance vient quand vous vous fiez à votre rythme et que "
               "vous appréciez ce que vous avez déjà.",
        "Gem": "Vous grandissez par l’apprentissage, la conversation et les nouvelles rencontres, et les occasions viennent souvent par "
               "l’information et les gens. Choisissez quelques directions principales, pour que la largeur porte ses fruits.",
        "Can": "Votre appui et votre source de croissance, ce sont la famille, le foyer et le soin des autres. Vous savez créer une "
               "chaleur où l’on s’épanouit, et cette chaleur vous revient.",
        "Leo": "Vous grandissez quand vous créez et que vous partagez généreusement, et ce grand cœur attire vers vous les gens et les "
               "occasions. Rappelez-vous que la générosité n’a pas besoin de scène.",
        "Vir": "Vous grandissez par le savoir-faire et le travail utile, et la chance vient là où vous continuez à progresser. Remarquez et "
               "fêtez ce que vous avez déjà atteint, pas seulement ce qui vous attend.",
        "Lib": "Vous grandissez par les relations, la coopération et l’art de s’accorder. La justice et la beauté sont votre chemin vers "
               "le sens, et les bonnes alliances élargissent votre monde.",
        "Sco": "Vous grandissez par les changements profonds et l’honnêteté envers vous-même, et chaque crise vous laisse plus de sagesse. "
               "La psychologie, la recherche ou tout ce qui se cache sous la surface peut vous attirer.",
        "Sag": "Vous avez de l’optimisme et vous cherchez du sens ; vous grandissez par les voyages, les études et une vision large du "
               "monde. Votre confiance dans le bien est une force qui aide aussi les autres.",
        "Cap": "Vous grandissez lentement mais sûrement : par la discipline, la responsabilité et le travail. La chance vient comme un "
               "résultat mérité, et c’est pour cela qu’elle dure.",
        "Aqu": "Vous grandissez par les idées neuves, les amitiés et les projets communs. Vous avez de la chance là où il faut de "
               "l’indépendance et un regard tourné vers l’avenir.",
        "Pis": "Vous grandissez par la compassion, la foi et la création. L’intuition vous montre le chemin, et la générosité envers les "
               "autres vous revient en bonté.",
    },
    "saturn": {
        "Ari": "Votre chemin vers la maturité est d’apprendre à agir par vous-même, et avec patience. Au début, la peur de l’erreur peut "
               "freiner vos initiatives ; avec les années vient un courage tranquille.",
        "Tau": "Votre chemin vers la maturité touche à votre propre valeur et à une base matérielle. La sécurité se construit peu à peu, et "
               "chaque pas vous donne plus d’assurance.",
        "Gem": "Votre chemin vers la maturité passe par la concentration et la précision des mots. Apprendre ou communiquer n’a peut-être "
               "pas été facile au début ; avec le temps, votre esprit devient profond et fiable.",
        "Can": "Votre chemin vers la maturité est la sécurité affective. Montrer vos sentiments ou demander du soutien peut être difficile, "
               "mais l’appui que vous bâtissez peu à peu en vous devient très solide.",
        "Leo": "Votre chemin vers la maturité est de vous permettre d’exister et de vous montrer. L’assurance vient par vos propres projets, "
               "et avec les années elle devient réelle, et non de façade.",
        "Vir": "Vous avez le sens des responsabilités et de la précision. Votre chemin vers la maturité est de trouver une mesure dans ce "
               "que vous exigez de vous, pour que l’application ne tourne pas à l’anxiété.",
        "Lib": "Vous prenez au sérieux les engagements et la justice. Les relations peuvent se former plus lentement, mais vous pouvez "
               "compter sur elles.",
        "Sco": "Votre chemin vers la maturité est la confiance et la capacité de lâcher le contrôle. Vous avez de la résistance dans les "
               "crises, et vous apprenez peu à peu à ne pas craindre la proximité.",
        "Sag": "Vos convictions vous ont coûté des efforts et l’expérience les a mises à l’épreuve. Vous n’acceptez pas une vérité sur "
               "parole, et c’est pour cela que votre vision du monde devient un appui.",
        "Cap": "Vous avez de la discipline et vous êtes capable de travailler longtemps pour un but. Votre chemin vers la maturité est de "
               "penser au repos et aux sentiments pendant la montée.",
        "Aqu": "Votre chemin vers la maturité est d’allier la liberté et la responsabilité. Vous pensez en systèmes et vous savez faire des "
               "idées neuves un travail utile.",
        "Pis": "Votre chemin vers la maturité est de donner une forme aux sentiments et de poser des limites là où vous aimeriez vous "
               "dissoudre. Une pratique créative ou spirituelle devient votre appui.",
    },
    "mean_north_lunar_node": {
        "Ari": "Votre direction de croissance est l’indépendance et le courage. Vous avez peut-être pris l’habitude de regarder vers les "
               "autres ; un pas fait en votre nom vous rend des forces.",
        "Tau": "Votre direction de croissance est le calme, la simplicité et l’appui sur vous-même. La stabilité que vous bâtissez de vos "
               "mains vous donne plus qu’une vie qui saute d’une crise à l’autre.",
        "Gem": "Votre direction de croissance est la curiosité et l’écoute. Une question posée avec un intérêt sincère ouvre plus qu’une "
               "réponse toute prête.",
        "Can": "Votre direction de croissance est la proximité et le soin. Vous permettre de ressentir et d’avoir un foyer compte autant que "
               "les réussites dans le monde.",
        "Leo": "Votre direction de croissance est la création et le courage de vous faire remarquer. Fiez-vous à votre cœur au lieu de vous "
               "fondre dans la foule.",
        "Vir": "Votre direction de croissance est le travail pratique et les compétences utiles. Un petit pas chaque jour rapproche un rêve "
               "plus sûrement que l’attente d’un miracle.",
        "Lib": "Votre direction de croissance est la coopération et l’écoute de l’autre. Une solution bonne pour les deux est souvent plus "
               "forte qu’une victoire solitaire.",
        "Sco": "Votre direction de croissance est la profondeur et l’ouverture au changement. La confiance et la capacité de laisser partir "
               "l’ancien ouvrent une force nouvelle.",
        "Sag": "Votre direction de croissance est un regard large, la confiance et la recherche de sens. Fiez-vous à votre intuition au lieu "
               "de vous noyer dans les détails.",
        "Cap": "Votre direction de croissance est la responsabilité et vos propres buts. En vous appuyant sur vous-même, vous bâtissez "
               "quelque chose à vous dans le monde.",
        "Aqu": "Votre direction de croissance est l’œuvre commune et le regard vers l’avenir. Faire partie d’une équipe d’esprits proches "
               "peut donner plus de joie que la gloire personnelle.",
        "Pis": "Votre direction de croissance est la confiance dans la vie, la compassion et la spiritualité. Vous pouvez vous permettre "
               "moins de contrôle et plus de douceur.",
    },
}

# Une planète en maison — après « En maison 3, »
HOUSE_IN = {
    "mercury": {
        1: "vous avez un esprit rapide et sociable ; une idée devient aussitôt parole, et l’on vous perçoit avec éclat et vivacité.",
        2: "votre esprit est pratique ; le savoir, les mots et le sens des affaires vous aident à gagner votre vie.",
        3: "vous avez un don naturel pour la conversation ; apprendre, écrire et s’accorder vous vient facilement et vous réjouit.",
        4: "vous pensez beaucoup à votre maison et à votre famille ; les conversations avec les vôtres et les souvenirs vous aident à vous "
           "comprendre.",
        5: "votre esprit est créatif et joueur ; les mots, l’humour, les jeux et le temps passé avec des enfants vous nourrissent.",
        6: "vous pensez en organisateur et vous remarquez les détails ; veillez à ce que les petites choses ne vous volent pas votre "
           "tranquillité.",
        7: "il vous faut à vos côtés quelqu’un avec qui parler ; c’est dans le dialogue que vous pensez le mieux.",
        8: "vous avez un esprit d’enquêteur ; la psychologie, les secrets et tout ce qui échappe aux regards vous intéressent.",
        9: "les grandes idées, les langues et les pays lointains vous captivent ; vous apprenez toute votre vie, et cela vous garde jeune "
           "au-dedans.",
        10: "vos mots et votre savoir travaillent pour votre carrière ; on vous connaît comme quelqu’un qui sait expliquer et s’accorder.",
        11: "vous avez beaucoup de connaissances et d’idées partagées ; vous trouvez facilement votre place dans un groupe et vous pensez à "
            "l’avenir.",
        12: "beaucoup de pensées restent non dites ; vous pensez par intuition, et un journal ou le silence vous aident à les entendre.",
    },
    "venus": {
        1: "vous avez un abord aimable et attirant ; vous savez plaire et vous avez un goût naturel.",
        2: "vous aimez les choses belles et bien faites ; le confort compte pour vous, et vous savez attirer l’abondance.",
        3: "il est agréable de parler avec vous ; des liens chaleureux avec l’entourage et un mot aimable vous réjouissent.",
        4: "vous aimez votre maison et vous la remplissez de beauté ; la famille est une source d’harmonie.",
        5: "vous avez un côté romantique et créatif ; l’amour naissant, l’art et l’amusement vous nourrissent.",
        6: "une bonne ambiance au travail vous importe ; vous montrez l’amour en soignant les détails.",
        7: "les relations sont au centre de votre vie ; vous pouvez construire un couple harmonieux, à condition de compter aussi avec vos "
           "besoins.",
        8: "vous aspirez à une proximité profonde ; vos sentiments sont forts, et la confiance compte plus que le confort.",
        9: "les autres cultures et les personnes au regard large vous attirent ; l’amour peut venir de loin.",
        10: "votre charme aide votre carrière ; la beauté, l’art ou le contact humain peuvent devenir votre vocation.",
        11: "vous avez beaucoup d’amitiés, et l’amitié devient facilement attirance ; les projets communs vous réjouissent.",
        12: "vous aimez en silence et avec don de soi ; vous trouvez de la joie dans la solitude, la création et l’aide aux autres.",
    },
    "mars": {
        1: "vous avez de l’énergie et de la décision, et vous agissez aussitôt ; il est bon d’avoir une activité où cette force peut se "
           "déployer.",
        2: "vous travaillez dur pour gagner de l’argent et vous défendez votre indépendance ; l’argent est pour vous une façon de sentir votre "
           "force.",
        3: "vous avez la langue acérée et l’esprit rapide ; la discussion vous enflamme, et une pause avant de répondre renforce votre "
           "réponse.",
        4: "beaucoup de votre énergie va vers la maison et la famille ; vous savez bâtir et protéger, et les esprits peuvent parfois "
           "s’échauffer chez vous.",
        5: "vous mettez de la passion dans l’amour, la création et le sport ; il vous faut de l’intensité et des émotions vives.",
        6: "vous travaillez sans relâche ; il importe que le travail ne prenne pas toutes vos forces.",
        7: "les personnes de caractère vous attirent, et les relations peuvent être orageuses ; une dispute honnête peut aider à mieux se "
           "comprendre.",
        8: "vous avez une volonté puissante et une nature passionnée ; vous agissez bien dans les crises et vous pouvez lutter jusqu’au bout.",
        9: "vous défendez vos convictions avec feu ; la route, l’aventure et le savoir nouveau vous appellent.",
        10: "vous avez de l’ambition et de la constance dans votre carrière ; il vous faut un but pour lequel vous voulez tout donner.",
        11: "vous savez réunir les gens autour d’un but commun ; l’énergie d’un groupe vous inspire.",
        12: "vous ne montrez pas toujours votre colère ; mieux vaut diriger cette force vers le travail intérieur, le sport ou l’aide aux "
            "autres.",
    },
    "jupiter": {
        1: "vous avez de l’optimisme et un grand cœur ; on vient vers vous, et la vie vous offre souvent de belles occasions.",
        2: "vous avez de la chance dans le domaine matériel ; vous partagez généreusement, et il vaut la peine de garder une mesure dans les "
           "dépenses.",
        3: "apprendre et communiquer vous vient facilement ; les bonnes occasions arrivent par des connaissances et des voyages.",
        4: "votre chance est liée à la maison et à la famille ; vos proches peuvent être un grand appui.",
        5: "vous avez de la chance dans la création et en amour ; les enfants, les passions et la joie de vivre apportent beaucoup de bien.",
        6: "vous avez de la chance au travail ; il vous satisfait quand il a du sens.",
        7: "vous avez de la chance avec les personnes que vous choisissez ; les relations et la coopération élargissent vos possibilités.",
        8: "les ressources partagées et le soutien des proches vous aident ; vous sortez des crises avec plus de force.",
        9: "les voyages, les études et la philosophie vous font grandir ; la chance peut vous sourire à l’étranger et dans l’enseignement.",
        10: "vous avez de la chance dans la carrière et la vie publique ; vous pouvez gagner en reconnaissance et en autorité.",
        11: "vous avez beaucoup d’amitiés et de soutiens ; les projets se réalisent souvent grâce à l’aide des autres.",
        12: "vous semblez avoir une protection invisible ; la force et la sagesse viennent par la solitude, la foi et l’aide aux autres.",
    },
    "saturn": {
        1: "vous avez un air sérieux et réservé, et il a peut-être fallu grandir tôt ; l’assurance augmente avec les années.",
        2: "l’argent vient par le travail et l’épargne ; vous apprenez à vous estimer quels que soient vos revenus.",
        3: "vous pensez à fond et vous parlez avec prudence ; ce qui coûtait autrefois devient votre point fort.",
        4: "vous vous sentez responsable de votre famille ; votre appui, vous le bâtissez par vous-même, et il est très solide.",
        5: "se détendre et simplement savourer peut être difficile ; vous permettre de jouer devient une part de votre maturité.",
        6: "vous avez un grand sens des responsabilités au travail ; il importe de ménager votre santé et de ne pas vous surcharger.",
        7: "vous prenez les relations au sérieux ; le couple peut venir plus tard, mais il sera fiable.",
        8: "vous avancez avec prudence vers la confiance et la proximité ; les crises vous affermissent et vous donnent de la sagesse.",
        9: "vos convictions sont pesées et éprouvées par l’expérience ; les études demandent un effort, mais elles vous donnent de la "
           "profondeur.",
        10: "vous êtes capable de travailler longtemps pour votre place dans le monde ; le succès vient peu à peu, mais il dure.",
        11: "vous avez peu d’amitiés, mais éprouvées ; les rêves se réalisent avec de la patience et un plan.",
        12: "vous pouvez porter des peurs cachées ou un sens du devoir excessif ; le silence et le travail intérieur aident à les déposer.",
    },
    "uranus": {
        1: "vous avez de l’indépendance et un style qui ne ressemble à aucun autre ; il vous faut de la liberté pour être vous.",
        2: "vos revenus peuvent changer brusquement ; des façons peu classiques de gagner de l’argent vous conviennent souvent.",
        3: "vous avez un esprit original et des idées inattendues ; votre entourage et vos intérêts changent souvent.",
        4: "votre vie à la maison peut connaître beaucoup de changements ; il vous faut de la liberté jusque chez vous.",
        5: "en amour et dans la création, vous cherchez ce qui sort de l’ordinaire ; les passions s’allument d’un coup.",
        6: "un travail peu classique aux horaires souples vous convient ; la monotonie vous épuise.",
        7: "il vous faut des relations libres et peu communes ; un couple tient grâce au respect de l’espace de chacun.",
        8: "la vie change brusquement plus d’une fois, et vous savez recommencer.",
        9: "vous avez une vision du monde indépendante ; les voyages et les études apportent des découvertes inattendues.",
        10: "votre carrière peut sortir des sentiers battus ; un métier où innover vous convient.",
        11: "vous avez des amitiés peu communes et des projets audacieux ; vous êtes chez vous parmi ceux qui innovent.",
        12: "votre désir de liberté est caché au plus profond ; les révélations soudaines viennent dans la solitude.",
    },
    "neptune": {
        1: "vous avez de la sensibilité et un côté rêveur, et vous captez facilement l’humeur des autres ; il importe de protéger vos limites.",
        2: "le côté pratique de l’argent n’est pas votre fort ; la clarté dans vos finances vous protège des déceptions.",
        3: "vous pensez en images et votre imagination est riche ; vos mots peuvent être poétiques, et il vaut la peine d’en vérifier la "
           "précision.",
        4: "vous rêvez d’un foyer qui soit un refuge calme ; il peut y avoir des non-dits dans l’histoire de votre famille.",
        5: "vous avez un côté romantique et du talent créatif ; en amour, vous pouvez avoir tendance à idéaliser.",
        6: "un travail où aider ou créer vous convient ; le rythme et le soin du corps comptent beaucoup.",
        7: "vous cherchez l’âme sœur idéale ; l’honnêteté aide à voir la personne réelle et à l’aimer.",
        8: "vous avez une forte intuition et de l’intérêt pour ce qui est caché ; la clarté et la prudence aident avec l’argent partagé.",
        9: "la quête spirituelle et les grands rêves vous attirent ; votre foi est personnelle, pas formelle.",
        10: "une vocation créative ou d’aide vous attire ; trouver votre voie peut prendre du temps, et c’est normal.",
        11: "vous rêvez d’un avenir meilleur et vous idéalisez vos amis ; choisissez votre cercle avec un regard lucide.",
        12: "vous avez un monde intérieur profond et une forte intuition ; la solitude et le silence vous nourrissent.",
    },
    "pluto": {
        1: "vous avez une personnalité forte et magnétique ; plus d’une fois, vous vous transformez de fond en comble, et votre vie avec "
           "vous.",
        2: "votre rapport à l’argent et aux biens passe par des changements profonds ; vous savez rebâtir votre sécurité.",
        3: "vous avez un esprit pénétrant et un pouvoir de persuasion ; vos mots agissent sur les gens.",
        4: "l’histoire de votre famille peut contenir des moments difficiles ; vous transformez vos propres racines et vous y gagnez en "
           "force.",
        5: "vous aimez et vous créez avec passion ; l’amour et la création vous changent en profondeur.",
        6: "vous pouvez travailler en vous donnant entièrement ; par le travail ou la santé, vous passez par des renouveaux profonds.",
        7: "les relations sont pour vous un terrain de changement profond ; il importe de bâtir le couple d’égal à égal, sans lutte de "
           "pouvoir.",
        8: "vous avez une grande force intérieure et le don de renaître ; les sujets que d’autres évitent ne vous font pas peur.",
        9: "votre vision du monde change en profondeur plus d’une fois ; vous cherchez la vérité jusqu’au bout.",
        10: "vous cherchez de l’influence et vous êtes capable de grandes réussites ; votre carrière peut connaître des virages brusques.",
        11: "les amitiés et les groupes vous changent en profondeur ; vous pouvez influencer un groupe et ses buts.",
        12: "votre force est cachée au plus profond ; le travail intérieur vous renouvelle.",
    },
}

# Conseil pratique pour une planète en maison (« En pratique : … » ; « Ce qui aide » dans « Bases du thème »)
HOUSE_STEP = {
    "mercury": {
        1: "parlez en premier et posez des questions : vos mots font l’impression que vous laissez",
        2: "apprenez à compter et à planifier votre argent sur le papier, car un chiffre clair vous apaise",
        3: "prenez des notes, écrivez aux gens, suivez de courtes formations : c’est votre élément naturel",
        4: "parlez à voix haute, en famille, de ce qui compte, au lieu de le garder dans la tête",
        5: "laissez vos idées jouer : écrivez, amusez-vous avec les mots, racontez des histoires",
        6: "rangez vos tâches dans des listes et préparez votre journée la veille au soir",
        7: "mettez les choses au clair directement avec la personne concernée, et notez les accords importants",
        8: "étudiez à fond la psychologie ou des sujets difficiles, et gardez les secrets des autres",
        9: "apprenez une langue ou une matière qui vous ouvre un autre regard sur le monde",
        10: "développez votre voix professionnelle : prises de parole, textes, négociations",
        11: "partagez vos idées dans des groupes, là où d’autres les reprennent",
        12: "notez vos rêves et vos pensées avant de dormir : l’intuition devient alors des mots",
    },
    "venus": {
        1: "soignez votre apparence comme un plaisir, et non pour plaire aux autres",
        2: "dépensez pour ce qui vous donne un plaisir durable, et remarquez en quoi cela diffère d’un coup de tête",
        3: "dites à voix haute le bien que vous pensez des gens : un mot chaleureux renforce vos liens",
        4: "embellissez votre maison, car la beauté qui vous entoure agit directement sur votre humeur",
        5: "offrez-vous des sorties, des passions et de l’art : ici, la joie est un besoin",
        6: "rendez votre lieu de travail agréable, et vos relations professionnelles aimables et chaleureuses",
        7: "dans une relation, mettez les choses au clair ouvertement, et n’achetez pas la paix au prix de vos désirs",
        8: "parlez honnêtement de l’argent partagé et des désirs : la confiance s’approfondit",
        9: "voyagez pour la beauté : les villes, les musées et les autres cultures nourrissent votre cœur",
        10: "choisissez un travail où il y a de la beauté, des gens ou de l’harmonie",
        11: "entretenez vos amitiés avec autant de soin que l’amour : les amis sont pour vous une grande ressource",
        12: "gardez une source secrète de joie qui vous nourrit, et ne vous donnez pas sans limites",
    },
    "mars": {
        1: "donnez chaque jour du mouvement à votre corps, sinon l’énergie tourne à l’irritation",
        2: "fixez-vous un objectif financier précis et avancez vers lui pas à pas, pas par bonds",
        3: "disputez-vous avec les idées, pas avec les gens, et relisez les messages durs avant de les envoyer",
        4: "mettez votre énergie à rendre la maison confortable, et réglez les disputes familiales sur le moment",
        5: "jetez-vous dans le sport ou la création : c’est une issue saine pour votre feu",
        6: "alternez travail intense et repos, et ne prenez pas plus que vous ne pouvez porter",
        7: "convenez avec vos proches de règles pour discuter, afin qu’un désaccord ne devienne pas une guerre",
        8: "dirigez votre force vers les changements profonds, et non vers une lutte pour le contrôle",
        9: "défendez vos convictions, et demandez-vous si vous savez aussi écouter celles des autres",
        10: "fixez-vous des buts professionnels ambitieux, et parlez franchement, sans dureté, à votre hiérarchie",
        11: "prenez l’initiative dans l’équipe, et laissez de la place aux idées des autres",
        12: "laissez sortir la colère cachée par le corps, la respiration ou un journal",
    },
    "jupiter": {
        1: "permettez-vous de penser en grand, et vérifiez les promesses que vous faites",
        2: "investissez dans l’apprentissage et les compétences : elles vous reviennent en argent",
        3: "enseignez aux autres et continuez d’apprendre, car vos occasions viennent par la conversation",
        4: "ouvrez votre maison à vos proches : la générosité en famille revient en soutien",
        5: "montrez en public ce que vous créez, et ne rabaissez pas vos talents",
        6: "donnez du sens au travail de tous les jours, sans vous surcharger",
        7: "choisissez des personnes avec qui grandir, et élargissez vos projets ensemble",
        8: "faites confiance aux projets communs avec des gens sûrs : ils multiplient vos ressources",
        9: "étudiez, voyagez, cherchez des maîtres : c’est là qu’est votre chance",
        10: "dites ouvertement vos buts, car les occasions viennent par votre réputation",
        11: "rejoignez des groupes et des réseaux : les amis ouvrent de nouvelles portes",
        12: "fiez-vous à votre foi intérieure, et aidez les autres discrètement",
    },
    "saturn": {
        1: "bâtissez votre assurance avec de petites réussites, et ne vous jugez pas si durement",
        2: "organisez votre argent (un budget, une épargne) et reconnaissez votre propre stabilité",
        3: "apprenez avec méthode et préparez vos prises de parole : la peur du jugement recule",
        4: "posez vos propres règles à la maison, et laissez les vieux devoirs familiaux qui ne sont plus les vôtres",
        5: "permettez-vous de jouer et de créer sans exiger un résultat parfait",
        6: "fixez-vous un rythme raisonnable, et ne répondez pas de tout à la fois",
        7: "choisissez des relations de longue durée, et convenez de qui se charge de quoi",
        8: "réglez les questions d’argent partagé et de confiance clairement, par écrit et à l’avance",
        9: "construisez votre propre vision du monde pas à pas, et non à partir des dogmes des autres",
        10: "planifiez votre carrière à long terme : votre succès est lent, mais solide",
        11: "choisissez des amis peu nombreux et sûrs, et prenez des responsabilités dans l’équipe",
        12: "donnez du temps au travail intérieur (thérapie, méditation), pour que les peurs cachées perdent de leur force",
    },
    "uranus": {
        1: "gardez le droit de changer, et ne vous ajustez pas aux attentes des autres",
        2: "ayez une réserve pour les changements brusques dans vos finances, et cherchez des façons peu communes de gagner de l’argent",
        3: "saisissez les idées inattendues, et menez-les jusqu’au bout",
        4: "convenez avec vos proches d’un espace personnel, à la maison aussi",
        5: "essayez de nouvelles passions et formes de création quand l’ennui vient",
        6: "apportez de la souplesse à votre travail (à distance, horaires variables) pour ne pas vous révolter contre la routine",
        7: "gardez dans la relation une place pour la liberté, pour l’un comme pour l’autre",
        8: "préparez-vous à des changements soudains dans les ressources partagées, et gardez une réserve d’argent",
        9: "cherchez des enseignements et des lieux hors du commun qui élargissent votre regard",
        10: "choisissez une carrière où l’on apprécie l’originalité, et ne craignez pas de changer de cap",
        11: "cherchez des esprits proches parmi des personnes et des groupes peu communs",
        12: "soyez à l’écoute des révélations soudaines qui viennent dans le silence, et notez-les",
    },
    "neptune": {
        1: "veillez sur vos limites dans le contact avec les autres, pour ne pas vous dissoudre dans leurs attentes",
        2: "confrontez aux faits vos décisions d’argent, et ne prêtez pas par pitié",
        3: "écrivez, dessinez, rêvez, et relisez deux fois les accords importants",
        4: "faites de votre maison un port calme où vous reposer du monde",
        5: "donnez à votre imagination une issue dans l’art, et en amour, regardez la personne telle qu’elle est",
        6: "prenez soin de votre corps avec douceur, et remarquez comment l’humeur agit sur votre santé",
        7: "vérifiez que vous voyez la personne aimée telle qu’elle est, et non comme une image idéale",
        8: "dans l’intimité et les projets communs, gardez les choses claires sur l’argent et la confiance",
        9: "explorez des pratiques spirituelles, sans perdre l’esprit critique",
        10: "cherchez un travail où il y a du sens, de la création ou de l’aide aux autres",
        11: "choisissez des groupes où les rêves vont de pair avec un vrai travail",
        12: "gardez du temps pour le silence, la musique ou la méditation : c’est ainsi que vous rechargez vos forces",
    },
    "pluto": {
        1: "remarquez combien vous agissez sur les gens, et utilisez cette force avec douceur",
        2: "construisez votre indépendance financière pour ne pas dépendre des ressources des autres",
        3: "parlez avec profondeur et honnêteté, et rappelez-vous que les mots ont ici beaucoup de pouvoir",
        4: "travaillez les histoires de famille, pour que les anciens scénarios ne se répètent pas",
        5: "mettez de la passion dans ce que vous créez, et en amour, n’essayez pas de contrôler",
        6: "changez vos habitudes peu à peu et en profondeur, pas de force",
        7: "dans les relations, repérez les luttes d’influence et choisissez l’égalité",
        8: "permettez-vous de traverser les crises avec du soutien, et non en solitaire",
        9: "revoyez vos croyances quand la vie montre qu’elles ont fait leur temps",
        10: "utilisez votre influence professionnelle avec responsabilité, et gagnez en autorité sans pression",
        11: "choisissez des groupes dont le but commun change vraiment quelque chose",
        12: "travaillez avec ce qui est caché (thérapie, journal), car c’est là qu’est votre force",
    },
}

# « Pourquoi ? »
WHY_DIGNITY = "Dignité dans le signe : {d}"
DIGNITY_NAME = {"обитель": "son propre signe", "екзальтація": "exaltation", "вигнання": "exil", "падіння": "chute"}
RULE = ("l’aspect majeur le plus serré du point, si son orbe ne dépasse pas 6° ; les maisons que la planète gouverne se reconnaissent au "
        "signe de leur cuspide")
