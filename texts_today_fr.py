"""Textes de la carte « Aujourd’hui pour vous » en français (étape 4 de la version française, partie 9, 02.01.2027).

Clés — comme dans texts_today et texts_today_es. Dans le texte visible, aucun mot d’astrologie ni aucun chiffre (règle 13 de la
voix des textes) ; les données ne sont que sous « Pourquoi ? ». Sans accord de genre sur la personne qui lit ; « maison » n’est pas
employé au sens de foyer, puisque le mot désigne ailleurs une maison du thème.
"""

TITLE = "Aujourd’hui pour vous"
MAIN_LABEL = "L’essentiel ces jours-ci"
MOOD_LABEL = "L’humeur du jour"
PACE_LABEL = "Le rythme"

# (ce qui se passe, conseil) ; easy — soutien, intense — influence forte, hard — tension
MAIN = {
    "Sun": {
        "easy": ("Ces jours-ci, il vous est plus facile d’être vous : vous avez plus d’énergie et d’assurance que d’habitude, et cela se "
                 "remarque.",
                 "C’est un bon moment pour entreprendre ce que vous vouliez montrer depuis longtemps."),
        "intense": ("Ces jours-ci, beaucoup d’attention se porte sur vous : vous voulez agir à votre manière, et l’énergie s’épuise plus vite.",
                    "Choisissez une seule chose qui compte vraiment, et ne vous dispersez pas."),
        "hard": ("Ces jours-ci, vos projets peuvent se heurter à ceux des autres ou aux circonstances, et votre assurance vacille.",
                 "Plutôt que de prouver à chaque minute que vous avez raison, continuez calmement votre travail."),
    },
    "Moon": {
        "easy": ("Vos sentiments sont plus calmes en ce moment, et il vous est plus facile de prendre soin de vous et de vos proches.",
                 "C’est un bon moment pour votre foyer et pour les conversations chaleureuses."),
        "intense": ("Vos sentiments sont plus forts que d’habitude en ce moment, et les petites choses peuvent vous toucher davantage.",
                    "Gardez du temps pour le calme et le repos."),
        "hard": ("Votre humeur change facilement en ce moment : vous voulez du confort, et les circonstances demandent autre chose.",
                 "Nommez ce qui vous inquiète au juste : il est alors plus facile de le laisser aller."),
    },
    "Mercury": {
        "easy": ("Vos idées sont plus claires en ce moment, et les conversations comme les messages passent mieux.",
                 "C’est un bon moment pour convenir d’une chose importante ou apprendre du nouveau."),
        "intense": ("Votre tête est très occupée en ce moment : il y a plus d’idées et de conversations, et elles prennent beaucoup d’énergie.",
                    "Notez l’important, pour que rien ne se perde."),
        "hard": ("Les malentendus viennent plus facilement en ce moment, et les décisions peuvent s’accompagner de doutes.",
                 "Avant de répondre avec dureté, demandez à l’autre ce qu’il voulait dire."),
    },
    "Venus": {
        "easy": ("Il est plus facile en ce moment de savourer ce qui est agréable et de trouver des points communs avec les gens.",
                 "C’est un bon moment pour voir ceux que vous aimez ou pour un achat mûri depuis longtemps."),
        "intense": ("L’envie de plaisir et de proximité est plus forte que d’habitude en ce moment.",
                    "Remarquez ce qui vous réjouit vraiment et ce qui ne fait que vous distraire."),
        "hard": ("Il peut y avoir un peu de tension en ce moment avec les gens ou autour de l’argent : ce que vous voulez et ce qui est "
                 "possible ne coïncident pas.",
                 "Avant une grosse dépense, donnez-vous un jour pour y réfléchir."),
    },
    "Mars": {
        "easy": ("Vous avez plus d’énergie en ce moment, et il est facile de la mettre dans une chose utile.",
                 "C’est un bon moment pour bouger ou pour aborder ce qui demande de la détermination."),
        "intense": ("Vous avez beaucoup d’énergie en ce moment, et elle cherche une sortie, parfois sous forme de hâte ou d’irritation.",
                    "Donnez du mouvement à votre corps : une marche ou un peu d’exercice enlèveront la tension en trop."),
        "hard": ("Il est facile en ce moment de se presser ou de perdre patience, et les obstacles agacent davantage.",
                 "Faites une pause avant les mots et les décisions brusques."),
    },
    "Jupiter": {
        "easy": ("Vous avez en ce moment plus de confiance en vous et plus d’ouverture aux occasions nouvelles.",
                 "C’est un bon moment pour commencer des études, un voyage ou ce qui élargit votre monde."),
        "intense": ("Vous voulez davantage en ce moment : les projets, les promesses et les occasions s’accumulent.",
                    "Choisissez celles que vous pouvez vraiment tenir."),
        "hard": ("Il est facile en ce moment de surestimer ses forces ou de trop promettre.",
                 "Vérifiez que vous avez le temps et l’énergie pour tout ce que vous acceptez."),
    },
    "Saturn": {
        "easy": ("Il est plus facile en ce moment de garder l’attention sur une tâche, et la patience donne des résultats visibles.",
                 "C’est un bon moment pour ce qui demande de l’ordre et de la constance."),
        "intense": ("Vos obligations pèsent plus lourd en ce moment, et les choses demandent une approche sérieuse.",
                    "Divisez la charge en petits pas, et ne vous demandez pas tout à la fois."),
        "hard": ("Les circonstances peuvent sembler sévères en ce moment, et les choses avancer plus lentement que vous ne le voudriez.",
                 "Rappelez-vous que ce qui se construit lentement dure longtemps."),
    },
    "Uranus": {
        "easy": ("Il est plus facile en ce moment d’essayer du nouveau et de changer ce qui vous lasse.",
                 "C’est un bon moment pour une idée fraîche ou une décision inattendue."),
        "intense": ("L’envie de liberté et de changement est plus forte en ce moment, et ce qui est connu peut soudain paraître étroit.",
                    "Changez les choses peu à peu, sans casser ce qui compte pour vous."),
        "hard": ("Les plans peuvent changer de façon inattendue en ce moment, et cela peut vous troubler.",
                 "Laissez dans votre agenda une marge pour les surprises."),
    },
    "Neptune": {
        "easy": ("Votre imagination et votre attention aux autres sont plus fortes en ce moment.",
                 "C’est un bon moment pour la création, la musique ou pour aider quelqu’un."),
        "intense": ("Votre sensibilité est plus grande que d’habitude en ce moment, et la ligne entre le rêve et la réalité devient fine.",
                    "Gardez quelque chose de concret à côté de vos rêves : une liste de tâches ou un plan."),
        "hard": ("Il est plus facile en ce moment de se tromper ou de laisser passer un détail, et vous avez peut-être moins d’énergie.",
                 "Relisez deux fois les documents et les accords importants."),
    },
    "Pluto": {
        "easy": ("Il est plus facile en ce moment d’aller à la racine des choses et de changer ce qui le demandait depuis longtemps.",
                 "C’est un bon moment pour vous défaire de ce qui ne sert plus : des objets, des habitudes ou des tâches."),
        "intense": ("Vos sentiments sont plus profonds et plus forts en ce moment, et vous voulez tout garder sous contrôle.",
                    "Remarquez où le contrôle aide et où il ne fait que vous user."),
        "hard": ("Des questions de pouvoir et de contrôle peuvent s’allumer en ce moment, en vous ou autour de vous.",
                 "Lâchez ce que vous ne pouvez vraiment pas changer."),
    },
    "Ascendant": {
        "easy": ("Les rencontres et les situations nouvelles se passent mieux en ce moment, et les premières impressions sont bonnes.",
                 "C’est un bon moment pour faire connaissance, passer un entretien ou renouveler votre allure."),
        "intense": ("On vous remarque davantage en ce moment, et votre façon de vous présenter compte plus.",
                    "Prenez soin de votre corps : le sommeil, le mouvement et les repas agissent sur votre état plus que d’habitude."),
        "hard": ("Les autres ou les circonstances peuvent exercer une pression en ce moment, et vous voulez peut-être vous défendre.",
                 "Ne prenez pas chaque remarque pour vous."),
    },
    "Medium_Coeli": {
        "easy": ("Vos efforts au travail et vers vos buts se remarquent davantage en ce moment, et les choses avancent plus facilement.",
                 "C’est un bon moment pour montrer vos résultats ou viser le but suivant."),
        "intense": ("Beaucoup d’attention se porte en ce moment sur vos buts et sur ce que vous faites dans la vie.",
                    "Décidez quel but compte le plus maintenant."),
        "hard": ("Des obstacles ou les exigences des autres peuvent se présenter en ce moment sur le chemin de vos buts.",
                 "Ne renoncez pas au but : cherchez un autre chemin vers lui."),
    },
}

