"""Інтерфейс застосунку французькою (етап 3 французької версії, 01.01.2027).

UI — {український рядок, який показує застосунок: французькою}; i18n.py перекладає на межі показу, як і
texts_app_en.UI. Ключі — з тих самих констант джерела, що й в іспанському словнику, або шаблони з {назва}.
Тут лише те, що застосунок показує французькою: назви, шапка й меню, «Небо сьогодні», форма, налаштування, ліва
панель, кроки повного тлумачення (етап 4), коло й таблиці, довідка. Чого французькою ще немає (прогнози, сумісність,
PDF, пошук, словник), app.py ховає (FR).
Голос: «vous» (рішення користувачки 01.01.2027), лапки « … », про людину без роду. Після змін — tools/fr_typo.py.
"""
import brand
import cards
import chart_style
import interpret
import natal_core as nc
import site_menu
import sky_panel
import share_card
import sky_today
import texts_access as TA
import texts_core as TC
import texts_forecasts as TF
import texts_library_fr as L
import texts_minor
import texts_notime as TN
import texts_search as TSE
import texts_seo_fr as S
import why as W
import wheel_map

UI = {}


def add(pairs):
    for uk, fr in pairs.items():
        UI[uk] = fr


# --- назви: планети, знаки, фази, дні тижня, місяці ----------------------------------------------------------

SIGN_UK = {"Ari": "Овен", "Tau": "Телець", "Gem": "Близнюки", "Can": "Рак", "Leo": "Лев", "Vir": "Діва",
           "Lib": "Терези", "Sco": "Скорпіон", "Sag": "Стрілець", "Cap": "Козеріг", "Aqu": "Водолій", "Pis": "Риби"}
PLANETS = {"sun": "Soleil", "moon": "Lune", "mercury": "Mercure", "venus": "Vénus", "mars": "Mars",
           "jupiter": "Jupiter", "saturn": "Saturne", "uranus": "Uranus", "neptune": "Neptune", "pluto": "Pluton",
           "mean_north_lunar_node": "Nœud Nord", "chiron": "Chiron", "mean_lilith": "Lilith"}
for _k, _uk in interpret._NAMES.items():
    UI[_uk] = PLANETS[_k]
for _k, _uk in SIGN_UK.items():
    UI[_uk] = L.SIGN_NAME[_k]
for _k, _loc in interpret.SIGN_LOC.items():
    UI[_loc] = "en " + L.SIGN_NAME[_k]
    UI[_loc[0].upper() + _loc[1:]] = "En " + L.SIGN_NAME[_k]
add({"Асцендент": "Ascendant", "Десцендент": "Descendant", "Південний вузол": "Nœud Sud",
     "асцендент": "Ascendant", "ретроградний": "rétrograde", "ретроградна": "rétrograde"})

# фази й настрої — ті самі, що на сторінці «La Lune aujourd’hui» сайту
for _uk, _fr in zip(sky_today.PHASES, S.PHASES):
    UI[_uk] = _fr
for _uk, _fr in zip(sky_today.PHASE_MOOD, S.PHASE_MOOD):
    UI[_uk] = _fr
for _k, _uk in sky_today.MOON_MOOD.items():
    UI[_uk] = S.MOON_MOOD[_k]
for _uk, _fr in zip(sky_panel.WEEKDAYS, ["lundi", "mardi", "mercredi", "jeudi", "vendredi", "samedi", "dimanche"]):
    UI[_uk] = _fr
MONTHS_GEN = ["січня", "лютого", "березня", "квітня", "травня", "червня", "липня", "серпня", "вересня", "жовтня",
              "листопада", "грудня"]
for _uk, _fr in zip(MONTHS_GEN, S.MONTHS_LOW):
    UI["{day} " + _uk] = "{day} " + _fr                            # «1er janvier» ставить i18n.tr
    UI["{day} " + _uk + " {year}"] = "{day} " + _fr + " {year}"
    UI["{day} " + _uk + " {year} р."] = "{day} " + _fr + " {year}"

THOUGHTS_FR = [
    "Un thème natal n’est pas un verdict, mais une carte : elle montre le terrain, et le chemin, c’est vous qui le choisissez.",
    "Chaque planète de votre thème est une part de vous, et aucune n’est de trop : même la plus difficile devient un appui avec le temps.",
    "Un aspect tendu n’est pas une panne, mais un moteur : c’est là que se rassemble la force de grandir.",
    "Chaque mois, la Lune parcourt tous les signes, et les humeurs ont autant le droit de changer.",
    "Il est utile de remarquer ce qui vous nourrit et ce qui vous épuise : c’est l’horoscope quotidien le plus précis.",
    "Une période rétrograde n’est pas un temps pour la peur, mais pour revenir à ce qui attendait.",
    "Saturne rappelle : ce qui se construit lentement dure longtemps.",
    "Jupiter rappelle : la générosité envers soi est aussi une forme de sagesse.",
    "Une maison vide dans le thème ne veut pas dire un vide dans la vie : il y fait simplement plus calme.",
    "La nouvelle lune est bonne pour les intentions tranquilles, et la pleine lune, pour remarquer ce qui a déjà grandi.",
    "L’Ascendant est la porte par laquelle vous sortez dans le monde ; derrière, il y a bien d’autres pièces.",
    "Un élément peu présent dans le thème n’est pas un défaut, mais un endroit où il est bon de passer de temps en temps.",
    "Vénus parle de ce que nous apprécions ; remarquez où vont votre attention et votre tendresse.",
    "Mars, ce n’est pas que la colère, c’est aussi un « je veux » honnête. Il se porte bien quand il peut bouger.",
    "Mercure rappelle : les mots ont du poids, et la pause qui les précède est aussi un mot.",
    "Chiron montre une blessure qui peut aider les autres à guérir quand on en prend soin.",
    "Neptune brouille les limites : il est bon de garder quelque chose de solide à côté du rêve.",
    "Uranus apporte l’inattendu pour faire de la place à ce qui est vivant.",
    "Pluton parle de changements profonds : ce que l’on lâche libère de la force.",
    "Le Soleil ne se compare pas aux autres étoiles : il brille, tout simplement.",
    "Les transits sont comme la météo : on ne la choisit pas, mais on peut s’habiller selon la saison.",
    "La meilleure interprétation est celle où vous vous reconnaissez et sentez un appui.",
    "Une opposition dans le thème, ce sont les deux rives d’un même fleuve ; le pont se construit avec les années.",
    "Un trigone apporte une facilité qu’il vaut mieux remarquer que tenir pour acquise.",
    "Chaque phase de la Lune passe, et chaque journée difficile passe aussi.",
    "Le thème natal est unique, mais ses lectures sont innombrables : avec les années, on y voit du nouveau.",
    "Remerciez vos points forts avec autant de soin que vous en mettez à travailler ce qui peut grandir.",
    "Le ciel change chaque jour, et votre thème reste un point de repère.",
    "Les planètes lentes avancent pendant des années : les grands changements n’ont pas à se faire en un jour.",
    "L’astrologie est un langage de symboles, pas une science ; sa valeur est dans ce qu’elle aide à remarquer.",
    "Le repos fait aussi partie du cycle : même le Soleil se couche chaque soir.",
]
for _uk, _fr in zip(sky_today.THOUGHTS, THOUGHTS_FR, strict=True):
    UI[_uk] = _fr

