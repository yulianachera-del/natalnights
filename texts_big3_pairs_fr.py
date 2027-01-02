"""Textes français de l’aspect le plus serré du Soleil, de la Lune et de l’Ascendant (texts_big3_pairs.PAIR_DEEP, 01.01.2027).

Mêmes clés : (point, autre point) → {"conj" | "soft" | "hard": (paragraphe, conseil pour « Ce qui aide »)}. Un paragraphe
qui commence en répétant l’angle (« Mars forme un angle tendu avec votre Soleil : … ») perd ce début quand la phrase de
liaison l’a déjà dit (fr_big3.drop_repeat) : ces débuts sont donc une seule phrase courte, terminée par deux-points.
Pas d’adjectif accordé avec la personne qui lit : « vous avez de la constance », et non « vous êtes constant(e) ».
"""

PAIR_DEEP = {
    ("Sun", "Moon"): {
        "conj": ("Le Soleil et la Lune sont réunis : votre naissance a donc eu lieu à la nouvelle lune, et votre volonté "
                 "et vos sentiments parlent d’une seule voix. Il y a en vous quelque chose d’entier : vous savez ce que "
                 "vous voulez et vous vivez rarement une division intérieure. Le revers, c’est qu’il est parfois difficile "
                 "de vous voir de l’extérieur : ce que vous sentez vous paraît être la vérité. Cette combinaison donne "
                 "toute sa force quand vous confrontez votre certitude au regard de personnes de confiance.",
                 "avant une décision importante, demandez l’avis de quelqu’un qui voit la situation autrement."),
        "soft": ("Ce que vous voulez et ce qu’il vous faut pour être en paix vont dans le même sens. Vous entrez rarement "
                 "en guerre contre vous-même ; il vous est donc plus facile de récupérer après une période difficile et de "
                 "vous fier à vos décisions. Cette harmonie intérieure se remarque : près de vous, on respire. Pour "
                 "qu’elle continue d’agir, faites les jours difficiles ce qui vous nourrit vraiment, et pas seulement ce "
                 "qu’« il faut ».",
                 "dans les périodes difficiles, revenez aux choses simples qui vous inspirent et vous apaisent à la fois : "
                 "c’est votre plus court chemin vers l’équilibre."),
        "hard": ("Le Soleil et la Lune forment un angle tendu : ce que vous poursuivez et ce qu’il vous faut pour être en "
                 "paix tirent souvent dans des directions différentes. Par exemple, le travail vous appelle en avant "
                 "pendant que vos sentiments réclament la maison et le silence, ou l’inverse. Cela peut donner "
                 "l’impression d’être entre deux feux, ou la fatigue de devoir choisir sans cesse. Cela devient une force "
                 "quand vous cessez de préférer l’un à l’autre et cherchez une solution où les deux ont leur place : la "
                 "tension se change alors en moteur.",
                 "avant de décider, posez-vous deux questions (« Qu’est-ce que je veux ? » et « De quoi ai-je besoin pour "
                 "être en paix ? ») et cherchez une option qui réponde aux deux."),
    },
    ("Sun", "Mercury"): {
        "conj": ("Quand deux points se mêlent, ils agissent comme un seul : ce que vous êtes et ce que vous pensez et dites "
                 "se séparent à peine. C’est pourquoi votre voix convainc : il n’y a pas de distance entre vos mots et vos "
                 "convictions. Le revers, c’est que la critique d’une idée peut facilement se ressentir comme une critique "
                 "de vous, et que votre point de vue peut sembler le seul possible. Cette combinaison donne toute sa force "
                 "quand vous maniez les mots consciemment : vous écrivez, expliquez, persuadez, et vous laissez une place "
                 "à un autre avis.",
                 "quand on critique votre idée, rappelez-vous qu’on discute l’idée et non votre personne ; pour vous "
                 "tester, parlez avec quelqu’un qui défend le point de vue opposé."),
    },
    ("Sun", "Venus"): {
        "conj": ("Le Soleil et Vénus se mêlent : l’amour, la beauté et l’art de s’entendre font partie de ce que vous êtes. "
                 "Il vous est naturel de plaire, d’avoir du goût et de rendre plus beau ce qui vous entoure, et les autres "
                 "le sentent. Le revers, c’est que le désir de plaire pèse parfois plus que votre propre avis, et que vous "
                 "pouvez vouloir apaiser un conflit à tout prix. La force de cette combinaison est un charme qui ne vous "
                 "demande jamais de vous trahir : on vous aime davantage quand vous parlez sincèrement.",
                 "quand vous voulez plaire à tout le monde, décidez d’abord de ce que vous pensez, puis cherchez une façon "
                 "aimable de le dire."),
    },
    ("Sun", "Mars"): {
        "conj": ("Le Soleil et Mars se mêlent : votre volonté passe directement à l’action. Vous avez de l’énergie à "
                 "revendre, de la détermination et l’esprit de compétition, et il vous est difficile de rester sans rien "
                 "faire. Le revers, c’est la hâte, la brusquerie et l’envie de se battre là où l’on pouvait s’entendre. "
                 "Cette combinaison donne toute sa force quand votre feu a un but digne de lui : un projet, un sport, un "
                 "défi à relever, et non une dispute avec chaque personne croisée.",
                 "donnez chaque jour à votre énergie une issue physique (sport, marche rapide, travail manuel), et il vous "
                 "restera plus de patience pour les conversations."),
        "soft": ("Mars renforce votre Soleil : les désirs deviennent facilement des pas. Vous prenez l’initiative, vous avez "
                 "de l’endurance et vous vous mettez au travail sans longues hésitations ; les autres suivent souvent "
                 "votre exemple. C’est une ressource sûre, surtout dans les projets neufs et partout où il faut du "
                 "courage. Elle agit le mieux quand vous vous fixez des buts au lieu de simplement réagir aux "
                 "circonstances.",
                 "fixez-vous des objectifs précis avec une date : votre énergie rend plus quand elle sait où courir."),
        "hard": ("Mars forme un angle tendu avec votre Soleil : l’énergie ne manque pas, mais elle déborde facilement en "
                 "disputes, en hâte ou en lutte contre les circonstances. Peut-être avez-vous remarqué que vous vous "
                 "emportez vite, et qu’il reste ensuite de la fatigue ou du regret. La raison, c’est que votre volonté et "
                 "votre façon d’agir ne coïncident pas toujours : vous voulez une chose, et vos mains en font déjà une "
                 "autre. Cela devient une force quand vous dirigez ce feu vers un but et non vers les gens : vous êtes "
                 "alors capable de grandes choses.",
                 "dès que l’irritation s’allume, accordez-vous dix minutes de mouvement ou de silence avant de répondre."),
    },
    ("Sun", "Jupiter"): {
        "conj": ("Le Soleil et Jupiter se mêlent : vous avez un optimisme naturel, de la générosité et la conviction que "
                 "tout ira bien. On sent votre grand cœur et l’on vient chercher près de vous un appui ou une inspiration, "
                 "et les portes s’ouvrent souvent justement parce que vous y croyez. Le revers, c’est une tendance à "
                 "promettre plus que vous ne pouvez tenir et à sous-estimer l’effort nécessaire. Cela devient une force "
                 "quand un plan réaliste accompagne votre grande vision.",
                 "avant d’accepter un nouveau projet, calculez combien de temps il vous prendra réellement."),
        "soft": ("Jupiter soutient votre Soleil : vous avez de l’optimisme et un esprit généreux, et l’aide arrive souvent au "
                 "moment où vous y croyez. Vous savez voir l’ensemble et inspirer les autres. C’est l’une des ressources "
                 "les plus généreuses d’un thème : elle aide à apprendre, à voyager, à grandir. Elle agit le mieux quand "
                 "vous ne vous contentez pas d’attendre la chance, mais faites quelques pas vers elle.",
                 "notez les occasions qui se présentent, et chaque mois choisissez-en une que vous saisirez vraiment."),
        "hard": ("Jupiter forme un angle tendu avec votre Soleil : vous avez tendance à prendre trop sur vous, à rêver en "
                 "grand et à promettre avec largesse. Cela peut mener à la déception quand la réalité ne suit pas vos "
                 "projets, ou à l’impression que « vous auriez pu faire plus ». La raison, c’est que votre foi dans le "
                 "possible devance le sens de vos propres limites. La force vient avec la mesure : quand une grande vision "
                 "s’appuie sur un plan réel, elle devient une vraie réussite.",
                 "découpez les grands projets en étapes d’une semaine, et fêtez chaque étape finie, pas seulement le "
                 "résultat final."),
    },
    ("Sun", "Saturn"): {
        "conj": ("Le Soleil et Saturne se mêlent : il y a en vous du sérieux, le sens des responsabilités et, peut-être, une "
                 "maturité venue tôt. La légèreté ne se donne pas facilement, et votre critique intérieur peut être plus "
                 "sévère que n’importe qui. Vous avez aussi une constance rare : vous bâtissez lentement, mais pour "
                 "longtemps, et avec les années on s’appuie sur vous. Cela devient une force quand vous apprenez à vous "
                 "estimer pour autre chose que vos réussites ; l’âge apporte alors la légèreté qui manquait à la "
                 "jeunesse.",
                 "chaque semaine, relevez une chose que vous avez bien faite, à voix haute ou sur le papier."),
        "soft": ("Saturne soutient votre Soleil : vous avez de la constance, de la discipline et la capacité de mener les "
                 "choses à leur terme. Vous ne cherchez pas la facilité, et c’est pour cela que vos résultats sont stables "
                 "et qu’on vous confie des tâches de responsabilité. Cette ressource se renforce avec l’âge. Elle agit le "
                 "mieux quand vous vous fixez des buts à long terme et que vous vous donnez le temps de les atteindre.",
                 "fixez-vous des objectifs à un an et à cinq ans : la longue distance est votre point fort."),
        "hard": ("Saturne forme un angle tendu avec votre Soleil : sur le chemin de l’expression de soi, vous rencontrez des "
                 "obstacles, des doutes ou des exigences strictes, venus du dehors ou de votre propre critique intérieur. "
                 "Peut-être avez-vous eu l’impression que le droit d’être vous-même devait se mériter. Cela peut apporter "
                 "de la fatigue et le sentiment que la réussite vous coûte plus qu’aux autres. C’est pourtant là que naît "
                 "la force : chaque obstacle franchi ajoute de la maturité, et avec les années on sait qu’on peut compter "
                 "sur vous.",
                 "quand une voix intérieure dit « ce n’est pas assez », demandez-vous « À qui est cette voix ? » et fixez "
                 "votre propre mesure, réaliste."),
    },
    ("Sun", "Uranus"): {
        "conj": ("Le Soleil et Uranus se mêlent : vous avez de l’originalité, de l’indépendance, et vivre selon le scénario "
                 "d’un autre vous est impossible. Il vous faut de la liberté, et la routine épuise vite votre énergie ; "
                 "les autres voient en vous un regard neuf qui fait bouger les choses. Le revers, ce sont les virages "
                 "brusques, quand vous voulez tout changer d’un coup. Cela devient une force quand votre révolte a une "
                 "direction : vous ne changez pas tout ce qui vous tombe sous les yeux, mais ce qui a vraiment fait son "
                 "temps.",
                 "avant un changement brusque, accordez-vous une semaine pour voir s’il s’agit d’un désir de liberté ou "
                 "d’une fuite devant une difficulté."),
        "soft": ("Uranus soutient votre Soleil : il vous est facile d’être vous-même, même quand cela sort de l’ordinaire. "
                 "Vous accueillez la nouveauté, vous vous adaptez vite et vous trouvez souvent des solutions inattendues. "
                 "Cette ressource rend votre compagnie intéressante et vous donne de la liberté sans conflits inutiles. "
                 "Elle agit le mieux là où il y a de la place pour expérimenter.",
                 "une fois par mois, essayez quelque chose de nouveau au travail ou à la maison : c’est votre façon de "
                 "recharger vos forces."),
        "hard": ("Uranus forme un angle tendu avec votre Soleil : l’élan de liberté et le besoin d’un sol stable "
                 "s’accrochent encore et encore. La vie peut apporter des changements soudains, ou c’est vous qui modifiez "
                 "brusquement vos plans dès que vous vous sentez à l’étroit. Cela peut donner une impression d’instabilité "
                 "et la fatigue de trop de virages. Cela devient une force quand vous gardez consciemment une place à la "
                 "liberté dans votre vie : vous n’avez plus besoin de vous arracher d’un coup à ce qui vous serre.",
                 "créez dans votre vie une « zone de liberté » : un projet, une passion ou un moment où vous faites tout à "
                 "votre manière."),
    },
    ("Sun", "Neptune"): {
        "conj": ("Le Soleil et Neptune se mêlent : vous avez une imagination fine, de la sensibilité et une nature créative. "
                 "Vous captez facilement l’humeur des autres et vous voyez le monde un peu autrement, avec plus de poésie, "
                 "avec plus de profondeur. Le revers, ce sont les limites floues : il est parfois difficile de savoir où "
                 "finissent vos désirs et où commencent ceux d’un autre, et de garder votre cap. La force se montre dans "
                 "la création, dans l’aide aux autres et partout où il faut de l’intuition, surtout si un plan clair "
                 "l’accompagne.",
                 "écrivez vos buts sur le papier et, une fois par mois, vérifiez que vous avancez vers eux et non vers les "
                 "rêves de quelqu’un d’autre."),
        "soft": ("Neptune soutient votre Soleil : une imagination riche, la compassion et l’intuition vous guident avec "
                 "douceur dans la vie. Vous sentez ce dont les gens ont besoin et vous savez les inspirer. Cette ressource "
                 "est particulièrement forte dans la création, l’art, l’aide aux autres et la quête spirituelle. Elle agit "
                 "le mieux quand vous lui donnez une forme : écrire, dessiner, fabriquer de vos mains.",
                 "réservez un temps régulier pour créer sans but : c’est là que votre intuition parle le plus fort."),
        "hard": ("Neptune forme un angle tendu avec votre Soleil : les rêves et la réalité se séparent parfois, et votre "
                 "propre but, clair un instant, devient flou l’instant d’après. Peut-être avez-vous remarqué que vous "
                 "idéalisez facilement des personnes ou des situations et que la déception suit, ou que votre assurance "
                 "s’efface près de quelqu’un de plus fort. La raison, c’est que les frontières entre vous et le monde sont "
                 "poreuses. Cela devient une force quand vous alliez le rêve et la vérification : l’imagination devient "
                 "alors un don créatif et non une source d’illusions.",
                 "avant une décision importante, vérifiez les faits et demandez l’avis de quelqu’un qui a le regard "
                 "sobre."),
    },
    ("Sun", "Pluto"): {
        "conj": ("Le Soleil et Pluton se mêlent : vous avez une volonté forte, de la profondeur et le besoin d’aller au fond "
                 "des choses. La surface ne vous suffit pas, et la vie peut changer radicalement votre chemin plus d’une "
                 "fois. On sent votre force même quand vous vous taisez. Le revers, c’est le désir de contrôle et la "
                 "difficulté à lâcher prise. Cela devient une force quand vous dirigez cette puissance vers le "
                 "renouveau, le vôtre et celui des autres, et non vers la lutte.",
                 "remarquez où vous gardez le contrôle par inquiétude, et essayez de lâcher au moins les petites choses."),
        "soft": ("Pluton soutient votre Soleil : vous avez une force intérieure qui aide à traverser les crises et à revenir "
                 "à la vie. Vous savez vous concentrer et mener les changements profonds jusqu’au bout. Cette ressource "
                 "vous donne de la résistance et de la perspicacité : vous voyez ce qui est caché. Elle agit le mieux "
                 "quand vous ne craignez pas de prendre en main quelque chose de difficile.",
                 "prenez une tâche qui demande de la profondeur et de la concentration : c’est là que votre force se voit "
                 "le mieux."),
        "hard": ("Pluton forme un angle tendu avec votre Soleil : votre désir d’être vous-même se heurte de temps en temps à "
                 "une pression, celle des circonstances, de personnes de pouvoir ou de votre propre besoin de contrôle. La "
                 "vie peut vous faire traverser une crise après laquelle on ne peut plus être comme avant. Cela peut "
                 "donner le sentiment de lutter pour le droit d’exister à votre façon. Et la force naît justement de cette "
                 "expérience : après les crises, vous découvrez en vous une volonté que rien ne brise.",
                 "dans un conflit, demandez-vous pour quoi vous luttez : pour ce qui compte ou pour le contrôle."),
    },
    ("Sun", "Ascendant"): {
        "conj": ("Le Soleil est tout près de l’Ascendant : ce que vous êtes se voit tout de suite. Vous ne vous cachez pas "
                 "derrière des rôles, et l’on comprend dès la première rencontre à qui l’on a affaire ; de là viennent "
                 "votre charisme naturel et votre capacité à mener. Le revers, c’est que vous mettez tout votre être dans "
                 "chaque impression : une critique de votre allure ou de vos manières peut donc blesser plus qu’il n’y "
                 "paraît. Cela devient une force quand vous vous permettez d’être en vue sans vous ajuster aux attentes.",
                 "permettez-vous de prendre l’initiative dans les nouveaux groupes : cela vous est naturel."),
        "soft": ("Le Soleil soutient votre Ascendant : ce que vous êtes et la façon dont on vous perçoit s’accordent. Vous "
                 "faites facilement bonne impression, parce que vous ne jouez pas un rôle, et l’on sent votre sincérité et "
                 "votre assurance. Cette ressource aide dans les rencontres, dans les métiers de contact et pour parler en "
                 "public.",
                 "pour les rendez-vous importants, ne préparez pas une « image » : soyez simplement vous, c’est votre point "
                 "fort."),
        "hard": ("Le Soleil forme un angle tendu avec votre Ascendant : ce que vous êtes à l’intérieur et ce que les autres "
                 "voient ne coïncident pas toujours. Peut-être vous a-t-on dit que vous n’étiez « pas comme on "
                 "l’imaginait ». Cela peut donner l’impression qu’on ne vous comprend pas, ou qu’il faut prouver quelque "
                 "chose. Cela devient une force quand vous montrez consciemment au monde davantage de ce que vous êtes "
                 "vraiment : l’impression et le dedans se rapprochent.",
                 "quand vous parlez de vous, dites ce qui compte vraiment pour vous, et non ce qu’on s’attend à entendre."),
    },
    ("Sun", "Medium_Coeli"): {
        "conj": ("Le Soleil est tout près du MC, le point le plus haut du thème : votre vocation est d’être visible dans "
                 "votre domaine. Vous cherchez la réussite et la reconnaissance, et la carrière est une façon de montrer "
                 "qui vous êtes. Le revers, c’est une estime de soi qui dépend trop du succès professionnel. Cela devient "
                 "une force quand vous choisissez un travail qui vous touche vraiment, et pas seulement un travail "
                 "prestigieux.",
                 "une fois par an, vérifiez que votre travail ressemble à la personne que vous voulez être."),
        "soft": ("Le Soleil soutient votre MC : votre énergie coule naturellement vers votre vocation, et le travail vous "
                 "donne du sens. Il vous est plus facile qu’à beaucoup de trouver une activité où rester vous-même. Cette "
                 "ressource aide à bâtir une carrière sans lutte permanente, surtout quand vous vous fixez consciemment "
                 "des buts professionnels.",
                 "formulez vos objectifs professionnels à partir de vos points forts, et non des attentes des autres."),
        "hard": ("Le Soleil forme un angle tendu avec votre MC : les désirs personnels et les exigences du métier tirent "
                 "souvent dans des directions différentes. Peut-être avez-vous senti que la carrière vous demandait d’être "
                 "quelqu’un d’autre, ou que votre vie personnelle rivalisait avec le travail. Cela crée une tension "
                 "intérieure et de la fatigue. Cela devient une force quand vous cherchez une voie professionnelle où "
                 "rester vous-même, et que vous partagez votre temps consciemment.",
                 "tracez une ligne claire entre le temps de travail et le temps personnel, et protégez ce qui compte pour "
                 "vous hors de la carrière."),
    },
    ("Sun", "Mean_North_Lunar_Node"): {
        "conj": ("Le Soleil est tout près du Nœud Nord : en vous développant, vous suivez aussi votre propre chemin, et "
                 "montrer qui vous êtes devient votre direction de croissance. On le ressent parfois comme un appel qui ne "
                 "laisse pas tranquille. Cela devient une force quand vous ne vous remettez pas à « plus tard ».",
                 "ne repoussez pas les projets qui vous ressemblent : faites le premier pas ce mois-ci."),
        "soft": ("Le Soleil soutient le Nœud Nord : votre chemin de croissance s’ouvre plus facilement quand vous montrez "
                 "simplement qui vous êtes. Les circonstances tournent souvent en votre faveur quand vous allez vers du "
                 "nouveau. C’est une ressource à utiliser consciemment.",
                 "remarquez quels pas nouveaux vous viennent facilement : c’est un indice de la direction où grandir."),
        "hard": ("Le Soleil forme un angle tendu avec les nœuds lunaires : une tension s’accumule entre vos façons connues de "
                 "vous exprimer et une nouvelle direction de croissance. Peut-être avez-vous senti que les anciens chemins "
                 "ne vous nourrissent plus, alors que les nouveaux font encore peur. Cela devient une force quand vous "
                 "osez des pas inhabituels, même petits.",
                 "chaque mois, faites une chose inhabituelle pour vous, dans la direction que vous souhaitez."),
    },
    ("Sun", "Chiron"): {
        "conj": ("Le Soleil et Chiron se mêlent : votre vulnérabilité fait partie de vous. Peut-être que, dans l’enfance, il "
                 "vous a manqué de la reconnaissance ou le sentiment qu’on vous acceptait sans conditions, et cela a marqué votre "
                 "estime de soi. Cette douleur peut se taire des années, et c’est elle qui vous permet de comprendre en "
                 "profondeur les difficultés des autres. Cela devient une force quand vous cessez d’avoir honte de cette "
                 "blessure et que votre expérience vient en aide à quelqu’un.",
                 "partagez votre expérience avec ceux qu’elle peut aider : ainsi une blessure devient une ressource."),
        "soft": ("Chiron soutient votre Soleil : vous savez changer votre propre douleur en compréhension. On sent votre "
                 "compassion, et l’on vous demande souvent conseil dans les situations difficiles. Cette ressource vous "
                 "donne un talent naturel pour accompagner et aider.",
                 "explorez des rôles où il s’agit de soutenir des personnes : vous avez un don naturel pour cela."),
        "hard": ("Chiron forme un angle tendu avec votre Soleil : votre désir de montrer qui vous êtes touche une vieille "
                 "blessure. Aux moments importants, un doute peut surgir (« en ai-je le droit ? »), et la critique fait "
                 "plus mal que prévu. La raison se trouve dans une expérience ancienne d’incompréhension ou de rejet. Cela "
                 "devient une force quand vous reconnaissez cette vulnérabilité et faites quand même le pas : chaque pas "
                 "de ce genre apaise et affermit.",
                 "quand une critique fait mal, séparez ce qui est utile à la tâche de ce qui touche une douleur ancienne."),
    },
    ("Sun", "Mean_Lilith"): {
        "conj": ("Le Soleil et Lilith se mêlent : il y a en vous une force que les autres trouvent parfois « de trop » : "
                 "trop directe, trop passionnée ou trop dérangeante. Peut-être vous a-t-on appris à la retenir. Cela "
                 "devient une force quand vous acceptez cette part de vous et l’utilisez consciemment.",
                 "remarquez où vous baissez le volume pour ne pas déranger, et dans les situations sûres, permettez-vous un "
                 "peu plus d’audace."),
        "soft": ("Lilith soutient votre Soleil : vous reconnaissez calmement vos propres désirs et vous ne craignez pas de "
                 "déranger quand il le faut. Cela vous donne une liberté intérieure qui attire.",
                 "fiez-vous à vos désirs comme à des indices de ce qui compte pour vous."),
        "hard": ("Lilith forme un angle tendu avec votre Soleil : une tension s’accumule entre la personne que vous voulez "
                 "être et vos désirs cachés. Peut-être certaines envies vous font-elles honte, ou craignez-vous qu’elles "
                 "abîment l’image qu’on a de vous. Cela devient une force quand vous nommez ces désirs honnêtement, ne "
                 "serait-ce que pour vous.",
                 "écrivez les désirs qui vous font honte, et demandez-vous quel besoin important porte chacun d’eux."),
    },
}

