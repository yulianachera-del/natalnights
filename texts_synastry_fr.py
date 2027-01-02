"""Textes français de « Compatibilité » (synastrie et thème composite), 02.01.2027. Logique — fr_synastry.py.

Mêmes clés et mêmes variantes que texts_synastry.py et texts_synastry_es.py. Le ton est celui de tout le projet : un
appui et une invitation douce à observer, sans verdict ; un aspect tendu n’est pas une « mauvaise compatibilité »,
mais l’endroit où la relation apprend et grandit.

Comment on nomme les personnes (sans genre) :
- qui lit — « vous » ; les deux — « vous deux », « entre vous », « ensemble » ; jamais « tous les deux », « l’un l’autre » ;
- l’autre personne — par le nom du thème ({other} : « Emma ») ou « cette personne » ; {de_other} — « d’Emma » / « de
  cette personne » ; jamais « il » ni « elle » pour un prénom : « à ses côtés », « lui », « le thème {de_other} » ;
- quand peu importe qui est qui — « l’une des personnes … l’autre ».
"""

SYNASTRY_TITLE = "Compatibilité"
SYNASTRY_SUMMARY = ("La synastrie compare deux thèmes de naissance : comment les planètes d’une personne résonnent avec celles de "
                    "l’autre, et dans quels domaines de la vie de chacune elles entrent. Ce n’est ni une prévision ni un verdict sur "
                    "la relation : le thème montre ce qui coule facilement entre vous, et ce qui demande de l’attention et des "
                    "accords. Cela vaut pour tout lien : couple, amitié, famille, collègues.")

# --- Vue d’ensemble ------------------------------------------------------------------------------------------
OVERVIEW_TITLE = "Vue d’ensemble"
OVERVIEW_INTRO = "En bref : le score selon la méthode de Ciro Discepolo, et la façon dont vos éléments se complètent."
SCORE_TITLE = "Score de compatibilité : {score}"
SCORE_TEXT = ("L’astrologue italien Ciro Discepolo a proposé de compter quelques liens classiques entre deux thèmes : le Soleil et "
              "la Lune, le Soleil et l’Ascendant, Vénus et Mars, et des signes solaires de la même croix. Plus ces liens sont "
              "nombreux, plus le score est élevé et plus les deux thèmes résonnent fort. Sur cette échelle, il y a entre vos thèmes "
              "{level}. Discepolo lui-même nommait ces niveaux « minimal », « moyen », « important », « très important » et "
              "« exceptionnel » : ils décrivent la force du lien astrologique, et non le bonheur de la relation. Le score ne compte "
              "que quelques liens ; le reste se lit aux étapes suivantes : « Liens entre vos planètes » et les maisons de chaque "
              "personne.")
SCORE_LEVEL = {"Minimal": "un lien faible", "Medium": "un lien modéré", "Important": "un lien notable",
               "Very Important": "un lien fort", "Exceptional": "un lien très fort",
               "Rare Exceptional": "un lien exceptionnellement fort"}
SCORE_RULE = {
    "destiny_sign": "Les deux signes solaires sont de la même croix : ils agissent dans la vie d’une façon semblable (+{points})",
    "sun_sun_major": "Le Soleil et le Soleil en aspect : vos buts de vie résonnent nettement (+{points})",
    "sun_sun_minor": "Le Soleil et le Soleil dans un aspect plus doux (+{points})",
    "sun_moon_conjunction": "Le Soleil d’une personne rejoint la Lune de l’autre : un signe classique de proximité (+{points})",
    "sun_moon_other": "Le Soleil d’une personne forme un aspect avec la Lune de l’autre (+{points})",
    "sun_ascendant": "Le Soleil d’une personne forme un aspect avec l’Ascendant de l’autre (+{points})",
    "moon_ascendant": "La Lune d’une personne forme un aspect avec l’Ascendant de l’autre (+{points})",
    "venus_mars": "Vénus et Mars en aspect : une attirance mutuelle (+{points})",
}
SCORE_NONE = "Aucun des liens classiques de cette méthode ne s’est formé entre vos thèmes (0 point)."
SCORE_RANGE = ("Sans heure de naissance, le score dépend de l’heure : selon elle, il va de {low} à {high} ; celui donné ici vaut "
               "pour le milieu de la plage possible.")

ELEMENTS_TITLE = "Éléments : comment ils se complètent"
ELEMENTS_LINE = "Vous : {a}. {Other} : {b}."
ELEMENT_WORD = {"вогонь": "feu", "земля": "terre", "повітря": "air", "вода": "eau"}
ELEMENT_SHARE = {
    "вогонь": "Les deux thèmes ont beaucoup de feu : vous vous enthousiasmez vite pour une idée et passez à l’action, et il est "
              "utile de convenir de pauses pour ne pas vous presser mutuellement.",
    "земля": "Les deux thèmes ont beaucoup de terre : il vous est facile de bâtir un quotidien et des projets communs, et un peu "
             "de spontanéité fait du bien à la relation.",
    "повітря": "Les deux thèmes ont beaucoup d’air : vous pouvez parler pendant des heures ; pensez aussi aux sentiments et au "
               "contact physique.",
    "вода": "Les deux thèmes ont beaucoup d’eau : vous vous ressentez en profondeur, et mettre des mots sur les sentiments évite "
            "que les humeurs s’accumulent en silence.",
}
ELEMENT_GIVE = {
    "вогонь": "{More} plus de feu que {less}. La personne qui en a le plus apporte à la relation passion et courage ; celle qui en a "
              "moins apprend à l’autre à faire une pause et à agir avec prudence.",
    "земля": "{More} plus de terre que {less}. La personne qui en a le plus donne à la relation un sol et du sens pratique ; celle qui "
             "en a moins apporte de la légèreté et des idées neuves.",
    "повітря": "{More} plus d’air que {less}. La personne qui en a le plus aide à mettre les choses en mots et à voir une situation de "
               "l’extérieur ; celle qui en a moins ramène la conversation aux sentiments et aux actes.",
    "вода": "{More} plus d’eau que {less}. La personne qui en a le plus apporte sensibilité et chaleur ; celle qui en a moins, du calme "
            "et de la clarté quand les émotions montent.",
}
ELEMENTS_EVEN = ("Vos éléments sont répartis de façon semblable, sans contraste marqué : vos rythmes s’accordent naturellement. Vos "
                 "différences se voient mieux aux étapes suivantes, dans les liens entre vos planètes et dans les maisons.")
