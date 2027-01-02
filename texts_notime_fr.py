"""Textes du thème sans heure de naissance en français (étape 4 de la version française, partie 10, 02.01.2027).
Clés — comme dans texts_notime et texts_notime_es. « vous », sans accord de genre ; guillemets « … »."""

BANNER = ("Votre heure exacte de naissance n’est pas connue : vous ne trouverez donc ici que ce qui reste vrai à toute heure {span}. Les "
          "degrés et les orbes des lignes de position sont ceux de {mid}.")
SPAN_RANGE = "du {date} entre {start} et {end}"
SPAN_DAY = "du {date}"
SPAN_BEFORE = "du {date} avant {time}"
SPAN_AFTER = "du {date} après {time}"
MID_NOON = "midi"
MID_AT = "{time}"
MONTHS = ["janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août", "septembre", "octobre", "novembre", "décembre"]

PLANETS_TITLE = "Planètes en signes"
PLANETS_NOTE = ("Sans heure de naissance, les maisons ne sont pas connues : il n’y a donc ici que les signes et les aspects qui tiennent toute "
                "la journée.")

# --- à la place de l’Ascendant
ASC_TITLE = "Ascendant : il faut l’heure de naissance"
ASC_TEXT = ("L’Ascendant est le signe qui se levait à l’est au moment de votre naissance. Il montre comment vous allez à la rencontre du monde. "
            "Les maisons se comptent aussi à partir de lui : sans lui, on ne peut donc pas voir dans quels domaines de la vie agit chaque "
            "planète. En un seul jour, les douze signes se lèvent à l’est, un toutes les deux heures en moyenne. C’est pourquoi l’Ascendant ne "
            "peut pas se calculer sans l’heure de naissance, et toute supposition serait ici une invention, pas votre thème.")
ASC_STEP_LABEL = "Heure de naissance"
ASC_STEP = ("cherchez-la dans votre acte de naissance ou les registres de la maternité, ou demandez aux plus âgés de la famille. Même « tôt le "
            "matin » ou « après le déjeuner » aide. Quand vous aurez l’heure, écrivez-la dans « ✏️ », et l’Ascendant et les maisons "
            "apparaîtront dans votre lecture.")

# --- une planète qui a changé de signe ce jour-là
TWO_TITLE = "{name} {sign1} ou {sign2}"
TWO_TEXT = ("Ce jour-là, {the_name} change de signe à {time}, heure locale : {from_sign} avant, {to_sign} après. Pour une naissance avant cette "
            "heure, votre {name} est {sign1} ; pour une naissance après, {sign2}. Voici donc les deux descriptions. Peut-être vous "
            "reconnaîtrez-vous mieux dans l’une d’elles, et c’est aussi un indice.")
IF_SIGN = "Si votre {name} est {sign}."
WHY_TWO = "{name} : le signe change à {time}, {from_sign} avant, {to_sign} après"
RULE_TWO = ("le signe de la planète n’est pas le même au début et à la fin de la journée ; le moment du changement vient des positions de la "
            "bibliothèque, à la minute près")
RULE_ASC = "l’Ascendant et les maisons se calculent à partir de l’heure locale de naissance ; sans elle, il n’y en a pas"

# une planète lente : la note habituelle renvoie à sa maison, et ici il n’y a pas de maisons
GENERATIONAL_NOTE = "Cette planète passe beaucoup de temps dans un même signe : le signe décrit donc votre génération plus que vous."

# --- à la place des maisons
HOUSES_TITLE = "Maisons : il faut l’heure de naissance"
HOUSES_TEXT = ("Les maisons montrent dans quels domaines de la vie agit chaque planète : le travail, le foyer, les relations, l’argent, la "
               "santé. Elles se comptent à partir de l’Ascendant, qui parcourt les douze signes en un jour. C’est pourquoi, sans l’heure de "
               "naissance, les maisons ne peuvent pas se calculer. Les signes des planètes, les éléments et les aspects ne dépendent presque "
               "pas de l’heure : vous les trouverez aux étapes « Planètes en signes » et « Les aspects les plus exacts ».")
PLANETS_QUOTED = "« Planètes en signes »"
ASPECTS_QUOTED = "« Les aspects les plus exacts »"
RULE_HOUSES = "les maisons se comptent à partir de l’Ascendant, qui dépend de l’heure de naissance"

# --- « Bases du thème »
BASE_NOTE = ("Sans heure de naissance, les traits qui dépendent des maisons et des angles du thème ne figurent pas ici : les planètes sur les "
             "angles, le maître du thème, les stelliums en maison et les hémisphères.")
BASE_PHASE = ("La phase de la Lune n’a pas pu être établie non plus, car elle change ce jour-là à {time} : avant, c’est {before}, et après, "
              "{after}.")
PHASE_SHORT = ["la nouvelle lune", "un jeune croissant", "le premier quartier", "une lune gibbeuse", "la pleine lune",
               "une lune juste après la pleine", "le dernier quartier", "une lune balsamique"]

# --- « Équilibre des éléments », quand le signe d’une planète dépend de l’heure
BALANCE_NOTE = ("Un changement de signe a lieu ce jour-là ({name}) : les éléments dépendent donc aussi de l’heure. Il n’y a ici que les "
                "conclusions valables pour les deux signes ; les cartes des éléments ne sont pas montrées, car il faudrait choisir l’un des "
                "signes.")
