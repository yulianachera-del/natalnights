"""« Quintiles et semi-sextiles » en français (étape 4 de la version française, partie 8, 02.01.2027).

Clés et variantes — comme dans texts_minor (original ukrainien, approuvé le 02.12.2026) et texts_minor_es ; la logique est dans
fr_minor.py. « vous », sans accord de genre sur la personne qui lit (« en solitaire », jamais « seul(e) »). La conclusion d’une
paire commence par « C’est pourquoi » (comme «Тому» en ukrainien).
"""

TITLE = "Quintiles et semi-sextiles"
INTRO = ("Les quintiles et les semi-sextiles complètent les aspects majeurs : il vaut donc mieux les lire après eux. Les astrologues ne "
         "s’accordent pas sur leur force, et seuls les presque exacts figurent ici. Un quintile peut signaler un don pour combiner deux "
         "qualités à votre manière. Un semi-sextile signale deux besoins différents, plus faciles à concilier par petits pas.")
EMPTY = ("Votre thème n’a ni quintile ni semi-sextile avec un orbe allant jusqu’à {orb}° entre les dix planètes, l’Ascendant et le MC. Cela "
         "ne veut pas dire qu’il vous manque des capacités : d’autres parties de la lecture en parlent.")
ORB_TINY = "moins de 0,1"
NAME = {"quintile": "quintile", "semi-sextile": "semi-sextile"}

# La première phrase d’un point (les variantes alternent dans la sous-section)
FACT = {
    "quintile": ["Dans votre thème, {a} forme un quintile avec {b}.",
                 "{A} et {b} forment un quintile dans votre thème.",
                 "Entre {a} et {b}, il y a un quintile, un angle de 72°."],
    "semi-sextile": ["{A} et {b} forment un semi-sextile dans votre thème.",
                     "Dans votre thème, {a} forme un semi-sextile avec {b}.",
                     "Entre {a} et {b}, il y a un semi-sextile, un angle de 30°."],
}
AGAIN = "{A} forme aussi un {aspect} avec {b}."

# Ce que montre un point (après « {Point} montre … »)
ROLE = {
    "Sun": "où vous mettez votre énergie", "Moon": "ce qui vous apaise", "Mercury": "comment vous pensez et parlez",
    "Venus": "ce que vous savourez", "Mars": "comment vous agissez", "Jupiter": "en quoi vous croyez",
    "Saturn": "où il vous faut des limites et de l’ordre", "Uranus": "où vous cherchez des solutions nouvelles",
    "Neptune": "où vous vous appuyez sur l’imagination", "Pluto": "où vous cherchez la profondeur",
    "Ascendant": "comment vous abordez la nouveauté", "Medium_Coeli": "ce que vous visez dans votre travail",
}
ROLES = "{A} montre {ra}, tandis que {B} montre {rb}."
ROLE_ONE = "{A} montre {ra}."
ROLE_ONE_HOW = {"quintile": "{A} montre {ra}, et le quintile vous aide à vous en servir à votre manière.",
                "semi-sextile": "{A} montre {ra}, et ce besoin ne s’accorde pas toujours facilement avec le précédent."}

HOW = {
    "quintile": ["Un quintile vous aide à combiner ces qualités à votre manière.",
                 "On associe le quintile à un don pour les combiner d’une façon peu commune.",
                 "Un tel angle peut vous aider à trouver votre propre mélange des deux."],
    "semi-sextile": ["Un semi-sextile unit deux besoins différents qui ne s’ajustent pas tout seuls.",
                     "Un tel angle ne provoque pas de conflit ouvert, sans apporter pour autant de facilité.",
                     "Un semi-sextile montre deux besoins qu’il est bon de mettre d’accord de temps en temps."],
}
NEIGHBOUR_SIGNS = ["Leurs signes sont voisins, et pourtant très différents : {n1} et {n2}.",
                   "Leurs signes, {n1} et {n2}, se touchent, mais leur caractère n’a rien de semblable."]

