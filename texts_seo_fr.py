"""Version française des pages statiques du site (seo_site.py les construit sous /fr/; 01.01.2027, етап 1 французької
версії — як англійська й іспанська). Нейтральна міжнародна французька, звертання на «vous», лапки « … ».

Той самий набір імен, що в texts_seo_en.py (тест test_91_site_fr порівнює імена й ключі), плюс граматика французької:
SIGN_LOC «en Lion», SIGN_GEN з артиклем («12° du Lion», «12° de la Vierge», «12° des Poissons»), day_text
«1er mars 2027», десяткова кома, число 0 і 1 — однина («1,5 mois», «1,5 an»). Писано французькою з нуля в голосі
навика, а не перекладено речення за реченням. Про читача — без родових форм: не «vous êtes né(e)», а «à votre
naissance», «pour une naissance avant…». Перед « : ; ! ? » » і після « « » — нерозривний пробіл, апостроф — ’
(перевіряє тест). Календарі — за UTC, «La Lune aujourd’hui» й «Pleine lune et nouvelle lune» — за часом пристрою.
«Бібліотеки» (етап 2) і застосунку (етап 3) французькою поки немає: сайт не показує на них посилань.
"""

import brand

LANG = "fr"
HTML_LANG = "fr"
OG_LOCALE = "fr_FR"
HOME_SLUG = "fr"
CURRENCY = "EUR"
NUMBER_LOCALE = "fr-FR"

SITE_NAME = brand.BRAND_NAME
TAGLINE = "Votre thème natal expliqué simplement"

# ---------- Перемикач мов ----------
LANG_LABEL = "Langue"
LANG_SOON = "bientôt"

# ---------- Список «Калькулятори й календарі» ----------
MENU_TITLE = "Calculateurs et calendriers"
MENU_SHORT = "Calculateurs"
MENU_ALL = "Tous les calculateurs et calendriers"
MENU_GROUP_CALCS = "Calculateurs"
MENU_GROUP_CALS = "Calendriers"


def calendar_year(day):
    """La même règle que texts_seo.calendar_year: en décembre, le menu montre déjà les calendriers de l’année suivante."""
    return day.year + (1 if day.month == 12 else 0)


def menu_groups(year):
    calcs = [(c["slug"], c["nav"]) for c in CALCS.values()] + [(a["slug"], a["nav"]) for a in ANGLES]
    cals = [(TODAY["slug"], TODAY["nav"]), (SYZYGY["slug"], SYZYGY["nav"])] + [
        (d["slug"].format(year=year), d["nav"].format(year=year)) for d in (MOONCAL, RETRO_MERCURY, RETRO_ALL, ECLIPSES)]
    return [(MENU_GROUP_CALCS, calcs), (MENU_GROUP_CALS, cals)]


MENU_MARKS = {"calcul-signe-solaire": "☉", "calcul-signe-lunaire": "☽", "calcul-mercure": "☿",
              "calcul-venus": "♀", "calcul-mars": "♂", "calcul-jupiter": "♃",
              "calcul-saturne": "♄", "calcul-noeud-nord": "☊", "calcul-chiron": "⚷",
              "calcul-lilith": "⚸", "calcul-ascendant": "AC", "calcul-milieu-du-ciel": "MC",
              "calcul-descendant": "DC", "lune-aujourdhui": "◐", "pleine-lune-nouvelle-lune": "○",
              "calendrier-lunaire": "☾", "mercure-retrograde": "℞", "planetes-retrogrades": "℞", "eclipses": "●"}


def _stem(slug):
    return slug.split("/", 1)[-1].rstrip("0123456789").rstrip("-")


def menu_tile_html(slug, label, esc):
    """Le même balisage de tuile que texts_seo.menu_tile_html."""
    import glyphs
    key = _stem(slug)
    mark = MENU_MARKS[key]
    cal_keys = {_stem(TODAY["slug"]), _stem(SYZYGY["slug"])} | {
        _stem(d["slug"].split("-{")[0]) for d in (MOONCAL, RETRO_MERCURY, RETRO_ALL, ECLIPSES)}
    kind = "cal" if key in cal_keys else "calc"
    text = mark.isascii()
    mark_html = esc(mark) if text else esc(glyphs.g(mark))
    return (f'<span class="lib-mark{" lib-mark-text" if text else ""}" aria-hidden="true">{mark_html}</span>'
            f'<span class="lib-name">{esc(label)}</span>'), kind


# Кнопки ведуть у застосунок французькою (етап 3, 01.01.2027)
APP_CTA = "Créez votre thème natal"
APP_SHORT = "Créer un thème"
APP_CTA_NOTE = "Gratuit, avec une interprétation claire de chaque position."
CALC_PRIVACY = "Tout se calcule dans votre navigateur : votre date de naissance ne quitte pas votre appareil."
SOURCE_NOTE = ("Les positions des planètes sont calculées à l’avance avec la bibliothèque Kerykeion (Swiss Ephemeris) "
               "pour chaque changement de signe entre {first} et {last}. Le code du site est ouvert.")
SOURCE_LINK = "Code sur GitHub"
FOOTER_GROUPS = ["Calculateurs", "Calendriers", "Bibliothèque"]
CRUMB_HOME = "Accueil"
CRUMB_LABEL = "Fil d’Ariane"
THEME_GROUP = "Thème de couleur"
THEME_LABELS = {"light": "Thème clair", "dark": "Thème sombre"}
FAQ_TITLE = "Questions fréquentes"

# ---------- Форма калькулятора ----------
FORM_DATE = "Date de naissance"
FORM_TIME = "Heure de naissance"
FORM_TIME_HINT = "facultatif : laissez vide si vous ne la connaissez pas"
FORM_ZONE = "Lieu de naissance (fuseau horaire)"
FORM_BUTTON = "Calculer"
ZONES = [("Europe/Paris", "France (métropole)"), ("Europe/Brussels", "Belgique"), ("Europe/Zurich", "Suisse"),
         ("Europe/Luxembourg", "Luxembourg"), ("Europe/Monaco", "Monaco"),
         ("America/Toronto", "Canada — Québec, Ontario (Montréal, Ottawa)"),
         ("America/Halifax", "Canada — Atlantique (Moncton, Halifax)"),
         ("America/Winnipeg", "Canada — Centre (Winnipeg)"), ("America/Edmonton", "Canada — Alberta (Calgary)"),
         ("America/Vancouver", "Canada — Pacifique (Vancouver)"),
         ("America/Guadeloupe", "Guadeloupe"), ("America/Martinique", "Martinique"),
         ("America/Cayenne", "Guyane"), ("Indian/Reunion", "La Réunion"), ("Indian/Mayotte", "Mayotte"),
         ("Pacific/Noumea", "Nouvelle-Calédonie"), ("Pacific/Tahiti", "Polynésie française (Tahiti)"),
         ("America/Port-au-Prince", "Haïti"), ("Africa/Algiers", "Algérie"), ("Africa/Casablanca", "Maroc"),
         ("Africa/Tunis", "Tunisie"), ("Africa/Dakar", "Sénégal"), ("Africa/Abidjan", "Côte d’Ivoire"),
         ("Africa/Bamako", "Mali"), ("Africa/Ouagadougou", "Burkina Faso"), ("Africa/Conakry", "Guinée"),
         ("Africa/Porto-Novo", "Bénin"), ("Africa/Lome", "Togo"), ("Africa/Niamey", "Niger"),
         ("Africa/Douala", "Cameroun"), ("Africa/Libreville", "Gabon"), ("Africa/Brazzaville", "Congo (Brazzaville)"),
         ("Africa/Kinshasa", "RD Congo — Ouest (Kinshasa)"), ("Africa/Lubumbashi", "RD Congo — Est (Lubumbashi)"),
         ("Indian/Antananarivo", "Madagascar"), ("Indian/Mauritius", "Maurice"), ("Asia/Beirut", "Liban"),
         ("Europe/London", "Royaume-Uni"), ("Europe/Madrid", "Espagne"), ("Europe/Lisbon", "Portugal"),
         ("Europe/Rome", "Italie"), ("Europe/Berlin", "Allemagne"), ("Europe/Kiev", "Ukraine"),
         ("America/New_York", "États-Unis — Est (New York)"),
         ("America/Los_Angeles", "États-Unis — Pacifique (Los Angeles)")]
