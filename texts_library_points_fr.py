"""Pages des points du thème en français : nœuds, angles, Chiron, Lilith (seo_library; українською —
texts_library_points.py). 01.01.2027. Факти — ті самі, що звірено для української й англійської (нових не додано).
Сторінка будується лише для точки, написаної тут; ORDER — їхній перелік. Після змін — python tools/fr_typo.py.
"""

FRAGMENT_TABLES = ["POINTS"]

GROUP = "Points du thème"
GROUP_LEAD = ("Les nœuds lunaires, les angles du thème, Chiron et Lilith. Ce ne sont pas des planètes, mais dans le thème "
              "ils montrent quelque chose d’important : la direction de la croissance, la première impression, les "
              "relations, la vocation, un point sensible.")
ANCHOR = "points"
DIR = "points"
TITLE = "{name} : histoire, mythe et sens dans le thème"
DESC_TAIL = "Histoire, mythe, faits curieux et sens dans le thème natal."
KEYWORDS = "Lié à"
SOURCES = "Sources"
SOURCES_NOTE = ("Les données sur le ciel, l’histoire et les mythes viennent de Wikipédia et d’ouvrages de référence en "
                "astrologie ; le temps passé dans chaque signe a été calculé d’après des tables astronomiques.")
OTHER = "Autres points du thème"
CHART = "Comment le lire dans un thème"

ORDER = ["Mean_North_Lunar_Node", "Ascendant", "Descendant", "Medium_Coeli", "Imum_Coeli", "Chiron", "Mean_Lilith"]