# La conclusion principale d’une paire : CORE[(point, point)] = (quintile, semi-sextile) ; None — l’aspect est impossible
CORE = {
    ("Sun", "Moon"): (
        "C’est pourquoi vous pouvez trouver votre propre façon d’unir ce que vous visez et ce qui vous apaise.",
        "C’est pourquoi ce que vous voulez et ce qu’il vous faut pour être en paix ne coïncident pas toujours, et il est bon de chercher de "
        "temps en temps un équilibre."),
    ("Sun", "Venus"): (
        None,
        "C’est pourquoi ce qui compte pour vous et une compagnie agréable ne sont pas toujours faciles à combiner."),
    ("Sun", "Mars"): (
        "C’est pourquoi vous pouvez agir dans votre propre style et trouver un chemin inattendu vers votre but.",
        "C’est pourquoi l’envie d’agir tout de suite et votre but plus large tirent parfois dans des sens différents."),
    ("Sun", "Jupiter"): (
        "C’est pourquoi vous pouvez relier habilement vos buts à un sens plus large et inspirer les autres.",
        "C’est pourquoi l’envie d’élargir vos horizons vous détourne parfois de ce qui compte maintenant."),
    ("Sun", "Saturn"): (
        "C’est pourquoi vous pouvez trouver votre propre façon de mettre de l’ordre et de réaliser un plan pas à pas.",
        "C’est pourquoi l’envie de montrer ce que vous savez faire et la prudence ne sont pas toujours d’accord, et les décisions peuvent "
        "prendre du temps."),
    ("Sun", "Uranus"): (
        "C’est pourquoi vous pouvez trouver des chemins peu communs vers votre but et vous montrer sous un jour nouveau.",
        "C’est pourquoi le besoin de changement vous écarte parfois du but que vous aviez choisi."),
    ("Sun", "Neptune"): (
        "C’est pourquoi vous pouvez faire d’une rêverie un projet que les autres comprennent, et le réaliser à votre manière.",
        "C’est pourquoi les rêves et les buts concrets ne coïncident pas toujours, et il est parfois difficile de savoir ce que vous voulez."),
    ("Sun", "Pluto"): (
        "C’est pourquoi vous pouvez voir le fond d’une situation et trouver une façon puissante, quoique peu commune, de la changer.",
        "C’est pourquoi l’envie de tout contrôler peut vous empêcher, sans que vous le remarquiez, d’être simplement vous."),
    ("Sun", "Ascendant"): (
        "C’est pourquoi vous pouvez vous présenter d’une façon qui rend votre intention claire dès le début.",
        "C’est pourquoi la première impression que vous laissez ne montre pas toujours ce que vous cherchez vraiment."),
    ("Sun", "Medium_Coeli"): (
        "C’est pourquoi vous pouvez unir vos buts personnels et votre travail d’une façon bien à vous.",
        "C’est pourquoi vos buts personnels et les exigences du travail ne coïncident pas toujours, et il faut les concilier."),
    ("Moon", "Mercury"): (
        "C’est pourquoi vous pouvez trouver les mots justes pour les sentiments et les expliquer de façon qu’on vous comprenne.",
        "C’est pourquoi les sentiments et les mots ne vont pas toujours au même rythme, et parler de ce que vous avez vécu n’est pas toujours "
        "facile."),
    ("Moon", "Venus"): (
        "C’est pourquoi vous pouvez créer autour de vous une ambiance accueillante dont les autres profitent aussi.",
        "C’est pourquoi ce qui vous plaît ne vous apaise pas toujours, et l’agréable peut parfois fatiguer."),
    ("Moon", "Mars"): (
        "C’est pourquoi vous pouvez sentir vite ce qu’il faut et agir avec précision au bon moment.",
        "C’est pourquoi l’irritation peut surgir avant que vous compreniez ce qui vous a contrarié au juste."),
    ("Moon", "Jupiter"): (
        "C’est pourquoi vous pouvez soutenir les autres d’une façon qui les calme et les aide à croire en eux.",
        "C’est pourquoi votre générosité envers les autres pèse parfois plus que le soin de votre propre paix."),
    ("Moon", "Saturn"): (
        "C’est pourquoi vous pouvez mettre calmement de l’ordre dans vos sentiments et trouver un appui dans un moment difficile.",
        "C’est pourquoi le besoin de chaleur et l’habitude de vous retenir se gênent parfois."),
    ("Moon", "Uranus"): (
        "C’est pourquoi vous pouvez vous adapter vite aux changements et trouver une source de calme inattendue.",
        "C’est pourquoi le besoin de paix et l’envie de changement ne s’entendent pas toujours, et votre humeur peut tourner d’un coup."),
    ("Moon", "Neptune"): (
        "C’est pourquoi vous pouvez sentir finement l’humeur des gens et l’exprimer par la création ou par le soin.",
        "C’est pourquoi l’humeur des autres vous gagne facilement, et il est parfois difficile de la distinguer de la vôtre."),
    ("Moon", "Pluto"): (
        "C’est pourquoi vous pouvez comprendre à fond les sentiments, les vôtres et ceux des autres, et aider à traverser des moments "
        "difficiles.",
        "C’est pourquoi les sentiments forts s’accumulent parfois sans que vous le remarquiez, puis sortent d’un seul coup."),
    ("Moon", "Ascendant"): (
        "C’est pourquoi les gens peuvent remarquer aussitôt votre sincérité, et vous, leur humeur.",
        "C’est pourquoi votre comportement en public ne montre pas toujours ce que vous ressentez au-dedans."),
    ("Moon", "Medium_Coeli"): (
        "C’est pourquoi vous pouvez apporter à votre travail le soin et l’attention aux gens, et cela se remarque.",
        "C’est pourquoi les exigences du travail se heurtent parfois à votre besoin de repos et de calme."),
    ("Mercury", "Venus"): (
        "C’est pourquoi vous pouvez parler de façon agréable et convaincante, et donner à une idée une forme élégante.",
        "C’est pourquoi l’envie de dire la vérité et celle de préserver la bonne entente ne coïncident pas toujours."),
    ("Mercury", "Mars"): (
        "C’est pourquoi vous pouvez trouver vite une réponse spirituelle et défendre votre avis sans dureté inutile.",
        "C’est pourquoi les mots peuvent sortir plus vite que vous n’avez le temps de les penser."),
    ("Mercury", "Jupiter"): (
        "C’est pourquoi vous pouvez expliquer simplement ce qui est compliqué et voir l’ensemble derrière les détails.",
        "C’est pourquoi les grandes idées avalent parfois les détails, et les détails, l’essentiel."),
    ("Mercury", "Saturn"): (
        "C’est pourquoi vous pouvez penser avec clarté et cohérence et trouver une solution qui marche vraiment.",
        "C’est pourquoi la peur de vous tromper freine parfois vos idées, et vous remettez une conversation ou une décision."),
    ("Mercury", "Uranus"): (
        "C’est pourquoi des idées inattendues peuvent vous venir et vous aider à voir les choses autrement.",
        "C’est pourquoi vos idées sautent parfois de l’une à l’autre, et il est difficile de finir ce qui est commencé."),
    ("Mercury", "Neptune"): (
        "C’est pourquoi vous pouvez parler en images et trouver des mots pour ce que d’autres ne font que sentir.",
        "C’est pourquoi les faits et les impressions se mêlent parfois, et des détails importants échappent facilement."),
    ("Mercury", "Pluto"): (
        "C’est pourquoi vous pouvez voir ce qu’il y a derrière les mots et poser des questions qui vont au fond.",
        "C’est pourquoi l’envie d’aller au fond des choses vous empêche parfois d’écouter simplement quelqu’un jusqu’au bout."),
    ("Mercury", "Ascendant"): (
        "C’est pourquoi vous pouvez éveiller facilement l’intérêt des gens et trouver vite un sujet de conversation.",
        "C’est pourquoi vous dites parfois ce que vous ne vouliez pas dire, dans la hâte de faire impression."),
    ("Mercury", "Medium_Coeli"): (
        "C’est pourquoi vous pouvez expliquer votre travail de façon convaincante, et cela vous aide à avancer.",
        "C’est pourquoi il vous est parfois difficile de décrire vos réussites de façon qu’on les remarque."),
    ("Venus", "Mars"): (
        "C’est pourquoi vous pouvez unir douceur et détermination, et vous défendre d’une façon qui attire.",
        "C’est pourquoi l’envie de garder la paix et celle d’agir à votre manière ne coïncident pas toujours."),
    ("Venus", "Jupiter"): (
        "C’est pourquoi vous pouvez voir de la beauté là où d’autres n’en voient pas, et la partager.",
        "C’est pourquoi la générosité et le goût de l’agréable mènent parfois à des dépenses ou à des promesses de trop."),
    ("Venus", "Saturn"): (
        "C’est pourquoi vous pouvez unir bon goût et sens pratique et créer des choses qui durent.",
        "C’est pourquoi le besoin de chaleur et la prudence dans les relations ne vont pas toujours ensemble."),
    ("Venus", "Uranus"): (
        "C’est pourquoi votre goût peut être très personnel, et vos combinaisons peu communes, reconnaissables.",
        "C’est pourquoi le besoin de proximité et le besoin de liberté tirent parfois dans des sens différents."),
    ("Venus", "Neptune"): (
        "C’est pourquoi vous pouvez sentir finement la beauté et créer une ambiance qui touche les autres.",
        "C’est pourquoi vous pouvez voir les gens meilleurs qu’ils ne sont, puis connaître la déception."),
    ("Venus", "Pluto"): (
        "C’est pourquoi vous pouvez sentir les gens en profondeur et trouver de la force dans ce qui effraie les autres.",
        "C’est pourquoi les sentiments forts se mêlent parfois à l’envie de contrôler, et la proximité devient tendue."),
    ("Venus", "Ascendant"): (
        "C’est pourquoi vous pouvez laisser facilement une première impression agréable, dans un style bien à vous.",
        "C’est pourquoi l’envie de plaire pèse parfois plus que l’envie d’être vous."),
    ("Venus", "Medium_Coeli"): (
        "C’est pourquoi vous pouvez rendre un travail utile agréable aussi pour les autres.",
        "C’est pourquoi vos goûts personnels et les exigences du travail ne sont pas toujours faciles à combiner."),
    ("Mars", "Jupiter"): (
        "C’est pourquoi vous pouvez entreprendre des projets audacieux et trouver une façon inattendue de les mener à terme.",
        "C’est pourquoi l’enthousiasme vous pousse parfois à prendre plus que le temps ne le permet."),
    ("Mars", "Saturn"): (
        "C’est pourquoi vous pouvez travailler avec endurance et trouver l’ordre d’action le plus efficace.",
        "C’est pourquoi l’envie d’agir et la prudence se freinent parfois l’une l’autre."),
    ("Mars", "Uranus"): (
        "C’est pourquoi vous pouvez agir vite et avec ingéniosité quand les circonstances changent d’un coup.",
        "C’est pourquoi l’envie d’agir tout de suite mène parfois à des pas précipités."),
    ("Mars", "Neptune"): (
        "C’est pourquoi vous pouvez agir par inspiration, et le faire avec habileté.",
        "C’est pourquoi votre énergie se disperse parfois, et il est difficile de savoir vers quoi la diriger."),
    ("Mars", "Pluto"): (
        "C’est pourquoi vous pouvez concentrer votre force sur l’essentiel et agir avec décision quand d’autres hésitent.",
        "C’est pourquoi l’envie d’agir et celle de tout contrôler créent parfois une tension inutile."),
    ("Mars", "Ascendant"): (
        "C’est pourquoi vous pouvez aborder la nouveauté avec audace et ingéniosité, et cela se remarque.",
        "C’est pourquoi vous agissez parfois plus brusquement que voulu, et la première impression en souffre."),
    ("Mars", "Medium_Coeli"): (
        "C’est pourquoi vous pouvez prendre l’initiative au travail et faire les choses à votre manière.",
        "C’est pourquoi l’envie de faire à votre manière et les exigences du travail se heurtent parfois."),
    ("Jupiter", "Saturn"): (
        "C’est pourquoi vous pouvez unir des projets audacieux et une approche sensée, et les réaliser.",
        "C’est pourquoi l’envie de grandir et le besoin de stabilité se freinent parfois l’une l’autre."),
    ("Jupiter", "Uranus"): (
        "C’est pourquoi des occasions inattendues peuvent se présenter, et vous les repérez vite.",
        "C’est pourquoi l’envie d’occasions nouvelles rend parfois difficile de garder le chemin choisi."),
    ("Jupiter", "Neptune"): (
        "C’est pourquoi vous pouvez inspirer les autres par des idées et des rêves qui ont du sens.",
        "C’est pourquoi la foi dans le meilleur empêche parfois de voir une situation telle qu’elle est."),
    ("Jupiter", "Pluto"): (
        "C’est pourquoi vous pouvez voir de grandes occasions de changement et trouver comment les saisir.",
        "C’est pourquoi l’envie de grandir devient parfois l’envie de tout faire d’un seul coup."),
    ("Jupiter", "Ascendant"): (
        "C’est pourquoi vous pouvez vous montrer comme une personne ouverte, avec qui l’on est bien.",
        "C’est pourquoi vous promettez parfois plus que vous ne comptez faire, pour laisser une bonne impression."),
    ("Jupiter", "Medium_Coeli"): (
        "C’est pourquoi vous pouvez voir comment élargir votre travail et trouver des façons peu communes de le faire.",
        "C’est pourquoi l’envie de vous développer ne coïncide pas toujours avec ce que le travail demande maintenant."),
    ("Saturn", "Uranus"): (
        "C’est pourquoi vous pouvez renouveler ce qui est connu sans casser ce qui marche déjà.",
        "C’est pourquoi vous pouvez vouloir du nouveau sans vouloir perdre ce sur quoi vous vous appuyez."),
    ("Saturn", "Neptune"): (
        "C’est pourquoi vous pouvez donner aux rêves une forme claire et les réaliser peu à peu.",
        "C’est pourquoi un plan et un rêve ne s’unissent pas toujours tout de suite, même sans conflit ouvert entre eux."),
    ("Saturn", "Pluto"): (
        "C’est pourquoi vous pouvez résister à la pression et trouver comment changer ce que d’autres croient immuable.",
        "C’est pourquoi l’envie de changement et la peur de perdre la stabilité vous retiennent parfois sur place."),
    ("Saturn", "Ascendant"): (
        "C’est pourquoi vous pouvez montrer du calme et la capacité de trouver une issue.",
        "C’est pourquoi votre réserve en public empêche parfois les autres de voir votre chaleur."),
    ("Saturn", "Medium_Coeli"): (
        "C’est pourquoi vous pouvez avancer avec constance au travail et trouver votre propre façon d’atteindre vos buts.",
        "C’est pourquoi votre exigence envers vous-même au travail freine parfois plus qu’elle n’aide."),
    ("Uranus", "Ascendant"): (
        "C’est pourquoi, dans une situation inconnue, vous pouvez trouver une approche à laquelle d’autres n’avaient pas pensé.",
        "C’est pourquoi vous pouvez agir de façon inattendue, même pour vous, quand vous voulez montrer votre indépendance."),
    ("Uranus", "Medium_Coeli"): (
        "C’est pourquoi vous pouvez trouver au travail des solutions peu classiques, et ce sont elles qui vous distinguent.",
        "C’est pourquoi l’envie de liberté se heurte parfois aux exigences et aux règles du travail."),
    ("Neptune", "Ascendant"): (
        "C’est pourquoi vous pouvez toucher les gens par la douceur et l’imagination, et créer autour de vous une ambiance particulière.",
        "C’est pourquoi les gens voient parfois en vous autre chose que ce que vous êtes, et il est difficile de vous expliquer."),
    ("Neptune", "Medium_Coeli"): (
        "C’est pourquoi vous pouvez apporter à votre travail de l’imagination et de la compassion, et cela le rend particulier.",
        "C’est pourquoi les rêves de vocation ne coïncident pas toujours avec ce qui est possible maintenant au travail."),
    ("Pluto", "Ascendant"): (
        "C’est pourquoi vous pouvez laisser une impression forte et remarquer ce que les gens cachent.",
        "C’est pourquoi vous montrez parfois de la méfiance, et les gens ont du mal à s’approcher."),
    ("Pluto", "Medium_Coeli"): (
        "C’est pourquoi vous pouvez changer votre travail, ou votre façon de le faire, en profondeur et à votre manière.",
        "C’est pourquoi l’envie d’avoir de l’influence au travail mène parfois à une lutte qui vous use."),
}