ZONE_PICK_LOCAL = True        # zirnyk.js сам обирає пояс пристрою (або додає його першим рядком)

JS = {
    "result": "{planet} {loc}",
    "choice": "Pour une naissance avant {time}, c’est {from_nom} ; après, c’est {to_nom}.",
    "your_time": "L’heure indiquée est {birth}, c’est donc {nom}.",
    "close": ("Le changement a eu lieu à seulement {minutes} min de votre heure de naissance. Si l’heure notée est "
              "approximative, mieux vaut vérifier le signe dans un thème complet, avec votre lieu de naissance."),
    "no_time": "Ajoutez votre heure de naissance pour savoir lequel des deux est le vôtre.",
    "before": "Si c’était avant {time}",
    "after": "Si c’était après {time}",
    "range": "Le calculateur fonctionne pour les dates de {first} à {last}.",
    "bad_date": "Indiquez votre date de naissance.",
    "more": "En savoir plus sur ce signe",
    "more_planet": "Lire la suite",
    "your_zone": "Mon fuseau horaire actuel ({zone})",
}
_CHANGE = ("{who} a changé de signe ce jour-là à {time}, dans le fuseau horaire choisi : {from_loc} avant cette "
           "minute, {to_loc} ensuite.")
CHANGE = {
    "Sun": _CHANGE.replace("{who}", "Le Soleil"),
    "Moon": _CHANGE.replace("{who}", "La Lune"),
    "Mercury": _CHANGE.replace("{who}", "Mercure"),
    "Venus": _CHANGE.replace("{who}", "Vénus"),
    "Mars": _CHANGE.replace("{who}", "Mars"),
    "Jupiter": _CHANGE.replace("{who}", "Jupiter"),
    "Saturn": _CHANGE.replace("{who}", "Saturne"),
    "Mean_North_Lunar_Node": _CHANGE.replace("{who}", "Le Nœud Nord"),
    "Chiron": _CHANGE.replace("{who}", "Chiron"),
    "Mean_Lilith": _CHANGE.replace("{who}", "Lilith"),
}