HOUSE_TOPIC_FR = {
    1: "vous, votre corps et l’impression que vous faites", 2: "l’argent, les biens et la valeur personnelle",
    3: "les conversations, l’étude et l’entourage proche", 4: "le foyer, la famille et les racines",
    5: "la création, l’amour et la joie", 6: "le travail, le quotidien et la santé",
    7: "le couple et les relations proches", 8: "les ressources partagées, la confiance et les changements profonds",
    9: "la vision du monde, l’étude, les voyages et la quête de sens", 10: "la vocation, la carrière et la réputation",
    11: "les amis, les communautés et les projets d’avenir", 12: "le repos, la solitude et le monde intérieur",
}
for _n, _uk in sky_today.HOUSE_TOPIC.items():
    UI[_uk] = HOUSE_TOPIC_FR[_n]

for _n in range(1, 13):
    UI[f"{_n}-й дім"] = f"maison {_n}"
    UI[f"ваш {_n}-й дім"] = f"votre maison {_n}"

# --- назва, шапка, меню ---------------------------------------------------------------------------------------

_TAG = "votre thème natal expliqué simplement"
add({
    brand.BRAND_TAGLINE: _TAG,
    f"{brand.BRAND_NAME} — {brand.BRAND_TAGLINE}": f"{brand.BRAND_NAME} — {_TAG}",
    brand.HERO_TITLE: "Le ciel au moment de votre naissance",
    brand.HOME_BUTTON: "Accueil",
    "На головну сторінку": "Vers la page d’accueil",
    "на головну сторінку": "vers la page d’accueil",
    "Тема сайту": "Thème de couleur",
    "Світла тема": "Thème clair",
    "Темна тема": "Thème sombre",
    "Світла": "Clair",
    "Темна": "Sombre",
    "Меню": "Menu",
    site_menu.BUTTON_HINT: "Menu du site : réglages et aide",
    "Меню сайту": "Menu du site",
    site_menu.CLOSE_HINT: "Fermer le menu",
    site_menu.SECTION_PAGES: "Rubriques",
    site_menu.SEARCH_LABEL: "Chercher dans l’interprétation",
    site_menu.SEARCH_OFF_HINT: "La recherche apparaîtra quand vous aurez calculé votre thème.",
    site_menu.GLOSSARY_LABEL: "Glossaire",
    "Словник термінів: пояснення слів із тлумачення.": "Glossaire : le sens des mots de l’interprétation.",
    site_menu.SETTINGS_LABEL: "Réglages",
    "Система домів, колесо карти, читання, збережені карти.": "Système de maisons, roue du thème, lecture, thèmes "
                                                             "enregistrés.",
    site_menu.ABOUT_LABEL: "À propos du site et aide",
    "Що це за сайт, де що на сторінці, як читати тлумачення, де зберігаються дані.":
        "Ce qu’est ce site, où se trouve chaque chose, comment lire l’interprétation et où sont gardées vos données.",
    site_menu.ABOUT_TITLE: f"À propos de {brand.BRAND_NAME}",
    "Конфіденційність": "Confidentialité",
    "Які дані вводите, де вони зберігаються й як їх видалити.":
        "Quelles données vous saisissez, où elles sont gardées et comment les supprimer.",
    "Умови користування": "Conditions d’utilisation",
    "Що це за сайт, чого він не замінює, точність, відповідальність.":
        "Ce qu’est ce site, ce qu’il ne remplace pas, précision et responsabilité.",
    "Політика конфіденційності": "Politique de confidentialité",
    site_menu.THEME_NOTE: "La page se rechargera un instant ; votre thème natal et l’étape ouverte restent en place.",
    "Думка дня": "Pensée du jour",
    "думка дня": "pensée du jour",
    "Сховати": "Masquer",
    "Показати панель «Карти»": "Afficher le panneau « Thèmes »",
    "Сховати панель «Карти»": "Masquer le panneau « Thèmes »",
    "Карти": "Thèmes",
    "↩ Назад до кола": "↩ Retour à la roue",
    "Рік": "Année",
    "{year}-ті": "années {year}",
    "Enter — застосувати": "Entrée pour valider",
    'content: "дд"': 'content: "jj"',
    'content: "мм"': 'content: "mm"',
    'content: "рррр"': 'content: "aaaa"',
    'content: "гг"': 'content: "hh"',
    'content: "хх"': 'content: "mm"',
    "Калькулятори й календарі": "Calculateurs et calendriers",
    site_menu.MOON_PAGE_LABEL: "Calendrier lunaire {year}, jour par jour",
})

# --- «Небо сьогодні» --------------------------------------------------------------------------------------------

add({
    "Небо сьогодні": "Le ciel aujourd’hui",
    "Місяць, Сонце й планети": "La Lune, le Soleil et les planètes",
    "Календар Місяця": "Calendrier lunaire",
    "найближчі фази": "prochaines phases",
    "Місяць {loc}": "Lune {loc}",
    "Сонце {loc}": "Soleil {loc}",
    "{phase}. Місяць {moon}, Сонце {sun}": "{phase}. Lune {moon}, Soleil {sun}",
    "Місяць {loc}:": "Lune {loc} :",
    "Сонце {loc}.": "Soleil {loc}.",
    "У вашій карті Місяць сьогодні проходить": "Dans votre thème, la Lune est aujourd’hui en",
    ": {topic}.": " : {topic}.",
    "Ретроградні:": "Rétrogrades :",
    "Їхні теми корисно переглядати й доводити до ладу, а не починати з нуля.":
        "Mieux vaut revoir leurs thèmes et les mener à bien que partir de zéro.",
    "Ретроградних планет сьогодні немає.": "Aucune planète n’est rétrograde aujourd’hui.",
    "{event} — {date}": "{event} : {date}",
    "— {date}, Місяць {loc}": ": {date}, Lune {loc}",
    "— {date}, Місяць {loc} · ваш {n}-й дім": ": {date}, Lune {loc} · votre maison {n}",
    sky_today.MOON_NOTE: "Les dates sont en temps universel, à un jour près.",
    "Не вдалося порахувати цей блок.": "Impossible de calculer ce bloc.",
})

# --- стартова сторінка й форма -----------------------------------------------------------------------------------

