"""Transits en français (02.01.2027) : les mêmes planètes, périodes et tables que texts_transits (et texts_transits_es),
écrits en français avec la voix pratique. fr_transits.py compose la lecture avec les données de transits.py et ces textes.
On dit « vous », sans genre de qui lit ; français international, guillemets « … ».

TRANSIT_TEXT[planète][point][nature] : le texte d’auteur de chaque transit. Sa première phrase a la forme « Saturne met
votre Soleil à l’épreuve : <une phrase complète> » : fr_transits peut donc faire de la partie après les deux-points la
conclusion (« C’est pourquoi <phrase> »). Les textes dont la première phrase n’a pas de deux-points (les retours et les
points de contrôle d’un cycle) se montrent entiers. Mars vient de texts_month_fr.MARS_TEXT.
"""
import texts_month_fr as TME

TRANSITS_TITLE = "Transits : votre thème natal et le ciel"
TRANSITS_SUMMARY = ("Les transits comparent la position des planètes à la date choisie avec votre thème natal. Ils ne décident pas des "
                    "événements : ils décrivent le climat d’une période, les sujets qui passent au premier plan, ce qui vient plus "
                    "facilement et ce qui demande plus d’effort. On regarde ici Mars, Jupiter, Saturne, Uranus, Neptune et Pluton, les "
                    "planètes dont les transits durent de quelques jours à plusieurs mois.")

TODAY_TITLE = "Le ciel à la date choisie"
TODAY_INTRO = ("Les aspects en vigueur à cette date : une planète du ciel se trouve à moins de 3° d’un angle exact avec un point de votre "
               "thème. « Appliquant » signifie que l’aspect gagne encore en force ; « séparant », qu’il s’éteint déjà.")
TODAY_NONE = ("À cette date, aucune planète lente ne forme d’aspect avec votre thème. C’est une période plus calme, où vous pouvez vivre à "
              "votre propre rythme.")

HOUSES_NOW_TITLE = "Où sont les planètes lentes en ce moment"
HOUSES_NOW_INTRO = ("Chaque planète du ciel traverse une maison de votre thème et éclaire son sujet. Plus la planète est lente, plus cela "
                    "dure : Jupiter, environ un an ; Saturne, de deux à trois ans ; Uranus, Neptune et Pluton, de nombreuses années.")
HOUSE_NOW_TITLE = "{planet} {loc}{retro} : votre maison {h}"
RETRO_MARK = " (rétrograde)"

YEAR_TITLE = "Les 12 prochains mois : les planètes lentes"
YEAR_INTRO = ("Les transits des planètes lointaines à votre thème : à ses planètes, à l’Ascendant et au MC. Ce sont des périodes de "
              "plusieurs semaines ou mois. Pour chacune, vous voyez quand elle est en vigueur et quand l’aspect est exact. Si une planète "
              "fait une boucle à cause de son mouvement rétrograde, il peut y avoir plusieurs dates exactes. Chaque transit se sent le "
              "plus dans les semaines autour de la date exacte : le sujet grandit jusqu’à elle, puis s’adoucit peu à peu, et vous pouvez "
              "faire le bilan de ce qui a changé.")
YEAR_NONE = "Ces 12 prochains mois, les planètes lointaines ne forment pas d’aspect avec votre thème."
MARS_TITLE = "Les 12 prochains mois : Mars"
MARS_INTRO = ("Mars avance vite : ses transits durent de quelques jours à quelques semaines. Ce sont de courtes vagues d’énergie, et il est "
              "utile de savoir quand vous avez plus de force et d’élan, et quand la patience est préférable. Chacune se sent le plus dans "
              "les jours autour de la date exacte.")
MARS_NONE = "Ces 12 prochains mois, Mars ne forme pas d’aspect avec votre thème."
TIMELINE_NOTE = ("Chaque barre montre quand un transit est en vigueur, et un point marque le jour de l’aspect exact. La ligne pointillée est "
                 "la date choisie. Passez le curseur sur une barre pour voir les dates exactes, et cliquez dessus pour lire le texte de "
                 "ce transit.")
TIMELINE_SLOW_TAB, TIMELINE_MARS_TAB = "L’année sur un graphique", "Le graphique de Mars"
CHART_TAB = "Roue"
YEAR_GRAPH = "L’année sur un graphique"

MOTION = {"Applying": "appliquant", "Separating": "séparant", "Static": "exact", "Fixed": "exact"}
NOW_ORB = "Orbe en ce moment : {orb}°"
NOW_MOTION = " ; l’aspect est {motion}."
NEAR_EXACT = "au plus près le"

PERIOD_BOTH = "En vigueur du {a} au {b}."
PERIOD_END = "En vigueur depuis plus d’un an, jusqu’au {b}."
PERIOD_START = "En vigueur à partir du {a}, et encore plus d’un an après la date choisie."
ALL_PERIOD = "A commencé avant la date choisie et durera encore plus d’un an après elle."
PERIOD_EXACT = " Exact le {dates}."
PERIOD_NEAR = " Au plus près le {d} (à {orb}°)."

STEP_MAIN = "L’essentiel"
STEP_NEAR = "Autour du {dates}"
SEE_TODAY = "L’interprétation et les conseils sont dans « Le ciel à la date choisie »."
SEE_TODAY_LINK = "« Le ciel à la date choisie »"

GLANCE_NOW = "En vigueur à la date choisie"
GLANCE_NEXT = "Prochain aspect exact"
GLANCE_SLOW = "Planètes lentes sur 12 mois"
COUNT = {"transit": ("transit", "transits"), "period": ("période", "périodes")}