# ---------- Калькулятори знаків ----------
CALCS = {
    "Sun": {
        "slug": "fr/calcul-signe-solaire",
        "title": "Quel est mon signe astrologique ? Calcul exact du signe solaire",
        "h1": "Signe astrologique selon la date de naissance",
        "description": ("Trouvez votre signe astrologique avec votre date de naissance. Calcul à l’heure exacte du "
                        "changement de signe, de {first} à {last}, même entre deux signes."),
        "nav": "Signe astrologique",
        "planet": "Soleil",
        "planet_short": "Soleil",
        "lead": ("Votre signe astrologique est celui où se trouvait le Soleil au moment de votre naissance. Les "
                 "limites bougent un peu d’une année à l’autre : le Soleil ne passe pas au signe suivant à minuit, à "
                 "date fixe, mais à une heure précise qui change chaque année. Si votre anniversaire tombe entre le "
                 "18 et le 24 du mois, votre signe dépend donc de l’année et, parfois, de l’heure de naissance. Ce "
                 "calculateur utilise le moment exact de votre année."),
        "list_title": "Le Soleil dans chaque signe : ce que dit votre signe",
        "dates_title": "Dates des signes astrologiques en {year}",
        "dates_note": "Les heures sont en UTC. D’autres années, le changement de signe peut tomber un jour plus tôt ou plus tard.",
        "dates_head": ("Signe", "Entrée du Soleil", "Sortie du Soleil"),
        "faq": [
            ("Pourquoi les dates des signes diffèrent-elles d’une source à l’autre ?",
             "Parce que le Soleil entre dans chaque signe à un moment un peu différent chaque année : l’écart peut "
             "atteindre une journée. Les horoscopes publient des dates moyennes. Ce calculateur prend le moment exact "
             "de votre année, dans votre fuseau horaire."),
            ("Mon anniversaire tombe entre deux signes. Lequel est le mien ?",
             "Vous n’avez qu’un seul signe : celui où se trouvait le Soleil à votre naissance. Indiquez votre date "
             "et, si le Soleil a changé de signe ce jour-là, votre heure de naissance : le calculateur vous donnera "
             "une réponse précise."),
            ("Mon signe solaire dit-il tout de moi ?",
             "Le signe solaire décrit votre vitalité et ce qui vous donne de l’énergie. Un thème natal contient aussi "
             "neuf autres planètes, un ascendant et douze maisons. Le thème complet montre comment tout cela se "
             "combine chez vous."),
        ],
    },
    "Moon": {
        "slug": "fr/calcul-signe-lunaire",
        "title": "Calcul du signe lunaire selon la date de naissance",
        "h1": "Signe lunaire selon la date de naissance",
        "description": ("Calcul du signe lunaire : dans quel signe était la Lune à votre naissance, à l’heure exacte "
                        "où elle a changé de signe. Dates de {first} à {last}."),
        "nav": "Signe lunaire",
        "planet": "Lune",
        "planet_short": "Lune",
        "lead": ("Dans votre thème, la Lune décrit votre vie émotionnelle : ce qui vous apaise, ce qu’il vous faut "
                 "pour vous sentir à l’abri, votre façon de réagir quand quelque chose vous touche. Elle change de "
                 "signe plus vite que toutes les planètes, tous les {min}–{max} jours : votre signe lunaire dépend "
                 "donc souvent de l’heure de naissance, et pas seulement de la date. Si la Lune a changé de signe ce "
                 "jour-là, le calculateur montre les deux possibilités et l’heure exacte du passage."),
        "list_title": "La Lune dans chaque signe : ce que cela signifie",
        "faq": [
            ("Quelle différence entre signe lunaire et signe astrologique ?",
             "Votre signe astrologique est votre signe solaire : votre vitalité et la direction que prend votre "
             "énergie. Votre signe lunaire décrit vos sentiments et vos habitudes : votre manière de vous reposer, de "
             "vous rassurer, de vivre l’inquiétude. C’est souvent la Lune qui explique pourquoi la description de "
             "« votre » signe ne vous ressemble pas tout à fait."),
            ("Je ne connais pas mon heure de naissance. Puis-je trouver mon signe lunaire ?",
             "Presque toujours, oui : la Lune ne change pas de signe tous les jours. Si elle en a changé justement le "
             "jour de votre naissance, le calculateur montre les deux possibilités et l’heure du passage. La famille "
             "se souvient parfois si c’était « le matin » ou « la nuit », et cela peut suffire."),
            ("Pourquoi demander le fuseau horaire du lieu de naissance ?",
             "La Lune change de signe au même instant pour le monde entier, alors que les horloges indiquent une "
             "heure différente selon les lieux. Le calculateur ramène votre heure de naissance à cet instant, en "
             "tenant compte de l’heure d’été en vigueur cette année-là."),
        ],
    },
    "Mercury": {
        "slug": "fr/calcul-mercure",
        "title": "Calcul de Mercure : dans quel signe est votre Mercure ?",
        "h1": "Mercure selon la date de naissance",
        "description": ("Trouvez le signe de Mercure à votre naissance : votre façon de penser, de parler et "
                        "d’apprendre. Dates de {first} à {last}."),
        "nav": "Mercure",
        "planet": "Mercure",
        "planet_short": "Mercure",
        "lead": ("Mercure montre votre façon de penser, d’apprendre et de communiquer : vite ou en profondeur, avec "
                 "des mots ou avec des images. Il ne s’éloigne jamais beaucoup du Soleil ; il se trouve donc dans "
                 "votre signe solaire ou dans un signe voisin. Mercure reste dans un signe entre {min} et {max}, plus "
                 "longtemps quand il devient rétrograde."),
        "list_title": "Mercure dans chaque signe : ce que cela signifie",
        "faq": [
            ("Que signifie Mercure rétrograde dans un thème natal ?",
             "À votre naissance, Mercure semblait reculer, vu de la Terre. Dans un thème natal, ce n’est pas un "
             "défaut : avec cette position, on réfléchit souvent plus en profondeur, on revient sur ce qui a été dit "
             "et on trouve de meilleurs mots après une pause."),
            ("Pourquoi Mercure est-il presque toujours dans mon signe solaire ou juste à côté ?",
             "Mercure tourne tout près du Soleil et, depuis la Terre, on ne le voit jamais à plus de 28° de lui. Il "
             "ne peut donc se trouver que dans votre signe solaire ou dans l’un des deux signes voisins."),
        ],
    },
    "Venus": {
        "slug": "fr/calcul-venus",
        "title": "Calcul de Vénus : quel est votre signe de Vénus ?",
        "h1": "Vénus selon la date de naissance",
        "description": ("Calcul du signe de Vénus à votre naissance : ce qu’il dit de l’amour, de vos goûts et de ce "
                        "qui a de la valeur pour vous. Dates de {first} à {last}."),
        "nav": "Vénus",
        "planet": "Vénus",
        "planet_short": "Vénus",
        "lead": ("Vénus montre votre façon d’aimer et ce qui vous fait plaisir : qui vous attire, comment vous "
                 "montrez votre affection, pour quoi vous dépensez volontiers. Elle reste dans un signe entre {min} "
                 "et {max}, plus longtemps quand elle devient rétrograde."),
        "list_title": "Vénus dans chaque signe : ce que cela signifie",
        "faq": [
            ("Que dit Vénus des relations ?",
             "Vénus décrit votre façon d’aimer et ce qu’il vous faut pour sentir qu’on vous aime. Deux personnes dont "
             "les Vénus sont dans des éléments différents peuvent s’aimer profondément et le montrer autrement : "
             "l’une a besoin de mots, l’autre d’une caresse ou d’un geste attentionné."),
            ("Pourquoi ma Vénus est-elle souvent dans un autre signe que mon Soleil ?",
             "Comme Mercure, Vénus reste près du Soleil : vue de la Terre, elle ne s’en éloigne jamais de plus de "
             "48°. Elle peut donc se trouver dans votre signe solaire ou dans l’un des deux signes de chaque côté."),
        ],
    },
    "Mars": {
        "slug": "fr/calcul-mars",
        "title": "Calcul de Mars : quel est votre signe de Mars ?",
        "h1": "Mars selon la date de naissance",
        "description": ("Calcul du signe de Mars à votre naissance : votre façon d’agir, de vous disputer et d’aller "
                        "vers ce que vous voulez. Dates de {first} à {last}."),
        "nav": "Mars",
        "planet": "Mars",
        "planet_short": "Mars",
        "lead": ("Mars montre votre façon d’agir : ce qui vous enflamme, comment vous allez vers ce que vous voulez, "
                 "comment vous vous disputez et retrouvez des forces. Il reste dans un signe entre {min} et {max}, "
                 "plus longtemps quand il devient rétrograde."),
        "list_title": "Mars dans chaque signe : ce que cela signifie",
        "faq": [
            ("Quelle différence entre Mars et mon signe astrologique ?",
             "Votre signe astrologique (le Soleil), c’est ce qui vous nourrit. Mars, c’est votre manière d’agir pour "
             "l’obtenir : avec audace ou avec patience, par la parole ou par les actes. Voilà pourquoi deux personnes "
             "du même signe peuvent se disputer de façon complètement différente."),
        ],
    },
    "Jupiter": {
        "slug": "fr/calcul-jupiter",
        "title": "Calcul de Jupiter : quel est votre signe de Jupiter ?",
        "h1": "Jupiter selon la date de naissance",
        "description": ("Calcul du signe de Jupiter à votre naissance : là où vous grandissez, où la chance vous "
                        "trouve et où votre monde s’élargit. Dates de {first} à {last}."),
        "nav": "Jupiter",
        "planet": "Jupiter",
        "planet_short": "Jupiter",
        "lead": ("Jupiter montre comment vous grandissez : ce qui élargit vos possibilités, renforce la confiance et "
                 "ouvre de nouvelles portes. Il reste dans un signe entre {min} et {max} et met environ {cycle} à "
                 "parcourir tout le zodiaque. Les personnes nées à peu près la même année partagent donc le même "
                 "signe de Jupiter ; ce qui le rend personnel, c’est la maison où il se trouve et ses liens avec les "
                 "autres planètes dans votre thème complet."),
        "list_title": "Jupiter dans chaque signe : ce que cela signifie",
        "faq": [
            ("Pourquoi mes amis du même âge ont-ils le même Jupiter ?",
             "Jupiter reste longtemps dans un signe : toutes les personnes nées à cette période partagent le même. La "
             "différence vient de la maison qu’il occupe et des aspects qu’il forme avec les autres planètes. Cela ne "
             "se voit que dans un thème complet, avec l’heure et le lieu de naissance."),
            ("Qu’est-ce que le retour de Jupiter ?",
             "Jupiter revient dans le même signe tous les {cycle} environ. L’astrologie associe ces années à de "
             "nouvelles occasions et à un regard plus large sur la vie. Les transits de votre propre thème montrent "
             "quand cela se produit exactement pour vous."),
        ],
    },
    "Saturn": {
        "slug": "fr/calcul-saturne",
        "title": "Calcul de Saturne : quel est votre signe de Saturne ?",
        "h1": "Saturne selon la date de naissance",
        "description": ("Calcul du signe de Saturne à votre naissance : votre chemin vers la maturité et ce qui "
                        "devient solide avec les années. Dates de {first} à {last}."),
        "nav": "Saturne",
        "planet": "Saturne",
        "planet_short": "Saturne",
        "lead": ("Saturne montre votre chemin vers la maturité : là où il vous faut de la patience et de la "
                 "responsabilité, et ce qui devient peu à peu un appui solide. Il reste dans un signe entre {min} et "
                 "{max} et met environ {cycle} à parcourir tout le zodiaque. Les personnes nées à peu d’années "
                 "d’intervalle partagent donc le même signe de Saturne ; ce qui le rend personnel, c’est la maison où "
                 "il se trouve et ses liens avec les autres planètes dans votre thème complet."),
        "list_title": "Saturne dans chaque signe : ce que cela signifie",
        "faq": [
            ("Qu’est-ce que le retour de Saturne ?",
             "Tous les {cycle} environ, Saturne revient là où il était à votre naissance. Le premier retour arrive "
             "vers {age} ans. L’astrologie y voit un moment pour repenser ses objectifs et prendre davantage de "
             "responsabilités. Les transits de votre propre thème donnent les dates exactes."),
            ("Saturne est-il une « mauvaise » planète ?",
             "Non. Saturne montre où il vous faut apprendre plus lentement et travailler plus que d’autres. C’est là "
             "aussi qu’avec les années se construisent une compétence et une assurance que ni la chance ni les succès "
             "rapides ne peuvent donner."),
        ],
    },
    "Mean_North_Lunar_Node": {
        "slug": "fr/calcul-noeud-nord",
        "title": "Calcul du Nœud Nord : vos signes du Nœud Nord et du Nœud Sud",
        "h1": "Nœud Nord et Nœud Sud selon la date de naissance",
        "description": ("Calcul des nœuds lunaires : le signe de votre Nœud Nord et celui du Nœud Sud, en face. Votre "
                        "direction de croissance. Dates de {first} à {last}."),
        "nav": "Nœuds lunaires",
        "planet": "Nœud Nord",
        "planet_short": "nœud",
        "lead": ("Les nœuds lunaires ne sont pas des planètes : ce sont les deux points où l’orbite de la Lune croise "
                 "le chemin du Soleil dans le ciel. Le Nœud Nord indique dans quelle direction vous grandissez : des "
                 "qualités à développer, même si elles vous semblent peu familières. Le Nœud Sud se trouve juste en "
                 "face, dans le signe opposé. Il décrit ce qui vous vient tout seul : un bon appui, et aussi un "
                 "endroit où il est facile de s’attarder. Les nœuds reculent dans le zodiaque et changent de signe "
                 "tous les {max} environ."),
        "list_title": "Le Nœud Nord dans chaque signe : votre direction de croissance",
        "south": "Nœud Sud {loc}.",
        "faq": [
            ("Que signifie le Nœud Sud ?",
             "Le Nœud Sud est toujours dans le signe opposé au Nœud Nord. Il décrit des aptitudes qui vous viennent "
             "facilement parce que vous les connaissez déjà. Vous pouvez vous appuyer dessus ; si vous en restez là, "
             "la croissance ralentit. C’est pourquoi on lit toujours le Nœud Sud avec le Nœud Nord."),
            ("Nœud moyen ou nœud vrai ?",
             "Le nœud vrai oscille légèrement d’avant en arrière, tandis que le nœud moyen avance régulièrement. Ce "
             "calculateur utilise le nœud moyen. Les deux ne tombent dans des signes différents que si le nœud est "
             "tout près d’une limite entre deux signes."),
        ],
    },
    "Chiron": {
        "slug": "fr/calcul-chiron",
        "title": "Calcul de Chiron : quel est votre signe de Chiron ?",
        "h1": "Chiron selon la date de naissance",
        "description": ("Calcul du signe de Chiron à votre naissance : votre point le plus sensible et la force qui "
                        "peut en naître avec le temps. Dates de {first} à {last}."),
        "nav": "Chiron",
        "planet": "Chiron",
        "planet_short": "Chiron",
        "lead": ("Chiron est un petit corps céleste qui tourne entre Saturne et Uranus. En astrologie, il marque un "
                 "point sensible : une blessure qui, avec le temps, peut devenir une source de sagesse et de "
                 "compassion. Chiron reste dans un signe entre {min} et {max} et met environ {cycle} à parcourir tout "
                 "le zodiaque. Toute une génération partage donc le même signe de Chiron ; ce qui le rend personnel, "
                 "c’est la maison où il se trouve et ses liens avec les autres planètes dans votre thème complet."),
        "list_title": "Chiron dans chaque signe : la question la plus sensible",
        "faq": [
            ("Pourquoi Chiron reste-t-il si longtemps dans un signe ?",
             "L’orbite de Chiron est très allongée : une partie passe près de Saturne, une autre au-delà d’Uranus. Il "
             "traverse donc certains signes rapidement et s’attarde des années dans d’autres : entre {first} et "
             "{last}, de {min} à {max}."),
            ("Chiron est-il une condamnation ?",
             "Non. Chiron montre où se trouve une vulnérabilité particulière, et c’est là aussi que grandissent, avec "
             "le temps, la compréhension et la capacité de soutenir les autres. Un point sensible n’a pas besoin "
             "d’être « réparé » une fois pour toutes : il demande de la douceur."),
        ],
    },
    "Mean_Lilith": {
        "slug": "fr/calcul-lilith",
        "title": "Calcul de la Lune noire (Lilith) : quel est votre signe ?",
        "h1": "Lilith, la Lune noire, selon la date de naissance",
        "description": ("Calcul de la Lune noire (Lilith) à votre naissance : les désirs et les facettes de vous que "
                        "vous gardez souvent cachés. Dates de {first} à {last}."),
        "nav": "Lilith (Lune noire)",
        "planet": "Lilith",
        "planet_short": "Lilith",
        "lead": ("Lilith, ou la Lune noire, n’est pas une planète mais un point : l’endroit de l’orbite lunaire le "
                 "plus éloigné de la Terre. En astrologie, elle montre les désirs et les facettes de vous que vous "
                 "avez peut-être appris à cacher ou à trouver « déplacés ». Ce calculateur utilise la Lilith moyenne, "
                 "qui passe environ {max} dans chaque signe et parcourt tout le zodiaque en {cycle}."),
        "list_title": "Lilith dans chaque signe : ce que l’on a tendance à cacher",
        "faq": [
            ("Lilith moyenne ou Lilith vraie ?",
             "La Lilith moyenne avance régulièrement, tandis que la vraie (osculatrice) oscille d’avant en arrière. "
             "L’écart peut être grand : parfois un signe entier. Ce calculateur utilise la Lilith moyenne. Si un "
             "autre site vous donne un signe différent, il utilise très probablement la Lilith vraie."),
            ("Lilith est-elle quelque chose de mauvais ?",
             "Non. Lilith décrit une part de vous que vous avez peut-être appris, un jour, à retenir. Quand vous "
             "l’acceptez et lui donnez une place tranquille, elle devient une force et non plus un motif de honte."),
        ],
    },
}
SIGN_TEXT_KEY = {"Sun": "SUN_IN", "Moon": "MOON_IN", "Mercury": "MERCURY_IN", "Venus": "VENUS_IN",
                 "Mars": "MARS_IN", "Jupiter": "JUPITER_IN", "Saturn": "SATURN_IN",
                 "Mean_North_Lunar_Node": "NODE_IN", "Chiron": "CHIRON_IN", "Mean_Lilith": "LILITH_IN"}
