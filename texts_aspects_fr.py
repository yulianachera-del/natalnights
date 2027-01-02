"""« Les aspects les plus exacts » en français (étape 4 de la version française, partie 6, 02.01.2027).

Les mêmes parties que l’étape ukrainienne (interpret.aspects_reading / aspect_details, texts_aspects, texts_figures) et que
texts_aspects_es : le texte de la paire (PAIRS — clés et variantes de texts_aspects.ASPECT_PAIRS : « conj », « soft »,
« hard », « all »), la façon dont chaque point agit dans son signe (texts_base_fr.ACT / SIGN_STYLE), la façon dont travaille
l’aspect et les domaines de la vie (maisons), l’orbe quand il apporte quelque chose, et un pas concret sans répétition dans la
section. « vous », sans accord de genre sur la personne qui lit.
"""

TITLE = "Les aspects les plus exacts"
INTRO = ("Les aspects montrent comment s’accordent les différentes parties de vous. Les aspects harmonieux sont des ressources ; les "
         "aspects tendus, des zones de croissance. Voici jusqu’à {n} des plus exacts.")
LABEL = {"conjunction": "conjonction", "trine": "trigone", "sextile": "sextile", "square": "carré", "opposition": "opposition"}
ITEM_TITLE = "{p1} — {label} — {p2} (orbe {orb}°)"

