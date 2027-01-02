"""Bibliothèque: «Le symbolisme en astrologie» (01.01.2027). Українською — texts_library_symbols.py; будова та сама
(тест паритету сайту порівнює сторінки). Факти — лише ті, що звірено для української й англійської за статтями
англійської Вікіпедії з SOURCES; французькі назви днів тижня — з «Names of the days of the week» (романські мови
зберегли латинські назви; прочитано 01.01.2027). Нових фактів не додано. Після змін — python tools/fr_typo.py.
"""
from texts_library_symbols_es import SOURCES  # ті самі джерела (на сторінці не показуються — рішення 25.12.2026)

FRAGMENT_TABLES = []

DIR = "symbolisme"
GROUP = "À propos de l’astrologie"
GROUP_LEAD = "D’où viennent les symboles de l’astrologie et comment on les a vus à différentes époques."
ANCHOR = "a-propos-de-l-astrologie"
NAME = "Le symbolisme en astrologie"
MARK = "✦"
NICK = "d’où viennent les glyphes et les images"
TITLE = "Le symbolisme en astrologie : les glyphes, de Babylone à nos jours"
DESC = ("D’où viennent les glyphes des planètes et des signes, comment chaque époque les a vus et ce qu’ils ont changé "
        "dans les calendriers, la médecine et la langue.")
TOC = "Sommaire"
SOURCES_TITLE = "Sources"
SOURCES_NOTE = "Les données viennent de ces articles de Wikipédia en anglais (lus le 25.12.2026) :"

LEAD = ("L’astrologie parle en symboles. Le glyphe ♄ est à la fois la planète Saturne, un dieu romain, le plomb des "
        "alchimistes et le jour de Saturne de l’ancienne semaine planétaire, et le cercle des douze signes est né d’un "
        "calendrier babylonien. Cet article raconte d’où viennent les symboles astrologiques, comment on les a vus à "
        "différentes époques et ce qu’ils ont changé dans la vie quotidienne.")