SIGN_ITEM = "{planet} {loc}"

# ---------- Асцендент, MC, десцендент ----------
_HOW = ("Le calculateur convertit votre heure de naissance en temps universel grâce au fuseau horaire de votre ville, "
        "en tenant compte de l’heure d’été et des changements de fuseau en vigueur cette année-là. ")
ASC = {
    "slug": "fr/calcul-ascendant",
    "key": "Asc",
    "point": "Ascendant",
    "title": "Calcul de l’ascendant : trouvez votre signe ascendant",
    "h1": "Calcul de l’ascendant",
    "description": ("Calculez votre ascendant avec la date, l’heure et la ville de naissance, heure d’été comprise. "
                    "Sa signification dans chacun des 12 signes."),
    "nav": "Ascendant",
    "lead": ("Votre ascendant est le signe qui se levait à l’horizon est au moment de votre naissance. Il décrit "
             "votre manière d’aborder une situation nouvelle et la première impression que vous donnez. L’ascendant "
             "change de signe toutes les deux heures en moyenne, plus vite ou plus lentement selon le signe et la "
             "latitude. Il demande donc une heure et une ville de naissance exactes : la date seule ne suffit pas."),
    "how_title": "Comment votre ascendant est calculé",
    "how": (_HOW + "Ensuite, avec le temps sidéral local et la latitude de votre ville, il trouve le point de "
            "l’écliptique situé à l’horizon est. Un thème natal complet montre ce que votre ascendant signifie avec "
            "les planètes et les maisons."),
    "list_title": "L’ascendant dans chaque signe : ce que cela signifie",
    "item": "Ascendant {loc}",
    "card": "Votre ascendant selon l’heure et la ville de naissance.",
    "more": "En savoir plus sur l’ascendant",
    "faq": [
        ("Quelle différence entre l’ascendant et le signe astrologique ?",
         "Votre signe astrologique indique où se trouvait le Soleil : il est le même pour toutes les personnes nées "
         "ce jour-là. L’ascendant dépend de l’heure et du lieu : deux personnes nées le même jour à quelques heures "
         "d’écart ont des ascendants différents."),
        ("Et si je ne connais mon heure de naissance qu’à peu près ?",
         "Avec une erreur de quelques minutes, l’ascendant reste presque toujours le même, et le calculateur vous "
         "prévient quand la limite d’un signe est toute proche. Sans aucune heure, on ne peut calculer ni "
         "l’ascendant ni les maisons ; les signes du Soleil, de la Lune et des planètes, si."),
        ("Ma ville n’est pas dans la liste. Que choisir ?",
         "Choisissez la grande ville la plus proche. Quelques dizaines de kilomètres ne déplacent l’ascendant que "
         "d’une fraction de degré : le signe reste presque toujours le même."),
    ],
}
MC = {
    "slug": "fr/calcul-milieu-du-ciel",
    "key": "MC",
    "point": "Milieu du Ciel",
    "title": "Calcul du Milieu du Ciel (MC) et du Fond du Ciel (IC)",
    "h1": "Calcul du Milieu du Ciel (MC) et du Fond du Ciel (IC)",
    "description": ("Calculez votre Milieu du Ciel (MC) et votre Fond du Ciel (IC) avec la date, l’heure et la ville "
                    "de naissance. Leur sens dans les 12 signes."),
    "nav": "Milieu du Ciel (MC)",
    "lead": ("Le Milieu du Ciel, ou MC (Medium Coeli), est le point le plus haut de l’écliptique au-dessus de votre "
             "lieu de naissance, à cet instant précis. Dans votre thème, il est tout en haut et ouvre "
             "la maison 10 : il décrit ce à quoi vous aspirez dans votre travail, la façon dont le monde vous voit et "
             "ce que vous ressentez comme une vocation. Comme l’ascendant, le MC change de signe toutes les deux "
             "heures environ : il demande donc une heure et une ville de naissance exactes."),
    "how_title": "Comment votre Milieu du Ciel est calculé",
    "how": (_HOW + "Ensuite, avec le temps sidéral local, il trouve le point de l’écliptique situé sur le méridien de "
            "votre ville. Un thème natal complet montre quelles planètes sont liées à votre MC et où se trouve son "
            "maître."),
    "list_title": "Le Milieu du Ciel dans chaque signe : ce que cela signifie",
    "item": "Milieu du Ciel {loc}",
    "card": "Le sommet de votre thème : vocation et place dans le monde.",
    "more": "En savoir plus sur le Milieu du Ciel (MC)",
    "ic": {
        "title": "Le Fond du Ciel (IC) : le point opposé",
        "lead": ("Le Fond du Ciel, ou IC (Imum Coeli), est le point qui se trouvait au plus bas, sous l’horizon, au "
                 "moment de votre naissance : juste en face du MC. Il ouvre la maison 4 et décrit vos racines : le "
                 "foyer, la famille et ce sur quoi vous vous appuyez intérieurement. L’IC est donc toujours dans le "
                 "signe opposé à votre MC, au même degré."),
        "result": "Fond du Ciel (IC) {loc}",
        "list_title": "Le Fond du Ciel dans chaque signe : ce que cela signifie",
        "more": "Le Fond du Ciel dans chaque signe",
    },
    "faq": [
        ("Quelle différence entre le Milieu du Ciel et l’ascendant ?",
         "L’ascendant est le point de l’horizon est : il parle de votre manière de commencer et de la première "
         "impression que vous donnez. Le MC est le point le plus haut du thème : il parle de vos objectifs, de votre "
         "travail et de votre image publique. Les deux dépendent de l’heure et du lieu de naissance."),
        ("Le MC est-il toujours dans la maison 10 ?",
         "Dans la plupart des systèmes de maisons (Placidus, Koch, Regiomontanus, Campanus), le MC est le début de la "
         "maison 10. Avec les maisons égales ou les signes entiers, la maison 10 se compte autrement et le MC peut "
         "tomber dans une maison voisine ; le point lui-même ne change pas."),
        ("Ma ville n’est pas dans la liste. Que choisir ?",
         "Choisissez la grande ville la plus proche. Le MC dépend surtout de la longitude : quelques dizaines de "
         "kilomètres ne le déplacent que d’une fraction de degré."),
    ],
}
DSC = {
    "slug": "fr/calcul-descendant",
    "key": "Dsc",
    "point": "Descendant",
    "title": "Calcul du descendant : trouvez votre signe descendant",
    "h1": "Calcul du descendant",
    "description": ("Calculez votre descendant avec la date, l’heure et la ville de naissance. Ce que montre ce "
                    "point, en face de l’ascendant, dans chacun des 12 signes."),
    "nav": "Descendant",
    "lead": ("Le descendant est le signe qui se couchait à l’horizon ouest au moment de votre naissance. Il se trouve "
             "toujours juste en face de l’ascendant et ouvre la maison 7. Il décrit les personnes qui vous attirent "
             "dans les relations proches et les associations, et ce que vous apprenez à leur contact. Il change de "
             "signe en même temps que l’ascendant : il demande donc, lui aussi, une heure et une ville de naissance "
             "exactes."),
    "how_title": "Comment votre descendant est calculé",
    "how": (_HOW + "Ensuite, il trouve votre ascendant et prend le point de l’écliptique situé juste en face, à 180°. "
            "Un thème natal complet montre quelles planètes sont dans votre maison 7 et où se trouve son maître."),
    "list_title": "Le descendant dans chaque signe : ce que cela signifie",
    "item": "Descendant {loc}",
    "card": "Le point opposé à l’ascendant : qui vous aimez avoir près de vous.",
    "more": "En savoir plus sur le descendant",
    "faq": [
        ("Quel est le lien entre l’ascendant et le descendant ?",
         "Ce sont les deux extrémités de la ligne d’horizon : l’ascendant à l’est, le descendant à l’ouest, juste en "
         "face. Votre descendant est donc toujours dans le signe opposé à votre ascendant : Bélier face à Balance, "
         "Taureau face à Scorpion, et ainsi de suite."),
        ("Le descendant dit-il avec qui je vais vivre ?",
         "Non, il n’annonce pas une personne précise. Il décrit les qualités qui vous attirent chez les autres et que "
         "vous découvrez souvent en vous grâce à une relation amoureuse, à des amitiés proches ou à un travail en "
         "commun."),
        ("Ma ville n’est pas dans la liste. Que choisir ?",
         "Choisissez la grande ville la plus proche. Quelques dizaines de kilomètres ne déplacent le descendant que "
         "d’une fraction de degré : le signe reste presque toujours le même."),
    ],
}
ANGLES = [ASC, MC, DSC]

