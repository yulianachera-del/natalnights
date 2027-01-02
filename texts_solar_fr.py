"""Révolution solaire en français (02.01.2027) : les textes de texts_solar.py avec les mêmes clés et la même forme que
texts_solar_es.py.

Des textes seulement ; la logique est dans fr_solar.py. La révolution solaire décrit le thème d’une année, d’un
anniversaire au suivant. Le ton est celui du « climat de l’année » : ce qui passe au premier plan et comment vivre l’année
avec conscience, sans prédire d’événements. On dit « vous », sans genre de qui lit.
"""

SOLAR_SUMMARY = ("La révolution solaire est le thème du moment où le Soleil revient exactement à la place qu’il occupait dans votre thème "
                 "natal, comme il le fait chaque année. Elle décrit le sujet de l’année, d’un anniversaire au suivant : ce qui passe au "
                 "premier plan et où va naturellement votre attention. Votre thème natal montre qui vous êtes, et la révolution solaire "
                 "montre quel côté de vous demande à vivre cette année.")
SOLAR_PLACE = ("Les maisons de la révolution solaire dépendent du lieu où vous passez votre anniversaire. Si vous l’avez passé dans une "
               "autre ville que celle de votre naissance, choisissez-la ci-dessus.")

YEAR_TONE_TITLE = "Le ton de l’année : l’Ascendant de la révolution solaire"
YEAR_TONE_INTRO = ("L’Ascendant de la révolution solaire montre l’humeur et le style de votre année, et le sujet de votre thème natal qu’il "
                   "met en lumière.")
SUN_TITLE = "Le domaine principal de l’année : le Soleil de la révolution solaire"
SUN_INTRO = ("La maison du Soleil de la révolution solaire est le domaine où votre énergie et votre attention vont le plus naturellement "
             "cette année. C’est là que vous grandissez le plus et que vous vous montrez le plus clairement.")
MOON_TITLE = "Le centre affectif de l’année : la Lune de la révolution solaire"
MOON_INTRO = ("La Lune de la révolution solaire montre où vos sentiments et vos besoins répondent le plus fort cette année, et ce qui vous "
              "aide à vous sentir en sécurité.")
ANGLES_TITLE = "Les planètes aux angles de l’année"
ANGLES_INTRO = ("Les planètes en maisons 1, 4, 7 et 10 de la révolution solaire sont les plus visibles cette année : leurs sujets sont "
                "difficiles à ignorer.")
ANGLES_NONE = ("Cette année, aucune planète, à part le Soleil et la Lune, ne se trouve dans les maisons angulaires de la révolution solaire. "
               "L’année avance de façon plus égale, sans sujet dominant, et dépend davantage de vos propres décisions.")

ASC_SIGN = {
    "Ari": "C’est une année d’initiative et de commencements : vous avez envie d’agir, d’essayer et d’avancer sans attendre les conditions parfaites. L’audace est votre ressource cette année, et la patience demande à être cultivée exprès.",
    "Tau": "C’est une année qui demande de la stabilité et une avancée sans hâte : il vaut la peine d’investir dans ce qui a une valeur durable et de prendre soin de votre corps, de votre confort et de votre base matérielle. Le rythme est plus lent, et ce que vous construirez durera.",
    "Gem": "C’est une année de mouvement, de conversation et de curiosité : plus d’échanges, de trajets, de connaissances et d’idées nouvelles. Il vaut la peine de vous permettre d’apprendre et d’essayer des choses différentes, et de remarquer quand la dispersion commence à vous fatiguer.",
    "Can": "C’est une année tournée vers le foyer, les proches et les sentiments : vous cherchez de la chaleur, de la sécurité et des liens tendres. Écouter vos propres besoins aide, comme prendre soin de vous aussi bien que vous prenez soin des autres.",
    "Leo": "C’est une année où vous voulez qu’on vous voie et où vous voulez créer : l’envie grandit de vous montrer, de savourer la vie et de faire ce qui vous remplit le cœur. Il vaut la peine de vous permettre de briller et d’accepter la reconnaissance.",
    "Vir": "C’est une année d’ordre, d’améliorations et de soin de la santé : un bon moment pour ajuster vos habitudes, votre travail et votre rythme. L’attention aux détails aide ; l’exigence excessive envers vous, non.",
    "Lib": "C’est une année de relations et de recherche d’équilibre : les unions, les accords et la beauté passent au premier plan. Il est utile de remarquer où vous renoncez à vous pour garder la paix, et où vous trouvez vraiment un terrain commun.",
    "Sco": "C’est une année de profondeur et de changement intérieur : moins de surface, plus de sincérité envers vous. Elle peut toucher les ressources partagées, l’intimité et ce qui demande depuis longtemps que vous le laissiez partir, et la force vient quand vous faites confiance au processus.",
    "Sag": "C’est une année d’horizons plus larges : voyages, études, recherche de sens et convictions nouvelles. Vous cherchez la liberté et l’espace, et il vaut la peine de vous permettre de rêver plus grand.",
    "Cap": "C’est une année de responsabilité et de buts à long terme : un bon moment pour construire, planifier et prendre des engagements plus sérieux. Les résultats viennent avec la constance, et il est donc bon de laisser aussi une place au repos.",
    "Aqu": "C’est une année de liberté, d’idées neuves et de gens nouveaux : vous cherchez des changements, des expériences et une communauté d’esprits proches. Il vaut la peine de vous permettre d’être autre que ce qu’on attend de vous.",
    "Pis": "C’est une année de sensibilité, d’intuition et d’inspiration : vous percevez plus finement les gens et les ambiances, et il vous faut plus de silence, de création et de temps pour récupérer. Protéger vos limites et vous fier à votre voix intérieure aide.",
}

