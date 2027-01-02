"""Textes français de la version gratuite (02.01.2027) : les cartes cadenas et ce qu’ajoute le rapport complet. L’application
écrit toujours texts_access (en ukrainien) ; i18n traduit ces phrases à l’affichage et dans le PDF, comme texts_app_fr.UI.
Clés : les phrases ukrainiennes elles-mêmes ; {n} — le nombre de lectures cachées (le français ne le répète pas)."""
import texts_access as T

_PERIODS = ("Le rapport complet explique ce que chacune de ces périodes veut dire pour vous et qu’en faire, avec des pas pratiques.")
_ASPECTS = "Le rapport complet explique ce que chacun de ces aspects veut dire pour vous et qu’en faire, avec des conseils."

UI = {
    T.TRANSITS_TEASER: ("Vous voyez quelles planètes touchent votre thème et quand : les graphiques de l’année, les dates et les jours "
                        "exacts. Ce que chaque période veut dire, avec des conseils pour en profiter, se trouve dans le rapport complet. Le "
                        "premier aspect de « Le ciel à la date choisie » est ouvert en entier, à titre d’exemple."),
    T.LOCK_TAB["transits"][0]: "Transits : la lecture complète",
    T.LOCK_TAB["transits"][1]: ("Ce que le ciel apporte à votre thème à la date choisie et dans les 12 prochains mois : ce que chaque période "
                                "veut dire, quelle maison elle touche, le rythme des passages et des pas pratiques."),
    T.LOCK_TAB["solar"][0]: "Révolution solaire : dans le rapport complet",
    T.LOCK_TAB["solar"][1]: ("Le thème de votre année, d’un anniversaire au suivant : le ton de l’année, les domaines principaux, le centre "
                             "affectif et le lien de l’année avec votre thème natal."),
    T.LOCK_TAB["synastry"][0]: "Compatibilité : dans le rapport complet",
    T.LOCK_TAB["synastry"][1]: ("Deux thèmes côte à côte : la force du lien, ce que chaque personne apporte à l’autre, les liens entre les "
                                "planètes, les maisons de chaque thème dans l’autre et le thème composite, celui du couple comme un tout."),
    T.MINOR_TEASER: "Vous voyez quels quintiles et semi-sextiles il y a dans votre thème.",
    T.FREE_PDF_TITLE: "Ce qu’ajoute le rapport complet",
    T.FREE_PDF_TEXT: ("Dans ce rapport, la lecture de votre thème est presque entière. Le rapport complet ajoute le sens de vos quintiles et "
                      "semi-sextiles, les transits, la révolution solaire et la compatibilité avec une autre personne."),
}
for _word in ("тлумачення", "тлумачень"):
    UI[T.LOCK_TRANSITS_MORE.replace("{n}", "{n} " + _word)] = _PERIODS
    UI[T.LOCK_MINOR.replace("{n}", "{n} " + _word)] = _ASPECTS