ANGLE_FORM_TIME = "Heure de naissance"
ANGLE_FORM_TIME_HINT = "la plus exacte possible"
ANGLE_FORM_CITY = "Ville de naissance"
ANGLE_FORM_CITY_HINT = "commencez à taper le nom"
ANGLE_JS = {
    "result": "{point} {loc}",
    "where": "{deg} · {place} · {time}, heure locale ({utc})",
    "change": ("Votre {point} a changé de signe à {time} : {from_loc} avant cette minute, {to_loc} ensuite. L’heure "
               "indiquée est {birth}, c’est donc {nom}."),
    "close": ("La limite du signe est à seulement {minutes} min de votre heure de naissance. Si l’heure notée est "
              "approximative, le signe voisin, {other}, est possible aussi."),
    "others": "Les autres angles de votre thème :",
    "need_time": "Indiquez votre heure de naissance : sans elle, cet angle ne peut pas être calculé.",
    "need_city": "Choisissez une ville parmi les suggestions.",
    "no_city": ("Cette ville n’est pas dans notre liste. Essayez une autre orthographe ou choisissez la grande ville "
                "la plus proche."),
    "bad_date": "Indiquez votre date de naissance.",
    "range": "Le calculateur fonctionne pour les dates de {first} à {last}.",
    "more": "En savoir plus sur ce signe",
    "more_point": "Lire la suite",
    "lat": ["N", "S"],
    "lng": ["E", "O"],
}
ANGLE_PRIVACY = ("Tout se calcule dans votre navigateur : la date, l’heure et la ville de naissance ne quittent pas "
                 "votre appareil.")