ASC_NATAL_HOUSE = {
    1: "L’année vous ramène à vous : votre image, ce que vous ressentez et votre façon de vous présenter se renouvellent. C’est un bon moment pour commencer un cycle et dire clairement ce que vous voulez.",
    2: "L’année met en lumière l’argent, les ressources et le sentiment de votre propre valeur : il est utile de regarder sur quoi vous vous appuyez et ce qui compte vraiment pour vous.",
    3: "L’année met en lumière la communication, l’apprentissage et les gens de votre entourage. Les conversations, l’écriture, les petits trajets et vos relations avec des frères, des sœurs ou des voisins comptent plus que d’habitude.",
    4: "L’année met en lumière le foyer, la famille et les racines : il peut y avoir des changements dans votre lieu de vie, dans vos relations avec les proches, ou un travail plus profond sur ce qui vous soutient au-dedans.",
    5: "L’année met en lumière la création, la joie, l’amour et les enfants : il vaut la peine de vous donner plus de jeu, de plaisir et d’expression personnelle.",
    6: "L’année met en lumière le travail, votre rythme quotidien et votre santé : un bon moment pour mettre de l’ordre dans vos journées, vos habitudes et votre façon de prendre soin du corps.",
    7: "L’année met en lumière les relations de couple et de collaboration : les liens proches, le travail commun et les accords deviennent le sujet principal, et les autres vous renvoient votre propre reflet.",
    8: "L’année met en lumière ce qui est profond : l’intimité, l’argent partagé, la confiance et les grands changements intérieurs. Il est utile de regarder honnêtement ce qui demande à changer.",
    9: "L’année met en lumière un regard plus large : études, voyages, philosophie et tout ce qui donne du sens.",
    10: "L’année met en lumière votre vocation et votre carrière : le monde vous voit plus clairement, et c’est un bon moment pour vous fixer des buts plus ambitieux et prendre la responsabilité de votre chemin.",
    11: "L’année met en lumière les amis, les communautés et les rêves d’avenir : les gens nouveaux et les projets communs vous aident à comprendre où vous allez.",
    12: "L’année met en lumière votre monde intérieur : repos, réflexion, fin d’étapes et préparation d’un nouveau cycle. Le calme de cette année n’est pas un vide, mais une récupération.",
}