add({
    cards.WELCOME_HTML: cards.WELCOME_HTML.replace(
        cards.WELCOME_HTML[cards.WELCOME_HTML.index('<p class="nc-lead">') + 19:cards.WELCOME_HTML.index("</p>")],
        "Un thème natal est la carte du ciel au moment de votre naissance. Une interprétation attentive et "
        "bienveillante aide à trouver sur quoi vous appuyer et où vous pouvez grandir."),
    "Ілюстрація колеса натальної карти": "Illustration de la roue d’un thème natal",
    "Ілюстрація. Ваше коло з’явиться, щойно ви побудуєте карту.":
        "Illustration. Votre propre roue apparaîtra dès que vous aurez calculé votre thème.",
    "Нова карта": "Nouveau thème",
    "Ім'я": "Prénom",
    "Без імені": "Sans nom",
    "День народження": "Date de naissance",
    "Дата": "Date",
    "Час": "Heure",
    "Місцевий час народження, як у документах.": "Heure locale de naissance, comme sur l’acte de naissance.",
    "Місце народження": "Lieu de naissance",
    "Малих сіл у базі немає. Для них введіть координати вручну або виберіть найближче велике місто.":
        "Les petits villages ne sont pas dans la liste. Dans ce cas, saisissez les coordonnées ou choisissez la "
        "grande ville la plus proche.",
    "Місто з бази": "Ville de la liste",
    "Координати вручну": "Coordonnées",
    "Місто": "Ville",
    "Українською або латиницею.": "Comme sur une carte, par exemple Lyon ou Genève.",
    "Координати (широта, довгота)": "Coordonnées (latitude, longitude)",
    "Назва місця (для підпису на карті)": "Nom du lieu (pour la légende du thème)",
    "Щоб побудувати карту, заповніть: {missing}.": "Pour calculer votre thème, indiquez : {missing}.",
    "дату": "la date", "час": "l’heure", "місто": "la ville", "координати": "les coordonnées",
    "Побудувати карту": "Calculer mon thème",
    cards.START_HINT: "Indiquez l’heure de votre acte de naissance : le fuseau horaire et l’heure d’été sont calculés "
                      "automatiquement. Votre village n’est pas dans la liste ? Choisissez « Coordonnées ».",
    "Уточніть місто": "Précisez la ville",
    "Оберіть або почніть вводити": "Choisissez ou commencez à taper",
    "Раніше введені": "Données précédentes",
    "Дані, з якими ви вже будували карти на цьому пристрої. Зберігаються лише тут. Оберіть запис, щоб заповнити ним поля.":
        "Les données avec lesquelles vous avez déjà calculé des thèmes sur cet appareil. Elles ne sont gardées "
        "qu’ici. Choisissez une ligne pour remplir le formulaire.",
    "— оберіть зі списку —": "— choisissez dans la liste —",
    "Місто не знайдено (шукаю міста з населенням понад 15 000). Спробуйте латиницею, сусіднє велике місто або оберіть «Координати вручну».":
        "Ville introuvable (la liste contient les villes de plus de 15 000 habitants). Essayez une grande ville "
        "voisine ou choisissez « Coordonnées ».",
    "🕰️ Часовий пояс і координати": "🕰️ Fuseau horaire et coordonnées",
    "Часовий пояс": "Fuseau horaire",
    "Автоматика враховує історію часу в місті. Якщо ви точно знаєте, який час діяв, вкажіть його самі.":
        "Le réglage automatique tient compte de l’histoire de l’heure dans la ville. Si vous savez avec certitude "
        "quelle heure était en vigueur, indiquez-la.",
    "Визначити автоматично": "Détecter automatiquement",
    "Вибрати зону зі списку": "Choisir un fuseau dans la liste",
    "Вказати зміщення від UTC вручну": "Indiquer le décalage avec UTC",
    "Зона (почніть вводити назву, наприклад Warsaw)": "Fuseau (commencez à taper, par exemple Paris)",
    "Напрям": "Direction",
    "на схід від Гринвіча (+)": "à l’est de Greenwich (+)",
    "на захід від Гринвіча (−)": "à l’ouest de Greenwich (−)",
    "Години": "Heures",
    "Хвилини": "Minutes",
    "Система домів: {system}. Змінити її, кольори й мову колеса можна в «Налаштування».":
        "Système de maisons : {system}. Vous pouvez le changer, comme les couleurs de la roue, dans « Réglages ».",
    "Зміщення від UTC на момент народження": "Décalage avec UTC à la naissance",
    "Координати": "Coordonnées",
    "Рахую карту...": "Calcul de votre thème...",
    "лишилося ≈": "encore ≈",
    "&nbsp;с": "&nbsp;s",
    "ще трохи…": "presque fini…",
    "Відкриваю вашу карту…": "Ouverture de votre thème…",
    "🕰️ Часовий пояс задано вручну: {shown}. Він збережеться разом із цією картою. Якщо це дані іншої людини, перевірте пояс у «🕰️ Часовий пояс і координати».":
        "🕰️ Fuseau horaire indiqué à la main : {shown}. Il sera enregistré avec ce thème. Si ce sont les données "
        "d’une autre personne, vérifiez-le dans « Fuseau horaire et coordonnées ».",
    "Цей місцевий час не існував: того дня годинник перевели вперед. Перевірте час народження, карту для такого часу побудувати не можна.":
        "Cette heure locale n’a pas existé : ce jour-là, on a avancé les horloges. Vérifiez l’heure de naissance, "
        "car aucun thème ne peut être calculé pour elle.",
    "Дані про час у цей період приблизні (війна або зміна влади). Якщо знаєте точніше, оберіть часовий пояс вручну.":
        "Les données sur l’heure de cette période sont approximatives (guerre ou changement de pouvoir). Si vous en "
        "savez plus, choisissez le fuseau horaire à la main.",
    "Цього дня годинник переводили назад, тому такий час був двічі. Який саме?":
        "Ce jour-là, on a reculé les horloges : cette heure a donc eu lieu deux fois. Laquelle est la bonne ?",
    "Перший раз, до переведення ({offset})": "La première fois, avant le changement ({offset})",
    "Другий раз, після переведення ({offset})": "La seconde fois, après le changement ({offset})",
    "⚠️ Для дат до 1970 р. звіряйте місцевий час з архівними даними: історія часу в багатьох місцях складна. Помилка в годину зсуває асцендент приблизно на 15°.":
        "⚠️ Pour les dates d’avant 1970, comparez l’heure locale aux archives : l’histoire de l’heure est complexe "
        "en bien des lieux. Une erreur d’une heure déplace l’Ascendant d’environ 15°.",
    "Не вдалося порахувати карту для цих даних. Перевірте дату (від 1850 до 2100 року), час і місце народження.":
        "Impossible de calculer un thème avec ces données. Vérifiez la date (de 1850 à 2100), l’heure et le lieu de "
        "naissance.",
    "Повернутися до попередньої карти": "Revenir au thème précédent",
    "Зберегти попередню карту": "Enregistrer le thème précédent",
    "Побудувати нову карту, а попередню не зберігати": "Calculer le nouveau thème sans enregistrer le précédent",
    "Попередня карта «{label}» збережена. Нова карта її не змінить.":
        "Votre thème précédent « {label} » est enregistré. Le nouveau ne le modifiera pas.",
    "Попередньої карти «{label}» немає серед збережених. Поки ви не збережете її, вона є лише на цій відкритій сторінці: після оновлення сторінки чи зміни теми вона зникне.":
        "Votre thème précédent « {label} » n’est pas enregistré. Tant que vous ne l’enregistrez pas, il n’existe que "
        "sur cette page ouverte : il disparaîtra si vous rechargez la page ou changez les couleurs.",
    "Можна зберегти до {n} карт. Коли ви {when}, зі списку зникне найдавніша: {items}.":
        "Vous pouvez enregistrer jusqu’à {n} thèmes. Quand vous {when}, le plus ancien disparaîtra de la liste : {items}.",
    "побудуєте нову карту": "calculerez un nouveau thème",
    "збережете попередню карту": "enregistrerez le thème précédent",
    "Карта «{label}» уже є серед збережених, але {differs}. Щоб зберегти обидві, змініть ім'я нової карти, наприклад додайте прізвище. Щоб виправити збережену карту, відкрийте її й натисніть рядок з ✏️ у панелі карти.":
        "Un thème « {label} » est déjà enregistré, mais {differs}. Pour garder les deux, changez le nom du nouveau, "
        "par exemple en ajoutant un nom de famille. Pour corriger le thème enregistré, ouvrez-le et cliquez sur la "
        "ligne avec ✏️ dans le panneau du thème.",
    "для іншого місця": "il est pour un autre lieu",
    "з іншим часовим поясом": "il a un autre fuseau horaire",
    "📍 Місце за координатами {lat}, {lng}. Найближче місто з бази: {near}. Часовий пояс визначено за самими координатами, а історичні правила часу взято за цим містом.":
        "📍 Lieu d’après les coordonnées {lat}, {lng}. Ville la plus proche de la liste : {near}. Le fuseau horaire "
        "vient des coordonnées elles-mêmes, et les règles historiques de l’heure, de cette ville.",
    "До найближчого міста з бази понад 100 км, тому історичні правила часу не застосовуються. Перевірте координати і, за потреби, вкажіть часовий пояс вручну.":
        "La ville la plus proche de la liste est à plus de 100 km : les règles historiques de l’heure ne "
        "s’appliquent donc pas. Vérifiez les coordonnées et, si besoin, indiquez le fuseau horaire à la main.",
    "Введіть координати місця народження. {help}": "Saisissez les coordonnées de votre lieu de naissance. {help}",
    "Місто за полярним колом: система домів «{system}» там математично не існує, тому куспіди домів пораховано за системою Порфирія. Асцендент і MC правильні. Можна обрати «Рівнодомну» або «Цілі знаки» в налаштуваннях.":
        "Ce lieu est au-delà du cercle polaire : le système de maisons {system} n’y existe pas mathématiquement, et "
        "les cuspides sont donc calculées selon Porphyre. L’Ascendant et le MC sont exacts. Vous pouvez choisir "
        "Maisons égales ou Signes entiers dans « Réglages ».",
})