# ---------- Місяць сьогодні (браузер показує час пристрою відвідувача) ----------
TODAY = {
    "slug": "fr/lune-aujourdhui",
    "title": "Lune aujourd’hui : phase, signe et prochaine pleine lune",
    "h1": "La Lune aujourd’hui",
    "description": ("La phase de la Lune aujourd’hui, son signe et jusqu’à quand, la prochaine nouvelle lune et la "
                    "prochaine pleine lune, dans votre fuseau horaire."),
    "nav": "La Lune aujourd’hui",
    "lead": ("La phase et le signe de la Lune en ce moment. La Lune change de signe tous les deux ou trois jours et "
             "met environ 29,5 jours pour aller d’une nouvelle lune à la suivante."),
    "now": "Maintenant",
    "phase": "Phase",
    "sign": "Signe de la Lune",
    "until": "jusqu’au {date}, {time}",
    "next_title": "Prochaines phases",
    "orbit_aria": "Schéma : la Lune sur son orbite autour de la Terre aux dates des prochaines phases",
    "orbit_earth": "Terre",
    "orbit_sun": "lumière du Soleil",
    "orbit_now": "maintenant",
    "orbit_today": "Aujourd’hui",
    "orbit_note": ("Vue depuis le dessus du pôle Nord : la Lune tourne autour de la Terre dans le sens inverse des "
                   "aiguilles d’une montre. Les petits disques, sur l’orbite et sur la ligne du temps, montrent la "
                   "Lune telle qu’on la voit de la Terre à chaque phase. La position « maintenant » est approximative, "
                   "entre les deux phases les plus proches."),
    "mood_label": "L’ambiance du jour",
    "zone_note": "Les heures sont affichées dans le fuseau horaire de votre appareil.",
    "noscript": "Pour voir la Lune d’aujourd’hui, activez JavaScript ou ouvrez le calendrier lunaire.",
    "faq": [
        ("Pourquoi les calendriers ne donnent-ils pas tous le même jour pour la pleine lune ?",
         "La pleine lune est un instant unique pour toute la Terre, alors que les horloges indiquent une heure "
         "différente selon les pays. Si elle a lieu à une heure du matin à Paris, c’est encore la veille au soir à "
         "Montréal. Cette page affiche l’heure de votre propre fuseau horaire."),
        ("Que veut dire « la Lune est dans un signe » ?",
         "La Lune traverse un signe du zodiaque en deux ou trois jours. En astrologie, son signe donne l’ambiance de "
         "ces journées : ce qui attire, ce qui vient plus facilement. C’est un fond commun à tout le monde ; la façon "
         "dont la Lune touche votre propre thème se voit dans les transits personnels."),
    ],
}
SYZYGY = {
    "slug": "fr/pleine-lune-nouvelle-lune",
    "title": "Prochaine pleine lune et nouvelle lune : dates, signes et sens",
    "h1": "Pleine lune et nouvelle lune",
    "description": ("Dates de la prochaine nouvelle lune et de la prochaine pleine lune, leur signe, ce qu’il est bon "
                    "de commencer et ce qui vient au jour. Avec les éclipses."),
    "nav": "Pleine et nouvelle lune",
    "lead": ("À la nouvelle lune, le Soleil et la Lune se rejoignent dans le même signe : en astrologie, un nouveau "
             "cycle lunaire s’ouvre, et c’est un bon moment pour commencer. À la pleine lune, la Lune fait face au "
             "Soleil : on voit ce qu’a donné ce qui a été commencé, et ce qui s’accumulait remonte à la surface. "
             "D’une nouvelle lune à la suivante, il s’écoule environ 29,5 jours."),
    "next_new": "Prochaine nouvelle lune",
    "next_full": "Prochaine pleine lune",
    "today_new": "C’est la nouvelle lune aujourd’hui",
    "today_full": "C’est la pleine lune aujourd’hui",
    "new_item": "Nouvelle lune {loc}",
    "full_item": "Pleine lune {loc}",
    "line": "{date}, {time} · {deg}° {gen}",
    "eclipse": "C’est aussi une {name}.",
    "eclipse_link": "Toutes les éclipses de l’année",
    "step": "À essayer :",
    "list_title": "Prochaines nouvelles lunes et pleines lunes",
    "list_new": "Nouvelle lune",
    "list_full": "Pleine lune",
    "zone_note": ("Les heures sont affichées dans le fuseau horaire de votre appareil. Les dates, les degrés et les "
                  "éclipses sont calculés à l’avance avec une bibliothèque astronomique."),
    "noscript": "Pour voir la prochaine nouvelle lune et la prochaine pleine lune, activez JavaScript ou ouvrez le calendrier lunaire.",
    "new_title": "La nouvelle lune dans chaque signe : ce qu’il est bon de commencer",
    "full_title": "La pleine lune dans chaque signe : ce qui remonte à la surface",
    "faq": [
        ("Quelle différence entre la nouvelle lune et la pleine lune ?",
         "À la nouvelle lune, le Soleil et la Lune sont dans le même signe et la Lune est presque invisible. À la "
         "pleine lune, elle fait face au Soleil et on la voit entièrement éclairée. En astrologie, la nouvelle lune "
         "est associée aux débuts, et la pleine lune aux résultats et aux sentiments qu’il devient difficile "
         "d’ignorer."),
        ("Pourquoi la pleine lune est-elle dans un signe et le Soleil dans un autre ?",
         "La pleine lune a lieu quand la Lune est juste en face du Soleil ; leurs signes sont donc toujours opposés : "
         "Lune en Cancer, Soleil en Capricorne. C’est pourquoi les textes sur la pleine lune parlent d’équilibre "
         "entre ces deux signes."),
        ("Quel effet une nouvelle lune ou une pleine lune a-t-elle sur mon thème ?",
         "Cette page décrit l’ambiance générale, la même pour tout le monde. Le domaine de votre vie qu’elle touche "
         "dépend de la maison où elle tombe dans votre thème natal."),
    ],
}
PHASE_EVENT = {"new": "Nouvelle lune", "first_quarter": "Premier quartier", "full": "Pleine lune",
               "last_quarter": "Dernier quartier"}
PHASE_EVENT_ICON = {"new": "🌑", "first_quarter": "🌓", "full": "🌕", "last_quarter": "🌗"}

# ---------- Місячний календар (UTC) ----------
MOONCAL = {
    "slug": "fr/calendrier-lunaire-{year}",
    "title": "Calendrier lunaire {year} : phases et signes de la Lune",
    "h1": "Calendrier lunaire {year}",
    "description": ("Calendrier lunaire {year} : dates et heures de chaque nouvelle lune, pleine lune et quartier, et "
                    "signe de la Lune jour par jour. Heures en UTC."),
    "nav": "Calendrier lunaire {year}",
    "lead": ("Les phases et les signes de la Lune pour chaque jour de {year}. Toutes les heures sont en UTC (heure du "
             "méridien de Greenwich). Quand la Lune change de signe en cours de journée, l’heure du passage est "
             "indiquée."),
    "lead_dec": "Le calendrier commence par décembre {prev}, déjà en cours.",
    "summary_title": "Nouvelles lunes et pleines lunes en {year}",
    "summary_title_dec": "Nouvelles lunes et pleines lunes : décembre {prev} et {year}",
    "legend": ("Le disque montre la Lune telle qu’on la voit ce jour-là à midi. Les jours de nouvelle lune, de pleine "
               "lune ou de quartier sont mis en valeur, avec l’heure exacte. À côté figure le signe de la Lune ; "
               "« dès 14:20 » indique l’heure à laquelle la Lune passe dans le signe suivant."),
    "from_time": "dès {time} ",
    "growing": "croissante",
    "waning": "décroissante",
    "faq": [
        ("Combien y a-t-il de pleines lunes en {year} ?",
         "En {year}, il y a {full_count} pleines lunes et {new_count} nouvelles lunes (comptées en UTC)."),
        ("Comment lire « dès 14:20 ♌ Lion » ?",
         "Jusqu’à cette heure, la Lune est encore dans le signe précédent ; ensuite, elle est dans le nouveau. "
         "L’ambiance du jour change peu à peu : la limite est un repère, pas un interrupteur."),
    ],
}
WEEKDAYS = ["lun.", "mar.", "mer.", "jeu.", "ven.", "sam.", "dim."]
MONTHS_NOM = ["Janvier", "Février", "Mars", "Avril", "Mai", "Juin", "Juillet", "Août", "Septembre", "Octobre",
              "Novembre", "Décembre"]
MONTHS_LOW = [m.lower() for m in MONTHS_NOM]
MONTHS_SR = list(MONTHS_LOW)     # прихований підпис дня в календарі: «1 décembre, lun.»

# ---------- Ретроградність (UTC) ----------
RETRO_MERCURY = {
    "slug": "fr/mercure-retrograde-{year}",
    "title": "Mercure rétrograde {year} : dates exactes et zone d’ombre",
    "h1": "Mercure rétrograde en {year}",
    "description": ("Mercure rétrograde en {year} : dates exactes des stations, zone d’ombre et signes. Ce qui "
                    "réussit ces semaines-là et ce qui demande de l’attention."),
    "nav": "Mercure rétrograde {year}",
    "lead": ("Mercure rétrograde, ce sont les semaines où, vu de la Terre, Mercure semble reculer. En {year}, cela "
             "arrive {count_word}. Selon la tradition, ces semaines apportent plus de retards dans les messages, les "
             "démarches et les voyages ; elles sont bonnes, en revanche, pour finir ce qui traîne et reprendre ce qui "
             "a été mis de côté. Les heures sont en UTC."),
    "faq": [
        ("Combien de fois Mercure est-il rétrograde en {year} ?",
         "{count_cap} : les dates et les signes sont indiqués plus haut. La zone d’ombre, avant et après chaque "
         "période, dure quelques semaines de plus."),
        ("Mercure recule-t-il vraiment ?",
         "Non, c’est un mouvement apparent. La Terre et Mercure tournent autour du Soleil à des vitesses différentes ; "
         "à certains moments, vu de la Terre, Mercure semble reculer devant les étoiles."),
    ],
}
RETRO_JUMP = "Aller à une planète"
RETRO_ALL = {
    "slug": "fr/planetes-retrogrades-{year}",
    "title": "Planètes rétrogrades {year} : calendrier des rétrogradations",
    "h1": "Planètes rétrogrades en {year}",
    "description": ("Calendrier des rétrogradations {year}, de Mercure à Pluton : dates exactes des stations, zones "
                    "d’ombre et conseils pour chaque période."),
    "nav": "Planètes rétrogrades {year}",
    "lead": ("Toutes les périodes rétrogrades qui touchent {year}, de Mercure à Pluton. Les heures des stations sont "
             "en UTC ; les dates de la zone d’ombre sont exactes au jour près."),
    "faq": [
        ("Quelles rétrogradations se remarquent le plus ?",
         "Celles de Mercure, de Vénus et de Mars : plus rares ou plus courtes, elles se vivent comme un événement. "
         "Jupiter, Saturne, Uranus, Neptune et Pluton sont rétrogrades plusieurs mois par an : c’est plutôt un fond."),
        ("Qu’est-ce que la zone d’ombre d’une rétrogradation ?",
         "Ce sont les semaines qui précèdent la rétrogradation et celles qui suivent la reprise de la marche directe, "
         "quand la planète parcourt la même portion du zodiaque. Les sujets de la rétrogradation sont déjà dans l’air, "
         "ou le sont encore."),
    ],
}
RETRO_ROW_PRE = "Début de la zone d’ombre"
RETRO_ROW_SR = "Station rétrograde"
RETRO_ROW_SD = "Station directe"
RETRO_ROW_POST = "Fin de la zone d’ombre"
RETRO_PLANET_TITLE = "{name} rétrograde : {count}"
RETRO_PLANET_TITLE_FEM = "{name} rétrograde : {count}"
RETRO_PERIOD = "{sr} – {sd}"
RETRO_THIS_TIME = "cette fois pendant"
RETRO_EACH_TIME = "chaque fois pendant"
RETRO_OR = " ou "
RETRO_COUNT = {1: "une fois", 2: "deux fois", 3: "trois fois", 4: "quatre fois", 5: "cinq fois"}

