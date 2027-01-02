"""Pages « Maison dans un signe » en français (seo_library; українською — texts_library_house_signs.py). 01.01.2027.

HS[maison][signe] = (essence, [vie], [aide]); MYTH[(maison, signe)]; HOUSE_HISTORY[maison].
HOUSE_HISTORY і MYTH — ті самі факти, що звірено для української й англійської (Brennan; Валент, Павло Александрійський,
Firmicus Maternus; міфи — за Вікіпедією), нових не додано. Жоден пункт «у житті» не починається із займенника.
Після змін — python tools/fr_typo.py.
"""

FRAGMENT_TABLES = ["HOUSE_HISTORY", "HISTORY_SOURCE"]

HS_TITLE = "Maison {nth} {loc} : sens dans le thème natal"
HS_H1 = "Maison {nth} {loc}"
HS_DESC = "La maison {nth} {loc} dans le thème natal : {essence_short} Comment cela se vit et ce qui aide."
HS_LIFE = "Comment cela se vit"
HS_TRADITION = "D’où cela vient"
HS_HELP = "Ce qui aide"
HS_RULER = "Maître de la maison"
HS_RULER_TRAD = "traditionnel :"
HS_ABOUT_HOUSE = "Sur la maison"
HS_ABOUT_SIGN = "Sur le signe"
HS_OTHER_SIGNS = "La maison {nth} dans les autres signes"
HS_OTHER_HOUSES = "{sign} dans les autres maisons"
HS_MORE = "En savoir plus : la maison {nth} {loc}"
HS_PAGER = "La maison {nth} dans les signes"
HISTORY_TITLE = "Un peu d’histoire"
HISTORY_NOTE = ("L’astrologie moderne assimile souvent chaque maison au signe de même numéro : la maison 1 au Bélier, la "
                "maison 8 au Scorpion. Selon les recherches de l’astrologue Chris Brennan, rien ne prouve que les "
                "astrologues de l’Antiquité tiraient de là le sens des maisons ; c’est une idée plus tardive.")
HISTORY_SOURCE = ("Source : Chris Brennan, « The Planetary Joys and the Origins of the Significations of the Houses and "
                  "Triplicities ».")

# Noms anciens des maisons et joies des planètes (Brennan; Valens, Paul d’Alexandrie, Firmicus Maternus)
HOUSE_HISTORY = {
    1: "Dans l’astrologie hellénistique (du Ier siècle av. J.-C. au VIIe siècle apr. J.-C.), la maison 1 s’appelait le "
       "« Gouvernail » (en grec oiax), comme celui d’un navire. Mercure y avait sa « joie » : on le disait d’une planète "
       "qui, croyait-on, agissait le mieux dans cette maison.",
    2: "Dans l’astrologie hellénistique, la maison 2 s’appelait la « Porte d’Hadès » (en grec Haidou pulē). Aucune planète "
       "n’y avait sa « joie », et le nom n’est donc lié à aucune d’elles.",
    3: "Dans l’astrologie hellénistique, la maison 3 s’appelait la « Déesse » (en grec Thea), parce que la Lune y avait sa "
       "« joie ». Paul d’Alexandrie (IVe siècle) l’appelait justement « la maison de la Lune », et Vettius Valens reliait la "
       "« Déesse » à la mère.",
    4: "Dans l’astrologie hellénistique, la maison 4 s’appelait simplement le lieu « Souterrain » (en grec hupogeion), "
       "d’après sa position dans le ciel. C’est la partie la plus basse et la plus cachée du thème : on la reliait donc à la "
       "vie privée d’une personne et à son foyer.",
    5: "Dans l’astrologie hellénistique, la maison 5 s’appelait la « Bonne Fortune » (en grec agathē tuchē). Le Romain "
       "Firmicus Maternus expliquait qu’elle portait ce nom parce que c’est la maison de Vénus, où elle a sa « joie ». La "
       "maison est sous l’horizon, et les Anciens reliaient tout ce qui est sous l’horizon au corps. Ce que la vie du corps a "
       "de bon, ce sont les enfants, et la maison 5 est ainsi devenue la maison des enfants.",
    6: "Dans l’astrologie hellénistique, la maison 6 s’appelait la « Mauvaise Fortune » (en grec kakē tuchē), parce que Mars "
       "y a sa « joie ». La maison est sous l’horizon, dans le domaine du corps : il lui revient donc ce que la vie du corps "
       "a de mauvais, les blessures et les maladies.",
    7: "Dans l’astrologie hellénistique, la maison 7 s’appelait le lieu du « Couchant » (en grec dusis) : c’est ici que les "
       "planètes descendent sous l’horizon. Comme les noms des maisons 4 et 10, il ne décrit qu’une position dans le ciel.",
    8: "Dans l’astrologie hellénistique, la maison 8 s’appelait le « Lieu oisif » (en grec argos). Aucune planète n’y avait "
       "sa « joie », et le nom n’est donc lié à aucune d’elles.",
    9: "Dans l’astrologie hellénistique, la maison 9 s’appelait le « Dieu » (en grec Theos), parce que le Soleil y a sa "
       "« joie ». En face se trouve la maison 3, la « Déesse », où la Lune a la sienne. Vettius Valens reliait le « Dieu » au "
       "père.",
    10: "Dans l’astrologie hellénistique, la maison 10 s’appelait le « Milieu du Ciel » (en grec mesouranēma), d’après sa "
        "position dans le ciel. C’est la partie la plus haute et la plus visible du thème : on la reliait donc à ce qu’une "
        "personne fait en public. Vettius Valens a écrit que le Milieu du Ciel montre les actions d’une personne.",
    11: "Dans l’astrologie hellénistique, la maison 11 s’appelait le « Bon Esprit » (en grec agathos daimōn), parce que "
        "Jupiter y a sa « joie ». La maison est au-dessus de l’horizon, et les Anciens reliaient tout ce qui est au-dessus de "
        "l’horizon à l’âme. Parmi les biens de l’âme se trouve l’amitié, qu’Aristote avait déjà décrite comme une parenté "
        "entre deux âmes.",
    12: "Dans l’astrologie hellénistique, la maison 12 s’appelait le « Mauvais Esprit » (en grec kakos daimōn), parce que "
        "Saturne y a sa « joie ». La maison est au-dessus de l’horizon, dans le domaine de l’âme : il lui revient donc ce que "
        "l’âme a de mauvais, la souffrance ; c’est justement ce qu’a écrit Vettius Valens.",
}