# --- системи домів, налаштування -------------------------------------------------------------------------------

add({"Плацидус": "Placidus", "Кох": "Koch", "Рівнодомна (Equal)": "Maisons égales",
     "Цілі знаки (Whole Sign)": "Signes entiers", "Регіомонтан": "Regiomontanus", "Кампанус": "Campanus",
     "Порфирій": "Porphyre", "Порфирія": "Porphyre", "Рівнодомну": "Maisons égales", "Цілі знаки": "Signes entiers"})
add({
    "Налаштування": "Réglages",
    "Зберігаються самі · діють для всіх ваших карт": "Enregistrés automatiquement · valables pour tous vos thèmes",
    "Розрахунок": "Calcul",
    "Система домів": "Système de maisons",
    "Найпоширеніша. Радимо, якщо не знаєте, що обрати.": "Le plus répandu. À choisir si vous hésitez.",
    "Близька до Плацидуса, інакше ділить проміжні доми.": "Proche de Placidus, mais divise autrement les maisons "
                                                         "intermédiaires.",
    "Доми по 30° від асцендента. Працює на будь-якій широті.": "Maisons de 30° à partir de l’Ascendant. Fonctionne à "
                                                              "toutes les latitudes.",
    "Один знак — один дім. Найдавніша система, працює на будь-якій широті.":
        "Un signe, une maison. Le système le plus ancien ; fonctionne à toutes les latitudes.",
    "Середньовічна система, її часто беруть у хорарній астрології.":
        "Un système médiéval, souvent utilisé en astrologie horaire.",
    "Ділить на рівні частини перший вертикал (коло через схід, зеніт і захід).":
        "Divise en parts égales le premier vertical (le cercle qui passe par l’est, le zénith et l’ouest).",
    "Аспекти: з'єднання, секстиль, квадрат, тригон і опозиція — п'ять основних. Окремо показано мінорні: квінтиль і напівсекстиль з орбісом до 1,5°. Усі аспекти рахує бібліотека розрахунку.":
        "Aspects : conjonction, sextile, carré, trigone et opposition, les cinq majeurs. Les mineurs, quintile et "
        "semi-sextile, sont montrés à part, avec un orbe de 1,5° au plus. Tous les aspects sont calculés par la "
        "bibliothèque astronomique.",
    "Колесо карти": "Roue du thème",
    "Кольори колеса": "Couleurs de la roue",
    "Читання": "Lecture",
    "Відкривати коротку версію тлумачення": "Ouvrir la version courte de l’interprétation",
    "Збережені карти": "Thèmes enregistrés",
    "Зберігаються лише на цьому пристрої. Видалену карту повернути можна, лише ввівши дані знову.":
        "Gardés uniquement sur cet appareil. Un thème supprimé ne se retrouve qu’en saisissant de nouveau les données.",
    "Поки немає жодної збереженої карти: карта зберігається, щойно ви її побудуєте.":
        "Aucun thème enregistré pour l’instant : un thème est enregistré dès que vous le calculez.",
    "Видалити": "Supprimer",
    "Карта зникне зі списків «Ваші карти», «Раніше введені» й «Сумісність з».":
        "Le thème disparaîtra de « Vos thèmes » et de « Données précédentes ».",
    "Так, видалити цю карту": "Oui, supprimer ce thème",
    "Видалити всі збережені карти": "Supprimer tous les thèmes enregistrés",
    "Так, видалити всі": "Oui, tout supprimer",
    "Усього збережено карт: {n}.": "Thèmes enregistrés : {n}.",
    "Збережені розрахунки": "Calculs enregistrés",
    "Транзити, рік по місяцях і сумісність, які ви рахували. Відкрити знову — на сторінці «Транзити», «Рік по місяцях» чи «Сумісність» («Раніше пораховані»).":
        "Les transits, l’année mois par mois et les compatibilités que vous avez calculés.",
    "Поки немає жодного: розрахунок зберігається, щойно ви його зробите.":
        "Aucun pour l’instant : un calcul est enregistré dès que vous le faites.",
    "Так, видалити цей розрахунок": "Oui, supprimer ce calcul",
    "Видалити всі збережені розрахунки": "Supprimer tous les calculs enregistrés",
    "Так, видалити всі розрахунки": "Oui, supprimer tous les calculs",
    "Розрахунок положень: Swiss Ephemeris (через Kerykeion). Міста й часові пояси — офлайн, без інтернету. Часовий пояс конкретної карти змінюється в даних народження, а не тут.":
        "Les positions sont calculées avec Swiss Ephemeris (via Kerykeion). Les villes et les fuseaux horaires "
        "fonctionnent hors ligne. Le fuseau d’un thème se change dans ses données de naissance, pas ici.",
    "Попередній перегляд": "Aperçu",
    "Як сторінку побачить відвідувач без оплати (поки оплати немає).": "La page vue par une personne sans abonnement.",
    TA.MODE_LABEL: "Version gratuite",
    TA.MODE_HELP: ("Montre la page telle que la voit une personne sans abonnement : le thème et toute "
                   "l’interprétation sont ouverts ; les transits montrent les graphiques, les dates et un exemple ; "
                   "la révolution solaire et la compatibilité sont fermées. Vos calculs ne changent pas."),
    "← До даних народження": "← Retour aux données de naissance",
    "Ваш браузер зараз не дозволяє сайту зберігати дані (наприклад, у приватному режимі). Карти й налаштування діятимуть, доки відкрита ця вкладка, а потім зникнуть.":
        "Votre navigateur ne permet pas au site d’enregistrer des données en ce moment (par exemple, en navigation "
        "privée). Les thèmes et les réglages resteront tant que cet onglet est ouvert, puis disparaîtront.",
})
for _k, _uk in chart_style.THEMES.items():
    UI[_uk] = {"Кольори сайту": "Couleurs du site", "Класична": "Classique", "Темна": "Sombre",
               "Чорно-біла": "Noir et blanc"}[_uk]