YOU_HAVE, OTHER_HAS = "Vous avez", "{Other} a"           # « Vous avez plus de feu qu’Emma »
YOU_LESS, OTHER_LESS = "vous", "{other}"

# --- Aspects entre les thèmes --------------------------------------------------------------------------------
ASPECTS_TITLE = "Liens entre vos planètes"
ASPECTS_INTRO = ("Les aspects entre les planètes des deux thèmes : d’abord ceux qui comptent le plus dans une relation proche (le "
                 "Soleil, la Lune, Vénus, Mars et l’Ascendant), puis les autres, et dans chaque groupe du plus exact au moins exact. "
                 "Les aspects harmonieux montrent ce qui coule facilement ; les aspects tendus, ce que vous vous apprenez "
                 "mutuellement, et c’est souvent là qu’une relation grandit le plus.")
ASPECTS_NONE = "Il n’y a pas d’aspects serrés entre les planètes personnelles de vos thèmes."
ASPECTS_NONE_HOUSES = ("Il n’y a pas d’aspects serrés entre les planètes personnelles de vos thèmes. La relation se lit plutôt par les "
                       "maisons, aux étapes « {theirs} » et « {yours} ».")
ASPECT_WHO = "Vous avez {a} ; {other} a {b}."
ASPECT_TITLE = "{a} (vous) → {b} ({other}) : {aspect}"
ORB = "Orbe {orb}°."
OUTER_TEXT = {
    "Uranus": {
        "conj": "L’Uranus d’une personne rencontre un point personnel de l’autre : cette relation éveille des envies de liberté, de "
                "changement et de décisions soudaines. Cet élan garde la relation vivante, et il est utile de vous laisser "
                "mutuellement de l’espace.",
        "soft": "L’Uranus d’une personne soutient un point personnel de l’autre : vous vous renouvelez mutuellement, vous vous "
                "encouragez à essayer du neuf, sans pression.",
        "hard": "L’Uranus d’une personne met en tension un point personnel de l’autre : les choses peuvent devenir imprévisibles, et la "
                "stabilité demande un accord. Dire honnêtement de combien de liberté chaque personne a besoin aide beaucoup.",
    },
    "Neptune": {
        "conj": "Le Neptune d’une personne rencontre un point personnel de l’autre : il y a entre vous beaucoup de tendresse, de rêve et "
                "de compassion. De temps en temps, confrontez les rêves aux faits pour ne pas vous idéaliser.",
        "soft": "Le Neptune d’une personne soutient un point personnel de l’autre : vous vous percevez avec finesse, et il vous est plus "
                "facile de créer et de rêver ensemble.",
        "hard": "Le Neptune d’une personne met en tension un point personnel de l’autre : il est facile de mal se comprendre ou de "
                "laisser une chose en suspens. Les questions directes et les accords clairs aident.",
    },
    "Pluto": {
        "conj": "Le Pluton d’une personne rencontre un point personnel de l’autre : la relation est profonde et intense, et elle "
                "transforme nettement les deux personnes. L’important est que cette force ne devienne pas du contrôle.",
        "soft": "Le Pluton d’une personne soutient un point personnel de l’autre : ensemble, il vous est plus facile de traverser les "
                "crises et de changer en mieux.",
        "hard": "Le Pluton d’une personne met en tension un point personnel de l’autre : la relation peut amener des luttes de pouvoir "
                "et des émotions fortes. L’égalité dans les décisions et le respect des limites aident.",
    },
}

