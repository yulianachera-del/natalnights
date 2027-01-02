"""Version française de la «Бібліотека» (bibliothèque d’astrologie): seo_library.py la construit sous /fr/bibliotheque/
(01.01.2027, етап 2 французької версії; рішення користувачки — звертання на «vous»).

Тексти авторські французькою за змістом texts_library.py / texts_library_es.py: довідка в третій особі («la personne…»),
пізнавально, коротко, без води; факти міфів і історії — ті самі, що звірені для української й англійської (нових не
додано). Імена таблиць ті самі; дані, які не є текстом (управителі, радості планет, стихії й хрести знаків), беруться з
texts_library. Після змін — python tools/fr_typo.py. Користувачка ще не читала.
"""
import texts_library as _UK

FRAGMENT_TABLES = list(_UK.FRAGMENT_TABLES)
FRAGMENT_KEYS = list(_UK.FRAGMENT_KEYS)

# ---------- Général ----------
TITLE = "Bibliothèque d’astrologie"
MENU_TITLE = "Bibliothèque"
MENU_ALL = "Toute la bibliothèque"
H1 = "Bibliothèque d’astrologie"
DESCRIPTION = ("L’astrologie en mots simples : les signes, les 12 maisons, les planètes en signes et en maisons, les "
               "aspects et les rétrogrades. Court, vivant, sans remplissage.")
LEAD = ("Un guide bref de ce qui compose un thème natal : douze signes du zodiaque, douze maisons, dix planètes, les "
        "aspects qui les relient et les planètes rétrogrades. Pour chacun, vous trouverez l’essentiel en quelques mots, "
        "des faits curieux et la façon dont tout se combine.")
GROUP_SIGNS = "Signes du zodiaque"
GROUP_PLANETS = "Planètes"
GROUP_HOUSES = "Maisons"
GROUP_SIGNS_LEAD = "Douze portions de ciel de 30°. Le signe décrit le style : la manière dont s’exprime tout ce qui s’y trouve."
GROUP_PLANETS_LEAD = ("Le Soleil, la Lune et huit planètes. La planète montre ce qui est en jeu : la pensée, les "
                      "sentiments, la volonté, la croissance.")
GROUP_HOUSES_LEAD = "Douze domaines de la vie. La maison montre où tout se passe : l’argent, le travail, les relations."
NAV_BACK = "Bibliothèque"
PREV = "Précédent"
NEXT = "Suivant"

SLUG = "fr/bibliotheque"
ANCHOR_SIGNS, ANCHOR_PLANETS, ANCHOR_HOUSES = "signes", "planetes", "maisons"
SIGN_SLUG, PLANET_SLUG, HOUSE_DIR = "signes", "planetes", "maisons"
# Titres de page et descriptions pour les moteurs de recherche
SIGN_TITLE = "{name}, signe du zodiaque : traits, mythes et planètes"
SIGN_H1 = "{name}, signe du zodiaque"
SIGN_DESC = "{name} ({dates}) : {keywords}. Le signe en bref, mythes, constellation, planètes et maisons en {name}."
PLANET_TITLE = "{name} en astrologie : sens en signes et en maisons"
PLANET_H1 = "{name} en astrologie"
PLANET_DESC = "{name} dans le thème natal : {influence}. Son action dans chaque signe et chaque maison."
HOUSE_TITLE = "La maison {nth} en astrologie : {nick}"
HOUSE_H1 = "La {name} : {nick}"
HOUSE_DESC = "La {name} du thème natal : {spheres}. Ce qu’elle donne dans chaque signe du zodiaque."
HOUSE_FOOT = "Maisons"
GROUP_ALL = "Toute la bibliothèque"

# Étiquettes des pages
SIGN_FACTS = "Le signe en un coup d’œil"
DATES = "Soleil dans le signe"
DATES_NOTE = "approximatif : la limite exacte bouge un peu d’une année à l’autre"
DATES_LINK = "calcul exact"
DATES_CALC = "fr/calcul-signe-solaire"
ELEMENT = "Élément"
CROSS = "Mode"
RULER = "Maître"
RULER_TRAD = "maître traditionnel : {planet}"
RULER_TRAD_SHORT = "traditionnel :"
OPPOSITE = "Signe opposé"
ESSENCE = "Mots-clés"
MYTH_TITLE = "Mythes et histoire"
PLANETS_IN_SIGN = "Planètes {loc}"
HOUSES_IN_SIGN = "Maisons {loc}"
PLANET_ABOUT = "Ce qu’elle représente"
PLANET_INFLUENCE = "Ce qu’elle touche"
PLANET_RULES = "Signes gouvernés"
PLANET_DIGNITY = "Où sa force est la plus grande, et la plus faible"
PLANET_FACTS = "Bon à savoir"
PLANET_SIGNS = "{planet} dans les signes du zodiaque"
PLANET_HOUSES = "{planet} dans les maisons"
HOUSE_SPHERES = "Domaines de la vie"
HOUSE_TYPE = "Type de maison"
HOUSE_NATURAL = "Signe et maître naturels"
HOUSE_SIGNS = "La {house} dans les signes du zodiaque"
POSITION = "Position"
STRONG = "Points forts"
WEAK = "Points faibles"
TRADITIONALLY = "traditionnel"
# Années des planètes lentes dans les signes (calculées par seo_library.slow_spans)
YEARS = "Années"
YEARS_NOW = "en ce moment, de {a} à {b}"
YEARS_NEXT = "la prochaine fois : {a}–{b}"
YEARS_LAST = "la dernière fois : {a}–{b}"
YEARS_NOTE = ("Les années viennent de tables astronomiques : pour chaque signe, le séjour de la planète le plus proche "
              "d’aujourd’hui. La période va de la première entrée à la sortie définitive ; au début et à la fin, le "
              "mouvement rétrograde peut ramener la planète pour un temps dans le signe voisin.")
FEATURE = "À noter"
HOUSE_RULER_LINE = "Maître de la maison : {planet}."
HOUSE_RULER_NOTE = ("Le signe sur la cuspide décrit le style d’une maison, et la planète qui gouverne ce signe devient "
                    "le maître de la maison. La maison où se trouve ce maître montre vers où s’écoule l’énergie de "
                    "celle-ci.")
SOON = "Les textes sur {what} arrivent bientôt."
SOON_PLANETS = "les autres planètes"
SOON_HOUSES = "les autres maisons"
SOON_IN_SIGNS = "{name} dans les signes"
SOON_IN_HOUSES = "{name} dans les maisons"
IN_HOUSE_LINE = "en maison {nth}"
HOUSE_LOC_LINK = "maison {nth}"
CHART_NOTE = ("Dans un vrai thème, tout agit ensemble : le signe, la maison et les liens avec les autres planètes. "
              "Calculez votre propre thème pour lire ce qui concerne votre position, et pas seulement une description "
              "générale.")

DIGNITY_NAME = {
    "обитель": "domicile : son propre signe, où la planète agit librement et naturellement",
    "екзальтація": "exaltation : ici la planète est à l’honneur, et ses meilleures qualités s’amplifient",
    "вигнання": "exil : le signe opposé au sien, où la planète n’est pas à l’aise et doit fournir un effort",
    "падіння": "chute : le signe opposé à son exaltation, où ses forces se montrent plus difficilement",
}
DIGNITY_LABEL = {"обитель": "Domicile", "екзальтація": "Exaltation", "вигнання": "Exil", "падіння": "Chute"}
HOUSE_KIND = {
    "angular": "angulaire : ici les planètes sont plus fortes et plus visibles",
    "succedent": "succédente : elle consolide et développe ce que la maison angulaire a commencé",
    "cadent": "cadente : elle prépare le changement par l’apprentissage, l’échange et la réflexion",
}
JOY_LINE = "la joie de la planète : selon la tradition, c’est ici qu’elle se plaît le plus"
NATURAL_LINE = "la maison naturelle de la planète : dans le zodiaque, elle correspond à son signe, {sign}"

