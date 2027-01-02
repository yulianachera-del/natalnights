"""Politique de confidentialité et conditions d’utilisation en français pour les pages /fr/ (01.01.2027, етап 1
французької версії). Зміст той самий, що в legal.py, legal_en.py і legal_es.py; якщо змінюєте legal.py, змініть і цей
файл. Розділи про рекламу й статистику — так само лише тоді, коли їх справді ввімкнено (ads.enabled(), stats.enabled()).
"""
import ads
import brand
import legal
import stats

PLACEHOLDER = "⟨à compléter avant le lancement⟩"
OPERATOR = f"Responsable de {brand.BRAND_NAME} : {PLACEHOLDER}"
CONTACT_EMAIL = legal.CONTACT_EMAIL
HOSTING = "l’hébergeur sur lequel fonctionne le site"
UPDATED = "1er janvier 2027"
PRIVACY_UPDATED = "1er janvier 2027"
ADS_UPDATED = "1er janvier 2027"
MIN_AGE = legal.MIN_AGE

PRIVACY_TITLE = "Politique de confidentialité"
TERMS_TITLE = "Conditions d’utilisation"
PRIVACY_SLUG = "fr/confidentialite"
TERMS_SLUG = "fr/conditions"
DESCRIPTIONS = {
    PRIVACY_TITLE: "Quelles données servent à calculer un thème natal, ce qui reste uniquement dans votre navigateur, "
                   "comment tout effacer et qui est derrière le site.",
    TERMS_TITLE: "Les conditions du site : comment prendre les interprétations, la précision des calculs, les données "
                 "d’autres personnes, le prix et le code ouvert.",
}


def page_description(title):
    return DESCRIPTIONS[title]


def placeholders():
    return ["OPERATOR (legal_fr.py)"] if PLACEHOLDER in OPERATOR else []


def contact_md():
    return f"**Contact.** {OPERATOR}. E-mail : {CONTACT_EMAIL}."


def ads_md():
    return """**Publicité**

Le site est gratuit et vit grâce aux annonces Google AdSense. Elles apparaissent uniquement sur les pages des
calculateurs, des calendriers et de la bibliothèque. Il n’y a pas d’annonces là où vous créez et lisez votre thème.

- Sur les pages avec annonces, Google et ses partenaires utilisent des cookies et des technologies similaires pour
  afficher des annonces (y compris en fonction de vos visites sur ce site et sur d’autres), compter les affichages et
  prévenir la fraude. Pour cela, ils reçoivent votre adresse IP, des données sur votre navigateur et l’adresse de la
  page.
- Les dates, heures et villes que vous saisissez dans les calculateurs sont traitées par votre navigateur. Elles ne
  sont envoyées nulle part : ni à nous, ni aux services publicitaires.
- Si vous consultez le site depuis l’Union européenne, le Royaume-Uni ou la Suisse, il vous demande d’abord votre
  accord pour ces cookies. Vous pouvez changer d’avis à tout moment dans les réglages de confidentialité affichés par
  le site.
- Vous pouvez désactiver les annonces personnalisées dans les [réglages des annonces Google](https://adssettings.google.com).
  La façon dont Google utilise les données des sites qui affichent ses annonces est expliquée [ici](https://policies.google.com/technologies/partner-sites)."""


def stats_md():
    """La section « Statistiques de visite »: seulement quand elles sont activées (stats.enabled())."""
    return f"""**Statistiques de visite**

Pour savoir quelles pages du site sont les plus lues, nous utilisons {stats.NAME}, un outil de statistiques qui ne
suit pas les personnes. Il n’installe pas de cookies, ne conserve pas les adresses IP et ne crée pas de profils de
visiteurs. Il note seulement qu’une page a été ouverte : son adresse, le nombre de visites, le pays approximatif, le
type d’appareil et de navigateur, et le site d’où vient la visite. Nous sommes les seuls à voir les chiffres généraux.
Les statistiques portent sur les pages du site, pas sur l’application du thème : les données que vous y saisissez ne
sont jamais transmises à cet outil."""