SYN_POINTS = ["Sun", "Moon", "Mercury", "Venus", "Mars", "Jupiter", "Saturn", "Ascendant"]
SYN_PAIRS = {
    ("Sun", "Sun"): {
        "conj": "Vos Soleils sont en conjonction : vos buts et votre façon de briller se ressemblent, et chaque personne se reconnaît "
                "facilement dans l’autre. Laissez aussi à chacune la place de ses propres réussites.",
        "soft": "Vos Soleils sont en harmonie : vos buts de vie se soutiennent, et cette relation permet à chaque personne de rester "
                "elle-même.",
        "hard": "Vos Soleils sont en tension : chaque personne a son propre cap, et l’envie vient parfois de tirer dans des sens "
                "différents. La relation grandit quand vous respectez le chemin de l’autre au lieu de chercher à convaincre.",
    },
    ("Sun", "Moon"): {
        "conj": "Le Soleil d’une personne rejoint la Lune de l’autre, l’un des liens les plus chaleureux qui soient : une personne "
                "inspire, l’autre donne l’impression d’être chez soi. Vous vous complétez naturellement.",
        "soft": "Le Soleil et la Lune de vos thèmes sont en harmonie : la volonté d’une personne et les sentiments de l’autre se "
                "comprennent facilement, et la vie commune compte donc beaucoup d’accord naturel.",
        "hard": "Le Soleil et la Lune de vos thèmes sont en tension : ce que veut une personne et ce dont l’autre a besoin dans ses "
                "sentiments ne coïncident pas toujours. Demander ce qu’il faut à l’autre en ce moment aide plus que de le deviner.",
    },
    ("Sun", "Mercury"): {
        "conj": "Le Soleil d’une personne rejoint le Mercure de l’autre : l’une des personnes comprend facilement ce qui compte pour "
                "l’autre et sait le mettre en mots. Faire des projets et en parler vous vient sans effort.",
        "soft": "Le Soleil et Mercure de vos thèmes sont en harmonie : les conversations vous inspirent, et vos idées trouvent une "
                "bonne écoute des deux côtés.",
        "hard": "Le Soleil et Mercure de vos thèmes sont en tension : de temps en temps, les mots d’une personne touchent la fierté de "
                "l’autre. Parler du sujet précis, et non de la personne, aide.",
    },
    ("Sun", "Venus"): {
        "conj": "Le Soleil d’une personne rejoint la Vénus de l’autre : il y a entre vous beaucoup de sympathie, de chaleur et "
                "d’admiration. Cette relation donne envie de montrer le meilleur de soi et de prendre soin de la beauté.",
        "soft": "Le Soleil et Vénus de vos thèmes sont en harmonie : le temps passé ensemble est agréable, et l’attention se donne "
                "facilement.",
        "hard": "Le Soleil et Vénus de vos thèmes sont en tension : la sympathie est là, même si les goûts et les attentes peuvent "
                "différer. S’intéresser à ce qui fait plaisir à l’autre aide.",
    },
    ("Sun", "Mars"): {
        "conj": "Le Soleil d’une personne rejoint le Mars de l’autre : beaucoup d’énergie, d’enthousiasme et d’envie d’agir ensemble. "
                "Convenez de qui prend l’initiative et où, pour ne pas entrer en concurrence.",
        "soft": "Le Soleil et Mars de vos thèmes sont en harmonie : vous vous donnez de la détermination et menez bien les affaires "
                "communes.",
        "hard": "Le Soleil et Mars de vos thèmes sont en tension : les disputes pour savoir qui a raison et qui décide s’allument vite. "
                "Diriger l’énergie vers un but commun, un sport ou un projet aide.",
    },
    ("Sun", "Jupiter"): {
        "conj": "Le Soleil d’une personne rejoint le Jupiter de l’autre : l’une des personnes croit en l’autre et l’aide à grandir. Cette "
                "relation apporte plus d’optimisme.",
        "soft": "Le Soleil et Jupiter de vos thèmes sont en harmonie : vous vous traitez avec générosité et, ensemble, vous voyez plus "
                "de possibilités.",
        "hard": "Le Soleil et Jupiter de vos thèmes sont en tension : ensemble, il est facile d’exagérer les promesses, les dépenses ou "
                "les projets. Vérifier ce qui est réaliste aide.",
    },
    ("Sun", "Saturn"): {
        "conj": "Le Soleil d’une personne rejoint le Saturne de l’autre : la relation est sérieuse et fiable, et l’une des personnes "
                "donne une structure à l’autre. L’important est que l’appui ne devienne pas du contrôle.",
        "soft": "Le Soleil et Saturne de vos thèmes sont en harmonie : dans cette relation, il est plus facile de prendre des "
                "responsabilités et de bâtir pour longtemps.",
        "hard": "Le Soleil et Saturne de vos thèmes sont en tension : l’une des personnes peut avoir l’impression qu’on la freine ou "
                "qu’on la critique. Parler franchement des attentes et reconnaître ce qui est réussi aide.",
    },
    ("Sun", "Ascendant"): {
        "conj": "Le Soleil d’une personne est sur l’Ascendant de l’autre : vous vous remarquez aussitôt, et le lien se sent dès la "
                "première rencontre.",
        "soft": "Le Soleil et l’Ascendant de vos thèmes sont en harmonie : vous acceptez facilement vos styles respectifs et formez un "
                "beau duo.",
        "hard": "Le Soleil et l’Ascendant de vos thèmes sont en tension : la façon d’être d’une personne peut sembler à l’autre trop "
                "brusque ou étrangère. Le temps et les expériences communes adoucissent la première impression.",
    },
    ("Moon", "Moon"): {
        "conj": "Vos Lunes sont en conjonction : vos besoins affectifs et votre idée du confort se ressemblent. Dans cette relation, on "
                "se sent à l’aise, comme à la maison.",
        "soft": "Vos Lunes sont en harmonie : vous percevez par intuition l’humeur de l’autre et savez vous consoler.",
        "hard": "Vos Lunes sont en tension : chaque personne a besoin d’autre chose pour se sentir en sécurité. Dire clairement ce qui "
                "vous apaise, vous, aide beaucoup.",
    },
    ("Moon", "Mercury"): {
        "conj": "La Lune d’une personne rejoint le Mercure de l’autre : il est facile de parler des sentiments, et l’une des personnes "
                "aide l’autre à nommer ce qu’elle ressent.",
        "soft": "La Lune et Mercure de vos thèmes sont en harmonie : parler vous apaise, et l’écoute est bonne des deux côtés.",
        "hard": "La Lune et Mercure de vos thèmes sont en tension : la logique d’une personne peut heurter les sentiments de l’autre. "
                "Écouter d’abord et expliquer ensuite aide.",
    },
    ("Moon", "Venus"): {
        "conj": "La Lune d’une personne rejoint la Vénus de l’autre : beaucoup de tendresse, de soin et de chaleur. C’est l’un des liens "
                "les plus doux pour une relation proche.",
        "soft": "La Lune et Vénus de vos thèmes sont en harmonie : il fait bon être ensemble, et prendre soin de l’autre vient "
                "facilement.",
        "hard": "La Lune et Vénus de vos thèmes sont en tension : chaque personne montre l’amour à sa manière. Cherchez à savoir ce que "
                "prendre soin veut dire pour l’autre.",
    },
    ("Moon", "Mars"): {
        "conj": "La Lune d’une personne rejoint le Mars de l’autre : une forte attirance et beaucoup d’émotions. La passion côtoie ici la "
                "vulnérabilité, et la douceur vous aide donc beaucoup.",
        "soft": "La Lune et Mars de vos thèmes sont en harmonie : une personne pousse à agir, l’autre apporte un soutien affectif.",
        "hard": "La Lune et Mars de vos thèmes sont en tension : la brusquerie d’une personne peut toucher les sentiments de l’autre. "
                "Dans une dispute, faire une pause avant de répondre aide.",
    },
    ("Moon", "Jupiter"): {
        "conj": "La Lune d’une personne rejoint le Jupiter de l’autre : dans cette relation, le cœur est plus léger, et l’espoir et la "
                "générosité grandissent.",
        "soft": "La Lune et Jupiter de vos thèmes sont en harmonie : vous vous redonnez courage et sentez l’abondance ensemble.",
        "hard": "La Lune et Jupiter de vos thèmes sont en tension : les attentes affectives peuvent être trop hautes. Convenir de pas "
                "réalistes aide.",
    },
    ("Moon", "Saturn"): {
        "conj": "La Lune d’une personne rejoint le Saturne de l’autre : l’une des personnes donne de la stabilité à l’autre, même si elle "
                "peut paraître réservée dans ses sentiments. Montrez aussi l’affection par des mots.",
        "soft": "La Lune et Saturne de vos thèmes sont en harmonie : la relation est fiable, c’est un appui dans les moments difficiles.",
        "hard": "La Lune et Saturne de vos thèmes sont en tension : l’une des personnes peut avoir l’impression qu’on ne la comprend pas "
                "ou qu’elle doit se retenir. La patience, la gratitude et de simples mots de soutien aident.",
    },
    ("Moon", "Ascendant"): {
        "conj": "La Lune d’une personne est sur l’Ascendant de l’autre : on dirait que vous vous connaissez depuis longtemps, et il est "
                "facile d’être soi, sans masque.",
        "soft": "La Lune et l’Ascendant de vos thèmes sont en harmonie : l’humeur de l’autre se perçoit facilement, sans mots.",
        "hard": "La Lune et l’Ascendant de vos thèmes sont en tension : la conduite d’une personne peut ne pas répondre à ce que l’autre "
                "attend. Demander aide mieux que de conclure sur une première impression.",
    },
    ("Mercury", "Mercury"): {
        "conj": "Vos Mercures sont en conjonction : vous pensez de façon semblable et vous vous comprenez à demi-mot.",
        "soft": "Vos Mercures sont en harmonie : les conversations sont faciles et intéressantes, et vous apprenez et planifiez bien "
                "ensemble.",
        "hard": "Vos Mercures sont en tension : vous pensez et parlez autrement, et les disputes commencent donc par les mots. Demander "
                "ce que l’autre a voulu dire au juste aide.",
    },
    ("Mercury", "Venus"): {
        "conj": "Le Mercure d’une personne rejoint la Vénus de l’autre : vous aimez parler ensemble, et les compliments et les mots "
                "tendres viennent naturellement.",
        "soft": "Mercure et Vénus de vos thèmes sont en harmonie : vous savez vous mettre d’accord avec douceur et respect.",
        "hard": "Mercure et Vénus de vos thèmes sont en tension : les mots d’une personne peuvent paraître froids à l’autre. Mettre de la "
                "chaleur dans le ton, et pas seulement dans le contenu, aide.",
    },
    ("Mercury", "Mars"): {
        "conj": "Le Mercure d’une personne rejoint le Mars de l’autre : les conversations sont vives et les décisions rapides, même si les "
                "discussions peuvent devenir tranchantes.",
        "soft": "Mercure et Mars de vos thèmes sont en harmonie : vous savez transformer les idées en actes.",
        "hard": "Mercure et Mars de vos thèmes sont en tension : les mots tournent facilement à la dispute. Convenir de règles aide : ne "
                "pas couper la parole et ne pas hausser le ton.",
    },
    ("Mercury", "Jupiter"): {
        "conj": "Le Mercure d’une personne rejoint le Jupiter de l’autre : vos conversations élargissent le regard, et chaque personne "
                "apprend beaucoup de l’autre.",
        "soft": "Mercure et Jupiter de vos thèmes sont en harmonie : vous aimez rêver et préparer ensemble des voyages et des études.",
        "hard": "Mercure et Jupiter de vos thèmes sont en tension : une personne voit les détails, l’autre l’ensemble. Réunir les deux "
                "regards aide plus que de discuter pour savoir lequel est le bon.",
    },
    ("Mercury", "Saturn"): {
        "conj": "Le Mercure d’une personne rejoint le Saturne de l’autre : les conversations sont sérieuses et réfléchies, et l’une des "
                "personnes aide l’autre à penser plus clairement.",
        "soft": "Mercure et Saturne de vos thèmes sont en harmonie : vous vous accordez bien sur le concret et tenez parole.",
        "hard": "Mercure et Saturne de vos thèmes sont en tension : l’une des personnes peut avoir l’impression qu’on critique ses idées. "
                "Reconnaître d’abord ce qui a de la valeur, puis parler des points faibles d’un projet, aide.",
    },
    ("Mercury", "Ascendant"): {
        "conj": "Le Mercure d’une personne est sur l’Ascendant de l’autre : l’intérêt est là dès la première conversation.",
        "soft": "Mercure et l’Ascendant de vos thèmes sont en harmonie : parler est facile, et vous trouvez vite des points communs.",
        "hard": "Mercure et l’Ascendant de vos thèmes sont en tension : une façon de parler peut agacer. La patience et l’humour aident.",
    },
    ("Venus", "Venus"): {
        "conj": "Vos Vénus sont en conjonction : vos goûts et vos valeurs se ressemblent, ainsi que votre idée de la beauté et de l’amour.",
        "soft": "Vos Vénus sont en harmonie : vous aimez des choses semblables, et il est facile de se détendre ensemble.",
        "hard": "Vos Vénus sont en tension : vos goûts et vos façons de montrer l’amour diffèrent. Cela peut vous enrichir si vous "
                "regardez la différence avec curiosité.",
    },
    ("Venus", "Mars"): {
        "conj": "La Vénus d’une personne rejoint le Mars de l’autre, un signe classique d’attirance : il y a entre vous beaucoup de "
                "romantisme et de passion.",
        "soft": "Vénus et Mars de vos thèmes sont en harmonie : la tendresse et la passion se marient facilement, et la relation vous fait "
                "du bien.",
        "hard": "Vénus et Mars de vos thèmes sont en tension : l’attirance est forte, même si les désirs et le rythme peuvent ne pas "
                "coïncider. En parler directement, sans se vexer, aide.",
    },
    ("Venus", "Jupiter"): {
        "conj": "La Vénus d’une personne rejoint le Jupiter de l’autre : la relation est généreuse et joyeuse, et être ensemble donne "
                "envie de faire la fête.",
        "soft": "Vénus et Jupiter de vos thèmes sont en harmonie : vous vous donnez chaleur, soutien et bonne humeur.",
        "hard": "Vénus et Jupiter de vos thèmes sont en tension : ensemble, il est facile d’exagérer les dépenses ou les promesses. "
                "Convenir de ce qui suffit aide.",
    },
    ("Venus", "Saturn"): {
        "conj": "La Vénus d’une personne rejoint le Saturne de l’autre : les sentiments sont sérieux et fidèles, et ces liens durent "
                "souvent. N’oubliez ni la légèreté ni les cadeaux sans raison.",
        "soft": "Vénus et Saturne de vos thèmes sont en harmonie : la relation est stable, et la fidélité et la responsabilité viennent "
                "d’elles-mêmes.",
        "hard": "Vénus et Saturne de vos thèmes sont en tension : l’une des personnes peut sentir un manque de chaleur ou d’approbation. "
                "Dire à voix haute ce que vous appréciez chez l’autre aide.",
    },
    ("Venus", "Ascendant"): {
        "conj": "La Vénus d’une personne est sur l’Ascendant de l’autre : l’attirance et la sympathie sont là dès la première rencontre.",
        "soft": "Vénus et l’Ascendant de vos thèmes sont en harmonie : être ensemble est facile et agréable, y compris au milieu des "
                "autres.",
        "hard": "Vénus et l’Ascendant de vos thèmes sont en tension : vos idées du style et des manières diffèrent. Accepter la "
                "différence sans chercher à changer l’autre aide.",
    },
    ("Mars", "Mars"): {
        "conj": "Vos Mars sont en conjonction : votre tempérament et votre rythme se ressemblent. Cette relation a beaucoup d’énergie, et "
                "les disputes peuvent monter vite.",
        "soft": "Vos Mars sont en harmonie : vous travaillez bien en équipe et soutenez la détermination de l’autre.",
        "hard": "Vos Mars sont en tension : chaque personne a l’habitude de faire à sa manière, et la rivalité vient facilement. Partager "
                "les domaines de responsabilité aide.",
    },
    ("Mars", "Jupiter"): {
        "conj": "Le Mars d’une personne rejoint le Jupiter de l’autre : ensemble, vous avez envie de voir grand, de voyager et de prendre "
                "des risques.",
        "soft": "Mars et Jupiter de vos thèmes sont en harmonie : vous vous inspirez des pas audacieux et réussis.",
        "hard": "Mars et Jupiter de vos thèmes sont en tension : ensemble, il est facile de surestimer ses forces. Un plan et une marge de "
                "temps aident.",
    },
    ("Mars", "Saturn"): {
        "conj": "Le Mars d’une personne rejoint le Saturne de l’autre : une personne veut agir, l’autre freine et vérifie. Ensemble, vous "
                "savez mener un travail long et minutieux.",
        "soft": "Mars et Saturne de vos thèmes sont en harmonie : l’énergie d’une personne et la constance de l’autre s’accordent bien "
                "dans les tâches communes.",
        "hard": "Mars et Saturne de vos thèmes sont en tension : l’une des personnes peut avoir l’impression qu’on la freine, et l’autre, "
                "qu’on la presse. Des accords clairs sur le rythme aident.",
    },
    ("Mars", "Ascendant"): {
        "conj": "Le Mars d’une personne est sur l’Ascendant de l’autre : il y a entre vous beaucoup d’énergie et d’attirance, et l’envie "
                "d’agir ensemble.",
        "soft": "Mars et l’Ascendant de vos thèmes sont en harmonie : vous vous donnez de l’entrain et du courage.",
        "hard": "Mars et l’Ascendant de vos thèmes sont en tension : la poussée d’une personne peut irriter l’autre. Un ton plus doux et "
                "une tâche commune aident.",
    },
    ("Jupiter", "Jupiter"): {
        "conj": "Vos Jupiters sont en conjonction : votre vision de la vie, votre foi et votre idée de la croissance se ressemblent.",
        "soft": "Vos Jupiters sont en harmonie : vous partagez des valeurs et soutenez facilement la croissance de l’autre.",
        "hard": "Vos Jupiters sont en tension : vos visions du monde diffèrent. Cela élargit le regard si vous respectez les convictions "
                "de l’autre.",
    },
    ("Jupiter", "Saturn"): {
        "conj": "Le Jupiter d’une personne rejoint le Saturne de l’autre : une personne élargit l’horizon, l’autre met de l’ordre. "
                "Ensemble, les projets à long terme vous réussissent bien.",
        "soft": "Jupiter et Saturne de vos thèmes sont en harmonie : l’optimisme et le bon sens s’équilibrent.",
        "hard": "Jupiter et Saturne de vos thèmes sont en tension : une personne veut voir grand, l’autre veut de la prudence. Chercher "
                "le juste milieu aide plus que de gagner.",
    },
    ("Jupiter", "Ascendant"): {
        "conj": "Le Jupiter d’une personne est sur l’Ascendant de l’autre : dans cette relation, l’une des personnes se sent plus "
                "confiante et plus joyeuse.",
        "soft": "Jupiter et l’Ascendant de vos thèmes sont en harmonie : vous vous portez chance et vous ouvrez des occasions nouvelles.",
        "hard": "Jupiter et l’Ascendant de vos thèmes sont en tension : les conseils d’une personne peuvent sonner comme une leçon pour "
                "l’autre. Partager son expérience seulement quand on la demande aide.",
    },
    ("Saturn", "Saturn"): {
        "conj": "Vos Saturnes sont en conjonction : votre rapport au devoir et vos leçons de vie se ressemblent.",
        "soft": "Vos Saturnes sont en harmonie : vous comprenez de la même façon la responsabilité et la fiabilité.",
        "hard": "Vos Saturnes sont en tension : vos idées des règles et des obligations diffèrent. En convenir à l’avance aide.",
    },
    ("Saturn", "Ascendant"): {
        "conj": "Le Saturne d’une personne est sur l’Ascendant de l’autre : la relation est sérieuse dès le début, et l’une des personnes "
                "ressent l’autre comme un appui, parfois comme une exigence.",
        "soft": "Saturne et l’Ascendant de vos thèmes sont en harmonie : cette relation donne du calme et de la sécurité.",
        "hard": "Saturne et l’Ascendant de vos thèmes sont en tension : l’une des personnes peut avoir l’impression que l’autre lui pose "
                "des limites. La chaleur, l’humour et moins de jugements aident.",
    },
    ("Ascendant", "Ascendant"): {
        "conj": "Vos Ascendants sont en conjonction : les autres vous perçoivent de façon semblable, et vos débuts se ressemblent.",
        "soft": "Vos Ascendants sont en harmonie : vos manières et vos styles vont bien ensemble.",
        "hard": "Vos Ascendants sont en tension : vous abordez autrement les gens et les situations nouvelles. Y voir un complément aide.",
    },
}