ELEMENTS = {"fire": "feu", "earth": "terre", "air": "air", "water": "eau"}
CROSSES = {"cardinal": "cardinal : commencer", "fixed": "fixe : maintenir", "mutable": "mutable : s’adapter"}


def _sign(key, slug, dates, keywords, essence, myth):
    uk = _UK.SIGNS[key]
    return {"slug": slug, "dates": dates, "element": uk["element"], "cross": uk["cross"], "keywords": keywords,
            "essence": essence, "myth": myth}


# ---------- Signes ----------
SIGNS = {
    "Ari": _sign("Ari", "belier", "21 mars – 20 avril", "débuts, courage, action, « moi d’abord »",
                 "Le premier signe du zodiaque, l’étincelle qui met tout en mouvement. Le Bélier agit vite et sans "
                 "détour, aime les défis et n’a pas peur de passer devant. Son point faible est l’impatience : "
                 "commencer lui est facile, terminer l’est moins.",
                 ["Le Bélier est l’animal à la toison d’or qui emporta Phrixos et Hellé, enfants du roi béotien Athamas, "
                  "loin de leur cruelle belle-mère. Hellé tomba de son dos dans la mer, et le détroit prit le nom "
                  "d’Hellespont : les Dardanelles d’aujourd’hui.",
                  "La Toison d’or du bélier fut suspendue en Colchide, et c’est elle que Jason et les Argonautes "
                  "partirent chercher.",
                  "Quand les Grecs de l’Antiquité ont tracé le zodiaque, le point de l’équinoxe de printemps se trouvait "
                  "dans la constellation du Bélier. C’est pourquoi le zodiaque commence toujours par le Bélier, même si "
                  "la précession a déjà déplacé ce point dans les Poissons."]),
    "Tau": _sign("Tau", "taureau", "21 avril – 20 mai", "stabilité, corps, goût, confiance",
                 "La terre sous sa forme la plus généreuse : le Taureau apprécie ce qui se touche et se goûte, la bonne "
                 "table, la beauté, l’abondance. Il est lent, mais endurant et loyal. Son point faible est l’entêtement "
                 "et la peur du changement.",
                 ["Zeus se changea en taureau blanc pour emmener en Crète la princesse phénicienne Europe. Le continent "
                  "porte son nom.",
                  "La constellation du Taureau contient deux amas d’étoiles, les Pléiades et les Hyades, et l’étoile "
                  "rouge Aldébaran est surnommée « l’œil du taureau ».",
                  "On y trouve aussi la nébuleuse du Crabe, les restes d’une supernova que des astronomes chinois ont "
                  "consignée en 1054."]),
    "Gem": _sign("Gem", "gemeaux", "21 mai – 21 juin", "curiosité, parole, souplesse, liens",
                 "La pensée en mouvement : les Gémeaux rassemblent nouvelles, idées et connaissances, et passent "
                 "facilement des unes aux autres. Un signe spirituel, rapide, jeune d’esprit. Son point faible est "
                 "l’attention dispersée.",
                 ["Les Gémeaux sont Castor et Pollux, fils de Léda. Pollux était le fils immortel de Zeus, et quand "
                  "Castor mourut, il partagea son immortalité avec son frère : depuis, ils vivent tour à tour sur "
                  "l’Olympe et aux Enfers.",
                  "Les Dioscures passaient pour les protecteurs des marins ; le feu de Saint-Elme sur le mât d’un navire "
                  "était pris pour leur signe.",
                  "Les deux étoiles les plus brillantes de la constellation s’appellent toujours Castor et Pollux. En "
                  "1930, c’est dans les Gémeaux que Pluton a été découvert."]),
    "Can": _sign("Can", "cancer", "22 juin – 22 juillet", "foyer, soin, mémoire, protection",
                 "Le signe du foyer et des racines : le Cancer cache une âme sensible sous sa carapace et prend soin des "
                 "siens. Sa mémoire est bonne, ses sentiments sont profonds. Son point faible est la susceptibilité et "
                 "le repli sur soi.",
                 ["Pendant qu’Héraclès combattait l’Hydre de Lerne, Héra envoya un crabe géant lui pincer le pied. "
                  "Héraclès l’écrasa, et Héra, reconnaissante, plaça le crabe dans le ciel.",
                  "Le Cancer est la constellation la plus pâle du zodiaque, mais elle abrite un bel amas ouvert : la "
                  "Crèche (Praesepe).",
                  "Le tropique du Cancer doit son nom au fait qu’à l’époque de la Grèce antique, le Soleil se trouvait "
                  "dans le Cancer le jour du solstice d’été."]),
    "Leo": _sign("Leo", "lion", "23 juillet – 22 août", "cœur, créativité, générosité, dignité",
                 "Le signe du Soleil : le Lion rayonne, réchauffe et veut que cette lumière se remarque. Un signe "
                 "généreux, créatif, loyal envers les siens. Son point faible est l’orgueil et une réaction douloureuse "
                 "à la critique.",
                 ["Aucune arme ne pouvait percer la peau du lion de Némée, alors Héraclès l’étrangla de ses mains : ce "
                  "fut le premier de ses douze travaux. Depuis, il porta cette peau en guise d’armure.",
                  "L’étoile la plus brillante de la constellation est Régulus, « petit roi » en latin. Elle se trouve "
                  "presque sur l’écliptique, et la Lune passe donc souvent devant elle.",
                  "Chaque mois de novembre, la pluie de météores des Léonides semble jaillir de la constellation du "
                  "Lion."]),
    "Vir": _sign("Vir", "vierge", "23 août – 22 septembre", "ordre, utilité, précision, soin",
                 "Le signe du savoir-faire : la Vierge remarque les détails, améliore les choses et aide de façon "
                 "concrète. Un signe attentif, modeste et travailleur. Son point faible est l’excès de critique, surtout "
                 "envers soi.",
                 ["On relie la Vierge à Astrée, déesse de la justice et dernière divinité à quitter la terre quand les "
                  "hommes devinrent mauvais, ou bien à Déméter et Perséphone, déesses des moissons.",
                  "Son étoile la plus brillante est l’Épi (Spica), « épi de blé » en latin. En comparant sa position à "
                  "des relevés plus anciens, Hipparque découvrit la précession vers 130 av. J.-C.",
                  "La Vierge est la plus grande constellation du zodiaque et la deuxième de tout le ciel."]),
    "Lib": _sign("Lib", "balance", "23 septembre – 22 octobre", "équilibre, couple, beauté, justice",
                 "Le signe du lien à deux et de l’harmonie : la Balance cherche l’équilibre, la beauté et la justice dans "
                 "les relations. Un signe diplomate, aimable, au goût sûr. Son point faible est l’indécision et l’envie "
                 "de plaire à tout le monde.",
                 ["La Balance est le seul signe du zodiaque qui représente un objet et non un être vivant.",
                  "Les Grecs voyaient ici les pinces du Scorpion ; les Romains ont repris l’image de la balance, que "
                  "connaissaient déjà les Babyloniens. Les noms des étoiles « se souviennent » encore des pinces : "
                  "Zubenelgenubi signifie « la pince du sud ».",
                  "À l’époque de la Grèce antique, le Soleil se trouvait ici à l’équinoxe d’automne, quand le jour et la "
                  "nuit ont la même durée, d’où l’image d’une balance en équilibre."]),
    "Sco": _sign("Sco", "scorpion", "23 octobre – 21 novembre", "profondeur, passion, pouvoir, renaissance",
                 "Le plus profond des signes d’eau : le Scorpion cherche le fond des choses, l’intimité vraie et cette "
                 "force qui a traversé une crise. Un signe attentif et entier. Son point faible est la jalousie, la "
                 "méfiance et les extrêmes.",
                 ["Le chasseur Orion se vantait de tuer tous les animaux de la terre, alors Gaïa, déesse de la terre, "
                  "envoya un scorpion qui le piqua. Tous deux furent placés aux deux bouts du ciel : quand le Scorpion "
                  "se lève, Orion se couche.",
                  "L’étoile rouge Antarès doit son nom, « rivale d’Arès », c’est-à-dire de Mars, à sa couleur. C’est une "
                  "supergéante des centaines de fois plus grande que le Soleil.",
                  "Dans la tradition médiévale, le symbole supérieur du Scorpion est l’aigle. Il fait partie des quatre "
                  "signes fixes, avec le lion, le taureau et l’homme (le Verseau)."]),
    "Sag": _sign("Sag", "sagittaire", "22 novembre – 21 décembre", "liberté, sens, voyages, foi",
                 "Le signe du voyageur et du philosophe : le Sagittaire vise au-delà de l’horizon, vers de nouveaux pays, "
                 "le savoir et le sens. Un signe optimiste, franc et généreux. Son point faible est l’excès de confiance "
                 "et l’impatience devant les limites.",
                 ["Le Sagittaire est un centaure armé d’un arc. On le relie souvent au sage Chiron, maître d’Achille et "
                  "d’Asclépios, et dans une autre version à Crotos, fils de Pan, à qui l’on attribue l’invention du tir "
                  "à l’arc.",
                  "Le centre de notre galaxie, avec son trou noir supermassif, se trouve en direction du Sagittaire.",
                  "Les étoiles les plus brillantes du Sagittaire dessinent une figure connue en anglais sous le nom de "
                  "« la Théière »."]),
    "Cap": _sign("Cap", "capricorne", "22 décembre – 19 janvier", "buts, responsabilité, endurance, expérience",
                 "Le signe du sommet : le Capricorne construit sur le long terme, pas à pas, et apprécie les résultats "
                 "qui résistent au temps. Un signe sérieux, discipliné, fiable. Son point faible est la froideur et une "
                 "trop grande exigence envers soi.",
                 ["Le Capricorne est une chèvre marine : tête et pattes avant de chèvre, queue de poisson. Dans le mythe "
                  "grec, le dieu Pan sauta dans le Nil pour échapper au monstre Typhon et se changea à moitié en "
                  "poisson.",
                  "Une autre version le relie à la chèvre Amalthée, qui allaita Zeus enfant ; sa corne devint la corne "
                  "d’abondance.",
                  "Le tropique du Capricorne doit son nom au fait qu’à l’époque de la Grèce antique, le Soleil se "
                  "trouvait dans cette constellation au solstice d’hiver. La chèvre-poisson est plus ancienne encore : "
                  "on la connaissait déjà à Babylone."]),
    "Aqu": _sign("Aqu", "verseau", "20 janvier – 18 février", "liberté, idées, amitié, avenir",
                 "Le signe du réformateur : le Verseau pense au-delà des règles et se soucie de la cause commune. Un "
                 "signe indépendant, amical, original. Son point faible est la distance émotionnelle et l’entêtement "
                 "dans ses convictions.",
                 ["Le Verseau est Ganymède, le plus beau jeune homme de Troie. L’aigle de Zeus l’emporta sur l’Olympe, où "
                  "il devint l’échanson des dieux.",
                  "La constellation se trouve dans la partie « aquatique » du ciel, près des Poissons, de la Baleine "
                  "(Cetus) et du Poisson austral ; à Babylone, on associait cette région aux pluies et aux crues.",
                  "« L’ère du Verseau » est le moment où la précession fera passer le point de l’équinoxe de printemps "
                  "des Poissons au Verseau. Astronomes et astrologues ne s’accordent pas sur la date exacte."]),
    "Pis": _sign("Pis", "poissons", "19 février – 20 mars", "compassion, imagination, intuition, unité",
                 "Le dernier signe du cercle : les Poissons ressentent tout et tout le monde, et vivent à travers "
                 "l’imagination et les rêves. Un signe sensible, créatif, au grand cœur. Son point faible est le flou "
                 "des limites et la fuite hors de la réalité.",
                 ["Pour échapper à Typhon, Aphrodite et son fils Éros se changèrent en poissons et s’attachèrent avec un "
                  "cordon pour ne pas se perdre. L’étoile placée au nœud de ce cordon s’appelle Alrescha, « le cordon ».",
                  "Le point de l’équinoxe de printemps, début du zodiaque tropical (0° du Bélier), se trouve aujourd’hui "
                  "dans la constellation des Poissons.",
                  "Le poisson fut l’un des premiers symboles chrétiens, et l’on appelle souvent les deux derniers "
                  "millénaires « l’ère des Poissons »."]),
}