SECTIONS = [
    ("qu-est-ce-qu-un-symbole", "Qu’est-ce qu’un symbole en astrologie", [
        "En astrologie, un symbole est un signe qui porte tout un ensemble de significations. Quand un astrologue voit ♂ "
        "dans un thème, il ne lit pas seulement « Mars ». Derrière le glyphe se tiennent le dieu romain de la guerre, le fer "
        "des alchimistes et le mardi de l’ancienne semaine planétaire. Un seul glyphe rappelle toutes ces couches à la "
        "fois.",
        "L’astrologie utilise plusieurs sortes de symboles :",
        ["**glyphes des planètes** : ☉ ☽ ☿ ♀ ♂ ♃ ♄ et les plus récents ♅ ♆ ♇ ;",
         "**glyphes des signes du zodiaque** : de ♈ à ♓ ;",
         "**glyphes des points du thème** : les nœuds ☊, Chiron ⚷, Lilith ⚸, et la marque ℞ du mouvement rétrograde ;",
         "**images des signes eux-mêmes** : les animaux, les personnages et les objets que l’on a placés dans le ciel, comme "
         "le Bélier, les Gémeaux, la Balance."],
        "Ce que signifie chaque signe et chaque planète dans un thème est raconté dans d’autres articles de la "
        "[Bibliothèque](library). Celui-ci raconte l’histoire des symboles eux-mêmes.",
    ]),
    ("mesopotamie", "Les premières traces : le ciel comme message des dieux", [
        "Les historiens de l’astrologie pensent que l’on notait déjà les cycles de la Lune il y a 25 000 ans. Cependant, le "
        "plus ancien système astrologique organisé que l’on connaisse est celui de Babylone. Il a pris forme au IIe "
        "millénaire av. J.-C.",
        "Les Babyloniens prenaient les événements du ciel pour des messages des dieux. Vers le XVIe siècle av. J.-C., le "
        "recueil de présages Enūma Anu Enlil (« Quand Anu et Enlil… ») occupait 70 tablettes d’argile et comptait environ "
        "7000 présages célestes.",
        "Cette astrologie concernait presque uniquement l’État et le roi : les messages des dieux s’adressaient au "
        "souverain. Les rois recevaient des rapports réguliers sur le ciel ; on conserve par exemple des rapports sur des "
        "éclipses de Lune adressés au roi assyrien Assarhaddon (VIIe siècle av. J.-C.). Personne ne faisait encore "
        "d’horoscope pour un individu.",
        "Le calendrier et l’astrologie étaient étroitement liés. L’habitude d’éviter les jours proches des éclipses et des "
        "nouvelles lunes est passée dans l’organisation de chaque mois.",
        "Les Babyloniens consignaient les étoiles dans des catalogues. Le catalogue MUL.APIN fut établi vers l’an 1000 av. "
        "J.-C., et c’est de listes comme celle-là que le zodiaque est né plus tard. Certains noms de constellations sont "
        "très anciens : les Sumériens appelaient les Gémeaux « les Grands Jumeaux » et le Cancer « l’Écrevisse ».",
    ]),
    ("zodiaque", "Comment sont nés les douze signes", [
        "Diviser le chemin du Soleil en 12 signes égaux est une invention babylonienne. Elle fut introduite à la fin du Ve "
        "siècle av. J.-C., très probablement vers 401 av. J.-C., quand Babylone était sous domination perse.",
        "On fit les signes égaux par analogie avec le calendrier : 12 mois schématiques de 30 jours chacun. C’est pourquoi "
        "chaque signe couvre exactement 30°.",
        "Le nom « zodiaque » est grec : zōdiakos signifie « relatif aux petits animaux ». Le cercle a reçu ce nom parce que "
        "les animaux et les êtres mythiques dominent parmi les signes.",
        "Les catalogues d’étoiles babyloniens sont parvenus aux astronomes grecs au IVe siècle av. J.-C. grâce à Eudoxe de "
        "Cnide. L’Égypte avait sa propre division du ciel, 36 décans de 10° chacun ; une liste complète figure déjà dans la "
        "tombe du pharaon Séthi Ier (XIVe siècle av. J.-C.). Dans l’Alexandrie des Ptolémées, l’astrologie babylonienne se "
        "mêla à l’égyptienne, et l’astrologie horoscopique naquit, racine de la tradition occidentale.",
        "Le plus ancien zodiaque trouvé en Égypte est celui de Dendérah, vers 50 av. J.-C. ; son curieux destin est raconté "
        "plus bas, dans « Histoires curieuses ». Pour le mot grec « horoscope » et son lien avec l’horizon qui se lève, "
        "voyez l’article [« L’ascendant »](point:Ascendant).",
    ]),
    ("glyphes-des-planetes", "D’où viennent les glyphes des planètes", [
        "Les glyphes des planètes n’ont pas été inventés d’un coup : ils ont pris forme pendant plus de mille ans. Leurs "
        "ancêtres sont les attributs des dieux. Sur le « planisphère de Bianchini », un objet romain du IIe siècle conservé "
        "au Louvre, les dieux des planètes tiennent leurs emblèmes :",
        ["Mercure, le caducée, bâton du héraut ;",
         "Vénus, un collier muni d’un cordon ;",
         "Mars, une lance ;",
         "Jupiter, un bâton ;",
         "Saturne, une faux ;",
         "le Soleil porte une couronne de rayons, et la Lune, un croissant sur la tête."],
        "Dans les papyrus grecs d’horoscopes de l’Antiquité tardive, le Soleil était dessiné comme un cercle avec un rayon, "
        "et la Lune, comme un croissant. Les glyphes de Jupiter et de Saturne sont des monogrammes : les premières lettres "
        "des noms grecs des dieux, fondues ensemble. Le glyphe de Mercure est un caducée stylisé.",
        "Dans le recueil astrologique de l’érudit byzantin Jean Kamatéros (XIIe siècle), Jupiter est la lettre grecque zêta, "
        "la première de Zeus, et Mars est un bouclier rond traversé d’une lance.",
        "Les croix des glyphes des planètes ne sont apparues qu’à la fin du XVe siècle ou au début du XVIe. La chercheuse "
        "Annie Maunder y voyait une tentative de donner aux symboles une saveur chrétienne. Les glyphes ont déjà un air "
        "familier, par exemple, sur une gravure de la traduction latine de « Sur les grandes conjonctions » d’Abu Ma’shar, "
        "imprimée à Venise en 1506. Leur forme définitive est un produit de la Renaissance européenne.",
        "Ce que signifie chaque planète dans un thème est raconté dans les articles sur le [Soleil](planet:Sun), la "
        "[Lune](planet:Moon), [Mercure](planet:Mercury), [Vénus](planet:Venus), [Mars](planet:Mars), "
        "[Jupiter](planet:Jupiter) et [Saturne](planet:Saturn).",
    ]),
    ("glyphes-des-signes", "Les glyphes des signes du zodiaque", [
        "Comme ceux des planètes, les glyphes des signes sont connus par des manuscrits byzantins du Moyen Âge. Leurs formes "
        "familières se sont fixées à la Renaissance, comme des dessins simplifiés des mêmes animaux et objets.",
        "Le glyphe de la Balance a une double histoire : les Babyloniens voyaient une balance dans cette partie du ciel, "
        "tandis que les Grecs y voyaient les pinces du Scorpion. Une théorie relie le glyphe du Cancer à un scarabée égyptien "
        "en écriture démotique.",
        "Les mythes et le sens de chaque signe se trouvent dans les articles de la bibliothèque, par exemple sur la "
        "[Balance](sign:Lib), le [Scorpion](sign:Sco) et le [Cancer](sign:Can).",
    ]),
    ("nouveaux-symboles", "Nouvelles planètes, nouveaux symboles", [
        "Chaque fois que l’on trouvait un nouveau corps dans le ciel, quelqu’un devait lui inventer un glyphe :",
        ["**Uranus.** J. G. Köhler proposa un glyphe qui devait représenter le platine, et le signe du platine combine les "
         "signes alchimiques du fer (♂) et de l’or (☉). En 1784, Lalande en suggéra un autre : un globe surmonté de "
         "l’initiale du nom du découvreur.",
         "**Neptune.** Le Bureau des longitudes, en France, proposa à la fois le nom de Neptune et le trident bien connu.",
         "**Pluton.** Les découvreurs annoncèrent le monogramme PL en même temps que le nom, le 1er mai 1930. Les "
         "astrologues utilisent plus souvent un autre glyphe, une fourche à deux dents, popularisé par la revue américaine "
         "de Paul Clancy, « American Astrology ».",
         "**Chiron.** Le glyphe en forme de clé, qui est aussi un monogramme des lettres O et K, a été proposé par "
         "l’astrologue Al Morrison. Sur le point lui-même, voyez l’article [« Chiron »](point:Chiron).",
         "**Les premiers astéroïdes** ont eux aussi reçu des glyphes juste après leur découverte : Cérès, une faucille ; "
         "Pallas, une lance ; Junon, un sceptre orné d’une étoile ; Vesta, un autel avec un feu.",
         "**℞.** La marque du mouvement rétrograde vient de l’abréviation, chez les copistes, du mot latin recipe. Ce qu’est "
         "le mouvement rétrograde, l’article [« Planètes rétrogrades »](retro) le raconte à part."],
    ]),
    ("sept", "Sept planètes, sept métaux, sept jours", [
        "Les sept planètes visibles à l’œil nu, le Soleil, la Lune, Mercure, Vénus, Mars, Jupiter et Saturne, sont devenues "
        "la base de plusieurs systèmes qui ont vécu bien au-delà de l’astrologie.",
        "**Les métaux.** Les alchimistes utilisaient les glyphes des planètes pour les sept métaux connus dans "
        "l’Antiquité :",
        ["le Soleil, l’or ; la Lune, l’argent ;",
         "Mercure, le vif-argent ; Vénus, le cuivre ;",
         "Mars, le fer ; Jupiter, l’étain ; Saturne, le plomb."],
        "**La semaine.** La semaine fut d’abord « planétaire » : chaque jour portait le nom d’une planète et du dieu qui lui "
        "était lié. On discute encore de l’origine de ce cycle. En 321 apr. J.-C., l’empereur Constantin le Grand décréta "
        "une semaine de sept jours dans l’Empire romain. En français, les planètes sont restées dans les noms de cinq jours, "
        "hérités du latin : lundi est le jour de la Lune, mardi celui de Mars, mercredi celui de Mercure, jeudi celui de "
        "Jupiter et vendredi celui de Vénus. Samedi doit son nom au sabbat juif, et dimanche est « le jour du Seigneur ».",
        "**La biologie.** Les glyphes de Vénus et de Mars, ♀ et ♂, désignent le féminin et le masculin. C’est Carl von Linné "
        "qui a introduit cette convention dans les années 1750.",
        "**L’ère numérique.** Les glyphes des signes et des planètes font partie du standard international Unicode : on peut "
        "donc les écrire sur n’importe quel appareil, ♈ est U+2648, ♓ est U+2653. L’Union astronomique internationale, elle, "
        "conseille d’utiliser des abréviations en lettres et non des glyphes dans les travaux scientifiques.",
    ]),
    ("homme-zodiacal", "Le corps sous les signes", [
        "C’est à l’époque hellénistique qu’est née l’idée que chaque signe gouverne une partie du corps. Manilius en a donné "
        "la plus ancienne description dans ses Astronomica. La liste va de haut en bas : le Bélier est la tête, le Taureau le "
        "cou, les Gémeaux les épaules, et ainsi de suite jusqu’aux Poissons, à qui reviennent les pieds.",
        "Le dessin de « l’Homme des signes » (en latin Homo signorum) figurait souvent dans les calendriers médiévaux, les "
        "livres d’heures et les traités de médecine. Les médecins s’en servaient pour choisir le moment d’une opération, "
        "d’un remède ou d’une saignée. Une règle attribuée à Ptolémée conseillait de ne pas toucher avec du fer une partie "
        "du corps tant que la Lune était dans le signe qui la gouverne.",
        "On imprimait encore ces dessins au début du XVIIIe siècle, par exemple dans un almanach de 1702. C’est seulement "
        "avec l’essor de l’approche scientifique, au XVIIe siècle, que les médecins cessèrent peu à peu de chercher un guide "
        "dans le ciel.",
    ]),
    ("histoires", "Histoires curieuses", [
        ["**Des mythes dans le ciel.** Les Grecs expliquaient les constellations par des mythes : les dieux, disait-on, "
         "avaient placé parmi les étoiles des héros et des créatures de légende. Ératosthène de Cyrène réunit ces récits "
         "dans un livre appelé Catastérismes, « Mises parmi les étoiles ». Le livre est perdu ; il n’en reste qu’un bref "
         "résumé, fait au Ier siècle av. ou apr. J.-C. Il couvre 43 des 48 constellations classiques, et la Balance fait "
         "partie des cinq absentes. La première édition illustrée fut imprimée par Erhard Ratdolt à Venise en 1482. Les "
         "mythes de chaque signe se trouvent dans leurs articles, par exemple sur le [Lion](sign:Leo) ou les "
         "[Gémeaux](sign:Gem).",
         "**Un zodiaque découpé à la poudre.** Le zodiaque de Dendérah est un relief de pierre du plafond d’une chapelle "
         "d’Osiris, dans le temple d’Hathor à Dendérah. Pendant l’expédition de Bonaparte en Égypte, Vivant Denon le "
         "dessina. Après la publication de ses gravures, en 1802, une dispute éclata sur son âge, estimé entre des dizaines "
         "de milliers d’années et quelques siècles : Joseph Fourier le datait de 2500 av. J.-C., Champollion du IVe siècle "
         "apr. J.-C. En 1821, pour le compte du marchand d’antiquités Sébastien Louis Saulnier, Claude Lelorrain découpa le "
         "relief du plafond avec des scies, des vérins et de la poudre et l’emporta à Paris. Il est au Louvre depuis 1922. "
         "Sa datation moderne, vers 50 av. J.-C., a été établie d’après les positions des planètes et deux éclipses, de 51 "
         "et de 52 av. J.-C. Le chercheur John H. Rogers l’a appelé la seule carte complète que nous ayons d’un ciel "
         "ancien. En 2022, l’égyptologue Zahi Hawass a lancé une pétition pour son retour en Égypte.",
         "**Puni pour une prédiction juste.** On raconte qu’Abu Ma’shar, dont le livre « Sur les grandes conjonctions » fut "
         "imprimé à Venise en 1506, ne se tourna vers l’astrologie qu’à 47 ans (en 832/833) ; auparavant, il étudiait les "
         "hadiths. Sous le calife al-Musta’in, il fut fouetté pour une prédiction qui s’était réalisée. « J’ai touché juste "
         "et l’on m’a sévèrement puni », rappelait-il. Son manuel fut traduit en latin pour la première fois en 1133, et à "
         "travers les traductions Abu Ma’shar influença profondément l’Europe occidentale et Byzance.",
         "**Kepler, astrologue.** Étudiant à Tübingen, Johannes Kepler dressait des horoscopes pour ses camarades et se fit "
         "une réputation d’astrologue habile. À Graz, il publiait des calendriers officiels avec des pronostics, et à "
         "Prague, comme mathématicien impérial, sa première tâche était de donner des conseils astrologiques à l’empereur "
         "Rodolphe II. Il voyait pourtant d’un mauvais œil les astrologues qui tentaient de prédire des événements avec "
         "précision. Quand une étoile nouvelle s’alluma en 1604, les astrologues attendaient de grands événements, parce "
         "qu’un « trigone de feu » avait commencé à la fin de 1603. Dans son livre « De l’étoile nouvelle », Kepler traita "
         "ces lectures avec scepticisme."],
    ]),
    ("a-travers-les-epoques", "Comment on a vu les symboles au fil des époques", [
        ["**Babylone.** Le ciel était un message des dieux au roi ; les présages servaient l’État.",
         "**La Grèce et Rome.** Vers 280 av. J.-C., le prêtre babylonien Bérose s’installa sur l’île de Cos pour enseigner "
         "l’astrologie aux Grecs. Ptolémée, qui vécut à Alexandrie à l’époque romaine, écrivit la Tétrabible, le livre qui "
         "posa les bases de la tradition astrologique occidentale. On disait que pendant mille ans elle eut chez les "
         "astrologues presque l’autorité d’une Bible.",
         "**Le Moyen Âge.** À partir du XIIe siècle, on traduisit en latin les livres astrologiques arabes. Platon de Tivoli "
         "traduisit la Tétrabible de l’arabe, en Espagne, en 1138. L’astrologie entra dans la médecine de tous les jours.",
         "**Le début des Temps modernes.** À la fin du XVIIe siècle, les idées nouvelles de l’astronomie, dont "
         "l’héliocentrisme, avaient miné la base théorique de l’astrologie, et l’on commença à la considérer comme une "
         "pseudo-science.",
         "**Le XXe siècle.** L’astrologie revint dans la culture de masse avec les rubriques d’horoscopes des journaux et des "
         "revues. Au même moment apparut l’astrologie psychologique : le psychiatre suisse Carl Jung relia les archétypes, "
         "ces images mythiques qu’il voyait revenir dans les rêves et les peintures de ses patients, aux dieux des planètes "
         "et aux signes. C’est de lui que vient l’idée que l’astrologie est « la somme de tout le savoir psychologique de "
         "l’Antiquité ». En 1936, Dane Rudhyar publia « L’Astrologie de la personnalité » et appela son approche astrologie "
         "humaniste. En 1983, Liz Greene et Howard Sasportas fondèrent à Londres le Centre d’astrologie psychologique.",
         "**Le regard de la science.** La communauté scientifique rejette l’astrologie. En 1985, la revue Nature publia le "
         "test en double aveugle de Shawn Carlson : 28 astrologues devaient associer plus de 100 thèmes natals aux profils "
         "psychologiques des personnes, et ils ne firent pas mieux que le hasard."],
    ]),
    ("pour-une-personne", "Ce que les symboles apportent à une personne", [
        "Un symbole condense une longue histoire en un seul signe. Derrière ♀ se tiennent une déesse, le cuivre et le "
        "vendredi ; derrière ♈, un cercle que les Babyloniens ont divisé en parts égales pour compter plus facilement. Les "
        "glyphes se retiennent et se lisent donc sans peine : un seul regard sur la roue d’un thème montre où se trouve "
        "chaque planète.",
        "L’astrologie psychologique lit ces symboles comme des archétypes, des images connues par les mythes, ou comme un "
        "langage des besoins et des motifs d’une personne. Un symbole ne décide de rien à la place de personne : il offre "
        "seulement des mots pour penser à soi. C’est ainsi que ce site propose de lire un thème, comme une invitation à la "
        "réflexion et non comme un verdict.",
        "Les mêmes glyphes apparaissent sur la roue de votre thème natal : chacun montre où se trouvait une planète, un point "
        "ou la limite d’un signe au moment de votre naissance.",
    ]),
]