def privacy_md():
    with_ads = ads.enabled()
    with_stats = stats.enabled()
    updated = PRIVACY_UPDATED
    no_stats = "" if with_stats else " Le site ne tient pas de statistiques de visite."
    if with_ads:
        no_third = ("Nous ne vendons pas vos données et ne les partageons avec personne." + no_stats + " Il n’y a pas "
                    "d’intelligence artificielle ici, et les polices de caractères sont chargées depuis le site "
                    "lui-même. Pour les annonces sur les pages des calculateurs et de la bibliothèque, voyez "
                    "« Publicité » plus bas.")
        only_this = ("Le site n’y enregistre rien d’autre. Les cookies publicitaires des pages des calculateurs et de "
                     "la bibliothèque sont installés par Google : voyez « Publicité ».")
    else:
        no_third = ("Nous ne vendons pas vos données et ne les partageons avec personne." + no_stats + " Il n’y a ici "
                    "ni annonces, ni cookies de suivi, ni intelligence artificielle, et les polices de caractères sont "
                    "chargées depuis le site lui-même et non depuis des services tiers.")
        only_this = "Le site n’y enregistre rien d’autre."
    stats_part = f"\n\n{stats_md()}" if with_stats else ""
    ads_part = f"\n\n{ads_md()}" if with_ads else ""
    calc_part = "" if with_ads else ("- Les calculateurs de ces pages fonctionnent entièrement dans votre navigateur : "
                                     "les dates, heures et villes que vous y saisissez ne sont envoyées nulle part.\n")
    return f"""Dernière mise à jour : {updated}.

En bref : vos données de naissance servent uniquement à calculer votre thème. Le serveur ne les enregistre pas sur
disque, vos thèmes restent dans votre navigateur, et vous décidez du moment où les effacer.

**Qui est derrière le site**

{OPERATOR}. Pour toute question sur vos données, écrivez à {CONTACT_EMAIL}.

**Ce que vous saisissez**

- La date, l’heure et le lieu de naissance (ou des coordonnées). Le nom est facultatif : vous pouvez laisser
  « Sans nom ».
- Pour la compatibilité, les mêmes données pour une autre personne.
- Vos réglages du site et vos « Favoris ».

Le site ne demande jamais de compte, de mot de passe, d’adresse e-mail ni de numéro de téléphone.

**Ce que deviennent ces données**

- Pour calculer un thème, des transits ou une révolution solaire, vos données arrivent un instant sur le serveur. Il
  fait tout le travail en mémoire et n’écrit rien sur disque. Quand vous fermez l’onglet, le serveur les garde encore
  quelques minutes (au cas où la connexion aurait été coupée par accident), puis efface tout.
- Pour que le site reste rapide, le serveur garde en mémoire les derniers calculs de transits, de révolution solaire et
  d’année, sans les noms : seulement le moment et le lieu de naissance. Les nouveaux calculs remplacent les anciens, et
  un redémarrage du serveur vide entièrement la mémoire.
- Un PDF ou une image du thème est créé sur le serveur sous forme de fichier temporaire, effacé dès qu’il vous est
  parvenu.
- Vos thèmes, vos calculs, vos « Favoris » et vos réglages sont enregistrés dans votre navigateur (localStorage), sur
  cet appareil. Ils ne sont visibles ni sur d’autres appareils ni dans d’autres navigateurs.
{calc_part}- {no_third}

**Journaux techniques**

{HOSTING[0].upper() + HOSTING[1:]} peut enregistrer automatiquement des données techniques sur les requêtes (adresse IP,
heure, type de navigateur) pour protéger le site des attaques et trouver l’origine des erreurs. Vos données de naissance
ne figurent pas dans ces journaux.

**Ce que le site retient dans votre navigateur**

Quand vous créez un thème, lancez un calcul, modifiez un réglage ou ajoutez quelque chose aux « Favoris », votre
navigateur s’en souvient, pour que tout soit encore là la prochaine fois. {only_this} Le site fonctionne aussi en
navigation privée : il oublie simplement tout à la fermeture de l’onglet.

**Comment effacer vos données**

- Un thème ou tous à la fois : dans les Réglages (« Thèmes enregistrés », « Calculs enregistrés »).
- Absolument tout : effacez les données de ce site dans les réglages de votre navigateur.

Sur le serveur, il n’y a rien à effacer : vos données n’y sont pas.{stats_part}{ads_part}

**Vos données restent entre vos mains**

Tout ce que vous saisissez est enregistré uniquement dans votre navigateur : vous pouvez donc consulter, modifier ou
effacer vos thèmes directement sur le site. Vous n’avez pas à donner de nom, et vous pouvez en inventer un : le calcul
ne change pas. Si quelque chose n’est pas clair ou si vous avez une question, écrivez à {CONTACT_EMAIL}.

**Âge**

Le site s’adresse aux personnes de {MIN_AGE} ans et plus.

**Si quelque chose change**

Si un jour le site traite les données autrement (par exemple, si des paiements ou des comptes apparaissent), nous
mettrons à jour cette page et la date ci-dessus avant l’entrée en vigueur des changements.
"""