# --- Les maisons ----------------------------------------------------------------------------------------------
HOUSES_THEIRS_TITLE = "{Other} dans vos maisons"
HOUSES_THEIRS_INTRO = ("Les planètes de l’autre personne tombent dans les maisons de votre thème : on voit ainsi quels domaines de votre "
                       "vie elles éveillent. Les maisons dépendent de l’heure exacte de naissance ; il est donc important ici qu’elle "
                       "soit juste.")
HOUSES_YOURS_TITLE = "Vous dans les maisons {de_other}"
HOUSES_YOURS_INTRO = ("Ici, c’est l’inverse : vos planètes dans les maisons du thème de l’autre personne, c’est-à-dire les domaines de sa "
                      "vie que vous éveillez.")
OVERLAY_LINE = "{Planets} {de_other} {verb} dans votre maison {nth}."
OVERLAY_LINE_YOURS = "{Planets} de votre thème {verb} dans la maison {nth} {de_other}."
OVERLAY_ADDS_FIRST = "{Planet} apporte ici {gift}."
OVERLAY_ADDS_NEXT = ("{Planet} y ajoute {gift}.", "{Planet} amène {gift}.", "{Planet} donne {gift}.")
VERB = ("tombe", "tombent")
# Ce que chaque planète apporte : neutre, vaut pour vos planètes comme pour celles de l’autre personne
GIFT = {
    "sun": "de la volonté et l’envie de se montrer", "moon": "des sentiments et un besoin de confort",
    "mercury": "des pensées et des mots", "venus": "du goût et de l’affection", "mars": "de l’énergie et de l’élan",
    "jupiter": "de la foi et un regard large", "saturn": "de l’endurance et du sérieux",
    "uranus": "des idées neuves et un esprit de liberté", "neptune": "de l’imagination et de la sensibilité",
    "pluto": "de la profondeur et la force de changer",
}
OVERLAY_THEIRS = {
    1: "Aux côtés {de_other}, vous vous montrez davantage : cela touche votre image, ce que vous ressentez et ce que vous commencez.",
    2: "{Other} touche votre rapport à l’argent et aux valeurs : à ses côtés, vous regardez autrement ce qui compte pour vous, et vous "
       "gagnerez ou dépenserez peut-être en commun.",
    3: "{Other} anime vos conversations, vos études et vos affaires de tous les jours : à ses côtés, il y a beaucoup d’échanges, de "
       "sorties et d’idées neuves.",
    4: "{Other} touche votre sentiment du foyer et de la famille : à ses côtés, vous cherchez le confort, et le lien peut devenir "
       "presque familial.",
    5: "{Other} éveille votre joie, votre créativité et votre côté romantique : à ses côtés, vient l’envie de jouer, de tomber "
       "sous le charme et de créer.",
    6: "{Other} agit sur votre quotidien, votre travail et votre santé : à ses côtés, vos habitudes et vos tâches de chaque jour "
       "changent.",
    7: "{Other} entre dans votre domaine du couple et des associations : il est naturel de voir en cette personne un lien de couple, une "
       "association ou un miroir important.",
    8: "{Other} touche ce qui est profond : la confiance, l’intimité et les ressources partagées. À ses côtés, les sentiments sont plus "
       "intenses et les changements plus profonds.",
    9: "{Other} élargit votre regard : à ses côtés, vient l’envie d’apprendre, de voyager et de chercher du sens.",
    10: "{Other} agit sur votre carrière et votre réputation : sa présence peut soutenir vos ambitions ou devenir un point de repère.",
    11: "{Other} entre dans vos rêves et votre cercle d’amis : à ses côtés, il est plus facile de voir l’avenir et de trouver des esprits "
        "proches.",
    12: "{Other} touche votre monde intérieur : beaucoup se passe sans mots, et le lien est subtil, parfois difficile à expliquer.",
}
OVERLAY_YOURS = {
    1: "À vos côtés, {other} se montre davantage : vous agissez sur ce que cette personne ressent et sur ce qu’elle commence.",
    2: "Vous touchez le rapport {de_other} à l’argent et aux valeurs : à vos côtés, son regard change sur ce qui compte.",
    3: "Vous animez les conversations, les études et les affaires quotidiennes {de_other} : avec vous, il y a beaucoup d’échanges et "
       "d’idées neuves.",
    4: "Vous touchez le sentiment du foyer et de la famille {de_other} : à vos côtés, on peut se sentir comme à la maison.",
    5: "Vous éveillez la joie, la créativité et le côté romantique {de_other} : à vos côtés, vient l’envie de jouer et de créer.",
    6: "Vous agissez sur le quotidien, le travail et la santé {de_other} : à vos côtés, ses habitudes changent.",
    7: "Vous entrez dans le domaine du couple et des associations {de_other} : il lui est naturel de voir en vous un lien de couple, une "
       "association ou un miroir important.",
    8: "Vous touchez ce qui est profond chez {other} : la confiance, l’intimité et les ressources partagées. À vos côtés, ses sentiments "
       "sont plus intenses.",
    9: "Vous élargissez le regard {de_other} : à vos côtés, vient l’envie d’apprendre, de voyager et de chercher du sens.",
    10: "Vous agissez sur la carrière et la réputation {de_other} : vous pouvez soutenir ses ambitions ou devenir un point de repère.",
    11: "Vous entrez dans les rêves et le cercle d’amis {de_other} : à vos côtés, il lui est plus facile de voir l’avenir.",
    12: "Vous touchez le monde intérieur {de_other} : beaucoup se passe sans mots, et le lien est subtil.",
}
HOUSES_THEIRS_GRID_TITLE = "Planètes {de_other} dans vos maisons"
HOUSES_YOURS_GRID_TITLE = "Vos planètes dans les maisons {de_other}"
HOUSES_NONE = "Aucune des planètes personnelles ne tombe dans les maisons de ce thème."
HOUSES_NONE_NOTIME = {False: "Sans votre heure de naissance, votre thème n’a pas de maisons : on ne peut donc pas savoir dans lesquelles de "
                             "vos maisons tombent les planètes {de_other}.",
                      True: "Sans l’heure de naissance {de_other}, son thème n’a pas de maisons : on ne peut donc pas savoir dans quelles "
                            "maisons de ce thème tombent vos planètes."}