# Conseil pour une paire : STEP[(point, point)] = (quintile, semi-sextile)
STEP = {
    ("Sun", "Moon"): (
        "choisissez une activité qui vous rapproche de votre but et vous apaise à la fois, et pratiquez-la régulièrement.",
        "avant une décision importante, notez ce que vous voulez et ce qu’il vous faut pour être au calme. Cherchez une option qui réunisse les "
        "deux."),
    ("Sun", "Venus"): (
        None,
        "quand on vous invite quelque part, vérifiez avant de répondre qu’il vous restera ce jour-là une heure pour vous reposer."),
    ("Sun", "Mars"): (
        "quand vous entreprenez quelque chose de difficile, pensez à au moins une façon de le faire autrement que d’habitude.",
        "avant de vous lancer, écrivez en une phrase comment cela vous rapproche de votre but."),
    ("Sun", "Jupiter"): (
        "racontez votre but à quelqu’un de façon qu’on voie à qui d’autre il pourrait servir.",
        "quand vous voulez entreprendre quelque chose de grand, vérifiez d’abord qu’il vous reste du temps pour ce qui est déjà commencé."),
    ("Sun", "Saturn"): (
        "découpez un grand plan en quelques étapes, et inscrivez dans votre agenda une date pour la première.",
        "quand les doutes freinent une décision, nommez une condition qui vous permettrait de commencer, et voyez si elle est déjà remplie."),
    ("Sun", "Uranus"): (
        "cette semaine, essayez une façon nouvelle de faire une tâche connue, et observez ce qui a changé.",
        "avant de changer quelque chose d’un coup, demandez-vous si cela vous rapproche du but déjà choisi."),
    ("Sun", "Neptune"): (
        "notez un rêve et, à côté, le premier petit pas que vous pouvez faire cette semaine.",
        "quand vous ne savez pas bien ce que vous voulez, décrivez à quoi ressemblerait le résultat dans un an, et relisez-le le lendemain."),
    ("Sun", "Pluto"): (
        "quand quelque chose ne marche pas, notez trois causes possibles, et commencez par celle que vous évitez d’habitude.",
        "repérez une chose que vous gardez sous contrôle total, et laissez quelqu’un la faire à sa manière."),
    ("Sun", "Ascendant"): (
        "avant une rencontre, préparez une phrase sur ce qui vous enthousiasme en ce moment.",
        "quand quelqu’un tire sur vous des conclusions hâtives, dites brièvement ce qui compte vraiment pour vous."),
    ("Sun", "Medium_Coeli"): (
        "ajoutez à votre travail actuel un détail qui montre votre propre approche.",
        "notez quelle part de votre travail compte vraiment pour vous et laquelle n’est qu’une obligation, et voyez comment augmenter la "
        "première."),
    ("Moon", "Mercury"): (
        "le soir, écrivez quelques phrases sur ce que vous avez ressenti dans la journée, avec vos propres mots.",
        "quand il vous est difficile d’expliquer votre état, commencez par un simple « En ce moment, je me sens… » et ajoutez un mot."),
    ("Moon", "Venus"): (
        "changez une petite chose chez vous pour que le lieu soit plus agréable, pour vous et pour vos visites.",
        "après une rencontre agréable mais fatigante, prévoyez une heure de tranquillité pour vous."),
    ("Moon", "Mars"): (
        "quand vous sentez que quelque chose doit changer, faites un premier petit pas le jour même.",
        "quand l’irritation monte, respirez d’abord profondément plusieurs fois ou sortez marcher, et répondez ensuite."),
    ("Moon", "Jupiter"): (
        "dites à quelqu’un qui a des soucis aujourd’hui ce que vous appréciez au juste chez cette personne.",
        "avant d’accepter d’aider, vérifiez qu’il vous reste assez d’énergie pour vous."),
    ("Moon", "Saturn"): (
        "faites une courte liste de ce qui vous aide à vous calmer, et gardez-la sous la main.",
        "une fois par semaine, parlez à un proche d’un de vos sentiments, même si vous préféreriez le taire."),
    ("Moon", "Uranus"): (
        "quand les plans changent, trouvez une petite chose nouvelle qui vous fasse du bien.",
        "quand votre humeur tourne d’un coup, notez ce qui s’est passé juste avant, pour découvrir plus tard une régularité."),
    ("Moon", "Neptune"): (
        "essayez d’exprimer votre humeur par un dessin, de la musique ou quelques mots dans une note.",
        "après une conversation qui vous a pris des forces, demandez-vous lesquels de ces sentiments sont les vôtres et lesquels ne le sont "
        "pas."),
    ("Moon", "Pluto"): (
        "quand quelqu’un vous confie une chose difficile, contentez-vous d’écouter et de nommer le sentiment que vous avez entendu.",
        "tous les quelques jours, notez ce qui vous a touché le cœur, pour que les sentiments ne s’accumulent pas."),
    ("Moon", "Ascendant"): (
        "dans un lieu nouveau, commencez la conversation en demandant à l’autre comment il va.",
        "si vous devez cacher votre fatigue devant les autres, accordez-vous ensuite une courte pause en solitaire."),
    ("Moon", "Medium_Coeli"): (
        "pensez à une façon de prendre soin des gens dans votre travail, et faites un pas dans ce sens.",
        "réservez dans votre agenda un temps sans travail, et protégez-le comme un rendez-vous important."),
    ("Mercury", "Venus"): (
        "réécrivez un message important pour qu’il soit non seulement précis, mais aussi agréable à lire.",
        "avant une conversation difficile, notez votre idée principale et une phrase chaleureuse pour commencer."),
    ("Mercury", "Mars"): (
        "dans une discussion, donnez un exemple inattendu au lieu de répéter votre argument.",
        "avant de répondre à un message désagréable, attendez au moins dix minutes."),
    ("Mercury", "Jupiter"): (
        "expliquez à quelqu’un un sujet compliqué par une phrase et un exemple.",
        "après une lecture ou une conversation, notez l’idée principale et un détail qui mérite d’être retenu."),
    ("Mercury", "Saturn"): (
        "faites un plan en trois points pour quelque chose de compliqué, et commencez par le premier.",
        "écrivez un brouillon de ce que vous craignez de dire, et laissez-le imparfait."),
    ("Mercury", "Uranus"): (
        "gardez un carnet ou le téléphone à portée de main pour noter aussitôt les idées inattendues.",
        "quand une idée nouvelle arrive, notez-la, mais finissez d’abord ce qui est commencé."),
    ("Mercury", "Neptune"): (
        "essayez de décrire une humeur ou un lieu familier par une comparaison.",
        "après une conversation importante, notez ce qui a été convenu au juste, et envoyez un court résumé."),
    ("Mercury", "Pluto"): (
        "dans votre prochaine conversation, posez une question qui aide à arriver à la vraie raison.",
        "dans une conversation, redites d’abord avec vos mots ce que vous avez entendu, et questionnez ensuite."),
    ("Mercury", "Ascendant"): (
        "avant une rencontre, préparez une question intéressante pour commencer.",
        "dans un groupe nouveau, écoutez d’abord quelques minutes, et parlez de vous ensuite."),
    ("Mercury", "Medium_Coeli"): (
        "préparez un récit d’une minute sur ce que vous faites et sur son utilité.",
        "notez trois choses réussies au travail le mois dernier, et partagez-en au moins une."),
    ("Venus", "Mars"): (
        "quand vous demandez quelque chose, dites franchement ce que vous voulez, et ajoutez ce que cela apportera à chacun.",
        "quand vous voulez céder pour garder la paix, dites d’abord une phrase sur ce que vous voulez, vous."),
    ("Venus", "Jupiter"): (
        "montrez à quelqu’un un lieu, un livre ou une musique qui vous inspire, et dites pourquoi.",
        "avant un achat ou une promesse imprévus, remettez la décision au lendemain."),
    ("Venus", "Saturn"): (
        "prenez un objet que vous utilisez chaque jour, et rendez-le à la fois plus pratique et plus beau.",
        "dites à quelqu’un que vous appréciez de quoi vous lui savez gré au juste."),
    ("Venus", "Uranus"): (
        "essayez une combinaison peu commune dans vos vêtements, un décor ou un cadeau, et observez la réaction.",
        "dites à un proche combien de temps pour vous il vous faut, pour que cela ne passe pas pour de l’éloignement."),
    ("Venus", "Neptune"): (
        "cette semaine, trouvez du temps pour un art qui vous touche, et partagez-le avec quelqu’un.",
        "quand une nouvelle personne vous fascine, notez ce que vous savez vraiment d’elle et ce que vous imaginez seulement."),
    ("Venus", "Pluto"): (
        "notez ce qui vous a profondément touché l’âme dans un livre, un film ou une conversation, et pourquoi.",
        "quand viennent la jalousie ou l’envie de contrôler, mettez votre inquiétude en mots, pas en actes."),
    ("Venus", "Ascendant"): (
        "ajoutez à votre allure un détail qui vous plaît vraiment, même s’il est peu commun.",
        "remarquez quand vous acceptez quelque chose seulement pour plaire, et dites au moins une fois ce que vous pensez."),
    ("Venus", "Medium_Coeli"): (
        "préparez deux versions d’un même travail, et demandez à quelqu’un de confiance laquelle est la plus pratique et pourquoi.",
        "trouvez ce que vous savourez dans votre travail, et donnez-lui un peu plus de temps."),
    ("Mars", "Jupiter"): (
        "choisissez une chose qui vous inspire, et décidez d’un premier pas à faire aujourd’hui.",
        "avant de commencer du nouveau, terminez ou mettez de côté l’une des choses déjà entamées."),
    ("Mars", "Saturn"): (
        "répartissez une tâche compliquée sur quelques jours, et faites un point chaque jour.",
        "quand vous avez l’impression de ne pas avancer, faites le plus petit geste possible, dix minutes au plus."),
    ("Mars", "Uranus"): (
        "quand les choses ne suivent pas le plan, trouvez deux nouvelles façons d’agir et choisissez-en une.",
        "avant une décision brusque, donnez-vous au moins une heure pour y réfléchir."),
    ("Mars", "Neptune"): (
        "choisissez une chose en laquelle vous croyez, et donnez-lui un peu de temps cette semaine.",
        "quand l’énergie manque, notez une seule action concrète pour aujourd’hui, et ne prenez rien d’autre."),
    ("Mars", "Pluto"): (
        "décidez de ce qui compte le plus maintenant, et donnez-lui le meilleur moment de votre journée.",
        "quand vous voulez forcer les choses à votre idée, demandez d’abord ce qu’en pense l’autre."),
    ("Mars", "Ascendant"): (
        "pour une chose nouvelle, faites aujourd’hui le premier pas sans attendre le moment parfait.",
        "dans une situation nouvelle, observez d’abord quelques minutes, et agissez ensuite."),
    ("Mars", "Medium_Coeli"): (
        "proposez au travail une idée que vous pouvez réaliser par vous-même.",
        "quand les règles du travail vous agacent, notez quelle part de la tâche vous pouvez faire à votre manière."),
    ("Jupiter", "Saturn"): (
        "notez un grand but et, à côté, trois pas qui vous en rapprochent en un mois.",
        "quand vous hésitez à entreprendre du nouveau, calculez combien de temps et d’énergie cela prendra chaque semaine."),
    ("Jupiter", "Uranus"): (
        "cette semaine, dites oui à une proposition nouvelle qui vous intéresse.",
        "avant de saisir une occasion nouvelle, comparez-la à ce que vous avez déjà."),
    ("Jupiter", "Neptune"): (
        "racontez votre rêve à quelqu’un de confiance, et demandez-lui son avis.",
        "avant une décision importante, écrivez les faits à part de vos espoirs."),
    ("Jupiter", "Pluto"): (
        "notez un changement qui améliorerait vraiment votre vie, et faites le premier pas.",
        "choisissez un grand but pour cette année, et laissez les autres de côté."),
    ("Jupiter", "Ascendant"): (
        "dans un groupe nouveau, parlez de ce qui vous inspire en ce moment.",
        "avant de promettre quelque chose, vérifiez que vous en avez le temps."),
    ("Jupiter", "Medium_Coeli"): (
        "notez ce que vous aimeriez apprendre pour votre travail, et trouvez une première source.",
        "choisissez une compétence nouvelle utile à votre travail actuel, et commencez par elle."),
    ("Saturn", "Uranus"): (
        "prenez une façon de travailler bien connue, et améliorez-en un détail.",
        "choisissez une habitude quotidienne et essayez-en une autre version pendant une semaine. Décidez ensuite laquelle vous convient mieux."),
    ("Saturn", "Neptune"): (
        "choisissez un projet, et décidez combien de temps vous pouvez lui consacrer chaque semaine.",
        "notez un rêve et, à côté, un premier pas qui ne prenne pas plus d’une demi-heure."),
    ("Saturn", "Pluto"): (
        "choisissez un problème ancien, et écrivez un plan en trois étapes pour le résoudre peu à peu.",
        "nommez une chose qui ne marche plus depuis longtemps, et décidez ce que vous en ferez ce mois-ci."),
    ("Saturn", "Ascendant"): (
        "dans une situation nouvelle, proposez un plan d’action, même simple.",
        "dans un lieu nouveau, dites quelques mots sur vous, même si vous préféreriez vous taire."),
    ("Saturn", "Medium_Coeli"): (
        "fixez un but professionnel pour l’année, et marquez trois points d’étape dans votre agenda.",
        "notez une tâche que vous avez déjà bien faite au travail, même si elle vous paraît mineure."),
    ("Uranus", "Ascendant"): (
        "avant une chose nouvelle, notez votre façon habituelle de commencer et une autre, très différente. Choisissez la plus facile à "
        "essayer.",
        "quand vous remarquez que vous agissez contre ce qu’on attend, demandez-vous si vous le voulez vraiment."),
    ("Uranus", "Medium_Coeli"): (
        "proposez au travail une solution nouvelle, et convenez de la façon de la tester.",
        "cherchez au travail une tâche où vous pouvez choisir comment la faire."),
    ("Neptune", "Ascendant"): (
        "dans un groupe nouveau, partagez quelque chose qui vous inspire : une musique, un film ou une idée.",
        "quand vous sentez qu’on vous a mal compris, dites clairement ce que vous vouliez dire."),
    ("Neptune", "Medium_Coeli"): (
        "trouvez au travail un espace pour une approche créative, et essayez-la cette semaine.",
        "notez à quoi ressemblerait votre travail idéal, et trouvez au moins un trait commun avec l’actuel."),
    ("Pluto", "Ascendant"): (
        "dans une conversation importante, fiez-vous à votre première impression, mais vérifiez-la par une question.",
        "dans un groupe nouveau, partagez une chose simple sur vous, pour que l’on vous aborde plus facilement."),
    ("Pluto", "Medium_Coeli"): (
        "choisissez au travail une chose qui mérite d’être changée, et proposez comment.",
        "quand une lutte d’influence commence au travail, demandez-vous si elle vaut votre énergie."),
}