# ---------- Затемнення (UTC) ----------
ECLIPSES = {
    "slug": "fr/eclipses-{year}",
    "title": "Éclipses {year} : dates des éclipses de Soleil et de Lune",
    "h1": "Éclipses de {year}",
    "description": ("Toutes les éclipses de Soleil et de Lune de {year} : date et heure du maximum en UTC, type "
                    "d’éclipse, signe et degré."),
    "nav": "Éclipses {year}",
    "lead": ("Les éclipses ont lieu près d’une nouvelle lune (éclipse de Soleil) ou d’une pleine lune (éclipse de "
             "Lune), quand le Soleil, la Lune et la Terre s’alignent presque exactement. En astrologie, elles marquent "
             "des tournants, surtout quand l’une d’elles tombe près d’un point important de votre thème. Les heures du "
             "maximum sont en UTC."),
    "near_note": ("Pour savoir si une éclipse touche votre propre thème, il faut la comparer aux positions de votre "
                  "thème natal : le degré de l’éclipse face à vos planètes et à vos angles."),
    "faq": [
        ("Combien y a-t-il d’éclipses en {year} ?",
         "{total} en tout. Éclipses de Soleil : {solar}. Éclipses de Lune : {lunar}."),
        ("Pourrai-je voir l’éclipse ?",
         "Cette page réunit toutes les éclipses, où qu’elles soient visibles. Une éclipse de Lune se voit partout où "
         "la Lune est au-dessus de l’horizon à ce moment-là. Une éclipse de Soleil ne se voit que dans la zone où "
         "passe l’ombre de la Lune : elle n’est donc pas forcément visible chez vous."),
    ],
}
ECLIPSE_TYPE = {
    ("solar", "total"): "éclipse totale de Soleil", ("solar", "annular"): "éclipse annulaire de Soleil",
    ("solar", "partial"): "éclipse partielle de Soleil",
    ("solar", "annular-total"): "éclipse hybride de Soleil",
    ("lunar", "total"): "éclipse totale de Lune", ("lunar", "partial"): "éclipse partielle de Lune",
    ("lunar", "penumbral"): "éclipse de Lune par la pénombre",
}
ECLIPSE_LINE = "{date}, {time} UTC · {deg}° {sign}"
ECLIPSE_SUN = "Soleil"
ECLIPSE_MOON = "Lune"
ECLIPSE_EARTH = "Terre"
ECLIPSE_FIG = {
    "solar": "Schéma, sans échelle : la Lune est entre le Soleil et la Terre, et son ombre tombe sur la Terre.",
    "lunar": ("Schéma, sans échelle : la Terre est entre le Soleil et la Lune, et la Lune entre dans l’ombre de la "
              "Terre."),
}
ECLIPSE_FIG_KIND = {
    ("solar", "total"): "L’ombre de la Lune atteint la Terre.",
    ("solar", "annular"): ("L’ombre de la Lune n’atteint pas la Terre : un anneau de Soleil reste visible autour de "
                           "la Lune."),
    ("solar", "annular-total"): ("L’ombre de la Lune atteint tout juste la Terre : l’éclipse est totale à certains "
                                 "endroits et annulaire à d’autres."),
    ("solar", "partial"): "L’ombre de la Lune ne touche pas la Terre ; seule la pénombre tombe sur elle.",
    ("lunar", "total"): "La Lune est entièrement dans l’ombre de la Terre.",
    ("lunar", "partial"): "La Lune est en partie dans l’ombre de la Terre.",
    ("lunar", "penumbral"): "La Lune passe seulement dans la pénombre de la Terre.",
}

# ---------- Головна ----------
# Доки застосунку французькою немає (етап 3), головна — про калькулятори й календарі, без обіцянки тлумачення карти.
INDEX = {
    "title": f"Calculs astrologiques gratuits et calendrier lunaire — {SITE_NAME}",
    "h1": "Votre ciel, expliqué simplement",
    "description": ("Calculs gratuits du signe solaire, du signe lunaire, de l’ascendant, de Vénus et de Mars. Phase "
                    "de la Lune, pleine lune, Mercure rétrograde, éclipses."),
    "lead": ("À l’instant de votre naissance, le ciel avait un dessin bien à lui. "
             f"Les calculateurs de {SITE_NAME} vous montrent où se trouvaient alors le Soleil, la Lune et les "
             "planètes, et ce que chaque position dit de vos forces et de la manière de vous appuyer sur elles."),
    "calcs_title": "Calculateurs gratuits",
    "cals_title": "Calendriers",
    "card_more": "Ouvrir",
}
CARD_BLURB = {
    "fr/calcul-signe-solaire": "Votre signe exact, même entre deux signes.",
    "fr/calcul-signe-lunaire": ("Le signe de vos émotions. Montre les deux possibilités si la Lune a changé de signe "
                                "ce jour-là."),
    "fr/calcul-mercure": "Votre façon de penser, de parler et d’apprendre.",
    "fr/calcul-venus": "Votre façon d’aimer et ce qui vous fait plaisir.",
    "fr/calcul-mars": "Votre façon d’agir et d’aller vers ce que vous voulez.",
    "fr/calcul-jupiter": "Là où vous grandissez et où la chance vous trouve.",
    "fr/calcul-saturne": "Votre chemin vers la maturité et un appui solide.",
    "fr/calcul-noeud-nord": "Nœud Nord et Nœud Sud : votre direction de croissance.",
    "fr/calcul-chiron": "Votre point sensible et la force qui en naît.",
    "fr/calcul-lilith": "La Lune noire : ce que l’on a tendance à cacher.",
    "fr/calcul-ascendant": ASC["card"],
    "fr/calcul-milieu-du-ciel": MC["card"],
    "fr/calcul-descendant": DSC["card"],
    "fr/lune-aujourdhui": "La phase et le signe de la Lune en ce moment.",
    "fr/pleine-lune-nouvelle-lune": "Les prochaines dates, leurs signes et leur sens.",
    "fr/calendrier-lunaire": "Phases et signes de la Lune pour chaque jour de l’année.",
    "fr/mercure-retrograde": "Les dates exactes et la zone d’ombre.",
    "fr/planetes-retrogrades": "Toutes les planètes, de Mercure à Pluton.",
    "fr/eclipses": "Les éclipses de Soleil et de Lune de l’année.",
}
NOT_FOUND = {"title": "Page introuvable", "text": "Cette page n’existe pas. Repartez de l’accueil :"}

# ======================================================================================
# Те, що українська версія бере з інших модулів (glyphs, interpret, texts_transits, retro, sky_today, texts_points)
# ======================================================================================
SIGN_NOM = {"Ari": "Bélier", "Tau": "Taureau", "Gem": "Gémeaux", "Can": "Cancer", "Leo": "Lion", "Vir": "Vierge",
            "Lib": "Balance", "Sco": "Scorpion", "Sag": "Sagittaire", "Cap": "Capricorne", "Aqu": "Verseau",
            "Pis": "Poissons"}