# « D’où cela vient »: лише поєднання з перевіреним міфом чи давнім правилом (ті самі факти, що в інших мовах)
MYTH = {
    (1, "Ari"): "Le maître du Bélier est Mars. Les Romains lui avaient consacré le mois de mars, et dans le plus ancien "
                "calendrier romain mars était le premier mois de l’année. La maison 1 est celle des débuts : sous le signe de "
                "Mars, la personne commence donc les choses comme commençait l’année romaine, avec un élan de printemps.",
    (1, "Tau"): "Le maître du Taureau est Vénus, l’Aphrodite grecque. Selon Hésiode, Aphrodite naquit de l’écume de la mer. "
                "La maison 1 décrit le corps et l’allure : sous le signe de la déesse de la beauté, la personne accorde donc "
                "souvent un poids particulier à son apparence et à l’impression qu’elle fait.",
    (1, "Gem"): "Une coïncidence curieuse : dans l’astrologie antique, la maison 1 est la « joie » de Mercure, le lieu où l’on "
                "croyait qu’il agissait le mieux. Quand les Gémeaux sont sur la cuspide de la maison 1, c’est Mercure lui-même "
                "qui la gouverne.",
    (1, "Lib"): "Le maître de la Balance est Vénus, l’Aphrodite grecque. Dans des versions tardives du jugement de Pâris, la "
                "pomme d’or portait l’inscription « À la plus belle », et Pâris la donna à Aphrodite. La maison 1 parle de "
                "l’allure et de la première impression : sous le signe de Vénus, on juge donc souvent la personne à son "
                "charme, et elle le remarque.",
    (2, "Gem"): "Le maître des Gémeaux est Mercure, l’Hermès grec. Les Grecs l’honoraient comme patron des marchands, et sur la "
                "place du marché, l’agora, comme Hermès Agoraios, « celui du marché ». Sous le signe d’Hermès, la maison 2, "
                "celle des revenus, marche le mieux là où biens, services et nouvelles s’échangent avec agilité.",
    (2, "Leo"): "Le maître du Lion est le Soleil, l’Hélios grec. Dans l’Odyssée, les vaches d’Hélios paissaient sur l’île de "
                "Thrinacie. Les compagnons d’Ulysse les mangèrent, et la foudre détruisit leur navire. La maison 2 est celle "
                "des biens : sous le signe du Soleil, la personne réagit donc vivement quand quelqu’un réclame ce qui est à "
                "elle.",
    (2, "Vir"): "Le maître de la Vierge est Mercure, l’Hermès grec. Encore nourrisson, Hermès vola les vaches d’Apollon. Pour "
                "faire la paix, il lui offrit une lyre qu’il avait fabriquée avec la carapace d’une tortue, et les vaches "
                "restèrent à Hermès. La maison 2 est celle des revenus et des talents : sous le signe d’Hermès, la prospérité "
                "de la personne grandit donc à partir de ce qu’elle sait faire de ses mains.",
    (2, "Cap"): "Le maître du Capricorne est Saturne. Le trésor de l’État, l’aerarium, était gardé dans le temple de Saturne, "
                "sur le Forum romain, et les Romains honoraient aussi Saturne comme dieu de l’abondance. La maison 2 est celle "
                "de l’argent : sous le signe de Saturne, la personne traite donc ses fonds comme un trésor, qu’elle surveille "
                "et dont elle tient le compte.",
    (3, "Gem"): "Le maître des Gémeaux est Mercure, l’Hermès grec, messager des dieux. Les Grecs voyaient aussi en lui le "
                "patron des hérauts humains. La maison 3 est celle des messages et des petits trajets : sous le signe "
                "d’Hermès, c’est donc souvent par la personne que les nouvelles arrivent aux autres.",
    (3, "Can"): "Une coïncidence curieuse : dans l’astrologie antique, la maison 3 est la « joie » de la Lune, et on l’appelait "
                "pour cela la « Déesse ». Quand le Cancer est sur la cuspide de la maison 3, c’est la Lune elle-même qui la "
                "gouverne.",
    (3, "Vir"): "Le maître de la Vierge est Mercure, l’Hermès grec, dieu des chemins et des voyageurs. Aux carrefours et aux "
                "limites, les Grecs dressaient des piliers de pierre surmontés de sa tête, les hermès, pour protéger les gens "
                "en route. La maison 3 est celle des chemins proches et du quartier : sous le signe d’Hermès, la personne "
                "prête donc attention aux itinéraires, aux adresses et à l’organisation de son coin.",
    (4, "Ari"): "Le maître du Bélier est Mars. Selon la légende romaine, Mars était le père de Romulus et Rémus, les fondateurs "
                "de Rome : les Romains faisaient donc remonter leurs racines au dieu de la guerre. La maison 4 est celle des "
                "origines, et sous le signe de Mars la personne voit souvent l’histoire de sa famille comme une histoire de "
                "force et de commencements.",
    (4, "Tau"): "Le maître du Taureau est Vénus. Les Romains la considéraient comme l’aïeule de leur peuple : selon la légende, "
                "ils descendaient de son fils Énée. La maison 4 est celle des racines et des ancêtres, et sous le signe de "
                "Vénus la personne apprécie la chaleur et la beauté que garde l’histoire de sa famille.",
    (4, "Sag"): "Le maître du Sagittaire est Jupiter, le Zeus grec. Les Grecs honoraient Zeus Xenios, protecteur des "
                "étrangers : leur offrir l’hospitalité était un devoir envers le dieu. La maison 4 est celle du foyer, et sous "
                "le signe de Zeus la personne ouvre volontiers sa porte aux invités, même à ceux qui viennent de loin.",
    (4, "Cap"): "Le maître du Capricorne est Saturne, le Cronos grec. Dans le mythe, Cronos craignait que ses enfants ne le "
                "détrônent et les avalait dès leur naissance. Leur mère, Rhéa, sauva le plus jeune, Zeus, en donnant à Cronos "
                "une pierre enveloppée de langes. La maison 4 est celle des parents : sous le signe de Cronos, elle parle donc "
                "souvent de règles familiales strictes, et du fait que grandir, c’est trouver sa propre voie.",
    (5, "Tau"): "Une coïncidence curieuse : dans l’astrologie antique, la maison 5 est la « joie » de Vénus, et on l’appelait "
                "pour cela la « Bonne Fortune ». Quand le Taureau est sur la cuspide de la maison 5, c’est Vénus elle-même qui "
                "la gouverne.",
    (5, "Leo"): "Le maître du Lion est le Soleil, l’Hélios grec. Son fils Phaéton prit les rênes du char solaire, ne put le "
                "maîtriser, et Zeus l’abattit d’un coup de foudre. La maison 5 est celle des enfants, du jeu et du risque : "
                "sous le signe du Soleil, l’audace dans la création et en amour réussit donc quand l’expérience et la mesure "
                "ne sont pas loin.",
    (5, "Lib"): "Le maître de la Balance est Vénus. Dans les Métamorphoses d’Ovide, le sculpteur Pygmalion tomba amoureux d’une "
                "statue qu’il avait taillée dans l’ivoire, et Vénus lui donna vie. La maison 5 est celle de la création et de "
                "l’amour : sous le signe de Vénus, la personne met donc énormément de sentiment dans ce qu’elle crée.",
    (5, "Sco"): "Le maître traditionnel du Scorpion est Mars, l’Arès grec. Les mythes font naître Harmonie et Éros de l’union "
                "d’Arès et d’Aphrodite. La maison 5 est celle de l’amour et des enfants : sous le signe de Mars, la passion "
                "amoureuse peut donc donner naissance à l’harmonie comme à des sentiments nouveaux.",
    (6, "Ari"): "Une coïncidence curieuse : dans l’astrologie antique, la maison 6 est la « joie » de Mars, et on l’appelait "
                "pour cela la « Mauvaise Fortune ». Quand le Bélier est sur la cuspide de la maison 6, c’est Mars lui-même qui "
                "la gouverne.",
    (6, "Cap"): "Le maître du Capricorne est Saturne. Les Romains l’honoraient comme dieu des semailles et de l’agriculture, et "
                "l’érudit Varron faisait venir le nom même de Saturne du mot qui signifie « semailles ». La maison 6 est celle "
                "du travail de chaque jour : sous le signe de Saturne, le quotidien ressemble donc au travail des champs, où "
                "les résultats viennent après un effort patient.",
    (7, "Ari"): "Le maître du Bélier est Mars, l’Arès grec. Selon la légende, les dieux jugèrent Arès sur une colline d’Athènes "
                "pour le meurtre d’Halirrhotios, fils de Poséidon, et depuis la colline s’appelle l’Aréopage, « la colline "
                "d’Arès ». La maison 7 est celle des rivaux déclarés et des litiges : sous le signe de Mars, la personne règle "
                "donc ses différends au grand jour, et non dans le dos des gens, plus souvent que la plupart.",
    (7, "Gem"): "Le maître des Gémeaux est Mercure, l’Hermès grec. Après le vol des vaches d’Apollon par le jeune Hermès, les "
                "frères firent la paix : Hermès donna une lyre à Apollon, et Apollon lui donna un bâton, le caducée, en signe "
                "d’amitié. La maison 7 est celle des alliances et des accords : sous le signe d’Hermès, même une dispute peut "
                "donc finir par un marché qui profite aux deux parties.",
    (7, "Leo"): "Le maître du Lion est le Soleil, l’Hélios grec, le dieu qui voit tout. Les Grecs le considéraient aussi comme "
                "le gardien des serments. La maison 7 est celle des accords et des promesses : sous le signe du Soleil, la "
                "personne donne donc un poids particulier à sa parole et attend la même chose de son partenaire ou de ses "
                "associés.",
    (7, "Lib"): "Le maître de la Balance est Vénus, l’Aphrodite grecque. Dans l’Iliade, Héra emprunte à Aphrodite sa ceinture, "
                "qui éveille le désir, pour séduire Zeus. La maison 7 est celle du mariage, et ce récit rappelle que même dans "
                "une union de longue date l’attirance mérite d’être entretenue.",
    (7, "Sco"): "Le maître traditionnel du Scorpion est Mars, l’Arès grec. L’Odyssée contient un chant sur Arès et Aphrodite : "
                "Héphaïstos, l’époux d’Aphrodite, tissa un filet très fin et prit les amants au piège devant les autres dieux. "
                "C’est l’histoire d’une union où la passion est plus forte que les promesses, et où ce qui est caché finit par "
                "se voir. La maison 7 est celle du mariage et des rivaux déclarés. Le mythe montre bien pourquoi, sous le "
                "signe de Mars, le couple peut être un champ d’amour autant que de bataille.",
    (8, "Gem"): "Le maître des Gémeaux est Mercure, l’Hermès grec. Dans le mythe, Hermès est le guide des âmes, qui conduit les "
                "morts vers l’Hadès. C’est l’un des rares dieux à circuler librement entre le monde des vivants et les Enfers. "
                "Sous le signe d’Hermès, la maison associée à la mort et aux crises ne parle donc pas d’une fin, mais d’un "
                "passage. On peut entrer dans les temps difficiles, y trouver son chemin et en ressortir.",
    (8, "Vir"): "Le maître de la Vierge est Mercure, l’Hermès grec. Quand les géants Aloades enfermèrent Arès dans une jarre de "
                "bronze et l’y gardèrent treize mois, c’est Hermès qui le libéra. La maison 8 est celle des crises : sous le "
                "signe d’Hermès, l’issue d’une impasse se trouve donc souvent grâce à l’ingéniosité, à une conversation ou à "
                "une nouvelle arrivée au bon moment.",
    (8, "Lib"): "Le maître de la Balance est Vénus, l’Aphrodite grecque. Son bien-aimé Adonis fut blessé par un sanglier et "
                "mourut dans ses bras, et chaque année on le pleurait à la fête des Adonies. La maison 8 est celle de la perte "
                "et de l’intimité : sous le signe de Vénus, la personne traverse donc souvent le deuil par le souvenir et le "
                "rituel.",
    (8, "Cap"): "Le maître du Capricorne est Saturne, le Cronos grec. Dans une version du mythe que connaissait déjà le poète "
                "Pindare, Cronos détrôné devint le souverain des îles des Bienheureux. La maison 8 est celle des fins et des "
                "passages : sous le signe de Cronos, une perte signifie donc souvent non pas une fin, mais un changement de "
                "rôle.",
    (9, "Gem"): "Le maître des Gémeaux est Mercure, l’Hermès grec, dieu des chemins et des voyageurs. La maison 9 est celle des "
                "longs voyages : sous le signe d’Hermès, la personne est donc en route surtout une collectionneuse de mots, "
                "d’histoires et de connaissances.",
    (9, "Leo"): "Une coïncidence curieuse : dans l’astrologie antique, la maison 9 est la « joie » du Soleil, et on l’appelait "
                "pour cela le « Dieu ». Quand le Lion est sur la cuspide de la maison 9, c’est le Soleil lui-même qui la "
                "gouverne.",
    (9, "Vir"): "Le maître de la Vierge est Mercure. Les astrologues de l’Antiquité attribuaient leur enseignement à Hermès "
                "Trismégiste, et un texte mis sous son nom, cité par Thrasylle (mort en 36 apr. J.-C.), est la plus ancienne "
                "source connue des noms des maisons. La maison 9 est celle des livres savants et des maîtres : sous le signe "
                "de Mercure, la personne cherche donc le savoir dans des textes à la longue histoire.",
    (9, "Lib"): "Le maître de la Balance est Vénus. Les Romains honoraient Vénus Euploia, celle qui apaise les vagues pour les "
                "navigateurs. La maison 9 est celle des longs voyages : sous le signe de Vénus, la personne cherche donc en "
                "chemin le plaisir et une traversée tranquille.",
    (9, "Sag"): "Le maître du Sagittaire est Jupiter, le Zeus grec. À Dodone se trouvait un oracle de Zeus, où les Grecs "
                "venaient avec des questions importantes. La maison 9 est celle de la foi et de la quête de sens : sous le "
                "signe de Zeus, la personne part donc souvent en voyage pour chercher une réponse.",
    (10, "Ari"): "Le maître du Bélier est Mars. Le Champ de Mars, à Rome, portait son nom, et sous la République on y tenait "
                 "les élections. La maison 10 est celle du statut et du rôle public : sous le signe de Mars, la personne gagne "
                 "donc sa position et le respect au grand jour, dans la compétition.",
    (10, "Gem"): "Le maître des Gémeaux est Mercure, l’Hermès grec. Les Grecs l’honoraient comme dieu de l’éloquence et patron "
                 "des orateurs. La maison 10 est celle du rôle public : sous le signe d’Hermès, la personne gagne donc de "
                 "l’influence par la parole, dans un discours, un article ou une négociation.",
    (10, "Leo"): "Le maître du Lion est le Soleil, l’Hélios grec. Les habitants de Rhodes lui élevèrent une statue géante, le "
                 "Colosse de Rhodes. La maison 10 est le point le plus haut et le plus visible du thème : sous le signe du "
                 "Soleil, la personne veut donc laisser quelque chose qui se remarque.",
    (10, "Lib"): "Le maître de la Balance est Vénus. Jules César appelait Vénus son aïeule. La maison 10 est celle du statut et "
                 "de l’image publique : sous le signe de Vénus, la personne sait donc qu’une image séduisante ouvre des "
                 "portes.",
    (10, "Sag"): "Le maître du Sagittaire est Jupiter. Le temple le plus important de Rome était celui de Jupiter Optimus "
                 "Maximus, sur la colline du Capitole, et après un triomphe les généraux déposaient les symboles de la "
                 "victoire aux pieds de sa statue. La maison 10 est celle du succès et de la reconnaissance : sous le signe de "
                 "Jupiter, la personne sent donc que ses réussites servent quelque chose de plus grand.",
    (10, "Cap"): "Le maître du Capricorne est Saturne, le Cronos grec. Dans le mythe, Cronos régnait sur le monde à l’Âge d’or, "
                 "et les Romains honoraient Saturne comme le premier roi du Latium, qui enseigna l’agriculture aux hommes. La "
                 "maison 10 est celle de l’autorité : sous le signe de Saturne, le pouvoir est donc lié, pour cette personne, "
                 "à l’ordre et à la responsabilité.",
    (11, "Sag"): "Une coïncidence curieuse : dans l’astrologie antique, la maison 11 est la « joie » de Jupiter, et on "
                 "l’appelait pour cela le « Bon Esprit ». Quand le Sagittaire est sur la cuspide de la maison 11, c’est "
                 "Jupiter lui-même qui la gouverne.",
    (11, "Aqu"): "Le maître traditionnel du Verseau est Saturne. À la fête romaine des Saturnales, l’ordre habituel était mis à "
                 "l’envers : selon certains récits, les maîtres servaient leurs esclaves à table, on pouvait parler librement "
                 "et l’on échangeait des cadeaux. La maison 11 est celle des communautés et des amis : sous le signe de "
                 "Saturne, la personne apprécie donc un cercle où tous sont égaux et peuvent parler ouvertement.",
    (12, "Gem"): "Le maître des Gémeaux est Mercure, l’Hermès grec. Dans le mythe, son bâton, le caducée, réveillait les "
                 "dormeurs et endormait les éveillés, et Hermès lui-même passait pour le porteur des rêves. La maison 12 est "
                 "celle de ce qui est caché et du repos : sous le signe d’Hermès, les pensées de la personne ne se calment "
                 "donc pas, même la nuit.",
    (12, "Can"): "Le maître du Cancer est la Lune, la Séléné grecque. Parmi ses bien-aimés, les mythes nomment Endymion, plongé "
                 "dans un sommeil éternel. La maison 12 est celle du sommeil, du silence et de ce qui est caché : sous le "
                 "signe de la Lune, les sentiments de la personne vivent donc souvent dans les rêves plus que dans les mots.",
    (12, "Leo"): "Le maître du Lion est le Soleil, l’Hélios grec, le dieu qui voit tout. C’est Hélios qui vit l’amour secret "
                 "d’Arès et d’Aphrodite et le raconta à Héphaïstos. La maison 12 est celle de ce qui est caché : sous le signe "
                 "du Soleil, les secrets de la vie d’une personne finissent donc tôt ou tard par venir à la lumière.",
    (12, "Cap"): "Une coïncidence curieuse : dans l’astrologie antique, la maison 12 est la « joie » de Saturne, et on "
                 "l’appelait pour cela le « Mauvais Esprit ». Quand le Capricorne est sur la cuspide de la maison 12, c’est "
                 "Saturne lui-même qui la gouverne.",
}


def _hs(rows):
    """12 tuples (essence, [vie], [aide]) pour Bélier…Poissons → {"Ari": (...), …}"""
    assert len(rows) == 12
    return dict(zip(["Ari", "Tau", "Gem", "Can", "Leo", "Vir", "Lib", "Sco", "Sag", "Cap", "Aqu", "Pis"], rows))


HS = {}