# --- la planète traverse votre maison : TRANSIT_HOUSE[planète][maison] (« Où sont les planètes lentes ») -------------
TRANSIT_HOUSE = {
    "Mars": {
        1: "En ce moment, vous avez plus d’énergie et d’élan que d’habitude : l’envie vient d’agir, de commencer et de vous montrer. C’est un bon moment pour le sport et les pas audacieux ; remarquez seulement quand l’élan devient de la brusquerie.",
        2: "En ce moment, votre force va vers l’argent et les affaires matérielles : vous voulez gagner davantage et disposer de vos propres moyens. Surveiller les dépenses aide, car des achats impulsifs sont possibles aussi.",
        3: "En ce moment, vos pensées et vos mots sont plus rapides et plus vifs : beaucoup de conversations, de messages, de sorties et de démarches près de chez vous. C’est utile pour négocier et apprendre ; dans les discussions, soignez le ton.",
        4: "En ce moment, votre énergie se tourne vers la maison : travaux, rangement, déménagement ou affaires de famille intenses. Des tensions avec vos proches sont possibles ; faire quelque chose de physique en commun aide alors plus que discuter.",
        5: "En ce moment, vous voulez jouer, créer et aimer : plus de passion, d’enthousiasme et d’envie de profiter de la vie. C’est un bon moment pour les loisirs, le sport et le romantisme ; gardez la tête froide quand vous prenez un risque.",
        6: "En ce moment, votre force va au travail et aux tâches de tous les jours : vous pouvez faire beaucoup, à condition de ne pas vous surcharger. Ajouter du mouvement à vos journées aide, ainsi que d’écouter les signes de fatigue.",
        7: "En ce moment, les relations et les collaborations s’animent : plus de passion, plus d’initiative des deux côtés, et aussi plus de risques de dispute. Une conversation sincère et directe aide à faire de la tension une action commune.",
        8: "En ce moment, votre énergie va en profondeur : l’intimité, l’argent partagé et la confiance passent au premier plan. C’est un bon moment pour régler des dettes ou des affaires communes et pour regarder avec sincérité ce qui vous pousse.",
        9: "En ce moment, vous voulez aller plus loin et voir plus large : voyages, études, idées audacieuses et défense de vos convictions. Laisser aussi une place à l’avis des autres aide.",
        10: "En ce moment, votre énergie se tourne vers la carrière et les buts : beaucoup d’ambition, d’initiative et d’envie d’aboutir. C’est un bon moment pour des pas professionnels décidés ; gardez plus de diplomatie avec ceux qui décident.",
        11: "En ce moment, votre force va aux projets communs, aux amitiés et aux plans d’avenir : vous voulez agir avec des gens qui pensent comme vous. Ne pas tout porter et partager les rôles aide.",
        12: "En ce moment, votre énergie est plus calme et tournée vers le dedans : moins de force pour le monde extérieur, plus de besoin de repos. C’est un bon moment pour le mouvement doux, pour clore des affaires et pour un travail qui ne se voit pas tout de suite.",
    },
    "Jupiter": {
        1: "Cette année apporte plus de confiance en vous et d’optimisme : vous voulez grandir, essayer du neuf et vous montrer davantage. Les occasions viennent plus facilement, et le sens de la mesure évite de les gaspiller.",
        2: "Cette période favorise l’argent et la conscience de votre valeur : de nouvelles sources de revenus et de moyens apparaissent. Investissez dans ce qui compte vraiment, et ne confondez pas générosité et gaspillage.",
        3: "Cette période élargit votre cercle et vos connaissances : nouveaux cours, livres, trajets et contacts utiles près de vous. C’est un bon moment pour apprendre, écrire et partager vos idées.",
        4: "Cette période apporte de l’espace et de la chaleur à votre foyer et à votre famille : il est possible d’embellir le logement, de trouver mieux ou d’accueillir quelqu’un de nouveau. Votre sentiment intérieur de sécurité grandit aussi.",
        5: "Cette période est généreuse en joie, en création et en amour : plus de plaisir, d’inspiration et de légèreté. C’est un bon moment pour le romantisme, les projets créatifs et le temps passé avec des enfants.",
        6: "Cette période améliore votre travail et votre rythme quotidien : nouvelles tâches, habitudes utiles et plus de satisfaction dans ce que vous faites. Veillez à ce que l’excès de bonnes choses n’abîme pas votre santé.",
        7: "Cette période favorise les relations et les collaborations : de bonnes alliances, l’appui des autres et de nouveaux contacts qui agrandissent votre monde. C’est un bon moment pour les accords et les projets communs.",
        8: "Cette période soutient les moyens partagés et la profondeur : des décisions communes avantageuses et l’appui d’une personne proche ou d’un placement sont possibles. Le changement intérieur vient plus doucement que d’habitude.",
        9: "Cette période élargit vos horizons : les voyages, les études, les convictions nouvelles et la recherche de sens viennent avec une facilité particulière. C’est un bon moment pour rêver grand et sortir de vos limites habituelles.",
        10: "Cette période soutient votre carrière : croissance, reconnaissance et nouvelles possibilités professionnelles. Vos efforts se voient davantage ; parlez donc de vos buts avec plus d’audace.",
        11: "Cette période agrandit votre cercle d’amis et d’esprits proches : les groupes, les réseaux et les projets communs vous soutiennent. C’est un bon moment pour les plans d’avenir et les nouveaux contacts.",
        12: "Cette période est discrète et généreuse à l’intérieur : plus d’intuition, de compassion et de paix. C’est un bon moment pour le repos, la pratique spirituelle et la préparation d’un nouveau cycle.",
    },
    "Saturn": {
        1: "Ces années demandent de la maturité et de la responsabilité envers vous : moins de négligence, plus d’autodiscipline et des décisions claires. Une certaine fatigue est possible, et c’est justement maintenant que se forme une image de vous plus solide.",
        2: "Ces années vous apprennent à gérer l’argent et les moyens avec bon sens : planifier, épargner et bâtir une base financière aide. La conscience de votre valeur mûrit aussi.",
        3: "Ces années demandent de prendre plus au sérieux les études, les mots et les accords : la précision compte, et tenir parole aussi. C’est un bon moment pour apprendre à fond et pour des conversations responsables.",
        4: "Ces années renforcent vos fondations : la responsabilité du foyer, de la famille ou de parents, et la mise en ordre de votre lieu de vie. Ce que vous bâtissez ici vous portera pendant des années.",
        5: "Ces années vous apprennent à prendre plus au sérieux la création et l’amour : la joie demande un effort, et le talent, de la discipline. Ce qui passera cette épreuve sera vraiment à vous.",
        6: "Ces années demandent de l’ordre dans le travail, le rythme et la santé : les habitudes stables et une charge raisonnable comptent. Prendre soin du corps maintenant, c’est investir dans l’avenir.",
        7: "Ces années mettent les relations et les collaborations à l’épreuve : la sincérité, l’engagement et les décisions mûres comptent. Ce qui traverse cette période devient plus fiable.",
        8: "Ces années apprennent la responsabilité dans ce qui est partagé : les dettes, les crédits, l’argent commun et la confiance demandent de l’attention. Le travail intérieur avec les peurs profondes vous donne une force tranquille.",
        9: "Ces années demandent de la profondeur dans votre vision du monde : les études deviennent plus sérieuses, et les convictions s’éprouvent. C’est un bon moment pour une formation qui a une valeur pratique.",
        10: "Ces années sont un temps de travail sérieux dans la carrière : plus d’obligations, et aussi l’occasion de consolider vos réussites et de recevoir la reconnaissance que vous avez méritée.",
        11: "Ces années vous apprennent à bien choisir vos amitiés et vos groupes : restent les liens qui ont une vraie valeur. Les projets d’avenir deviennent plus réalistes et portent plus loin.",
        12: "Ces années sont un temps de bilan et d’achèvement : laisser partir ce qui a fait son temps aide, comme donner plus de place au repos et au travail intérieur. Cela vous prépare à un nouveau cycle.",
    },
    "Uranus": {
        1: "Ces années apportent une soif de renouveau et de liberté : l’image que vous avez de vous, votre style et votre façon de vivre changent. Les tournants inattendus sont ici une invitation à être vous, même si cela surprend les autres.",
        2: "Ces années changent votre rapport à l’argent et aux valeurs : des revenus et des dépenses inattendus sont possibles, ainsi que de nouvelles façons de gagner votre vie. Une réserve d’argent et de la souplesse aident.",
        3: "Ces années renouvellent votre façon de penser et de communiquer : idées neuves, technologie, contacts et trajets inattendus. Vos pensées s’accélèrent, et vous voulez apprendre quelque chose de peu courant.",
        4: "Ces années peuvent changer votre façon de vivre chez vous : déménagement, nouvelles circonstances familiales ou envie de plus de liberté dans votre propre espace. Chercher la stabilité en vous, et pas seulement entre vos murs, aide.",
        5: "Ces années apportent des surprises en amour et en création : nouvelles passions, idées originales et relations qui sortent du moule. C’est un bon moment pour expérimenter.",
        6: "Ces années changent votre travail et votre rythme quotidien : de nouvelles façons de travailler, des horaires souples ou des changements inattendus de tâches sont possibles. Votre corps peut demander des soins peu courants.",
        7: "Ces années apportent des surprises dans les relations : de nouvelles personnes, des changements dans le couple et le besoin de plus de liberté auprès des autres. Se renforcent les relations où chaque personne laisse de la place à l’autre.",
        8: "Ces années apportent des changements inattendus dans les moyens partagés et l’intimité : de brusques tournants financiers et de soudaines découvertes intérieures sont possibles.",
        9: "Ces années renouvellent votre vision du monde : voyages inattendus, enseignements et regards nouveaux qui changent votre image du monde. C’est un bon moment pour sortir de vos convictions habituelles.",
        10: "Ces années peuvent changer votre chemin professionnel : occasions inattendues, directions nouvelles et envie de travailler à votre façon. Laisser une place à la liberté dans votre carrière aide.",
        11: "Ces années renouvellent votre cercle d’amis et de groupes : de nouveaux esprits proches, des projets peu courants et des rêves d’avenir. Certains liens anciens peuvent s’éloigner naturellement.",
        12: "Ces années apportent des changements intérieurs silencieux : découvertes inattendues, nouvelles façons de vous reposer et libération d’anciennes peurs. Beaucoup de choses changent d’abord au-dedans.",
    },
    "Neptune": {
        1: "Ces années vous donnent plus de sensibilité et de rêverie : vous percevez plus finement les gens et l’ambiance, et l’image de vous devient moins nette. Protéger vos limites et faire confiance à votre intuition aide.",
        2: "Ces années brouillent les limites dans les affaires d’argent : vérifiez bien les accords et ne comptez pas sur des promesses. En même temps, vos valeurs deviennent plus subtiles, et l’argent peut venir d’un travail créatif.",
        3: "Ces années ajoutent de l’imagination à votre façon de penser et de communiquer : plus d’images, d’inspiration et de pressentiments. Vérifier les informations aide, car les détails échappent facilement.",
        4: "Ces années entourent votre foyer et votre famille d’une ambiance délicate : plus de besoin de solitude et d’harmonie, tandis que certaines questions familiales peuvent rester en suspens. La maison devient un lieu où reprendre des forces.",
        5: "Ces années inspirent la création et le romantisme : plus de rêverie, d’idéalisme et d’inspiration. Regardez les gens tels qu’ils sont, et laissez votre imagination passer par l’art.",
        6: "Ces années rendent votre corps et votre rythme quotidien plus sensibles : faire attention à vos journées et soigner votre santé par des moyens plus doux aide. Au travail, vous voulez plus de sens.",
        7: "Ces années apportent du romantisme et de la compassion aux relations : une profonde proximité spirituelle est possible, comme l’idéalisation de l’autre. Regarder avec clarté et tendresse la personne qui est près de vous aide.",
        8: "Ces années approfondissent votre sensibilité à l’intimité et à ce que vous partagez : l’intuition est plus forte, et les finances communes demandent une attention particulière. C’est un bon moment pour le travail psychologique.",
        9: "Ces années vous appellent à une recherche spirituelle : inspiration, foi, voyages lointains et images qui portent. Unir le rêve et votre propre expérience aide.",
        10: "Ces années vous invitent à chercher du sens et de l’inspiration dans votre travail : elles conviennent aux métiers créatifs et d’aide. Revoir vos buts de temps en temps aide, car ils peuvent se déplacer.",
        11: "Ces années donnent à l’amitié et aux groupes une teinte idéaliste : vous voulez des rêves partagés et servir à quelque chose. Choisissez avec soin à qui vous faites confiance.",
        12: "Ces années approfondissent votre monde intérieur : l’intuition, les rêves, la méditation et la création passent au premier plan. Il est important de vous donner du temps pour le calme et la récupération.",
    },
    "Pluto": {
        1: "Ces années apportent un renouveau profond de votre personnalité : votre façon de vous voir change, et plus de force intérieure apparaît. Les anciennes images de vous s’éloignent peu à peu.",
        2: "Ces années transforment votre rapport à l’argent et aux valeurs : des changements profonds dans vos finances et une révision de ce qui compte vraiment sont possibles.",
        3: "Ces années approfondissent votre pensée : vous voulez aller au fond des choses, et les mots prennent du poids. Des conversations importantes, qui changent votre façon de voir, sont possibles.",
        4: "Ces années touchent vos racines : les histoires de famille, votre foyer et votre sentiment le plus profond de sécurité changent en leur centre. Ce que vous laissez partir fait place à un nouvel appui.",
        5: "Ces années rendent l’amour et la création plus intenses : passion, attachements forts et un travail créatif qui vous transforme. Se rappeler que l’amour n’a pas besoin de contrôle aide.",
        6: "Ces années changent en profondeur votre travail et votre vie de tous les jours : les vieilles habitudes s’éloignent, et vous faites plus attention à votre santé. C’est un bon moment pour renouveler votre rythme à la racine.",
        7: "Ces années rendent les relations plus profondes et plus intenses : la confiance, le pouvoir et la proximité remontent à la surface. Une relation de couple ou de travail peut changer en profondeur.",
        8: "Ces années approfondissent tout ce qui touche à l’intimité, aux moyens partagés et au changement intérieur. C’est un temps de transformations profondes, après lesquelles une force nouvelle apparaît.",
        9: "Ces années changent votre vision du monde : les convictions s’éprouvent, et la recherche de sens devient profonde et personnelle. Les voyages et les études peuvent marquer un tournant.",
        10: "Ces années peuvent changer en profondeur votre carrière et votre place dans le monde : plus d’influence, plus de responsabilité et une révision de vos buts. Votre force devient plus visible.",
        11: "Ces années transforment votre cercle d’amis et de groupes : les liens profonds restent, et le travail commun peut avoir un grand effet. Vos rêves d’avenir changent aussi.",
        12: "Ces années approfondissent votre travail intérieur : les vieilles peurs et ce qui était caché viennent à la lumière, pour que vous puissiez les laisser partir. C’est une libération lente et profonde.",
    },
}