# ---------- Planètes ----------
PLANETS = {
    "Sun": {
        "slug": "soleil",
        "about": ("Le centre du thème : la vitalité, la volonté et le moi conscient ; ce qu’une personne veut devenir et "
                  "la façon dont elle rayonne pour les autres."),
        "influence": "estime de soi, créativité, leadership, père et figures d’autorité, vitalité",
        "facts": [
            "En un an, le Soleil parcourt tout le zodiaque et passe environ un mois dans chaque signe. C’est pourquoi on "
            "appelle le signe solaire tout simplement « votre signe ».",
            "Dans le mythe, c’est Hélios, qui conduit chaque jour son char de feu à travers le ciel, et Apollon, dieu de "
            "la lumière et des arts.",
            "En astrologie, le Soleil et la Lune sont appelés des luminaires et non des planètes, mais dans le thème ils "
            "agissent avec tous les autres.",
        ],
    },
    "Moon": {
        "slug": "lune",
        "about": ("Les sentiments, les besoins et les habitudes : les réactions instinctives et tout ce qui fait qu’une "
                  "personne se sent en sécurité, chez elle."),
        "influence": "émotions et humeur, foyer et soin, mère, bien-être, mémoire et habitudes",
        "facts": [
            "Le corps le plus rapide du thème : la Lune fait le tour du zodiaque en 27,3 jours, soit environ deux jours "
            "et demi par signe. L’heure de naissance compte donc pour le signe lunaire.",
            "D’une nouvelle lune à la suivante, il s’écoule en moyenne 29,5 jours : depuis l’Antiquité, on construit des "
            "calendriers sur ce rythme.",
            "Dans le mythe, c’est Séléné et Artémis. Dans beaucoup de cultures, la Lune est liée à la maternité et au "
            "passage du temps.",
        ],
    },
    "Mercury": {
        "slug": "mercure",
        "about": ("La pensée et le langage : la façon dont une personne réfléchit, parle, apprend, négocie et échange "
                  "des informations."),
        "influence": "pensée, parole et écriture, apprentissage, commerce, petits trajets, frères et sœurs",
        "facts": [
            "Dans le ciel, Mercure ne s’éloigne jamais de plus de 28° du Soleil : il se trouve donc toujours dans le même "
            "signe que lui ou dans un signe voisin.",
            "Environ trois fois par an, Mercure devient rétrograde : vu de la Terre, il semble reculer.",
            "Il porte le nom de Mercure, l’Hermès grec : messager des dieux et protecteur du commerce, des voyageurs et "
            "de la parole.",
        ],
    },
    "Venus": {
        "slug": "venus",
        "about": ("L’amour, la beauté et les valeurs : ce qu’une personne aime, qui et quoi elle choisit, et la façon "
                  "dont elle vit le plaisir."),
        "influence": "amour et attirance, goût et art, argent et confort, amitié, harmonie des relations",
        "facts": [
            "La planète la plus brillante du ciel, « l’étoile du matin » ou « l’étoile du soir ». Elle ne s’éloigne "
            "jamais de plus de 47° du Soleil.",
            "En huit ans, les points où Vénus rejoint le Soleil dessinent dans le ciel une étoile à cinq branches presque "
            "parfaite.",
            "Elle porte le nom de la déesse romaine de l’amour, l’Aphrodite grecque.",
        ],
    },
    "Mars": {
        "slug": "mars",
        "about": ("L’énergie de l’action : la façon dont une personne désire, lutte, se défend et obtient ce qu’elle "
                  "cherche."),
        "influence": "volonté et élan, passion, sport et force physique, conflit, courage, colère",
        "facts": [
            "Mars doit sa couleur rouge à l’oxyde de fer de sa surface. Il fait le tour du zodiaque en deux ans environ.",
            "Ses lunes sont Phobos et Déimos, « Peur » et « Terreur », comme les fils du dieu de la guerre.",
            "Il porte le nom du dieu romain de la guerre, l’Arès grec.",
        ],
    },
    "Jupiter": {
        "slug": "jupiter",
        "about": "La croissance et le sens : là où une personne s’élargit, croit, apprend et a de la chance.",
        "influence": "occasions et chance, études, voyages, vision du monde et foi, générosité, loi",
        "facts": [
            "La plus grande planète du système solaire. Elle fait le tour du zodiaque en 12 ans environ : un signe par "
            "an.",
            "Les astronomes de la Chine ancienne appelaient Jupiter « l’Étoile de l’année » et comptaient les années "
            "d’après lui.",
            "Elle porte le nom de Jupiter, le Zeus grec, roi des dieux.",
        ],
    },
    "Saturn": {
        "slug": "saturne",
        "about": ("La structure et le temps : les limites, les devoirs, la discipline et ce qu’une personne construit "
                  "pour durer."),
        "influence": "responsabilité, peurs et limites, longue carrière, autorité, maturité",
        "facts": [
            "La planète la plus lointaine visible à l’œil nu ; jusqu’en 1781, on pensait qu’elle marquait la limite du "
            "système solaire.",
            "Saturne met environ 29,5 ans à faire le tour du zodiaque. Les astrologues voient dans son retour à la "
            "position de naissance, vers 29 et 58 ans, des étapes de maturation.",
            "Elle porte le nom du Saturne romain, le Cronos grec ; en son honneur, les Romains célébraient les "
            "Saturnales.",
        ],
    },
    "Uranus": {
        "slug": "uranus",
        "about": ("La liberté et les surprises : là où une personne veut être différente, rompt avec l’habituel et "
                  "invente du nouveau."),
        "influence": "indépendance, changements soudains, technologie, idées neuves, révolte, communautés",
        "facts": [
            "La première planète découverte au télescope : William Herschel l’a vue en 1781.",
            "Elle fait le tour du zodiaque en 84 ans, soit environ sept ans par signe : son signe décrit donc une "
            "génération plus qu’une personne.",
            "Elle tourne comme si elle était couchée : son axe est incliné de presque 98°.",
        ],
    },
    "Neptune": {
        "slug": "neptune",
        "about": ("Les rêves et la dissolution : l’imagination, la compassion, la foi, mais aussi le brouillard où l’on "
                  "se perd facilement."),
        "influence": "intuition, art et musique, spiritualité, idéaux, illusions et dépendances",
        "facts": [
            "Découverte « au bout de la plume » : en 1846, Urbain Le Verrier a calculé l’endroit où devait se trouver la "
            "planète, et Johann Galle l’a trouvée presque exactement là.",
            "Neptune passe environ 14 ans dans un signe et met 165 ans à parcourir tout le zodiaque.",
            "Elle porte le nom du dieu romain de la mer, le Poséidon grec.",
        ],
    },
    "Pluto": {
        "slug": "pluton",
        "about": ("Le pouvoir et le changement profond : ce qui meurt et renaît chez une personne, et là où elle se "
                  "confronte au pouvoir."),
        "influence": "crises et renaissance, pouvoir et contrôle, caché, psychologie, ressources partagées",
        "facts": [
            "Clyde Tombaugh l’a découvert en 1930. En 2006, les astronomes l’ont reclassé en planète naine, mais en "
            "astrologie il reste un point à part entière du thème.",
            "Son orbite est allongée : Pluton passe donc entre 11 et plus de 30 ans dans un signe, et le tour complet lui "
            "prend environ 248 ans.",
            "Son nom a été proposé par Venetia Burney, une fillette de onze ans d’Oxford, d’après le dieu des Enfers.",
        ],
    },
}
PLANET_ORDER = list(PLANETS)
RULERS = _UK.RULERS
RULERS_TRAD = _UK.RULERS_TRAD
JOY = _UK.JOY