# --- ліва панель, маршрут, кроки --------------------------------------------------------------------------------

add({
    "Ваші карти": "Vos thèmes",
    "Ваші карти · {n}": "Vos thèmes · {n}",
    "Карти, які ви вже будували на цьому пристрої. Клік — і відкривається інша карта.":
        "Les thèmes que vous avez calculés sur cet appareil. Un clic en ouvre un autre.",
    "Побудувати нову карту": "Calculer un nouveau thème",
    "✏️ Змінити дані": "✏️ Modifier les données",
    TSE.FAV_TITLE: "Favoris",
    TSE.FAV_EMPTY: "Ici apparaîtront les points que vous marquez d’une étoile ☆. L’étoile est dans le coin supérieur "
                   "droit de chaque point de l’interprétation.",
    TSE.FAV_UNSAVED: "Les étoiles apparaissent quand le thème est enregistré dans « Vos thèmes ».",
    "Додати до обраного": "Ajouter aux favoris",
    "Прибрати з обраного": "Retirer des favoris",
    "Крок маршруту": "Étape",
    "Оберіть крок": "Choisissez une étape",
    "Крок {num} з {total} · {title}": "Étape {num} sur {total} · {title}",
    "Крок {num} / {total} · ≈ {minutes} хв читання": "Étape {num} / {total} · ≈ {minutes} min de lecture",
    "{group} · {label}": "{group} · {label}",
    "Тлумачення": "Interprétation",
    "▾ Тлумачення": "▾ Interprétation",
    "▸ Тлумачення": "▸ Interprétation",
    "Коло й таблиці": "Roue et tableaux",
    "Відкрити": "Ouvrir",
    "Відкрити розділ; ще клік — згорнути": "Ouvrir la rubrique ; un autre clic la referme",
    "Відкрити розділ; ще клік — згорнути (тут відкритий крок)": "Ouvrir la rubrique ; un autre clic la referme "
                                                                "(l’étape ouverte est ici)",
    "Відкрити (тут відкритий крок)": "Ouvrir (l’étape ouverte est ici)",
    "Обсяг тексту": "Longueur du texte",
    "Коротко": "Court",
    "Повністю": "Complet",
    "Коротке читання: у кожному пункті лишаються перше речення, головна думка (жирним) і практичний крок. «Повністю» — увесь текст. PDF завжди повний.":
        "Lecture courte : chaque point garde sa première phrase, l’idée principale (en gras) et un conseil pratique. "
        "« Complet » montre tout le texte.",
    TF.TOC_LABEL: "Dans cette étape",
    "У цьому кроці · {n}": "Dans cette étape · {n}",
    "Далі: {label} →": "Suite : {label} →",
    "← {label}": "← {label}",
    "Назвіть цю карту — так її легше знайти серед «Ваших карт».":
        "Donnez un nom à ce thème : il sera plus facile à retrouver dans « Vos thèmes ».",
    "Ім'я для цієї карти": "Nom de ce thème",
    "Наприклад, Олена": "Par exemple, Camille",
    "Зберегти ім'я": "Enregistrer le nom",
    "Збережено: {name}": "Enregistré : {name}",
    "Колесо карти і таблиці: де стоять планети, куспіди домів і аспекти між планетами.":
        "La roue du thème et les tableaux : où se trouvent les planètes, les cuspides des maisons et les aspects "
        "entre les planètes.",
    "Планети": "Planètes",
    "Куспіди домів": "Cuspides des maisons",
    "Аспекти": "Aspects",
    "⬇️ Повна карта (SVG)": "⬇️ Thème complet (SVG)",
    "На сторінці показано чисте коло. У файлі SVG — повна карта: коло, списки планет і домів та сітка аспектів.":
        "La page montre la roue seule. Le fichier SVG contient le thème complet : la roue, les listes de planètes et "
        "de maisons et la grille des aspects.",
    texts_minor.TABLE_TITLE: "Aspects mineurs (quintile, semi-sextile)",
    texts_minor.TABLE_EMPTY: "Ce thème n’a ni quintile ni semi-sextile à moins de 1,5°.",
    W.TITLE: "Pourquoi ?",
    W.PDF_TITLE: "Pourquoi :",
    "Правило:": "Règle :",
    W.NOTE: "Les positions, les maisons et les aspects sont calculés avec la bibliothèque Swiss Ephemeris ; la règle est "
            "celle qu’utilise le texte ci-dessus.",
    cards.STEPS_TITLE: "Ce qui aide :",
    "Показати всі пункти (ще {n})": "Afficher tous les points (encore {n})",
    "Згорнути": "Réduire",
})

# --- довідка, застереження ----------------------------------------------------------------------------------------

ABOUT_FR = f"""**{brand.BRAND_NAME}** — votre thème natal expliqué simplement. À partir de la date, de l’heure et du lieu
de votre naissance, le site dessine une carte du ciel et l’explique avec des mots simples : sur quoi vous appuyer, ce
qui vous vient facilement et où vous pouvez grandir.

#### Ce qui existe en français

- **Interprétation** : chaque planète dans son signe et sa maison, et chaque maison de votre thème.
- **Roue et tableaux** : les positions des planètes, les cuspides des maisons et les aspects.
- **Calculateurs et calendriers** et **Bibliothèque** : des pages à part du site.

L’interprétation complète est en cours de traduction et arrivera étape par étape.

#### Où se trouve chaque chose

| Où | Ce qu’il y a |
|---|---|
| Panneau de gauche | « Calculer un nouveau thème », « Vos thèmes » et les étapes de l’interprétation. Sur téléphone, au-dessus du texte |
| » en haut à gauche | « Le ciel aujourd’hui » : la Lune et les planètes du jour, et le calendrier lunaire |
| Nom du site | La page d’accueil. Votre thème ouvert n’est pas perdu : vous pouvez y revenir |
| « Calculateurs et calendriers », « Bibliothèque » | Des pages à part du site. Elles s’ouvrent à la place de l’étape |
| ☀️ / 🌙 | Couleurs du site : claires ou sombres |
| ☰ | Menu : réglages, cette aide, confidentialité, conditions |
| ✦ | Pensée du jour |

#### Comment lire

1. Suivez les étapes, du général au détail. Il n’est pas nécessaire de tout lire d’un coup.
2. « Court / Complet », en haut de chaque étape, garde l’essentiel ou montre tout le texte.
3. La liste « Dans cette étape », en haut d’une longue étape, mène droit au point que vous cherchez.
4. « Pourquoi ? », sous chaque point, montre sur quelles positions de votre thème il repose.

#### Vos données

Les thèmes et les réglages sont gardés uniquement sur cet appareil. Vos données de naissance ne sont envoyées au
serveur que pour le calcul et n’y sont pas conservées. Vous pouvez supprimer ce qui est enregistré dans « Réglages ».
Pour en savoir plus, ouvrez « Confidentialité » dans le menu.

#### Comment nous calculons

Les positions des planètes, les maisons et les aspects viennent de la bibliothèque Kerykeion (Swiss Ephemeris). Les
textes sont propres au site et suivent des règles claires à partir des données de votre thème.

#### Code ouvert

Le code du site est ouvert, sous licence GNU AGPL-3.0 : [{site_menu.SOURCE_URL}]({site_menu.SOURCE_URL}).
"""
add({
    site_menu.ABOUT_MD: ABOUT_FR,
    "#### Контакти\n\n{rest}": "#### Contact\n\n{rest}",
    TC.DISCLAIMER: "Cette interprétation repose sur le sens traditionnel des planètes, des signes, des maisons et des "
                   "aspects, dans l’esprit de l’astrologie psychologique. L’astrologie n’est pas une science : prenez "
                   "ces textes comme une invitation à mieux vous observer, non comme un verdict ou une prévision. "
                   "Gardez ce qui vous parle et laissez le reste. Si un sujet touche quelque chose de douloureux, il "
                   "est bon d’en parler avec un proche ou un thérapeute.",
})