# --- le texte d’auteur de chaque transit ------------------------------------------------------------------------------
TRANSIT_TEXT = {
    "Mars": TME.MARS_TEXT,
    "Jupiter": {
        "Sun": {
            "conj": "Jupiter passe sur votre Soleil, l’un des transits les plus généreux : votre confiance en vous grandit, et de nouvelles possibilités apparaissent, avec l’envie d’une vie plus pleine. Voyez grand ; ne prenez seulement pas plus que vous ne pouvez tenir.",
            "soft": "Jupiter soutient votre Soleil : c’est une période de chance, d’optimisme et d’appui. Les portes s’ouvrent plus facilement que d’habitude, et faire un pas en avant aide plus qu’attendre.",
            "hard": "Jupiter secoue votre Soleil : l’envie de grandir est forte, avec le risque de surestimer vos forces ou de trop promettre. Cette période donne l’occasion de grandir si vous unissez l’élan et le réalisme.",
        },
        "Moon": {
            "conj": "Jupiter réchauffe votre Lune : votre cœur s’ouvre, et vous voulez du confort, de la famille et de la générosité envers vous. Des changements à la maison sont possibles : un déménagement, des travaux ou quelqu’un de nouveau dans la famille.",
            "soft": "Jupiter soutient votre Lune : vous sentez plus de calme au-dedans, et il est plus facile de faire confiance et de recevoir un appui. C’est un bon moment pour les affaires de la maison et tout ce qui vous nourrit.",
            "hard": "Jupiter amplifie votre Lune sans mesure : les sentiments peuvent déborder, la joie comme l’inquiétude. Remarquez où le soin devient excès, et gardez la mesure dans les dépenses et les promesses.",
        },
        "Ascendant": {
            "conj": "Jupiter passe sur votre Ascendant : vous montrez plus d’ouverture et d’assurance, et les occasions nouvelles viennent plus à vous. Cette période apporte souvent de nouveaux contacts, des voyages ou un regard neuf sur vous.",
            "soft": "Jupiter soutient votre Ascendant : il est plus facile de nouer des contacts et de vous montrer. Les gens viennent plus volontiers à votre rencontre, et il est bon d’en profiter.",
            "hard": "Jupiter met votre Ascendant sous tension depuis un angle difficile : vous voulez plus que ce que permettent les circonstances. La croissance est possible si vous tenez vos accords avec les autres et ne vous dispersez pas.",
        },
        "Medium_Coeli": {
            "conj": "Jupiter passe sur votre MC, l’une des périodes les plus favorables pour la carrière et la reconnaissance. Une promotion, des projets nouveaux ou un rôle visible sont possibles. Préparez-vous à dire « oui ».",
            "soft": "Jupiter soutient votre MC : vos affaires professionnelles progressent, et vos efforts se remarquent. C’est un bon moment pour les plans d’avenir et les nouveaux contacts de travail.",
            "hard": "Jupiter met votre MC sous tension : vos ambitions grandissent, avec une distance entre ce que vous voulez et ce qui est possible. Vérifier que les plans sont réalistes aide, comme ne pas sacrifier la vie de la maison à un succès rapide.",
        },
        "Mercury": {
            "conj": "Jupiter passe sur votre Mercure : votre pensée s’élargit, et des idées nouvelles apparaissent, avec l’envie d’apprendre et de partager ce que vous savez. C’est un bon moment pour étudier, écrire et négocier ; ne prenez seulement pas tout à la fois.",
            "soft": "Jupiter soutient votre Mercure : les conversations et les accords se passent bien, et apprendre devient facile. Ces semaines favorisent les voyages, l’écriture et les nouveaux contacts.",
            "hard": "Jupiter secoue votre Mercure : les idées sont nombreuses, et il est facile de se disperser ou de trop promettre. Lisez bien les conditions et gardez du temps pour les détails.",
        },
        "Venus": {
            "conj": "Jupiter rencontre votre Vénus, l’un des transits les plus agréables : la vie se remplit d’amour, de joie, de beauté et de générosité. C’est un bon moment pour les relations, la création et les achats agréables, tant que vous gardez la mesure.",
            "soft": "Jupiter et votre Vénus sont en harmonie : les relations se réchauffent, et la vie paraît plus généreuse. Ces semaines conviennent aux rencontres, aux fêtes et à tout ce qui donne du plaisir.",
            "hard": "Jupiter et votre Vénus sont en tension : vous voulez plus de plaisir qu’il ne vous en faut, et il est facile d’exagérer les dépenses ou les attentes. La joie dure quand le sens de la mesure l’accompagne.",
        },
        "Mars": {
            "conj": "Jupiter renforce votre Mars : le courage, l’énergie et l’envie d’agir en grand apparaissent. C’est un bon moment pour lancer de grands projets ; ne surestimez seulement pas ce que peut votre corps.",
            "soft": "Jupiter soutient votre Mars : vos efforts rapportent généreusement, et votre initiative trouve un appui. Ces semaines sont bonnes pour le sport, les voyages et les pas audacieux.",
            "hard": "Jupiter secoue votre Mars : de la hâte, trop de risques ou l’envie de prouver que vous avez raison sont possibles. L’énergie ne manque pas, et la diriger vers un seul but aide.",
        },
        "Jupiter": {
            "conj": "Jupiter revient à sa place dans votre thème, et un nouveau cycle de croissance de douze ans commence. C’est un bon moment pour décider où vous voulez grandir et pour semer en vue des années à venir.",
            "soft": "Jupiter soutient votre Jupiter natal : votre confiance en vous se renforce, et les occasions viennent naturellement. C’est un bon moment pour les études, les voyages et les plans qui élargissent votre horizon.",
            "hard": "Jupiter met votre Jupiter natal à l’épreuve. C’est un point de contrôle du cycle de douze ans, où l’on voit quels projets ont grandi et lesquels sont à repenser. Ne pas vous disperser et choisir l’essentiel aide.",
        },
        "Saturn": {
            "conj": "Jupiter passe sur votre Saturne : les limites se desserrent, et les projets à long terme ont l’occasion de grandir. C’est un bon moment pour faire avancer une chose bloquée depuis longtemps.",
            "soft": "Jupiter soutient votre Saturne : l’optimisme et le réalisme vont ensemble, et vos plans sont à la fois audacieux et réalisables. Ces semaines favorisent les pas sérieux dans la carrière.",
            "hard": "Jupiter met votre Saturne sous tension : l’envie de grandir se heurte à des obligations ou à des moyens limités. Chercher un équilibre entre le risque et la prudence aide.",
        },
        "Uranus": {
            "conj": "Jupiter touche votre Uranus : des occasions inattendues, des idées soudaines et l’envie de liberté apparaissent. C’est un bon moment pour des changements audacieux et de nouvelles directions, surtout celles qui mûrissent depuis longtemps.",
            "soft": "Jupiter soutient votre Uranus : la chance vient par le neuf, l’insolite et l’original. Ces semaines favorisent les essais, la technologie et les nouveaux contacts.",
            "hard": "Jupiter secoue votre Uranus : vous voulez de brusques changements, et il est facile de se presser. Distinguer une vraie occasion de la tentation de tout quitter aide.",
        },
        "Neptune": {
            "conj": "Jupiter passe sur votre Neptune : les rêves, la compassion, l’inspiration et la recherche spirituelle se renforcent. C’est un bon moment pour créer et aider les autres ; vérifiez seulement que les promesses sont réalistes.",
            "soft": "Jupiter soutient votre Neptune : l’intuition et l’imagination travaillent pour vous, et votre générosité vous revient en gentillesse. Ces semaines favorisent l’art, le repos près de l’eau et le calme.",
            "hard": "Jupiter brouille votre Neptune : il est facile d’idéaliser des personnes ou des projets et de manquer des détails importants. Laissez une place aux rêves, et décidez d’après les faits.",
        },
        "Pluto": {
            "conj": "Jupiter touche votre Pluton : de la force, de l’ambition et l’envie d’un changement profond apparaissent. C’est un bon moment pour de grands buts et pour le travail avec les moyens dont vous disposez ; rappelez-vous d’user du pouvoir avec éthique.",
            "soft": "Jupiter soutient votre Pluton : votre force intérieure grandit, et vous pouvez changer quelque chose d’essentiel dans votre vie. Ces semaines favorisent le travail en profondeur sur vous et les décisions financières.",
            "hard": "Jupiter met votre Pluton sous tension : vos ambitions grandissent, et une rivalité d’influence ou une pression excessive sont possibles. Ne pas chercher à tout contrôler et choisir des chemins honnêtes aide.",
        },
    },
    "Saturn": {
        "Sun": {
            "conj": "Saturne passe sur votre Soleil, une période de bilan et de maturité : la responsabilité grandit, et ce qui a été bâti sur une base fragile se voit mieux. C’est le temps de poser des fondations pour les années à venir ; l’énergie peut baisser, protégez donc votre rythme et votre repos.",
            "soft": "Saturne soutient votre Soleil : vos efforts donnent des résultats durables, et vos décisions sont mûres. C’est un bon moment pour les projets à long terme, les études et tout ce qui demande de la constance.",
            "hard": "Saturne met votre Soleil à l’épreuve : des obstacles, de la fatigue ou l’impression que tout coûte davantage peuvent apparaître. Cette période éprouve ce que vous bâtissez et aide à laisser partir le superflu ; la patience est ici votre meilleure ressource.",
        },
        "Moon": {
            "conj": "Saturne passe sur votre Lune : vos sentiments se font plus réservés, et vous pouvez avoir besoin de solitude ou vous sentir plus responsable de vos proches. Soigner votre appui affectif et ne pas tout porter sans aide est utile.",
            "soft": "Saturne soutient votre Lune : vous avez plus de stabilité affective, et il est plus facile de mettre en ordre les affaires de la maison et de la famille. C’est un bon moment pour les décisions qui donnent un sentiment de sécurité.",
            "hard": "Saturne presse votre Lune : de la tristesse, de la fatigue ou l’impression de manquer d’appui peuvent apparaître. Cette période vous apprend à prendre soin de vous avec le même sérieux que de vos obligations, et à demander de l’aide quand il le faut.",
        },
        "Ascendant": {
            "conj": "Saturne passe sur votre Ascendant : vous montrez plus de sérieux et de concentration, et le poids de nouvelles obligations peut se sentir. C’est le temps de repenser votre façon de vous présenter et d’être davantage vous, avec plus de maturité et de sincérité.",
            "soft": "Saturne soutient votre Ascendant : il est plus facile d’ajouter de la discipline et des habitudes utiles. Vous donnez une image de confiance, et cela ouvre des possibilités sérieuses.",
            "hard": "Saturne met votre Ascendant à l’épreuve : des limites, une pression dans les relations ou l’impression qu’on attend trop de vous sont possibles. Poser des limites claires et ne pas prendre ce qui n’est pas à vous aide.",
        },
        "Medium_Coeli": {
            "conj": "Saturne passe sur votre MC, le sommet d’un long cycle professionnel : la reconnaissance de ce que vous bâtissez arrive, ou l’on voit qu’il est temps de changer de cap. La responsabilité grandit, et elle peut vous porter dans les années à venir.",
            "soft": "Saturne soutient votre MC : vos efforts professionnels donnent des résultats durables, et votre réputation se renforce. C’est un bon moment pour des décisions sérieuses de carrière et des projets longs.",
            "hard": "Saturne met votre MC sous tension : le travail peut demander plus que vous ne voulez donner, ou un choc naît entre la carrière et la maison. Cette période aide à comprendre quelles obligations sont vraiment les vôtres.",
        },
        "Mercury": {
            "conj": "Saturne passe sur votre Mercure : votre pensée devient plus sérieuse et plus concentrée, et vos mots pèsent davantage. C’est un bon moment pour étudier, faire des démarches et décider après réflexion ; des doutes sont possibles aussi, n’exigez donc pas trop de vous.",
            "soft": "Saturne soutient votre Mercure : il est facile de vous concentrer, de planifier et de mener les choses à terme. Ces semaines favorisent les contrats, les études et la mise en ordre de vos idées.",
            "hard": "Saturne presse votre Mercure : des retards, des pensées pessimistes ou des conversations difficiles sont possibles. Ne pas conclure trop vite et mettre les accords par écrit aide.",
        },
        "Venus": {
            "conj": "Saturne rencontre votre Vénus : les relations sont mises à l’épreuve dans leur maturité et leur sincérité. Ce qui est fort devient plus fort, et ce qui tenait par habitude peut s’éloigner ; c’est le temps d’apprécier la profondeur plus que la facilité.",
            "soft": "Saturne et votre Vénus sont en harmonie : les relations se stabilisent, et les sentiments mûrissent. C’est un bon moment pour des accords sérieux dans une relation et pour des décisions financières raisonnables.",
            "hard": "Saturne et votre Vénus sont en tension : de la froideur dans les relations, de la solitude ou moins de plaisirs sont possibles. Cette période aide à comprendre ce qui vous est vraiment précieux et à vous traiter avec douceur.",
        },
        "Mars": {
            "conj": "Saturne passe sur votre Mars : il faut doser votre énergie et planifier vos actes. C’est un temps d’endurance et de discipline ; la hâte peut vous épuiser, tandis que le travail patient donne des résultats solides.",
            "soft": "Saturne soutient votre Mars : la force s’unit à la constance, et le travail long et exigeant réussit. Ces semaines favorisent l’entraînement et les tâches qui demandent de la méthode.",
            "hard": "Saturne presse votre Mars : des obstacles, l’impression que vos efforts ne donnent rien ou de l’irritation face aux limites sont possibles. Ménagez votre corps, ne forcez rien et cherchez d’autres chemins.",
        },
        "Jupiter": {
            "conj": "Saturne passe sur votre Jupiter : les grands projets doivent prendre une forme réelle, et l’enthousiasme demande un plan. C’est un bon moment pour choisir ce qui mérite de grandir et y mettre un travail régulier.",
            "soft": "Saturne soutient votre Jupiter : l’espoir s’appuie sur l’expérience, et la croissance devient stable. Ces semaines favorisent les études, les affaires et les projets à long terme.",
            "hard": "Saturne freine votre Jupiter : les occasions peuvent sembler moins nombreuses, et la confiance baisser. Revoir les plans et garder ce qui est vraiment faisable aide.",
        },
        "Saturn": {
            "conj": "Saturne revient à sa place dans votre thème, une étape importante de maturité qui arrive vers 29, 58 et 87 ans. C’est le temps de faire le bilan, d’assumer la responsabilité de votre vie et de poser la base de l’étape suivante.",
            "soft": "Saturne soutient votre Saturne natal : les efforts des années passées donnent des résultats durables. C’est un bon moment pour des décisions mûres et des projets à long terme.",
            "hard": "Saturne met votre Saturne natal à l’épreuve. C’est un point de contrôle du cycle, où l’on voit quelles parties de ce que vous avez bâti tiennent et lesquelles sont à réparer. Revoir vos engagements et garder ceux qui sont vraiment les vôtres aide.",
        },
        "Uranus": {
            "conj": "Saturne passe sur votre Uranus : l’envie de liberté rencontre la réalité, et elle demande une forme. C’est un bon moment pour changer l’ordre ancien sans tout casser, pas à pas.",
            "soft": "Saturne soutient votre Uranus : le neuf trouve une base solide, et les changements tiennent. Ces semaines favorisent les réformes réfléchies et les idées originales mises en pratique.",
            "hard": "Saturne presse votre Uranus : les règles peuvent sembler étroites, et l’envie de rompre devient forte. Chercher un peu de liberté à l’intérieur du cadre aide plus qu’une rupture brusque.",
        },
        "Neptune": {
            "conj": "Saturne passe sur votre Neptune : les rêves rencontrent les faits, et l’on voit lesquels peuvent se réaliser. C’est un bon moment pour donner à une inspiration une forme, un délai et une place dans vos journées.",
            "soft": "Saturne soutient votre Neptune : l’imagination et la discipline s’entraident, et une idée créative prend forme. Ces semaines favorisent l’art, la pratique spirituelle et l’aide aux autres.",
            "hard": "Saturne éprouve votre Neptune : une déception, du doute ou la perte d’une illusion sont possibles. Ce qui reste après est plus solide ; avancez doucement et gardez ce qui vous inspire vraiment.",
        },
        "Pluto": {
            "conj": "Saturne passe sur votre Pluton : les changements profonds demandent de la patience et de la responsabilité. C’est un temps de travail sérieux sur ce qui vous freine depuis longtemps ; avancez lentement, et gardez un appui près de vous.",
            "soft": "Saturne soutient votre Pluton : vous avez l’endurance nécessaire à une transformation durable. Ces semaines favorisent le travail en profondeur et les décisions qui engagent pour longtemps.",
            "hard": "Saturne presse votre Pluton : une lutte de pouvoir, de la pression ou la peur de perdre le contrôle sont possibles. Distinguer ce que vous pouvez changer de ce qu’il vaut mieux laisser partir aide.",
        },
    },
    "Uranus": {
        "Sun": {
            "conj": "Uranus passe sur votre Soleil, l’un des transits les plus libérateurs : vous voulez vivre autrement et être davantage vous. De grands changements sont possibles ; choisissez ceux qui vous rapprochent de vous, et laissez-leur du temps.",
            "soft": "Uranus soutient votre Soleil : les changements viennent facilement, et il est agréable d’essayer du neuf. C’est un bon moment pour renouveler votre vie sans crise et montrer votre originalité.",
            "hard": "Uranus secoue votre Soleil : des tournants inattendus, de l’agitation ou l’envie de tout changer d’un coup sont possibles. Chercher ce qui demande vraiment de la liberté aide, au lieu de rompre avec tout.",
        },
        "Moon": {
            "conj": "Uranus passe sur votre Lune : les sentiments changent vite, et vos besoins peuvent vous surprendre. Des changements à la maison ou en famille sont possibles ; donnez-vous de la souplesse et un lieu où retrouver le calme.",
            "soft": "Uranus soutient votre Lune : il est plus facile de vous libérer de vieilles habitudes affectives. C’est un bon moment pour changer quelque chose chez vous et laisser entrer du neuf.",
            "hard": "Uranus secoue votre Lune : des sautes d’humeur, de l’inquiétude ou des changements soudains à la maison sont possibles. Des rituels simples et un sommeil régulier aident à garder l’équilibre.",
        },
        "Ascendant": {
            "conj": "Uranus passe sur votre Ascendant : votre image, votre style et votre façon d’aborder les gens changent. On peut vous découvrir autrement ; permettez-vous d’essayer, sans vous presser de fixer le résultat.",
            "soft": "Uranus soutient votre Ascendant : il est facile de renouveler votre image et de rencontrer des gens peu ordinaires. C’est un bon moment pour montrer ce qui vous distingue.",
            "hard": "Uranus secoue votre Ascendant : des tensions dans les relations ou un besoin aigu de liberté sont possibles. Dire à l’avance de combien d’espace vous avez besoin aide.",
        },
        "Medium_Coeli": {
            "conj": "Uranus passe sur votre MC : votre chemin professionnel peut tourner de façon inattendue. Un nouveau métier, une autre façon de travailler ou plus d’indépendance sont possibles ; gardez une réserve et de la curiosité pour ce qui s’ouvre.",
            "soft": "Uranus soutient votre MC : des possibilités peu courantes apparaissent au travail, et votre originalité est appréciée. C’est un bon moment pour essayer un autre format ou une nouvelle direction.",
            "hard": "Uranus secoue votre MC : des changements soudains au travail ou un conflit entre la carrière et la liberté sont possibles. Ne pas décider sur un coup de tête et préparer un plan de secours aide.",
        },
        "Mercury": {
            "conj": "Uranus passe sur votre Mercure : vos pensées s’accélèrent, et des idées soudaines changent votre façon de voir. C’est un bon moment pour la technologie, les études et les découvertes ; notez vos idées et donnez du repos à votre tête.",
            "soft": "Uranus soutient votre Mercure : les solutions originales viennent facilement, et vous apprenez vite. Ces mois favorisent les nouvelles méthodes, les contacts et les échanges d’idées.",
            "hard": "Uranus secoue votre Mercure : de la nervosité, des mots trop rapides ou des changements de plans sont possibles. Vérifier les informations et ralentir avant de répondre aide.",
        },
        "Venus": {
            "conj": "Uranus rencontre votre Vénus : des rencontres soudaines, des goûts nouveaux ou des changements dans une relation sont possibles. C’est un temps de fraîcheur en amour ; donnez à un sentiment nouveau le temps de montrer ce qu’il est.",
            "soft": "Uranus et votre Vénus sont en harmonie : les relations gagnent en légèreté et en nouveauté. C’est un bon moment pour faire des connaissances, créer et changer de style.",
            "hard": "Uranus et votre Vénus sont en tension : l’envie de proximité et le besoin de liberté tirent dans des sens différents. Parler de la distance qui convient à chaque personne aide, comme éviter les achats soudains.",
        },
        "Mars": {
            "conj": "Uranus passe sur votre Mars : l’énergie arrive par à-coups, et l’envie d’agir tout de suite est forte. C’est un bon moment pour les pas audacieux ; redoublez de prudence sur la route, dans le sport et avec les outils.",
            "soft": "Uranus soutient votre Mars : le courage et l’ingéniosité vont ensemble, et vous trouvez des chemins inattendus. Ces mois favorisent les projets originaux et les nouvelles formes de mouvement.",
            "hard": "Uranus secoue votre Mars : de l’impulsivité, des accès de colère ou de brusques changements sont possibles. Donner une issue physique à la tension et ne pas agir à la première impulsion aide.",
        },
        "Jupiter": {
            "conj": "Uranus touche votre Jupiter : des occasions inattendues et un élargissement soudain de vos horizons sont possibles. C’est un bon moment pour oser ; vérifiez seulement ce qui se cache derrière une promesse brillante.",
            "soft": "Uranus soutient votre Jupiter : la chance vient d’où vous ne l’attendiez pas, et le neuf vous fait grandir. Ces mois favorisent les voyages, les études et les projets peu courants.",
            "hard": "Uranus secoue votre Jupiter : l’envie de tout risquer pour une grande idée peut venir. Garder la liberté d’essayer sans engager tout votre argent ni toutes vos forces aide.",
        },
        "Saturn": {
            "conj": "Uranus passe sur votre Saturne : les vieilles structures se mettent à bouger, et ce qui semblait immuable peut changer. C’est le temps de remplacer les règles devenues trop étroites par d’autres, plus vivantes.",
            "soft": "Uranus soutient votre Saturne : il est possible de renouveler l’ordre habituel sans le casser. Ces mois favorisent les réformes au travail et dans votre rythme de vie.",
            "hard": "Uranus secoue votre Saturne : un appui habituel peut vaciller, et l’ancien et le nouveau se disputent la place. Changer par étapes aide : une partie de ce qui est nouveau peut devenir un appui.",
        },
        "Uranus": {
            "conj": "Uranus revient à sa place dans votre thème. Cela arrive vers 84 ans et referme un grand cycle de liberté et d’individualité. C’est le temps de regarder le chemin parcouru et de vous permettre encore un pas audacieux.",
            "soft": "Uranus soutient votre Uranus natal : les changements semblent naturels, et il est facile de renouveler votre vie. C’est un bon moment pour les idées audacieuses et les décisions fraîches.",
            "hard": "Uranus met votre Uranus natal à l’épreuve. C’est une étape du cycle (les carrés, vers 21 et 63 ans ; l’opposition, vers 42 ans), où l’envie de changement et de liberté est forte. Cette période aide à comprendre ce que vous voulez vraiment et à changer ce qui vous est étranger.",
        },
        "Neptune": {
            "conj": "Uranus touche votre Neptune : les rêves et la recherche spirituelle s’animent d’un coup, et des découvertes et des idéaux nouveaux sont possibles. C’est un bon moment pour créer et changer votre vision du monde.",
            "soft": "Uranus soutient votre Neptune : l’intuition et l’imagination s’aiguisent de façon inattendue. Ces mois favorisent les découvertes créatives et spirituelles.",
            "hard": "Uranus secoue votre Neptune : de l’agitation, une déception face aux idéaux ou des intentions confuses sont possibles. S’appuyer sur des rituels connus et ne pas conclure trop vite aide.",
        },
        "Pluto": {
            "conj": "Uranus touche votre Pluton : les changements profonds s’accélèrent et peuvent arriver à l’improviste. Cette période vous aide à vous libérer de l’ancien et à découvrir en vous une force nouvelle.",
            "soft": "Uranus soutient votre Pluton : les transformations profondes se font plus facilement que d’habitude. C’est un bon moment pour des changements qui mûrissent depuis longtemps.",
            "hard": "Uranus secoue votre Pluton : de brusques tournants et l’impression que l’ancien s’écroule sont possibles. Ne pas résister aux changements déjà commencés et prendre soin de vous aide.",
        },
    },
    "Neptune": {
        "Sun": {
            "conj": "Neptune passe sur votre Soleil : les limites s’effacent, et la sensibilité, la rêverie et le besoin de sens grandissent. C’est une période d’inspiration et de recherche spirituelle ; en même temps, vérifiez les faits et ménagez vos forces.",
            "soft": "Neptune soutient votre Soleil : l’intuition, l’imagination créative et la compassion se renforcent. C’est un bon moment pour l’art, la pratique spirituelle et l’aide aux autres.",
            "hard": "Neptune brouille votre Soleil : de la confusion, de la fatigue ou une déception face à ce qui semblait sûr sont possibles. Cette période apprend à distinguer un rêve d’une illusion ; ne pas décider à la hâte aide.",
        },
        "Moon": {
            "conj": "Neptune passe sur votre Lune : vos sentiments s’approfondissent, vos rêves sont plus vifs, et vous captez davantage l’humeur des autres. Protégez vos propres limites et donnez-vous du calme.",
            "soft": "Neptune soutient votre Lune : de la tendresse, de la compassion et une perception fine de vos proches apparaissent. C’est un bon moment pour créer, vous reposer près de l’eau ou simplement rêver.",
            "hard": "Neptune brouille votre Lune : des sentiments troubles, de l’inquiétude ou l’envie de fuir la réalité sont possibles. Des limites claires, un sommeil régulier et des conversations avec des gens de confiance aident.",
        },
        "Ascendant": {
            "conj": "Neptune passe sur votre Ascendant : l’image que vous avez de vous s’adoucit et change, et les gens peuvent voir en vous ce qu’ils veulent voir. Garder le contact avec votre corps et ne pas vous perdre dans les attentes des autres aide.",
            "soft": "Neptune soutient votre Ascendant : vous avez plus de charme et de sensibilité, et vous percevez les gens plus facilement. C’est un bon moment pour créer et vous exprimer avec douceur.",
            "hard": "Neptune brouille votre Ascendant : des malentendus dans les relations ou un manque de clarté sur ce que vous voulez sont possibles. Précisez les accords et fiez-vous aux faits plus qu’aux impressions.",
        },
        "Medium_Coeli": {
            "conj": "Neptune passe sur votre MC : votre chemin professionnel peut devenir moins défini et plus inspiré. Un travail qui a du sens vous attire, créatif, d’aide ou spirituel ; ne pas vous presser de conclure aide.",
            "soft": "Neptune soutient votre MC : votre travail peut se remplir de création et de sens. C’est un bon moment pour les projets où l’imagination, la compassion et l’intuition comptent.",
            "hard": "Neptune brouille votre MC : de l’incertitude dans la carrière ou une déception face à vos buts sont possibles. Cette période aide à laisser partir ce qui n’est plus à vous ; vérifiez bien les promesses et les conditions.",
        },
        "Mercury": {
            "conj": "Neptune passe sur votre Mercure : votre pensée devient plus imagée, et votre intuition plus forte. C’est un bon moment pour la création, la poésie et la méditation ; en même temps, vérifiez deux fois les faits et les accords.",
            "soft": "Neptune soutient votre Mercure : l’imagination et les mots vont ensemble, et vous comprenez les gens plus en profondeur. Ces mois favorisent l’écriture, l’art et les conversations pleines de compassion.",
            "hard": "Neptune brouille votre Mercure : des distractions, des malentendus ou des démarches embrouillées sont possibles. Redemandez, notez les choses et ne signez rien à la hâte.",
        },
        "Venus": {
            "conj": "Neptune rencontre votre Vénus : l’amour devient plus romantique, et votre goût plus raffiné. Un profond sentiment amoureux ou une inspiration créative sont possibles ; regardez seulement la personne telle qu’elle est vraiment.",
            "soft": "Neptune et votre Vénus sont en harmonie : la tendresse, la compassion et le sens de la beauté se renforcent. C’est un bon moment pour l’art, la musique et une douce proximité.",
            "hard": "Neptune et votre Vénus sont en tension : l’idéalisation, la déception ou un manque de clarté dans les relations et l’argent sont possibles. Ne vous sacrifiez pas pour un rêve et vérifiez les promesses.",
        },
        "Mars": {
            "conj": "Neptune passe sur votre Mars : votre énergie devient plus douce et plus changeante, et la motivation peut faiblir. C’est un bon moment pour créer, danser et aider les autres, et non pour lutter.",
            "soft": "Neptune soutient votre Mars : l’intuition et l’inspiration guident vos actes. Ces mois favorisent l’art, le mouvement et le travail pour le bien des autres.",
            "hard": "Neptune brouille votre Mars : de la fatigue, de la confusion ou l’impression que vos efforts se dissolvent sont possibles. Ménagez vos forces, fixez-vous des buts réalistes et reposez-vous davantage.",
        },
        "Jupiter": {
            "conj": "Neptune touche votre Jupiter : votre foi et vos rêves s’élargissent, et le spirituel vous attire. C’est un bon moment pour l’inspiration et la générosité ; regardez les promesses avec sobriété.",
            "soft": "Neptune soutient votre Jupiter : l’intuition vous indique les bonnes occasions, et la compassion ouvre des portes. Ces mois favorisent la recherche spirituelle et la création.",
            "hard": "Neptune brouille votre Jupiter : il est facile de croire à une chose trop belle pour être vraie. Vérifiez les faits avant d’engager des forces ou de l’argent.",
        },
        "Saturn": {
            "conj": "Neptune passe sur votre Saturne : les structures fermes s’assouplissent, et les limites habituelles peuvent s’effacer. Cette période aide à lâcher la rigidité inutile et à trouver du sens dans vos obligations.",
            "soft": "Neptune soutient votre Saturne : le rêve et la discipline travaillent ensemble. C’est un bon moment pour donner une forme réelle à une idée créative ou spirituelle.",
            "hard": "Neptune brouille votre Saturne : de l’incertitude, la perte d’un appui ou des doutes sur le chemin choisi sont possibles. Revenir doucement à des rythmes quotidiens simples aide.",
        },
        "Uranus": {
            "conj": "Neptune touche votre Uranus : les idéaux et l’envie de liberté s’entremêlent, et de nouvelles visions de l’avenir apparaissent. C’est un bon moment pour des essais créatifs et spirituels.",
            "soft": "Neptune soutient votre Uranus : l’intuition suggère des solutions peu courantes. Ces mois favorisent les changements inspirés.",
            "hard": "Neptune brouille votre Uranus : de l’agitation, des buts peu clairs ou l’envie de fuir la réalité sont possibles. Appuyez-vous sur des pas concrets plus que sur de vagues promesses de changement.",
        },
        "Neptune": {
            "conj": "Neptune revient à sa place dans votre thème, et le cycle complet dure environ 165 ans. C’est le symbole d’un grand cercle de rêves et de recherche de sens qui se referme.",
            "soft": "Neptune soutient votre Neptune natal : l’intuition et la compassion s’approfondissent, et il est plus facile de faire confiance à votre voix intérieure. C’est un bon moment pour créer et grandir spirituellement.",
            "hard": "Neptune met votre Neptune natal à l’épreuve. C’est une étape du cycle (le carré, vers 41 ans), où l’on revoit les vieux rêves. Cette période aide à laisser partir des illusions et à trouver un sens plus profond.",
        },
        "Pluto": {
            "conj": "Neptune touche votre Pluton : les changements profonds se font en silence, par les sentiments, les rêves et l’intuition. Cette période aide à laisser partir de vieilles peurs.",
            "soft": "Neptune soutient votre Pluton : le renouveau intérieur avance en douceur, sans crise brusque. C’est un bon moment pour le travail spirituel et psychologique.",
            "hard": "Neptune brouille votre Pluton : de vagues inquiétudes ou l’impression qu’une chose importante vous échappe sont possibles. Observez-vous avec douceur et ne craignez pas la profondeur.",
        },
    },
    "Pluto": {
        "Sun": {
            "conj": "Pluton passe sur votre Soleil, l’un des transits les plus profonds : l’ancien s’éloigne, et à sa place viennent une force nouvelle et de la clarté sur ce que vous voulez de la vie. Le processus peut être intense, et c’est lui qui vous donne une nouvelle force intérieure.",
            "soft": "Pluton soutient votre Soleil : de la concentration, de la volonté et la capacité de changer votre vie en profondeur apparaissent. C’est un bon moment pour des buts sérieux et le travail intérieur.",
            "hard": "Pluton presse votre Soleil : des luttes de contrôle, la pression des circonstances ou la nécessité de renoncer à une chose importante sont possibles. Cette période reconstruit en profondeur, et ne pas résister à des changements déjà mûrs aide.",
        },
        "Moon": {
            "conj": "Pluton passe sur votre Lune : vos sentiments deviennent très profonds, et de vieux vécus et des sujets de famille remontent à la surface. C’est un temps de renouveau affectif, et l’appui d’un psychologue ou de vos proches peut être particulièrement précieux.",
            "soft": "Pluton soutient votre Lune : il est plus facile de comprendre vos sentiments et de laisser partir ce qui vous freinait. Les changements affectifs de cette période donnent une force profonde.",
            "hard": "Pluton presse votre Lune : des émotions fortes, de la jalousie ou des tensions en famille sont possibles. Cette période met au jour ce qui était caché ; prenez donc soin de vous comme de la personne que vous aimez le plus.",
        },
        "Ascendant": {
            "conj": "Pluton passe sur votre Ascendant : votre façon même d’être au monde change, avec votre image, votre corps et vos manières. Les gens peuvent remarquer en vous une force nouvelle ; laissez tomber l’ancienne peau.",
            "soft": "Pluton soutient votre Ascendant : votre force intérieure et votre influence sur les autres grandissent. C’est un bon moment pour changer en vous ce que vous voulez changer depuis longtemps.",
            "hard": "Pluton presse votre Ascendant : des relations difficiles, des luttes d’influence ou un sentiment de pression sont possibles. Cette période apprend à protéger vos limites et à ne pas céder votre pouvoir.",
        },
        "Medium_Coeli": {
            "conj": "Pluton passe sur votre MC : votre carrière et votre direction de vie se transforment en profondeur. Plus d’influence, un changement de métier ou la fin d’une grande étape sont possibles ; c’est le temps de prendre en main votre propre chemin.",
            "soft": "Pluton soutient votre MC : votre influence au travail grandit, et vous pouvez changer en profondeur votre rôle professionnel. C’est un bon moment pour des buts ambitieux et à long terme.",
            "hard": "Pluton presse votre MC : de la pression au travail, des crises de pouvoir ou des circonstances sur lesquelles vous avez peu de prise sont possibles. Cette période aide à laisser partir ce qui a fait son temps et à trouver un travail vraiment à vous.",
        },
        "Mercury": {
            "conj": "Pluton passe sur votre Mercure : votre pensée s’approfondit, et vous avez besoin d’aller au cœur des choses. C’est un bon moment pour la recherche, la psychologie et les conversations sincères qui changent un point de vue.",
            "soft": "Pluton soutient votre Mercure : votre esprit devient pénétrant, et vos mots convaincants. Ces mois favorisent les études approfondies et les négociations importantes.",
            "hard": "Pluton presse votre Mercure : des pensées obsédantes, des discussions tendues ou une pression dans les conversations sont possibles. Remarquez quand une idée tourne en rond et laissez-la se reposer.",
        },
        "Venus": {
            "conj": "Pluton rencontre votre Vénus : vos sentiments deviennent profonds et forts, et les relations se transforment. Une proximité passionnée est possible ; rappelez-vous que l’amour n’a pas besoin de contrôle.",
            "soft": "Pluton et votre Vénus sont en harmonie : la proximité s’approfondit, et il y a plus de sincérité dans les relations. C’est un bon moment pour l’honnêteté dans une relation et pour revoir vos valeurs.",
            "hard": "Pluton et votre Vénus sont en tension : de la jalousie, des sentiments forts ou des crises dans les relations et l’argent sont possibles. Cette période apprend à distinguer l’amour de la dépendance.",
        },
        "Mars": {
            "conj": "Pluton touche votre Mars : votre volonté et votre endurance grandissent, et vos désirs se renforcent. Dirigez cette énergie puissante vers de grands buts, et non vers la lutte.",
            "soft": "Pluton soutient votre Mars : une force profonde et concentrée apparaît, capable de faire bouger des choses difficiles. Ces mois favorisent les projets ambitieux et les pratiques corporelles.",
            "hard": "Pluton presse votre Mars : des conflits, de la pression ou l’impression de devoir vous battre sont possibles. Évitez les méthodes de force et protégez votre corps de la surcharge.",
        },
        "Jupiter": {
            "conj": "Pluton touche votre Jupiter : votre élan vers la croissance et l’influence gagne en profondeur. C’est un bon moment pour de grands buts ; veillez à ce que vos ambitions restent honnêtes.",
            "soft": "Pluton soutient votre Jupiter : les occasions grandissent grâce à la force de vos convictions. Ces mois favorisent la formation, les affaires et les changements profonds de votre vision du monde.",
            "hard": "Pluton presse votre Jupiter : vos croyances et vos convictions peuvent se heurter à la pression des circonstances. Ne pas imposer votre vérité, et ne pas vous soumettre à celle d’un autre, aide.",
        },
        "Saturn": {
            "conj": "Pluton passe sur votre Saturne : les structures de votre vie se reconstruisent en profondeur, et une chose ancienne peut se terminer. Cette période demande de l’endurance, et elle donne une base neuve et solide.",
            "soft": "Pluton soutient votre Saturne : vous avez la force de changements profonds et durables. C’est un bon moment pour reconstruire votre carrière ou votre façon de vivre.",
            "hard": "Pluton presse votre Saturne : de la pression, des fins ou l’impression que vos appuis changent sont possibles. Accepter les changements peu à peu et vous appuyer sur ce qui est vraiment solide aide.",
        },
        "Uranus": {
            "conj": "Pluton touche votre Uranus : votre envie de liberté se transforme, et des idées radicales apparaissent. Cette période aide à changer ce qui vous freine depuis longtemps.",
            "soft": "Pluton soutient votre Uranus : le renouveau va en profondeur et, en même temps, dans la liberté. C’est un bon moment pour des changements audacieux et bien pensés.",
            "hard": "Pluton presse votre Uranus : de soudaines secousses ou l’impression que le changement échappe à tout contrôle sont possibles. Garder de la souplesse et votre centre intérieur aide.",
        },
        "Neptune": {
            "conj": "Pluton touche votre Neptune : vos rêves et vos idéaux changent en profondeur. Ce que vous croyez est mis à l’épreuve, et la foi qui vous aide vraiment reste.",
            "soft": "Pluton soutient votre Neptune : l’intuition et la recherche spirituelle s’approfondissent. C’est un bon moment pour le travail intérieur et une création au sens profond.",
            "hard": "Pluton presse votre Neptune : une déception face aux idéaux ou du brouillard autour de questions importantes sont possibles. Laissez partir les illusions en douceur, sans perdre la foi.",
        },
        "Pluto": {
            "conj": "Pluton revient à sa place dans votre thème, et le cycle complet dure environ 248 ans. C’est le symbole du renouveau le plus profond, qui se fait au fil des générations et non dans une seule vie.",
            "soft": "Pluton soutient votre Pluton natal : votre force intérieure grandit calmement, et il est plus facile de changer votre vie. C’est un bon moment pour un travail en profondeur sur vous.",
            "hard": "Pluton met votre Pluton natal à l’épreuve. C’est une étape de l’âge mûr, où surgissent des questions de force, de contrôle et de sens. Cette période aide à laisser partir l’ancien et à trouver un appui plus profond.",
        },
    },
}