SUN_HOUSE = {
    1: "Le Soleil de la révolution solaire en maison 1 fait de cette année votre nouveau départ personnel : vous êtes au centre de votre propre vie, et beaucoup dépend de votre initiative. C’est un bon moment pour prendre soin de vous, renouveler votre image et dire clairement ce que vous voulez.",
    2: "Le Soleil de la révolution solaire en maison 2 dirige votre énergie vers l’argent, les ressources et la valeur que vous vous donnez : cette année, il importe de renforcer votre base matérielle et de prendre conscience de ce qui compte pour vous. Il vaut la peine de remarquer comment vos compétences pourraient vous rapporter.",
    3: "Le Soleil de la révolution solaire en maison 3 fait de celle-ci une année de communication et d’apprentissage : plus de conversations, de messages, de petits trajets et de savoirs nouveaux. Parler, écrire et partager des idées aide.",
    4: "Le Soleil de la révolution solaire en maison 4 dirige votre attention vers la maison : la famille, le foyer et votre monde intérieur passent au premier plan. Cette année, il est bon d’investir dans vos racines et dans votre sentiment de sécurité.",
    5: "Le Soleil de la révolution solaire en maison 5 invite à la création, à la joie et à l’amour : cette année est faite pour ce qui vous remplit le cœur. Il vaut la peine de vous permettre le jeu, les loisirs, le romantisme et le temps avec des enfants.",
    6: "Le Soleil de la révolution solaire en maison 6 dirige votre énergie vers le travail, votre rythme quotidien et votre santé : cette année, beaucoup passe par les tâches ordinaires. Installer un rythme qui vous porte au lieu de vous épuiser aide.",
    7: "Le Soleil de la révolution solaire en maison 7 met les relations au centre de l’année : les unions, le mariage, la collaboration et les accords. Cette année, vous apprenez beaucoup sur vous à travers les autres.",
    8: "Le Soleil de la révolution solaire en maison 8 rend l’année plus profonde : l’intimité, la confiance, les ressources partagées et les changements intérieurs passent au premier plan. C’est une année où vous pouvez quitter l’ancien et trouver une force nouvelle.",
    9: "Le Soleil de la révolution solaire en maison 9 élargit vos horizons : voyages, études, convictions nouvelles et recherche de sens. Cette année, vous voulez voir plus loin et sortir du connu.",
    10: "Le Soleil de la révolution solaire en maison 10 met la carrière et la vocation au premier plan : cette année, on vous voit davantage, et vos efforts sont plus facilement reconnus. C’est un bon moment pour des buts ambitieux.",
    11: "Le Soleil de la révolution solaire en maison 11 dirige votre énergie vers les amis, les communautés et les rêves : cette année comptent les gens qui partagent votre chemin et vos projets d’avenir.",
    12: "Le Soleil de la révolution solaire en maison 12 rend l’année plus silencieuse et plus intérieure : plus de besoin de repos, de réflexion et de clôture de vieilles histoires. C’est la préparation d’un nouveau cycle, et la force de cette année est de vous écouter.",
}

MOON_SIGN = {
    "Ari": "Cette année, les sentiments sont rapides et ardents : les émotions s’allument et passent aussi vite. Le calme vient par l’action, le mouvement et la possibilité de décider par vous-même, et il est bon de remarquer l’impatience avant qu’elle devienne brusquerie.",
    "Tau": "Cette année, les sentiments sont plus stables et plus chaleureux : vous cherchez la fiabilité, le confort physique et les plaisirs sans hâte. La bonne cuisine, la nature, les belles choses et les gens de confiance vous soutiennent.",
    "Gem": "Cette année, les sentiments sont vifs et changeants : votre humeur varie avec les nouvelles, les conversations et les pensées. Mettre en mots ce que vous vivez aide, comme vous reposer de temps en temps du trop-plein d’informations.",
    "Can": "Cette année, les sentiments sont profonds et tendres : vous avez davantage besoin du foyer, de la famille et de la chaleur des proches. Il est utile de vous permettre la vulnérabilité et de prendre soin de vous avec la même attention que vous portez aux autres.",
    "Leo": "Cette année, les sentiments sont généreux et lumineux : vous cherchez la chaleur, l’attention et la joie, et le cœur s’ouvre plus facilement. La création, le jeu et la reconnaissance sincère vous remplissent, et il est bon de remarquer quand le besoin d’applaudissements devient trop fort.",
    "Vir": "Cette année, les sentiments sont plus retenus et plus pratiques : l’ordre, les tâches utiles et le soin du corps vous apaisent. Il vaut la peine de traiter plus doucement vos propres imperfections.",
    "Lib": "Cette année, les sentiments cherchent l’harmonie : comptent la paix dans les relations, la beauté autour de vous et le sentiment de donner et de recevoir. Il est utile de remarquer quand l’envie d’éviter les conflits met de côté vos vrais besoins.",
    "Sco": "Cette année, les sentiments sont profonds et forts : vous voulez moins de surface, et plus de proximité et de sincérité réelles. Les émotions peuvent être intenses, et les vivre jusqu’au bout est ce qui vous donne de la force.",
    "Sag": "Cette année, les sentiments demandent de l’espace et de l’espoir : les voyages, les études, les expériences nouvelles et la foi en mieux vous remontent le moral. Cette année, les limites étroites se supportent moins bien que d’habitude.",
    "Cap": "Cette année, les sentiments sont plus retenus et plus concentrés : le sentiment de maîtrise, les plans et les réussites vous apaisent. Laisser une place au repos et ne pas tout garder pour vous aide.",
    "Aqu": "Cette année, les sentiments demandent de la liberté : vous voulez être parmi des esprits proches et garder votre propre espace. Les amis, les idées neuves et la possibilité d’être vous sans les attentes des autres aident.",
    "Pis": "Cette année, les sentiments sont délicats et compatissants : vous captez facilement l’humeur des autres et l’ambiance autour de vous. La création, la musique, le silence et les rêves vous remplissent, et il est bon de protéger vos limites pour ne pas vous dissoudre dans les sentiments des autres.",
}