# ---------- Maisons ----------
HOUSES = {
    1: {"nick": "le moi et les débuts",
        "spheres": "personnalité, corps et apparence, tempérament, première impression, nouveaux projets",
        "text": ("La maison qui commence à l’ascendant. Elle montre comment une personne entre dans le monde : ses "
                 "manières, son énergie physique et ce que les autres remarquent d’abord.")},
    2: {"nick": "le trésor",
        "spheres": "argent et revenus, possessions, talents, valeur personnelle",
        "text": ("La maison des ressources personnelles : ce qu’une personne possède, sait faire et apprécie. Elle décrit "
                 "le rapport à l’argent et le sentiment de sa propre valeur.")},
    3: {"nick": "le messager",
        "spheres": "communication, apprentissage, frères et sœurs, voisins, petits trajets",
        "text": ("La maison du monde proche : conversations, messages, école et trajets de tous les jours. Elle montre "
                 "comment une personne pense à voix haute et échange des informations.")},
    4: {"nick": "les racines",
        "spheres": "foyer et famille, parents, origines, logement, base intérieure",
        "text": ("Le point le plus bas du thème, qui commence à l’IC. C’est l’histoire familiale, la maison de l’enfance "
                 "et l’endroit où une personne se sent en sécurité.")},
    5: {"nick": "la scène",
        "spheres": "créativité, romance, enfants, loisirs, jeu et risque",
        "text": ("La maison de la joie et de l’expression de soi : tout ce que l’on fait par plaisir, de la romance aux "
                 "projets créatifs.")},
    6: {"nick": "l’atelier",
        "spheres": "travail quotidien, obligations, routine, santé, animaux de compagnie",
        "text": ("La maison de la vie de tous les jours : comment s’organise une journée ordinaire, comment une personne "
                 "travaille, prend soin de son corps et garde de l’ordre.")},
    7: {"nick": "le miroir",
        "spheres": "mariage et couple, associations, contrats, rivaux déclarés",
        "text": ("La maison qui commence au descendant, celle de l’autre. Elle montre qui une personne choisit d’avoir à "
                 "ses côtés et ce qu’elle apprend dans les relations à deux.")},
    8: {"nick": "les profondeurs",
        "spheres": "argent partagé, prêts et héritages, intimité, crises, changement profond",
        "text": ("La maison de ce qu’une personne partage avec d’autres et de ce qui la transforme en profondeur : la "
                 "confiance, le risque, la perte et le renouveau.")},
    9: {"nick": "l’horizon",
        "spheres": "voyages, études supérieures, vision du monde, foi, pays étrangers, livres et maîtres",
        "text": ("La maison de l’élargissement : tout ce qui emmène une personne au-delà du connu, comme les longs "
                 "voyages, les grandes idées et la quête de sens.")},
    10: {"nick": "le sommet",
         "spheres": "carrière, vocation, statut, réputation, hiérarchie",
         "text": ("La maison qui commence au MC, le point le plus haut du thème. Elle montre les buts d’une personne, son "
                  "rôle public et le regard que le monde porte sur elle.")},
    11: {"nick": "le cercle",
         "spheres": "amitiés, personnes qui partagent les mêmes idées, communautés, espoirs et projets d’avenir",
         "text": "La maison du « nous » : les amitiés, les équipes et les buts qui dépassent sa propre vie."},
    12: {"nick": "les coulisses",
         "spheres": "inconscient, solitude, caché, service, retrait du monde",
         "text": ("La dernière maison du cercle : les fins et le silence. Elle garde ce qui agit sans se voir : les "
                  "peurs, les rêves, l’intuition et le besoin d’être à l’écart.")},
}
ORDINAL = {n: str(n) for n in range(1, 13)}
HOUSE_NAME = "maison {nth}"
HOUSE_SLUG = "maison-{n}"