# --- le conseil principal de chaque transit : TRANSIT_STEP[planète][nature] (sans répétition dans une partie) ---------
TRANSIT_STEP = {
    "Mars": {"conj": TME.MARS_STEP["conj"], "soft": TME.MARS_STEP["soft"], "hard": TME.MARS_STEP["hard"]},
    "Jupiter": {
        "conj": ["annoncez un but que vous gardez pour vous depuis longtemps, car les portes s’ouvrent plus facilement en ce moment",
                 "dites oui à une formation, un voyage ou un contact qui élargit votre horizon",
                 "notez les nouvelles possibilités et choisissez-en une ou deux pour ne pas vous disperser"],
        "soft": ["envoyez des candidatures et demandez une promotion ou un appui, car vos chances sont plus grandes en ce moment",
                 "investissez dans des études et de nouveaux contacts : ils porteront leurs fruits plus tard",
                 "permettez-vous des plans plus audacieux que d’habitude"],
        "hard": ["avant de prendre de nouveaux engagements, comptez sobrement votre temps, vos forces et votre argent",
                 "ne promettez pas plus que vous ne pouvez tenir, même si vous en avez envie",
                 "remarquez où « plus » ne veut pas dire « mieux », et choisissez la qualité"],
    },
    "Saturn": {
        "conj": ["faites un plan pour l’année ou les deux années à venir et divisez-le en étapes mensuelles",
                 "mettez en ordre ce qui le demande depuis longtemps (papiers, rythme de vie, obligations)",
                 "lâchez les engagements qui ne sont plus les vôtres, pour garder des forces pour l’essentiel"],
        "soft": ["prenez des tâches à long terme (une formation, des travaux, un pas dans la carrière), car vos efforts s’ancrent en ce moment",
                 "réglez les affaires sérieuses et mettez par écrit ce qui a été convenu",
                 "installez le rythme que vous voulez garder longtemps, car il s’enracine plus facilement en ce moment"],
        "hard": ["ramenez vos exigences à quelque chose de réaliste et reconnaissez chaque étape franchie",
                 "demandez de l’aide avant que la fatigue ne pèse trop",
                 "distinguez un vrai obstacle de la peur, et travaillez sur ce qui peut changer"],
    },
    "Uranus": {
        "conj": ["laissez de la place pour l’imprévu dans votre agenda, afin que les changements ne vous fassent pas perdre le cap",
                 "une fois par semaine, faites une chose connue d’une façon nouvelle : changez de trajet, par exemple, ou l’ordre des tâches",
                 "remarquez les intuitions soudaines et notez-les, car elles montrent le chemin"],
        "soft": ["essayez des solutions peu courantes, car elles marchent en ce moment",
                 "renouvelez une habitude ou une règle qui vous pèse depuis longtemps",
                 "allez vers des gens et des idées nouvelles, car ils ouvrent des chemins inattendus"],
        "hard": ["gardez une réserve d’argent et de temps pour les changements soudains",
                 "ne cassez pas tout d’un coup ; changez une chose à la fois et regardez le résultat",
                 "donnez-vous plus de liberté à l’avance, pour qu’elle n’éclate pas en révolte"],
    },
    "Neptune": {
        "conj": ["gardez du temps pour le calme, la création ou la pratique spirituelle, car l’inspiration est proche en ce moment",
                 "vérifiez les faits avant une décision importante, car il est facile de voir ce que l’on veut voir",
                 "ménagez vos forces et votre sommeil, car votre sensibilité est plus grande en ce moment"],
        "soft": ["laissez passer votre inspiration par la musique, l’art ou l’aide aux autres",
                 "fiez-vous à votre intuition dans les petites choses et vérifiez-la dans les grandes",
                 "trouvez du temps pour rêver, et notez quel sera le premier pas réel"],
        "hard": ["mettez les accords par écrit et ne signez rien d’important à la hâte",
                 "évitez de décider dans le brouillard de la fatigue ou de la déception ; donnez-vous du temps",
                 "protégez vos limites et ne sauvez pas les autres à vos dépens"],
    },
    "Pluto": {
        "conj": ["faites la liste des habitudes et des objets dont vous n’avez plus besoin, et laissez-en partir un",
                 "cherchez un appui (des proches, une thérapie) pour les changements profonds ; ne les traversez pas sans personne",
                 "permettez-vous de changer lentement, car les transformations profondes n’aiment pas la hâte"],
        "soft": ["engagez des changements profonds, car vous en avez la force en ce moment",
                 "regardez avec sincérité où vous cédez votre pouvoir, et reprenez-le",
                 "faites confiance au sentiment qu’il est temps de renouveler quelque chose à la racine"],
        "hard": ["remarquez les luttes de contrôle et choisissez de lâcher au moins une chose",
                 "protégez vos limites avec calme, sans guerre",
                 "ne retenez pas ce qui se termine déjà ; cherchez ce qui naît à sa place"],
    },
}
# Conseils de réserve, quand ceux de cette planète ont déjà servi dans la partie
TRANSIT_STEP_SPARE = {
    "conj": ["nommez la question qui vous occupe le plus en ce moment et prévoyez un premier petit pas pour demain",
             "notez en quelques lignes ce qui change pour vous en ce moment, et relisez la note dans un mois",
             "réservez une heure à ce qui compte le plus pour vous et ne la remplissez avec rien d’autre",
             "demandez à une personne de confiance ce qu’elle remarque de nouveau en vous, et comparez avec vos propres impressions"],
    "soft": ["remarquez ce qui vient plus facilement que d’habitude et donnez-y un peu plus de temps",
             "concluez des accords et commencez maintenant, tant que les circonstances sont de votre côté",
             "demandez ce que vous voulez depuis longtemps, car un « oui » est plus probable en ce moment",
             "faites du bien qui est apparu une habitude ou un accord, pour qu’il reste après le transit"],
    "hard": ["répartissez la charge sur plusieurs semaines et n’exigez pas tout de vous à la fois",
             "parlez de la tension à un proche au lieu de la porter sans rien dire",
             "chaque soir, notez une chose réussie, pour que la tension ne cache pas ce que vous avez fait",
             "remettez à plus tard ce qui est secondaire, pour garder des forces pour l’essentiel"],
}