MOON_HOUSE = {
    1: "Cette année, les sentiments sont à fleur de peau : votre humeur se remarque davantage, et vous voulez qu’on tienne compte de vos besoins. Reconnaître honnêtement ce que vous sentez aide.",
    2: "Cette année, votre calme intérieur est très lié à la stabilité matérielle : une base d’argent et des choses agréables autour de vous donnent un sentiment de sécurité.",
    3: "Cette année, les sentiments cherchent des mots : les conversations, les messages et les proches vous aident à digérer vos émotions. Partager ce que vous avez en tête aide.",
    4: "La Lune est dans son domaine naturel : cette année, le foyer, la famille et la chaleur comptent tout particulièrement. Votre propre espace et le temps avec les proches vous donnent du calme intérieur.",
    5: "Cette année, votre cœur s’ouvre à la joie : la création, le romantisme, le jeu et les enfants vous nourrissent. Il vaut la peine de vous donner du temps pour ce qui vous donne du bonheur.",
    6: "Cette année, votre humeur dépend de votre rythme quotidien : les horaires, le travail et le soin du corps influencent ce que vous ressentez. Remarquer ce qui vous use et ce qui vous soutient aide.",
    7: "Cette année, les sentiments s’ouvrent dans les relations : les proches et la personne à vos côtés comptent tout particulièrement, et vous cherchez un échange affectif dans les deux sens.",
    8: "Cette année, les sentiments sont plus profonds et plus intenses : la confiance, l’intimité et les affaires partagées vous touchent plus fort que d’habitude. Vous permettre de sentir ce qui vient, sans le garder pour vous, aide.",
    9: "Cette année, votre âme demande de l’espace : les voyages, les savoirs nouveaux et la recherche de sens vous nourrissent. Il vaut la peine de vous permettre d’aller au-delà de vos limites habituelles.",
    10: "Cette année, les sentiments sont liés à votre carrière et au regard des autres : il importe de sentir que votre travail parle à votre cœur. Vos émotions se voient davantage de l’extérieur.",
    11: "Cette année, les amis et la communauté vous donnent un appui affectif : être parmi des gens avec qui vous vous sentez à l’aise et nourrir vos rêves aide.",
    12: "Cette année, les sentiments sont plus silencieux et plus profonds : plus de besoin de solitude, de repos et de travail intérieur. Laisser du temps au calme et à la récupération aide.",
}