# --- коло й таблиці ------------------------------------------------------------------------------------------------

add({
    "{name} — відкрити текст": "{name} : ouvrir le texte",
    "{name} — відкрити опис": "{name} : ouvrir la description",
    "Куспід {n}-го дому: {pos}": "Cuspide de la maison {n} : {pos}",
    "доми: {system}": "maisons : {system}",
    "Об'єкт": "Point", "Позиція": "Position", "Дім": "Maison", "Куспід": "Cuspide",
    "Планета 1": "Planète 1", "Планета 2": "Planète 2", "Аспект": "Aspect", "Орб": "Orbe",
    "Північний вузол (серед.)": "Nœud Nord (moyen)", "Ліліт (серед.)": "Lilith (moyenne)",
    "MC (середина неба)": "MC (Milieu du Ciel)",
    "'-ті'": "''",
    "Пошук по всьому тлумаченню цієї карти: слово або тема, наприклад «гроші».":
        "Cherchez dans toute l’interprétation de ce thème : un mot ou un sujet, par exemple « argent ».",
})
_ASPECTS_FR = {"conjunction": "conjonction", "sextile": "sextile", "square": "carré", "trine": "trigone",
               "opposition": "opposition", "semi-sextile": "semi-sextile", "semi-square": "semi-carré",
               "sesquiquadrate": "sesqui-carré", "quintile": "quintile", "biquintile": "biquintile",
               "quincunx": "quinconce"}
for _k, _uk in nc.ASPECTS_UK.items():
    UI[_uk] = _ASPECTS_FR.get(_k, _k)

# --- місцевий сонячний час до поясного ----------------------------------------------------------------------------

add({
    "місцевий сонячний час": "heure solaire locale",
    "У той час поясного часу тут ще не було: кожне місто жило за власним сонячним часом. "
    "Тому взято місцевий середній час за довготою міста ({offset}).":
        "À cette époque, les fuseaux horaires n’existaient pas encore ici : chaque ville vivait à sa propre heure "
        "solaire. L’heure locale moyenne est donc calculée d’après la longitude de la ville ({offset}).",
})

# --- «Портрет карти»: картинка карти й перехід до кола (02.01.2027, етап 4) ------------------------------------------

add({
    "Портрет карти": "Portrait du thème",
    "Коло й таблиці: де стоять планети →": "Roue et tableaux : où se trouvent les planètes →",
    share_card.UI_SHARE: "Partager",
    share_card.UI_SHARE_HINT: "Envoyer l’image vers une autre appli : messagerie, e-mail, notes",
    share_card.UI_SHARE_TEXT: "Mon thème natal",
    share_card.UI_WAIT: "Je dessine l’image de votre thème…",
    share_card.UI_SAVE: "Télécharger",
    share_card.UI_SAVE_HINT: "Enregistrer l’image sur votre appareil (PNG)",
    share_card.UI_ZOOM_HINT: "Cliquez pour l’agrandir",
    share_card.UI_ZOOM_CLOSE: "Fermer",
    "Не знайдено Microsoft Edge чи Google Chrome: вони потрібні, щоб зробити картинку.":
        "Ni Microsoft Edge ni Google Chrome n’a été trouvé : il en faut un pour créer l’image.",
    "Браузер не створив картинку. Подробиці: ": "Le navigateur n’a pas créé l’image. Détails : ",
})

# --- без часу народження: позначка під формою, проміжок, «до / після», коло (02.01.2027, етап 4) -----------------------

add({
    TN.CHECKBOX: "Je ne connais pas mon heure de naissance",
    TN.CHECKBOX_HELP: "Sans l’heure, l’Ascendant, le MC et les maisons ne peuvent pas se calculer : ils ne figureront donc pas dans la "
                      "lecture. Le reste n’est montré que s’il vaut pour toute heure de ce jour ou de la plage choisie plus bas.",
    TN.RANGE_LABEL: "Heure approximative de naissance",
    TN.RANGE_HELP: "Si vous savez même à peu près l’heure de votre naissance, choisissez une plage. Plus elle est étroite, plus vous "
                   "verrez d’aspects de la Lune, et plus souvent son signe sera connu. L’Ascendant et les maisons resteront inconnus : "
                   "l’Ascendant change de signe toutes les une à deux heures.",
    TN.RANGE_PRESET["night"]: "La nuit (00:00–05:59)",
    TN.RANGE_PRESET["morning"]: "Le matin (06:00–11:59)",
    TN.RANGE_PRESET["afternoon"]: "L’après-midi (12:00–17:59)",
    TN.RANGE_PRESET["evening"]: "Le soir (18:00–23:59)",
    TN.RANGE_DAY: "Aucune idée (toute la journée)",
    TN.RANGE_CUSTOM: "Une autre plage",
    TN.RANGE_FROM: "De",
    TN.RANGE_TO: "À (inclus)",
    TN.RANGE_BAD: "La fin de la plage doit venir après son début. La plage reste dans une même journée : pour une naissance proche de "
                  "minuit, choisissez une plage jusqu’à 23:59 ou à partir de 00:00.",
    TN.RANGE_VALUE: "entre {start} et {end}",
    TN.HALF_UNKNOWN: "Je ne sais pas",
    TN.HALF_HELP: "Même une réponse approximative (« le matin », « le soir ») aide : il ne reste alors qu’une seule description.",
    TN.UNKNOWN: "heure inconnue",
    TN.BEFORE: "avant {time}",
    TN.AFTER: "après {time}",
    TN.CHART_LEAD: "La roue du thème et les tableaux : où se trouvent les planètes, et les aspects entre elles. Sans heure de naissance, "
                   "il n’y a pas de maisons.",
    TN.WHEEL_HINT: "Cliquez sur une planète ou sur une ligne d’aspect pour ouvrir son texte.",
    TN.WHEEL_NOTE: "La roue est dessinée pour {mid} : sans maisons, ni Ascendant, ni MC. La place de la Lune y est approximative : sur "
                   "cette plage, elle avance de {moon}.",
    TN.MID_NOON: "midi",
    TN.NO_HOUSES_TABLE: "Sans heure de naissance, il n’y a pas de cuspides des maisons.",
})
for _body, _gen, _name in (("Місяць", "Місяця", "la Lune"), ("Сонце", "Сонця", "le Soleil")):
    UI[TN.HALF_LABEL.replace("{gen}", _gen)] = ("Ce jour-là, " + _name + " change de signe à {time}. Votre naissance a eu lieu avant "
                                                 "ou après ?")
    for _sign, _loc in interpret.SIGN_LOC.items():
        _tail = " (" + _name + " " + L.SIGN_LOC[_sign] + ")"
        UI[TN.HALF_BEFORE.replace("{body}", _body).replace("{loc}", _loc)] = "Avant {time}" + _tail
        UI[TN.HALF_AFTER.replace("{body}", _body).replace("{loc}", _loc)] = "Après {time}" + _tail