# Où cela se voit dans la vie : la maison de la planète. SCENE — quintile, NEED — semi-sextile
SCENE = {
    "Sun": {
        1: "votre style se remarque dès que vous commencez quelque chose de nouveau",
        2: "vous pouvez trouver votre propre façon de gagner ou de gérer l’argent",
        3: "votre approche se remarque dans votre façon d’expliquer et d’apprendre",
        4: "vous pouvez organiser votre maison à votre manière, pour qu’elle vous donne de l’énergie",
        5: "cette capacité se voit surtout dans la création, les passions et le jeu",
        6: "vous pouvez trouver une façon plus pratique de faire les tâches quotidiennes",
        7: "cette capacité se voit surtout dans les projets à deux et les accords",
        8: "vous pouvez trouver une issue dans les situations difficiles quand d’autres se perdent",
        9: "vous pouvez réunir des savoirs de domaines différents en une vision à vous",
        10: "votre style peut devenir votre carte de visite au travail",
        11: "vous pouvez apporter des idées peu communes à vos amis ou à une équipe",
        12: "vos meilleures idées peuvent venir quand vous êtes en solitaire",
    },
    "Moon": {
        1: "votre sincérité peut se remarquer aussitôt",
        2: "vous pouvez sentir ce qui mérite une dépense et ce qui n’en vaut pas la peine",
        3: "vous pouvez mettre les sentiments dans les mots justes",
        4: "vous pouvez créer chez vous une ambiance accueillante bien particulière",
        5: "vos sentiments passent facilement dans la création ou le jeu",
        6: "vous pouvez sentir quel rythme quotidien vous convient",
        7: "vous pouvez percevoir finement ce dont l’autre a besoin",
        8: "vous pouvez soutenir quelqu’un dans une crise de façon qu’elle pèse moins",
        9: "vous pouvez sentir quels savoirs il vous faut vraiment",
        10: "vous pouvez apporter du soin à votre travail, et cela se remarque",
        11: "vous pouvez percevoir l’humeur d’un groupe et la soutenir",
        12: "vous pouvez comprendre vos sentiments quand vous passez du temps en solitaire",
    },
    "Mercury": {
        1: "vous pouvez éveiller aussitôt l’intérêt par votre façon de penser",
        2: "vous pouvez trouver des solutions pratiques dans les questions d’argent",
        3: "vous pouvez trouver le mot juste dans les conversations et les études",
        4: "vous pouvez trouver comment vous mettre d’accord à la maison",
        5: "vous pouvez jouer avec les mots, plaisanter et inventer des histoires",
        6: "vous pouvez organiser les tâches quotidiennes pour qu’elles prennent moins de temps",
        7: "vous pouvez trouver les mots qui aident à s’accorder avec les autres",
        8: "vous pouvez parler de sujets difficiles avec calme et clarté",
        9: "vous pouvez expliquer des idées complexes avec des mots simples",
        10: "vous pouvez présenter votre travail de façon convaincante",
        11: "vous pouvez réunir les gens autour d’une idée commune",
        12: "vos idées s’ordonnent mieux quand vous écrivez pour vous",
    },
    "Venus": {
        1: "votre goût se remarque dans votre allure et votre présence",
        2: "vous pouvez trouver de belles choses à un prix raisonnable",
        3: "vous pouvez parler de façon agréable et trouver des points communs",
        4: "vous pouvez rendre votre maison belle et accueillante",
        5: "cette capacité se voit dans la création, les passions et les rendez-vous",
        6: "vous pouvez rendre les tâches quotidiennes plus agréables",
        7: "vous pouvez voir, dans un travail à deux, une solution qui convient à chacun",
        8: "vous pouvez sentir comment vous approcher de quelqu’un sans hâte",
        9: "vous pouvez trouver de la beauté dans d’autres cultures et d’autres idées",
        10: "votre goût peut devenir une part visible de votre travail",
        11: "vous pouvez trouver facilement des amitiés aux intérêts communs",
        12: "vous pouvez trouver de la joie dans des choses calmes que d’autres ne remarquent pas",
    },
    "Mars": {
        1: "vous pouvez aborder la nouveauté avec décision et ingéniosité",
        2: "vous pouvez trouver des façons énergiques de gagner de l’argent",
        3: "vous pouvez trouver vite une réponse dans une discussion",
        4: "vous pouvez prendre en charge les travaux de la maison et les faire à votre manière",
        5: "cette capacité se voit dans le sport, la création ou les jeux",
        6: "vous pouvez comprendre vite comment venir à bout de votre charge de travail",
        7: "vous pouvez vous défendre, dans les affaires communes, avec honnêteté et ingéniosité",
        8: "vous pouvez agir avec décision quand les choses deviennent difficiles",
        9: "vous pouvez défendre vos convictions avec passion",
        10: "vous pouvez montrer de l’initiative au travail et ouvrir la voie",
        11: "vous pouvez entraîner vos amis ou une équipe vers une cause commune",
        12: "vous pouvez faire votre meilleur travail quand personne ne vous presse",
    },
    "Jupiter": {
        1: "vous pouvez inspirer les gens dès la première impression",
        2: "vous pouvez voir comment faire grandir vos ressources",
        3: "vous pouvez expliquer de façon attrayante et enseigner aux autres",
        4: "vous pouvez faire de votre maison un lieu où l’on vient volontiers",
        5: "cette capacité se voit dans la création et les passions",
        6: "vous pouvez voir un sens plus large dans le travail quotidien",
        7: "vous pouvez trouver des accords dont chacun profite",
        8: "vous pouvez voir des occasions même dans une crise",
        9: "vous pouvez réunir des savoirs de domaines différents en un seul tableau",
        10: "vous pouvez voir comment élargir votre travail",
        11: "vous pouvez réunir autour de vous des esprits proches",
        12: "vous pouvez trouver du sens dans le calme et la réflexion",
    },
    "Saturn": {
        1: "vous pouvez vous montrer comme quelqu’un à qui l’on peut se fier",
        2: "vous pouvez bâtir un plan financier qui marche vraiment",
        3: "vous pouvez expliquer ce qui est complexe avec clarté et méthode",
        4: "vous pouvez mettre à la maison un ordre qui convient à tous",
        5: "vous pouvez perfectionner pendant des années une activité que vous aimez",
        6: "vous pouvez organiser le travail quotidien pour qu’il avance sans heurts",
        7: "vous pouvez conclure des accords de façon fiable et honnête",
        8: "vous pouvez garder la tête froide dans une crise",
        9: "vous pouvez maîtriser un sujet nouveau en profondeur et avec méthode",
        10: "vous pouvez bâtir une carrière pas à pas",
        11: "vous pouvez prendre en charge l’organisation d’un projet commun",
        12: "vous pouvez travailler avec concentration de votre côté",
    },
    "Uranus": {
        1: "vous pouvez vous montrer de façon inattendue et rester dans les mémoires",
        2: "vous pouvez trouver des façons peu communes de gagner de l’argent",
        3: "vous pouvez poser une question qui éclaire un sujet connu d’un autre côté",
        4: "vous pouvez organiser votre maison de façon peu commune mais pratique",
        5: "vous pouvez inventer des idées originales pour la création ou le jeu",
        6: "vous pouvez trouver de nouvelles façons de faire les choses de tous les jours",
        7: "vous pouvez proposer des solutions peu classiques dans les affaires communes",
        8: "vous pouvez trouver une issue inattendue à une crise",
        9: "vous pouvez voir les choses sous un angle peu commun",
        10: "vous pouvez innover dans votre travail",
        11: "vous pouvez apporter des idées fraîches à vos amis ou à une équipe",
        12: "des idées inattendues peuvent vous venir quand vous êtes en solitaire",
    },
    "Neptune": {
        1: "les gens peuvent sentir en vous une douceur et une imagination particulières",
        2: "vous pouvez sentir quel travail vous donnerait à la fois de l’argent et de l’inspiration",
        3: "vous pouvez parler en images et inspirer par les mots",
        4: "vous pouvez créer chez vous une ambiance de calme",
        5: "cette capacité se voit dans la musique, le dessin ou une autre forme de création",
        6: "vous pouvez apporter de la créativité au travail quotidien",
        7: "vous pouvez sentir l’autre sans beaucoup de mots",
        8: "vous pouvez accompagner les gens dans leurs moments les plus difficiles",
        9: "vous pouvez sentir du sens là où d’autres ne voient que des faits",
        10: "vous pouvez apporter de l’imagination et de la compassion à votre travail",
        11: "vous pouvez inspirer vos amis par un rêve commun",
        12: "votre imagination travaille mieux dans le calme",
    },
    "Pluto": {
        1: "vous pouvez laisser une impression forte sans beaucoup de mots",
        2: "vous pouvez voir comment tirer plus de vos ressources",
        3: "vous pouvez poser des questions qui vont au fond du sujet",
        4: "vous pouvez changer la façon de faire à la maison quand elle ne sert plus",
        5: "cette capacité se voit dans une création profonde et intense",
        6: "vous pouvez trouver et supprimer la cause des problèmes quotidiens",
        7: "vous pouvez comprendre ce qui se passe vraiment dans les relations",
        8: "vous pouvez traverser les crises et y trouver une force nouvelle",
        9: "vous pouvez étudier à fond ce qui vous intéresse",
        10: "vous pouvez changer votre travail en profondeur et à votre manière",
        11: "vous pouvez agir sur un groupe quand il a besoin de changer",
        12: "vous pouvez comprendre vos motifs les plus profonds quand vous êtes en solitaire",
    },
}
NEED = {
    "Sun": {
        1: "vous avez besoin de vous montrer au naturel",
        2: "vous avez besoin de gagner votre propre argent et de décider comment le dépenser",
        3: "vous avez besoin que votre avis s’entende",
        4: "vous avez besoin d’un espace à vous à la maison",
        5: "vous avez besoin d’activités de plaisir où montrer qui vous êtes",
        6: "vous avez besoin de voir votre propre apport dans le travail quotidien",
        7: "vous avez besoin de rester vous dans les relations",
        8: "vous avez besoin de garder votre propre choix dans les situations difficiles",
        9: "vous avez besoin d’une vision du monde à vous",
        10: "vous avez besoin d’atteindre votre propre but au travail",
        11: "vous avez besoin d’un rôle à vous parmi vos amis",
        12: "vous avez parfois besoin de solitude pour retrouver de l’énergie",
    },
    "Moon": {
        1: "vous avez besoin que les gens voient comment vous allez",
        2: "la sécurité de l’argent et des choses vous apaise",
        3: "parler de ce que vous avez vécu vous apaise",
        4: "vous avez besoin de chaleur et de prévisible à la maison",
        5: "vous avez besoin de plaisirs simples qui vous remontent le moral",
        6: "un rythme quotidien confortable vous apaise",
        7: "vous avez besoin d’un proche avec qui partager",
        8: "vous gardez souvent vos sentiments pour vous tant que la confiance n’est pas là",
        9: "le sentiment de sens et d’espace vous apaise",
        10: "vous avez besoin qu’on vous apprécie au travail",
        11: "vous avez besoin d’amitiés où vous sentir à l’aise",
        12: "vous avez besoin de temps en solitaire pour mettre de l’ordre dans vos sentiments",
    },
    "Mercury": {
        1: "vous dites souvent aussitôt ce que vous pensez",
        2: "vous pensez de façon pratique et vous pesez les conséquences",
        3: "vous passez vite d’un sujet à l’autre dans une conversation",
        4: "vous parlez souvent, à la maison, de projets et de nouvelles",
        5: "vous adorez jouer avec les mots et les idées",
        6: "vous faites attention aux détails et à l’ordre dans le travail",
        7: "vous avez besoin de parler des décisions avec d’autres",
        8: "vous pensez souvent longtemps et à fond aux choses difficiles",
        9: "les grandes idées et les autres points de vue vous intéressent",
        10: "vous expliquez et négociez beaucoup au travail",
        11: "vous adorez échanger des idées avec vos amis",
        12: "vous gardez souvent vos pensées pour vous",
    },
    "Venus": {
        1: "vous avez besoin de vous trouver belle allure et de plaire",
        2: "vous savourez les dépenses pour des choses belles et de qualité",
        3: "vous savourez les conversations légères et les nouvelles connaissances",
        4: "la beauté et le confort comptent pour vous à la maison",
        5: "la création, l’amusement et les rendez-vous vous donnent de la joie",
        6: "vous aimez que le travail quotidien se fasse dans une ambiance agréable",
        7: "l’harmonie et l’égalité comptent pour vous dans les relations",
        8: "la proximité signifie pour vous une confiance profonde",
        9: "vous aimez découvrir des cultures et des lieux nouveaux",
        10: "vous avez besoin qu’on vous estime et vous apprécie au travail",
        11: "vous trouvez souvent des moments agréables parmi vos amis",
        12: "les choses calmes et intimes vous donnent de la joie",
    },
    "Mars": {
        1: "vous agissez souvent vite et en tête",
        2: "vous cherchez à gagner de l’argent avec énergie",
        3: "vous défendez vite votre avis dans une conversation",
        4: "vous prenez les choses en main à la maison",
        5: "vous avez besoin de mouvement, d’émotion et de compétition",
        6: "vous faites souvent tout très vite dans le travail quotidien",
        7: "vous dites franchement ce que vous voulez dans les relations",
        8: "vous agissez souvent avec décision dans une crise",
        9: "vous défendez vos convictions avec passion",
        10: "vous cherchez à agir avec indépendance au travail",
        11: "vous prenez l’initiative dans une équipe",
        12: "vous gardez souvent l’irritation pour vous",
    },
    "Jupiter": {
        1: "vous avez besoin de garder de l’ouverture à la nouveauté",
        2: "vous dépensez souvent avec générosité",
        3: "vous aimez apprendre et partager ce que vous savez",
        4: "vous avez besoin d’espace et d’hospitalité à la maison",
        5: "vous avez besoin d’activités qui élargissent vos horizons",
        6: "vous avez besoin de voir le sens de votre travail",
        7: "vous appréciez la générosité et la confiance dans les relations",
        8: "vous croyez que même une crise peut mener à du mieux",
        9: "les voyages, les études et la recherche de sens comptent pour vous",
        10: "vous cherchez au travail à grandir et à trouver plus d’occasions",
        11: "vous avez besoin d’un large cercle d’esprits proches",
        12: "le calme et la réflexion vous rendent des forces",
    },
    "Saturn": {
        1: "vous montrez en public de la réserve et de la prudence",
        2: "vous avez besoin d’un plan et d’une réserve pour l’argent",
        3: "vous choisissez vos mots avec beaucoup de soin",
        4: "vous avez peut-être besoin de règles claires à la maison",
        5: "vous demandez beaucoup de vous dans la création",
        6: "vous avez besoin d’ordre et d’horaires dans le travail quotidien",
        7: "vous avez besoin d’accords clairs dans les relations",
        8: "vous avez du mal à faire confiance avant d’avoir vérifié",
        9: "vous cherchez la méthode et la profondeur dans les études",
        10: "vous demandez beaucoup de vous au travail et vous agissez avec prudence",
        11: "vous gardez parmi vos amis un petit cercle de confiance",
        12: "vous gardez souvent vos soucis pour vous",
    },
    "Uranus": {
        1: "vous avez besoin d’agir avec indépendance",
        2: "vos revenus peuvent être irréguliers",
        3: "vous sautez souvent vers des idées nouvelles dans une conversation",
        4: "vous avez besoin à la maison de liberté plus que d’une routine rigide",
        5: "vous avez besoin de passions peu communes",
        6: "vous avez du mal à garder longtemps les mêmes horaires",
        7: "vous avez besoin de liberté dans les relations",
        8: "vous changez souvent tout d’un coup dans une crise",
        9: "les idées peu communes vous attirent",
        10: "vous avez besoin de liberté de décision au travail",
        11: "les personnes et les groupes peu communs vous attirent",
        12: "les idées nouvelles vous viennent soudain dans la solitude",
    },
    "Neptune": {
        1: "les gens voient souvent en vous ce qu’ils veulent voir",
        2: "vous avez tendance à l’insouciance ou au rêve avec l’argent",
        3: "vous devinez parfois plus que vous ne demandez dans une conversation",
        4: "vous avez besoin à la maison de calme et d’une ambiance de rêve",
        5: "vous avez besoin d’une création où votre imagination puisse s’envoler",
        6: "vous avez du mal à suivre des horaires stricts dans le travail quotidien",
        7: "vous avez tendance à idéaliser l’autre dans les relations",
        8: "vous absorbez facilement les sentiments des autres",
        9: "la quête spirituelle et les rêves lointains vous attirent",
        10: "vous cherchez dans le travail une vocation, et pas seulement un salaire",
        11: "vous donnez parfois à vos amis plus que vous ne recevez",
        12: "vous avez besoin de temps en solitaire pour récupérer",
    },
    "Pluto": {
        1: "vous restez sur vos gardes tant que la confiance n’est pas là",
        2: "vous avez besoin de tout contrôler quand il s’agit d’argent",
        3: "vous cherchez le sens caché dans une conversation",
        4: "vous avez besoin d’avoir votre mot à dire à la maison",
        5: "vous vous donnez aux choses en profondeur et entièrement",
        6: "vous contrôlez souvent tout au travail",
        7: "vous avez besoin de profondeur et d’une confiance totale dans les relations",
        8: "les crises vous changent en profondeur",
        9: "vous cherchez la vérité, et les réponses faciles ne vous suffisent pas",
        10: "vous avez besoin d’avoir de l’influence au travail",
        11: "vous remarquez dans un groupe la lutte d’influence cachée",
        12: "vous gardez pour vous ce que vous vivez de plus profond",
    },
}