ANGULAR = {
    "Mercury": {
        1: "Mercure en maison 1 de la révolution solaire fait de celle-ci une année de pensées et de mots : vous parlez, questionnez et apprenez davantage. C’est bon pour étudier, écrire et nouer des contacts.",
        4: "Mercure en maison 4 de la révolution solaire amène les conversations et les projets à la maison : vous pensez beaucoup à la famille, à votre lieu de vie ou à un déménagement. Parler ouvertement avec les proches aide.",
        7: "Mercure en maison 7 de la révolution solaire renforce le dialogue dans les relations : les accords, les contrats et les conversations avec la personne à vos côtés comptent tout particulièrement.",
        10: "Mercure en maison 10 de la révolution solaire dirige vos pensées et vos mots vers la carrière : les négociations, les présentations, l’écriture et l’apprentissage lié au travail prennent de l’importance.",
    },
    "Venus": {
        1: "Vénus en maison 1 de la révolution solaire ajoute du charme et de l’aisance à l’année : vous cherchez la beauté, l’harmonie et les rencontres agréables. C’est un bon moment pour prendre soin de vous avec tendresse.",
        4: "Vénus en maison 4 de la révolution solaire remplit de chaleur le foyer et la famille : vous cherchez le confort, l’harmonie avec les proches et la beauté dans votre propre espace.",
        7: "Vénus en maison 7 de la révolution solaire favorise les relations : l’amour, les unions et la collaboration coulent plus facilement, et des rencontres importantes sont possibles.",
        10: "Vénus en maison 10 de la révolution solaire apporte de la bienveillance et de l’appui à votre carrière : on remarque et on apprécie votre goût et votre facilité à bien vous entendre avec les autres.",
    },
    "Mars": {
        1: "Mars en maison 1 de la révolution solaire donne à l’année de l’énergie et de la détermination : vous voulez agir, défendre ce qui est à vous et vous lancer. Donner à cette force une issue dans le mouvement aide, pour qu’elle ne tourne pas en hâte.",
        4: "Mars en maison 4 de la révolution solaire porte l’énergie vers les affaires de la maison : des travaux, un déménagement ou des changements actifs en famille. Il est bon de surveiller en douceur la tension avec les proches.",
        7: "Mars en maison 7 de la révolution solaire avive les relations : plus de passion, et plus de disputes aussi. Une conversation honnête et ouverte aide à changer la tension en action commune.",
        10: "Mars en maison 10 de la révolution solaire dirige votre énergie vers la carrière : c’est une année d’ambition, de concurrence et de pas décidés vers vos buts.",
    },
    "Jupiter": {
        1: "Jupiter en maison 1 de la révolution solaire ouvre une année d’optimisme et de possibilités nouvelles : plus de foi en vous et plus d’envie de grandir. Il vaut la peine de saisir les occasions sans oublier la mesure.",
        4: "Jupiter en maison 4 de la révolution solaire donne plus d’espace à votre foyer : de meilleures conditions de logement, une arrivée dans la famille ou un sentiment plus profond de sécurité sont possibles.",
        7: "Jupiter en maison 7 de la révolution solaire favorise les unions : des collaborations réussies, l’appui des autres et des relations nouvelles qui agrandissent votre monde.",
        10: "Jupiter en maison 10 de la révolution solaire soutient votre carrière : croissance, reconnaissance et nouvelles possibilités professionnelles. C’est une bonne année pour viser plus haut.",
    },
    "Saturn": {
        1: "Saturne en maison 1 de la révolution solaire rend l’année plus sérieuse : plus de responsabilité, de maturité et de besoin de discipline. Ce que vous construirez cette année sera une base solide.",
        4: "Saturne en maison 4 de la révolution solaire vous demande de renforcer vos fondations : responsabilité du foyer ou de la famille, mise en ordre de votre espace et de votre appui intérieur.",
        7: "Saturne en maison 7 de la révolution solaire éprouve la solidité des relations : comptent l’honnêteté, les accords et les décisions mûres. Ce qui tiendra cette année deviendra plus fiable.",
        10: "Saturne en maison 10 de la révolution solaire signifie une année de travail sérieux dans votre carrière : plus d’obligations, et aussi une occasion de consolider ce qui est acquis.",
    },
    "Uranus": {
        1: "Uranus en maison 1 de la révolution solaire apporte une année de changements et de liberté : vous voulez du neuf, dans votre image comme dans votre façon de vivre. Cette année, l’inattendu vous pousse à vivre comme vous le voulez, et non par habitude.",
        4: "Uranus en maison 4 de la révolution solaire peut changer le fonctionnement de votre foyer. Un déménagement, des circonstances nouvelles en famille ou l’envie de plus de liberté dans votre propre espace sont possibles.",
        7: "Uranus en maison 7 de la révolution solaire apporte des surprises dans les relations : des gens nouveaux, des changements dans les unions et un besoin de plus de liberté auprès des autres.",
        10: "Uranus en maison 10 de la révolution solaire peut changer votre chemin professionnel : des occasions inattendues, de nouvelles directions et l’envie de travailler à votre manière.",
    },
    "Neptune": {
        1: "Neptune en maison 1 de la révolution solaire rend l’année plus sensible et plus rêveuse : plus d’inspiration et d’intuition, des limites moins nettes. Ménager vos forces et vous fier à votre perception intérieure aide.",
        4: "Neptune en maison 4 de la révolution solaire enveloppe le foyer et la famille d’une ambiance subtile. Le besoin de solitude et d’harmonie grandit, et certaines affaires de la maison peuvent rester en suspens.",
        7: "Neptune en maison 7 de la révolution solaire donne aux relations du romantisme et de la compassion : il importe de voir la personne à vos côtés telle qu’elle est, et pas seulement telle que vous aimeriez la voir.",
        10: "Neptune en maison 10 de la révolution solaire vous invite à chercher du sens et de l’inspiration dans votre travail : c’est bon pour les métiers de création et de soin, et préciser vos buts de temps en temps aide.",
    },
    "Pluto": {
        1: "Pluton en maison 1 de la révolution solaire fait de celle-ci une année de renouveau profond. Votre regard sur vous change, et vous gagnez en force intérieure.",
        4: "Pluton en maison 4 de la révolution solaire touche vos racines : les histoires de famille, le foyer et votre sentiment le plus profond de sécurité changent depuis la base.",
        7: "Pluton en maison 7 de la révolution solaire intensifie les relations. Des questions de confiance, de pouvoir et d’intimité remontent à la surface, et les liens peuvent changer en profondeur.",
        10: "Pluton en maison 10 de la révolution solaire peut changer en profondeur votre carrière et votre place dans le monde : c’est une année d’influence, de responsabilité et de buts repensés.",
    },
}

# --- les aspects de la révolution solaire au thème natal ----------------------------------------------------------------
NATAL_TITLE = "La révolution solaire et votre thème natal"
NATAL_INTRO = ("Les aspects jusqu’à 3° entre les planètes de la révolution solaire et les planètes et points de votre thème natal. Ils "
               "montrent quels côtés de votre nature cette année touche le plus. Le Soleil de la révolution solaire est chaque année à sa "
               "place natale, et Uranus, Neptune et Pluton avancent lentement et se décrivent dans les transits. C’est pourquoi on retient "
               "ici ces points de la révolution solaire : la Lune, Mercure, Vénus, Mars, Jupiter, Saturne, l’Ascendant et le MC.")