QUIET = ("Ces jours-ci, aucune influence extérieure forte ne pèse sur vous.",
         "C’est un bon moment pour vivre à votre rythme et finir ce qui est commencé.")

MOOD_HOUSE = {
    1: "Aujourd’hui, vous pensez davantage à vous : comment vous allez, votre allure, vos envies.",
    2: "Aujourd’hui, votre attention va vers l’argent, vos affaires et le sentiment de stabilité.",
    3: "Aujourd’hui est un jour de conversations, de messages, de nouvelles et de petits trajets.",
    4: "Aujourd’hui, le foyer, le calme et les proches vous attirent.",
    5: "Aujourd’hui, vous voulez de la joie, de la création et des choses simplement amusantes.",
    6: "Aujourd’hui, les tâches quotidiennes, l’ordre et le soin de la santé vous réussissent.",
    7: "Aujourd’hui, les autres passent au premier plan : les conversations en tête-à-tête et ce que l’on fait à deux.",
    8: "Aujourd’hui, les sentiments sont plus profonds, et des questions d’argent partagé ou de confiance peuvent se poser.",
    9: "Aujourd’hui, vous voulez un regard plus large : lire, apprendre, penser à un voyage.",
    10: "Aujourd’hui, votre attention va au travail, aux obligations et à la façon dont on vous voit.",
    11: "Aujourd’hui, il est bon de voir des amis et des esprits proches, et de penser à l’avenir.",
    12: "Aujourd’hui, il est bon de ralentir : rester un peu au calme, vous reposer et vous écouter.",
}