PAIRS = {
    ("Sun", "Moon"): {
        "conj": "Votre volonté et vos sentiments vont d’un même pas : vous avez un sens d’unité intérieure et vous savez ce que vous voulez. "
                "Il est utile de vous regarder parfois de l’extérieur, car cet accord peut être si fort que les autres points de vue ne se "
                "remarquent pas tout de suite.",
        "soft": "Ce que vous voulez et ce que vous ressentez s’accordent ; cela donne un calme intérieur et une confiance sur lesquels vous "
                "appuyer dans les moments difficiles.",
        "hard": "Ce que vous voulez et ce qu’il vous faut pour être en paix s’éloignent parfois. L’équilibre vient quand vous donnez la "
                "parole aux deux : à la volonté et aux sentiments.",
    },
    ("Sun", "Mercury"): {
        "conj": "Vous pensez et vous parlez à partir de vous : vos mots sonnent donc avec conviction. Il est utile de remarquer parfois où "
                "votre avis n’est qu’un avis possible parmi d’autres.",
    },
    ("Sun", "Venus"): {
        "conj": "Vous avez du charme et du goût ; l’amour et la beauté font partie de qui vous êtes, et vous savez rendre le monde autour de "
                "vous plus agréable.",
    },
    ("Sun", "Mars"): {
        "conj": "Vous avez beaucoup d’énergie et de détermination, et vous agissez vite et fort. Il est bon d’avoir une activité capable de "
                "contenir ce feu, et du temps pour récupérer.",
        "soft": "Votre volonté devient facilement action : vous avez de l’initiative et de l’endurance. C’est une ressource fiable dans tout "
                "ce que vous faites.",
        "hard": "Votre énergie déborde parfois en disputes ou en hâte. Quand vous la dirigez vers un but et non vers une querelle, elle "
                "devient une grande force.",
    },
    ("Sun", "Jupiter"): {
        "conj": "Vous avez de l’optimisme et un cœur généreux, et votre confiance ouvre des portes. Il suffit de bien mesurer vos forces pour "
                "que les grands projets deviennent réels.",
        "soft": "Vous avez de l’optimisme et de la générosité ; le soutien vient souvent au moment même où vous y croyez.",
        "hard": "Vous avez tendance à prendre beaucoup sur vous et à promettre généreusement. Le sens de la mesure fait de cette ampleur un "
                "vrai succès.",
    },
    ("Sun", "Saturn"): {
        "conj": "Vous avez du sérieux et le sens des responsabilités, et la maturité est peut-être venue tôt. Le succès arrive lentement mais "
                "il dure, et les années apportent une légèreté qui manquait avant.",
        "soft": "Vous avez de l’endurance et de la discipline : vous savez vous fixer des buts lointains et y travailler avec constance.",
        "hard": "Croire en vous est parfois difficile, et les obstacles vous freinent. C’est en les dépassant que vous bâtissez une confiance "
                "qui ne s’en va pas, et la bienveillance envers vous-même aide beaucoup.",
    },
    ("Sun", "Uranus"): {
        "conj": "Vous avez une individualité très marquée et vous ne supportez pas les cases ; il vous faut de la liberté pour être vous, et "
                "votre différence est un don.",
        "soft": "Vous avez de l’originalité et vous vous ouvrez facilement à la nouveauté ; les idées et les changements inattendus jouent "
                "souvent en votre faveur.",
        "hard": "Votre désir de liberté se heurte parfois aux circonstances. Les virages brusques vous apprennent à unir indépendance et "
                "stabilité sans sacrifier l’une à l’autre.",
    },
    ("Sun", "Neptune"): {
        "conj": "Vous avez de la sensibilité, un côté rêveur et du talent créatif. Des limites claires vous aident à ne pas vous dissoudre dans "
                "les attentes des autres et à rester sur votre chemin.",
        "soft": "Vous avez beaucoup d’imagination et d’intuition ; l’inspiration et la compassion vous aident à créer et à prendre soin des "
                "autres.",
        "hard": "Les rêves et la réalité s’éloignent parfois. Il est utile de vérifier les faits et de voir les gens tels qu’ils sont : un "
                "rêve devient alors un guide et non un piège.",
    },
    ("Sun", "Pluto"): {
        "conj": "Vous avez une volonté puissante et une force intérieure ; la vie vous invite plus d’une fois à des changements profonds, et "
                "vous savez grandir avec eux.",
        "soft": "Vous savez vous concentrer et changer en profondeur ; votre endurance se voit dans les temps difficiles.",
        "hard": "Vous pouvez rencontrer des questions de pouvoir et de contrôle. Votre force grandit quand vous lâchez le besoin de tout diriger "
                "et que vous faites confiance au mouvement.",
    },
    ("Sun", "Ascendant"): {
        "conj": "Vous vous montrez avec intensité : qui vous êtes se voit au premier regard.",
        "soft": "Votre personnalité s’exprime avec harmonie, et l’on vous accepte facilement telle que se montre votre nature.",
        "hard": "Qui vous êtes et l’impression que vous laissez ne coïncident pas toujours ; vous vous connaissez souvent mieux à travers les "
                "autres.",
    },
    ("Sun", "Medium_Coeli"): {
        "conj": "Vous cherchez un rôle visible dans le monde, et votre vocation est très liée à votre personnalité.",
        "soft": "Vos points forts trouvent facilement leur usage dans votre travail, et la reconnaissance vient naturellement.",
        "hard": "Les désirs personnels et les exigences de la carrière ou de la famille tirent parfois dans des sens différents ; vous cherchez "
                "un travail où être vous.",
    },
    ("Moon", "Mercury"): {
        "conj": "Vous pensez avec les sentiments et vous retenez bien les détails affectifs ; vous parlez avec sincérité, et cela s’entend.",
        "soft": "Vous exprimez facilement ce que vous ressentez et vous comprenez les autres ; la tête et le cœur s’accordent.",
        "hard": "La tête et le cœur se disputent parfois. Donnez la parole aux deux : écrivez ce que vous pensez et, à part, ce que vous "
                "ressentez.",
    },
    ("Moon", "Venus"): {
        "conj": "Vous avez de la tendresse et de la douceur, vous savez faire d’un endroit un vrai foyer, et vous donnez de l’amour en prenant "
                "soin.",
        "soft": "Aimer et recevoir de l’amour vous est facile ; vous avez un abord aimable et vous créez de l’harmonie autour de vous.",
        "hard": "Le besoin de sécurité et l’envie de plaisir s’éloignent parfois. Remarquez quand vous cherchez une consolation au-dehors, et "
                "quand il faut prendre soin de vous au-dedans.",
    },
    ("Moon", "Mars"): {
        "conj": "Vos sentiments s’allument vite et fort, et vous défendez vos proches avec ardeur. Il est bon d’avoir des façons sûres de "
                "relâcher la pression.",
        "soft": "Vous avez de l’énergie et du courage affectif ; vos sentiments vous donnent de la force au lieu d’en prendre.",
        "hard": "Les émotions tournent facilement à l’irritation. Une pause avant de réagir, et le mouvement, font que cette force vous sert au "
                "lieu de vous blesser.",
    },
    ("Moon", "Jupiter"): {
        "conj": "Vous avez de la générosité, de la chaleur et de l’optimisme, et votre bonté attire les gens. La mesure dans les émotions et les "
                "plaisirs évite que cette générosité ne vous épuise.",
        "soft": "Vous avez un cœur généreux et de la confiance dans le bien ; le soutien vient souvent quand il est le plus nécessaire.",
        "hard": "Vous avez tendance aux extrêmes affectifs. L’équilibre vient quand vous savez vous arrêter à temps et vous demander ce que vous "
                "voulez vraiment.",
    },
    ("Moon", "Saturn"): {
        "conj": "Vous gardez vos sentiments avec réserve, et vous avez appris tôt à compter sur vous. La tendresse envers vous-même devient, avec "
                "les années, votre plus grand appui.",
        "soft": "Vous avez de la stabilité affective et l’on peut compter sur vous ; vos sentiments sont profonds et fidèles.",
        "hard": "Montrer ce que vous ressentez ou demander du soutien peut être difficile. Chaque fois que vous vous permettez un moment de "
                "faiblesse, votre force intérieure ne fait que grandir.",
    },
    ("Moon", "Uranus"): {
        "conj": "Votre humeur est changeante et vos sentiments peu communs ; il vous faut de la liberté affective et un espace à vous.",
        "soft": "Vous vous adaptez facilement aux changements et vous tenez à l’indépendance dans les relations ; la nouveauté vous inspire.",
        "hard": "Vos sentiments changent de façon inattendue, et le besoin de liberté se dispute avec celui de proximité. Votre propre rythme est "
                "la clé du calme.",
    },
    ("Moon", "Neptune"): {
        "conj": "Vous avez une sensibilité et une compassion rares, et vous absorbez facilement l’humeur des autres ; le silence et vos propres "
                "limites vous aident à récupérer.",
        "soft": "Vous avez une intuition fine et une imagination riche ; vous sentez les gens, et vous savez faire passer les sentiments dans la "
                "création.",
        "hard": "Les sentiments peuvent être confus, et l’idéalisation mène à la déception. Il est utile d’apprendre à distinguer vos émotions de "
                "celles des autres.",
    },
    ("Moon", "Pluto"): {
        "conj": "Vos sentiments sont profonds et intenses ; la confiance est une grande chose pour vous, et une fois qu’elle existe, elle est "
                "presque indestructible.",
        "soft": "Vous avez de la force affective et vous savez revenir à la vie après la douleur ; les sentiments profonds ne vous effraient pas.",
        "hard": "Les émotions fortes ou le besoin de contrôle peuvent peser. L’honnêteté envers vous-même et le soutien de personnes de confiance "
                "font de cette profondeur une force.",
    },
    ("Moon", "Ascendant"): {
        "conj": "Vos sentiments se remarquent aussitôt ; vous dégagez de la chaleur, de la sensibilité et de l’ouverture.",
        "soft": "Vous avez un abord aimable et attentionné, et l’on est bien près de vous.",
        "hard": "Votre humeur au-dedans et votre comportement en public sont souvent différents, et vos proches agissent beaucoup sur votre état ; "
                "remarquez ce dont vous avez besoin, vous.",
    },
    ("Moon", "Medium_Coeli"): {
        "conj": "Votre vocation est liée aux gens et au soin, et la vie publique agit beaucoup sur votre humeur.",
        "soft": "Il vous est facile d’accorder famille et carrière ; vos sentiments indiquent la bonne voie professionnelle.",
        "hard": "La maison et le travail se disputent votre temps et vos forces : les équilibrer est donc un art important pour vous.",
    },
    ("Mercury", "Venus"): {
        "conj": "Vous parlez avec douceur et élégance, vous avez le sens des mots et vous trouvez facilement un accord.",
        "soft": "Votre façon de parler est aimable et diplomate ; vous savez dire une chose désagréable sans blesser.",
    },
    ("Mercury", "Mars"): {
        "conj": "Vous pensez vite et vos mots sont tranchants ; vous avez de la force dans le débat, et une pause avant de répondre vous donne "
                "encore plus de poids.",
        "soft": "Votre esprit est actif et décidé : vous passez vite de la pensée à l’acte.",
        "hard": "Vous avez tendance aux disputes et aux mots coupants. Un esprit vif travaille mieux quand il écoute d’abord et répond ensuite.",
    },
    ("Mercury", "Jupiter"): {
        "conj": "Vous pensez en grand et vous adorez apprendre ; vous parlez facilement de vastes idées, et l’attention au détail leur donne du "
                "poids.",
        "soft": "Vous avez un don pour apprendre, enseigner et manier les mots ; expliquer et inspirer vous vient facilement.",
        "hard": "Vous avez tendance à embrasser trop d’idées à la fois. La précision fait de cette largeur une sagesse.",
    },
    ("Mercury", "Saturn"): {
        "conj": "Vous pensez avec sérieux et cohérence ; vos conclusions sont bien fondées, et la confiance en votre propre avis grandit avec les "
                "années.",
        "soft": "Vous avez un esprit discipliné et pratique ; vous planifiez bien et vous menez une pensée jusqu’au bout.",
        "hard": "Prendre la parole ou croire à vos propres idées peut être difficile. La préparation et l’expérience donnent peu à peu de "
                "l’assurance.",
    },
    ("Mercury", "Uranus"): {
        "conj": "Vous pensez à la vitesse de l’éclair et hors des sentiers battus ; les idées inattendues semblent venir de nulle part.",
        "soft": "Vous avez un esprit inventif et du flair pour la nouveauté ; la technique et les idées audacieuses vous sont vite familières.",
        "hard": "Vos pensées sautent d’un sujet à l’autre, et l’impatience empêche de finir. Votre originalité fleurit quand vous lui donnez un "
                "point fixe.",
    },
    ("Mercury", "Neptune"): {
        "conj": "Vous pensez en images, vous avez un don poétique et une forte intuition ; vérifier les faits rend ce don fiable.",
        "soft": "L’imagination et l’intuition vous soufflent des solutions ; la création, la musique et la compréhension fine des gens vous "
                "réussissent.",
        "hard": "Vos pensées peuvent être floues et vos mots imprécis. Notez l’important et vérifiez ce que vous avez entendu : l’intuition "
                "devient alors claire.",
    },
    ("Mercury", "Pluto"): {
        "conj": "Vous avez un esprit pénétrant et le pouvoir de convaincre ; vous voyez le fond des choses et la surface vous suffit rarement.",
        "soft": "Vous savez chercher en profondeur et parler de façon convaincante ; l’analyse et la psychologie vous réussissent.",
        "hard": "Vos pensées se fixent parfois trop sur une seule chose, et vos mots sonnent plus durement que voulu. La force de votre esprit "
                "grandit quand vous n’avez pas besoin de gagner.",
    },
    ("Mercury", "Ascendant"): {
        "conj": "Vous dégagez de la vivacité d’esprit et de l’aisance, et votre intelligence est votre carte de visite.",
        "soft": "Vous trouvez facilement un terrain d’entente et vous vous exprimez clairement.",
        "hard": "Ce que vous pensez et la façon dont on vous comprend ne coïncident pas toujours ; des mots clairs évitent les malentendus.",
    },
    ("Mercury", "Medium_Coeli"): {
        "conj": "Votre vocation est liée aux mots, au savoir ou à la communication.",
        "soft": "Le savoir et l’art de parler aident votre travail.",
        "hard": "Trouver comment employer vos connaissances dans votre métier peut être difficile ; un plan clair et de la patience aident.",
    },
    ("Venus", "Mars"): {
        "conj": "Vous avez de la passion et de l’attrait ; en amour, il vous faut autant de tendresse que de feu.",
        "soft": "Vous unissez la tendresse et la passion avec harmonie ; il vous est facile de montrer vos sentiments et de trouver un écho.",
        "hard": "Le désir et le sentiment ne coïncident pas toujours ; il y a des étincelles dans vos relations, et une conversation honnête aide à "
                "trouver l’harmonie.",
    },
    ("Venus", "Jupiter"): {
        "conj": "Vous avez de la générosité et le sens de l’accueil, vous aimez les plaisirs de la vie, et vous avez de la chance en amour et en "
                "amitié.",
        "soft": "Vous avez de la bienveillance et un grand cœur ; les gens vous répondent avec chaleur.",
        "hard": "Vous avez tendance aux excès dans la dépense ou le plaisir, et vous pouvez idéaliser l’amour ; la mesure fait durer la joie.",
    },
    ("Venus", "Saturn"): {
        "conj": "En amour, vous avez du sérieux et de la fidélité ; vous ouvrez vos sentiments lentement, mais pour longtemps.",
        "soft": "Dans les relations, on peut compter sur vous ; vous bâtissez l’amour sur la confiance et vous préférez la qualité à la quantité.",
        "hard": "Croire que l’on vous aime tout simplement peut être difficile. L’expérience et la maturité font fondre peu à peu cette prudence, "
                "et l’amour devient calme et fiable.",
    },
    ("Venus", "Uranus"): {
        "conj": "Les personnes et les relations peu communes vous attirent ; vous tenez à la liberté, même en amour.",
        "soft": "Vous unissez l’attachement et l’indépendance ; l’amour arrive à l’improviste et apporte de la fraîcheur.",
        "hard": "Vous désirez la proximité et vous craignez en même temps de perdre votre liberté. Les meilleures relations, pour vous, laissent de "
                "la place aux deux besoins.",
    },
    ("Venus", "Neptune"): {
        "conj": "Vous avez un côté romantique et rêveur, et un goût artistique fin ; regarder sans lunettes roses protège vos sentiments.",
        "soft": "Vous avez de la tendresse, de la compassion et de la créativité ; vous sentez la beauté, la musique et l’art.",
        "hard": "Vous avez tendance à idéaliser l’amour. Un regard honnête sur la personne à vos côtés protège vos sentiments et rend l’amour plus "
                "profond.",
    },
    ("Venus", "Pluto"): {
        "conj": "Vous aimez avec profondeur et passion, et les relations vous changent jusqu’aux racines.",
        "soft": "Vos sentiments sont forts et profonds ; l’amour vous permet de vous renouveler.",
        "hard": "L’amour peut apporter de la jalousie ou de la dépendance. La force de vos sentiments devient guérison quand vous lâchez le "
                "contrôle et choisissez la confiance.",
    },
    ("Venus", "Ascendant"): {
        "conj": "Vous avez du charme et un abord aimable, et vous savez plaire ; la beauté et le goût font partie de votre image.",
        "soft": "Vous laissez une impression agréable et vous trouvez facilement un terrain d’entente.",
        "hard": "Plaire compte pour vous ; rappelez-vous que vous avez de la valeur même quand vous ne vous adaptez pas aux autres.",
    },
    ("Venus", "Medium_Coeli"): {
        "conj": "Votre vocation peut être liée à la beauté, à l’art ou au contact humain, et votre charme aide votre carrière.",
        "soft": "Votre amabilité et votre goût aident dans votre métier, et les relations de travail se passent bien.",
        "hard": "La vie personnelle et la carrière se font parfois concurrence ; vous cherchez une façon d’unir l’amour et le travail.",
    },
    ("Mars", "Jupiter"): {
        "conj": "Vous avez beaucoup d’énergie et d’enthousiasme ; vous entreprenez de grandes choses, et un plan vous aide à les mener à terme.",
        "soft": "Vous avez de l’énergie, de l’audace et de la chance dans l’action, et votre enthousiasme est contagieux.",
        "hard": "Vous avez tendance à la hâte et au risque. Votre élan apporte le succès quand vous planifiez à l’avance.",
    },
    ("Mars", "Saturn"): {
        "conj": "Vous avez de la ténacité et de la résistance, même si la peur ou le devoir freinent parfois votre énergie ; pas à pas, vous "
                "obtenez énormément.",
        "soft": "Vous pouvez travailler longtemps et avec concentration ; la discipline rend votre énergie remarquablement efficace.",
        "hard": "Vous semblez appuyer en même temps sur l’accélérateur et sur le frein. Quand vous agissez peu à peu et avec un plan, l’irritation "
                "et la fatigue passent.",
    },
    ("Mars", "Uranus"): {
        "conj": "Vous agissez avec audace et de façon inattendue ; il vous faut la liberté d’agir.",
        "soft": "Vous êtes capable d’inventer dans l’action et vous réagissez vite aux changements ; les décisions audacieuses vous réussissent.",
        "hard": "Vous avez tendance aux gestes impulsifs. La prudence avec la vitesse, le risque et les machines protège votre courage.",
    },
    ("Mars", "Neptune"): {
        "conj": "Votre énergie se nourrit d’inspiration ; vous agissez mieux pour un rêve ou pour aider les autres.",
        "soft": "Vous savez agir avec intuition et créativité ; votre énergie porte ses fruits dans l’art, la danse ou le service.",
        "hard": "Votre énergie peut être instable et vos buts flous. Un but clair et du repos aident à ne pas disperser vos forces.",
    },
    ("Mars", "Pluto"): {
        "conj": "Vous avez une volonté et une endurance immenses ; vous ne reculez pas, et vous êtes capable de changements profonds.",
        "soft": "Vous avez de la ténacité et de la force, et dans les situations difficiles vous savez vous relever.",
        "hard": "Vous pouvez rencontrer une rivalité féroce ou votre propre colère. Votre force devient créatrice quand vous la dirigez "
                "consciemment.",
    },
    ("Mars", "Ascendant"): {
        "conj": "Vous dégagez de l’énergie et de la décision ; vous agissez franchement et vous n’aimez pas attendre.",
        "soft": "Vous montrez de l’initiative et de l’énergie, et l’on voit en vous de la force et de l’assurance.",
        "hard": "Votre force sort parfois avec brusquerie ou en disputes ; le calme lui donne plus de poids.",
    },
    ("Mars", "Medium_Coeli"): {
        "conj": "Vous avez de l’ambition et de la ténacité dans votre carrière ; il vous faut un travail où agir et guider.",
        "soft": "Votre énergie trouve facilement son usage dans votre métier, et vous savez atteindre vos buts.",
        "hard": "Les ambitions professionnelles peuvent se heurter à l’autorité ou aux affaires de famille ; vous apprenez à défendre votre "
                "position avec sagesse.",
    },
    ("Jupiter", "Saturn"): {
        "conj": "Vous unissez l’optimisme et la prudence ; vous réalisez les grands projets lentement, mais pour de vrai.",
        "soft": "Vous savez unir la foi et le bon sens, et votre croissance est stable et bien mesurée.",
        "hard": "Le désir de grandir et la peur du risque tirent dans des sens différents ; l’équilibre vient avec la confiance dans les pas "
                "progressifs.",
    },
    ("Jupiter", "Uranus"): {
        "conj": "Vous désirez la liberté et les occasions inattendues, et la chance vient souvent d’un coup.",
        "soft": "Vous avez de la chance avec la nouveauté et l’insolite ; les idées audacieuses vous ouvrent des portes.",
        "hard": "Vous avez tendance aux décisions brusques ; il vaut la peine de peser d’abord les occasions inattendues.",
    },
    ("Jupiter", "Neptune"): {
        "conj": "Vous avez de l’idéalisme, de la générosité et une vie spirituelle ; la foi et les rêves vous inspirent, vous et les autres.",
        "soft": "Vous avez de la compassion et une imagination créatrice, et vous savez inspirer les gens.",
        "hard": "Vous avez tendance aux illusions et à l’excès d’optimisme ; un regard sobre protège vos rêves.",
    },
    ("Jupiter", "Pluto"): {
        "conj": "Vous cherchez de grandes réussites et de l’influence, et vous avez la force de changer les circonstances.",
        "soft": "Vous savez saisir les occasions de changement profond et de croissance.",
        "hard": "La soif de succès peut mener aux extrêmes ; votre force grandit quand elle sert de bonnes causes.",
    },
    ("Jupiter", "Ascendant"): {
        "conj": "Vous dégagez de l’optimisme et de la générosité, et vous avez souvent de la chance.",
        "soft": "Vous avez un abord aimable et ouvert, et les gens vous aident volontiers.",
        "hard": "Vous avez tendance à promettre beaucoup et à attendre beaucoup des autres ; la mesure rend votre générosité convaincante.",
    },
    ("Jupiter", "Medium_Coeli"): {
        "conj": "Vous avez de la chance dans votre carrière ; vous pouvez gagner en autorité et en reconnaissance.",
        "soft": "Votre métier est lié à la croissance et aux occasions, et vous avancez facilement.",
        "hard": "Vous vous fixez des buts professionnels élevés ; avancer pas à pas apporte un vrai succès.",
    },
    ("Saturn", "Uranus"): {
        "conj": "Vous unissez l’amour de l’ordre et l’amour de la nouveauté ; vous savez faire d’une idée audacieuse un travail réel.",
        "soft": "Vous savez renouveler l’ancien sans le détruire ; la discipline et l’originalité travaillent ensemble.",
        "hard": "Le besoin de stabilité et le désir de changement se disputent ; vous apprenez à changer peu à peu.",
    },
    ("Saturn", "Neptune"): {
        "conj": "Vous savez donner une forme aux rêves ; les idéaux s’accomplissent avec de la patience et du travail.",
        "soft": "Vous unissez le réalisme et l’imagination, et vous menez bien les projets créatifs ou spirituels.",
        "hard": "Les rêves se heurtent à la réalité, et les peurs peuvent être diffuses ; des limites claires et un plan aident.",
    },
    ("Saturn", "Pluto"): {
        "conj": "Vous avez une endurance immense ; vous pouvez traverser des temps difficiles et reconstruire.",
        "soft": "Vous pouvez travailler longtemps et en profondeur, et votre force est dans la ténacité.",
        "hard": "Vous pouvez ressentir la pression des circonstances ; une fois traversée, elle vous affermit.",
    },
    ("Saturn", "Ascendant"): {
        "conj": "Vous dégagez du sérieux et de la réserve, et l’on voit en vous quelqu’un de fiable.",
        "soft": "Vous dégagez du calme et le sens des responsabilités : les gens vous font donc confiance.",
        "hard": "Vous détendre avec les autres peut être difficile ; l’aisance dans les relations vient avec les années et l’expérience.",
    },
    ("Saturn", "Medium_Coeli"): {
        "conj": "Vous avez de l’ambition et le sens des responsabilités ; votre carrière se construit lentement mais solidement.",
        "soft": "Vous bâtissez votre carrière avec constance et cohérence, et l’autorité vient avec le mérite.",
        "hard": "Le chemin vers la reconnaissance demande de la patience ; les obstacles de carrière apprennent la résistance.",
    },
    ("Uranus", "Neptune"): {
        "all": "Cet aspect dure des années et décrit toute une génération : le désir d’unir la liberté, les techniques nouvelles et la quête "
               "spirituelle.",
    },
    ("Uranus", "Pluto"): {
        "all": "Cet aspect dure des années et décrit toute une génération : un temps de changements brusques, où l’ancien s’en va pour laisser "
               "place au nouveau.",
    },
    ("Neptune", "Pluto"): {
        "all": "Cet aspect dure des décennies et décrit plusieurs générations : un renouveau silencieux et profond des valeurs et de la foi.",
    },
    ("Uranus", "Ascendant"): {
        "conj": "Vous dégagez de l’indépendance et quelque chose de peu commun ; il vous faut de la liberté pour être vous.",
        "soft": "Vous avez de l’originalité et vous vous adaptez facilement aux changements.",
        "hard": "Votre comportement peut être imprévisible et vos relations changeantes ; il vous faut des personnes qui acceptent votre liberté.",
    },
    ("Uranus", "Medium_Coeli"): {
        "conj": "Votre carrière est peu classique et changeante ; il vous faut de la liberté dans votre métier.",
        "soft": "Vous pouvez innover dans votre métier, et les changements vous apportent du succès.",
        "hard": "Les virages brusques dans la carrière ou à la maison vous apprennent la souplesse.",
    },
    ("Neptune", "Ascendant"): {
        "conj": "Vous dégagez de la douceur, du mystère et de la sensibilité, et vous absorbez facilement l’humeur des autres.",
        "soft": "Vous attirez les gens par votre douceur et votre créativité ; ils sentent votre compassion.",
        "hard": "On peut voir en vous autre chose que ce que vous êtes, et vous aussi chez les autres ; il importe de poser clairement vos limites.",
    },
    ("Neptune", "Medium_Coeli"): {
        "conj": "Une vocation créative ou spirituelle, ou le service des autres, vous attire.",
        "soft": "Votre imagination et votre compassion trouvent leur usage dans votre métier.",
        "hard": "Votre voie professionnelle peut manquer de clarté ; un but précis vous aide à ne pas perdre le cap.",
    },
    ("Pluto", "Ascendant"): {
        "conj": "Vous dégagez de la force et du magnétisme ; il est difficile de ne pas vous remarquer.",
        "soft": "Vous avez de la force intérieure et de l’influence sur les gens.",
        "hard": "Les relations peuvent comporter une lutte d’influence ; votre force se montre mieux par la maîtrise de vous.",
    },
    ("Pluto", "Medium_Coeli"): {
        "conj": "Vous cherchez de l’influence et vous êtes capable de grandes réussites dans votre carrière.",
        "soft": "Vous savez transformer votre travail et provoquer des changements profonds.",
        "hard": "Votre carrière passe par des crises et des luttes d’influence ; elles vous donnent plus de force.",
    },
    ("Sun", "Chiron"): {
        "conj": "Votre point sensible est lié à l’estime de soi et au droit d’être vous ; après avoir traversé cette douleur, vous savez aider les "
                "autres à croire en eux.",
        "soft": "Vous savez faire de votre propre douleur une sagesse ; on sent en vous du soutien et de la compréhension.",
        "hard": "Le doute sur votre valeur revient parfois. En acceptant votre vulnérabilité, vous ne perdez pas de force : vous en gagnez.",
    },
    ("Moon", "Chiron"): {
        "conj": "Vos sentiments se blessent facilement, et les anciennes blessures se font sentir longtemps ; en même temps, vous avez une "
                "compassion profonde pour les autres.",
        "soft": "Vous avez de la sensibilité à la douleur des autres et vous savez consoler ; ce que vous avez vécu devient une source de "
                "compassion.",
        "hard": "Le besoin de soin et la peur du rejet peuvent faire mal. La guérison vient quand vous apprenez à prendre soin de vous comme vous "
                "prenez soin des autres.",
    },
    ("Mercury", "Chiron"): {
        "conj": "Prendre la parole ou apprendre a peut-être été difficile, et c’est justement pour cela que vous savez expliquer ce qui est "
                "compliqué et écouter les autres.",
        "soft": "Vos mots peuvent guérir ; le conseil, l’accompagnement et le soutien par la parole vous réussissent.",
        "hard": "La critique de vos idées et de vos mots fait mal ; la confiance vient quand vous vous permettez de vous tromper.",
    },
    ("Venus", "Chiron"): {
        "conj": "En amour, vous avez un côté vulnérable et vous craignez le rejet ; après avoir traversé cette douleur, vous apprenez à aimer avec "
                "profondeur et sincérité.",
        "soft": "Vous savez aimer avec compréhension et accepter les gens avec leurs blessures ; vos relations peuvent guérir.",
        "hard": "D’anciennes déceptions amoureuses ou le doute sur votre propre charme peuvent faire mal ; vous aimer vous-même devient la clé de "
                "la proximité.",
    },
    ("Mars", "Chiron"): {
        "conj": "Vous défendre ou montrer votre force peut être difficile ; une fois que vous l’avez appris, vous protégez ceux pour qui c’est "
                "plus dur.",
        "soft": "Vous savez agir là où d’autres souffrent, et votre courage aide les gens à traverser les difficultés.",
        "hard": "La colère et l’impuissance peuvent alterner ; une action calme et régulière guérit mieux que le combat.",
    },
    ("Jupiter", "Chiron"): {
        "conj": "Vous cherchez un sens à la douleur vécue et vous savez inspirer aux autres l’envie de guérir.",
        "soft": "La foi et l’optimisme aident à guérir vos blessures ; vous pouvez bien guider les autres.",
        "hard": "Vous pouvez douter de votre propre foi ou de votre savoir ; la sagesse vient quand vous acceptez que tout n’a pas de réponse.",
    },
    ("Saturn", "Chiron"): {
        "conj": "Les blessures liées aux limites et à la sévérité deviennent, avec le temps, votre appui et votre force professionnelle.",
        "soft": "Vous travaillez patiemment vos points faibles et vous aidez les autres à faire de même.",
        "hard": "La peur de l’échec et l’impression de ne pas suffire peuvent freiner ; la patience envers vous-même lève peu à peu cette "
                "pression.",
    },
    ("Uranus", "Chiron"): {
        "conj": "Votre vulnérabilité est liée au sentiment de ne pas être comme les autres ; une fois que vous l’acceptez, vous aidez les autres à "
                "être qui ils sont.",
        "soft": "Les approches peu classiques vous aident à guérir et à soutenir les autres.",
        "hard": "Les changements soudains peuvent faire mal ; la souplesse et l’accueil de l’imprévu donnent plus de résistance.",
    },
    ("Neptune", "Chiron"): {
        "conj": "Vous avez une compassion profonde et vous sentez la douleur des autres comme la vôtre ; il importe de protéger vos limites.",
        "soft": "La création, la musique ou la pratique spirituelle aident à guérir les blessures, les vôtres et celles des autres.",
        "hard": "Vous avez tendance à sauver les autres à vos dépens ; la guérison vient quand vous voyez la ligne entre aider et vous sacrifier.",
    },
    ("Pluto", "Chiron"): {
        "conj": "Vous avez traversé une douleur profonde et vous pouvez soutenir les autres dans les crises les plus dures.",
        "soft": "Vous savez faire des blessures une force, et votre guérison peut être profonde et durable.",
        "hard": "Les anciennes blessures peuvent revenir dans une crise, et chaque fois vous en sortez avec un renouveau.",
    },
    ("Ascendant", "Chiron"): {
        "conj": "Votre vulnérabilité se voit dans votre façon de vous montrer ; c’est votre honnêteté sur vos points faibles qui rapproche les gens.",
        "soft": "On sent en vous de la compréhension, et l’on vient chercher votre soutien.",
        "hard": "Le regard des autres peut faire mal, et les anciennes blessures se réveillent dans les relations ; vous accepter guérit peu à peu.",
    },
    ("Medium_Coeli", "Chiron"): {
        "conj": "Votre vocation peut être liée à l’aide, au soin ou à l’accompagnement des autres dans leur croissance.",
        "soft": "Votre propre expérience des difficultés surmontées devient votre force professionnelle.",
        "hard": "Les doutes sur votre place dans le métier ou dans la famille peuvent faire mal ; la voie se trouve par un travail qui aide les "
                "autres.",
    },
    ("Sun", "Mean_Lilith"): {
        "conj": "Vous portez une rébellion et une force que votre entourage n’accepte pas toujours ; il vous importe d’être vous sans demander la "
                "permission.",
        "soft": "Vous savez montrer votre côté dérangeant et rebelle de façon créative, sans détruire.",
        "hard": "Les désirs cachés se heurtent à ce que vous « devriez » être ; l’honnêteté envers vous-même libère la tension intérieure.",
    },
    ("Moon", "Mean_Lilith"): {
        "conj": "Vos sentiments sont forts et indomptables ; vous n’aimez pas qu’on vous dise quoi ressentir.",
        "soft": "Vous acceptez vos émotions d’ombre et vous pouvez parler honnêtement de ce qui est caché.",
        "hard": "Vos propres besoins ou sentiments vous font peut-être honte ; vous accepter donne plus de liberté.",
    },
    ("Mercury", "Mean_Lilith"): {
        "conj": "Vous dites ce que d’autres n’osent pas dire ; vos idées peuvent être provocantes et dérangeantes.",
        "soft": "Vous savez parler des sujets tabous avec profondeur et tact.",
        "hard": "Les pensées que vous cachez pressent au-dedans ; il vaut la peine de trouver des façons sûres de les exprimer.",
    },
    ("Venus", "Mean_Lilith"): {
        "conj": "En amour, l’interdit et l’insolite vous attirent ; vous tenez à la liberté du désir.",
        "soft": "Vous savez unir la tendresse et la sensualité sans avoir honte de vos désirs.",
        "hard": "Le désir et le convenable peuvent se heurter ; en amour, il importe de choisir ce qui nourrit, et non ce qui épuise.",
    },
    ("Mars", "Mean_Lilith"): {
        "conj": "Vous avez une énergie et une passion fortes et indomptables ; vous ne supportez pas les limites.",
        "soft": "Vous savez diriger la passion et la colère vers une action audacieuse et créative.",
        "hard": "La colère retenue peut éclater à l’improviste ; le mouvement, le sport et les conversations honnêtes aident.",
    },
    ("Jupiter", "Mean_Lilith"): {
        "conj": "Vous désirez la liberté de pensée, et vous n’acceptez pas les règles des autres par simple principe.",
        "soft": "Vous savez élargir les limites du permis d’une façon qui vous sert et qui sert les autres.",
        "hard": "Vous avez tendance aux extrêmes dans la recherche de liberté ou de plaisir ; la mesure vous protège.",
    },
    ("Saturn", "Mean_Lilith"): {
        "conj": "Vous freinez vos propres désirs avec trop de sévérité ; vous permettre de désirer est un pas important.",
        "soft": "Vous savez travailler avec discipline vos côtés d’ombre et en faire une force.",
        "hard": "Les règles et les interdits pressent vos désirs ; la maturité vient quand vous choisissez vos propres limites.",
    },
    ("Uranus", "Mean_Lilith"): {
        "conj": "La rébellion est dans votre nature : vous voulez sortir de tous les cadres.",
        "soft": "Votre indépendance vous aide à montrer avec audace ce qui est caché.",
        "hard": "Les élans vers la liberté peuvent être destructeurs ; il importe de ne pas tout casser d’un coup.",
    },
    ("Neptune", "Mean_Lilith"): {
        "conj": "Vos désirs secrets sont enveloppés de rêves ; il importe de distinguer l’imaginaire de la réalité.",
        "soft": "Vous savez exprimer ce qui est caché par l’art, les images et les symboles.",
        "hard": "Vous pouvez vous tromper sur vos propres désirs ; la clarté protège des dépendances.",
    },
    ("Pluto", "Mean_Lilith"): {
        "conj": "Vous avez une force d’ombre profonde et des désirs intenses ; ils demandent à être maniés consciemment.",
        "soft": "Les côtés sombres de l’âme ne vous effraient pas, et vous savez les transformer.",
        "hard": "Les passions et le besoin de contrôle peuvent être destructeurs ; la force vient avec la conscience.",
    },
    ("Ascendant", "Mean_Lilith"): {
        "conj": "Vous dégagez du mystère et quelque chose de peu commun qui n’entre dans aucun cadre.",
        "soft": "Votre originalité et votre liberté intérieure attirent les gens.",
        "hard": "Vous cachez peut-être en public qui vous êtes vraiment, ou vous attirez des relations difficiles ; la sincérité les rend plus "
                "simples.",
    },
    ("Medium_Coeli", "Mean_Lilith"): {
        "conj": "Vous cherchez un métier où sortir des règles et suivre votre propre voie.",
        "soft": "Votre indépendance aide votre carrière ; les décisions peu classiques ne vous effraient pas.",
        "hard": "La carrière et les désirs cachés peuvent se heurter ; il importe de ne pas vous sacrifier aux attentes des autres.",
    },
    ("Sun", "Mean_North_Lunar_Node"): {
        "conj": "Votre chemin de croissance coïncide avec l’expression de qui vous êtes : plus vous êtes pleinement vous, mieux vous avancez.",
        "soft": "Vos points forts soutiennent votre développement ; vous avancez naturellement sur votre chemin.",
        "hard": "Les désirs personnels et la direction de croissance s’éloignent parfois ; il vaut la peine de chercher comment les unir.",
    },
    ("Moon", "Mean_North_Lunar_Node"): {
        "conj": "Votre développement est lié aux sentiments et au soin ; l’intuition vous montre le bon chemin.",
        "soft": "Vos sentiments soutiennent votre chemin ; vous sentez vers où aller.",
        "hard": "Les habitudes et les besoins affectifs tirent en arrière ; la croissance demande de sortir doucement de votre zone de confort.",
    },
    ("Mercury", "Mean_North_Lunar_Node"): {
        "conj": "Votre développement est lié à l’apprentissage, aux mots et à la communication.",
        "soft": "Le savoir et l’art de parler vous aident à suivre votre chemin.",
        "hard": "Les façons de penser habituelles peuvent freiner votre croissance ; un savoir nouveau ouvre la voie.",
    },
    ("Venus", "Mean_North_Lunar_Node"): {
        "conj": "L’amour, la beauté et les relations sont une part importante de votre chemin de croissance.",
        "soft": "Les relations et les valeurs soutiennent votre développement.",
        "hard": "Les préférences habituelles dans les relations peuvent tirer en arrière ; la croissance vient avec des valeurs nouvelles.",
    },
    ("Mars", "Mean_North_Lunar_Node"): {
        "conj": "Votre chemin demande du courage et des actes décidés.",
        "soft": "Votre énergie et votre courage travaillent facilement pour votre développement.",
        "hard": "Les anciennes façons de se battre gênent la croissance ; il vaut la peine de chercher de nouvelles façons d’agir.",
    },
    ("Jupiter", "Mean_North_Lunar_Node"): {
        "conj": "La croissance et les occasions nouvelles sont votre chemin ; la chance vient quand vous avancez.",
        "soft": "La chance et le soutien des gens vous aident sur votre chemin.",
        "hard": "L’excès d’optimisme ou la recherche de la voie facile peuvent vous détourner.",
    },
    ("Saturn", "Mean_North_Lunar_Node"): {
        "conj": "Votre développement demande de la maturité et des responsabilités ; les fruits viennent avec le temps.",
        "soft": "La discipline vous aide à avancer avec assurance sur votre chemin.",
        "hard": "Les limites et les peurs freinent votre développement ; la patience aide à les dépasser.",
    },
    ("Uranus", "Mean_North_Lunar_Node"): {
        "conj": "Votre chemin est lié à la nouveauté, à la liberté et aux changements inattendus.",
        "soft": "Les changements et les idées neuves vous aident à vous développer.",
        "hard": "Les changements soudains peuvent vous détourner ; il importe de ne pas perdre la direction.",
    },
    ("Neptune", "Mean_North_Lunar_Node"): {
        "conj": "Votre chemin est lié à la vie spirituelle, à la création ou à la compassion.",
        "soft": "L’intuition et l’inspiration vous montrent vers où continuer.",
        "hard": "Les illusions peuvent vous écarter du chemin ; la clarté aide à ne pas vous perdre.",
    },
    ("Pluto", "Mean_North_Lunar_Node"): {
        "conj": "Votre chemin passe par des changements très profonds.",
        "soft": "Les crises deviennent pour vous des points de croissance et de renouveau.",
        "hard": "Une lutte pour le contrôle peut détourner de votre développement ; savoir lâcher ouvre la voie.",
    },
    ("Ascendant", "Mean_North_Lunar_Node"): {
        "conj": "Votre développement est lié à votre façon de vous montrer au monde.",
        "soft": "Les gens et les amitiés nouvelles vous aident à avancer.",
        "hard": "Votre image et votre direction de croissance s’éloignent ; écoutez-vous, plutôt que les attentes des autres.",
    },
    ("Medium_Coeli", "Mean_North_Lunar_Node"): {
        "conj": "Votre chemin est lié à votre vocation et à votre place dans le monde.",
        "soft": "La carrière et la vocation soutiennent naturellement votre développement.",
        "hard": "La carrière et la famille tirent dans des sens différents ; votre chemin de croissance passe entre les deux.",
    },
    ("Mean_North_Lunar_Node", "Chiron"): {
        "conj": "Guérir vos propres blessures est une part importante de votre chemin de croissance.",
        "soft": "L’expérience de la douleur traversée vous aide à avancer.",
        "hard": "Les anciennes blessures peuvent freiner votre croissance ; en les travaillant, vous ouvrez la voie.",
    },
    ("Mean_North_Lunar_Node", "Mean_Lilith"): {
        "conj": "Accepter vos désirs cachés fait partie de votre développement.",
        "soft": "Votre originalité vous aide à suivre votre propre chemin.",
        "hard": "Les désirs cachés peuvent vous détourner de votre chemin ; la conscience aide à choisir.",
    },
    ("Chiron", "Mean_Lilith"): {
        "conj": "Votre vulnérabilité et vos désirs cachés sont très liés ; plus vous avez de douceur pour les deux, moins ils font mal.",
        "soft": "Vous savez parler avec compréhension de ce qui fait mal et de ce qui est interdit.",
        "hard": "Les désirs cachés et les anciennes blessures se nourrissent l’un l’autre ; l’honnêteté envers vous-même rompt le cercle.",
    },
}