HS[1] = _hs([
    ("Le Bélier sur la cuspide de la maison 1 fait de l’action le premier mouvement. La personne répond d’abord par un geste, "
     "ensuite par des mots.",
     ["Quand il faut lancer quelque chose, cette personne se lève avant tout le monde.",
      "Dans un groupe inconnu, proposer un plan est plus naturel qu’attendre une invitation.",
      "Avec cet ascendant, les projets indépendants commencent très tôt."],
     ["Donner au corps une activité chaque jour : marche, sport, travail physique.",
      "Avant une conversation importante, s’arrêter le temps de quelques respirations.",
      "Mener ce que l’on commence jusqu’au premier résultat visible, au lieu de seulement lancer."]),
    ("Le Taureau sur la cuspide de la maison 1 donne un rythme posé et une présence solide. La confiance se gagne ici non par "
     "des mots, mais par la constance.",
     ["Les vêtements et les objets se choisissent longuement, puis servent pendant des années.",
      "Dans une dispute, cette personne élève rarement la voix, mais ne cède pas facilement non plus.",
      "Avec le Taureau à l’ascendant, le corps se fait bien entendre : la fatigue, la faim, le froid."],
     ["Garder une marge de temps pour ne pas agir dans la hâte.",
      "Remarquer quand l’entêtement gêne, et essayer au moins une approche nouvelle.",
      "Soutenir le corps par un sommeil régulier et une cuisine simple."]),
    ("Les Gémeaux sur la cuspide de la maison 1 font de la parole le premier outil de la personne. Elle découvre le monde en "
     "posant des questions et en essayant.",
     ["Les mains parlent autant que la voix, et le ton change facilement.",
      "Une nouvelle relation commence par une question ou une plaisanterie.",
      "Avec les Gémeaux à l’ascendant, la façon de parler de l’autre se capte tout de suite."],
     ["Choisir une tâche principale pour la journée parmi toutes celles qui intéressent.",
      "Noter ses idées pour libérer sa tête.",
      "Mettre le corps en mouvement quand les pensées commencent à tourner en rond."]),
    ("Le Cancer sur la cuspide de la maison 1 rend la personne sensible à l’atmosphère d’un lieu. Elle perçoit d’abord si l’on y "
     "est en sécurité, et ne se montre qu’ensuite.",
     ["Dans un lieu nouveau, le regard cherche un visage connu ou un coin tranquille.",
      "Le visage trahit facilement l’humeur de cette personne, même quand elle se tait.",
      "Avec le Cancer à l’ascendant, prendre soin des autres commence souvent avant qu’on le demande."],
     ["Garder sur soi un petit objet qui rappelle la maison.",
      "Remarquer quand le soin des autres épuise les forces dont on a besoin.",
      "Se donner le temps de s’habituer aux gens nouveaux au lieu d’exiger de s’ouvrir aussitôt."]),
    ("Le Lion sur la cuspide de la maison 1 donne de la présence et l’envie d’être vu. La personne entre dans un lieu comme si "
     "on l’y attendait.",
     ["L’apparence est soignée, et une sortie négligée est rare.",
      "Dans un groupe, le rôle d’hôte revient naturellement à cette personne.",
      "Avec le Lion à l’ascendant, les compliments font un vrai plaisir, qui ne se cache pas."],
     ["Trouver un endroit où montrer son travail aux autres.",
      "Féliciter les autres aussi généreusement que l’on aime l’être.",
      "Séparer la critique d’un acte d’un verdict sur soi."]),
    ("La Vierge sur la cuspide de la maison 1 rend la personne attentive aux détails. Elle évalue une situation avant d’y agir.",
     ["Les taches, les erreurs et les imprécisions qui échappent aux autres se voient aussitôt.",
      "L’aide concrète vient avant les paroles.",
      "Avec la Vierge à l’ascendant, la routine et la forme sont surveillées de près."],
     ["Reconnaître ce qui est déjà fait au lieu de chercher seulement quoi corriger.",
      "Choisir une chose à améliorer et non dix.",
      "Garder une routine simple qui calme les nerfs."]),
    ("La Balance sur la cuspide de la maison 1 donne de la douceur et le sens de la mesure. Dès la première minute, la personne "
     "accorde son ton à celui de l’autre.",
     ["L’accord des couleurs, dans une tenue ou une pièce, compte beaucoup.",
      "Un ton brusque se ressent presque dans le corps.",
      "Avec la Balance à l’ascendant, le rôle de médiation entre amis arrive souvent de lui-même."],
     ["Avant de dire « oui », se demander si c’est ce que l’on veut vraiment.",
      "Prendre vite les petites décisions pour gagner en assurance.",
      "S’entourer de choses agréables à regarder."]),
    ("Le Scorpion sur la cuspide de la maison 1 donne de la concentration et une force contenue. La personne s’ouvre lentement, "
     "mais pour longtemps.",
     ["L’observation attentive des autres vient d’abord, les confidences ensuite.",
      "On dit souvent à cette personne qu’elle paraît plus sérieuse qu’elle ne l’est.",
      "Avec le Scorpion à l’ascendant, la fatigue et la douleur se montrent rarement en public."],
     ["Avoir au moins une personne avec qui parler ouvertement.",
      "Remarquer quand la méfiance vient d’expériences passées et non de la situation présente.",
      "Donner une issue aux émotions fortes par le sport ou la création."]),
    ("Le Sagittaire sur la cuspide de la maison 1 donne de l’ouverture et des gestes larges. La personne se comporte comme si "
     "quelque chose d’intéressant l’attendait toujours.",
     ["En voyage, la conversation avec des inconnus s’engage facilement.",
      "La parole est franche, et la réaction des autres surprend parfois.",
      "Avec le Sagittaire à l’ascendant, les espaces étroits et les horaires rigides sont mal supportés."],
     ["Avant une plaisanterie piquante, penser à celui qui la reçoit.",
      "Prévoir une promenade ou un voyage comme repos du corps et de l’esprit.",
      "Tenir ses promesses jusqu’au bout, même si un nouveau but est apparu."]),
    ("Le Capricorne sur la cuspide de la maison 1 donne à la personne un air adulte dès le jeune âge. Sa tenue et sa parole "
     "donnée lui gagnent la confiance.",
     ["Les vêtements sont sobres, et ce qui dure a la préférence.",
      "Les gens donnent souvent à cette personne plus que son âge.",
      "Avec le Capricorne à l’ascendant, les plaisanteries sont rares devant des inconnus, mais l’humour est sec entre "
      "proches."],
     ["Planifier le repos aussi sérieusement que le travail.",
      "Demander de l’aide sans attendre que tout devienne très difficile.",
      "Fêter les petites réussites, pas seulement les grandes."]),
    ("Le Verseau sur la cuspide de la maison 1 donne un air indépendant et un style à soi. La personne se plie rarement à la mode "
     "ou aux attentes.",
     ["La tenue peut différer de toutes les autres dans la pièce, sans même que ce soit voulu.",
      "La conversation est facile avec n’importe qui, mais parler de sentiments l’est moins.",
      "Avec le Verseau à l’ascendant, l’apparence est souvent plus calme que l’état intérieur."],
     ["Expliquer à ses proches pourquoi la liberté est nécessaire, pour que la distance ne passe pas pour de la froideur.",
      "Avoir un projet ou une communauté où ses idées servent aux autres.",
      "Remarquer ses sentiments, même s’il est plus facile de les penser."]),
    ("Les Poissons sur la cuspide de la maison 1 rendent la personne réceptive à l’humeur qui l’entoure. Elle semble absorber "
     "l’atmosphère de chaque lieu où elle entre.",
     ["Le mal-être de quelqu’un se perçoit avant le premier mot.",
      "La manière d’être change facilement selon la compagnie.",
      "Avec les Poissons à l’ascendant, les lieux bruyants fatiguent vite."],
     ["Après un lieu bondé, s’accorder un moment de silence pour récupérer.",
      "Confronter ses impressions aux faits avant de décider.",
      "Avoir une activité créative où les sentiments peuvent sortir."]),
])

HS[2] = _hs([
    ("Le Bélier sur la cuspide de la maison 2 lie la valeur personnelle à ce que l’on a obtenu soi-même. L’argent signifie "
     "d’abord la liberté d’agir.",
     ["Un travail avec une prime au résultat plaît à cette personne.",
      "Un gros achat se fait souvent le jour même où l’envie en vient.",
      "Dépendre financièrement des autres est douloureux."],
     ["Attendre un jour avant un gros achat.",
      "Avoir une réserve à part, à laquelle on ne touche pas par caprice.",
      "Chercher un travail où le lien entre l’effort et le gain se voit."]),
    ("Le Taureau sur la cuspide de la maison 2 lie le sentiment de sécurité à ce que l’on peut toucher. Ce n’est pas le chiffre "
     "du compte qui compte pour la personne, mais ce qu’il permet : un toit, une bonne cuisine, du confort.",
     ["Les prix se comparent longtemps, mais sans lésiner sur ce qui durera des années.",
      "Un talent lié aux mains, au goût ou à la voix est fréquent chez cette personne.",
      "Prêter de l’argent ne plaît guère, et emprunter encore moins."],
     ["Tenir un relevé simple pour voir grandir ses économies.",
      "Trier de temps en temps ses affaires et se défaire de ce qui ne sert plus.",
      "Développer un métier ou un savoir-faire que l’on peut vendre."]),
    ("Les Gémeaux sur la cuspide de la maison 2 font du savoir et des contacts le capital principal de la personne. Les revenus "
     "grandissent quand l’information circule.",
     ["Les bonnes adresses pour acheter moins cher sont connues, et volontiers partagées avec les amis.",
      "L’écriture, la vente, l’enseignement ou l’intermédiation peuvent rapporter.",
      "Un travail identique chaque jour lasse vite cette personne."],
     ["Réunir toutes ses sources de revenus dans un seul tableau.",
      "Surveiller les petits achats, que l’on oublie facilement.",
      "Faire de son don d’expliquer un service payé."]),
    ("Le Cancer sur la cuspide de la maison 2 lie l’argent au soin des siens. La personne se sent riche quand ses proches sont "
     "nourris et à l’abri.",
     ["Les objets qui portent une histoire familiale sont gardés, même sans grande valeur.",
      "L’humeur influe nettement sur les dépenses.",
      "La cuisine, le soin des personnes, les services à domicile ou l’immobilier peuvent faire vivre cette personne."],
     ["Séparer l’argent « pour tous » de l’argent « pour soi », afin de ne pas oublier ses propres besoins.",
      "Remarquer les achats qui servent à calmer l’anxiété.",
      "Mettre régulièrement une petite somme de côté, pas seulement après une nouvelle inquiétante."]),
    ("Le Lion sur la cuspide de la maison 2 lie la valeur personnelle à la dignité. La personne veut que sa prospérité se voie.",
     ["Offrir des cadeaux et inviter ses amis fait plaisir.",
      "Un seul objet de luxe vaut mieux, pour cette personne, que plusieurs médiocres.",
      "Un travail payé trop peu blesse."],
     ["Connaître sa valeur sur le marché et la dire à voix haute.",
      "Fixer un montant mensuel pour les cadeaux et les fêtes.",
      "Chercher un travail où les autres peuvent voir son talent."]),
    ("La Vierge sur la cuspide de la maison 2 lie la valeur de la personne à son utilité. L’argent est le prix d’un travail bien "
     "fait.",
     ["Les dépenses du mois sont connues au centime près.",
      "Augmenter le prix de ses services demande une longue hésitation.",
      "Les achats de cette personne sont pratiques et rarement regrettés."],
     ["Une fois par an, comparer le prix de son travail à celui du marché.",
      "Laisser dans le budget de la place au plaisir, pas seulement aux besoins.",
      "Se fier aux compétences que l’on a déjà au lieu d’attendre une formation parfaite."]),
    ("La Balance sur la cuspide de la maison 2 lie l’argent à l’échange équitable. La personne gagne mieux là où les accords sont "
     "équilibrés et l’ambiance agréable.",
     ["L’art, les vêtements ou la décoration coûtent plus que prévu.",
      "Marchander déplaît à cette personne, par peur de paraître avide.",
      "Les questions d’argent se discutent souvent avec un proche."],
     ["S’accorder sur le paiement à l’avance et par écrit.",
      "Décider soi-même des grosses dépenses, pas seulement sur le conseil de quelqu’un.",
      "Voir son goût comme une compétence que l’on peut payer."]),
    ("Le Scorpion sur la cuspide de la maison 2 lie l’argent à la maîtrise de sa propre vie. La personne garde ses finances pour "
     "elle et n’aime pas en parler.",
     ["Certaines économies ne sont connues que des plus proches.",
      "Perdre beaucoup puis tout rebâtir est possible, chaque fois avec plus de prudence.",
      "Une vive anxiété naît quand un autre gère l’argent de cette personne."],
     ["Avoir un plan clair en cas de problèmes financiers.",
      "Partager au moins le tableau général de ses finances avec quelqu’un de confiance.",
      "Remarquer quand l’envie de contrôler l’argent devient peur de le dépenser."]),
    ("Le Sagittaire sur la cuspide de la maison 2 lie l’argent à l’espace et à la liberté. Ce n’est pas accumuler qui compte pour "
     "la personne, mais l’endroit où l’argent peut la mener.",
     ["Livres, cours et voyages sont des dépenses faites avec plaisir.",
      "La conviction que l’argent viendra est forte, et il vient souvent.",
      "L’enseignement, l’édition ou le travail avec l’étranger peuvent faire vivre cette personne."],
     ["Noter ses dépenses au moins pendant un mois pour voir le tableau réel.",
      "Se fixer des buts financiers avec un montant et une date.",
      "Avoir une réserve qui permette de saisir une occasion inattendue."]),
    ("Le Capricorne sur la cuspide de la maison 2 lie l’argent à la responsabilité envers l’avenir. La personne est calme quand "
     "elle a un plan pour des années.",
     ["L’épargne commence tôt, et les dépenses par caprice sont rares.",
      "Une dette est pour cette personne une obligation sérieuse, à rembourser au plus vite.",
      "Un objet neuf ne s’achète que pour remplacer ce qui est usé."],
     ["S’autoriser des achats agréables sans culpabilité.",
      "Voir l’épargne comme un moyen, non comme une fin.",
      "Revoir son plan financier une fois par an, pas tous les jours."]),
    ("Le Verseau sur la cuspide de la maison 2 donne à la personne ses propres idées sur la valeur des choses. Elle se passe "
     "facilement de ce que d’autres jugent indispensable.",
     ["Les objets se partagent sans hésiter avec les amis ou la communauté.",
      "Des revenus irréguliers n’inquiètent pas beaucoup cette personne.",
      "Les nouvelles façons de payer et de gagner de l’argent éveillent sa curiosité."],
     ["Avoir une réserve pour les mois sans revenus.",
      "Tester les idées financières nouvelles avec de petites sommes.",
      "Nommer clairement, pour soi, ce qui a vraiment de la valeur."]),
    ("Les Poissons sur la cuspide de la maison 2 lient l’argent à la confiance et à la compassion. La personne donne facilement et "
     "ne se rappelle pas toujours où l’argent est parti.",
     ["Refuser un prêt est difficile pour cette personne.",
      "L’art, l’aide aux autres ou un travail lié à l’eau peuvent rapporter.",
      "Demander à être payé éveille un sentiment de culpabilité."],
     ["Noter ses prêts et convenir d’une date de remboursement.",
      "Avoir quelqu’un qui aide à regarder les grosses dépenses avec calme.",
      "Décider d’un montant pour aider les autres et ne pas le dépasser."]),
])