NO_TIME_NOTE = ("{who} : sans heure de naissance, il n’y a ni maisons, ni Ascendant, ni aspects de la Lune ; ils n’entrent donc pas non "
                "plus dans la compatibilité. Ne figurent que les aspects qui tiennent à toute heure de naissance.")
NO_TIME_WHO = {"you": "Votre thème", "both": "Votre thème et celui {de_other}", "other": "Le thème {de_other}"}

# --- Le thème composite : la relation comme un thème à part ----------------------------------------------------
COMPOSITE_TITLE = "Thème composite : votre duo comme un tout"
COMPOSITE_INTRO = ("Le thème composite est un thème à part, celui de la relation elle-même. La bibliothèque prend le point milieu entre les "
                   "mêmes planètes des deux thèmes (par exemple, à mi-chemin entre le Soleil d’un thème et celui de l’autre) et construit "
                   "les maisons de la même façon. La synastrie montre vos influences mutuelles ; le composite montre ce "
                   "que devient la relation elle-même : son but, son climat et son style.")
COMP_UNAVAILABLE = ("Le thème composite de ce duo n’a pas pu être construit : l’un des thèmes correspond à une naissance au-delà du cercle "
                    "polaire, où le système de maisons choisi n’existe pas, et les maisons des deux thèmes ont donc été calculées avec des "
                    "systèmes différents. Les autres étapes de la compatibilité n’en dépendent pas. Pour obtenir le composite, choisissez "
                    "pour les deux thèmes le système « Maisons égales » ou « Signes entiers ».")
