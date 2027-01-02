"""« Prévisions » en français (02.01.2027) : les mêmes clés que texts_forecasts.py et texts_forecasts_es.py. L’étape « Par où
commencer » énumère les six prévisions, avec une ligne sur la question à laquelle chacune répond ; les noms des étapes sont
ceux du parcours en français."""
import texts_month_fr as TMS
import texts_year_fr as TYS

TITLE = "Prévisions"
OVERVIEW = "Par où commencer"
LEAD = ("Six façons de regarder vers l’avenir. Toutes calculent le ciel pour votre thème, et chacune répond à une question différente.")
START = (f"Pour une première visite, commencez par « {TMS.TITLE} » : les 30 prochains jours, un par un. « {TYS.TITLE} » vous donne la vue "
         "d’ensemble de l’année. Les autres prévisions complètent ces deux-là quand vous voulez aller plus loin.")
START_KIND = "month"
PICK_LABEL = "Prévision"
PICK_HINT = "Choisissez une prévision"
PICK_HELP = "Choisissez une prévision : sa première étape s’ouvrira, et ses parties apparaîtront en dessous."
OPEN = "Ouvrir"

TAGLINE = {
    "transits": "quelles longues influences des planètes lentes agissent en ce moment, et quand elles sont les plus fortes",
    "month": "ce qu’apportent les 30 prochains jours, un par un",
    "retro": "quand les planètes sont rétrogrades, et ce qu’il vaut mieux revoir que commencer ces jours-là",
    "solar": "le ton de l’année, d’un anniversaire au suivant",
    "year": "l’essentiel de chaque mois de l’année, en bref et sans détails superflus",
    "progressions": "comment vos sentiments et vos besoins changent lentement au fil des années",
}
LOCKED = "dans le rapport complet"
NO_TIME = "non disponible sans l’heure de naissance"

FRAGMENT_TABLES = ("TITLE", "OVERVIEW", "PICK_LABEL", "PICK_HINT", "OPEN", "TAGLINE", "LOCKED", "NO_TIME")

TOC_LABEL = "Dans cette étape"
ORDER = ["month", "transits", "retro", "solar", "year", "progressions"]     # comme dans le parcours en français