HS[3] = _hs([
    ("Le Bélier sur la cuspide de la maison 3 change la conversation en compétition. La personne réagit vite et dit la première ce "
     "qu’elle pense.",
     ["Quand un sujet passionne, l’autre se fait interrompre sans même que cela se remarque.",
      "Avec les frères et sœurs, s’il y en a, la rivalité est souvent forte.",
      "Les déplacements en ville sont rapides, et attendre un bus est un supplice pour cette personne."],
     ["Écouter l’autre jusqu’au bout de sa phrase.",
      "Relire un message écrit dans le feu de l’émotion avant de l’envoyer.",
      "Apprendre par la pratique et par des cours courts et intensifs."]),
    ("Le Taureau sur la cuspide de la maison 3 donne une parole calme, qui a du poids. La personne ne dit pas grand-chose, mais "
     "ses mots restent.",
     ["Être pressé de répondre déplaît à cette personne.",
      "La voix est agréable, et la lecture à voix haute réussie.",
      "Les mêmes itinéraires servent pendant des années."],
     ["Se donner du temps pour répondre, et le dire honnêtement.",
      "Apprendre du neuf avec les mains : notes, dessins, maquettes.",
      "Changer de temps en temps un itinéraire connu pour voir autre chose."]),
    ("Les Gémeaux sur la cuspide de la maison 3 rendent encore plus vifs les conversations, les messages et les trajets en ville. "
     "La personne est toujours en contact.",
     ["Plusieurs livres se lisent à la fois, et tous ne sont pas terminés.",
      "Le téléphone est plein de discussions, et presque toutes reçoivent une réponse.",
      "Les voisins, les commerçants et les nouvelles de la rue sont bien connus de cette personne."],
     ["Couper les notifications une heure ou deux par jour.",
      "Terminer au moins un cours parmi tous ceux que l’on a commencés.",
      "Écrire en quelques phrases l’essentiel de ce que l’on a lu."]),
    ("Le Cancer sur la cuspide de la maison 3 lie la conversation aux sentiments. La personne se rappelle moins ce qui a été dit "
     "que le ton sur lequel c’était dit.",
     ["Un mot blessant reste longtemps en mémoire, même dit en passant.",
      "Les voisins ou les frères et sœurs sont souvent très proches de cette personne.",
      "Apprendre est plus facile dans une ambiance chaleureuse que sous pression."],
     ["Demander ce que l’autre voulait dire avant de se vexer.",
      "Tenir un journal pour mettre ses sentiments en mots.",
      "Choisir des professeurs et des cours où l’on se sent en sécurité."]),
    ("Le Lion sur la cuspide de la maison 3 donne le don de raconter. La personne parle d’une façon que l’on aime écouter.",
     ["Une histoire s’orne de détails pour devenir plus vivante.",
      "À l’école, répondre devant la classe était un plaisir.",
      "Parler de sa ville et de ses proches plaît à cette personne."],
     ["Laisser parler les autres et leur poser des questions.",
      "Employer son don de conteur dans des exposés, des textes ou des cours.",
      "Prendre les objections comme un échange d’idées, non comme un défi."]),
    ("La Vierge sur la cuspide de la maison 3 rend le langage précis. La personne aime que les choses soient appelées par leur "
     "nom.",
     ["Les fautes sur les enseignes et les menus sautent aux yeux.",
      "Listes, modes d’emploi et pense-bêtes s’écrivent en nombre.",
      "Une conversation importante est préparée avec soin par cette personne."],
     ["Vérifier si l’autre a vraiment besoin de la correction.",
      "Faire de son don d’expliquer pas à pas des modes d’emploi pour les autres.",
      "Reposer l’esprit de l’analyse par une promenade sans téléphone."]),
    ("La Balance sur la cuspide de la maison 3 donne à la personne l’art de la conversation. Elle cherche des mots qui ne blessent "
     "pas.",
     ["Une critique s’adoucit d’un compliment.",
      "Dans les disputes entre amis, le rôle de faire la paix revient souvent à cette personne.",
      "Étudier à deux ou en groupe est un plaisir."],
     ["Donner son avis en premier, au moins quelquefois.",
      "Dire « non » en peu de mots, sans longues explications.",
      "Noter le pour et le contre quand une décision traîne."]),
    ("Le Scorpion sur la cuspide de la maison 3 donne un esprit vigilant et des paroles mesurées. La personne entend ce qui reste "
     "entre les lignes.",
     ["Les questions que d’autres n’osent pas poser sont posées.",
      "Cette personne garde les secrets des autres et confie rarement les siens.",
      "Les relations avec les frères et sœurs, s’il y en a, peuvent être difficiles mais profondes."],
     ["Partager ses pensées avant qu’elles ne s’accumulent en tension.",
      "Choisir des sujets d’étude qui demandent de la profondeur : psychologie, recherche.",
      "Remarquer quand le soupçon devance les faits."]),
    ("Le Sagittaire sur la cuspide de la maison 3 élargit les conversations de tous les jours jusqu’aux grands sujets. D’une "
     "question pratique, la personne passe facilement à la philosophie.",
     ["Les langues s’apprennent pour voyager et rencontrer des gens.",
      "La réponse est souvent un proverbe ou un exemple vécu.",
      "Un petit voyage de week-end est toujours bienvenu pour cette personne."],
     ["Vérifier les détails avant de parler avec assurance.",
      "Faire de ses voyages un apprentissage : notes, photos, questions.",
      "Écouter les autres sans vouloir leur enseigner aussitôt."]),
    ("Le Capricorne sur la cuspide de la maison 3 rend la parole pratique et fait de l’étude un moyen pour un but. La personne "
     "parle quand elle a quelque chose à dire.",
     ["Les messages sont brefs et vont à l’essentiel.",
      "Très tôt, les plus jeunes, frères et sœurs ou enfants du quartier, ont pu être sous sa responsabilité.",
      "Cette personne apprend mieux quand elle voit à quoi cela servira."],
     ["S’autoriser des conversations légères, sans aucun but.",
      "Se fixer des buts d’étude pour l’année et suivre ses progrès.",
      "Se rappeler que poser des questions n’est pas un signe de faiblesse."]),
    ("Le Verseau sur la cuspide de la maison 3 donne des associations inattendues. La personne pense par bonds et adore les "
     "nouvelles façons de communiquer.",
     ["Les nouvelles applications et les nouveaux programmes sont essayés avant tout le monde.",
      "Discuter se fait par curiosité plus que pour gagner.",
      "Cette personne trouve un terrain commun avec des voisins de tout âge."],
     ["Expliquer le fil de sa pensée pour que les autres puissent suivre.",
      "Apprendre dans des communautés en ligne et des groupes d’intérêt.",
      "Noter tout de suite les idées inattendues."]),
    ("Les Poissons sur la cuspide de la maison 3 rendent le langage imagé. La personne comprend plus qu’elle ne peut expliquer.",
     ["La mémoire passe par les images, la musique et les émotions.",
      "Ce que l’autre veut dire se devine souvent.",
      "En chemin, cette personne peut se perdre, ou oublier de petits accords."],
     ["Noter les accords et les dates.",
      "Apprendre avec des dessins, des schémas et des couleurs.",
      "Redemander si l’on n’est pas sûr d’avoir bien compris."]),
])

HS[4] = _hs([
    ("Le Bélier sur la cuspide de la maison 4 fait du foyer un lieu où rassembler ses forces avant de nouveaux pas. Avoir son "
     "propre territoire à la maison compte pour la personne.",
     ["L’envie d’une chambre ou d’un logement à soi vient tôt.",
      "Les disputes familiales s’enflamment vite et retombent aussi vite.",
      "Dès que cette personne a besoin de changement, les meubles bougent ou des travaux commencent."],
     ["Avoir chez soi un endroit où s’isoler.",
      "Fixer les règles de la maison dans le calme, pas en pleine colère.",
      "Dépenser son énergie dehors, par le sport ou la marche."]),
    ("Le Taureau sur la cuspide de la maison 4 cherche dans le foyer une stabilité solide. La personne veut vivre longtemps au même "
     "endroit.",
     ["Les déménagements coûtent, et l’on met du temps à se sentir bien dans un nouveau logement.",
      "La cuisine maison, un jardin, des plantes en pot ou un terrain à soi font plaisir.",
      "Les objets et les recettes de famille sont conservés par cette personne."],
     ["Garder les rituels de la maison : un dîner ensemble, un petit-déjeuner du dimanche.",
      "Investir dans son foyer peu à peu, étape par étape.",
      "En cas de déménagement, emporter des objets qui rendent le sentiment d’être chez soi."]),
    ("Les Gémeaux sur la cuspide de la maison 4 rendent le foyer vivant et changeant. La personne se sent chez elle là où il y a "
     "quelqu’un avec qui parler.",
     ["Plusieurs déménagements, ou une vie entre deux logements, sont possibles.",
      "L’enfance a pu être pleine de parents, de voisins et d’invités.",
      "Livres, revues ou notes s’accumulent chez cette personne."],
     ["Avoir chez soi un coin tranquille pour se reposer des conversations.",
      "Écrire les histoires de famille tant qu’il y a quelqu’un à interroger.",
      "Lors d’un déménagement, garder au moins une habitude qui revient chaque jour."]),
    ("Le Cancer sur la cuspide de la maison 4 fait de la mémoire familiale le principal appui de la personne. Elle emporte avec "
     "elle les habitudes, les plats et les mots de son enfance.",
     ["Photos, lettres et objets des aînés sont gardés avec soin.",
      "Les réunions de famille tournent souvent autour de cette personne.",
      "Le moindre désaccord à la maison se ressent vivement."],
     ["Séparer ses propres besoins de ce qu’attend la famille.",
      "Avoir un endroit où se sentir chez soi, même loin de sa famille.",
      "Parler des parts douloureuses du passé familial avec quelqu’un de confiance."]),
    ("Le Lion sur la cuspide de la maison 4 lie le foyer à la fierté. La personne veut que l’on aime venir chez elle.",
     ["Recevoir des invités et organiser des fêtes à la maison fait plaisir.",
      "En famille, le dernier mot lui revient souvent, même si personne ne le dit tout haut.",
      "La décoration reçoit plus d’efforts que le confort."],
     ["Partager les décisions de la maison avec les autres membres de la famille.",
      "Aménager chez soi un coin créatif.",
      "Se rappeler que la famille apprécie les jours ordinaires, pas seulement les fêtes."]),
    ("La Vierge sur la cuspide de la maison 4 lie le sentiment d’être chez soi à une maison bien tenue. La personne se détend quand "
     "tout est à sa place.",
     ["La place de chaque objet est connue, et le moindre déplacement se remarque.",
      "Des parents âgés ou des animaux reçoivent souvent les soins de cette personne.",
      "Un logement petit mais pratique lui convient mieux."],
     ["Laisser chez soi un endroit que l’on n’est pas obligé de ranger.",
      "Partager les tâches de la maison avec justice au lieu de tout faire soi-même.",
      "Remarquer quand le ménage devient une façon de faire taire l’anxiété."]),
    ("La Balance sur la cuspide de la maison 4 cherche l’équilibre au foyer. La personne veut que la maison soit confortable pour "
     "tous.",
     ["Le choix des meubles et de la couleur des murs prend beaucoup de temps.",
      "Les conflits familiaux sont adoucis, et les disputes à table insupportables.",
      "Vivre sans compagnie attire rarement cette personne."],
     ["Exprimer son désaccord à la maison avec calme, mais à temps.",
      "Égayer la maison de fleurs, de lumière et de musique.",
      "Se rappeler que la paix en famille ne doit pas reposer sur ses seules concessions."]),
    ("Le Scorpion sur la cuspide de la maison 4 fait du foyer un lieu d’intimité totale. La personne ferme sa porte aux étrangers et "
     "n’aime pas les visites imprévues.",
     ["Sur sa famille, cette personne en sait plus qu’elle ne le laisse voir.",
      "Une crise familiale a pu changer son regard sur le foyer.",
      "Le repos à la maison ne vient que si l’on s’y sent complètement en sécurité."],
     ["Explorer l’histoire familiale : conversations, archives, photos.",
      "Consulter un thérapeute si les sujets familiaux font mal.",
      "Aménager chez soi un endroit où personne n’entre sans invitation."]),
    ("Le Sagittaire sur la cuspide de la maison 4 lie le sentiment des racines à la foi et à la vision du monde de la famille. Ce ne "
     "sont pas les murs qui portent la personne, mais les convictions emportées de la maison.",
     ["Vivre dans une autre ville ou un autre pays que ses parents est possible.",
      "La famille a pu mêler des cultures, des langues ou des croyances différentes.",
      "Un logement aux grandes fenêtres, avec une vue au loin, plaît à cette personne."],
     ["Avoir chez soi des objets de voyage qui rappellent combien le monde est vaste.",
      "Recevoir des invités d’autres villes et d’autres pays.",
      "Décider de ce que le foyer signifie pour soi, quelle que soit l’adresse."]),
    ("Le Capricorne sur la cuspide de la maison 4 lie le foyer à la structure et à la tradition. La personne a appris tôt les règles "
     "de sa famille.",
     ["Son propre logement est traité comme un projet à long terme.",
      "La maturité et les responsabilités familiales ont pu venir très tôt.",
      "Les traditions familiales, même strictes, ont de la valeur pour cette personne."],
     ["Ajouter de la chaleur et des moments insouciants à la maison.",
      "Revoir les règles familiales et garder celles qui conviennent vraiment.",
      "S’autoriser à se reposer à la maison, pas seulement à y travailler."]),
    ("Le Verseau sur la cuspide de la maison 4 donne un besoin d’espace jusque dans le foyer. La personne aime que chacun, en "
     "famille, vive sa propre vie.",
     ["La décoration change souvent, et les meubles se déplacent.",
      "Des appareils que les voisins n’ont pas se trouvent à la maison.",
      "Partager un logement avec des amis convient bien à cette personne."],
     ["S’accorder avec ceux qui vivent à la maison sur le temps et l’espace de chacun.",
      "Construire le lien familial par des intérêts communs, pas seulement par le devoir.",
      "Avoir chez soi un endroit pour ses expériences et ses loisirs."]),
    ("Les Poissons sur la cuspide de la maison 4 font du foyer un refuge loin du bruit du monde. La personne a besoin chez elle de "
     "silence et de douceur.",
     ["Les odeurs et les sons de la maison d’enfance restent longtemps en mémoire.",
      "Vivre près de l’eau est une réalité ou un rêve.",
      "Il est parfois difficile, pour cette personne, de sentir où finissent les besoins de la famille et où commencent les "
      "siens."],
     ["Avoir chez soi un endroit pour le silence, la musique ou la prière.",
      "Convenir clairement avec la famille de l’aide que l’on peut donner.",
      "Remarquer quand le passé de la famille est idéalisé."]),
])