# Liens dans "chart": [texte](slug) — adresses du site en français ; "zatemnennya" = éclipses de l’année en cours.
POINTS = {
    "Mean_North_Lunar_Node": {
        "slug": "noeuds-lunaires",
        "name": "Les nœuds lunaires",
        "menu": "Nœuds lunaires",
        "mark": "☊",
        "nick": "direction de la croissance",
        "lead": ("Les nœuds lunaires sont deux points du ciel où le chemin de la Lune croise celui du Soleil. C’est près "
                 "d’eux qu’ont lieu les éclipses. En astrologie, les nœuds décrivent la direction dans laquelle grandit une "
                 "personne et ce qui lui vient déjà naturellement."),
        "sections": [
            ("Ce que c’est dans le ciel", [
                "L’orbite de la Lune est inclinée par rapport au chemin du Soleil : deux fois par mois, la Lune le croise "
                "donc. Le nœud nord, ou ascendant, est le point où la Lune passe au nord du chemin du Soleil. Le nœud sud, "
                "ou descendant, est celui où elle passe au sud. Les deux nœuds sont toujours exactement opposés.",
                "Une éclipse n’est possible que si une nouvelle ou une pleine lune tombe près d’un nœud. Pour une éclipse "
                "de Soleil, la nouvelle lune ne doit pas se trouver à plus de 17° environ d’un nœud ; pour une éclipse de "
                "Lune, la pleine lune ne doit pas s’en trouver à plus de 11° environ. C’est pourquoi les éclipses arrivent "
                "par « saisons », à peu près tous les six mois.",
            ]),
            ("D’où vient ce point", [
                "Les nœuds comptent parmi les points les plus anciens que calculent les astrologues. On a commencé à les "
                "suivre pour prédire les éclipses : sans eux, rien n’explique pourquoi il n’y a pas d’éclipse chaque mois.",
                "L’image d’un dragon dont la tête et la queue se trouvent aux deux bouts du ciel remonte aux Chaldéens. "
                "Les zoroastriens la leur ont empruntée, puis les astronomes et astrologues arabes. Les textes arabes "
                "décrivent les nœuds comme une huitième « pseudo-planète » qui cause les éclipses. On l’appelait le "
                "Dragon, et on le divisait en Tête et en Queue. De là viennent les noms latins médiévaux « tête du "
                "dragon » (caput draconis) et « queue du dragon » (cauda draconis), et avec eux les symboles ☊ et ☋.",
                "En Inde, les nœuds forment avec les sept astres visibles les neuf forces célestes, les navagraha. Le nœud "
                "nord s’y appelle Rahu, et le nœud sud, Ketu.",
            ]),
            ("Mythe et symbole", [
                "Un mythe indien raconte d’où est sorti le dragon. Les dieux et les asuras barattèrent l’Océan de lait "
                "pour obtenir la boisson d’immortalité, l’amrita. C’est Mohini, une forme féminine du dieu Vishnou, qui la "
                "servait. L’asura Svarbhanu s’assit parmi les dieux et parvint à boire un peu d’amrita. Le Soleil et la "
                "Lune remarquèrent la ruse et le dirent à Mohini. Vishnou trancha la tête de l’asura, mais celui-ci était "
                "déjà devenu immortel.",
                "La tête devint Rahu, et le corps, Ketu. Depuis, Rahu poursuit le Soleil et la Lune et les avale. Il n’a "
                "cependant pas de corps, et les astres s’échappent toujours par sa gorge. C’est ainsi que le mythe explique "
                "les éclipses.",
                "Dans le Jyotish, l’astrologie indienne, Rahu est lié au désir et à tout ce qui est de ce monde. Ketu est "
                "lié au détachement, à la quête spirituelle et à la libération. Il est curieux que la « faim » de Rahu et "
                "le « lâcher-prise » de Ketu ressemblent à la lecture occidentale moderne des nœuds. Le nœud nord est ce "
                "vers quoi une personne grandit. Le nœud sud est ce qu’elle possède déjà et peut laisser aller.",
            ]),
            ("Faits curieux", [[
                "Les nœuds reculent dans le zodiaque et reviennent au même endroit tous les 18,6 ans. Ils retrouvent donc "
                "leur position de votre thème vers 18–19 ans, puis de nouveau vers 37 ans.",
                "Dans ce même rythme, qui se répète tous les 18,6 ans, la Lune se lève tour à tour le plus au nord et le "
                "plus au sud possible, puis reste dans une bande de ciel plus étroite. Les astronomes appellent ces "
                "extrêmes « lunistice majeur » et « lunistice mineur ».",
                "Les nœuds avaient déjà leurs critiques au Moyen Âge. Le savant arabe Ibn Qayyim al-Jawziyya (1292–1350) "
                "demandait comment on pouvait attribuer une influence à deux points imaginaires.",
            ]]),
        ],
        "keywords": ("direction de la croissance ; qualités nouvelles qui paraissent étrangères ; savoir-faire connu sur "
                     "lequel il est facile de s’appuyer ; ce qu’il est bon de lâcher ; éclipses"),
        "chart": [
            "**Le signe du nœud nord** montre quelles qualités une personne cultive au fil de sa vie. Le nœud sud se trouve "
            "dans le signe opposé. Vous pouvez trouver les deux avec votre date de naissance dans le [calcul du nœud "
            "nord](fr/calcul-noeud-nord).",
            "**La maison du nœud nord** montre le domaine de la vie où la croissance se remarque le plus. La maison du nœud "
            "sud est celle où une personne se sent chez elle, en sécurité.",
            "**Le plus important** est de regarder les deux nœuds ensemble. Le nœud sud n’est pas un « mauvais passé », "
            "mais la base d’où part le mouvement. La croissance ne se freine que lorsque la personne y reste.",
            "**Les éclipses** ont toujours lieu près des nœuds dans le ciel. Quand elles tombent près des nœuds de votre "
            "thème, la question de la croissance passe au premier plan. Les prochaines dates se trouvent sur la page "
            "[Éclipses](zatemnennya).",
        ],
        "calc": "fr/calcul-noeud-nord",
    },
    "Ascendant": {
        "slug": "ascendant",
        "name": "L’ascendant",
        "menu": "Ascendant",
        "mark": "AC",
        "nick": "première impression",
        "lead": ("L’ascendant est le signe et le degré du zodiaque qui se lève à l’horizon est au moment de la naissance. "
                 "C’est de lui que partent le cercle du thème et le compte des maisons. En astrologie, l’ascendant décrit "
                 "comment une personne entre dans une situation nouvelle et quelle première impression elle fait."),
        "sections": [
            ("Ce que c’est dans le ciel", [
                "La Terre tourne : en une journée, les douze signes du zodiaque se lèvent donc à l’horizon est. Celui qui "
                "se lève au moment précis de la naissance est l’ascendant, ou signe ascendant.",
                "L’ascendant change de signe à peu près toutes les deux heures. Il dépend donc de l’heure et du lieu exacts "
                "de la naissance : des personnes nées le même jour peuvent avoir des ascendants différents.",
                "Les signes ne se lèvent pas à la même vitesse. À Paris, les Poissons et le Bélier mettent environ une "
                "heure à franchir l’horizon, tandis que la Vierge et la Balance mettent 2 heures 45 minutes. Plus on va "
                "vers le nord, plus l’écart est grand : à Saint-Pétersbourg, c’est 35 minutes et 3 heures 20 minutes. Dans "
                "l’hémisphère sud, c’est l’inverse.",
            ]),
            ("D’où vient ce point", [
                "Les Grecs appelaient l’ascendant horoskopos, « celui qui observe l’heure ». C’est de là que vient le mot "
                "« horoscope » : au début, il désignait seulement le point qui se lève, et plus tard tout le thème.",
                "Les astronomes babyloniens observaient le lever des signes, mais leurs tablettes d’argile ne parlent pas "
                "d’ascendant. Vers le IIIe siècle av. J.-C., les Égyptiens observaient quels groupes d’étoiles se levaient à "
                "l’horizon et s’en servaient pour connaître l’heure de la nuit.",
                "La plus ancienne mention écrite connue de l’ascendant se trouve dans les œuvres de l’astrologue Balbillus. "
                "C’est l’ascendant qui, le premier, a donné aux maisons de l’horoscope une structure claire, vers le IIe "
                "siècle av. J.-C.",
            ]),
            ("Symbole", [
                "L’est est le côté où le Soleil apparaît chaque matin. L’ascendant est donc un symbole de la naissance, des "
                "débuts et de la façon dont une personne « apparaît » aux autres.",
                "Sur la roue du thème, l’ascendant est dessiné à gauche, « à neuf heures ». De là, les maisons avancent dans "
                "le sens inverse des aiguilles d’une montre : l’ascendant est le début de la maison 1.",
            ]),
            ("Faits curieux", [[
                "La planète qui gouverne le signe de l’ascendant s’appelle le maître du thème. Une planète située juste à "
                "côté de l’ascendant s’appelle une planète ascendante.",
                "Au-delà du cercle polaire arctique, certains signes ne se lèvent jamais, et au pôle aucun ne se lève. "
                "L’ascendant s’y comporte étrangement : à certaines heures, il recule même.",
                "La plupart des astrologues considèrent l’ascendant et le MC comme les points les plus importants de "
                "l’horoscope.",
            ]]),
        ],
        "keywords": "apparence et manières, première impression, façon de se présenter, débuts, corps",
        "chart": [
            "**Le signe de l’ascendant** décrit un style : comment une personne fait connaissance, commence les choses et "
            "réagit à la nouveauté. Trouvez-le avec votre date, heure et lieu de naissance dans le [calcul de "
            "l’ascendant](fr/calcul-ascendant).",
            "**Le maître du thème** est la planète qui gouverne le signe de l’ascendant. Son signe et sa maison suggèrent "
            "vers où une personne dirige son énergie.",
            "**Les planètes proches de l’ascendant** deviennent particulièrement visibles : c’est ce que les autres "
            "remarquent d’abord chez une personne.",
            "**Une heure de naissance exacte** compte ici plus que partout ailleurs : une erreur d’une demi-heure peut "
            "changer le signe de l’ascendant et toutes les maisons.",
        ],
        "calc": "fr/calcul-ascendant",
    },
    "Descendant": {
        "slug": "descendant",
        "name": "Le descendant",
        "menu": "Descendant",
        "mark": "DC",
        "nick": "relations",
        "lead": ("Le descendant est le point du zodiaque qui se couche à l’horizon ouest au moment de la naissance. Il est "
                 "exactement opposé à l’ascendant. En astrologie, le descendant décrit les relations : qui nous choisissons "
                 "pour partenaire et ce que nous apprenons à recevoir des autres."),
        "sections": [
            ("Ce que c’est dans le ciel", [
                "Quand un signe du zodiaque se lève à l’est, le signe opposé se couche à l’ouest. Le point qui se couche est "
                "le descendant. Son signe est donc toujours l’opposé de celui de l’ascendant : le Bélier face à la Balance, "
                "le Lion face au Verseau.",
                "Comme l’ascendant, le descendant change de signe à peu près toutes les deux heures et dépend de l’heure et "
                "du lieu exacts de la naissance.",
            ]),
            ("D’où vient ce point", [
                "Le descendant est l’un des quatre angles de l’horoscope, avec l’ascendant, le Milieu du Ciel et le Fond du "
                "Ciel. Il ouvre la maison 7, celle du couple et du mariage. La devise latine de cette maison est Uxor, "
                "« épouse ».",
            ]),
            ("Symbole", [
                "L’ouest est le côté où le Soleil quitte le ciel. Si l’ascendant est le « moi » qui apparaît, le descendant "
                "est l’autre, celui ou celle qui se tient en face. Il est donc un symbole de la rencontre.",
            ]),
            ("Faits curieux", [[
                "Sur la roue du thème, le descendant est dessiné à droite, en face de l’ascendant.",
                "L’ascendant et le descendant changent de signe au même moment : quand un nouveau signe commence à se lever "
                "à l’est, le signe opposé commence à se coucher à l’ouest.",
            ]]),
        ],
        "keywords": ("couple et mariage, associations professionnelles, regard porté sur les autres, rivaux déclarés, ce que "
                     "l’on apprend de son partenaire"),
        "chart": [
            "**Le signe du descendant** décrit les traits qui attirent une personne chez ses partenaires et ce qui compte "
            "pour elle dans une union. Trouvez-le avec votre date, heure et lieu de naissance dans le [calcul du "
            "descendant](fr/calcul-descendant).",
            "**Le duo avec l’ascendant.** Le descendant se lit avec l’ascendant : ce sont les deux moitiés d’un même axe "
            "« moi — l’autre ». Ce qu’une personne développe en elle, elle le cherche aussi dans les relations, et "
            "inversement.",
            "**Les planètes proches du descendant** entrent souvent dans la vie d’une personne à travers d’autres : "
            "partenaires, clients, rivaux.",
            "**Le maître de la maison 7** est la planète qui gouverne le signe du descendant. Sa maison suggère où une "
            "personne rencontre le plus souvent les gens qui comptent pour elle.",
        ],
        "calc": "fr/calcul-descendant",
    },
    "Medium_Coeli": {
        "slug": "milieu-du-ciel",
        "name": "Le MC (Milieu du Ciel)",
        "menu": "Milieu du Ciel",
        "mark": "MC",
        "nick": "vocation",
        "lead": ("Le MC, ou Milieu du Ciel, est le point du zodiaque qui se trouvait le plus haut au-dessus de l’horizon au "
                 "moment de la naissance. En astrologie, il décrit la vocation, la carrière, la réputation et le regard que "
                 "le monde porte sur une personne."),
        "sections": [
            ("Ce que c’est dans le ciel", [
                "En une journée, chaque point du zodiaque se lève et se couche. Il est au plus haut quand il franchit le "
                "méridien céleste, la ligne nord–sud au-dessus de nos têtes. Le point qui s’y trouvait au moment de la "
                "naissance est le MC. En face se trouve l’IC, le Fond du Ciel, le point le plus bas du thème.",
                "Le MC dépend lui aussi de l’heure exacte de la naissance et change de signe toutes les deux heures en "
                "moyenne.",
            ]),
            ("D’où vient ce point", [
                "Le nom est latin : medium coeli, « milieu du ciel ». Dans la plupart des systèmes de maisons, le MC est le "
                "début de la maison 10.",
                "Les astrologues ont inventé et revu les systèmes de maisons pendant des siècles. Le système de Porphyre a "
                "été décrit pour la première fois par Vettius Valens, astrologue du IIe siècle. Le système de Placidus "
                "apparaît d’abord dans des textes arabes vers le XIIIe siècle et fut imprimé en 1602. Le plus ancien serait "
                "le système des signes entiers, où le MC peut tomber non pas à la limite de la maison 10, mais à "
                "l’intérieur d’une autre.",
            ]),
            ("Symbole", [
                "Le point le plus haut du ciel est un symbole du sommet, des buts et de ce que tout le monde peut voir. Le "
                "MC se lit donc comme la vocation et la vie publique, et le point opposé, l’IC, comme les racines, le foyer "
                "et la famille.",
            ]),
            ("Faits curieux", [[
                "La plupart des astrologues considèrent le MC et l’ascendant comme les points les plus importants de "
                "l’horoscope.",
                "Au-delà des cercles polaires, certains systèmes de maisons ne fonctionnent plus : Placidus et Koch ne sont "
                "définis qu’entre 66° nord et 66° sud. Pour ces lieux, notre site calcule les maisons selon Porphyre.",
            ]]),
        ],
        "keywords": "vocation et carrière, réputation, image publique, buts, réalisations, figures d’autorité",
        "chart": [
            "**Le signe du MC** décrit le chemin par lequel une personne avance naturellement vers ses buts, et l’image "
            "qu’elle donne au travail et en société. Trouvez-le avec votre date, heure et lieu de naissance dans le [calcul "
            "du Milieu du Ciel](fr/calcul-milieu-du-ciel).",
            "**Le maître du MC** est la planète qui gouverne le signe du Milieu du Ciel. Sa maison montre où une personne "
            "puise force et idées pour sa vocation.",
            "**Les planètes proches du MC** comptent parmi les plus visibles du thème : leurs qualités deviennent souvent "
            "une part du métier ou de la réputation d’une personne.",
            "**L’axe MC — IC** se lit comme un tout : ce qu’une personne construit dans le monde extérieur (MC) repose sur "
            "ce qu’elle a au-dedans et dans sa famille (IC).",
        ],
        "calc": "fr/calcul-milieu-du-ciel",
    },
    "Imum_Coeli": {
        "slug": "fond-du-ciel",
        "name": "L’IC (Fond du Ciel)",
        "menu": "Fond du Ciel",
        "mark": "IC",
        "nick": "racines",
        "lead": ("L’IC, ou Fond du Ciel (Imum Coeli), est le point du zodiaque qui se trouvait le plus bas, sous la terre, "
                 "au moment de la naissance, à l’opposé du Milieu du Ciel. En astrologie, il décrit les "
                 "racines : la famille, le foyer, d’où vient une personne et sur quoi elle s’appuie."),
        "sections": [
            ("Ce que c’est dans le ciel", [
                "En une journée, chaque point du zodiaque monte au-dessus de l’horizon et descend en dessous. Il est au plus "
                "bas quand il franchit le méridien céleste sous nos pieds, du côté nord. Le point qui s’y trouvait au moment "
                "de la naissance est l’IC. On ne peut pas le voir : il est sous l’horizon.",
                "L’IC est toujours exactement opposé au MC : son signe est donc l’opposé de celui du Milieu du Ciel. Comme "
                "le MC, il dépend de l’heure exacte de la naissance et change de signe toutes les deux heures en moyenne.",
            ]),
            ("D’où vient ce point", [
                "Le nom est latin : imum coeli, « fond du ciel ». Dans la plupart des systèmes de maisons, l’IC est le début "
                "de la maison 4. La devise latine de cette maison est Genitor, « géniteur ».",
                "Pour les astrologues hellénistiques, l’IC était le point le plus éloigné de la partie visible du ciel. On y "
                "voyait donc la demeure des Enfers, l’Hadès. Ils reliaient la maison 4 au père, mais ne faisaient pas de "
                "l’IC son point de départ. Leurs maisons se divisaient par signes entiers, et l’IC pouvait tomber dans la "
                "maison 3, 4 ou 5.",
            ]),
            ("Symbole", [
                "Le point le plus bas et le plus caché du ciel est un symbole des racines et des fondations, de ce qui ne se "
                "voit pas de l’extérieur mais soutient tout le reste. Si le MC est le sommet vers lequel monte une personne, "
                "l’IC est la terre où elle pousse.",
            ]),
            ("Faits curieux", [[
                "La tradition reliait l’IC à l’un des parents, le plus souvent la mère. Les astrologues modernes y voient "
                "aussi le père, ou les deux : il n’y a pas de consensus.",
                "L’IC décrit également les circonstances de la fin de la vie : le « fond » du thème est à la fois le début et "
                "la fin du chemin.",
                "Le lien entre la maison 4 et le Cancer est une idée moderne : les astrologues traditionnels, qui divisaient "
                "les maisons par signes entiers, ne le faisaient pas.",
            ]]),
        ],
        "keywords": ("racines et famille, foyer, parents, héritage, besoin de sécurité, fondations intérieures, "
                     "aboutissement des choses"),
        "chart": [
            "**Le signe de l’IC** décrit ce dont une personne a besoin pour se sentir chez elle et l’atmosphère qu’elle "
            "apporte de sa famille. Il n’y a pas de calcul à part pour l’IC : son signe est l’opposé de celui du MC, que "
            "vous pouvez trouver dans le [calcul du Milieu du Ciel](fr/calcul-milieu-du-ciel).",
            "**Le maître de l’IC** est la planète qui gouverne le signe du Fond du Ciel. Sa maison suggère où une personne "
            "cherche un appui et le sentiment d’être chez elle.",
            "**Les planètes proches de l’IC** agissent en profondeur et sans se voir : leurs qualités viennent souvent de "
            "l’enfance et de la famille.",
            "**L’axe IC — MC** se lit comme un tout : ce qu’une personne construit dans le monde extérieur (MC) repose sur "
            "ce qu’elle a au-dedans et dans sa famille (IC).",
        ],
        "calc": "fr/calcul-milieu-du-ciel",
    },
    "Chiron": {
        "slug": "chiron",
        "name": "Chiron",
        "mark": "⚷",
        "nick": "point sensible",
        "lead": ("Chiron est un petit corps céleste découvert seulement en 1977. Il porte le nom du sage centaure, "
                 "guérisseur et maître des héros, blessé par une flèche, d’une plaie qui ne guérit jamais. En astrologie, "
                 "Chiron montre le point sensible d’une personne et comment l’expérience de la douleur devient la capacité "
                 "de soutenir les autres."),
        "sections": [
            ("Ce que c’est dans le ciel", [
                "Chiron tourne autour du Soleil entre Saturne et Uranus. Le point de son orbite le plus proche du Soleil est "
                "voisin de Saturne, et le plus éloigné, voisin d’Uranus. Un tour lui prend environ 50 ans.",
                "L’orbite est très allongée. Chiron passe donc un peu plus d’un an dans certains signes, et jusqu’à 8 ans "
                "dans d’autres.",
                "Chiron est le premier corps connu d’une classe nouvelle, les centaures ; il est à la fois une planète "
                "mineure et une comète. En 1989, on a observé autour de lui une enveloppe diffuse comme celle d’une comète, "
                "et en 1993, une queue. C’est pourquoi il porte aussi une désignation de comète : 95P/Chiron.",
            ]),
            ("D’où vient ce point", [
                "Chiron a été découvert par l’astronome Charles Kowal le 1er novembre 1977, sur des clichés pris à "
                "l’observatoire Palomar le 18 octobre. C’était alors la planète mineure connue la plus lointaine, et les "
                "journaux l’ont appelée un temps la « dixième planète ». Le nom du centaure fut approuvé en 1978. Plus tard, "
                "d’autres corps de la même classe reçurent à leur tour des noms de centaures.",
                "Les astrologues de l’Antiquité ne savaient rien de Chiron : il n’est entré en astrologie qu’à la fin du XXe "
                "siècle. Son symbole ⚷ a été imaginé par l’astrologue Al Morrison. Il ressemble à une clé, et aussi aux "
                "lettres O et K : « Object Kowal ».",
            ]),
            ("Mythe et symbole", [
                "Le centaure Chiron était le fils du titan Cronos et de la nymphe Philyra. Sa mère l’abandonna. Chiron fut "
                "élevé par Apollon, qui lui enseigna la musique, le tir à l’arc, la médecine et la prophétie. Artémis lui "
                "apprit à chasser.",
                "Les mythes décrivent les autres centaures comme sauvages, mais Chiron comme le plus sage et le plus juste "
                "d’entre eux. On lui attribuait la découverte des plantes médicinales. Parmi ses élèves se trouvaient "
                "Asclépios, le dieu de la médecine, ainsi qu’Achille, Jason, Actéon et Aristée.",
                "Pendant un combat près de la grotte du centaure Pholos, une flèche empoisonnée du sang de l’Hydre atteignit "
                "Chiron à la cuisse. Il était immortel : il ne pouvait ni mourir ni guérir. Chiron renonça de lui-même à son "
                "immortalité, ce qui permit à Zeus de libérer Prométhée. Les Grecs voyaient Chiron dans le ciel, dans la "
                "constellation du Centaure.",
                "De là vient l’image principale de Chiron en astrologie : le « guérisseur blessé », celui qui peut aider les "
                "autres justement parce qu’il connaît la douleur de l’intérieur.",
            ]),
            ("Faits curieux", [[
                "Chiron avait été photographié bien avant sa découverte : le plus ancien cliché connu date de 1895, à "
                "l’observatoire de Harvard, mais personne ne l’avait remarqué à l’époque.",
                "Chiron a des anneaux. Parmi les comètes connues, c’est la seule à en posséder.",
                "Chiron vient très probablement de la ceinture de Kuiper, au-delà de Neptune. Les orbites des centaures sont "
                "instables : dans un million d’années, Chiron sera sans doute une comète ordinaire.",
            ]]),
        ],
        "keywords": ("point sensible et douleur ancienne ; guérison qui ne vient pas d’un coup ; capacité d’enseigner, de "
                     "conseiller et de soutenir ; compassion née de sa propre expérience"),
        "chart": [
            "**Le signe de Chiron** est partagé par toute une génération : il montre ce qui fait mal à beaucoup de gens nés "
            "ces années-là. Trouvez-le avec votre date de naissance, avec une description de chaque signe, dans le [calcul "
            "de Chiron](fr/calcul-chiron).",
            "**La maison de Chiron** rend le thème personnel : elle montre le domaine où une personne est la plus "
            "vulnérable et où, avec le temps, elle comprend le mieux les autres.",
            "**Les aspects serrés à Chiron** montrent quelle planète touche cette sensibilité. Avec la Lune, ce sont les "
            "sentiments et la famille ; avec Mars, le droit d’agir et de se défendre.",
            "**Le retour de Chiron** à sa place dans le thème arrive vers 50–51 ans. Le thème sensible se fait de nouveau "
            "remarquer, mais la personne l’aborde désormais avec une expérience qu’elle peut partager.",
        ],
        "calc": "fr/calcul-chiron",
    },
    "Mean_Lilith": {
        "slug": "lilith",
        "name": "Lilith (Lune noire)",
        "menu": "Lilith",
        "mark": "⚸",
        "nick": "ce qui est caché",
        "lead": ("Lilith, ou la Lune noire, est un point et non un corps : l’endroit où la Lune est le plus loin de la Terre. "
                 "Elle porte le nom de la légendaire première femme d’Adam, qui refusa de se soumettre. En astrologie, "
                 "Lilith décrit les désirs et les parts de soi qu’une personne a appris à retenir."),
        "sections": [
            ("Ce que c’est dans le ciel", [
                "La Lune ne tourne pas autour de la Terre en cercle, mais sur une ellipse allongée. Le point de cette ellipse "
                "le plus éloigné de la Terre s’appelle l’apogée, et c’est lui que les astrologues d’aujourd’hui appellent "
                "Lilith. Certains utilisent plutôt le second foyer, « vide », de l’ellipse : la Terre occupe le premier.",
                "Ce point bouge aussi : il parcourt tout le zodiaque en 8 ans et 10 mois et passe environ 9 mois dans chaque "
                "signe. À cet endroit du ciel, on ne voit rien, d’où le nom de « Lune noire ».",
                "Il existe deux versions courantes. La Lilith moyenne avance régulièrement, tandis que la Lilith vraie "
                "oscille ; l’écart entre les deux atteint plusieurs degrés, parfois plus de dix. Notre site calcule la "
                "moyenne.",
            ]),
            ("D’où vient ce point", [
                "En 1898, le scientifique Georg Waltemath affirma avoir découvert une deuxième lune de la Terre. On ne put le "
                "confirmer, et au début du XXe siècle les scientifiques rejetèrent sa découverte.",
                "En 1918, l’astrologue Walter Gorn Old, qui signait Sepharial, annonça que la Terre avait une lune sombre et "
                "invisible, et l’appela Lilith. Il affirmait que c’était la même lune que celle de Waltemath et qu’il "
                "l’avait lui-même vue passer devant le Soleil.",
                "On n’a trouvé aucune deuxième lune de la Terre. Le nom est pourtant resté : aujourd’hui, les astrologues le "
                "donnent à l’apogée de l’orbite de la vraie Lune.",
            ]),
            ("Mythe et symbole", [
                "En Mésopotamie, on croyait à des esprits nocturnes appelés lilītu. Lilith n’est nommée qu’une fois dans la "
                "Bible, au livre d’Isaïe (34:14). Les chercheurs discutent encore pour savoir s’il s’agit d’une démone ou "
                "d’un oiseau de nuit : l’ancienne traduction anglaise parle d’une « chouette ».",
                "La plus ancienne mention connue de Lilith comme être à part se trouve dans les manuscrits de la mer Morte. "
                "L’histoire la plus célèbre est racontée par l’Alphabet de Ben Sira, texte médiéval : Lilith y est la "
                "première femme d’Adam, créée en même temps que lui et de la même argile. Elle refusa de se soumettre à "
                "Adam, prononça le nom secret de Dieu et s’envola de l’Éden. Dieu envoya trois anges la ramener, mais Lilith "
                "ne revint pas.",
                "Lilith est ainsi devenue un symbole de la part de soi que l’on ne peut dompter : l’indépendance, le désir et "
                "le droit de dire « non ». Au XXe siècle, son image a été réinterprétée, et certains y voient un symbole "
                "des femmes fortes et de leurs droits.",
            ]),
            ("Faits curieux", [[
                "Il existe aussi un astéroïde 1181 Lilith, découvert en 1927. C’est un corps réel, mais il n’a rien à voir "
                "avec la Lune noire des astrologues.",
                "Le point opposé à Lilith, celui de l’orbite de la Lune le plus proche de la Terre, est appelé Priape par "
                "certains astrologues.",
                "Si un autre site indique un signe différent pour Lilith, c’est très probablement qu’il calcule la Lilith "
                "vraie et non la Lilith moyenne.",
            ]]),
        ],
        "keywords": ("désirs cachés, instincts, indépendance, droit de dire « non », ombre, honte et liberté face à elle"),
        "chart": [
            "**Le signe de Lilith** montre quels désirs et quels traits une personne a pu apprendre à voir comme "
            "« incorrects ». Trouvez-le avec votre date de naissance dans le [calcul de Lilith](fr/calcul-lilith).",
            "**La maison de Lilith** montre le domaine où une personne ressent le plus fort l’interdit, ou celui où elle veut "
            "se libérer des règles.",
            "**Les aspects serrés à Lilith** montrent quelle planète touche le désir retenu : avec Vénus, le désir et le "
            "charme ; avec le Soleil, le droit d’être soi.",
            "**Ce qui aide :** ne pas lutter contre cette part de soi, mais lui donner une forme tranquille. Elle devient "
            "alors une force et non une source de honte.",
        ],
        "calc": "fr/calcul-lilith",
    },
}