NATAL_NONE = ("Cette année, les planètes de la révolution solaire ne forment pas d’aspects proches avec votre thème natal. L’année avance de "
              "façon plus égale, et ses sujets se déploient surtout à travers les maisons de la révolution solaire.")
YEAR_RULER_HOUSE = {
    1: "Le maître de l’année en maison 1 de la révolution solaire : l’année demande des décisions personnelles, du soin pour le corps et peut-être un style nouveau. En pratique : Fixez-vous vos propres buts pour l’année et ne remettez pas ce que vous voulez commencer depuis longtemps par vous-même.",
    2: "Le maître de l’année en maison 2 de la révolution solaire : l’année tourne autour de l’argent, des revenus, des biens et de l’estime de soi. En pratique : Faites un plan d’argent pour l’année et investissez dans des compétences pour lesquelles on vous paie volontiers.",
    3: "Le maître de l’année en maison 3 de la révolution solaire : l’année est pleine de conversations, d’apprentissage, de petits trajets et d’échanges avec des frères, des sœurs ou des voisins. En pratique : Inscrivez-vous à un cours court ou mettez-vous à écrire, et vérifiez avec soin les papiers et les accords.",
    4: "Le maître de l’année en maison 4 de la révolution solaire : l’essentiel de l’année touche au foyer, à la famille, à votre lieu de vie et à vos parents. En pratique : Planifiez ce qu’il y a à faire à la maison et le temps avec votre famille, et aménagez chez vous un coin tranquille pour vous.",
    5: "Le maître de l’année en maison 5 de la révolution solaire : l’année parle de joie, de création, d’amour et d’enfants. En pratique : Réservez du temps à un loisir ou à un projet créatif et permettez-vous d’en profiter sans culpabilité.",
    6: "Le maître de l’année en maison 6 de la révolution solaire : l’année tourne autour du travail, du rythme quotidien et de la santé. En pratique : Mettez de l’ordre dans vos journées et vos affaires de travail, et faites les examens de prévention que vous remettez.",
    7: "Le maître de l’année en maison 7 de la révolution solaire : l’année passe par les unions, le mariage, les associations, les contrats et parfois les désaccords ouverts. En pratique : Faites des accords clairs et par écrit, et, si vous partagez votre vie avec quelqu’un, parlez de vos projets communs pour l’année.",
    8: "Le maître de l’année en maison 8 de la révolution solaire : l’année touche l’argent partagé, les prêts, l’intimité et les changements profonds. En pratique : Mettez en ordre vos dettes et l’argent partagé, et laissez partir ce qui est déjà fini.",
    9: "Le maître de l’année en maison 9 de la révolution solaire : l’année vous appelle à étudier, à voyager et à revoir vos idées. En pratique : Préparez un voyage ou un cours et cherchez une personne ou un livre qui élargisse votre vision du monde.",
    10: "Le maître de l’année en maison 10 de la révolution solaire : l’année parle de carrière, de position et de réussites visibles. En pratique : Fixez-vous un but professionnel pour l’année et préparez-vous à prendre plus de responsabilité.",
    11: "Le maître de l’année en maison 11 de la révolution solaire : l’année passe par les amis, les équipes et les projets d’avenir. En pratique : Rejoignez des communautés et des projets communs, et nommez un rêve que vous voulez rapprocher cette année.",
    12: "Le maître de l’année en maison 12 de la révolution solaire : l’année est plus silencieuse et plus tournée vers l’intérieur, avec du repos, un bilan et des sentiments à digérer. En pratique : Prévoyez plus de temps pour récupérer et terminez de vieilles tâches au lieu d’en prendre beaucoup de nouvelles à la fois.",
}