HS[5] = _hs([
    ("Le Bélier sur la cuspide de la maison 5 apporte l’envie de gagner, même au jeu. Les passions s’enflamment vite.",
     ["Le sport, les compétitions et les jeux rapides font plaisir.",
      "En amour, le premier pas vient de cette personne.",
      "Un loisir est abandonné dès qu’il devient une routine."],
     ["Choisir des activités avec un but clair : une course, une exposition, un tournoi.",
      "Jouer pour le jeu, pas seulement pour gagner.",
      "Donner au moins un mois à une nouvelle activité avant d’y renoncer."]),
    ("Le Taureau sur la cuspide de la maison 5 lie la joie aux sens du corps. La personne savoure lentement et à fond.",
     ["Cuisiner, jardiner, modeler ou coudre font son bonheur.",
      "En amour, une longue observation vient d’abord, puis une loyauté profonde.",
      "Un même loisir peut accompagner cette personne pendant des années."],
     ["Réserver chaque semaine du temps pour faire quelque chose de ses mains.",
      "Ne pas remettre le plaisir à « un jour » : un bon dîner ou un concert comptent aussi.",
      "Partager ce que l’on fait : l’offrir, le vendre, le montrer."]),
    ("Les Gémeaux sur la cuspide de la maison 5 font d’un jeu de mots et d’idées le meilleur divertissement. La personne savoure une "
     "conversation intéressante.",
     ["Mots croisés, jeux de société et concours de culture générale ont beaucoup de charme.",
      "En amour, les messages sont longs et les conversations nombreuses.",
      "Plusieurs loisirs à la fois sont habituels pour cette personne."],
     ["Écrire : un journal, des poèmes, de courts textes.",
      "Trouver de la compagnie pour les jeux et les quiz.",
      "Choisir une activité principale par saison."]),
    ("Le Cancer sur la cuspide de la maison 5 lie la joie à la proximité. La personne crée pour ceux qu’elle aime.",
     ["Préparer une fête pour ses proches se fait avec tout son cœur.",
      "En amour, l’autre est soigné comme un membre de la famille.",
      "Cette personne se rappelle bien les jeux et les amusements de son enfance."],
     ["Créer chez soi : cuisiner, prendre des photos, tenir un album de famille.",
      "Remarquer quand le soin, en amour, devient surprotection.",
      "Garder du temps pour jouer, avec des enfants s’il y en a, ou avec des amis."]),
    ("Le Lion sur la cuspide de la maison 5 fait de la création et de l’amour une façon de dire « me voici ». La personne met tout "
     "son cœur dans ce qu’elle aime faire.",
     ["Chanter, danser ou jouer la comédie à une fête de famille est un plaisir.",
      "En amour, les gestes sont grands et les cadeaux beaux.",
      "Un éloge de sa création réjouit beaucoup cette personne."],
     ["Trouver un public pour sa création : un club, une scène, un blog.",
      "Créer même quand personne ne regarde.",
      "Donner de l’attention aussi généreusement que l’on aime en recevoir."]),
    ("La Vierge sur la cuspide de la maison 5 lie le plaisir au savoir-faire. La personne est heureuse quand elle a réussi quelque "
     "chose.",
     ["La technique d’un loisir se polit pendant des années.",
      "En amour, les sentiments se montrent par des soins plus que par des mots.",
      "Sa propre création est jugée sévèrement par cette personne."],
     ["S’autoriser à créer de façon imparfaite, pour le plaisir de faire.",
      "S’inscrire à un atelier d’artisanat.",
      "Dire ses sentiments à voix haute au lieu de ne les montrer que par des gestes."]),
    ("La Balance sur la cuspide de la maison 5 fait du plaisir une affaire de goût et de mesure. La personne choisit des "
     "divertissements où chacun est à l’aise.",
     ["Une table bien mise et une musique accordée à la soirée se remarquent.",
      "En amour, la réciprocité et la délicatesse comptent plus qu’une passion orageuse.",
      "Cette personne s’amuse rarement sans compagnie et invite volontiers quelqu’un."],
     ["Essayer de créer en solo pour entendre son propre goût.",
      "Exprimer ses désirs dans les relations au lieu de seulement s’adapter.",
      "Aller au concert ou à une exposition quand l’inspiration manque."]),
    ("Le Scorpion sur la cuspide de la maison 5 lie le plaisir au mystère et au risque. Le caché ou l’interdit attire la personne.",
     ["Romans policiers, films psychologiques et énigmes font son plaisir.",
      "En amour, la relation est protégée des regards.",
      "Les expériences difficiles peuvent devenir de l’art entre les mains de cette personne."],
     ["Choisir une création qui donne une issue aux sentiments forts : écriture, théâtre, musique.",
      "Parler de la jalousie avec l’autre avant qu’elle ne grandisse.",
      "Garder sous contrôle les paris risqués."]),
    ("Le Sagittaire sur la cuspide de la maison 5 lie la joie à la découverte. La personne s’amuse en se lançant dans du neuf.",
     ["Les vacances ont un itinéraire : une randonnée, une descente en radeau, une ville nouvelle.",
      "En amour, les aventures partagées valent mieux que les soirées à la maison.",
      "Apprendre aux autres ce que l’on adore est un plaisir pour cette personne."],
     ["Faire d’une passion un projet d’apprentissage : un cours, un exposé, un club.",
      "Penser à la sécurité en sport et en voyage.",
      "Partager ses découvertes avec ses proches."]),
    ("Le Capricorne sur la cuspide de la maison 5 lie le plaisir au devoir accompli. La personne s’autorise à s’amuser quand le "
     "travail est terminé.",
     ["Les loisirs choisis peuvent, avec le temps, rapporter de l’argent.",
      "En amour, rien ne presse, et le temps met les sentiments à l’épreuve.",
      "Dans l’enfance, cette personne a pu être plus sérieuse que les autres."],
     ["Inscrire le repos à l’agenda, comme un rendez-vous.",
      "Faire ce qui plaît, même sans aucun bénéfice.",
      "S’autoriser à jouer et à rire sans souci."]),
    ("Le Verseau sur la cuspide de la maison 5 lie le plaisir à la bonne compagnie et à la liberté. La personne s’amuse le plus parmi "
     "ceux qui partagent ses idées.",
     ["La technologie, la science ou l’art numérique la passionnent.",
      "En amour, il compte que chacun garde sa propre vie.",
      "Jeux et fêtes entre amis s’organisent facilement avec cette personne."],
     ["Trouver un club ou une communauté autour de ses intérêts.",
      "Parler sans détour à l’autre de son besoin de liberté.",
      "Essayer la création dans des formats nouveaux, pas seulement classiques."]),
    ("Les Poissons sur la cuspide de la maison 5 lient le plaisir à la plongée dans quelque chose de plus grand : la musique, un "
     "film, un sentiment. La personne perd la notion du temps quand quelque chose l’absorbe.",
     ["Écouter de la musique ou regarder l’eau peut durer des heures.",
      "En amour, le meilleur de l’autre se voit, et ses défauts passent inaperçus.",
      "Une création qui aide les autres attire cette personne."],
     ["Avoir une pratique créative qui n’a pas besoin de résultat.",
      "Laisser le temps mettre ses sentiments à l’épreuve avant de grandes promesses.",
      "Poser des limites aux divertissements qui absorbent : séries, jeux."]),
])

HS[6] = _hs([
    ("Le Bélier sur la cuspide de la maison 6 demande au quotidien du mouvement et un rythme rapide. La personne travaille par élans "
     "et ne supporte pas les temps morts.",
     ["Une tâche commence tout de suite, sans longue préparation.",
      "Au travail, les collègues lents irritent vite.",
      "Une coupure ou un coup peuvent arriver quand cette personne se dépêche."],
     ["Alterner le travail intense et de courtes pauses.",
      "S’échauffer avant l’effort physique.",
      "Diviser une longue tâche en étapes courtes, chacune avec son délai."]),
    ("Le Taureau sur la cuspide de la maison 6 lie le travail au confort et à un rythme stable. La personne a besoin d’une journée "
     "sans changements brusques.",
     ["Les repas sont à heure fixe, et y toucher déplaît.",
      "Au travail, la tâche est terminée même quand d’autres ont renoncé.",
      "Un bon siège et une bonne lumière aident cette personne à travailler mieux."],
     ["Aménager un lieu de travail où le corps est à l’aise.",
      "Introduire les changements dans la routine peu à peu.",
      "Ajouter du mouvement à la journée, car le travail assis fatigue vite."]),
    ("Les Gémeaux sur la cuspide de la maison 6 rendent le quotidien agile. La personne passe vite d’une tâche à l’autre.",
     ["Le bureau est couvert de listes, de papiers collants et de notes.",
      "Toutes les nouvelles de l’équipe arrivent jusqu’à cette personne.",
      "Le travail porte souvent sur des textes, des documents ou des échanges."],
     ["Regrouper les tâches semblables pour passer moins souvent de l’une à l’autre.",
      "Faire des pauses loin des écrans.",
      "Respirer lentement quand les pensées s’accélèrent."]),
    ("Le Cancer sur la cuspide de la maison 6 lie le quotidien au soin. Collègues, animaux ou personnes à charge sont soignés comme "
     "une famille.",
     ["Des plats faits maison arrivent au travail et se partagent.",
      "Le travail avance moins bien quand l’équipe est tendue.",
      "Un animal très attaché peut vivre auprès de cette personne."],
     ["Séparer les problèmes du travail et les problèmes personnels.",
      "Rendre son lieu de travail accueillant.",
      "Remarquer comment l’humeur agit sur l’appétit et le sommeil."]),
    ("Le Lion sur la cuspide de la maison 6 demande de la dignité au travail. La personne veut être fière de ce qu’elle fait chaque "
     "jour.",
     ["Même les tâches de routine sont faites comme si quelqu’un allait les noter.",
      "Un apport passé inaperçu blesse cette personne.",
      "Diriger l’équipe de façon informelle lui revient souvent."],
     ["Trouver dans le travail quotidien la part qui donne une joie créative.",
      "Parler de ses résultats à sa hiérarchie ou à ses collègues.",
      "Ne pas tout porter seulement pour prouver que l’on peut."]),
    ("La Vierge sur la cuspide de la maison 6 change la journée en un système de petits réglages. La personne cherche sans cesse "
     "comment rendre le travail plus simple et plus précis.",
     ["Plannings, tableaux et listes de tâches se multiplient.",
      "Les ingrédients et les notices sont lus avec attention.",
      "La charge acceptée dépasse souvent ce qui était demandé à cette personne."],
     ["Laisser du temps libre dans son agenda.",
      "Décider du niveau de précision suffisant, et s’y arrêter.",
      "Porter ses inquiétudes de santé à un médecin au lieu de chercher des symptômes sur internet."]),
    ("La Balance sur la cuspide de la maison 6 cherche un partage équitable des obligations. La personne souffre quand le travail est "
     "mal réparti.",
     ["Proposer des tours de rôle ou des parts égales est un réflexe.",
      "Travailler sans compagnie déplaît, et un binôme se cherche souvent.",
      "Les conflits épuisent cette personne plus que la charge de travail."],
     ["Signaler à temps un partage injuste du travail.",
      "Prendre les décisions de travail sans attendre l’accord de tous.",
      "Alterner travail et repos à parts égales."]),
    ("Le Scorpion sur la cuspide de la maison 6 donne à la personne une ténacité sans faille au travail. Elle remonte jusqu’à la cause "
     "de chaque problème.",
     ["Le travail avance avec constance et en silence, jusqu’au bout.",
      "Les défauts cachés d’un processus se remarquent.",
      "L’épuisement peut durer longtemps sans que cette personne le montre."],
     ["Poser des limites à ses horaires et les respecter.",
      "Chercher un travail qui demande d’enquêter, d’analyser ou de restaurer.",
      "Prêter attention aux premiers signes de fatigue."]),
    ("Le Sagittaire sur la cuspide de la maison 6 change le quotidien en terrain d’apprentissage. La personne cherche toujours quelque "
     "chose de nouveau à apprendre au travail.",
     ["Les déplacements professionnels et le travail en route plaisent.",
      "Les nouveaux venus reçoivent des conseils, même sans les demander.",
      "Trop de charges acceptées peuvent mettre cette personne en retard."],
     ["Noter chaque promesse pour ne pas accepter plus que l’on ne peut.",
      "Faire du mouvement en plein air une part de sa routine.",
      "Ajouter au moins une tâche nouvelle par mois au travail habituel."]),
    ("Le Capricorne sur la cuspide de la maison 6 lie le quotidien à la responsabilité envers les autres. La personne ne s’autorise à "
     "décevoir personne.",
     ["L’arrivée au travail est plus matinale, et le départ plus tardif que pour les autres.",
      "Avec les années vient la maîtrise du métier.",
      "La fatigue est ignorée jusqu’à ce que le corps oblige cette personne à s’arrêter."],
     ["Faire régulièrement des bilans de santé, pas seulement quand quelque chose fait mal.",
      "Confier certaines tâches à d’autres.",
      "Séparer le temps de travail du temps personnel."]),
    ("Le Verseau sur la cuspide de la maison 6 lie le quotidien à une équipe d’égaux. La personne travaille mieux là où elle peut "
     "donner son avis.",
     ["Quand il existe une meilleure façon, le changement est proposé.",
      "Le travail à distance convient bien à cette personne.",
      "Le sommeil et les repas peuvent être irréguliers."],
     ["Garder au moins quelques habitudes fixes dans un horaire changeant.",
      "Chercher une équipe qui apprécie les idées neuves.",
      "Expliquer ses propositions d’une façon que les autres puissent accepter."]),
    ("Les Poissons sur la cuspide de la maison 6 rendent le quotidien moins prévisible. La personne travaille selon son humeur et ne "
     "suit pas toujours un horaire.",
     ["Cette personne peut oublier un repas quand quelque chose l’absorbe.",
      "La tension des collègues se perçoit, et pèse sur ses propres épaules.",
      "Le travail touche souvent à des personnes qui ont besoin d’aide, ou à l’art."],
     ["Mettre des rappels pour l’eau, les repas et les pauses.",
      "Écrire un plan pour la journée afin de ne pas disperser son énergie.",
      "Après une journée difficile, avoir un rituel de récupération : une douche, du silence, une promenade."]),
])