STEP_TITLE = "Votre année · transits"
TIMELINE_EMPTY = "Ces 12 mois, il n’y a pas d’aspect à votre thème."
SKY_NOTE = ("Les positions sont calculées par la bibliothèque Swiss Ephemeris (midi UTC). La façon dont le ciel touche votre thème est "
            "expliquée en détail à l’étape « Votre année · transits ».")
SKY_NOTE_LINK = {"text": "« Votre année · transits »", "step": STEP_TITLE, "key": None}

# Sans heure de naissance (notime.py)
NOTIME_NOTE = ("Sans heure de naissance exacte, on ne montre ici que les aspects aux planètes de votre thème, sauf la Lune. Les maisons, "
               "l’Ascendant et le MC ne sont pas connus, et la Lune avance d’environ un demi-degré par heure : les dates de ses transits "
               "seraient donc imprécises.")
NOTIME_HOUSES = ("Sans heure de naissance, les maisons de votre thème ne sont pas connues : on ne peut donc pas voir quels domaines de votre "
                 "vie les planètes lentes traversent en ce moment. Leurs aspects à vos planètes se trouvent dans « Le ciel à la date "
                 "choisie » et « Les 12 prochains mois ».")
NEXT_YEAR_TAB = "Les 12 prochains mois"
NOTIME_LINKS = ("« Le ciel à la date choisie »", "« Les 12 prochains mois »")