# --- PDF (02.01.2027, étape 5, partie 1) : le thème, ses tableaux et l’interprétation ----------------------------

add({
    "Підготувати PDF": "Préparer le PDF",
    "У PDF потрапляють карта, її таблиці, усе тлумачення, а також транзити, соляр, сумісність, «Ваш місяць», календар ретроградності, «Рік по місяцях» і прогресії, якщо їх пораховано чи відкривали.":
        "Le PDF contient votre thème, ses tableaux et l’interprétation complète, ainsi que les transits, la révolution solaire, la "
        "compatibilité, « Votre mois », le calendrier des rétrogrades, « L’année mois par mois » et les progressions, si vous les avez "
        "calculés ou ouverts.",
    "Формую PDF...": "Préparation du PDF...",
    "Немає даних.": "Aucun dans ce thème.",
    "⬇️ Завантажити PDF": "⬇️ Télécharger le PDF",
    "Не знайдено Microsoft Edge чи Google Chrome: вони потрібні, щоб сформувати PDF. "
    "Завантажте карту як SVG або встановіть один із цих браузерів.":
        "Ni Microsoft Edge ni Google Chrome n’ont été trouvés : il en faut un pour créer le PDF. Téléchargez le thème en SVG ou "
        "installez l’un de ces navigateurs.",
    "Браузер не створив PDF. Подробиці: ": "Le navigateur n’a pas créé le PDF. Détails : ",
})


# --- « Compatibilité » (02.01.2027, étape 5, partie 2 ; les textes de la lecture — texts_synastry_fr via fr_synastry) --

import texts_synastry as TSY  # noqa: E402

add({
    "Сумісність": "Compatibilité",
    "Вибір пари й підсумок": "Choix de la personne et résumé",
    "Ваша карта поруч із картою іншої людини.": "Votre thème à côté de celui d’une autre personne.",
    TSY.PICK_LABEL: "Compatibilité avec",
    TSY.PICK_BUTTON: "Calculer la compatibilité",
    TSY.PICK_HINT: "Choisissez une personne parmi vos thèmes enregistrés et cliquez sur « Calculer la compatibilité ». Si elle n’est pas "
                   "dans la liste, ajoutez ses données dans « Ajouter une personne », plus haut.",
    TSY.PICK_EMPTY: "Il n’y a pas encore d’autre thème enregistré. Ajoutez ci-dessous les données de l’autre personne : votre propre thème "
                    "reste ouvert.",
    TSY.ADD_TITLE: "Ajouter une personne",
    TSY.ADD_HINT: "Les données seront enregistrées parmi vos thèmes, et votre propre thème reste ouvert. Si la ville n’est pas dans la base, "
                  "créez le thème de cette personne avec « Calculer un nouveau thème » : vous pourrez y saisir des coordonnées.",
    TSY.ADD_MISSING: "Pour ajouter la personne, complétez : {missing}.",
    TSY.ADD_NO_CITY: "Ville introuvable (la liste contient les villes de plus de 15 000 habitants). Essayez le nom anglais ou une grande "
                     "ville proche.",
    TSY.ADD_FAILED: "Impossible de calculer un thème avec ces données. Vérifiez la date (de 1850 à 2100), l’heure et la ville.",
    TSY.NAME_EDIT_NAME_HELP: "C’est le nom du thème dans les listes et les titres. Il s’enregistre dès que vous modifiez le champ.",
    TSY.NAME_EDIT_SAVED: "Enregistré.",
    TSY.NONAME_HINT: "Ce thème n’a pas de nom : les titres indiquent donc sa date et sa ville. Donnez-lui un nom dans le champ « Prénom » : "
                     "il sera plus facile à retrouver parmi vos thèmes enregistrés.",
    "Зберегти й порахувати сумісність": "Enregistrer et calculer la compatibilité",
    "Місцевий час народження.": "Heure locale de naissance.",
    "Карти, які ви вже будували на цьому пристрої.": "Les thèmes que vous avez déjà calculés sur cet appareil.",
    "Рахую сумісність...": "Calcul de la compatibilité...",
    "Раніше пораховані": "Calculs précédents",
    "Розрахунки, які ви вже робили для цієї карти. Клік — і розрахунок відкривається знову. "
    "Видалити — у «Налаштуваннях».":
        "Les calculs que vous avez déjà faits pour ce thème. Un clic les rouvre. Vous pouvez les supprimer dans « Réglages ».",
    "{a} і {b} — сумісність": "{a} et {b} : compatibilité",
    "Подвійне коло": "Roue double",
    "Коло композиту": "Roue du thème composite",
    "Внутрішнє коло — ваша карта, зовнішнє — карта: {name}.": "Le cercle intérieur est votre thème ; le cercle extérieur, celui de "
                                                             "{name}.",
    "Не вдалося побудувати карту цієї людини: {error}": "Impossible de calculer le thème de cette personne : {error}",
    "Не вдалося порахувати сумісність для цієї пари. Перевірте дані народження другої людини через «Змінити дані» "
    "або спробуйте іншу систему домів.":
        "Impossible de calculer cette compatibilité. Vérifiez les données de naissance de l’autre personne ou essayez un autre système "
        "de maisons.",
})


# --- « Prévisions » (02.01.2027, étape 5) : les six prévisions ; les lectures — fr_month, fr_transits, retro (fr), fr_solar,
# fr_year, fr_progressions -------------------------------------------------------------------------------------------
import texts_forecasts as TF  # noqa: E402
import texts_forecasts_fr as TF_FR  # noqa: E402
import texts_month as TMO  # noqa: E402
import texts_month_fr as TMO_FR  # noqa: E402
import texts_progressions as TPR  # noqa: E402
import texts_progressions_fr as TPR_FR  # noqa: E402
import texts_retro as TRT  # noqa: E402
import texts_retro_fr as TRT_FR  # noqa: E402
import texts_transits_fr as TT_FR  # noqa: E402
import texts_year as TYR  # noqa: E402
import texts_year_fr as TYF  # noqa: E402