# sans heure de naissance : l’humeur selon le signe de la Lune
MOOD_SIGN = {
    "Ari": "Aujourd’hui, l’humeur est impulsive : vous voulez agir vite et commencer du nouveau.",
    "Tau": "Aujourd’hui, l’humeur est sereine : vous voulez du confort, de la bonne cuisine et aucune hâte.",
    "Gem": "Aujourd’hui, l’humeur est vive : les conversations, les nouvelles et les impressions fraîches vous attirent.",
    "Can": "Aujourd’hui, l’humeur est tendre : vous voulez de la chaleur, un foyer et du soin.",
    "Leo": "Aujourd’hui, l’humeur est lumineuse : vous voulez de la joie, de l’attention et de la création.",
    "Vir": "Aujourd’hui, l’humeur est pratique : l’ordre et les petites tâches vous réussissent.",
    "Lib": "Aujourd’hui, l’humeur est aimable : vous voulez de l’harmonie et une bonne compagnie.",
    "Sco": "Aujourd’hui, l’humeur est profonde : les sentiments sont plus forts, et vous voulez de la sincérité.",
    "Sag": "Aujourd’hui, l’humeur est légère : la nouveauté, l’apprentissage et les grands espaces vous attirent.",
    "Cap": "Aujourd’hui, l’humeur est à la concentration : les tâches sérieuses et les plans vous réussissent.",
    "Aqu": "Aujourd’hui, l’humeur est libre : vous voulez de l’insolite et des gens qui pensent comme vous.",
    "Pis": "Aujourd’hui, l’humeur est rêveuse : votre sensibilité est plus grande, et il vous faut du repos.",
}

PACE = {
    "Mercury": "C’est un bon moment pour revoir, relire et finir ce qui est commencé ; faites plus attention aux messages et aux accords.",
    "Venus": "C’est un bon moment pour repenser ce que vous appréciez dans les relations et les dépenses ; réfléchissez bien aux gros achats.",
    "Mars": "Mieux vaut mettre votre énergie dans ce qui est en attente que dans du nouveau ; la hâte rapporte moins que d’habitude.",
}
PACE_NONE = "Peu de choses freinent en ce moment les projets nouveaux, les conversations ou les achats."

WHY_MAIN = "Le transit le plus exact aujourd’hui : {title}, orbe {orb}°."
WHY_QUIET = "Aujourd’hui, de Mars à Pluton, aucune planète ne forme d’aspect à votre thème avec un orbe allant jusqu’à 3°."
WHY_MOON_HOUSE = "La Lune est aujourd’hui (midi, temps universel) dans votre maison {nth}, {sign}."
WHY_MOON_SIGN = "La Lune est aujourd’hui (midi, temps universel) {sign} ; sans heure de naissance, il n’y a pas de maisons."
WHY_RETRO = "Rétrogrades aujourd’hui : {names}."
WHY_RETRO_NONE = "Mercure, Vénus et Mars avancent aujourd’hui en mouvement direct."

# le lien vers « Votre mois » — quand cette étape sera traduite (étape 5)
MORE = "La suite, jour par jour, est à l’étape « Votre mois »."
MORE_LINK = "« Votre mois »"