# ---------- Noms ----------
PLANET_NAME = {"Sun": "Soleil", "Moon": "Lune", "Mercury": "Mercure", "Venus": "Vénus", "Mars": "Mars",
               "Jupiter": "Jupiter", "Saturn": "Saturne", "Uranus": "Uranus", "Neptune": "Neptune", "Pluto": "Pluton"}
# « Le Soleil », « La Lune » dans les titres de page (seo_library: PLANET_TITLE_NAME)
PLANET_TITLE_NAME = {"Sun": "Le Soleil", "Moon": "La Lune"}
# « le Soleil », « la Lune » dans une phrase ; les autres planètes sans article
PLANET_THE = {"Sun": "le Soleil", "Moon": "la Lune"}
SIGN_NAME = {"Ari": "Bélier", "Tau": "Taureau", "Gem": "Gémeaux", "Can": "Cancer", "Leo": "Lion", "Vir": "Vierge",
             "Lib": "Balance", "Sco": "Scorpion", "Sag": "Sagittaire", "Cap": "Capricorne", "Aqu": "Verseau",
             "Pis": "Poissons"}
SIGN_LOC = {k: "en " + v for k, v in SIGN_NAME.items()}
ASPECT_NAME = {"conjunction": "conjonction", "sextile": "sextile", "square": "carré", "trine": "trigone",
               "opposition": "opposition", "semi-sextile": "semi-sextile", "quintile": "quintile",
               "quincunx": "quinconce"}
DECIMAL = ","

# ---------- Planètes en signes, planètes en maisons, maisons en signes ----------
from texts_library_fr_combos import PLANET_IN_SIGN, PLANET_IN_HOUSE, HOUSE_IN_SIGN  # noqa: E402
from texts_seo_fr import SIGN_GEN                                    # «10° du Bélier» у прикладі аспекту

# ---------- Aspects ----------
GROUP_ASPECTS = "Aspects"
GROUP_ASPECTS_LEAD = ("Les angles entre planètes. L’aspect montre comment deux planètes travaillent ensemble : elles se "
                      "renforcent, se soutiennent ou se disputent.")
ANCHOR_ASPECTS = "aspects"
ASPECT_DIR = "aspects"
ASPECT_TITLE = "{name} en astrologie : aspect de {angle}, sens et orbe"
ASPECT_H1 = "{name} en astrologie"
ASPECT_DESC = ("{name} ({angle}) dans le thème natal : {nick}. Le sens de l’aspect, les signes qu’il relie, son orbe et "
               "des faits curieux.")
ASPECT_FACTS = "L’aspect en un coup d’œil"
ASPECT_ANGLE = "Angle"
ASPECT_CIRCLE = "Part du cercle"
ASPECT_SIGNS = "Signes"
ASPECT_EXAMPLE = "Exemple"
ASPECT_ORB = "Orbe sur ce site"
ASPECT_KIND = "Type"
ASPECT_HOW = "Comment il se manifeste"
ASPECT_SIGNS_NOTE = ("Les aspects se mesurent en degrés, pas en signes. Près du bord d’un signe, un aspect relie donc "
                     "parfois d’autres éléments que d’habitude.")
ASPECT_ORB_NOTE = ("L’orbe est l’écart permis entre un aspect et son angle exact. Chaque astrologue utilise ses propres "
                   "orbes ; voici ceux de ce site.")
CIRCLE_ZERO = "les planètes sont côte à côte, l’angle est presque nul"
CIRCLE_PART = "{part} du cercle"
ASPECT_REL = {
    "same": "le même signe : même élément et même mode",
    "next": "signes voisins : éléments différents et modes différents",
    "friendly": "signes à deux pas l’un de l’autre : éléments qui s’entendent bien, {pairs}",
    "cross": "signes du même mode, mais d’éléments différents",
    "element": "signes du même élément",
    "opposite": "signes opposés : même mode et éléments qui se complètent, {pairs}",
    "far": "signes sans élément ni mode en commun",
    "none": "l’angle ne tombe pas sur les limites des signes : il couvre {signs} plus {deg}°, et n’importe quels éléments "
            "peuvent donc se rencontrer",
}
ASPECT_PAIRS = "{a} et {b}"
SIGNS_COUNT = {1: "un signe", 2: "deux signes", 3: "trois signes", 4: "quatre signes", 5: "cinq signes"}
ASPECT_EXAMPLE_TEXT = "{deg_a}° {sign_a} — {deg_b}° {sign_b}"
ORB_MAJOR = "jusqu’à {natal}° dans le thème natal, jusqu’à {transit}° dans les transits"
ORB_MINOR = "jusqu’à {orb}° dans le thème natal, dans une liste à part d’aspects mineurs"
ORB_YOD = "jusqu’à {orb}°, uniquement au sein d’un yod"
ASPECT_KINDS = {"major": "aspect majeur (classique)", "minor": "aspect mineur"}