SIGN_GEN = {k: {"Gem": "des ", "Pis": "des ", "Vir": "de la ", "Lib": "de la "}.get(k, "du ") + v
            for k, v in SIGN_NOM.items()}                       # «12° du Lion», «12° de la Vierge»
SIGN_LOC = {k: f"en {v}" for k, v in SIGN_NOM.items()}


def day_text(d, base_year=None):
    """« 5 mars » (la même année que le titre de la page) ou « 5 mars 2027 »; le premier du mois: « 1er mars »."""
    text = f"{'1er' if d.day == 1 else d.day} {MONTHS_LOW[d.month - 1]}"
    return text if base_year == d.year else f"{text} {d.year}"


def number(x):
    return str(x).replace(".", ",")


def _num(x):
    return f"{x:g}".replace(".", ",")


def _plural(value, word):
    """En français, le pluriel commence à 2: « 1,5 an », « 2 ans »."""
    return word if value < 2 else word + "s"


def span_words(days):
    """Durée pour « entre {min} et {max} »: « 2 semaines », « 1,5 mois », « 7 mois », « 2,5 ans », « 8 ans »."""
    if days >= 730:
        years = round(days / 365.25 * 2) / 2
        return f"{_num(years)} {_plural(years, 'an')}"
    if days < 56:
        weeks = max(1, round(days / 7))
        return f"{weeks} {_plural(weeks, 'semaine')}"
    return f"{_num(round(days / 30.44 * 2) / 2)} mois"


def years_words(years):
    value = round(years, 1)
    return f"{_num(value)} {_plural(value, 'an')}"


def duration(days):
    """Durée de la rétrogradation: « 3 semaines », « 2,5 mois », « 5 mois » (comme retro.duration)."""
    if days < 45:
        n = max(1, round(days / 7))
        return f"{n} {_plural(n, 'semaine')}"
    return f"{_num(round(days / 30.44 * 2) / 2)} mois"


def periods_text(n):
    return f"{n} {_plural(n, 'période')}"


# Фази Місяця (порядок — як sky_today.PHASES: кожні 45° від молодика)
PHASES = ["Nouvelle lune", "Premier croissant", "Premier quartier", "Gibbeuse croissante", "Pleine lune",
          "Gibbeuse décroissante", "Dernier quartier", "Dernier croissant"]
PHASE_MOOD = [
    "Un temps d’intentions tranquilles : bon pour imaginer du nouveau sans se presser de le montrer.",
    "Ce que vous avez imaginé commence à poindre. Un bon moment pour un premier petit pas.",
    "Un temps de décisions et d’action : les obstacles montrent ce qu’il faut ajuster.",
    "Les choses prennent de la force. Bon pour peaufiner et soigner les détails.",
    "Tout est visible : résultats, sentiments, relations. Un moment pour remarquer ce qui a réussi.",
    "Un temps pour partager : l’expérience, ce que vous avez fait, la gratitude.",
    "Un temps de tri : que garder et que laisser partir.",
    "Un temps de repos et de bilan avant un nouveau cycle.",
]
MOON_MOOD = {
    "Ari": "plus d’élan et d’impatience ; bon pour commencer.",
    "Tau": "envie de calme, de bonne cuisine et de ce qui rassure.",
    "Gem": "les pensées et les conversations s’accélèrent ; toute nouveauté intéresse.",
    "Can": "la maison et les proches attirent ; les sentiments s’affinent.",
    "Leo": "envie de chaleur, de jeu et d’attention.",
    "Vir": "bon pour ranger et s’occuper des détails.",
    "Lib": "l’harmonie, la beauté et les accords comptent davantage.",
    "Sco": "les sentiments vont plus en profondeur ; la vérité et la solitude attirent.",
    "Sag": "envie d’espace, de sens et de voyages.",
    "Cap": "bon pour planifier et travailler sérieusement.",
    "Aqu": "les amitiés, les idées et ce qui sort de l’ordinaire attirent.",
    "Pis": "plus de rêverie et de sensibilité ; bon pour créer et se reposer.",
}

# Ретроградність (як texts_retro, лише те, що показує сайт)
RETRO_NAME = {"Mercury": "Mercure", "Venus": "Vénus", "Mars": "Mars", "Jupiter": "Jupiter", "Saturn": "Saturne",
              "Uranus": "Uranus", "Neptune": "Neptune", "Pluto": "Pluton"}
RETRO_ADJ = {}                      # «rétrograde» однаковий для обох родів
RETRO_FREQ = {
    "Mercury": "Cela arrive trois ou quatre fois par an, cette fois pendant {dur}.",
    "Venus": "Cela arrive environ tous les dix-huit mois, cette fois pendant {dur}.",
    "Mars": ("Cela arrive environ tous les deux ans, cette fois pendant {dur}. C’est donc davantage un événement que "
             "les rétrogradations annuelles de Jupiter et de Saturne."),
    "Jupiter": "Rétrograde chaque année, cette fois pendant {dur} : c’est un fond plus qu’un événement.",
    "Saturn": "Rétrograde chaque année, cette fois pendant {dur} : c’est un fond plus qu’un événement.",
    "Uranus": ("Rétrograde chaque année, cette fois pendant {dur}. C’est un long fond, qu’on remarque rarement au "
               "quotidien."),
    "Neptune": ("Rétrograde chaque année, cette fois pendant {dur}. C’est un fond discret, plus sensible dans "
                "l’humeur que dans les faits."),
    "Pluto": ("Rétrograde chaque année, cette fois pendant {dur}. Les changements de ce fond se remarquent en "
              "plusieurs mois, pas en quelques jours."),
}
RETRO_GOOD = {
    "Mercury": ("relire et corriger ce que vous avez écrit, reprendre une conversation remise à plus tard, renouer "
                "avec d’anciennes connaissances."),
    "Venus": "repenser ce qui compte vraiment dans vos relations et vos dépenses, revenir à d’anciennes passions.",
    "Mars": "finir ce qui est commencé, reprendre des forces et regarder où part vraiment votre énergie.",
    "Jupiter": "terminer les études ou les projets en cours et vérifier que l’objectif est toujours le vôtre.",
    "Saturn": "rattraper les obligations en retard, revoir votre emploi du temps et vos limites.",
    "Uranus": "revenir à une vieille idée de changement et l’affiner tranquillement.",
    "Neptune": "vous reposer, créer et regarder honnêtement ce que vous préfériez ne pas voir.",
    "Pluto": "laisser partir ce qui a fait son temps et apprivoiser d’anciennes peurs.",
}
RETRO_CAREFUL = {
    "Mercury": "signer un document important sans le relire. Prévoyez de la marge pour les trajets et les messages.",
    "Venus": ("les changements de look radicaux et les gros achats de beauté. Les décisions concernant une relation "
              "seront plus claires quand la planète aura repris sa marche directe."),
    "Mars": ("lancer de grands projets et trancher les disputes par la force. Mieux vaut parler calmement de ce qui "
             "vous agace."),
    "Jupiter": "promettre plus que vous ne pouvez tenir.",
    "Saturn": "prendre des raccourcis. Une étape sautée se rappellera à vous.",
    "Uranus": "tout casser d’un coup au nom de la liberté.",
    "Neptune": "croire aux promesses trop belles pour être vraies. Vérifiez les faits.",
    "Pluto": "faire pression sur les autres et vouloir tout contrôler.",
}
RETRO_SHADOW_ABOUT = ("La zone d’ombre, ce sont les semaines avant et après la rétrogradation, quand la planète "
                      "parcourt la même portion du zodiaque. Avant, les sujets commencent à peine à se montrer ; "
                      "après, c’est le moment de les mener à leur terme.")
RETRO_GOOD_LABEL = "Un bon moment pour :"
RETRO_CAREFUL_LABEL = "À éviter si possible :"

# ---------- Картинки прев'ю (og_image) ----------
OG_ALT_SITE = "calculateurs astrologiques avec des explications claires"
OG_SITE_LINE = "Calculateurs et calendriers gratuits, sans inscription"
OG_CALC_KICKER = "Calculateur"
OG_CALC_LINE = "La réponse en une minute"
OG_BUTTON = "Calculer →"
OG_TAGLINE = "le thème natal expliqué"
ADS_LABEL = "Publicité"