HS[7] = _hs([
    ("Le Bélier sur la cuspide de la maison 7 fait des relations le lieu où la personne apprend à se défendre. L’autre éveille son "
     "esprit combatif.",
     ["Le partenaire ou l’associé choisi a souvent du caractère.",
      "Cette personne décide vite d’une alliance ou d’un marché.",
      "La compétition avec les rivaux se fait au grand jour."],
     ["Convenir de qui s’occupe de quoi dans le couple ou un projet commun.",
      "Prendre un jour de réflexion avant de signer un contrat.",
      "Distinguer une discussion sur le fond d’une lutte pour passer devant."]),
    ("Le Taureau sur la cuspide de la maison 7 mène la personne vers des partenaires qui ont les pieds sur terre. Elle apprécie ceux "
     "qui savent gérer le concret.",
     ["La façon dont l’autre traite l’argent et les objets se remarque.",
      "Mettre fin à une relation prend longtemps, même quand la joie n’y est plus.",
      "En affaires, cette personne négocie avec calme et insistance."],
     ["Parler ouvertement avec l’autre des dépenses communes.",
      "Remarquer quand l’habitude tient la relation plus que le sentiment.",
      "Mettre par écrit les accords sur les biens."]),
    ("Les Gémeaux sur la cuspide de la maison 7 font du couple une alliance de deux curieux. Les partenaires pleins d’esprit et jeunes "
     "de cœur attirent la personne.",
     ["Plusieurs associés, sur des projets différents, sont possibles.",
      "Avant de décider, cette personne discute beaucoup avec l’autre.",
      "Les accords viennent facilement, mais les petites lignes ne sont pas toujours lues."],
     ["Lire les contrats en entier avant de signer.",
      "Parler d’idées avec l’autre, pas seulement du quotidien.",
      "Remarquer quand la légèreté, dans la relation, empêche de parler de choses sérieuses."]),
    ("Le Cancer sur la cuspide de la maison 7 rend la personne très sensible à l’humeur de l’autre. Elle perçoit les changements dans "
     "la relation avant que quiconque en parle.",
     ["Les dates importantes de l’autre, ses plats préférés et ses petites habitudes restent en mémoire.",
      "Cette personne se vexe en silence et attend que l’autre devine.",
      "En affaires, une vieille connaissance compte plus que des conditions avantageuses."],
     ["Mettre en mots ce qui fait mal au lieu d’attendre que l’autre le devine.",
      "Avoir des activités et des amitiés à soi hors du couple.",
      "Vérifier ses associés, même s’ils sont comme de la famille."]),
    ("Le Lion sur la cuspide de la maison 7 mène la personne vers des partenaires brillants et sûrs d’eux. À leurs côtés, elle se sent "
     "plus de force.",
     ["Le partenaire ou l’associé choisi attire les regards.",
      "Se montrer à deux en public fait plaisir à cette personne.",
      "Un manque d’estime de la part de l’autre provoque une vive réaction."],
     ["Féliciter l’autre pour des choses précises.",
      "Partager avec l’autre l’attention comme les décisions.",
      "Ne pas rivaliser avec l’autre pour savoir qui compte le plus."]),
    ("La Vierge sur la cuspide de la maison 7 fait du couple un effort commun. La personne investit dans une relation par les tâches de "
     "chaque jour.",
     ["Les petites habitudes de l’autre se remarquent, agréables ou agaçantes.",
      "Le partenaire choisi a souvent besoin d’aide.",
      "Cette personne vérifie avec soin les conditions d’un marché."],
     ["Partager les tâches de la maison avec justice.",
      "Remarquer quand aider l’autre devient le corriger.",
      "Dire à l’autre ce que l’on aime en lui, pas seulement ce qu’il devrait changer."]),
    ("La Balance sur la cuspide de la maison 7 fait des relations l’école principale de la personne. À travers l’autre, elle se voit "
     "plus clairement.",
     ["Les longues périodes sans couple sont rares : les relations viennent facilement.",
      "Négocier de façon que chaque partie soit satisfaite est un savoir-faire.",
      "Cette personne peut laisser trop de décisions à l’autre."],
     ["Tenir son propre avis, même si l’autre pense autrement.",
      "Vérifier si un marché est vraiment équilibré pour les deux parties.",
      "Avoir des activités à soi, qui ne dépendent pas de l’autre."]),
    ("Le Scorpion sur la cuspide de la maison 7 demande au couple tout ou rien. La personne choisit peu de partenaires, mais chaque "
     "union laisse en elle une marque profonde.",
     ["Le manque de sincérité de l’autre se perçoit aussitôt, même quand rien n’est dit.",
      "Dans un marché, cette personne vérifie longuement l’autre partie, puis tient l’accord jusqu’au bout.",
      "Les ruptures coûtent : le pardon est entier, ou le départ définitif."],
     ["Dire à voix haute la jalousie et les soupçons avant qu’ils ne deviennent un verdict.",
      "Convenir avec l’autre des limites : ce que chacun tient pour une trahison, et ce qui n’en est pas une.",
      "Dans les alliances professionnelles, écrire les conditions ; la vigilance ne dévore alors pas l’énergie."]),
    ("Le Sagittaire sur la cuspide de la maison 7 fait du couple un voyage partagé. La personne a besoin d’un partenaire avec qui "
     "grandir.",
     ["Le partenaire choisi peut lui apprendre quelque chose.",
      "Dans ses relations, cette personne parle sans détour, parfois trop.",
      "Les accords avec des associés d’autres pays se concluent facilement."],
     ["Partager avec l’autre un but ou un rêve.",
      "Parler franchement, mais avec douceur.",
      "Faire vérifier par un spécialiste les conditions des marchés à l’étranger."]),
    ("Le Capricorne sur la cuspide de la maison 7 lie les relations au devoir et au statut. La personne traite une union comme un "
     "projet sérieux.",
     ["Le partenaire choisi est souvent plus âgé ou plus expérimenté.",
      "Les sentiments se montrent rarement en public, mais la présence est sûre quand il y a du travail.",
      "Cette personne rédige ses contrats avec soin et les respecte."],
     ["Parler avec l’autre de sentiments, pas seulement de projets.",
      "Ne pas porter toute la responsabilité du couple.",
      "Fêter les réussites communes."]),
    ("Le Verseau sur la cuspide de la maison 7 mène la personne vers des partenaires indépendants et peu communs. Les gens qui ne "
     "ressemblent à personne l’intéressent.",
     ["Une relation à distance ou aux horaires inhabituels est possible.",
      "Le couple se donne des règles que d’autres couples n’ont pas.",
      "Cette personne collabore facilement avec des spécialistes d’autres domaines."],
     ["Parler honnêtement de ce que l’on attend de la relation.",
      "Ne pas confondre indépendance et froideur.",
      "Chercher des associés pour ses projets dans des communautés d’intérêts."]),
    ("Les Poissons sur la cuspide de la maison 7 donnent à la personne beaucoup de compassion pour l’autre. Elle peut renoncer à "
     "beaucoup pour leur union.",
     ["Le partenaire choisi est souvent quelqu’un à sauver.",
      "L’humeur de l’autre se perçoit à distance.",
      "En affaires, cette personne peut faire confiance plus qu’il ne faudrait."],
     ["Confronter les promesses du partenaire ou des associés aux faits.",
      "Se rappeler ses propres besoins dans la relation.",
      "Faire appel à un avocat ou à un conseiller pour les marchés sérieux."]),
])

HS[8] = _hs([
    ("Le Bélier sur la cuspide de la maison 8 donne du courage là où d’autres ont peur : les dettes, les pertes, l’intimité. La personne "
     "va droit vers le difficile.",
     ["Prêter de l’argent ou demander un crédit se décide vite.",
      "Dans l’intimité, la passion se vit avec impatience.",
      "Une décision qui dépend des autres met cette personne en colère."],
     ["Ne pas signer d’engagements financiers à la hâte.",
      "Changer la colère en action : un plan, du mouvement, une conversation.",
      "Parler de l’argent commun brièvement et honnêtement."]),
    ("Le Taureau sur la cuspide de la maison 8 lie ce qui est partagé au sens de la propriété. Savoir ce qui est à soi et ce qui est "
     "aux autres compte pour la personne.",
     ["Les objets hérités sont gardés, et leur sort se décide sans hâte.",
      "Dans l’intimité, le contact et la simple proximité comptent.",
      "Cette personne prend un crédit à contrecœur et le rembourse vite."],
     ["Avoir des accords écrits sur les biens communs.",
      "Se défaire peu à peu des objets qui portent des souvenirs douloureux.",
      "Dans une crise, soutenir le corps : sommeil, nourriture, silence."]),
    ("Les Gémeaux sur la cuspide de la maison 8 apportent curiosité et agilité au domaine des crises, de l’argent commun et de "
     "l’intimité. La personne aborde le difficile par des questions, non par le silence.",
     ["Avant de faire confiance, cette personne s’informe : elle demande, lit, compare.",
      "Avec l’argent commun et les accords, ce sont les messages, les notes et les contrats écrits qui sauvent.",
      "Le calme revient quand une peur peut être mise en mots au lieu d’être portée au-dedans."],
     ["Noter les accords sur l’argent commun et les relire une fois par an.",
      "Partager le difficile avec quelqu’un de confiance au lieu de tout garder dans sa tête.",
      "Chercher des explications : un livre ou une conversation avec un spécialiste enlèvent souvent la moitié de "
      "l’anxiété."]),
    ("Le Cancer sur la cuspide de la maison 8 fait de l’intimité une question de sécurité. La personne ne s’ouvre que si elle est "
     "certaine qu’on ne lui fera pas de mal.",
     ["Les affaires de proches disparus restent longtemps à la maison.",
      "Un héritage ou une aide de la famille sont possibles.",
      "Dans une crise, cette personne cherche la protection de murs connus."],
     ["S’autoriser le deuil aussi longtemps qu’il le faut.",
      "Parler à l’avance des questions d’argent de la famille.",
      "Avoir quelqu’un à appeler dans un moment difficile."]),
    ("Le Lion sur la cuspide de la maison 8 lie l’intimité à la dignité. La personne s’ouvre quand elle se sent appréciée.",
     ["Emprunter de l’argent coûte à cette personne, parce que sa fierté en souffre.",
      "Dans l’intimité, le don de soi est généreux et ardent.",
      "La douleur se cache derrière une apparence assurée."],
     ["Laisser voir à ses proches sa fatigue aussi.",
      "Partager l’argent commun en toute transparence.",
      "Voir dans l’aide des autres un signe de confiance."]),
    ("La Vierge sur la cuspide de la maison 8 donne à la personne du soin dans l’argent commun et les dettes. Elle tient un compte exact "
     "de qui doit quoi.",
     ["Les dépenses communes et les prêts sont notés.",
      "Dans l’intimité, une longue observation vient d’abord, parfois avec timidité.",
      "Impôts, assurances ou démarches : cette personne peut y aider les autres."],
     ["Ne pas se charger de toute la comptabilité commune.",
      "Parler de son anxiété à ses proches au lieu de seulement faire des comptes.",
      "Avoir un plan d’action pour les surprises financières."]),
    ("La Balance sur la cuspide de la maison 8 cherche la justice dans ce qui est partagé. La personne souffre quand les parts sont "
     "inégales.",
     ["Diviser les dépenses à parts égales est la proposition habituelle.",
      "Dans l’intimité, la tendresse et la beauté comptent.",
      "Cette personne réfléchit longtemps avant de s’engager dans des obligations communes."],
     ["Parler régulièrement de l’argent commun, pas seulement dans une crise.",
      "Décider de ce qui est juste pour soi, pas seulement de ce qui arrange l’autre.",
      "Chercher un médiateur si l’on ne parvient pas à un accord."]),
    ("Le Scorpion sur la cuspide de la maison 8 donne de la profondeur à tout ce qui touche aux crises, à l’intimité et à l’argent "
     "commun. La personne ne se contente pas de la surface et va au fond de ce qui est caché.",
     ["La psychologie, la médecine ou la recherche l’attirent.",
      "Dans l’intimité, un don total est attendu.",
      "L’argent et les accords communs restent sous le contrôle de cette personne."],
     ["Partager le contrôle de ce qui est commun avec des personnes de confiance.",
      "Consulter un thérapeute dans les périodes de grands changements.",
      "Choisir un travail approfondi où sa perspicacité soit utile."]),
    ("Le Sagittaire sur la cuspide de la maison 8 lie les ressources communes à la confiance et à la générosité. La personne partage "
     "facilement et accepte facilement.",
     ["Une aide de parents ou d’organisations à l’étranger est possible.",
      "Dans l’intimité, l’ouverture et la franchise dominent.",
      "Cette personne juge parfois les prêts et les dettes avec trop d’optimisme."],
     ["Calculer ses dettes avec réalisme.",
      "Lire sur ce qui effraie : la peur en devient plus petite.",
      "Parler de l’argent commun avec des chiffres précis."]),
    ("Le Capricorne sur la cuspide de la maison 8 donne à la personne de la prudence dans tout ce qui demande de la confiance. Elle "
     "s’ouvre lentement et met les autres à l’épreuve.",
     ["La charge d’un héritage, des biens de la famille ou de l’argent d’autrui peut lui revenir.",
      "Dans l’intimité, la réserve demeure, même si les sentiments sont profonds.",
      "Cette personne porte longtemps au-dedans ses pertes anciennes."],
     ["S’autoriser le deuil, pas seulement tenir bon.",
      "Avoir en ordre ses titres de propriété.",
      "Dire ses peurs à ses proches."]),
    ("Le Verseau sur la cuspide de la maison 8 donne du recul sur le difficile. La personne regarde une crise comme un problème à "
     "résoudre.",
     ["Les façons peu communes de partager des ressources l’intéressent.",
      "Dans l’intimité, il faut de la liberté et de l’amitié.",
      "Cette personne parle de la mort et de la perte avec calme, sans tabou."],
     ["Remarquer ses sentiments, pas seulement les analyser.",
      "Chercher du soutien dans des communautés de gens au vécu semblable.",
      "Faire vérifier par un spécialiste les montages financiers nouveaux."]),
    ("Les Poissons sur la cuspide de la maison 8 effacent les limites dans ce qui est partagé. La personne se fond facilement avec "
     "l’autre et avec ses problèmes.",
     ["Le montant exact du budget commun peut lui échapper.",
      "La douleur d’autrui se ressent comme la sienne.",
      "Dans les périodes de perte, les pratiques spirituelles attirent cette personne."],
     ["Avoir un compte à soi, même au sein d’un couple.",
      "Récupérer au calme après les conversations difficiles.",
      "Demander l’aide d’un professionnel quand la douleur ne passe pas."]),
])