SUN_STEP = {
    1: "En pratique : Choisissez un but personnel pour l’année (votre corps, votre style, un projet nouveau) et commencez dans le mois qui suit votre anniversaire.",
    2: "En pratique : Décidez combien vous voulez gagner et épargner cette année, et regardez pour quoi on vous paie le plus volontiers.",
    3: "En pratique : Prenez l’habitude d’apprendre quelque chose chaque semaine et de noter vos idées, et ne remettez pas les conversations importantes.",
    4: "En pratique : Consacrez l’année à rendre votre logement plus commode et à soigner vos relations familiales ; même une petite réparation ou un dîner partagé compte.",
    5: "En pratique : Commencez le projet créatif ou le loisir que vous remettez depuis longtemps, et faites chaque semaine une chose juste pour le plaisir.",
    6: "En pratique : Choisissez deux ou trois habitudes saines pour l’année (sommeil, mouvement, repas) et adoptez-les peu à peu.",
    7: "En pratique : Soignez les relations et les accords ; si vous partagez votre vie avec quelqu’un, parlez de ce que chaque personne attend de cette année.",
    8: "En pratique : Revoyez l’argent partagé, les dettes et les assurances, et permettez-vous de laisser partir ce qui a fait son temps.",
    9: "En pratique : Préparez un voyage ou un cours qui élargisse vos horizons, et notez au début de l’année en quoi vous croyez.",
    10: "En pratique : Mettez en mots un but professionnel pour l’année et montrez vos résultats aux personnes dont dépend votre progression.",
    11: "En pratique : Cherchez des esprits proches (un club, une équipe, une communauté) et notez un rêve que vous voulez rapprocher avant votre prochain anniversaire.",
    12: "En pratique : Laissez plus de temps libre dans votre agenda, faites le bilan des dernières années et gardez des forces pour le nouveau cycle.",
}

MOON_STEP = {
    1: "En pratique : Les jours de fatigue, ne vous chargez pas trop, et dites sans détour ce dont vous avez besoin sur le moment.",
    2: "En pratique : Gardez une petite réserve d’argent, qui apaise tout particulièrement cette année, et n’achetez pas pour chasser la tristesse.",
    3: "En pratique : Parlez de vos sentiments avec vos proches ou tenez un journal ; les émotions de cette année deviennent ainsi plus claires.",
    4: "En pratique : Passez plus de temps à la maison et avec votre famille et, si vous le pouvez, aménagez chez vous un coin rien que pour vous.",
    5: "En pratique : Offrez-vous de petits plaisirs chaque semaine : une promenade, une activité créative, du temps avec des enfants ou un être cher.",
    6: "En pratique : Veillez à votre sommeil et à vos repas ; cette année, le corps montre le premier que le moment est difficile.",
    7: "En pratique : Dites sans détour à vos proches ce qui vous manque, et n’attendez pas qu’on devine votre humeur sans paroles.",
    8: "En pratique : Pour les conversations franches, choisissez des personnes de vraie confiance, et donnez du temps aux sentiments forts.",
    9: "En pratique : Quand tout vous semble étroit, changez d’air : un voyage, ou même un nouveau chemin pour rentrer, vous rend l’équilibre.",
    10: "En pratique : Séparez les soucis du travail des soucis personnels, et ne laissez pas l’avis des autres au travail décider de votre humeur.",
    11: "En pratique : Restez près des amis avec qui vous sentez de la chaleur, et n’ayez pas peur de demander un appui.",
    12: "En pratique : Avant de dormir, mettez sur papier les pensées inquiètes, et prenez les décisions importantes de jour, après le repos.",
}

SR_PHASE_TITLE = "La phase lunaire de la révolution solaire : {name}"
SR_PHASE_LINE = "La Lune de la révolution solaire a parcouru {angle}° de son cycle depuis la nouvelle lune (le cycle complet fait 360°)."
SR_PHASE = [
    ("une année de nouvelle lune", "L’année ressemble au début d’un nouveau cycle : des projets nouveaux apparaissent, et les résultats viendront plus tard. En pratique : Commencez et essayez sans attendre de résultats rapides."),
    ("une année de premier croissant", "Une année où le nouveau se fraie à peine un chemin entre les vieilles habitudes et les doutes. En pratique : Protégez vos projets de la critique des autres et faites de petits pas chaque jour."),
    ("une année de premier quartier", "Une année d’action et de décisions : il faudra franchir des obstacles et choisir. En pratique : Ne remettez pas les décisions importantes, et divisez les grands changements en pas concrets."),
    ("une année de lune gibbeuse", "Une année pour polir : ce qui est commencé demande des améliorations et de la patience. En pratique : Donnez leur forme à vos travaux, et décidez à l’avance quand ce sera « assez bien »."),
    ("une année de pleine lune", "La Lune et le Soleil de la révolution solaire se font face : l’année apporte des résultats, de la clarté et des rencontres où beaucoup de choses deviennent visibles. En pratique : Faites le bilan, montrez ce que vous avez fait et cherchez l’équilibre entre vos souhaits et les besoins de vos proches."),
    ("une année de lune disséminante", "Une année pour partager l’expérience : enseigner, raconter, transmettre ce que vous avez fait. En pratique : Donnez à votre expérience une forme qui se partage : un cours, un texte, un conseil."),
    ("une année de dernier quartier", "Une année de révision : les vieilles croyances et tâches ne conviennent plus, et vous voulez un changement. En pratique : Revoyez vos engagements et laissez ce qui n’est plus à vous."),
    ("une année de lune balsamique", "La Lune de la révolution solaire termine son cycle avant une autre nouvelle lune : c’est une année de clôture, de silence et de préparation à autre chose. En pratique : Terminez ce que vous avez commencé, reposez-vous et écoutez les idées qui viennent dans le calme."),
]