PAIR_DEEP.update({
    ("Moon", "Mercury"): {
        "conj": ("La Lune et Mercure se mêlent : vos sentiments et vos pensées sont étroitement liés. Vous ressentez dès que "
                 "vous parlez, et vous parlez de ce que vous ressentez ; on entend donc en vous à la fois la sensibilité "
                 "et la conviction. Le revers, c’est que l’humeur colore facilement la pensée : un jour d’inquiétude, les "
                 "conclusions sont inquiètes aussi. Cette combinaison donne toute sa force quand vous mettez des mots sur "
                 "vos sentiments, tout en relisant les décisions importantes à tête reposée.",
                 "gardez les décisions importantes pour un moment de calme, et écrivez d’abord ce que vous ressentez."),
        "soft": ("Mercure soutient votre Lune : il vous est facile de nommer ce que vous ressentez et de l’expliquer. Vous "
                 "savez parler des sentiments sans drame et écouter de façon à donner envie de se confier. Cette ressource "
                 "aide dans les liens proches comme dans les métiers de contact. Elle agit le mieux quand vous parlez "
                 "aussi de vos propres besoins, et pas seulement de ceux des autres.",
                 "quand quelque chose vous trouble, mettez-le en mots le jour même : cela vous est plus facile que vous ne "
                 "le pensez."),
        "hard": ("Mercure forme un angle tendu avec votre Lune : la tête et les sentiments disent souvent des choses "
                 "différentes. L’esprit affirme « tout va bien » alors que l’inquiétude gronde, ou bien les émotions vous "
                 "envahissent et les mots manquent. Cela peut mener à des malentendus, avec les autres comme avec "
                 "vous-même. Cela devient une force quand vous apprenez à remarquer d’abord le sentiment, puis à lui "
                 "trouver des mots : l’esprit et le cœur travaillent alors ensemble.",
                 "quand la raison et les sentiments se disputent, écrivez les deux voix sur le papier, en deux colonnes."),
    },
    ("Moon", "Venus"): {
        "conj": ("La Lune et Vénus se mêlent : vous avez de la tendresse, de la chaleur et un sens fin de la beauté. Il vous "
                 "faut de l’harmonie, du confort et de l’amour, et vous en donnez généreusement ; on aime donc être près "
                 "de vous. Le revers, c’est que la grossièreté vous blesse facilement, et que vous pouvez éviter un "
                 "conflit même quand il vaudrait la peine de le traverser. Cela devient une force quand la douceur va de "
                 "pair avec la capacité de dire « non ».",
                 "entourez-vous de beauté et de confort : ce n’est pas un caprice, c’est votre façon de reprendre des "
                 "forces."),
        "soft": ("Vénus soutient votre Lune : vos sentiments et votre capacité d’aimer s’accordent. Il vous est facile de "
                 "construire des relations chaleureuses, de donner et de recevoir de l’attention, et la beauté (la "
                 "musique, la nature, les belles choses) vous rend vite votre calme. Cette ressource rend votre compagnie "
                 "agréable et aide partout où il faut du tact.",
                 "quand c’est difficile, allez vers ce que vous trouvez beau : c’est votre chemin le plus simple vers "
                 "l’équilibre."),
        "hard": ("Vénus forme un angle tendu avec votre Lune : ce qui vous apaise et ce que vous désirez en amour ne "
                 "coïncident pas toujours. Peut-être des personnes ou des situations peu reposantes vous attirent-elles, "
                 "ou donnez-vous dans les relations plus que vous ne recevez. Cela devient une force quand vous cherchez "
                 "consciemment des relations où il y a de la place pour la tendresse comme pour la sécurité.",
                 "dans une relation, ne demandez pas seulement « est-ce que cela me fait vibrer ? », mais aussi « est-ce "
                 "que cela m’apaise ? »."),
    },
    ("Moon", "Mars"): {
        "conj": ("La Lune et Mars se mêlent : vos sentiments sont vifs et rapides, et vos réactions immédiates. Vous défendez "
                 "vos proches avec ardeur et vous ne supportez pas l’injustice ; on se sent donc en sécurité près de vous. "
                 "Le revers, c’est que la colère s’allume avant la réflexion. Cela devient une force quand cette ardeur a "
                 "une issue saine : le mouvement, une tâche, une conversation honnête.",
                 "quand les émotions bouillent, laissez-les d’abord sortir par le corps (une marche rapide, du sport), et "
                 "parlez ensuite."),
        "soft": ("Mars soutient votre Lune : les sentiments deviennent facilement des actes. Ce que vous vivez ne vous laisse "
                 "pas dans l’impasse : vous faites quelque chose pour que cela aille mieux, et vous savez défendre vos "
                 "proches autant que vous-même. Cette ressource vous donne du courage et de la force affective.",
                 "quand quelque chose vous bouleverse, faites un pas concret pour changer la situation : l’action vous "
                 "apaise."),
        "hard": ("Mars forme un angle tendu avec votre Lune : le besoin de calme et l’élan d’agir se heurtent. Peut-être "
                 "avez-vous remarqué que la fatigue amène l’irritation, ou que les disputes éclatent justement quand vous "
                 "cherchiez de la chaleur. La raison, c’est que vos sentiments et votre colère vivent tout près les uns de "
                 "l’autre. Cela devient une force quand vous apprenez à reconnaître la colère assez tôt et à nommer le "
                 "besoin qu’elle cache avant qu’elle n’explose.",
                 "dès que l’irritation monte, dites-vous quel besoin se trouve derrière : du repos, de l’attention, de "
                 "l’espace."),
    },
    ("Moon", "Jupiter"): {
        "conj": ("La Lune et Jupiter se mêlent : vous avez un cœur généreux, de l’optimisme et la conviction que les choses "
                 "s’arrangeront. Vous redonnez facilement courage, et votre chaleur attire. Le revers, c’est une tendance "
                 "à tout amplifier, la joie comme l’inquiétude, et à trop donner. Cela devient une force quand votre "
                 "générosité va de pair avec le soin que vous prenez de vous.",
                 "donnez aux autres ce que vous pouvez donner sans vous épuiser, et remarquez quand c’est assez."),
        "soft": ("Jupiter soutient votre Lune : vous avez un optimisme intérieur qui aide à traverser les périodes "
                 "difficiles. Vous vous remettez vite des échecs, et près de vous les autres se sentent plus légers. C’est "
                 "une ressource généreuse, surtout dans les périodes de changement.",
                 "les jours difficiles, rappelez-vous les fois où tout s’est bien terminé : votre confiance a de bonnes "
                 "raisons d’exister."),
        "hard": ("Jupiter forme un angle tendu avec votre Lune : vos sentiments prennent facilement des proportions trop "
                 "grandes. La joie tourne à l’excès, l’inquiétude devient une grande peur, et la générosité, des promesses "
                 "difficiles à tenir. Cela devient une force quand vous apprenez à sentir la mesure : votre ampleur "
                 "affective est alors un vrai cadeau pour votre entourage.",
                 "avant de promettre quelque chose dans un moment d’enthousiasme, laissez passer une nuit."),
    },
    ("Moon", "Saturn"): {
        "conj": ("La Lune et Saturne se mêlent : vous gardez vos sentiments pour vous et vous avez l’habitude de compter sur "
                 "vos propres forces. Peut-être a-t-il fallu grandir vite, ou la chaleur a-t-elle manqué dans l’enfance, "
                 "et vos sentiments ont appris à se cacher derrière la responsabilité. On peut compter sur vous, mais "
                 "demander de l’aide vous coûte. Cela devient une force quand vous vous permettez de ne pas toujours tenir "
                 "bon : avec les années, cette retenue devient une profonde maturité affective.",
                 "une fois par semaine, permettez-vous de demander de l’aide, pour une petite chose, à titre "
                 "d’entraînement."),
        "soft": ("Saturne soutient votre Lune : vous avez de la stabilité affective et vous savez garder votre calme dans les "
                 "situations difficiles. On vous fait confiance parce que vous ne jetez au vent ni les mots ni les "
                 "sentiments. Cette ressource vous donne de l’endurance et l’impression d’un sol ferme, surtout quand "
                 "tout s’agite autour de vous.",
                 "dans une crise, prenez le rôle de la personne qui reste calme et soutient les autres : cela vous est "
                 "naturel."),
        "hard": ("Saturne forme un angle tendu avec votre Lune : le besoin de chaleur se heurte à un « il faut » et à un « je "
                 "ne dois pas » intérieurs. Peut-être vous reposez-vous avec un sentiment de culpabilité, ou vos émotions "
                 "vous font-elles honte comme une faiblesse. La raison se trouve souvent dans une expérience précoce où il "
                 "n’y avait pas de place pour les sentiments. Cela devient une force quand vous prenez soin de vous avec "
                 "le même sérieux que de vos obligations.",
                 "inscrivez le soin de vous dans votre agenda comme une tâche obligatoire : sinon, il cédera toujours la "
                 "place au reste."),
    },
    ("Moon", "Uranus"): {
        "conj": ("La Lune et Uranus se mêlent : vos sentiments sont changeants et surprenants, et votre besoin de liberté est "
                 "très fort. Les relations étroites vous pèsent, et vous vous épanouissez là où il y a de la place pour "
                 "être vous. Le revers, ce sont les brusques changements d’humeur et l’envie de tout quitter dès que l’air "
                 "manque. Cela devient une force quand vous parlez honnêtement de votre besoin d’espace au lieu de fuir.",
                 "convenez avec vos proches d’un temps et d’un espace rien qu’à vous : vous n’aurez pas besoin de vous "
                 "échapper."),
        "soft": ("Uranus soutient votre Lune : vous vous adaptez facilement aux changements, et la nouveauté ne vous fait pas "
                 "peur. Vos sentiments sont vivants et ouverts, et l’amitié compte souvent autant que la famille. Cette "
                 "ressource vous donne de la liberté affective et de l’originalité.",
                 "quand une humeur s’installe trop longtemps, changez quelque chose à vos habitudes : la nouveauté vous "
                 "rend la légèreté."),
        "hard": ("Uranus forme un angle tendu avec votre Lune : le besoin de calme et le besoin de liberté se heurtent. Votre "
                 "humeur peut changer d’un coup, et les relations osciller entre proximité et distance. La raison, c’est "
                 "que la proximité ressemble parfois à une menace pour votre indépendance. Cela devient une force quand "
                 "vous construisez des relations où il y a à la fois de la chaleur et de l’espace.",
                 "quand l’envie vient soudain de tout changer, attendez trois jours et voyez si elle est encore là."),
    },
    ("Moon", "Neptune"): {
        "conj": ("La Lune et Neptune se mêlent : votre sensibilité est très grande, vous vous imprégnez de l’humeur des "
                 "autres et vous ressentez plus que vous ne pouvez expliquer. Vous avez une imagination riche, de la "
                 "compassion et un don créatif. Le revers, c’est qu’il est facile de se dissoudre dans les sentiments "
                 "d’autrui et de perdre ses limites. La force se montre dans la création, dans l’aide aux autres et dans "
                 "le silence, quand vous prenez soin de vous.",
                 "après des rencontres intenses, gardez un temps de solitude pour séparer vos sentiments de ceux des "
                 "autres."),
        "soft": ("Neptune soutient votre Lune : vous avez une intuition fine, de la compassion et une imagination créative. "
                 "Vous sentez les gens et vous savez les soutenir sans un mot. Cette ressource est particulièrement forte "
                 "dans l’art, la musique et l’aide aux autres.",
                 "fiez-vous à votre première impression des personnes et des situations : votre intuition se trompe "
                 "rarement."),
        "hard": ("Neptune forme un angle tendu avec votre Lune : vos sentiments peuvent être flous, et vos limites poreuses. "
                 "Peut-être portez-vous les soucis des autres, idéalisez-vous vos proches ou fuyez-vous les émotions "
                 "difficiles dans la rêverie. Cela devient une force quand vous apprenez à distinguer ce qui est à vous de "
                 "ce qui ne l’est pas : la sensibilité devient alors un don et non un poids.",
                 "quand votre humeur change soudain, demandez-vous si ce sentiment est le vôtre ou celui d’une autre "
                 "personne, et répondez honnêtement."),
    },
    ("Moon", "Pluto"): {
        "conj": ("La Lune et Pluton se mêlent : vos sentiments sont profonds, forts et souvent cachés. Vous vivez tout avec "
                 "intensité, vous vous attachez pour longtemps, et les pertes ou les trahisons laissent une marque "
                 "sensible. Le revers, c’est l’envie de contrôler vos proches pour ne plus souffrir. Cela devient une "
                 "force quand vous vous permettez de lâcher prise : la profondeur de vos sentiments peut alors vous "
                 "apaiser, et apaiser les autres.",
                 "remarquez où l’inquiétude vous pousse à contrôler vos proches, et essayez de parler plutôt de votre "
                 "peur."),
        "soft": ("Pluton soutient votre Lune : vous avez une force affective profonde et la capacité de vous relever des "
                 "épreuves les plus dures. Les sentiments difficiles ne vous effraient pas, et vous savez rester auprès de "
                 "quelqu’un en pleine crise. Cette ressource fait de vous un appui solide dans les moments les plus "
                 "sombres.",
                 "dans les situations difficiles, n’évitez pas les conversations profondes : vous les menez mieux que la "
                 "plupart."),
        "hard": ("Pluton forme un angle tendu avec votre Lune : vos sentiments peuvent être très intenses, et les relations "
                 "connaître des luttes de pouvoir, de la jalousie ou la peur de perdre. La raison se trouve souvent dans "
                 "une expérience précoce où les sentiments allaient avec la pression ou la perte. Cela devient une force "
                 "quand vous apprenez à vivre les sentiments forts sans chercher à les dompter ni à les cacher : votre "
                 "profondeur devient alors une source de renouveau.",
                 "quand les sentiments vous envahissent, nommez-les sur le papier, et décidez seulement ensuite quoi "
                 "faire."),
    },
    ("Moon", "Ascendant"): {
        "conj": ("La Lune est tout près de l’Ascendant : vos sentiments se voient aussitôt, sur votre visage et dans vos "
                 "gestes. Il y a en vous de la prévenance et de l’ouverture, et l’on perçoit vite votre chaleur. Le "
                 "revers, c’est qu’il vous est difficile de cacher votre humeur, et que l’ambiance agit beaucoup sur vous. "
                 "Cela devient une force quand vous choisissez des entourages où vous vous sentez bien.",
                 "remarquez après quels lieux et quelles personnes tout semble plus léger, et passez plus de temps avec "
                 "eux."),
        "soft": ("La Lune soutient votre Ascendant : vos sentiments et votre façon de vous présenter s’accordent. On perçoit "
                 "chez vous de la chaleur et de la sincérité, et le contact se fait facilement. Cette ressource aide dans "
                 "les métiers de contact et dans les nouvelles rencontres.",
                 "quand vous rencontrez quelqu’un, permettez-vous de montrer un peu de chaleur : c’est votre avantage "
                 "naturel."),
        "hard": ("La Lune forme un angle tendu avec votre Ascendant : ce que vous ressentez et la façon dont on vous perçoit "
                 "ne coïncident souvent pas. Peut-être avez-vous l’air calme quand c’est la tempête au-dedans, ou "
                 "l’inverse. Cela devient une force quand vous trouvez des personnes avec qui vous n’avez pas à sauver les "
                 "apparences.",
                 "ayez au moins une personne avec qui vivre sans « masque », et dites-lui de temps en temps ce que vous "
                 "ressentez."),
    },
    ("Moon", "Medium_Coeli"): {
        "conj": ("La Lune est tout près du MC : vos sentiments et votre vocation sont étroitement liés. Votre carrière touche "
                 "souvent aux personnes, au soin ou à l’éducation, et la vie publique agit nettement sur votre humeur. "
                 "Cela devient une force quand vous choisissez un travail qui vous nourrit affectivement.",
                 "cherchez dans votre travail des tâches où vous voyez que votre attention aide quelqu’un."),
        "soft": ("La Lune soutient votre MC : il y a une « porte ouverte » entre vos sentiments et votre carrière. Votre "
                 "humeur réagit finement à la reconnaissance professionnelle, et votre intuition vous souffle souvent les "
                 "bons pas. Il vous est plus facile qu’à beaucoup de concilier le travail et la vie personnelle. Un angle "
                 "harmonieux offre une possibilité, mais n’agit pas tout seul : il s’active quand vous écoutez "
                 "consciemment cet indice.",
                 "prenez votre humeur comme une boussole professionnelle : la fatigue et l’irritation au travail sont un "
                 "indice, pas une faiblesse ; fixez-vous des buts qui vous nourrissent aussi affectivement."),
        "hard": ("La Lune forme un angle tendu avec votre MC : la maison et le travail se disputent votre temps et votre "
                 "énergie. Peut-être culpabilisez-vous tantôt envers votre famille, tantôt envers votre travail. Cela "
                 "devient une force quand vous construisez l’équilibre consciemment, au lieu d’attendre qu’il s’installe "
                 "de lui-même.",
                 "séparez nettement le temps du travail et celui de la maison : gardez au moins quelques soirées par "
                 "semaine sans travail."),
    },
    ("Moon", "Mean_North_Lunar_Node"): {
        "conj": ("La Lune est tout près du Nœud Nord : votre croissance est liée aux sentiments et au soin. Vous grandissez "
                 "quand vous vous permettez de ressentir et de prendre soin des autres, et pas seulement d’agir. Cela "
                 "devient une force quand vous vous fiez à votre instinct affectif.",
                 "fiez-vous à vos sentiments comme à des panneaux sur la route : ils vous mènent dans la bonne direction."),
        "soft": ("La Lune soutient le Nœud Nord : vos sentiments vous aident à avancer dans la direction de votre croissance. "
                 "Vous sentez où il vaut la peine de grandir, et les changements viennent plus facilement quand vous vous "
                 "écoutez.",
                 "remarquez quelles nouveautés vous réchauffent au-dedans : c’est le signe que vous êtes sur votre "
                 "chemin."),
        "hard": ("La Lune forme un angle tendu avec les nœuds lunaires : les habitudes affectives vous tirent en arrière, "
                 "alors que la croissance demande du nouveau. Peut-être les rôles familiers sont-ils plus confortables, "
                 "même s’ils ne vous nourrissent plus. Cela devient une force quand vous sortez peu à peu de ce confort.",
                 "chaque mois, faites une chose affectivement inhabituelle : dites ce que d’ordinaire vous tairiez."),
    },
    ("Moon", "Chiron"): {
        "conj": ("La Lune et Chiron se mêlent : vos sentiments portent une douleur ancienne ; peut-être que, dans l’enfance, "
                 "la chaleur, le soin ou la sécurité ont manqué. Le rejet vous touche beaucoup, et avoir besoin de "
                 "quelqu’un fait parfois peur. En même temps, cette expérience vous permet de sentir finement la douleur "
                 "d’autrui et de savoir comment soutenir. Cela devient une force quand vous prenez soin de vous comme vous "
                 "aimeriez qu’on le fasse.",
                 "chaque jour, faites une petite chose pour prendre soin de vous, comme pour un être cher."),
        "soft": ("Chiron soutient votre Lune : vous savez accompagner et comprendre la douleur des autres, parce que vous la "
                 "connaissez d’expérience. On se sent en sécurité près de vous et l’on vient y chercher du soutien.",
                 "n’ayez pas peur de soutenir les autres, et n’oubliez pas que vous avez, vous aussi, besoin d’attention."),
        "hard": ("Chiron forme un angle tendu avec votre Lune : une douleur ancienne touche vos sentiments. Peut-être les "
                 "moments de proximité apportent-ils de l’inquiétude ou la peur du rejet, et demander de l’attention vous "
                 "est-il difficile. Cela devient une force quand vous reconnaissez cette douleur et vous permettez de "
                 "recevoir du soutien.",
                 "quand la peur du rejet apparaît, rappelez-vous que c’est un sentiment ancien, et comparez-le à la réalité "
                 "d’aujourd’hui."),
    },
    ("Moon", "Mean_Lilith"): {
        "conj": ("La Lune et Lilith se mêlent : il y a dans vos sentiments une force et une passion qui paraissent parfois "
                 "« de trop ». Peut-être vous a-t-on appris à cacher les émotions ou les désirs forts. Cela devient une "
                 "force quand vous acceptez toute la gamme de vos sentiments.",
                 "permettez-vous de ressentir des émotions fortes sans honte, et cherchez des façons sûres de les "
                 "exprimer."),
        "soft": ("Lilith soutient votre Lune : vous regardez honnêtement vos sentiments et vos désirs, et la profondeur ne "
                 "vous effraie pas. Cela vous donne une liberté intérieure.",
                 "fiez-vous à vos vrais désirs : ils montrent ce dont vous avez besoin."),
        "hard": ("Lilith forme un angle tendu avec votre Lune : le besoin de calme se heurte à des désirs cachés. Peut-être "
                 "certains de vos sentiments vous font-ils honte. Cela devient une force quand vous les reconnaissez "
                 "honnêtement, ne serait-ce que pour vous.",
                 "tenez un journal des sentiments que vous avez honte de montrer : ce qui porte un nom perd de son "
                 "pouvoir."),
    },
})