ASPECTS = {
    "conjunction": {
        "slug": "conjonction", "kind": "major", "nick": "deux planètes côte à côte",
        "keywords": "fusion, renfort, concentration, qualité nouvelle",
        "essence": ("Deux planètes sont côte à côte et agissent comme une seule. Leurs thèmes se mêlent et se renforcent, "
                    "c’est pourquoi une conjonction saute aux yeux dans un thème."),
        "how": ("Le vécu d’une conjonction dépend des planètes. Vénus avec Jupiter apporte chaleur et aisance, tandis que "
                "Mars avec Saturne met en tension l’élan et le frein. Une personne ressent rarement ces planètes "
                "séparément : pour elle, c’est un seul trait."),
        "plus": "forte concentration, unité, l’énergie de deux planètes dans la même direction",
        "minus": "difficulté à distinguer une planète de l’autre ; extrêmes quand des forces contraires se rejoignent",
        "facts": [
            "L’un des cinq aspects qu’utilisait déjà l’astronome alexandrin Claude Ptolémée.",
            "Presque tous les astrologues donnent à la conjonction l’orbe le plus large : deux planètes proches se "
            "remarquent même à plusieurs degrés de distance.",
            "On appelle depuis longtemps « grandes conjonctions » les rencontres de Jupiter et de Saturne. Dans son livre "
            "« De l’étoile nouvelle » (1606), Kepler a montré comment ces rencontres passent d’un élément au suivant.",
        ],
    },
    "sextile": {
        "slug": "sextile", "kind": "major", "nick": "une occasion qui attend un pas",
        "keywords": "occasion, échange, coopération, savoir-faire",
        "essence": ("Le sextile relie des planètes qui s’accordent facilement. Cependant, il ne fait rien tout seul : son "
                    "bénéfice apparaît quand la personne agit."),
        "how": ("Le sextile donne à deux planètes une langue commune : l’une propose, l’autre saisit. On le remarque "
                "surtout dans la conversation, l’apprentissage et le travail d’équipe. Il est plus concret que le trigone "
                "et plus tourné vers l’entourage."),
        "plus": "aisance à communiquer, talent pour combiner des compétences différentes, envie de saisir une occasion",
        "minus": "une occasion peut passer inaperçue si personne n’y répond",
        "facts": [
            "L’un des cinq aspects classiques de Ptolémée. Avec le trigone, il est considéré comme un aspect « facile ».",
            "On appelle souvent le sextile l’aspect de la communication : échanger des idées, rencontrer du monde, "
            "trouver un accord.",
            "Son orbe est en général un peu plus étroit que celui de la conjonction, du carré, du trigone et de "
            "l’opposition.",
        ],
    },
    "square": {
        "slug": "carre", "kind": "major", "nick": "une tension qui pousse à agir",
        "keywords": "friction, défi, action, croissance",
        "essence": ("Des planètes en carré tirent dans des directions différentes. La friction empêche la personne de "
                    "rester sur place et l’oblige à chercher une issue."),
        "how": ("Le carré se ressent comme une dispute entre deux besoins, tous deux présents au même moment. Une personne "
                "peut longtemps osciller de l’un à l’autre. Pourtant, c’est lui qui donne force et persévérance à qui "
                "apprend à agir au lieu d’esquiver la tension."),
        "plus": "énergie, courage, capacité à franchir les obstacles, expérience gagnée par l’effort",
        "minus": "tension intérieure, décisions hâtives, conflits qui reviennent",
        "facts": [
            "L’un des cinq aspects de Ptolémée. Avec l’opposition, il est considéré comme un aspect « difficile ».",
            "Certains astrologues voient dans le carré l’aspect le plus intéressant : il donne de la force à qui a assez "
            "de courage et d’endurance.",
            "Ici, le « carré » n’est pas une figure, mais un angle droit entre deux planètes sur la roue du thème.",
        ],
    },
    "trine": {
        "slug": "trigone", "kind": "major", "nick": "une aisance naturelle et un don",
        "keywords": "harmonie, don, facilité, chance",
        "essence": ("Le trigone relie le plus souvent des signes du même élément : les planètes se comprennent sans "
                    "effort. C’est le plus harmonieux des aspects majeurs."),
        "how": ("Le trigone, c’est ce qui vient tout seul : un talent, un soutien, un heureux hasard. Il passe souvent "
                "inaperçu, parce que la personne trouve cela normal. Son risque est la passivité : un don que l’on ne "
                "cultive pas reste inutilisé."),
        "plus": "talent naturel, calme intérieur, capacité à recevoir du soutien",
        "minus": "paresse, habitude du confort, don sous-estimé",
        "facts": [
            "L’un des cinq aspects de Ptolémée. Avec le sextile, il est considéré comme un aspect « facile ».",
            "Le mot vient du grec et signifie « triangle ». Les trois signes d’un même élément forment sur le cercle un "
            "triangle équilatéral ; c’est pourquoi on appelle aussi les éléments triplicités ou trigones.",
        ],
    },
    "opposition": {
        "slug": "opposition", "kind": "major", "nick": "deux pôles en quête d’équilibre",
        "keywords": "polarité, équilibre, les autres, prise de conscience",
        "essence": ("Les planètes se font face depuis des signes opposés. Elles tirent en sens contraire, et la tâche "
                    "principale d’une opposition est de trouver l’équilibre."),
        "how": ("L’opposition ressemble à une balançoire : une personne se donne à une planète, puis court vers l’autre. "
                "Souvent, elle voit l’une des deux chez quelqu’un d’autre, partenaire, rival ou proche. Quand elle "
                "parvient à tenir les deux pôles, l’opposition donne un regard large et un talent pour négocier."),
        "plus": "regard large, capacité à voir les deux côtés, don pour la collaboration",
        "minus": "va-et-vient entre les extrêmes, habitude de reprocher ses difficultés aux autres",
        "facts": [
            "L’un des cinq aspects de Ptolémée. La tradition jugeait l’opposition défavorable ; l’astrologie moderne y "
            "voit aussi un chemin vers la maturité.",
            "L’opposition la plus connue est la pleine lune : le Soleil et la Lune se font face.",
        ],
    },
    "semi-sextile": {
        "slug": "semi-sextile", "kind": "minor", "nick": "des voisins qui parlent deux langues",
        "keywords": "voisinage, friction légère, ajustement",
        "essence": ("Le semi-sextile relie le plus souvent des signes voisins qui n’ont rien en commun. La tension entre "
                    "les planètes est discrète, mais constante."),
        "how": ("Les deux planètes sont proches, mais se comprennent mal. La personne le vit comme une petite gêne plutôt "
                "que comme un conflit. Peu à peu, elle apprend à combiner deux besoins différents, et cela devient une "
                "compétence utile."),
        "plus": "souplesse, capacité d’adaptation, mélange pratique de qualités différentes",
        "minus": "une inquiétude légère mais constante, difficile à expliquer",
        "facts": [
            "Un aspect mineur. Certaines sources le décrivent comme légèrement harmonieux, d’autres comme un aspect de "
            "friction discrète.",
            "Son orbe est étroit : en général autour de 1°.",
        ],
    },
    "quintile": {
        "slug": "quintile", "kind": "minor", "nick": "une étincelle créative et un style à soi",
        "keywords": "talent, créativité, savoir-faire, originalité",
        "essence": ("Le quintile est lié à la capacité de créer et de voir des motifs là où d’autres n’en voient pas. Il "
                    "ne pousse pas comme un carré et n’arrive pas tout seul comme un trigone."),
        "how": ("Le quintile se manifeste comme une étincelle particulière, qui grandit avec la pratique, et comme un "
                "style personnel. Les planètes en quintile suggèrent ce que la personne pourrait justement maîtriser. "
                "Sans travail, cette étincelle passe facilement inaperçue."),
        "plus": "originalité, approche créative, main sûre dans le métier et la résolution de problèmes",
        "minus": "une capacité facile à ne pas voir et à ne jamais développer",
        "facts": [
            "Le quintile fait partie des aspects que Johannes Kepler a décrits dans « L’Harmonie du monde » (1619). "
            "Ptolémée ne l’utilisait pas.",
            "Son orbe est très étroit : en général d’un demi-degré à deux degrés.",
        ],
    },
    "quincunx": {
        "slug": "quinconce", "kind": "minor", "nick": "deux thèmes à ajuster sans cesse",
        "keywords": "ajustement, correction, inconfort, recherche d’équilibre",
        "essence": ("Le quinconce relie des signes sans élément ni mode en commun : les planètes se comprennent mal. La "
                    "tension n’éclate pas comme dans un carré, elle s’accumule."),
        "how": ("La personne ajuste toujours quelque chose, et chaque fois pour un temps seulement : un domaine de la vie "
                "semble en gêner un autre. Une solution rapide et définitive marche rarement ici. Quand l’ajustement "
                "constant est accepté comme normal, ces planètes commencent à travailler ensemble."),
        "plus": "souplesse, attention aux détails, capacité à changer d’approche",
        "minus": "sentiment d’inconfort, fatigue de corriger sans cesse",
        "facts": [
            "On l’appelle aussi inconjonction, c’est-à-dire « non relié ».",
            "Deux planètes en sextile qui forment chacune un quinconce avec une troisième créent la figure appelée yod. "
            "On la connaît aussi sous le nom de « Doigt de Dieu ».",
        ],
    },
}
ASPECT_ORDER = list(ASPECTS)

# ---------- Planètes rétrogrades dans le thème ----------
GROUP_RETRO = "Planètes rétrogrades"
GROUP_RETRO_LEAD = ("Des planètes qui, au moment de la naissance, semblaient reculer vues de la Terre. Ce que cela "
                    "signifie dans le thème natal, à quelle fréquence cela arrive et la différence avec une planète "
                    "rétrograde dans le ciel.")