ANGULAR_STEP = {
    "Mercury": "En pratique : Cette année, vérifiez avec soin les papiers et les accords, et notez les idées pendant qu’elles sont fraîches.",
    "Venus": "En pratique : Prévoyez des rencontres, des fêtes et de la beauté au quotidien ; cette année, elles vous soutiennent plus que d’habitude.",
    "Mars": "En pratique : Donnez à votre énergie une issue dans le sport ou le travail physique, et ne prenez pas de décisions sous la colère.",
    "Jupiter": "En pratique : Profitez des occasions, comparez les promesses aux chiffres et n’en prenez pas trop.",
    "Saturn": "En pratique : Prenez les responsabilités peu à peu, planifiez avec de la marge et n’oubliez pas de vous reposer.",
    "Uranus": "En pratique : Laissez une place aux surprises dans vos plans, et n’abattez pas l’ancien avant que le nouveau apparaisse.",
    "Neptune": "En pratique : Vérifiez les faits avant de faire confiance, et donnez à votre imagination une issue dans la création ou la musique.",
    "Pluto": "En pratique : Remarquez ce qui demande un changement profond, et changez-le avec conscience, pas à pas, et non de force.",
}

SR_STEP = {
    "Moon": {"conj": "En pratique : Écoutez avec attention ce que vous ressentez et ne le cachez pas à vos proches.",
             "soft": "En pratique : Appuyez-vous sur ce soutien quand la fatigue vient ; il vous aide à récupérer plus facilement.",
             "hard": "En pratique : Quand les émotions montent, faites une pause et veillez d’abord à votre sommeil et à votre calme."},
    "Mercury": {"conj": "En pratique : Notez vos pensées et vos idées ; cette année, elles tombent particulièrement juste.",
                "soft": "En pratique : Profitez de votre aisance pour parler et apprendre, et entendez-vous sur l’essentiel.",
                "hard": "En pratique : Reposez la question et précisez avant de conclure, et ne discutez pas dans la hâte."},
    "Venus": {"conj": "En pratique : Apportez de la beauté et des rencontres agréables dans votre vie ; cette année, elles vous nourrissent.",
              "soft": "En pratique : Profitez de l’année pour vous réconcilier, rencontrer des gens et tout ce qui donne du plaisir.",
              "hard": "En pratique : Précisez honnêtement ce que vous voulez avant de céder pour la paix ou de dépenser sur un coup de tête."},
    "Mars": {"conj": "En pratique : Entreprenez avec énergie, et donnez-vous une issue physique pour que l’élan ne devienne pas de l’irritation.",
             "soft": "En pratique : Cette année, la détermination marche bien : commencez ce que vous remettez depuis longtemps.",
             "hard": "En pratique : Dans une dispute, faites une pause avant de répondre, et mettez la tension dans le sport ou le travail."},
    "Jupiter": {"conj": "En pratique : Ouvrez-vous aux nouvelles possibilités, et veillez à ne pas trop promettre.",
                "soft": "En pratique : Dites « oui » aux occasions qui se présentent ; cette année, elles réussissent souvent.",
                "hard": "En pratique : Gardez la mesure, car il est facile d’en faire trop, dans les dépenses comme dans les attentes."},
    "Saturn": {"conj": "En pratique : Prenez les responsabilités peu à peu et planifiez avec de la marge.",
               "soft": "En pratique : Construisez à long terme ; cette année, l’effort donne des résultats durables.",
               "hard": "En pratique : N’exigez pas tout de vous à la fois ; divisez la tâche en étapes et fêtez chacune."},
    "Ascendant": {"conj": "En pratique : Montrez ouvertement cette part de vous ; cette année, on la remarque au premier regard.",
                  "soft": "En pratique : Profitez de la facilité avec laquelle vous montrez ce côté cette année, et essayez du neuf.",
                  "hard": "En pratique : Remarquez où le style de l’année heurte votre façon habituelle d’agir, et cherchez un juste milieu plutôt que les extrêmes."},
    "Medium_Coeli": {"conj": "En pratique : Liez ce côté de vous à votre travail ou à votre rôle public ; cette année, il peut entrer dans votre carrière.",
                     "soft": "En pratique : Servez-vous de cet appui pour faire des pas professionnels et obtenir des résultats visibles.",
                     "hard": "En pratique : Cherchez comment unir les exigences du travail et cette part de vous, sans sacrifier l’une à l’autre."},
}