add({
    TF.TITLE: TF_FR.TITLE,
    TF.OVERVIEW: TF_FR.OVERVIEW,
    TF.LEAD: TF_FR.LEAD,
    TF.START: TF_FR.START,
    TF.OPEN: TF_FR.OPEN,
    TF.PICK_LABEL: TF_FR.PICK_LABEL,
    TF.PICK_HINT: TF_FR.PICK_HINT,
    TF.PICK_HELP: TF_FR.PICK_HELP,
    **{_uk[:1].upper() + _uk[1:]: TF_FR.TAGLINE[_k][:1].upper() + TF_FR.TAGLINE[_k][1:] for _k, _uk in TF.TAGLINE.items()},
    f"({TF.LOCKED})": f"({TF_FR.LOCKED})",
    f"({TF.NO_TIME})": f"({TF_FR.NO_TIME})",
    # le calendrier des rétrogrades
    TRT.TITLE: TRT_FR.TITLE,
    TRT.OVERVIEW_LABEL: TRT_FR.OVERVIEW_LABEL,
    TRT.DAY_LABEL: TRT_FR.DAY_LABEL,
    TRT.SIDEBAR_SUB: TRT_FR.SIDEBAR_SUB,
    "Рахую ретроградності...": "Calcul des rétrogrades...",
    "{name} — календар ретроградності на {day}": "{name} : calendrier des rétrogrades à partir du {day}",
    # « Votre mois »
    TMO.TITLE: TMO_FR.TITLE,
    "Календар на 30 днів": "Calendrier de 30 jours",
    "Рахую ваш місяць...": "Calcul de votre mois...",
    "{name} — ваш місяць від {day}": "{name} : votre mois à partir du {day}",
    # « Votre année · transits »
    "Ваш рік · транзити": TT_FR.STEP_TITLE,
    "Транзити": "Transits",
    "Дата й підсумок": "Date et résumé",
    "Карта": TT_FR.CHART_TAB,
    "Графік року": TT_FR.YEAR_GRAPH,
    "Найближчі 12 місяців": TT_FR.NEXT_YEAR_TAB,
    "Небо на обрану дату відносно вашої карти і графік транзитів на 12 місяців уперед.":
        "Le ciel à la date choisie comparé à votre thème, et un graphique des transits pour les 12 prochains mois.",
    "Транзити на дату": "Transits à la date",
    "Небо на цю дату відносно вашої карти і таймлайн на 12 місяців уперед.":
        "Le ciel à cette date comparé à votre thème, et une ligne du temps pour les 12 prochains mois.",
    "Розрахувати транзити": "Calculer les transits",
    "Рахую транзити на рік уперед...": "Calcul des transits de l’année à venir...",
    "Оберіть дату й натисніть «Розрахувати транзити». Буде небо на цю дату відносно вашої карти і таймлайн "
    "транзитів на 12 місяців уперед. Підрозділи з'являться в лівій панелі.":
        "Choisissez une date et cliquez sur « Calculer les transits ». Vous verrez le ciel à cette date comparé à votre thème et une ligne "
        "du temps des transits pour les 12 prochains mois. Les parties apparaîtront dans le panneau de gauche.",
    "{name} — транзити на {day}": "{name} : transits du {day}",
    # « Révolution solaire »
    "Соляр": "Révolution solaire",
    "Рік і підсумок": "Année et résumé",
    "Рік від одного дня народження до наступного.": "L’année d’un anniversaire au suivant.",
    "Соляр на рік, що містить дату": "Révolution solaire de l’année qui comprend la date",
    "Соляр діє від одного дня народження до наступного.": "Une révolution solaire va d’un anniversaire au suivant.",
    "Де ви зустрічали цей день народження": "Où vous avez passé cet anniversaire",
    "Там, де народилися": "Au lieu de naissance",
    "В іншому місті": "Dans une autre ville",
    "Доми соляра залежать від місця, де ви зустрічаєте день народження.":
        "Les maisons de la révolution solaire dépendent du lieu où vous passez votre anniversaire.",
    "Місто для соляра": "Ville de la révolution solaire",
    "Уточніть місто соляра": "Choisissez la ville",
    "Введіть назву міста. Поки місто не вибрано, соляр рахується для місця народження.":
        "Écrivez le nom de la ville. Tant qu’aucune n’est choisie, la révolution solaire est calculée pour votre lieu de naissance.",
    "Розрахувати соляр": "Calculer la révolution solaire",
    "Рахую соляр...": "Calcul de la révolution solaire...",
    "Оберіть дату й місто та натисніть «Розрахувати соляр». Соляр описує рік від одного дня народження до "
    "наступного. Підрозділи з'являться в лівій панелі.":
        "Choisissez une date et une ville, puis cliquez sur « Calculer la révolution solaire ». Elle décrit l’année d’un anniversaire au "
        "suivant. Les parties apparaîtront dans le panneau de gauche.",
    TN.SOLAR_LOCKED:
        "Sans l’heure exacte de naissance, on ne peut pas calculer la révolution solaire. Le moment où le Soleil revient à son degré dépend "
        "de sa position exacte à la naissance. Sans l’heure, ce moment se décale d’autant d’heures que vous en ignorez, et avec lui "
        "l’Ascendant et les maisons de l’année. Quand vous connaîtrez l’heure, écrivez-la dans « ✏️ », et la révolution solaire sera "
        "disponible.",
    # « L’année mois par mois »
    TYR.TITLE: TYF.TITLE,
    TYR.OVERVIEW_LABEL: TYF.OVERVIEW_LABEL,
    TYR.LEAD: TYF.LEAD,
    TYR.DAY_LABEL: TYF.DAY_LABEL,
    TYR.DAY_HELP: TYF.DAY_HELP,
    TYR.CITY_LABEL: TYF.CITY_LABEL,
    TYR.BUTTON: TYF.BUTTON,
    TYR.SPINNER: TYF.SPINNER,
    "Введіть назву міста. Поки місто не вибрано, огляд рахується для місця народження.": TYF.CITY_NOT_CHOSEN,
    f"Оберіть дату й натисніть «{TYR.BUTTON}». Огляд охоплює рік від дня народження до наступного "
    "й рахує соляр і транзити сам — окремо їх рахувати не потрібно.": TYF.EMPTY,
    "{name} — рік по місяцях {years}, {place}": "{name} : l’année mois par mois {years}, {place}",
    "{name} — рік по місяцях {years}": "{name} : l’année mois par mois {years}",
    # « Progressions »
    TPR.TITLE: TPR_FR.TITLE,
    TPR.OVERVIEW_LABEL: TPR_FR.OVERVIEW_LABEL,
    TPR.LEAD: TPR_FR.LEAD,
    TPR.DAY_LABEL: TPR_FR.DAY_LABEL,
    TPR.DAY_HELP: TPR_FR.DAY_HELP,
    TPR.BUTTON: TPR_FR.BUTTON,
    TPR.SPINNER: TPR_FR.SPINNER,
    TPR.EMPTY: TPR_FR.EMPTY,
    TPR.WHEEL_TAB: TPR_FR.WHEEL_TAB,

    # --- «Votre jour» і коло, яке можна натискати (02.01.2027, етап 6) ---
    "Ваш день": "Votre jour",
    "головний транзит до вашої карти": "le transit principal à votre thème",
    "з’явиться, коли побудуєте карту": "apparaîtra quand vous aurez calculé votre thème",
    "Натисніть на планету, номер дому чи лінію аспекту — відкриється її текст.": "Cliquez sur une planète, un numéro de maison ou une ligne d’aspect pour ouvrir son texte.",
})
