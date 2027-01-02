"""« Calendrier des rétrogrades » en français (02.01.2027) : mêmes noms que texts_retro, même structure, mêmes faits. Ce
que le site public dit déjà en français (rythme, « Un bon moment pour : », la zone d’ombre, les lignes des stations) vient
de texts_seo_fr : le site et l’application disent la même chose avec les mêmes mots."""
import texts_seo_fr as S

TITLE = "Calendrier des rétrogrades"
LEAD = ("Quand une planète est rétrograde, elle semble reculer, vue de la Terre. Voici toutes les rétrogradations des 12 mois à partir de "
        "la date choisie, avec la zone d’ombre avant et après chacune. Vous voyez aussi quelles maisons de votre thème elles touchent.")
OVERVIEW_LABEL = "Calendrier de 12 mois"
DAY_LABEL = "À partir du"
DAY_HELP = "Le calendrier montre 12 mois à partir de ce jour."

NAME = dict(S.RETRO_NAME)
GEN = dict(S.RETRO_NAME)
PRONOUN = {}
RETRO_ADJ = {}

FREQ = dict(S.RETRO_FREQ)

# Ce qui se remarque le plus près d’une station
THEMES = {"Mercury": "les conversations, les démarches et les projets",
          "Venus": "les relations, l’argent et les goûts",
          "Mars": "l’énergie, les désirs et les disputes",
          "Jupiter": "les études, les convictions et les grands projets",
          "Saturn": "les obligations, les limites et le travail de longue haleine",
          "Uranus": "l’envie de changement et de liberté",
          "Neptune": "les rêves, l’inspiration et les désillusions",
          "Pluto": "le pouvoir, le contrôle et les changements profonds"}

GOOD = dict(S.RETRO_GOOD)
CAREFUL = dict(S.RETRO_CAREFUL)
SAME_ADVICE = "Ce qui réussit et ce qui demande de la prudence : comme pour la rétrogradation du {date}."
GOOD_LABEL = S.RETRO_GOOD_LABEL
CAREFUL_LABEL = S.RETRO_CAREFUL_LABEL

SR_TODAY = ("Aujourd’hui, {name} devient rétrograde. Près d’une station, la planète avance plus lentement que jamais : {themes} se font "
            "donc sentir plus fort.")
SR_SOON = ("Le {date}, {name} devient rétrograde. Près d’une station, la planète avance plus lentement que jamais : {themes} se font "
           "donc sentir plus fort.")
SD_TODAY = ("Aujourd’hui, {name} reprend sa marche directe. Près d’une station, ce qui était bloqué peut commencer à bouger, même s’il est "
            "encore tôt pour se presser.")
SD_SOON = ("Le {date}, {name} reprend sa marche directe. Près d’une station, ce qui était bloqué peut commencer à bouger, même s’il est "
           "encore tôt pour se presser.")

HOUSE_ONE = "Dans votre thème, c’est la maison {h} : {topic}."
HOUSE_MANY = "Dans votre thème, ce sont les maisons {houses} : {topics}."

PRE = ("L’ombre d’avant : {name} parcourt déjà les degrés sur lesquels la planète reviendra ensuite. Ce qui apparaît ces semaines-là "
       "reviendra sans doute ; mieux vaut donc ne pas hâter les décisions définitives.")
POST = ("L’ombre d’après : {name} avance de nouveau, mais sur le même tronçon. C’est le moment de terminer et de consolider ce que vous "
        "avez revu.")

NOW_HEAD = "Rétrogrades en ce moment"
UNTIL = "{name} : jusqu’au {date}."
NONE_NOW = "En ce moment, aucune planète de Mercure à Saturne n’est rétrograde."
SIDEBAR_SUB = "de Mercure à Saturne"
MORE = ("Les autres planètes, la zone d’ombre avant et après une rétrogradation et les dates de l’année se trouvent dans une étape à "
        "part : « Calendrier des rétrogrades ».")
MORE_NO_CHART = ("Les autres planètes, la zone d’ombre avant et après une rétrogradation et les dates de l’année se trouvent dans un "
                 "calendrier à part. Il apparaît dans votre parcours quand vous calculez votre thème.")
MORE_LINK = "« Calendrier des rétrogrades »"
NOTE = ("Les jours suivent l’heure de votre ordinateur, d’après le moment exact de la station calculé par la bibliothèque. Le mouvement "
        "rétrograde est apparent : vue de la Terre, la planète semble reculer.")

TIMELINE_TITLE = "12 mois sur une seule bande"
LEGEND = [("pre", "ombre d’avant"), ("retro", "mouvement rétrograde"), ("post", "ombre d’après")]
TODAY_MARK = "date choisie"
STATIONS = "stations"
CYCLES_TITLE = "Chaque rétrogradation en détail"
NOW_TITLE = "À la date choisie"
GO_HINT = "Ouvrir la description de ce cycle."
NOW_NONE = "À la date choisie, aucune planète n’est rétrograde ni dans sa zone d’ombre."
STATE = {"pre": "dans l’ombre d’avant (jusqu’au {date})", "retro": "rétrograde (jusqu’au {date})",
         "post": "dans l’ombre d’après (jusqu’au {date})"}
STATE_FEM = {}
CYCLE_TITLE = "{name} : {sr} — {sd}"
ROW_PRE = S.RETRO_ROW_PRE + " : {date} · {pos}"
ROW_SR = S.RETRO_ROW_SR + " : {date}, {time} · {pos}"
ROW_SD = S.RETRO_ROW_SD + " : {date}, {time} · {pos}"
ROW_POST = S.RETRO_ROW_POST + " : {date} · {pos}"
SHADOW_ABOUT = S.RETRO_SHADOW_ABOUT
PAGE_NOTE = ("Les stations sont le moment exact calculé par la bibliothèque, à l’heure de votre ordinateur. Les dates de la zone d’ombre "
             "viennent des positions de la bibliothèque à midi UTC, un jour sur deux, à un jour près.")
PAST = "passé"
FRAGMENT_TABLES = ["NAME", "GEN", "PRONOUN", "RETRO_ADJ", "THEMES", "GOOD", "CAREFUL", "STATE", "STATE_FEM",
                   "LEGEND"]