ANCHOR_RETRO = "retrogrades"
RETRO_SLUG = "retrogrades"
RETRO_MENU_ALL = "Que veut dire rétrograde"
RETRO_TITLE = "Planètes rétrogrades dans le thème natal : leur sens"
RETRO_H1 = "Planètes rétrogrades dans le thème natal"
RETRO_DESC = ("Le sens d’une planète rétrograde dans le thème natal : Mercure, Vénus, Mars et les lentes, leur fréquence "
              "et la différence avec une rétrogradation dans le ciel.")
RETRO_LEAD = ("Une planète rétrograde dans le thème est une planète qui, au moment de la naissance, semblait reculer vue "
              "de la Terre. Dans le tableau des planètes, elle est marquée de la lettre R ou Rx.")
RETRO_SECTIONS = [
    ("Pourquoi une planète « recule »",
     "Aucune planète ne fait vraiment demi-tour. La Terre avance elle aussi sur son orbite, et quand elle dépasse une "
     "planète plus lointaine, celle-ci semble s’arrêter dans le ciel, reculer, puis repartir en avant. De la même façon, "
     "une voiture que l’on double sur la route paraît un instant aller en arrière. Mercure et Vénus « reculent » quand "
     "elles passent entre le Soleil et la Terre."),
    ("Le Soleil et la Lune ne sont jamais rétrogrades",
     "Vus de la Terre, le Soleil et la Lune avancent toujours dans le zodiaque. Dans le thème, seules les planètes, de "
     "Mercure à Pluton, peuvent donc être rétrogrades."),
    ("Ce que signifie une planète rétrograde dans le thème",
     "L’énergie de cette planète se tourne vers l’intérieur : la personne vit et pense d’abord son thème, et ne le montre "
     "qu’ensuite. Il peut s’épanouir plus tard, par un chemin inhabituel ou en revenant sur ce qui a déjà été parcouru. "
     "Une planète rétrograde n’est pas plus faible que les autres ; elle agit autrement."),
    ("Planètes personnelles et planètes lentes",
     "La rétrogradation compte surtout pour Mercure, Vénus et Mars : elles décrivent la façon dont une personne pense, "
     "aime et agit. Jupiter, Saturne, Uranus, Neptune et Pluton sont rétrogrades plusieurs mois par an : dans un thème, "
     "c’est courant. Leur rétrogradation se lit comme une nuance, avec le signe, la maison et les aspects."),
    ("Une nuance, pas un verdict",
     "Le signe, la maison et les aspects d’une planète pèsent plus que son mouvement. C’est pourquoi beaucoup "
     "d’astrologues ne parlent pas des rétrogrades au premier regard sur un thème. L’astrologie traditionnelle y voyait "
     "des retards et des obstacles ; l’astrologie moderne y voit une autre façon de s’exprimer, plus intérieure."),
]
RETRO_HISTORY_TITLE = "Un peu d’histoire"
RETRO_HISTORY = [
    "Le mot « rétrograde » vient du latin et signifie « qui marche en arrière ».",
    "Le mot « planète » signifie « errante » en grec. Les astronomes de l’Antiquité étaient intrigués par ces lumières "
    "qui tantôt avançaient, tantôt reculaient.",
    "Pour expliquer ces reculs, Apollonios proposa dès le IIIe siècle av. J.-C. les épicycles : de petits cercles que la "
    "planète parcourt tout en tournant autour de la Terre.",
    "Ptolémée employait les mots « rétrograde » et « direct » pour le mouvement des planètes parmi les étoiles. C’est à "
    "l’époque de Copernic que l’on comprit qu’il s’agit d’une illusion due au mouvement de la Terre elle-même.",
]
RETRO_TABLE_TITLE = "À quelle fréquence les planètes sont rétrogrades"
RETRO_COL_PLANET = "Planète"
RETRO_COL_EVERY = "Fréquence"
RETRO_COL_LONG = "Durée de la rétrogradation"
RETRO_COL_SHARE = "Personnes nées avec la planète rétrograde"
RETRO_TABLE_NOTE = ("Calculé d’après des tables astronomiques pour {a}–{b}. La part des personnes est la part du temps où "
                    "la planète est rétrograde : c’est ce que l’on obtient si les naissances se répartissent également "
                    "dans l’année.")
RETRO_CALENDAR = "Quand les planètes sont-elles rétrogrades cette année et la suivante ? Voyez le {link}."
RETRO_CALENDAR_LINK = "calendrier des planètes rétrogrades"
RETRO_ARTICLES = "Chaque planète en détail"
RETRO_PLANET_TITLE = "{name} {adj} dans le thème natal : sens"
RETRO_PLANET_H1 = "{name} {adj} dans le thème natal"
RETRO_PLANET_DESC = ("{name} {adj} dans le thème natal : {nick}. Son sens, ses points forts et faibles, sa fréquence.")
RETRO_ADJ = {"m": "rétrograde", "f": "rétrograde"}
RETRO_NAME = "{name} {adj}"   # « Mercure rétrograde »: прикметник після назви
RETRO_FACTS = "La rétrogradation en un coup d’œil"
RETRO_HOW = "Comment elle se manifeste"
RETRO_MORE = "Rétrograde"
RETRO_PLANET_LINK = "{name} {adj} dans le thème natal"
RETRO_ABOUT_PLANET = "Sur la planète elle-même"
RETRO_BACK = "Planètes rétrogrades"
RETRO_EVERY_DAYS = "tous les {days} jours"
RETRO_EVERY_YEAR = "à peu près une fois par an, tous les {days} jours"
RETRO_EVERY_YEARS = "une fois tous les {years} ans"
RETRO_LONG_TEXT = "de {a} à {b} jours"
RETRO_SHARE_TEXT = "environ {p} %"