def terms_md():
    paid = (" Ses frais sont couverts par les annonces sur les pages des calculateurs, des calendriers et de la "
            "bibliothèque." if ads.enabled() else "")
    return f"""Dernière mise à jour : {UPDATED}.

**Ce qu’est ce site**

{brand.BRAND_NAME} calcule des positions astrologiques à partir d’une date, d’une heure et d’un lieu de naissance, et les
décrit avec des textes originaux, dans l’esprit de l’astrologie psychologique. C’est un endroit pour se regarder avec
plus d’attention et réfléchir un peu.

**Comment le prendre**

L’astrologie n’est pas une science, et ces interprétations ne prédisent pas votre destin : elles vous invitent à faire
une pause et à vous regarder avec plus d’attention. Gardez ce qui vous parle et laissez tranquillement le reste. Les
décisions concernant votre santé, votre argent, votre travail ou vos relations vous appartiennent, et pour les questions
difficiles, mieux vaut s’appuyer sur un professionnel. Et si vous traversez une période difficile, n’affrontez pas cela
sans soutien : parlez-en à un proche ou à un psychologue.

**Précision**

Les positions des planètes et les maisons sont calculées par la bibliothèque Kerykeion, fondée sur Swiss Ephemeris, que
des astrologues utilisent dans le monde entier. Le résultat dépend surtout de l’heure de naissance : quelques minutes
peuvent changer l’ascendant et les maisons. Si votre heure est approximative, prenez donc ces parties avec plus de
légèreté. Nous vérifions soigneusement les calculs de la bibliothèque, et de petites inexactitudes restent possibles : si
quelque chose vous paraît étrange, écrivez-nous.

**Données d’autres personnes**

Vous pouvez consulter le thème d’un proche, pour la compatibilité ou par curiosité. Le mieux est que cette personne soit
d’accord ; en cas de doute, vous pouvez inventer un nom ou ne pas en mettre : le calcul n’a besoin que de la date, de
l’heure et du lieu de naissance. Dans tous les cas, ces données restent uniquement dans votre navigateur.

**Prix**

Le site est gratuit : toutes les sections sont ouvertes à tout le monde.{paid} Si des sections payantes apparaissent un
jour, nous dirons ce qu’elles contiennent et combien elles coûtent.

**Code ouvert**

Le code et les textes du site sont ouverts à tous sous licence GNU AGPL-3.0 : vous pouvez les étudier, les utiliser et
les modifier selon les termes de cette licence.

**Parlons franchement des limites**

Le site est proposé « tel quel ». Nous le faisons avec soin et travaillons pour qu’il fonctionne bien, et il peut
pourtant arriver que quelque chose tombe en panne ou que le site soit indisponible un moment. Les interprétations sont
seulement une matière à réflexion : les décisions que vous prenez vous appartiennent, et nous ne pouvons pas en être
tenus responsables (dans la mesure permise par la loi).

**Droit applicable**

Le site est géré depuis l’Ukraine ; ces conditions sont donc régies par le droit ukrainien.

{contact_md()}
"""