HS[9] = _hs([
    ("Le Bélier sur la cuspide de la maison 9 rend active la quête de sens. La personne apprend en se jetant dans le nouveau la tête la "
     "première.",
     ["Entre la décision et le départ en voyage, il passe peu de jours.",
      "La foi et la politique se discutent avec passion.",
      "Cette personne abandonne vite un cours si le professeur va trop lentement."],
     ["Écouter les arguments des autres jusqu’au bout.",
      "Choisir un apprentissage avec de la pratique et de la compétition.",
      "Préparer ses voyages, au moins un peu."]),
    ("Le Taureau sur la cuspide de la maison 9 cherche une philosophie que l’on puisse vivre. La personne se fie à ce qu’elle a vérifié "
     "elle-même.",
     ["Les voyages se font sans hâte, avec de longs séjours au même endroit.",
      "La cuisine, la nature et l’artisanat d’autres pays l’intéressent.",
      "Les idées de cette personne changent lentement."],
     ["Choisir des voyages où l’on peut vivre un lieu, pas seulement le voir.",
      "Apprendre auprès d’un maître, pas seulement dans les livres.",
      "Vérifier de temps en temps si ses convictions sont toujours les siennes."]),
    ("Les Gémeaux sur la cuspide de la maison 9 font de la vision du monde un dialogue. La personne se forme des idées en échangeant et "
     "en débattant.",
     ["Les voyages sont fréquents, et les longs séjours rares.",
      "Plusieurs diplômes sont possibles, ou plusieurs études inachevées.",
      "Écrire ou traduire convient bien à cette personne."],
     ["Terminer des études jusqu’au diplôme ou au certificat.",
      "Noter ses impressions de voyage.",
      "Choisir un sujet pour l’étudier à fond."]),
    ("Le Cancer sur la cuspide de la maison 9 change la quête de sens en quête d’un foyer. La personne se sent en sécurité dans une foi "
     "qui donne de la chaleur.",
     ["Voyager avec ses proches vaut mieux que partir sans compagnie.",
      "Vivre à l’étranger est possible, avec la nostalgie du pays.",
      "Les meilleurs maîtres, pour cette personne, sont ceux à qui elle se fie comme à sa famille."],
     ["Emporter en voyage des objets qui aident à se sentir chez soi.",
      "Choisir des maîtres auprès de qui l’on se sent en sécurité.",
      "Partager ce que l’on sait avec les plus jeunes de la famille."]),
    ("Le Lion sur la cuspide de la maison 9 fait des convictions une part de la dignité de la personne. Elle défend ses idées avec "
     "passion, comme quelque chose de personnel.",
     ["Les voyages choisis sont pleins d’expériences : festivals, théâtres, palais.",
      "La foi ou la philosophie se racontent avec ferveur.",
      "Les maîtres doivent mériter l’admiration de cette personne."],
     ["Écouter qui pense autrement sans chercher à le convaincre.",
      "Écrire, parler ou enseigner sur ce à quoi l’on croit.",
      "Se rappeler que le doute n’est pas une humiliation."]),
    ("La Vierge sur la cuspide de la maison 9 met chaque grande idée à l’épreuve de la pratique. La personne se fie aux faits, non aux "
     "promesses.",
     ["Chaque voyage a son plan détaillé.",
      "Cette personne lit le crayon à la main et prend des notes.",
      "Les maîtres et les gourous bruyants sont regardés d’un œil critique."],
     ["Laisser dans un voyage un jour sans programme.",
      "Partager ce que l’on sait avec qui en a besoin.",
      "Choisir un apprentissage aux applications concrètes."]),
    ("La Balance sur la cuspide de la maison 9 cherche l’équilibre dans la vision du monde. La personne écoute différents points de vue "
     "avant de choisir le sien.",
     ["Musées, architecture et belles villes guident ses voyages.",
      "Le droit, la diplomatie ou l’art peuvent être ses études.",
      "Les débats enflammés sur la foi sont évités par cette personne."],
     ["Mettre en mots sa propre position, même si elle ne plaît pas à tous.",
      "Passer du temps dans des lieux où l’art inspire.",
      "Lire différents points de vue sur une même question."]),
    ("Le Scorpion sur la cuspide de la maison 9 rend la quête de sens passionnée. La personne ne se contente pas des réponses de "
     "manuel.",
     ["La psychologie, l’histoire des religions ou les enseignements ésotériques l’attirent.",
      "Les lieux à l’histoire difficile ou mystérieuse sont des buts de voyage.",
      "Les maîtres reçoivent de cette personne des questions gênantes."],
     ["Vérifier les sources, surtout sur les sujets qui fascinent.",
      "Choisir un apprentissage qui va au fond.",
      "Remarquer quand les convictions deviennent trop rigides."]),
    ("Le Sagittaire sur la cuspide de la maison 9 fait des voyages, de l’étude et de la quête de sens un besoin constant. La personne "
     "élargit sans cesse ses horizons, par le savoir, les voyages et les rencontres.",
     ["Le prochain voyage se prépare dès le retour du précédent.",
      "Enseigner, publier des livres ou travailler avec l’étranger est possible.",
      "Convaincre les autres qu’elle a raison est facile pour cette personne."],
     ["Changer ses idées en pas concrets.",
      "Respecter les points de vue différents du sien.",
      "Partager ce que l’on sait par des exposés, des textes ou un accompagnement."]),
    ("Le Capricorne sur la cuspide de la maison 9 lie la vision du monde à la tradition et à l’autorité. La personne se fie à un savoir "
     "éprouvé pendant des siècles.",
     ["Les études choisies donnent un statut et un métier.",
      "Les voyages se font plus souvent pour le travail que pour le plaisir.",
      "Cette personne étudie longtemps, et n’enseigne aux autres que tard."],
     ["Voyager aussi sans but précis.",
      "S’autoriser à mettre en doute les autorités.",
      "Se fixer des buts d’étude sur plusieurs années."]),
    ("Le Verseau sur la cuspide de la maison 9 fait de la vision du monde une invention personnelle. La personne assemble ses "
     "convictions à partir de nombreuses sources.",
     ["L’apprentissage se fait en ligne et parmi ceux qui partagent ses idées.",
      "Les itinéraires de voyage sortent de l’habitude.",
      "Une découverte nouvelle peut faire changer d’avis cette personne d’un coup."],
     ["Trouver des gens avec qui parler d’idées.",
      "Confronter les théories nouvelles aux faits.",
      "Partager ouvertement ce que l’on sait."]),
    ("Les Poissons sur la cuspide de la maison 9 font de la quête de sens un chemin de compassion. La personne sent la vérité avec son "
     "cœur avant de pouvoir l’expliquer.",
     ["Les voyages mènent à la mer, aux lieux sacrés ou là où règne le silence.",
      "Plusieurs enseignements peuvent attirer cette personne à la fois.",
      "La confiance envers les maîtres vient facilement, et la déception parfois ensuite."],
     ["Juger les maîtres à leurs actes.",
      "Noter les idées et les intuitions soudaines.",
      "Choisir des voyages qui reposent."]),
])

HS[10] = _hs([
    ("Le Bélier sur la cuspide de la maison 10 fait de la carrière un champ d’action. On remarque la personne quand elle lance quelque "
     "chose ou vient à la rescousse.",
     ["Le travail change vite dès que l’ennui s’installe.",
      "Cette personne réagit vivement à une injustice de la hiérarchie.",
      "Les directions et les projets nouveaux sont pris en main avec plaisir."],
     ["Choisir un travail avec des défis et des résultats rapides.",
      "Tenir la parole donnée à sa hiérarchie, même quand on a envie de discuter.",
      "Bâtir sa réputation avec constance, pas seulement par élans."]),
    ("Le Taureau sur la cuspide de la maison 10 lie la vocation à des résultats tangibles. La personne veut voir ce qu’elle a fait.",
     ["Les métiers choisis touchent aux finances, à la beauté, à l’alimentation ou à la terre.",
      "Un même emploi peut durer longtemps.",
      "Une promotion presse rarement cette personne."],
     ["Développer le savoir-faire pour lequel on est connu.",
      "Essayer une nouvelle direction quand l’ancienne ne donne plus de joie.",
      "Demander un salaire juste pour son travail."]),
    ("Les Gémeaux sur la cuspide de la maison 10 font dépendre la réputation de la personne de ce que l’on dit d’elle. On la connaît "
     "comme quelqu’un qui sait tout et sait l’expliquer.",
     ["Le poste ou le cap professionnel changent souvent.",
      "L’écriture, les médias, la vente ou l’enseignement sont son terrain.",
      "Cette personne noue facilement des contacts avec la direction."],
     ["Avoir un sujet professionnel principal.",
      "Tenir à jour un portfolio ou une page professionnelle.",
      "Rester à l’écart des commérages du bureau."]),
    ("Le Cancer sur la cuspide de la maison 10 lie le rôle public à la famille. La personne apporte à sa carrière ce qu’elle a appris à "
     "la maison.",
     ["Reprendre l’affaire de ses parents ou de sa famille est possible.",
      "L’équipe est traitée comme les siens.",
      "La critique d’un supérieur touche vivement cette personne."],
     ["Séparer l’évaluation de son travail de l’évaluation de soi.",
      "Choisir un travail où le soin est apprécié.",
      "Bâtir une réputation au lieu de seulement plaire à la hiérarchie."]),
    ("Le Lion sur la cuspide de la maison 10 fait de la réputation une question d’honneur. La personne veut que son nom soit synonyme de "
     "qualité.",
     ["Le métier choisi met en vue : la scène, la direction, l’enseignement.",
      "Travailler sous un chef que l’on ne respecte pas est difficile pour cette personne.",
      "L’engagement est total, et l’estime attendue, à sa mesure."],
     ["Voir l’apport de ses collègues et le dire.",
      "Choisir des projets dont on puisse être fier.",
      "Prendre la critique comme une information."]),
    ("La Vierge sur la cuspide de la maison 10 fait de la réputation une affaire de travail quotidien. On respecte la personne pour une "
     "précision sur laquelle les autres peuvent compter.",
     ["Les métiers choisis touchent à la santé, à l’analyse, à la relecture ou au service.",
      "Le rôle d’appui ou de spécialiste indispensable lui revient souvent.",
      "Longtemps, cette personne sent que son heure n’est pas venue pour un poste de direction."],
     ["Se proposer pour une promotion sans attendre de se sentir parfaitement au point.",
      "Confier les détails à d’autres pour voir l’ensemble.",
      "Remarquer ses réussites professionnelles et les nommer à voix haute."]),
    ("La Balance sur la cuspide de la maison 10 lie la réputation au tact et au goût. On connaît la personne pour son abord agréable et "
     "juste.",
     ["Les métiers choisis touchent à l’art, au design, au droit ou à la négociation.",
      "Gagner la faveur des supérieurs et des clients est un savoir-faire.",
      "Une décision impopulaire fait hésiter cette personne."],
     ["Prendre des décisions professionnelles même si quelqu’un doit être mécontent.",
      "Traiter son style et son apparence comme une part du métier.",
      "Chercher des mentors et des associés."]),
    ("Le Scorpion sur la cuspide de la maison 10 donne à la personne un regard de stratège dans sa carrière. Elle ne montre pas toutes "
     "ses cartes et avance vers son but avec insistance.",
     ["La médecine, la finance, la psychologie ou la recherche peuvent être son domaine.",
      "Une longue préparation silencieuse précède un pas soudain.",
      "Cette personne garde secrets ses projets professionnels."],
     ["Bâtir la confiance avec ses collègues par l’ouverture.",
      "Choisir un travail qui demande de la profondeur.",
      "Quitter un poste quand il a fait son temps."]),
    ("Le Sagittaire sur la cuspide de la maison 10 change la vocation en mission. La personne veut que son travail change quelque chose "
     "dans le monde.",
     ["Le métier choisi permet d’enseigner ou de défendre une idée.",
      "Les buts sont ambitieux, et les forces parfois surestimées.",
      "La liberté au travail a beaucoup de valeur pour cette personne."],
     ["Diviser les grands buts en pas réels.",
      "Chercher un supérieur qui respecte l’indépendance.",
      "Décrire son but avec des mots simples."]),
    ("Le Capricorne sur la cuspide de la maison 10 donne à la carrière et à la réputation de la patience et un regard sur des années. La "
     "vocation se construit pas à pas, et la réputation repose sur ce qui est fait, non sur des promesses.",
     ["Le choix d’un métier vient tôt, avec une voie dont les échelons se voient.",
      "Des responsabilités arrivent souvent avant même le poste.",
      "L’autorité gagnée par l’expérience inspire confiance, et cette personne veut être jugée sur ses résultats."],
     ["Se fixer des buts sur plusieurs années et les diviser en étapes.",
      "Fêter chaque étape franchie, pas seulement le sommet.",
      "Se demander de temps en temps si c’est toujours son propre but ou seulement un devoir."]),
    ("Le Verseau sur la cuspide de la maison 10 lie la vocation au bien de la communauté. Il compte pour la personne que son travail "
     "serve les gens, pas seulement le chef.",
     ["La technologie, la science ou les associations citoyennes sont son terrain.",
      "Cette personne accepte à contrecœur la hiérarchie.",
      "Plusieurs changements de métier sont possibles au cours de la vie."],
     ["Chercher un travail avec une équipe qui partage ses idées.",
      "Expliquer ses idées dans une langue que la hiérarchie comprenne.",
      "Garder une base stable pendant que l’on essaie du neuf."]),
    ("Les Poissons sur la cuspide de la maison 10 rendent floue l’image publique de la personne. Les autres voient souvent en elle ce "
     "qu’ils veulent voir.",
     ["Trouver son métier prend beaucoup de temps.",
      "Le cinéma, la musique, la médecine ou l’action caritative peuvent être son domaine.",
      "Les attentes des autres influencent facilement la carrière de cette personne."],
     ["Écrire ce que la réussite signifie pour soi.",
      "Avoir un mentor professionnel.",
      "Convenir clairement des conditions de travail."]),
])