ANGLE = {
    "Ascendant": {"Ari": "de l’audace et de la franchise", "Tau": "du calme et un rythme sans hâte",
                  "Gem": "de la curiosité et de la légèreté", "Can": "de la sensibilité et de la prudence",
                  "Leo": "de la générosité et de l’assurance", "Vir": "de l’attention au détail", "Lib": "de la courtoisie et du tact",
                  "Sco": "un œil pour l’essentiel", "Sag": "de l’ouverture et de l’optimisme",
                  "Cap": "de la réserve et de la sérénité", "Aqu": "de l’indépendance et de la cordialité",
                  "Pis": "de la douceur et de la sensibilité"},
    "Medium_Coeli": {"Ari": "l’envie de mener les choses à votre idée", "Tau": "le goût des résultats durables",
                     "Gem": "un don pour expliquer", "Can": "le souci des gens", "Leo": "l’envie d’exister aux yeux des autres",
                     "Vir": "l’amour de la précision", "Lib": "un don pour trouver des accords",
                     "Sco": "le besoin d’aller au fond des choses", "Sag": "le besoin d’horizons plus larges",
                     "Cap": "de la constance et le sens des responsabilités", "Aqu": "l’envie de changer les habitudes",
                     "Pis": "de la sensibilité et de l’imagination"},
}
ANGLE_LINE = "{A} {loc} ajoute {x}."
SCENE_FIRST = "{A} est en maison {nth} : {scene}."
SCENE_SECOND = "{A} est en maison {nth}, ce qui signifie que {scene}."
SCENE_SAME = "{A} est aussi en maison {nth}, ce qui signifie que {scene}."
NEED_HOUSES = "{A} est en maison {n1}, et {b}, en maison {n2}."
NEED_SAME = "{A} et {b} sont en maison {nth}."
NEED_ONE = "{A} est en maison {nth} : {need}."
NEED_JOIN = "{x}, tandis que {y}."
NEED_ALSO = "{x}. En même temps, {y}."