RETRO_PLANETS = {
    "Mercury": {
        "slug": "mercure", "nick": "une pensée qui revient vérifier",
        "keywords": "réflexion, profondeur, double vérification, fil de pensée personnel",
        "essence": ("Avec Mercure rétrograde, la pensée travaille vers l’intérieur : d’abord réfléchir, ensuite parler. "
                    "Une telle personne assimile l’information plus lentement, mais plus en profondeur."),
        "how": ("Elle repose souvent une question, relit, revient sur ce qui a été dit. Répondre sur-le-champ lui est plus "
                "difficile que donner une réponse mûrie. Ses idées suivent des chemins inhabituels, et elle remarque ce "
                "qui échappe aux autres."),
        "plus": "profondeur de pensée, attention aux détails, angle original, humour à la logique bien à soi",
        "minus": "doute sur ses propres mots, lenteur à réagir dans la conversation, vérifications répétées",
        "facts": [
            "Mercure rétrograde dans le thème natal n’est pas la même chose que Mercure rétrograde en ce moment dans le "
            "ciel. Le ciel change en quelques semaines, tandis que le thème natal décrit un trait durable.",
            "Mercure devient rétrograde plus souvent que toute autre planète, plusieurs fois par an. Un Mercure "
            "rétrograde dans le thème natal est donc assez courant.",
        ],
    },
    "Venus": {
        "slug": "venus", "nick": "l’amour et le goût façonnés par l’expérience",
        "keywords": "valeurs personnelles, sentiments profonds, réserve, goût indépendant",
        "essence": ("Avec Vénus rétrograde, les sentiments sont profonds, mais ne se voient pas toujours. Une telle "
                    "personne se forge ses propres valeurs et son propre goût au lieu de suivre la mode."),
        "how": ("Dans les relations, il lui faut du temps pour comprendre ce qu’elle ressent vraiment. Une conversation "
                "légère peut lui coûter plus qu’un échange sérieux. Parfois la réserve cache un doute sur sa propre "
                "valeur ; apprendre à s’apprécier sans l’approbation des autres devient alors important."),
        "plus": "sentiments profonds, fidélité à ses valeurs, goût indépendant, sérieux dans la proximité",
        "minus": "timidité, doute sur sa propre valeur, habitude de cacher ses sentiments",
        "facts": [
            "Vénus rétrograde est la rétrogradation la plus rare dans les thèmes natals : moins de gens l’ont que "
            "n’importe quelle autre planète rétrograde.",
            "Vénus recule autour de sa conjonction inférieure avec le Soleil, quand elle passe entre le Soleil et la "
            "Terre.",
        ],
    },
    "Mars": {
        "slug": "mars", "nick": "une force qui se rassemble d’abord au-dedans",
        "keywords": "action réfléchie, énergie intérieure, rythme personnel, conviction",
        "essence": ("Avec Mars rétrograde, l’énergie s’accumule d’abord à l’intérieur. Une telle personne pèse longtemps "
                    "le pour et le contre, puis agit avec une conviction profonde."),
        "how": ("La compétition directe et la pression peuvent la déstabiliser, et la colère éclate parfois d’un coup "
                "après avoir été longtemps contenue. Le plus souvent, elle atteint ses buts par des chemins détournés. "
                "Elle travaille mieux à son propre rythme, sans hâte."),
        "plus": "endurance, réflexion, force intérieure, capacité à agir à sa façon",
        "minus": "difficulté à se défendre, colère contenue qui déborde soudain, doute sur sa propre force",
        "facts": [
            "Mars devient rétrograde moins souvent que toute autre planète : un Mars rétrograde dans le thème est donc "
            "peu courant.",
            "Le milieu de la rétrogradation de Mars coïncide avec son opposition, quand la Terre passe entre le Soleil et "
            "Mars.",
        ],
    },
    "Jupiter": {
        "slug": "jupiter", "nick": "une foi trouvée sur son propre chemin",
        "keywords": "convictions personnelles, croissance intérieure, expérience vécue",
        "essence": ("Avec Jupiter rétrograde, une personne cherche le sens et la foi par elle-même. Les réponses toutes "
                    "faites et l’autorité d’autrui la convainquent moins que sa propre expérience."),
        "how": ("Ses idées peuvent être peu communes, et sa croissance va vers l’intérieur : d’abord la compréhension, "
                "ensuite la réussite visible. Elle a du mal à se fier à la chance et planifie donc avec soin. Il lui faut "
                "parfois s’autoriser ce que d’autres prennent sans hésiter."),
        "plus": "idées indépendantes, sagesse tirée de l’expérience, prudence",
        "minus": "méfiance envers la chance, souci excessif de l’avenir, doute de mériter ce qui est bon",
        "facts": [
            "Jupiter est rétrograde plusieurs mois par an : un Jupiter rétrograde dans le thème est donc courant, et non "
            "rare.",
            "Comme pour les autres planètes lentes, la rétrogradation de Jupiter est une nuance et non un trait "
            "principal : son signe et sa maison pèsent plus.",
        ],
    },
    "Saturn": {
        "slug": "saturne", "nick": "une discipline intérieure et des règles à soi",
        "keywords": "responsabilité, maîtrise de soi, règles intérieures",
        "essence": ("Saturne rétrograde tourne les limites et les devoirs vers l’intérieur. Une telle personne est son "
                    "propre juge sévère et apprend ses règles par l’expérience."),
        "how": ("De l’extérieur, elle peut sembler sûre d’elle, alors qu’au-dedans elle doute et craint de décevoir. Les "
                "règles formelles et le protocole la crispent parfois. Avec les années, elle acquiert une discipline à "
                "elle, plus solide que n’importe quelle exigence extérieure."),
        "plus": "autodiscipline, responsabilité, maturité gagnée par son propre travail",
        "minus": "culpabilité, exigence excessive envers soi, peur cachée de l’échec",
        "facts": [
            "Saturne est rétrograde plusieurs mois par an : cette position est donc courante dans les thèmes natals.",
            "Saturne devient rétrograde à peu près une fois par an, chaque fois que la Terre le rattrape sur son orbite.",
        ],
    },
    "Uranus": {
        "slug": "uranus", "nick": "une liberté qui grandit de l’intérieur",
        "keywords": "indépendance intérieure, changement silencieux, originalité",
        "essence": ("Uranus rétrograde rend le besoin de liberté intérieur. Une telle personne change en silence, et de "
                    "l’extérieur on ne voit pas toujours à quel point elle est différente."),
        "how": ("Elle peut cacher ses bizarreries et se méfier des changements brusques. À force d’être contenue, la "
                "tension éclate parfois en révolte soudaine, après quoi la vie reprend son cours. Tout va mieux quand son "
                "indépendance trouve une issue tranquille au quotidien."),
        "plus": "pensée originale, liberté intérieure, capacité à changer peu à peu",
        "minus": "peur du changement, mécontentement caché, éclats soudains après une longue patience",
        "facts": [
            "Uranus est rétrograde environ cinq mois par an : énormément de personnes l’ont donc rétrograde, et cette "
            "position décrit en partie une génération.",
            "Uranus est la première planète découverte au télescope : William Herschel l’a trouvée en 1781.",
        ],
    },
    "Neptune": {
        "slug": "neptune", "nick": "des rêves et une foi gardés à l’abri des regards",
        "keywords": "monde intérieur, rêves, compassion, intuition",
        "essence": ("Neptune rétrograde tourne les rêves, la foi et la compassion vers l’intérieur. Une telle personne "
                    "montre rarement sa vulnérabilité et sa quête spirituelle."),
        "how": ("Elle protège son monde intérieur et ne le partage qu’avec ses proches. Parfois elle craint de rêver en "
                "grand, ou s’attend au pire pour éviter la déception. La création et des pratiques spirituelles calmes "
                "l’aident à ouvrir ce qu’elle a longtemps gardé."),
        "plus": "intuition profonde, imagination riche, regard lucide sur les illusions",
        "minus": "méfiance, peur de rêver, vulnérabilité cachée",
        "facts": [
            "Les personnes nées à peu près dans les mêmes mois de chaque année ont Neptune rétrograde : on le lit donc "
            "avec le signe, la maison et les aspects.",
            "Galilée a vu Neptune en 1612–1613, mais l’a pris pour une étoile. Le jour où il l’a remarqué pour la "
            "première fois, Neptune venait de devenir rétrograde.",
        ],
    },
    "Pluto": {
        "slug": "pluton", "nick": "une force intérieure et un changement profond",
        "keywords": "force intérieure, profondeur, contrôle, renouveau",
        "essence": ("Pluton rétrograde tourne vers l’intérieur les thèmes du pouvoir, du contrôle et du changement "
                    "profond. Une telle personne les traverse en privé et en parle rarement."),
        "how": ("Elle peut craindre le contrôle ou la trahison et garder ces peurs pour elle. Son propre désir d’influence "
                "ne lui est pas toujours conscient. Les changements profonds de sa vie commencent souvent au-dedans, par "
                "une réflexion, et ne deviennent visibles qu’ensuite."),
        "plus": "force intérieure, capacité à se renouveler en profondeur, perspicacité",
        "minus": "méfiance cachée, peur de perdre le contrôle, habitude de tout traverser en solitaire",
        "facts": [
            "Pluton est rétrograde plus de cinq mois par an : énormément de personnes l’ont donc rétrograde.",
            "On observe aussi un mouvement rétrograde chez les planètes naines de la ceinture de Kuiper, le groupe auquel "
            "appartient Pluton.",
        ],
    },
}
RETRO_ORDER = list(RETRO_PLANETS)