HS[11] = _hs([
    ("Le Bélier sur la cuspide de la maison 11 fait de la personne celle qui met ses amis en mouvement. Elle propose un plan avant tout "
     "le monde.",
     ["Les amitiés naissent vite, par le sport et les projets communs.",
      "Une dispute avec un ami peut finir en réconciliation le lendemain.",
      "Les buts de cette personne pour l’avenir sont audacieux."],
     ["Laisser à ses amis le droit de décider eux-mêmes.",
      "Noter ses rêves et le premier pas vers chacun.",
      "Chercher une équipe pour les grands projets."]),
    ("Le Taureau sur la cuspide de la maison 11 lie l’amitié aux plaisirs partagés. La cuisine, la nature et la musique unissent la "
     "personne à ses amis.",
     ["Un dîner à la maison ou une journée à la campagne réunissent les amis.",
      "Les rêves sont concrets : une maison, un terrain, la prospérité.",
      "Les nouveaux venus entrent lentement dans le cercle de cette personne."],
     ["S’ouvrir à de nouvelles connaissances au moins une fois par saison.",
      "Faire d’un rêve un plan avec un montant et une date.",
      "Entretenir les vieilles amitiés par des rencontres régulières."]),
    ("Les Gémeaux sur la cuspide de la maison 11 font de l’amitié un échange de nouvelles et d’idées. La personne sait qui peut faire "
     "quoi et met les gens en relation.",
     ["Les discussions et les groupes en ligne sont nombreux.",
      "Cette personne présente ses amis les uns aux autres.",
      "Plusieurs rêves cohabitent et changent avec le temps."],
     ["Réserver du temps à des conversations profondes avec les amis proches.",
      "Choisir un rêve à réaliser cette année.",
      "Se servir de ses contacts pour aider les autres."]),
    ("Le Cancer sur la cuspide de la maison 11 lie l’avenir à la sécurité des proches. La personne rêve de la paix de ceux qu’elle "
     "aime.",
     ["Cette personne retient les anniversaires de ses amis et pense à les fêter.",
      "La dispersion d’un vieux cercle d’amis se vit mal.",
      "Une maison à soi et une vie tranquille font partie des rêves."],
     ["Laisser aussi ses amis prendre soin de soi.",
      "Se fixer des buts pour soi, pas seulement pour la famille.",
      "Chercher une communauté où l’on se sente à sa place."]),
    ("Le Lion sur la cuspide de la maison 11 lie les rêves à la création. La personne veut réussir quelque chose dont elle soit fière.",
     ["Fêtes et célébrations entre amis s’organisent avec plaisir.",
      "Des gens créatifs et connus font partie de ses amis.",
      "Des efforts que les amis ne remarquent pas blessent cette personne."],
     ["Fêter les succès de ses amis comme les siens.",
      "Avoir un rêve créatif et faire chaque mois un pas vers lui.",
      "Chercher une communauté où se produire ou montrer son travail."]),
    ("La Vierge sur la cuspide de la maison 11 fait de l’avenir une affaire de planification. La personne rêve avec réalisme.",
     ["Cette personne tient une liste de buts pour l’année et la vérifie.",
      "Le bénévolat ou l’aide à des associations sont fréquents.",
      "Un œil critique se pose sur les amis, même pendant qu’on les aide."],
     ["Rêver parfois sans plan, au moins un peu.",
      "Accepter ses amis avec leurs défauts.",
      "Trouver une communauté où son aide soit appréciée."]),
    ("La Balance sur la cuspide de la maison 11 lie les rêves au couple et à la collaboration. La personne veut construire l’avenir avec "
     "quelqu’un.",
     ["Des gens d’art et de goût font partie de ses amis.",
      "Des amis brouillés se réconcilient souvent grâce à cette personne.",
      "L’entrée dans une nouvelle communauté se fait rarement sans un ami à ses côtés."],
     ["Avoir un rêve qui n’appartienne qu’à soi.",
      "Ne pas prendre le rôle de conciliateur dans chaque dispute.",
      "Chercher des communautés qui réunissent les amateurs d’art."]),
    ("Le Scorpion sur la cuspide de la maison 11 rend les rêves de la personne secrets et puissants. Elle tait ce qui compte le plus "
     "pour elle jusqu’à ce que ce soit réalisé.",
     ["Une épreuve vécue ensemble peut l’unir à ses amis.",
      "Cette personne perçoit le manque de sincérité d’un ami.",
      "Après une trahison, l’amitié peut se rompre d’un coup."],
     ["Partager ses rêves avec au moins un ami.",
      "Donner à ses amis une seconde chance si l’erreur n’est pas grave.",
      "Chercher un groupe de soutien dans les moments difficiles."]),
    ("Le Sagittaire sur la cuspide de la maison 11 rend les rêves de la personne grands et lumineux. Elle croit que l’avenir sera "
     "meilleur.",
     ["Voyager, étudier ou vivre à l’étranger font partie des rêves.",
      "Les amis découvrent grâce à elle des idées et des livres nouveaux.",
      "Cette personne fait facilement à ses amis des promesses difficiles à tenir."],
     ["Confronter ses rêves à la réalité : que faudrait-il pour les réaliser ?",
      "Tenir les promesses faites à ses amis.",
      "Chercher des communautés qui réunissent des gens de différents pays."]),
    ("Le Capricorne sur la cuspide de la maison 11 change les rêves de la personne en buts assortis d’un plan. Elle rêve de ce qui peut "
     "se construire.",
     ["Les buts sont fixés à cinq et à dix ans.",
      "Les communautés et les associations professionnelles comptent souvent cette personne parmi leurs membres.",
      "Demander de l’aide à ses amis est rare."],
     ["Passer aussi du temps avec ses amis sans aucun but utile.",
      "Diviser les grands buts en pas et fêter chacun d’eux.",
      "Partager avec ses amis les difficultés, pas seulement les succès."]),
    ("Le Verseau sur la cuspide de la maison 11 met l’amitié et les communautés au centre des projets d’avenir. La personne rêve d’un "
     "monde où tous soient égaux et libres.",
     ["Organiser une communauté ou une initiative citoyenne est à sa portée.",
      "Ses amis sont de tous les âges et de tous les milieux.",
      "Parler à un groupe est plus facile pour cette personne qu’un tête-à-tête."],
     ["Avoir quelques amis proches, pas seulement un large cercle.",
      "Changer ses idéaux en actions concrètes.",
      "Accepter que tout le monde ne partage pas ses idées."]),
    ("Les Poissons sur la cuspide de la maison 11 rendent les rêves de la personne lumineux et un peu d’un autre monde. Elle rêve que le "
     "monde devienne plus doux.",
     ["Des gens qui ont besoin de soutien font souvent partie de ses amis.",
      "Une communauté solidaire ou spirituelle peut compter cette personne parmi les siens.",
      "L’attachement à un rêve dure longtemps, même quand il a déjà changé."],
     ["Vérifier si le rêve est toujours le sien.",
      "Poser des limites à l’aide que l’on donne à ses amis.",
      "Choisir des communautés où l’on reçoit aussi du soutien."]),
])

HS[12] = _hs([
    ("Le Bélier sur la cuspide de la maison 12 lie le monde intérieur de la personne à un courage caché. La force apparaît justement "
     "quand personne ne regarde.",
     ["Dans une crise, l’action est décidée, même si les jours ordinaires sont plus réservés.",
      "La colère peut viser soi-même plus que les autres.",
      "Cette personne aide les autres en silence, sans éclat."],
     ["Dire ses désirs à voix haute.",
      "Remarquer quand la colère se tourne vers l’intérieur.",
      "Noter ce qui met en colère pour en comprendre la cause."]),
    ("Le Taureau sur la cuspide de la maison 12 lie ce qui est caché au concret. La personne peut dissimuler une inquiétude pour "
     "l’argent ou les biens.",
     ["Certaines économies ne sont connues que de peu de gens.",
      "La musique, le chant ou le jardin apportent du réconfort à cette personne.",
      "Se défaire des objets coûte, même de ceux qui ne servent plus."],
     ["Parler de ses peurs financières avec quelqu’un de confiance.",
      "Avoir des pratiques qui calment le corps : un massage, un bain chaud.",
      "Trier ses affaires peu à peu."]),
    ("Les Gémeaux sur la cuspide de la maison 12 rendent vif le dialogue intérieur de la personne. Elle se parle à elle-même plus "
     "souvent qu’aux autres.",
     ["L’endormissement est long, parce que les pensées ne s’arrêtent pas.",
      "Les rêves peuvent être pleins de conversations et de voyages.",
      "Écrire sur ses sentiments est plus facile, pour cette personne, que d’en parler."],
     ["Lire un livre en papier avant de dormir, au lieu des nouvelles.",
      "Sortir marcher sans téléphone.",
      "Parler avec un thérapeute de ce qu’il est difficile de dire à ses proches."]),
    ("Le Cancer sur la cuspide de la maison 12 donne à la personne une façon silencieuse de prendre soin des autres. Presque rien ne s’en "
     "voit.",
     ["Sa propre vulnérabilité se cache derrière le soin des autres.",
      "Cette personne peut rêver longtemps au passé.",
      "Les larmes viennent dans la solitude, et la retenue devant les gens."],
     ["Partager ses sentiments avec quelqu’un de confiance.",
      "Avoir chez soi un rituel de repos.",
      "Remarquer quand les souvenirs empêchent de vivre le présent."]),
    ("Le Lion sur la cuspide de la maison 12 lie le monde intérieur à une générosité cachée. La personne est généreuse là où personne ne "
     "remercie.",
     ["L’aide est anonyme, et personne n’en entend parler.",
      "Montrer ce que l’on réussit le mieux intimide cette personne.",
      "Les activités solitaires donnent de la joie : lire, dessiner, la musique."],
     ["Montrer sa création à au moins une personne.",
      "Se reconnaître ce que l’on a fait, même si personne ne l’a vu.",
      "Se reposer dans des lieux pleins de lumière et de chaleur."]),
    ("La Vierge sur la cuspide de la maison 12 donne à la personne une façon discrète d’aider. Elle sert les autres sans éclat.",
     ["Hôpitaux, refuges ou autres institutions fermées peuvent être un lieu de travail ou de bénévolat.",
      "La critique envers soi, silencieuse, est plus forte que celle adressée aux autres.",
      "L’épuisement peut passer inaperçu aux yeux mêmes de cette personne."],
     ["Remarquer sa voix critique intérieure et lui répondre avec plus de douceur.",
      "Avoir un horaire pour le repos, pas seulement pour le travail.",
      "Choisir une façon de servir qui ne prenne pas toutes les forces."]),
    ("La Balance sur la cuspide de la maison 12 lie ce qui est caché aux relations. La personne peut avoir des attachements secrets ou des "
     "conflits non résolus.",
     ["Les disputes ouvertes sont évitées et se vivent au-dedans.",
      "Dans les relations, cette personne donne parfois plus qu’elle ne le montre.",
      "Une relation parfaite fait partie de ses rêves."],
     ["Exprimer son mécontentement à temps.",
      "S’occuper des conflits en suspens au lieu de les remettre.",
      "Avoir une source de calme à soi, hors des relations."]),
    ("Le Scorpion sur la cuspide de la maison 12 fait de ce qui est caché une source de force. La personne ressent profondément ce qu’elle "
     "tait.",
     ["Les rancunes et les secrets sont portés longtemps.",
      "Le danger se perçoit avant que les autres ne le voient.",
      "Les rêves peuvent refléter les changements intérieurs de cette personne."],
     ["Lâcher les vieilles rancunes par l’écriture ou la conversation.",
      "Se fier au sentiment de danger, mais le vérifier.",
      "Avoir un endroit où s’isoler."]),
    ("Le Sagittaire sur la cuspide de la maison 12 donne un optimisme intérieur. Même dans les temps difficiles, la personne trouve de "
     "l’espoir.",
     ["Cette personne part parfois en voyage pour s’isoler et réfléchir.",
      "Le sentiment d’être protégé par quelque chose de plus grand est présent.",
      "Certaines croyances ne sont confiées qu’à peu de gens."],
     ["Partager ses idées avec des personnes de confiance.",
      "Avoir une pratique qui donne du sens : lecture, réflexion, nature.",
      "Ne pas s’en remettre à l’espoir là où il faut des décisions."]),
    ("Le Capricorne sur la cuspide de la maison 12 lie le monde intérieur à la voix sévère du devoir. La personne est plus dure envers "
     "elle-même qu’elle ne le montre.",
     ["Le travail sur soi se fait sans compagnie et sans témoins.",
      "Un vieux sentiment de culpabilité peut peser sur cette personne.",
      "L’aide à des institutions et à des gens est discrète et durable."],
     ["Se pardonner ses erreurs.",
      "Demander de l’aide quand la charge est lourde.",
      "Avoir du temps sans aucune obligation."]),
    ("Le Verseau sur la cuspide de la maison 12 donne à la personne une révolte silencieuse. Elle n’est pas d’accord au-dedans, mais le "
     "montre rarement.",
     ["Les idées ne se partagent pas avant d’être mûres.",
      "Une aide anonyme à des communautés est possible.",
      "Même entre amis, cette personne se sent un peu à part."],
     ["Partager ses idées avec ceux qui peuvent les comprendre.",
      "Avoir une communauté où être soi.",
      "Exprimer son désaccord quand c’est important."]),
    ("Les Poissons sur la cuspide de la maison 12 donnent beaucoup d’importance aux rêves, au sommeil et au silence. La personne se tourne "
     "facilement vers l’intérieur.",
     ["Les rêves sont vifs, et certains restent en mémoire pendant des années.",
      "Un travail auprès de ceux qui souffrent est possible.",
      "Beaucoup de sommeil et de silence sont nécessaires à cette personne."],
     ["Poser des limites à l’aide que l’on donne.",
      "Avoir une pratique créative pour les images qui viennent du dedans.",
      "Revenir au corps : la marche, l’eau, la respiration."]),
])