PAIR_DEEP.update({
    ("Mercury", "Ascendant"): {
        "conj": ("Mercure est tout près de votre Ascendant : on se souvient de vous pour ce que vous dites et pour votre "
                 "façon de penser. Il y a en vous de la vivacité et de la curiosité, vous engagez facilement la "
                 "conversation et vous donnez souvent l’impression d’un esprit rapide et aigu. Le revers, c’est la "
                 "nervosité et l’habitude de parler pour remplir un silence. Cela devient une force quand vous faites "
                 "exprès de vos mots votre carte de visite.",
                 "quand vous faites connaissance, posez des questions et écoutez les réponses : c’est votre meilleure façon "
                 "de marquer."),
        "soft": ("Mercure soutient votre Ascendant : parler aux gens et trouver un terrain d’entente vous vient facilement. "
                 "Vous savez convaincre, vous vous repérez vite dans une conversation et vous expliquez simplement ce qui "
                 "est compliqué.",
                 "profitez de votre don d’expliquer : prenez la parole, enseignez, écrivez."),
        "hard": ("Mercure forme un angle tendu avec votre Ascendant : ce que vous pensez et la façon dont on vous voit ne "
                 "coïncident pas toujours. Peut-être comprend-on parfois vos mots autrement que vous ne les avez dits. "
                 "Cela devient une force quand vous prenez l’habitude de vérifier ce qui a été entendu.",
                 "dans les conversations importantes, demandez ce qu’on a compris, et précisez si nécessaire."),
    },
    ("Venus", "Ascendant"): {
        "conj": ("Vénus est tout près de votre Ascendant : vous avez du charme, du goût et un abord agréable. On vient vers "
                 "vous parce qu’à vos côtés tout paraît plus beau et plus facile. Le revers, c’est que le désir de plaire "
                 "peut recouvrir votre propre avis. Cela devient une force quand votre attrait va de pair avec la "
                 "sincérité.",
                 "quand vous voulez plaire, vérifiez que vous dites ce que vous pensez vraiment."),
        "soft": ("Vénus soutient votre Ascendant : vous faites facilement une impression agréable et vous savez vous entendre "
                 "avec les gens. Votre tact et votre goût ouvrent des portes dans les relations comme au travail.",
                 "utilisez votre diplomatie dans les négociations : c’est votre point fort."),
        "hard": ("Vénus forme un angle tendu avec votre Ascendant : une tension s’accumule entre l’envie de plaire et celle "
                 "de rester vous-même. Peut-être vous adaptez-vous aux autres plus que vous ne le voudriez. Cela devient "
                 "une force quand vous vous permettez de plaire à votre façon.",
                 "remarquez quand vous changez d’attitude pour plaire, et demandez-vous si vous le voulez vraiment."),
    },
    ("Mars", "Ascendant"): {
        "conj": ("Mars est tout près de votre Ascendant : vous dégagez de l’énergie et de la décision. Agir vous est naturel, "
                 "hésiter vous coûte. Le revers, c’est une brusquerie et une hâte que d’autres peuvent prendre pour de "
                 "l’agressivité. Cela devient une force quand votre énergie vise un but.",
                 "avant de réagir dans une situation tendue, inspirez puis expirez : votre énergie touchera juste."),
        "soft": ("Mars soutient votre Ascendant : vous dégagez de l’assurance et du dynamisme, et l’initiative ne vous fait "
                 "pas peur. On voit en vous quelqu’un qui agit et sur qui l’on peut compter.",
                 "prenez l’initiative dans les nouveaux projets : cela vous est naturel."),
        "hard": ("Mars forme un angle tendu avec votre Ascendant : votre énergie et votre façon de vous présenter se "
                 "heurtent. Peut-être vous croit-on plus de brusquerie que vous n’en avez, ou gardez-vous la colère jusqu’à ce "
                 "qu’elle éclate. Cela devient une force quand vous apprenez à dire votre désaccord calmement et à temps.",
                 "dites votre désaccord tout de suite et calmement, sans attendre que l’irritation s’accumule."),
    },
    ("Jupiter", "Ascendant"): {
        "conj": ("Jupiter est tout près de votre Ascendant : vous dégagez de l’ouverture, de l’optimisme et de la générosité. "
                 "Près de vous le monde paraît plus vaste, et l’on vous fait volontiers confiance. Le revers, c’est une "
                 "tendance à prendre trop sur vous. Cela devient une force quand votre optimisme a un sol réel où se "
                 "poser.",
                 "avant de promettre, vérifiez que vous en avez vraiment le temps."),
        "soft": ("Jupiter soutient votre Ascendant : on vous trouve facilement sympathique, et les circonstances tournent "
                 "souvent en votre faveur. Votre optimisme attire les occasions.",
                 "partagez votre optimisme avec les personnes qui travaillent avec vous : il les inspire."),
        "hard": ("Jupiter forme un angle tendu avec votre Ascendant : votre grande vision et ce qui est vraiment possible ne "
                 "coïncident pas toujours. Peut-être promettez-vous plus que vous ne pouvez tenir, ou surestimez-vous vos "
                 "forces. La force vient ici avec la mesure.",
                 "découpez les grands projets en petits pas, et ne promettez que le premier."),
    },
    ("Saturn", "Ascendant"): {
        "conj": ("Saturne est tout près de votre Ascendant : vous dégagez du sérieux, de la réserve et de la fiabilité. "
                 "Peut-être a-t-il fallu prendre des responsabilités très tôt. Le revers, c’est qu’on peut vous croire "
                 "plus de froideur que vous n’en avez. La force grandit avec les années : la maturité devient votre carte "
                 "de visite.",
                 "permettez-vous de sourire plus souvent : il y a de la chaleur derrière votre sérieux, et les autres "
                 "seront heureux de la voir."),
        "soft": ("Saturne soutient votre Ascendant : vous dégagez de la fiabilité et de la maturité, on voit qu’on peut "
                 "compter sur vous. Cela ouvre des portes au travail et partout où il y a des responsabilités.",
                 "acceptez les rôles de responsabilité : on vous les confie pour de bonnes raisons."),
        "hard": ("Saturne forme un angle tendu avec votre Ascendant : une tension s’accumule entre l’envie de vous montrer et "
                 "vos limites intérieures. Peut-être doutez-vous de vous quand il faut être au centre de l’attention. Cela "
                 "devient une force quand vous reconnaissez ce doute et faites quand même le pas.",
                 "quand vous doutez, rappelez-vous une fois où vous avez réussi, et agissez à partir de cette "
                 "expérience."),
    },
    ("Uranus", "Ascendant"): {
        "conj": ("Uranus est tout près de votre Ascendant : vous dégagez de l’originalité et de l’indépendance. Il est "
                 "difficile de prévoir ce que vous ferez, et c’est justement ce qui intrigue. Le revers, c’est que les "
                 "autres peuvent avoir du mal à suivre vos changements. Cela devient une force quand votre différence est "
                 "un cadeau pour autrui.",
                 "n’expliquez pas votre différence, mais veillez à ce que vos proches comprennent vos changements."),
        "soft": ("Uranus soutient votre Ascendant : il vous est facile d’être vous-même, même de façon peu commune. On "
                 "apprécie votre regard neuf et votre goût du changement.",
                 "proposez des solutions inattendues : cela vous est naturel."),
        "hard": ("Uranus forme un angle tendu avec votre Ascendant : le besoin de liberté se heurte à votre façon de vous "
                 "présenter. Peut-être changez-vous brusquement de projets ou d’attitude. Cela devient une force quand "
                 "vous gardez consciemment une place à la liberté.",
                 "prévoyez des moments où vous agissez en toute indépendance : vous n’aurez pas besoin de vous échapper "
                 "d’un coup."),
    },
    ("Neptune", "Ascendant"): {
        "conj": ("Neptune est tout près de votre Ascendant : vous dégagez de la douceur, un air rêveur et un peu de mystère. "
                 "On projette facilement ses rêves sur vous. Le revers, c’est qu’il vous est parfois difficile de vous "
                 "faire comprendre et de tenir vos limites. La force se montre dans la création et dans la compassion.",
                 "dites clairement ce que vous voulez : il y aura moins de malentendus."),
        "soft": ("Neptune soutient votre Ascendant : vous avez de la sensibilité, vous percevez finement les gens et vous "
                 "savez créer une atmosphère. C’est particulièrement précieux dans l’art et dans l’aide aux autres.",
                 "utilisez votre intuition dans vos échanges : vous sentez les gens mieux que vous ne le croyez."),
        "hard": ("Neptune forme un angle tendu avec votre Ascendant : les limites entre vous et le monde sont floues. "
                 "Peut-être vous prend-on pour quelqu’un que vous n’êtes pas, ou vous perdez-vous facilement dans les "
                 "attentes des autres. Cela devient une force quand vous protégez vos limites.",
                 "avant une rencontre importante, rappelez-vous ce que vous voulez, vous."),
    },
    ("Pluto", "Ascendant"): {
        "conj": ("Pluton est tout près de votre Ascendant : vous dégagez de la force et de la profondeur, avec un regard "
                 "magnétique. On sent votre force avant que vous ayez dit un mot. Le revers, c’est qu’on peut vous trouver "
                 "difficile d’accès, et même en avoir un peu peur. Cela devient une force quand vous utilisez cette puissance pour aider les "
                 "autres à changer.",
                 "quand vous rencontrez quelqu’un, montrez un peu de chaleur : on fait plus facilement confiance à une "
                 "force qui vient avec douceur."),
        "soft": ("Pluton soutient votre Ascendant : vous donnez l’impression de savoir ce que vous voulez et de pouvoir "
                 "changer en profondeur. On vous fait confiance dans une crise.",
                 "prenez des rôles qui demandent de la résistance dans les situations difficiles."),
        "hard": ("Pluton forme un angle tendu avec votre Ascendant : une tension s’accumule entre votre façon de vous "
                 "présenter et votre force la plus profonde. Peut-être luttez-vous pour le contrôle dans les relations, ou "
                 "sentez-vous la pression des autres. Cela devient une force quand vous apprenez à relâcher le contrôle.",
                 "dans un conflit, demandez-vous s’il faut vraiment gagner, ou s’il suffit qu’on vous entende."),
    },
    ("Ascendant", "Medium_Coeli"): {
        "conj": ("L’Ascendant et le MC sont réunis : votre façon de vous présenter et votre vocation ne font presque qu’un. On "
                 "vous remarque surtout à travers votre travail, et votre personnalité devient une part de votre image "
                 "professionnelle : on retient la personne, pas le poste. Le revers, c’est que le travail peut prendre "
                 "trop de vous, et que la frontière entre « moi » et « mon rôle » s’efface. Cela devient une force quand "
                 "vous bâtissez consciemment votre carrière autour de votre façon naturelle d’être, au lieu de vous "
                 "ajuster aux attentes.",
                 "voyez votre personnalité comme une ressource professionnelle, mais gardez du temps et de l’espace où vous "
                 "ne jouez aucun rôle."),
        "soft": ("Votre façon d’être avec les gens aide naturellement votre carrière. Votre style (la première impression "
                 "comme la manière de communiquer) ouvre des portes professionnelles : on vous associe volontiers à des "
                 "projets, on vous recommande, on vous invite là où votre présence compte. Il n’y a pas d’abîme entre "
                 "votre côté privé et votre côté public ; au travail, vous n’avez donc pas à jouer quelqu’un d’autre. "
                 "Cette ressource agit le mieux quand vous choisissez consciemment une activité où votre façon naturelle "
                 "d’être a sa place et sa valeur.",
                 "pour chercher un emploi ou de nouveaux projets, appuyez-vous sur vos contacts et sur les rencontres de "
                 "visu : c’est en personne que vous convainquez le mieux."),
        "hard": ("Votre style personnel et votre rôle professionnel ne coïncident pas toujours. Peut-être faut-il montrer au "
                 "travail plus de retenue, d’audace ou de formalité qu’il ne vous est naturel, et chez vous, c’est comme "
                 "si vous quittiez un costume. Cela peut fatiguer et donner l’impression qu’on ne voit qu’un seul côté de "
                 "vous. Cela devient une force quand vous cherchez un métier où rester vous-même, et que vous remplissez "
                 "peu à peu votre rôle de traits qui sont les vôtres.",
                 "remarquez où vous jouez un rôle au travail et, chaque semaine, ajoutez-y un trait qui soit vraiment à "
                 "vous."),
    },
    ("Ascendant", "Mean_North_Lunar_Node"): {
        "conj": ("Le Nœud Nord est tout près de votre Ascendant : votre croissance est liée à la façon dont vous vous montrez. "
                 "Vous grandissez quand vous vous permettez d’être en vue et d’agir en votre nom.",
                 "chaque mois, prenez une initiative dont vous tenez les rênes."),
        "soft": ("Le Nœud Nord est en harmonie avec votre Ascendant : la croissance vient plus facilement quand vous montrez "
                 "simplement qui vous êtes. Les occasions nouvelles arrivent souvent par les personnes que vous "
                 "rencontrez.",
                 "faites de nouvelles connaissances : c’est souvent par elles que viennent vos occasions."),
        "hard": ("Les nœuds lunaires forment un angle tendu avec votre Ascendant : vos façons habituelles d’agir et une "
                 "nouvelle direction de croissance s’accordent mal. Cela devient une force quand vous essayez des rôles "
                 "nouveaux.",
                 "dans les nouveaux groupes, essayez d’agir un peu autrement que d’habitude."),
    },
    ("Ascendant", "Chiron"): {
        "conj": ("Chiron est tout près de votre Ascendant : votre vulnérabilité se trouve dans la façon dont vous vous montrez. "
                 "Peut-être a-t-on critiqué, dans votre enfance, votre allure ou votre façon d’être, et cela a laissé une "
                 "marque. C’est bien pour cela que vous sentez si finement le malaise des autres. Cela devient une force "
                 "quand l’honnêteté sur vos points faibles vous rapproche des gens.",
                 "dans un cercle sûr, permettez-vous de montrer qu’il vous arrive d’être mal à l’aise : cela rapproche."),
        "soft": ("Chiron soutient votre Ascendant : on sent chez vous de la compréhension, et l’on vient souvent y chercher "
                 "du soutien. Votre expérience de la vulnérabilité vous rend capable d’une attention vraie aux autres.",
                 "ne refusez pas le rôle de soutien : vous avez un don pour cela."),
        "hard": ("Un angle tendu signifie que cette vulnérabilité et votre « porte d’entrée » s’accrochent encore et encore. "
                 "Dès qu’une situation touche le thème sensible de Chiron, les défenses de votre façon d’être se "
                 "renforcent : vous vous fermez, vous répondez sèchement ou vous surveillez trop le jugement des autres. "
                 "De l’extérieur, cela peut passer pour de la force ou du sang-froid ; au-dedans, c’est une façon "
                 "d’empêcher qu’on touche à la vieille blessure. C’est justement là qu’est votre chance. Quand vous "
                 "remarquez le moment où vos défenses se dressent et que vous vous demandez honnêtement « M’attaque-t-on "
                 "vraiment, ou a-t-on seulement touché quelque chose d’ancien ? », la réaction devient un choix. Et votre "
                 "expérience de cette douleur, vécue consciemment, vous permet de soutenir avec douceur les autres là où "
                 "ils ont honte qu’on les voie.",
                 "quand vient une forte envie de vous fermer ou de rendre le coup, marquez une pause et nommez pour vous le "
                 "sentiment ancien qui vient d’être touché."),
    },
    ("Ascendant", "Mean_Lilith"): {
        "conj": ("Lilith est tout près de votre Ascendant : vous dégagez une force particulière, un peu dérangeante. On sent "
                 "chez vous de l’indépendance et de la passion.",
                 "acceptez votre force comme une part de vous, et n’essayez pas d’être « facile à vivre » à tout prix."),
        "soft": ("Lilith est en harmonie avec votre Ascendant : vous savez montrer votre force avec naturel, sans conflit.",
                 "fiez-vous à vos désirs dans votre façon de vous présenter."),
        "hard": ("Lilith forme un angle tendu avec votre Ascendant : une tension s’accumule entre vos désirs cachés et votre "
                 "attitude. Peut-être craignez-vous qu’on vous trouve « de trop ». Cela devient une force quand vous "
                 "acceptez cette part de vous.",
                 "dans un cercle sûr, permettez-vous de montrer davantage de votre force."),
    },
})