# Circonstances supplémentaires (seulement « Complet » et PDF)
MORE_LEAD = ["D’autres aspects influencent aussi ce lien.", "D’autres aspects de votre thème comptent ici.",
             "D’autres aspects s’ajoutent à ce lien."]
MORE_LEAD_ONE = ["Un aspect de plus compte ici.", "Un aspect de plus s’ajoute à ce lien.", "Un aspect de plus influence ce lien."]
MORE_LINE = "{other} {rel} {target} : {text}."
REL = {"soft": "est en harmonie avec", "conj": "est tout près de", "hard": "est en tension avec"}
OTHER = {
    "Sun": {"soft": "il vous est plus facile de vous appuyer sur vos propres buts",
            "conj": "beaucoup dépend de ce que vous voulez, vous",
            "hard": "il faut parfois choisir entre votre propre but et d’autres besoins"},
    "Moon": {"soft": "il peut vous être plus facile de dire calmement ce qui compte",
             "conj": "beaucoup dépend de votre humeur",
             "hard": "votre humeur vous empêche parfois de faire ce que vous aviez décidé"},
    "Mercury": {"soft": "il vous est plus facile de mettre votre idée en mots",
                "conj": "beaucoup dépend de votre façon de le penser et de le dire",
                "hard": "les mots devancent parfois la pensée"},
    "Venus": {"soft": "il vous est plus facile de trouver un accord en douceur",
              "conj": "il importe que la tâche vous plaise",
              "hard": "l’envie de plaire gêne parfois"},
    "Mars": {"soft": "il peut vous être plus facile d’agir avec constance une fois le premier pas choisi",
             "conj": "il faut ici beaucoup d’énergie et de mouvement",
             "hard": "l’envie d’agir vient parfois avant la réflexion"},
    "Jupiter": {"soft": "il peut vous être plus facile de partager ouvertement votre idée",
                "conj": "la confiance est plus grande, et l’ampleur aussi",
                "hard": "l’envie vient parfois d’en prendre plus qu’il n’est réaliste"},
    "Saturn": {"soft": "il vous est plus facile de finir ce que vous commencez",
               "conj": "il faut ici de la patience et un plan",
               "hard": "les doutes et la prudence freinent parfois"},
    "Uranus": {"soft": "il vous est plus facile d’essayer du nouveau",
               "conj": "il peut vous importer de décider par vous-même comment agir",
               "hard": "les changements soudains vous sortent parfois de votre rythme"},
    "Neptune": {"soft": "l’imagination et l’intuition vous aident",
                "conj": "la ligne entre le rêve et la réalité devient fine",
                "hard": "l’envie vient parfois d’agir sur une simple impression"},
    "Pluto": {"soft": "vous avez la force d’un changement profond",
              "conj": "il y a là beaucoup de force, qu’il vaut la peine de diriger consciemment",
              "hard": "l’envie de tout contrôler gêne parfois"},
    "Ascendant": {"soft": "les gens remarquent facilement votre force",
                  "conj": "votre style se voit dès la première impression",
                  "hard": "il est parfois difficile de montrer aux gens ce qui compte pour vous"},
    "Medium_Coeli": {"soft": "le travail vous donne souvent l’occasion de vous en servir",
                     "conj": "le travail devient ici particulièrement important",
                     "hard": "les exigences du travail tirent parfois dans une autre direction"},
}
SHARED = ("Les personnes nées quelques jours ou quelques mois avant ou après vous peuvent avoir aussi cet angle. Leurs maisons, elles, "
          "dépendent de l’heure et du lieu de naissance : cet aspect se montre donc autrement dans chaque vie.")