# Comment travaille l’aspect, et dans quels domaines de la vie (les maisons des deux points)
HOW = {
    "conjunction": "Une conjonction les fond en un : ils agissent ensemble et se renforcent, si bien qu’il est difficile de les distinguer, même "
                   "pour vous.",
    "trine": "Un trigone est un appui naturel : ces besoins s’aident sans effort. C’est justement pour cela qu’une telle ressource passe "
             "facilement inaperçue et ne s’utilise pas tout à fait.",
    "sextile": "Un sextile est une occasion : ces besoins s’entendent bien, mais ils ne s’activent que si vous les reliez consciemment.",
    "square": "Un carré est une friction intérieure : ces besoins se gênent, et c’est cet inconfort même qui pousse à agir et à changer.",
    "opposition": "Une opposition est une balançoire : ces besoins tirent en sens opposés, et vous remarquez souvent l’un d’eux chez les autres : "
                  "dans le couple, au travail, en famille.",
}
PLACES = {
    "square": [
        "Un carré est une friction qui pousse à agir. Vous la sentez {s1} ({p1}), et elle résonne {s2} ({p2}) : une décision dans un domaine "
        "touche l’autre.",
        "Dans un carré, les besoins se gênent, et dans la vie cela se voit concrètement : {s1} ({p1}), vous voulez une chose, et {s2} ({p2}), une "
        "autre. Il faut inventer ici un accord, et c’est justement ainsi que vous grandissez.",
        "La tension de ce carré a une direction : ce qui se passe {s2} ({p2}) touche sans cesse ce que vous vivez {s1} ({p1}). Ces heurts ne sont "
        "pas un défaut : c’est là que vous apprenez le plus vite.",
    ],
    "opposition": [
        "Une opposition fonctionne comme une balançoire entre deux domaines : {s1} ({p1}) et {s2} ({p2}). Quand vous vous jetez dans l’un, l’autre "
        "rappelle qu’il existe.",
        "Dans une opposition, on voit souvent un des côtés chez les autres : {s2} ({p2}), quelqu’un semble incarner ce qui est en réalité aussi à "
        "vous, tandis que {s1} ({p1}), vous tenez votre propre côté. L’équilibre vient quand vous reconnaissez les deux comme les vôtres.",
        "Ici, deux domaines de la vie tirent en sens différents : {s1} ({p1}) et {s2} ({p2}). Vous n’avez pas à en choisir un : le chemin mûr est "
        "d’alterner consciemment et de jeter un pont.",
    ],
    "trine": [
        "Un trigone est un appui naturel : ce qui réussit {s1} ({p1}) aide facilement aussi {s2} ({p2}). Une telle ressource semble vite aller de "
        "soi.",
        "Entre ces domaines, tout coule facilement : {s1} ({p1}) et {s2} ({p2}), vous avez souvent de la chance sans grand effort. Un trigone donne "
        "un talent, pas une garantie : il s’ouvre quand on s’en sert.",
        "Un trigone relie ce que vous vivez {s1} ({p1}) et {s2} ({p2}) : ces domaines se soutiennent comme deux mains habituées à travailler "
        "ensemble.",
    ],
    "sextile": [
        "Un sextile est une porte ouverte que c’est à vous de franchir : les occasions naissent là où ce que vous vivez {s1} ({p1}) "
        "rejoint ce que vous faites {s2} ({p2}).",
        "Un sextile donne une chance, pas un cadeau : quand vous reliez consciemment ce que vous vivez {s1} ({p1}) et {s2} ({p2}), les choses "
        "deviennent nettement plus faciles.",
        "Un sextile est une aide silencieuse : il n’attire pas l’attention, mais {s1} ({p1}) et {s2} ({p2}), il souffle des solutions si vous vous "
        "rappelez qu’il est là.",
    ],
    "conjunction": [
        "Une conjonction fond ces forces en une seule, bien qu’elles soient à la limite de deux maisons : elles agissent donc à la fois {s1} ({p1}) "
        "et {s2} ({p2}).",
    ],
}
SAME_HOUSE = "Les deux points sont en maison {nth} : tout cela se joue donc avant tout {s}."
CONJ_SAME_HOUSE = [
    "Une conjonction fond ces deux forces en une seule, et cela se remarque le plus nettement {s} (maison {nth}).",
    "Ces points agissent comme un tout, et on le voit surtout {s} (maison {nth}) : là, on ne peut plus les distinguer, pas même vous.",
    "Ainsi fondues, ces forces agissent avant tout {s} (maison {nth}).",
]
POINT_LABEL = "{n}, maison {nth}"
ANGLE_LABEL = "{n}, début de la maison {nth}"
GENERATION_NOTE = ("Toutes les personnes nées les mêmes années que vous ont cet aspect des planètes lentes ; ce sont les maisons où il tombe qui le "
                   "rendent personnel.")