# « Pourquoi ? »
WHY_SKY = "{planet} dans le ciel le {day} (midi UTC) : {pos}"
WHY_SKY_ONLY = "{planet} dans le ciel : {pos}"
WHY_HOUSE = ", votre maison {h}"
WHY_ASPECT = "{planet} dans le ciel, {aspect}, {point} de votre thème ; orbe {orb}"
WHY_EXACT = "Aspect exact : {d}, orbe {orb}"
WHY_NEAREST = "Au plus près : {d}, orbe {orb}"
WHY_SPAN = "Dans l’orbe de 3° : {span}"
WHY_RULE = ("un transit est en vigueur tant que l’angle entre la planète du ciel et le point du thème s’écarte de l’angle exact de 3° au plus ; "
            "la date exacte est celle où l’écart est le plus petit")
WHY_HOUSE_RULE = "une planète du ciel traverse la maison de votre thème dont la cuspide et la suivante encadrent son degré"
WHY_RETRO = ", rétrograde"
WHY_IN_CHART = " de votre thème :"
WHY_FROM, WHY_TO = "du {d}", "au {d}"

FRAGMENT_TABLES = ("TRANSIT_STEP", "TRANSIT_STEP_SPARE")

STEPS_LEAD = "Ce qui aide :"       # dans « text » (recherche, décompte), comme cards.STEPS_TITLE en français
WHY_SINCE, WHY_UNTIL = "depuis le {d}", "jusqu’au {d}"      # quand on ne connaît qu’un bout de la période