SLOW = ("{A} et {b} se déplacent lentement : beaucoup de personnes nées dans des années proches ont donc cet aspect. À lui seul, il dit peu de "
        "votre caractère personnel. Les aspects au Soleil, à la Lune, à Mercure, à Vénus, à Mars et à l’Ascendant en disent plus sur vous.")

RULE = ("le quintile fait 72°, le semi-sextile 30°, avec un orbe allant jusqu’à {orb}° (calculé par la bibliothèque) ; les circonstances sont "
        "des aspects majeurs jusqu’à 4°")

STEP_PAIR = "{A} et {b}"
STEP_HOUSE = "{A} en maison {nth}"
HOUSE_STEP = {
    "quintile": {
        1: "commencez une chose nouvelle à votre manière, et observez comment les autres réagissent.",
        2: "notez une de vos compétences qui pourrait vous aider à gagner ou à économiser, et essayez de vous en servir.",
        3: "quand vous apprenez quelque chose de nouveau, expliquez l’idée principale de deux façons, par exemple en mots et par un dessin.",
        4: "changez un détail à la maison pour que l’espace vous convienne mieux.",
        5: "donnez cette semaine une heure à une passion où vous pouvez expérimenter.",
        6: "trouvez une tâche quotidienne qui pourrait être plus simple, et essayez une nouvelle façon.",
        7: "proposez une nouvelle répartition du travail à la personne avec qui vous faites quelque chose en commun.",
        8: "quand une situation difficile se présente, notez trois issues possibles avant de choisir.",
        9: "choisissez un sujet qui vous intéresse, et cherchez un avis contraire au vôtre.",
        10: "montrez au travail une chose que vous avez faite à votre manière, et demandez un avis.",
        11: "proposez à vos amis ou à une équipe une idée de chose à faire en commun.",
        12: "réservez une demi-heure de calme, et notez les pensées qui viennent.",
    },
    "semi-sextile": {
        1: "avant une chose nouvelle, demandez-vous ce que vous voulez, et non ce qu’on attend de vous.",
        2: "une fois par semaine, passez en revue vos dépenses, et marquez ce qui vous réjouit vraiment.",
        3: "dans une conversation, vérifiez qu’on vous a compris au lieu de le supposer.",
        4: "nommez une règle de la maison qui vous paraît évidente, et parlez-en avec ceux qui vivent chez vous. Si vous vivez en solitaire, "
           "voyez si vous en avez encore besoin.",
        5: "prévoyez une chose pour le seul plaisir, et n’en faites pas une obligation.",
        6: "organisez votre journée avec un peu de marge pour l’imprévu.",
        7: "dites franchement à un proche l’un de vos besoins, sans allusion.",
        8: "avant une décision importante sur l’argent partagé ou la confiance, donnez-vous un jour pour y réfléchir.",
        9: "mettez l’une de vos croyances à l’épreuve dans une conversation avec quelqu’un qui pense autrement.",
        10: "notez ce qui compte pour vous dans votre travail et ce qui compte pour les autres, et comparez.",
        11: "avant d’accepter un projet commun, vérifiez que vous en avez vraiment le temps.",
        12: "prévoyez cette semaine une soirée calme pour vous, et ne la remplissez pas avec autre chose.",
    },
}