ORB_EXACT = [
    "L’orbe n’est que de {orb}° : c’est l’un des motifs centraux de votre thème, et vous le sentez tout le temps, pas de loin en loin.",
    "L’aspect est presque exact (orbe {orb}°) : son effet se remarque donc en permanence dans votre vie.",
    "Avec un orbe de {orb}°, cet aspect travaille sans pause, comme une mélodie de fond.",
]
ORB_WIDE = "L’orbe de {orb}° est assez large : l’aspect s’active plutôt dans des situations précises."

# Un pas concret : pour un aspect tendu, celui du point le plus lourd ; pour un aspect harmonieux, celui du plus personnel
STEP_HARD = {
    "Sun": "choisissez en faveur de votre propre chemin, au moins dans les petites choses, et n’attendez pas que tout le monde soit d’accord",
    "Moon": "avant de réagir, accordez-vous une minute et demandez-vous ce que vous ressentez maintenant et de quoi vous avez besoin",
    "Mercury": "dites à voix haute ou écrivez les pensées qui se heurtent, et vous verrez où est le vrai conflit et où il n’y a que des mots",
    "Venus": "dites franchement ce que vous voulez, sans attendre qu’on le devine, et n’achetez pas la paix à vos dépens",
    "Mars": "changez l’irritation en action (du mouvement, du sport, une tâche concrète) et non en dispute",
    "Jupiter": "avant une promesse ou un nouvel achat, demandez-vous si vous aurez le temps et les forces pour cela",
    "Saturn": "découpez ce qui vous fait peur en petits pas, et félicitez-vous de chacun",
    "Uranus": "réservez d’avance un espace de liberté, pour ne pas avoir à l’arracher par une rupture soudaine",
    "Neptune": "vérifiez les faits et mettez les accords par écrit, surtout là où vous avez très envie de croire",
    "Pluto": "remarquez où vous essayez de tout contrôler, et lâchez au moins une chose",
    "Ascendant": "laissez-vous voir au naturel, sans vous ajuster aux attentes",
    "Medium_Coeli": "séparez votre valeur des notes et des postes, et fixez-vous des buts qui soient vraiment les vôtres",
    "Mean_North_Lunar_Node": "faites un pas dans une direction inhabituelle pour vous, même si une vieille habitude tire en arrière",
    "Chiron": "parlez de ce qui fait mal avec des personnes de confiance, au lieu de le supporter en silence",
    "Mean_Lilith": "remarquez les désirs qui vous font honte, et demandez-vous quel besoin réel ils portent",
}
STEP_SOFT = {
    "Sun": "entreprenez des choses où être vous, car ici le soutien vient facilement",
    "Moon": "fiez-vous à vos sentiments pour choisir les gens et les lieux, car ici ils vous trompent rarement",
    "Mercury": "servez-vous des mots (écrivez, expliquez, négociez), car ici on vous écoute bien",
    "Venus": "appuyez-vous sur votre charme et votre goût, car une chose bien présentée avance plus facilement",
    "Mars": "prenez l’initiative en premier, car ici l’énergie va au travail sans friction inutile",
    "Jupiter": "fixez-vous des buts plus audacieux que d’habitude, car ici la confiance et le soutien viennent plus facilement",
    "Saturn": "planifiez à long terme, car ici la patience donne un résultat fiable et visible",
    "Uranus": "essayez des solutions peu classiques, car ici les gestes inattendus réussissent souvent",
    "Neptune": "laissez de la place à la création et à l’intuition, car ici l’inspiration vient toute seule",
    "Pluto": "entreprenez des changements profonds, car ici vous avez la force de les mener à terme",
    "Ascendant": "montrez cette qualité dès le début, aux premières rencontres, car elle sert l’impression que vous laissez",
    "Medium_Coeli": "portez cette aisance dans votre travail, car les autres la remarquent et elle renforce votre réputation",
    "Mean_North_Lunar_Node": "avancez dans une direction inhabituelle pour vous, car ici ce chemin est plus facile qu’il n’y paraît",
    "Chiron": "partagez votre propre expérience des difficultés surmontées, car ici c’est justement elle qui aide le mieux les autres",
    "Mean_Lilith": "permettez-vous de désobéir là où c’est sans danger, car ici votre force réelle s’accepte plus facilement",
}
STEP_SPARE_HARD = [
    "quand cette tension s’active, nommez pour vous les deux besoins et cherchez un pas qui tienne compte de chacun, même un peu",
    "remarquez dans quelles situations ce conflit se répète, et décidez à l’avance comment vous agirez la prochaine fois",
    "parlez-en à quelqu’un de confiance : de l’extérieur, on voit souvent une solution qui échappe du dedans",
]
STEP_SPARE_SOFT = [
    "rappelez-vous quand cette aisance vous a déjà tiré d’affaire, et appuyez-vous consciemment sur elle dans la nouveauté",
    "reliez ces deux domaines exprès, et pas seulement quand cela arrive tout seul",
    "partagez ce savoir-faire avec d’autres, car vous en voyez mieux la valeur",
]
STEP_LEAD_HARD = ["Ce qui aide : ", "En pratique : ", "Essayez ceci : "]
STEP_LEAD_SOFT = ["Comment en profiter : ", "Pour que cette ressource travaille : ", "En pratique : "]

# « Pourquoi ? »
RULE = ("les {n} aspects majeurs à l’orbe le plus petit (orbes de la bibliothèque), sans le Descendant, l’IC ni la paire Ascendant — MC")