COMP_NOTIME = ("Le thème composite ne peut pas se construire si l’heure de naissance de l’une des deux personnes n’est pas connue : "
               "l’Ascendant et les maisons du duo restent inconnus, et le point milieu de la Lune se déplace de plusieurs degrés au cours "
               "de la journée.")
COMPOSITE_WHEEL_NOTE = "Thème composite : chaque planète est à mi-chemin entre la vôtre et celle {de_other}."
COMP_SUN_TITLE = "Le Soleil du duo {sign_loc}, maison {nth}"
COMP_MOON_TITLE = "La Lune du duo {sign_loc}, maison {nth}"
COMP_ASC_TITLE = "L’Ascendant du duo {sign_loc}"
COMP_HOUSE_LINE = "Le Soleil du duo est en maison {nth} du thème composite."
COMP_MOON_HOUSE = "C’est {scene} que vous vous sentez le plus proches."
COUPLE_SCENE = {
    1: "quand vous vous montrez aux autres en duo et commencez quelque chose de nouveau",
    2: "dans ce qui touche à l’argent, aux choses partagées et à ce que vous appréciez",
    3: "dans les conversations, les études et les petits trajets",
    4: "à la maison et en famille",
    5: "dans le jeu, le romantisme, la création et le temps libre",
    6: "dans les tâches de chaque jour et les petits soins",
    7: "dans les accords et les décisions que vous prenez à deux",
    8: "dans l’intimité, la confiance et les ressources partagées",
    9: "dans les voyages, les études et la recherche de sens",
    10: "dans les buts communs et dans ce que vous réalisez aux yeux du monde",
    11: "entre amis, en groupe et dans les projets d’avenir",
    12: "dans ce que vous vivez en silence et sans témoins",
}
COUPLE_STYLE = {
    "Ari": "avec audace et franchise", "Tau": "avec calme et constance", "Gem": "avec légèreté et curiosité",
    "Can": "avec douceur et attention", "Leo": "avec générosité et cœur", "Vir": "avec soin et précision",
    "Lib": "avec tact et sens de la justice", "Sco": "avec intensité et jusqu’au fond des choses",
    "Sag": "avec enthousiasme et largeur de vue", "Cap": "avec sérieux et sens pratique",
    "Aqu": "avec originalité et liberté", "Pis": "avec sensibilité et intuition",
}
COMP_SUN = {
    "Ari": "Le cœur de votre relation est le mouvement et les débuts. Ensemble, vous avez envie d’agir, de vous mesurer et de découvrir ; la "
           "relation reste vivante tant qu’elle a un défi et un but commun.",
    "Tau": "Le cœur de votre relation est la stabilité et le bien-être partagé. Ensemble, vous savez bâtir un foyer, mettre de côté et "
           "goûter les choses simples, et la valeur de la relation est d’être fiable.",
    "Gem": "Le cœur de votre relation est la conversation et la curiosité. Ensemble, vous avez beaucoup à vous dire, à apprendre et à "
           "explorer ; la relation reste vivante tant que les échanges et les impressions nouvelles abondent.",
    "Can": "Le cœur de votre relation est le soin et l’impression d’être chez soi. Ensemble, vous créez un refuge où chaque personne a sa "
           "place ; ce qui vous unit est la proximité affective.",
    "Leo": "Le cœur de votre relation est la joie, la création et la générosité. Ensemble, vous avez envie de briller, de fêter et "
           "d’admirer ; la relation grandit avec la reconnaissance et la chaleur.",
    "Vir": "Le cœur de votre relation est le travail partagé et le soin des détails. Ensemble, vous savez organiser le quotidien, vous "
           "entraider et améliorer ce que vous avez déjà.",
    "Lib": "Le cœur de votre relation est l’association et l’équilibre. Ensemble, vous cherchez l’harmonie, la justice et la beauté ; ce qui "
           "vous unit est l’art de trouver un accord.",
    "Sco": "Le cœur de votre relation est la profondeur et la confiance. Ensemble, vous traversez des expériences fortes et des "
           "changements ; ce qui vous unit est l’honnêteté et l’engagement.",
    "Sag": "Le cœur de votre relation est la recherche de sens et l’aventure. Ensemble, vous avez envie de voyager, d’apprendre et de rêver ; "
           "la relation grandit quand vous partagez un horizon.",
    "Cap": "Le cœur de votre relation est fait de buts communs et de responsabilité. Ensemble, vous bâtissez du durable ; ce qui vous unit est "
           "la fiabilité et le respect des efforts de l’autre.",
    "Aqu": "Le cœur de votre relation est l’amitié et la liberté. Ensemble, il est facile d’être soi et de partager des idées et des amis ; "
           "la relation reste vivante tant que chaque personne a son espace.",
    "Pis": "Le cœur de votre relation est la compassion et un lien subtil. Ensemble, vous vous percevez sans mots et vous rêvez ; ce qui vous "
           "unit est la tendresse et l’acceptation.",
}
COMP_MOON = {
    "Ari": "Dans les sentiments, le duo est rapide et ardent : les émotions s’allument et s’éteignent aussi vite. Ne pas garder rancune et se "
           "réconcilier tôt aide.",
    "Tau": "Dans les sentiments, le duo est calme et stable : il fait bon être ensemble, et les rituels partagés (repas, promenades, contact) "
           "donnent de la sécurité.",
    "Gem": "Dans les sentiments, le duo vit de conversation : les émotions s’allègent quand on en parle. L’important est que les mots ne "
           "remplacent pas le sentiment lui-même.",
    "Can": "Dans les sentiments, le duo a un attachement profond : il vous faut un foyer, du soin et l’impression d’appartenir à un même lieu. "
           "Le tact compte, car les blessures se sentent fort.",
    "Leo": "Dans les sentiments, le duo est chaleureux et généreux : la reconnaissance et l’attention comptent. Les mots de gratitude et les "
           "joies partagées aident.",
    "Vir": "Dans les sentiments, le duo montre l’amour par des actes : une aide, un soin, de petites tâches. Veillez à ce que le soin ne "
           "devienne pas de la critique.",
    "Lib": "Dans les sentiments, le duo cherche la paix et l’harmonie et n’aime pas les disputes. Il est pourtant important de parler de ce "
           "qui gêne, pour que la paix ne reste pas à la surface.",
    "Sco": "Dans les sentiments, le duo est profond et passionné : les émotions sont intenses, et la confiance est l’essentiel. L’ouverture "
           "sans contrôle aide.",
    "Sag": "Dans les sentiments, le duo est optimiste et libre : les voyages, le rire et les impressions nouvelles remontent le moral. "
           "N’évitez pas pour autant les conversations sérieuses.",
    "Cap": "Dans les sentiments, le duo est réservé et fiable : l’affection se montre par la fidélité et la responsabilité. Dites-la plus "
           "souvent à voix haute.",
    "Aqu": "Dans les sentiments, le duo est amical et libre : le respect de l’espace de chaque personne compte. N’oubliez pas la chaleur et la "
           "proximité.",
    "Pis": "Dans les sentiments, le duo est sensible et accordé : l’humeur de l’autre se perçoit sans mots. Il est important de garder des "
           "limites, pour ne pas se dissoudre dans l’autre.",
}
COMP_ASC = {
    "Ari": "De l’extérieur, votre duo paraît énergique et audacieux : ensemble, vous vous lancez vite dans le neuf.",
    "Tau": "De l’extérieur, votre duo paraît calme et fiable : on se sent bien autour de vous.",
    "Gem": "De l’extérieur, votre duo paraît sociable et animé : ensemble, vous rencontrez du monde et engagez facilement la conversation.",
    "Can": "De l’extérieur, votre duo paraît chaleureux et accueillant : même pour les autres, vous avez l’air d’une famille.",
    "Leo": "De l’extérieur, votre duo est lumineux et se remarque : ensemble, vous attirez l’attention et savez faire la fête.",
    "Vir": "De l’extérieur, votre duo paraît organisé et attentif : ensemble, vous aidez volontiers et soignez les détails.",
    "Lib": "De l’extérieur, votre duo paraît harmonieux et séduisant : vous savez être à deux au milieu des autres.",
    "Sco": "De l’extérieur, votre duo paraît profond et un peu mystérieux : vous gardez pour vous beaucoup de ce qui compte.",
    "Sag": "De l’extérieur, votre duo paraît ouvert et joyeux : ensemble, vous partez à l’aventure.",
    "Cap": "De l’extérieur, votre duo paraît sérieux et fiable : on y voit une union solide.",
    "Aqu": "De l’extérieur, votre duo paraît original et libre : ensemble, vous ne ressemblez à personne.",
    "Pis": "De l’extérieur, votre duo paraît doux et romantique : on sent du calme autour de vous.",
}
COMP_HOUSE = {
    1: "Le thème principal est le duo lui-même : la relation vous transforme visiblement, ainsi que la façon dont les autres vous voient.",
    2: "Le duo vit surtout par les ressources partagées : l’argent, les choses, le quotidien et les valeurs communes.",
    3: "Le duo vit surtout par la conversation, les études, les trajets et les échanges de chaque jour.",
    4: "Le duo vit surtout par le foyer et la famille : un logement commun, le confort et les traditions familiales.",
    5: "Le duo vit surtout par la joie : la création, le romantisme, le temps libre et peut-être les enfants.",
    6: "Le duo vit surtout par le quotidien : le travail partagé, les habitudes, l’attention à la santé de l’autre.",
    7: "Le duo vit surtout par l’association elle-même : les accords, l’égalité et les décisions partagées.",
    8: "Le duo vit surtout par la profondeur : la confiance, l’intimité, les finances communes et les changements traversés ensemble.",
    9: "Le duo vit surtout par une vision partagée : les voyages, les études et la recherche de sens.",
    10: "Le duo vit surtout par des buts communs dans le monde : la carrière, la réputation et ce que vous réalisez ensemble.",
    11: "Le duo vit surtout par l’amitié et la communauté : les amis, les esprits proches et les projets d’avenir.",
    12: "Le duo vit surtout vers l’intérieur, en silence : beaucoup de ce qui compte se passe sans témoins ni mots.",
}
COMP_FULL_TITLE = "La maison la plus peuplée du duo : la maison {nth}"
COMP_FULL_LINE = "La maison {nth} du thème composite réunit {planets}."
COMP_PLANET_TITLE = "{planet} du duo {sign_loc}, maison {nth}"
COMP_PLANET_LINE = {
    "Mercury": "Vous parlez et trouvez un accord {style} ; c’est {scene} que vous vous demandez le plus souvent conseil.",
    "Venus": "La tendresse et l’amour du duo s’expriment {style} ; c’est {scene} que l’affection coule le plus facilement.",
    "Mars": "L’énergie commune et les disputes du duo se vivent {style} ; c’est {scene} que l’élan est le plus fort.",
    "Saturn": "Les responsabilités et les leçons du duo se montrent {style} ; c’est {scene} que l’effort demandé est le plus grand.",
}
COMP_SUN_MOON_TITLE = "Le Soleil et la Lune du duo : {aspect}"
COMP_SUN_MOON = {
    "conj": "Le Soleil et la Lune du duo sont en conjonction : le but de la relation et ses sentiments coïncident ; le duo est donc cohérent "
            "et sait facilement ce qu’il veut.",
    "soft": "Le Soleil et la Lune du duo sont en harmonie : ce que vous cherchez ensemble et ce dont vous avez besoin dans vos sentiments se "
            "soutiennent.",
    "hard": "Le Soleil et la Lune du duo sont en tension : les buts communs et les besoins affectifs tirent parfois dans des sens différents. "
            "Faire régulièrement le point sur ce que chaque personne attend de la relation aide.",
}
COMP_CARDS = {"Sun": "Le Soleil du duo", "Moon": "La Lune du duo", "Ascendant": "L’Ascendant du duo"}

# --- Tuiles du résumé de l’étape -------------------------------------------------------------------------------
GLANCE = ("Score de compatibilité", "Liens entre planètes", "Harmonieux / tendus", "Conjonctions")

# --- « Pourquoi ? » --------------------------------------------------------------------------------------------
WHY_ELEMENTS_YOU = "Vos éléments : {line}"
WHY_ELEMENTS_OTHER = "Éléments {de_other} : {line}"
WHY_RULE_ASPECT = ("aspects entre les deux thèmes avec les orbes de la bibliothèque ; Uranus, Neptune et Pluton seulement avec des points "
                   "personnels et à moins de 3°")
WHY_RULE_COMP = "le thème composite se construit avec les points milieux des deux thèmes"
WHY_RULE_HOUSE = "une planète est dans la maison entre les cuspides de laquelle tombe son degré"
WHY_CUSP = "Cuspide de la maison {h} ({owner}) : {cusp}"
WHY_SCORE = "score de compatibilité de Ciro Discepolo (RelationshipScoreFactory de la bibliothèque)"
WHY_YOU, WHY_COMPOSITE = "vous", "composite"
