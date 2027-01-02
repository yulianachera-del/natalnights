"""Textes français de «Головне: Сонце, Місяць і асцендент» (étape 4 de la version française, 01.01.2027).

Les mêmes tables que texts_big3.py / texts_big3_es.py, avec les mêmes clés, écrites pour qui lit en français (« vous »,
guillemets « … », sans accord de genre sur la personne qui lit), pas traduites mot à mot. Montage : fr_big3.py. La
légende de l’image (deuxième élément de *_ART) s’affiche sous le texte ; le dessin se cherche par la légende
ukrainienne de même clé (emblems.picture_for).
"""

TITLE = "L’essentiel : Soleil, Lune et Ascendant"
INTRO = ("Imaginez ces trois points comme trois voix d’une même mélodie : le Soleil est ce qui vous anime, la Lune ce qui "
         "vous apaise, et l’Ascendant la façon dont vous allez à la rencontre du monde.")
STEPS_TITLE = "Ce qui aide :"

# --- Soleil en signe : (texte, image) -------------------------------------------------------------------------------
SUN_ART = {
    "Ari": ("Votre force vitale est comme la première étincelle d’un feu de printemps : elle prend dès que se présentent "
            "un défi, un projet neuf ou l’occasion d’aller là où personne n’est encore allé. Le courage ne vous coûte "
            "pas d’effort, c’est votre état naturel, et c’est en mouvement que vous rechargez le mieux vos forces. "
            "L’impatience vient souvent quand on vous empêche de faire à votre manière ; dès que vous trouvez ce qui "
            "mérite cette chaleur, vous entraînez aussi les autres.", "La première étincelle d’un feu de printemps."),
    "Tau": ("Votre force ressemble à un vieux verger : il pousse sans hâte, et donne des fruits chaque année. Vous "
            "construisez pour durer et vous savez goûter les choses simples : la saveur du pain, le soleil tiède sur la "
            "peau, la beauté qu’on peut toucher. Quand tout s’accélère autour de vous, rappelez-vous que votre rythme "
            "n’est pas un défaut. C’est la racine qui vous tient debout dans la tempête.",
            "Un verger qui donne des fruits chaque année."),
    "Gem": ("Votre force vitale est comme une brise qui tourne les pages d’un livre : elle s’éveille avec une idée neuve, "
            "une question inattendue, une conversation animée. Même un jour gris, une rencontre intéressante peut vous "
            "rendre le goût de vivre. Vous voyez le monde sous plusieurs angles à la fois, et c’est votre don ; pour que "
            "la brise ne disperse pas l’essentiel, arrêtez-vous de temps en temps et demandez-vous laquelle de toutes ces "
            "choses est vraiment la vôtre.", "Une brise qui tourne les pages."),
    "Can": ("Votre force vitale est comme une lumière à la fenêtre de la maison familiale : elle réchauffe ceux que vous "
            "aimez et leur montre le chemin du retour. Vos proches, les histoires de famille, le sentiment de savoir d’où "
            "vous venez vous donnent de la force, et prendre soin des autres vous est aussi naturel que respirer. "
            "Regardez simplement s’il y a aussi une place pour vous près de cette lumière : votre sensibilité devient "
            "une force quand quelqu’un prend soin d’elle aussi.", "Une lumière à la fenêtre de la maison."),
    "Leo": ("Briller vous est naturel, comme au soleil de midi : créer, partager votre chaleur, exister pleinement. Un "
            "cœur généreux est votre plus grand trésor, et l’on s’en approche comme on s’approche d’une source de "
            "chaleur. Vous vivez le plus intensément quand vous agissez par élan et non pour les applaudissements, et "
            "c’est justement là que la reconnaissance vient d’elle-même.", "Le soleil au plus haut du ciel."),
    "Vir": ("Votre force ressemble aux mains d’un artisan qui ajuste de petites pièces dans un mécanisme précis. Vous "
            "remarquez ce que les autres laissent passer, ce qu’on peut améliorer, ranger ou rendre plus utile, et c’est "
            "votre talent discret. Parfois ce regard attentif se retourne contre vous avec trop de sévérité ; gardez "
            "donc, à côté de la liste de ce qui pourrait être mieux, celle de ce qui est déjà réussi.",
            "Les mains d’un artisan sur un mécanisme fin."),
    "Lib": ("Votre force vitale est comme une balance qui cherche l’équilibre dans un monde toujours en mouvement. "
            "L’harmonie, la justice et la beauté comptent pour vous, et vous savez voir les deux côtés d’une histoire : "
            "vous jetez des ponts entre des personnes qui semblaient incapables de s’entendre. L’équilibre commence "
            "pourtant par vous : voyez si votre propre voix ne se perd pas dans le désir de paix, car vous avez, vous "
            "aussi, le droit de vouloir quelque chose.", "Une balance qui cherche l’équilibre."),
    "Sco": ("Votre force vitale ne brûle pas en surface, elle couve au fond, comme des braises sous la cendre : on ne les "
            "voit pas tout de suite, et elles ne s’éteignent pas. Les demi-vérités ne vous suffisent pas ; vous avez de "
            "la loyauté, de la volonté et une capacité rare à sortir d’une crise avec plus de force qu’en y entrant. "
            "Cette profondeur devient une ressource pour vous et pour les autres, surtout quand vous avez près de vous "
            "des personnes à qui montrer votre puissance comme votre vulnérabilité.", "Des braises sous la cendre."),
    "Sag": ("Votre force vitale est comme une flèche lancée vers un horizon lointain : il lui faut de l’espace, du "
            "mouvement et du sens. Vous revivez quand vous apprenez, voyagez ou poursuivez une grande idée qui vaut le "
            "chemin, et votre optimisme est contagieux. Il est bon de ramener parfois le regard de l’horizon à vos pas : "
            "le sens n’habite pas seulement au loin, il est aussi dans ce que vous faites chaque jour.",
            "Une flèche qui vole vers l’horizon."),
    "Cap": ("Votre force est comme un sentier qui monte avec obstination vers un sommet : pas à pas, sans se presser, et "
            "sans s’arrêter non plus. Vous savez vous fixer un but et y travailler avec patience, et avec les années votre "
            "sens des responsabilités et votre constance font de vous quelqu’un sur qui l’on s’appuie. Rappelez-vous "
            "seulement que votre valeur ne se mesure pas aux sommets atteints : les pauses, le repos et le plaisir de la "
            "montée font aussi partie du chemin.", "Un sentier vers le sommet d’une montagne."),
    "Aqu": ("Votre force vitale est comme une étoile qui brille un peu à l’écart de sa constellation, et c’est bien pour "
            "cela qu’on la voit de loin. Vous pensez par vous-même, vous regardez vers l’avenir, et vous tenez à la "
            "liberté, aux idées et aux personnes avec qui inventer du neuf. Votre différence n’est pas une erreur, c’est "
            "un don ; vous respirez mieux parmi des esprits proches qui ne vous demandent pas de ressembler à tout le "
            "monde.", "Une étoile à l’écart de sa constellation."),
    "Pis": ("Votre force vitale est comme un clair de lune sur l’eau : douce, changeante, de ces choses qu’on voudrait "
            "toucher. Vous percevez le monde avec imagination et compassion, vous captez facilement les ambiances et vous "
            "entrez sans le vouloir dans les sentiments des autres ; ce don s’ouvre dans la création, dans l’aide "
            "apportée à autrui et dans la quête spirituelle. Pour ne pas vous perdre dans les vagues des autres, il vous "
            "faut des moments de silence et un moyen de distinguer vos sentiments de ceux qui viennent du dehors.",
            "Un chemin de lune sur l’eau."),
}

# --- Lune en signe --------------------------------------------------------------------------------------------------
MOON_ART = {
    "Ari": ("Vos sentiments s’enflamment comme une allumette qu’on craque : vite et fort, et ils s’apaisent aussi vite. "
            "Vous allez mieux dès que vous pouvez agir : sortir marcher, régler le problème, dire franchement ce que vous "
            "pensez. La colère et l’impatience sont aussi des sentiments à vous, et il n’y a pas à en rougir ; "
            "l’important est de leur trouver une issue qui ne blesse personne.", "Une allumette qui s’enflamme."),
    "Tau": ("Vos sentiments cherchent un sol ferme, comme un arbre cherche la terre où prendre racine. Le calme vous "
            "revient par le corps : un bon repas, une vraie nuit de sommeil, une promenade au parc, le rythme familier de "
            "la journée. Les changements se vivent mieux quand quelque chose, à côté de vous, reste stable : votre tasse "
            "préférée, un chemin connu, une personne sur qui compter.", "Un arbre tenu par ses racines."),
    "Gem": ("Vos sentiments vivent dans les mots comme les oiseaux vivent dans l’air : il leur faut de l’espace et du "
            "mouvement. Tout s’allège dès qu’une émotion peut se nommer, s’écrire ou se raconter à quelqu’un. De temps en "
            "temps, il vaut pourtant la peine de replier les ailes et de rester un peu plus longtemps avec un sentiment : "
            "derrière la première pensée légère se cache souvent une vérité plus profonde et plus discrète.",
            "Des oiseaux qui s’appellent dans l’air."),
    "Can": ("Vos sentiments sont profonds comme la marée et suivent les mêmes rythmes invisibles : tantôt ils montent, "
            "tantôt ils se retirent. Votre maison et vos proches comptent énormément, et ce qui vous rassure, c’est le "
            "soin : celui que vous donnez et celui que vous recevez. Rappelez-vous que votre propre besoin de chaleur "
            "compte autant que celui des personnes dont vous prenez soin.", "La marée."),
    "Leo": ("Vos sentiments brûlent comme un feu de cheminée : ils réchauffent, et ils ont besoin que quelqu’un, assis "
            "tout près, le remarque. Il vous importe de sentir qu’on vous apprécie, et l’indifférence fait plus mal "
            "qu’une dispute ouverte. Une part de la reconnaissance que vous attendez des autres, vous pouvez vous la "
            "donner : félicitez-vous, fêtez une petite réussite sans attendre les applaudissements.",
            "Un feu de cheminée."),
    "Vir": ("Vos sentiments se déposent comme l’eau dans un verre propre : quand tout est à sa place et que la suite est "
            "claire. L’inquiétude se calme souvent avec une tâche précise : ranger, faire un plan, aider quelqu’un. "
            "Repérez le moment où l’attention au détail tourne à l’autocritique : ce qu’il vous faut alors, c’est de la "
            "douceur, et non une ligne de plus sur la liste.", "De l’eau dans un verre propre."),
    "Lib": ("Vos sentiments sont comme un lac paisible : par temps calme le ciel s’y reflète, et chaque dispute y lève "
            "des vagues. Il vous faut de l’harmonie, un cadre agréable et, à vos côtés, quelqu’un avec qui vous vous "
            "sentez à l’aise. Rappelez-vous que dire honnêtement ce qui vous contrarie mène aussi à l’harmonie : une paix "
            "où l’on tait l’essentiel ne dure pas longtemps.", "Un lac paisible qui reflète le ciel."),
    "Sco": ("Vos sentiments coulent en profondeur, comme une rivière souterraine : en surface tout est calme, et dessous "
            "le courant est fort. Vous les confiez rarement au premier venu, et il vous faut une confiance sans "
            "demi-vérités ni non-dits. Cette profondeur a un pouvoir apaisant, pour vous comme pour votre entourage, "
            "surtout quand vous vous permettez de la partager avec ceux qui le méritent.", "Une rivière souterraine."),
    "Sag": ("Vos sentiments sont comme le vent dans les voiles : il leur faut de l’espace et l’impression que quelque "
            "chose de bon attend plus loin. Les voyages, les découvertes, un livre passionnant ou une conversation sur de "
            "grandes idées vous remontent le moral. Il est utile de voir quels sentiments vous fuyez parfois dans les "
            "projets d’avenir : eux aussi demandent qu’on les écoute, ici et maintenant.", "Le vent dans les voiles."),
    "Cap": ("Vos sentiments sont comme une source de montagne sous la glace : au-dessus, la retenue et le silence ; "
            "dessous, une eau vive. Vous avez l’habitude de compter sur vos propres forces, et vous trouvez l’apaisement "
            "dans l’ordre, dans un plan et dans la satisfaction d’y être arrivé. Permettez-vous de ne pas toujours tenir "
            "bon : demander de l’aide est un signe de maturité, pas de faiblesse.", "Une source sous la glace."),
    "Aqu": ("Vos sentiments sont comme un ciel que vous étudiez au télescope : vous les regardez d’un peu loin, avec une "
            "curiosité de chercheur. Il vous faut votre espace, et vous vous sentez mieux parmi des amis proches d’esprit, "
            "à qui l’on n’a pas besoin d’expliquer l’évidence. Derrière cette distance vivent aussi des sentiments "
            "chaleureux et importants, et il vaut la peine de les laisser approcher de temps en temps.",
            "Le ciel dans un télescope."),
    "Pis": ("Vos sentiments sont comme la brume sur une rivière : doux, sans bords nets, ils s’imprègnent facilement de "
            "l’humeur des personnes qui vous entourent. Vous retrouvez vos forces dans la solitude : avec la musique, "
            "l’eau, le sommeil, la rêverie. Les limites qui protègent votre tendresse ne sont pas de la froideur, c’est "
            "une façon de prendre soin de vous : elles vous reposent des émotions des autres et vous laissent entendre "
            "les vôtres.", "La brume sur une rivière."),
}

# --- Ascendant en signe ---------------------------------------------------------------------------------------------
ASC_ART = {
    "Ari": ("Vous entrez dans le monde comme un orage de printemps : vite, franchement, en ouvrant grand les portes. On "
            "sent chez vous une envie constante d’agir, et la vie vous demande souvent de passer en premier : dans un "
            "projet, dans une discussion, dans ce qui est nouveau. Il vaut juste la peine de voir quand l’élan naît d’un "
            "vrai désir, et quand il vient de la simple habitude de ne pas attendre.", "Un orage de printemps."),
    "Tau": ("Vous entrez dans une pièce comme l’ombre d’un grand arbre un jour de chaleur : près de vous, tout devient "
            "aussitôt plus calme et plus confortable. On voit en vous une personne fiable, qui ne se presse pas et ne "
            "parle pas à la légère. Votre rythme n’est pas un obstacle mais une ressource : c’est lui qui fait sentir aux "
            "autres qu’ils peuvent s’appuyer sur vous.", "L’ombre d’un grand arbre en plein été."),
    "Gem": ("Vous entrez dans le monde comme un air frais par une fenêtre ouverte : avec vivacité, un sourire et une "
            "question toute prête. On se souvient de vous pour la conversation, et votre curiosité pour ce qui vous "
            "entoure rend l’échange facile dès la première minute. Il est intéressant de voir ce qui se passe en vous "
            "quand le silence se fait : là aussi, il y a quelque chose à écouter.", "Un air frais par la fenêtre ouverte."),
    "Can": ("Vous entrez dans le monde comme un coquillage qui ne s’ouvre qu’en eau calme : en douceur, avec attention, "
            "après avoir bien regardé autour de vous. On perçoit votre prévenance et votre chaleur avant même que vous "
            "vous livriez. Cette prudence protège votre sensibilité, et il est bon d’avoir près de vous des personnes "
            "avec qui quitter votre coquille sans crainte.", "Un coquillage qui s’ouvre en eau calme."),
    "Leo": ("Vous entrez dans une pièce comme un rayon de soleil à travers un rideau : on vous remarque aussitôt, et il "
            "fait plus chaud près de vous. On perçoit votre assurance, votre générosité et votre dignité naturelle. "
            "Rappelez-vous seulement que vous n’avez pas à briller tout le temps : on tient à vous aussi les jours calmes "
            "et nuageux.", "Un rayon de soleil à travers un rideau."),
    "Vir": ("Vous entrez dans le monde sans bruit et avec calme, comme un jardinier attentif qui voit tout de suite où il "
            "faut un coup de main. On perçoit votre fiabilité et votre envie d’aider, et l’on peut vraiment compter sur "
            "vous. Rappelez-vous seulement que votre valeur ne se mesure pas à votre utilité : on peut vous aimer "
            "simplement pour la personne que vous êtes.", "Un jardinier attentif."),
    "Lib": ("Vous entrez dans une pièce comme une mélodie douce : avec délicatesse, chaleur, tact et goût. Autour de "
            "vous, on retrouve son équilibre, et les disputes semblent s’éteindre d’elles-mêmes. Écoutez seulement aussi "
            "ce que vous voulez, vous, et pas uniquement ce qui arrange tous les autres.", "Une mélodie douce."),
    "Sco": ("Vous entrez dans une pièce comme une eau calme et profonde : la surface est tranquille, le courant est "
            "dessous. On sent votre force avant que vous ayez dit un mot, souvent sans savoir l’expliquer. La réserve est "
            "votre bouclier, et la confiance est la clé avec laquelle vous ouvrez la porte à vos liens les plus "
            "précieux.", "Une eau calme et profonde."),
    "Sag": ("Vous entrez dans le monde comme un voyageur, sac au dos : avec franchise, avec gaieté, avec une histoire "
            "toute prête à raconter. Vous dites ce que vous pensez, vous aimez l’espace, et près de vous le monde paraît "
            "plus vaste qu’une minute plus tôt. Il est utile de voir quand votre légèreté aide, et quand elle recouvre "
            "quelque chose d’important dont il faudrait parler.", "Un voyageur, sac au dos."),
    "Cap": ("Vous entrez dans une pièce comme une montagne à l’horizon : avec calme, avec retenue, en donnant "
            "l’impression de savoir où vous allez. On vous confie des responsabilités, et votre parole a du poids. "
            "Accordez-vous aussi de la légèreté : le sérieux n’est qu’une part de vous, et le sourire vous va très bien.",
            "Une montagne à l’horizon."),
    "Aqu": ("Vous entrez dans le monde comme un vent de changement : amical, indépendant et un peu inattendu. On perçoit "
            "chez vous un regard différent, plein de fraîcheur, et c’est souvent vous qui dites ce que les autres ne "
            "faisaient que penser. Votre différence est un don, et vous n’avez besoin ni de l’expliquer ni de la "
            "justifier.", "Un vent de changement."),
    "Pis": ("Vous entrez dans une pièce comme une vague douce sur le sable : avec délicatesse, comme dans un rêve, "
            "presque sans qu’on le remarque, et pourtant tout s’apaise autour de vous. On vous parle facilement de ce "
            "qu’on a de plus intime, car on sent votre empathie. Veillez sur vos propres limites pour que cette ouverture "
            "ne vous épuise pas : toute vague venue d’un autre n’a pas à devenir la vôtre.",
            "Une vague douce sur le sable."),
}

# --- Soleil en maison -----------------------------------------------------------------------------------------------
SUN_HOUSE_ART = {
    1: ("La maison 1 porte cette force directement à la surface : votre personnalité, votre allure et votre façon de "
        "commencer sont ce que vous avez de plus lumineux. On voit tout de suite qui vous êtes, et il vous est naturel "
        "d’être en vue, d’agir en votre nom et de lancer des projets. Vous vivez plus intensément quand vous suivez vos "
        "propres règles et non le scénario d’un autre."),
    2: ("La maison 2 oriente cette force vers le concret : l’argent, les biens, les compétences et la valeur que vous "
        "vous accordez. Avoir votre propre sol ferme vous importe (un revenu, un savoir-faire, un lieu à vous), et c’est "
        "de là que vient votre assurance. Vous vous épanouissez quand vos talents deviennent quelque chose de réel : un "
        "résultat, un gain, un objet qu’on peut tenir en main."),
    3: ("La maison 3 tisse cette force avec la conversation, l’apprentissage et les déplacements. Vous brillez quand vous "
        "expliquez, écrivez, négociez, apprenez du neuf ou partez pour de courts trajets, et des frères, des sœurs ou des "
        "voisins peuvent tenir une place notable dans votre vie. Pour vous, les mots ne sont pas qu’un outil : c’est une "
        "façon d’exister."),
    4: ("La maison 4 garde cette force au plus profond, comme le feu du foyer familial. Elle se nourrit de vos racines : "
        "la famille, la maison, l’histoire de ceux dont vous venez, un lieu où tomber le masque. C’est là où vous vous "
        "sentez chez vous que vous vous ouvrez le plus, et avec les années vous devenez souvent le cœur de votre propre "
        "famille."),
    5: ("La maison 5 donne à cette force un air de fête : la création, l’amour, le jeu, les enfants, tout ce qu’on fait "
        "pour le plaisir de le faire. Vous revivez quand vous pouvez créer, vous passionner et partager votre générosité, "
        "et votre chaleur attire. Vous réussissez le mieux là où le travail ressemble à un jeu et non à un devoir."),
    6: ("La maison 6 dirige cette force vers le travail de chaque jour : votre métier, vos habitudes, le soin du corps et "
        "des autres. Vous brillez quand vous voyez le bien que font vos mains et quand la journée a un bon rythme, et "
        "votre santé réagit nettement à votre humeur et à votre mode de vie. Un métier que vous maîtrisez vraiment est "
        "l’une de vos joies les plus profondes."),
    7: ("La maison 7 place cette force face à une autre personne : vous vous connaissez plus facilement à travers les "
        "relations, le couple, les projets menés à deux. Auprès de quelqu’un de proche vous vous ouvrez davantage, et "
        "les personnes que vous choisissez montrent souvent les qualités que vous apprenez à développer en vous. Veillez "
        "seulement à ne pas donner toute votre force aux autres et à en garder une part pour vous."),
    8: ("La maison 8 emmène cette force en profondeur, vers ce dont on ne parle pas autour d’un café : l’argent et les "
        "ressources partagés, la confiance et l’intimité, les pertes et les grands changements. Ce qui se cache sous la "
        "surface vous attire : la psychologie, les motivations des gens, le fonctionnement réel de l’argent et du "
        "pouvoir. Quand quelque chose finit, se brise ou réclame de l’honnêteté, c’est souvent là que vous sentez le plus "
        "de force, car il y a enfin quelque chose à comprendre jusqu’au bout."),
    9: ("La maison 9 appelle cette force vers des horizons lointains : les études, les voyages, la foi, la recherche d’un "
        "sens plus vaste. Vous brillez quand vous découvrez, quand vous enseignez, quand vous explorez d’autres pays et "
        "d’autres cultures, et votre vision de la vie fait pleinement partie de vous. Une vie sans but vers lequel "
        "avancer devient vite trop étroite."),
    10: ("La maison 10 élève cette force jusqu’au sommet : votre vocation, votre carrière, votre place dans la société. Il "
         "vous est naturel de viser haut et de vous rendre visible dans votre domaine, et la reconnaissance de votre "
         "travail vous nourrit. Vous avez le plus d’énergie quand votre métier s’accorde avec ce en quoi vous croyez, et "
         "pas seulement quand il vous donne un statut."),
    11: ("La maison 11 répand cette force parmi les autres : les amis, les esprits proches, les groupes, les rêves "
         "partagés. Vous brillez en équipe, quand on peut créer ensemble plus que ce que chacun ferait de son côté, et "
         "c’est souvent vous qui réunissez les gens. Rêver à l’avenir n’est pas pour vous une distraction, c’est un "
         "carburant."),
    12: ("La maison 12 cache cette force derrière un rideau de silence : elle ne s’ouvre pas sur une scène, mais dans la "
         "solitude, la création, l’aide aux autres et le travail intérieur. Il vous faut du temps pour vous et un espace "
         "où personne n’attend de réaction : c’est là que votre énergie revient. Vous montrez le plus profond de vous là "
         "où vous servez quelque chose de plus grand que vous."),
}

# --- Lune en maison -------------------------------------------------------------------------------------------------
MOON_HOUSE_ART = {
    1: ("La maison 1 met ces sentiments sur votre visage : votre humeur se voit tout de suite, même quand vous essayez de "
        "la cacher. Vous réagissez avec sensibilité aux lieux et aux personnes que vous découvrez, et l’émotion guide "
        "souvent vos premières impressions. Il est bon d’avoir près de vous des personnes avec qui vous n’avez pas à "
        "sauver les apparences."),
    2: ("La maison 2 lie ces sentiments au concret : l’argent, les biens, un espace à vous. La stabilité matérielle vous "
        "apaise (quelques économies, des objets que vous aimez, un cadre familier), et l’incertitude financière pèse sur "
        "votre humeur plus qu’on ne le voit du dehors. Le calme revient quand vous avez en main quelque chose de sûr."),
    3: ("La maison 3 fait sortir ces sentiments par la parole : tout s’allège dès que vous pouvez parler, envoyer un "
        "message ou aller faire un tour. Votre humeur dépend beaucoup du contact avec l’entourage : frères et sœurs, "
        "voisins, amis de tous les jours. Un silence sans personne à qui parler peut sembler plus lourd qu’il ne l’est."),
    4: ("La maison 4 est la demeure naturelle de la Lune : ces sentiments sont donc très liés à la maison et à la famille. "
        "Il vous faut un coin à vous où vous abriter du monde, et les relations familiales, surtout avec la mère, "
        "agissent nettement sur votre état intérieur. Un foyer accueillant n’est pas un luxe pour vous, c’est la base de "
        "votre tranquillité."),
    5: ("La maison 5 rend ces sentiments joueurs et généreux : tout s’allège avec la création, les passions, les histoires "
        "d’amour, les jeux avec les enfants. Votre moral remonte quand il y a dans votre vie quelque chose qui donne de la "
        "joie sans rien viser. Sur le plan affectif, il vous importe qu’on vous voie et qu’on vous apprécie dans ce que "
        "vous créez et en amour."),
    6: ("La maison 6 lie ces sentiments au quotidien : le travail, les habitudes, la santé. Votre humeur dépend beaucoup de "
        "l’ordre de vos journées, et le stress se manifeste souvent dans le corps : le sommeil, la digestion, la fatigue. "
        "Un bon rythme vous aide, tout comme un travail où vous voyez le bien que fait votre attention."),
    7: ("La maison 7 lie ces sentiments à la vie à deux : c’est dans une relation que vous vivez le plus pleinement vos "
        "émotions, et la présence d’un être cher vous apaise. L’humeur de la personne à vos côtés vous gagne facilement ; "
        "il est donc important de distinguer vos sentiments des siens. La solitude peut vous coûter plus qu’à d’autres, et "
        "il est bon d’avoir aussi en vous de quoi vous appuyer."),
    8: ("La maison 8 donne à ces sentiments de la profondeur et de la prudence. En apparence vous parlez librement, et "
        "pourtant vous taisez longtemps ce qui compte le plus. C’est typique de la Lune en maison 8 : les sentiments sont "
        "forts, et c’est bien pour cela qu’ils se cachent, pour ne pas vous laisser sans défense ; vous n’ouvrez votre "
        "monde intérieur qu’à une personne en qui vous avez profondément confiance. Il vous semble parfois parler de tout, "
        "sauf de ce qui fait vraiment mal. Les secousses que vous avez traversées (une perte, une trahison, la fin d’une "
        "relation) laissent une trace, et après chacune vous comprenez mieux ce dont vous avez besoin et vos propres "
        "sentiments vous font moins peur."),
    9: ("La maison 9 met ces sentiments en route : tout s’allège avec les voyages, les études et les conversations sur le "
        "sens et les convictions. Il vous faut sentir que la vie va quelque part, et l’impression de stagner vous pèse "
        "plus que les difficultés extérieures. Un livre, un cours ou un voyage vous rend souvent l’équilibre."),
    10: ("La maison 10 expose ces sentiments aux regards : votre humeur est très liée à votre travail, à votre réputation "
         "et à la façon dont on vous juge. Vous réagissez vivement aux éloges et aux critiques professionnelles, et votre "
         "capacité à sentir les autres attire souvent : dans un métier de contact, de soin ou d’éducation. Il importe que "
         "la carrière n’occupe pas toute la place réservée à votre vie personnelle."),
    11: ("La maison 11 lie ces sentiments aux amis : vous trouvez souvent un appui affectif au-delà de la famille, parmi "
         "des esprits proches, dans un cercle d’amis, une équipe, une association. Tout devient plus léger quand vous "
         "participez à quelque chose de commun et que vous avez avec qui rêver l’avenir. Les amis sont pour vous une "
         "seconde famille."),
    12: ("La maison 12 cache ces sentiments au plus profond : vous pouvez tarder à remarquer vos émotions, ou ne les "
         "montrer que lorsqu’il n’y a personne. Il vous faut du silence et de la solitude pour récupérer, et vous sentez "
         "la douleur des autres presque comme la vôtre. Les rêves, la création, la musique ou une pratique spirituelle "
         "vous aident à entendre ce que le bruit de la journée couvre."),
}

# --- « Ce qui aide » : le point en maison (première phrase) + une phrase de plus -------------------------------------
SUN_HOUSE_STEP = {
    1: "prenez des tâches où l’on vous voit, et ne cachez pas vos initiatives derrière le nom d’un autre",
    2: "gagnez votre vie avec ce que vous faites bien, et annoncez le prix de votre travail sans vous excuser",
    3: "écrivez, enseignez, discutez : votre force grandit quand vous la mettez en mots",
    4: "aménagez chez vous un coin vraiment à vous, et gardez les rituels familiaux qui vous font du bien",
    5: "réservez chaque semaine du temps pour créer ou jouer par pur plaisir, sans penser au résultat",
    6: "choisissez une tâche quotidienne dont vous tirez de la fierté, et faites-la à votre manière, pas seulement « comme "
       "il faut »",
    7: "dans un couple ou un projet à deux, convenez de ce où chacun brille, pour ne pas vivre à la seule lumière de "
       "l’autre",
    8: "dans une crise, demandez-vous ce qui se termine exactement, et laissez-le partir",
    9: "prévoyez au moins un voyage ou une formation par an qui élargisse votre regard",
    10: "fixez-vous des objectifs professionnels à un an et parlez ouvertement de ce que vous avez accompli",
    11: "prenez un rôle dans un groupe ou une équipe où vos idées peuvent guider les autres",
    12: "gardez un temps régulier de solitude : c’est là que vous vous entendez le mieux",
}
MOON_HOUSE_STEP = {
    1: "remarquez comment votre humeur se lit sur votre visage, et accordez-vous une pause avant d’aller vers les autres",
    2: "gardez une petite réserve « de tranquillité » : un matelas financier vous apaise directement",
    3: "quand l’inquiétude monte, parlez de ce que vous ressentez ou écrivez-le, et tout deviendra plus léger",
    4: "faites de votre logement un lieu où récupérer : la lumière, les odeurs, les objets qui vous réchauffent",
    5: "quand la tristesse vient, revenez à ce qui vous donne de la joie : le jeu, la création, un moment avec des enfants",
    6: "veillez sur votre sommeil et vos repas : votre humeur est très liée à votre corps",
    7: "dites avec des mots, à la personne qui vous est proche, ce dont vous avez besoin, au lieu d’attendre qu’elle le "
       "devine",
    8: "réservez les conversations franches aux personnes de confiance, et ne vous livrez pas à tout le monde à la fois",
    9: "quand vous vous sentez à l’étroit dans vos émotions, changez de décor : un voyage ou un livre neuf vous rend "
       "l’équilibre",
    10: "séparez votre rôle au travail de vos propres sentiments, pour qu’une critique professionnelle ne devienne pas "
        "une affaire personnelle",
    11: "entretenez un cercle d’amis avec qui vous restez vous-même, et ne craignez pas de demander du soutien",
    12: "gardez une soirée calme pour « digérer » la journée, sinon la fatigue s’accumule sans que vous la remarquiez",
}
SUN_HOUSE_EXTRA = {
    1: "Avant une décision importante, demandez-vous : « Est-ce que je le veux, ou est-ce que les autres l’attendent de "
       "moi ? »",
    2: "Tous les deux ou trois mois, voyez lesquelles de vos compétences vous rapportent déjà, et lesquelles attendent leur "
       "tour.",
    3: "Tenez un blog, des notes ou une correspondance : écrire régulièrement vous aide à entendre vos propres pensées.",
    4: "Interrogez les aînés de votre famille, ou de vieux documents, sur l’histoire des vôtres : vos racines vous donnent "
       "de la force.",
    5: "Gardez au moins une passion où le résultat ne compte pas, seulement le plaisir de faire.",
    6: "Veillez à ce que l’attention aux autres et au travail ne remplace pas le soin de votre corps : dormir et bouger, "
       "c’est aussi du travail.",
    7: "Regardez ce qui vous fascine chez les personnes que vous choisissez : c’est souvent une qualité à développer en "
       "vous.",
    8: "Parlez clairement et à temps de l’argent partagé et des accords, sans attendre que la crise ait mûri.",
    9: "Partagez votre vision du monde (enseignez, écrivez, racontez) : en expliquant aux autres, vous vous comprenez plus "
       "en profondeur.",
    10: "Une fois par an, vérifiez que votre carrière vous mène encore là où vous voulez aller, et pas seulement là où l’on "
        "vous félicite.",
    11: "Notez vos rêves d’avenir et cherchez des personnes avec qui les réaliser.",
    12: "Trouvez une pratique calme (un journal, une marche en solitaire, la méditation) et préservez-la comme une "
        "ressource.",
}
MOON_HOUSE_EXTRA = {
    1: "Si votre humeur est lourde le matin, ne prenez pas tout de suite de décision importante : donnez-vous une heure.",
    2: "Remarquez quand l’achat devient une façon de vous calmer, et cherchez un autre chemin vers l’apaisement.",
    3: "Ayez quelques personnes à qui écrire simplement « c’est difficile en ce moment », sans explications.",
    4: "Remarquez quels scénarios familiaux vous répétez, et choisissez lesquels garder et lesquels laisser.",
    5: "Permettez-vous de jouer et de faire des bêtises : la légèreté n’est pas une perte de temps, c’est votre façon de "
       "récupérer.",
    6: "Quand votre corps signale la fatigue, prenez-le comme un indice sur vos sentiments, et pas seulement sur votre "
       "santé.",
    7: "Avant de réagir à l’humeur d’un proche, demandez-vous : « Ce sentiment est-il le mien, ou vient-il de l’autre ? »",
    8: "Si vous remarquez que vous parlez de tout sauf de l’essentiel, prenez-le comme un signal : nommez pour vous, en une "
       "phrase, un vrai sentiment. Ayez au moins une personne (un ami, un proche ou un thérapeute) avec qui parler en "
       "sécurité de choses profondes : avec la maison 8, travailler avec un psychologue n’est pas une faiblesse, c’est un "
       "chemin naturel.",
    9: "Quand vos émotions s’emmêlent, prenez de la hauteur : une conversation avec quelqu’un de sage ou un bon livre aide "
       "à tout remettre en place.",
    10: "Un monde à vous, hors du travail, compte autant que la carrière : prévoyez des soirées et des week-ends sans "
        "sujets professionnels.",
    11: "Participez à des projets communs qui vous touchent : le sentiment d’appartenance est pour vous une source de "
        "calme.",
    12: "Tenez un journal de rêves ou de sentiments : sur le papier, les émotions à peine perçues deviennent plus claires.",
}

# --- « Ce qui aide » : le point en signe ----------------------------------------------------------------------------
SUN_SIGN_STEP = {
    "Ari": "prévoyez chaque semaine au moins une chose dont vous prenez l’initiative, et voyez comme elle vous rend "
           "l’énergie.",
    "Tau": "protégez votre rythme : ne prenez pas plus que ce que vous pouvez faire sans vous presser.",
    "Gem": "une fois par semaine, relisez vos idées et choisissez-en une à mener jusqu’au bout.",
    "Can": "rechargez vos forces chez vous et parmi les vôtres, et inscrivez le soin de vous dans votre agenda comme celui "
           "des autres.",
    "Leo": "cherchez une activité où votre créativité se voit, et n’attendez pas la permission de briller.",
    "Vir": "quand vous écrivez la liste des choses à faire, ajoutez celle de ce qui est déjà fait.",
    "Lib": "avant de chercher un accord, mettez en mots ce que vous voulez, vous.",
    "Sco": "faites de temps en temps un inventaire honnête : qu’est-ce qui, dans votre vie, a fait son temps et attend que "
           "vous le laissiez partir ?",
    "Sag": "ayez dans votre vie un grand but et, chaque jour, un petit pas vers lui.",
    "Cap": "quand vous planifiez vos objectifs, planifiez aussi le repos : il fait partie du chemin vers le sommet.",
    "Aqu": "trouvez un groupe ou un projet où vos idées peu communes sont justement ce qu’il faut.",
    "Pis": "gardez chaque jour un peu de temps pour le silence et la création, afin d’entendre votre propre voix.",
}
MOON_SIGN_STEP = {
    "Ari": "quand la colère vous submerge, laissez-la d’abord sortir par le mouvement (une marche rapide, du sport) et "
           "remettez la conversation d’une heure.",
    "Tau": "composez votre « trousse de calme » : les plats, le lieu et les habitudes qui vous rendent l’équilibre.",
    "Gem": "s’il est difficile de parler à voix haute, écrivez : un journal, une lettre que vous n’enverrez pas ou des "
           "notes sur le téléphone aident à nommer ce que vous ressentez.",
    "Can": "aménagez chez vous un coin où récupérer, et permettez-vous de demander qu’on prenne soin de vous.",
    "Leo": "chaque soir, trouvez une chose dont vous pouvez vous féliciter.",
    "Vir": "quand l’inquiétude monte, prenez une petite tâche précise, et arrêtez-vous dès qu’elle est faite.",
    "Lib": "si quelque chose vous contrarie, dites-le calmement et sur le moment, sans le laisser s’accumuler.",
    "Sco": "ayez au moins une personne à qui confier des choses profondes, et ne mettez pas vos proches à l’épreuve par le "
           "silence.",
    "Sag": "quand l’envie vient de fuir dans les projets, demandez-vous d’abord ce que vous ressentez en ce moment.",
    "Cap": "prévoyez non seulement des tâches, mais aussi des moments où vous pouvez montrer une faiblesse et accepter du "
           "soutien.",
    "Aqu": "remarquez vos sentiments chaleureux et dites-les à voix haute à vos proches, même si cela vous paraît "
           "inhabituel.",
    "Pis": "après un moment en société, prenez un temps de solitude pour séparer vos sentiments de ceux des autres.",
}
ASC_STEP = {
    "Ari": "donnez-vous une seconde avant de réagir : votre premier élan est une ressource, et une pause le rend précis.",
    "Tau": "ne vous laissez pas presser : dites calmement de combien de temps vous avez besoin pour décider.",
    "Gem": "quand vous faites connaissance, posez une question plus profonde après la conversation légère : c’est ainsi que "
           "naissent les liens proches.",
    "Can": "rencontrez les nouvelles personnes dans des lieux accueillants et sûrs, et prenez le temps de trouver vos "
           "repères dans un groupe inconnu.",
    "Leo": "permettez qu’on vous remarque, sans prendre sur vous de divertir tout le monde en permanence.",
    "Vir": "quand vous acceptez de l’aide, ne vous pressez pas de la rendre aussitôt : laissez simplement ce soin exister.",
    "Lib": "quand vient la tentation d’accepter pour avoir la paix, dites-vous d’abord ce que vous voulez vraiment.",
    "Sco": "ouvrez-vous peu à peu, c’est votre rythme naturel ; prévenez seulement vos proches que votre silence n’est pas "
           "de la froideur.",
    "Sag": "dans les conversations importantes, vérifiez que votre franchise a été reçue comme de l’honnêteté et non comme "
           "de la dureté.",
    "Cap": "dans une nouvelle équipe, montrez votre chaleur autant que votre compétence : on fait plus facilement confiance "
           "à quelqu’un qui sourit.",
    "Aqu": "n’expliquez pas votre différence, et laissez aux autres un chemin vers votre chaleur.",
    "Pis": "avant de voir beaucoup de monde, recentrez-vous, et gardez ensuite un temps de solitude pour récupérer.",
}

# --- l’aspect le plus serré -----------------------------------------------------------------------------------------
# « self » — la part de la personne que représente le point ; « be » et « backed » s’accordent avec elle
SELF_FORMS = {
    "sun": {"self": "votre force vitale", "be": "est", "backed": "soutenue", "name": "Soleil", "the": "Le Soleil"},
    "moon": {"self": "vos sentiments", "be": "sont", "backed": "soutenus", "name": "Lune", "the": "La Lune"},
    "ascendant": {"self": "votre façon d’entrer dans le monde", "be": "est", "backed": "soutenue", "name": "Ascendant",
                  "the": "L’Ascendant"},
}
ASPECT_NAME = {"conjunction": "conjonction", "sextile": "sextile", "square": "carré", "trine": "trigone",
               "opposition": "opposition"}
BRIDGE = {
    "conj": "Un autre point de votre thème se mêle à {self} : {other} se trouve tout près de votre {name} "
            "({aspect}, orbe {orb}°).",
    "soft": "{Self} {be} {backed} par un autre point de votre thème : {other} forme un angle harmonieux avec votre {name} "
            "({aspect}, orbe {orb}°).",
    "hard": "Votre thème contient aussi un point qui met {self} à l’épreuve : {other} forme un angle tendu avec votre "
            "{name} ({aspect}, orbe {orb}°).",
}
# l’autre point : son nom dans une phrase et en début de phrase
OTHER = {
    "Sun": ("le Soleil", "Le Soleil"), "Moon": ("la Lune", "La Lune"), "Mercury": ("Mercure", "Mercure"),
    "Venus": ("Vénus", "Vénus"), "Mars": ("Mars", "Mars"), "Jupiter": ("Jupiter", "Jupiter"),
    "Saturn": ("Saturne", "Saturne"), "Uranus": ("Uranus", "Uranus"), "Neptune": ("Neptune", "Neptune"),
    "Pluto": ("Pluton", "Pluton"), "Ascendant": ("l’Ascendant", "L’Ascendant"),
    "Medium_Coeli": ("le MC", "Le MC"), "Mean_North_Lunar_Node": ("le Nœud Nord", "Le Nœud Nord"),
    "Chiron": ("Chiron", "Chiron"), "Mean_Lilith": ("Lilith", "Lilith"),
}
POINT_ABOUT = {
    "Sun": "En astrologie, le Soleil est votre force vitale et votre volonté : ce qui vous anime et la personne que vous "
           "cherchez à devenir.",
    "Moon": "La Lune représente vos sentiments et vos besoins : ce qui vous apaise et votre réaction quand quelque chose "
            "vous touche.",
    "Mercury": "En astrologie, Mercure est votre esprit et votre voix : votre façon de penser, d’apprendre, de parler et de "
               "vous mettre d’accord.",
    "Venus": "Vénus est votre capacité d’aimer et de savourer : ce que vous trouvez beau et précieux, et la façon dont vous "
             "construisez la proximité.",
    "Mars": "Mars est votre élan d’action : la façon dont vous allez vers ce que vous voulez, défendez vos limites et "
            "exprimez la colère.",
    "Jupiter": "Jupiter est le point de la croissance et de la confiance : là où la chance vous sourit, ce qui élargit votre "
               "monde et vous rend l’optimisme.",
    "Saturn": "Saturne est votre maître et votre bâtisseur intérieur : la responsabilité, les limites, les peurs, et ce que "
              "vous obtenez lentement mais pour longtemps.",
    "Uranus": "Uranus est l’élan de liberté et de changement : là où vous voulez sortir du lot et où la vie "
              "réserve des surprises.",
    "Neptune": "Neptune, c’est l’imagination, les rêves et la compassion : là où les limites s’estompent et où l’inspiration "
               "semble venir de nulle part.",
    "Pluto": "Pluton est la force du changement profond : là où vous traversez des crises, laissez partir l’ancien et trouvez "
             "une véritable autorité sur votre propre vie.",
    "Ascendant": "L’Ascendant est votre « porte d’entrée » dans le monde : votre attitude avec les nouvelles personnes et la "
                 "première impression que vous laissez.",
    "Medium_Coeli": "Le MC est le point le plus haut du thème : votre vocation et la façon dont la société vous voit.",
    "Mean_North_Lunar_Node": "Le Nœud Nord est votre direction de croissance : les qualités vers lesquelles la vie vous "
                             "appelle encore et encore, même si elles vous sont peu familières.",
    "Chiron": "Les astrologues appellent Chiron « le guérisseur blessé », car il montre où une personne a connu tôt la "
              "douleur, l’incompréhension ou l’impression d’être « comme il ne faut pas ». Cette douleur laisse une trace, "
              "et avec les années elle devient une compréhension profonde de ceux qui ont vécu la même chose.",
    "Mean_Lilith": "Lilith (la Lune noire) représente les désirs cachés et une force qu’on a parfois honte de montrer : ce "
                   "que l’entourage vous a appris à retenir.",
}
SIGN_ESSENCE = {
    "Ari": "Le Bélier est le signe du courage, de l’initiative et du droit de passer en premier.",
    "Tau": "Le Taureau est le signe de la stabilité, du corps et de la valeur qu’on peut toucher.",
    "Gem": "Les Gémeaux sont le signe de la curiosité, des mots et d’un esprit en mouvement.",
    "Can": "Le Cancer est le signe du foyer, du soin et de la sécurité affective.",
    "Leo": "Le Lion est le signe du droit de briller, de se montrer et de recevoir de la reconnaissance.",
    "Vir": "La Vierge est le signe du savoir-faire, de l’utilité et de l’attention au détail.",
    "Lib": "La Balance est le signe des relations, de l’équilibre et de la justice.",
    "Sco": "Le Scorpion est le signe de la profondeur, de la confiance et de la force intérieure.",
    "Sag": "Le Sagittaire est le signe du sens, de la foi et des horizons lointains.",
    "Cap": "Le Capricorne est le signe de la responsabilité, des objectifs et de la maturité.",
    "Aqu": "Le Verseau est le signe de la liberté, de la différence et de l’avenir.",
    "Pis": "Les Poissons sont le signe de la compassion, de l’imagination et des frontières floues.",
}
WHERE = "Dans votre thème, {other} est {loc}, en maison {h}."
WHERE_SAME = "{Other} est tout près dans votre thème : {loc} aussi, et également en maison {h}."
WHERE_SAME_SIGN = "{Other} est aussi {loc} dans votre thème, mais en maison {h}."
WHERE_ANGLE = "Dans votre thème, {other} est {loc}, au début de la maison {h}."
HOUSE_MEANS = "La maison {h} concerne {topic}."
# thèmes des maisons pour « concerne … » et entre parenthèses
HOUSE_TOPIC = {
    1: "la personnalité, le corps et l’impression que vous laissez", 2: "l’argent, les biens et la valeur personnelle",
    3: "les conversations, les études et l’entourage proche", 4: "le foyer, la famille et les racines",
    5: "la création, l’amour et la joie", 6: "le travail, le quotidien et la santé",
    7: "le couple et les relations proches", 8: "les ressources partagées, la confiance et les changements profonds",
    9: "la vision du monde, les études, les voyages et la recherche de sens",
    10: "la vocation, la carrière et la réputation", 11: "les amis, les groupes et les projets d’avenir",
    12: "le repos, la solitude et le monde intérieur",
}
CHIRON_LEAD = "La question la plus sensible ressemble donc ici à ceci : "
CHIRON_QUESTION = {
    "Ari": "« Ai-je le droit d’agir avec audace et de prendre ma place, sans qu’on me punisse pour cela ? »",
    "Tau": "« Ai-je de la valeur en moi-même, et aurai-je de quoi m’appuyer : de l’argent, de la chaleur, de la sécurité ? »",
    "Gem": "« M’écoutera-t-on, ne vais-je pas dire une bêtise, est-ce que j’en sais assez ? »",
    "Can": "« Ai-je un foyer où l’on m’accepte, et ai-je le droit d’avoir besoin qu’on prenne soin de moi ? »",
    "Leo": "« Ai-je le droit qu’on me voie et de briller, sans qu’on se moque de moi ? »",
    "Vir": "« Est-ce que je fais assez bien, et ai-je le droit de me tromper ? »",
    "Lib": "« M’aimera-t-on encore si je ne suis pas d’accord, et puis-je rester moi-même dans une relation ? »",
    "Sco": "« Peut-on faire confiance aux gens, et ne va-t-on pas me trahir si je montre ma vulnérabilité ? »",
    "Sag": "« En quoi dois-je croire, et ma vie a-t-elle un sens ? »",
    "Cap": "« Est-ce que j’accomplirai assez, et reconnaîtra-t-on mes efforts ? »",
    "Aqu": "« Y a-t-il une place pour moi parmi les autres si je ne leur ressemble pas ? »",
    "Pis": "« Où est-ce que je finis et où commence l’autre, et comment ne pas me dissoudre dans la douleur d’autrui ? »",
}
LIVE = {
    "conj": "Quand deux points se mêlent, ils agissent comme un seul ; il est donc utile de voir où leur force commune vous "
            "porte et où l’un recouvre l’autre.",
    "soft": "Un angle harmonieux offre une possibilité, mais n’agit pas tout seul : il s’active quand vous vous appuyez sur "
            "lui consciemment.",
    "hard": "Un angle tendu signifie que ces thèmes s’accrochent encore et encore ; le vivre consciemment, c’est remarquer le "
            "moment où une vieille réaction se déclenche, et en choisir une nouvelle.",
}

# --- maisons gouvernées par le Soleil ou la Lune --------------------------------------------------------------------
RULES_ART = ("Votre {name} gouverne aussi votre maison {h}, dont la cuspide est {loc} : elle concerne {topic}. {link}")
RULES_ART_MANY = "Votre {name} gouverne aussi plusieurs de vos maisons : {houses}. {link}"
RULES_LINK = {
    "sun": "Ce qui nourrit votre force vitale se fait donc sentir, tout naturellement, dans ce domaine de votre vie.",
    "moon": "Ce qui arrive à vos sentiments se fait donc sentir aussi dans ce domaine de votre vie.",
}
RULES_LINK_MANY = {
    "sun": "Ce qui nourrit votre force vitale se fait donc sentir aussi dans ces domaines de votre vie.",
    "moon": "Ce qui arrive à vos sentiments se fait donc sentir aussi dans ces domaines de votre vie.",
}

# --- étiquettes de « Ce qui aide » et modèles de liaison ------------------------------------------------------------
STEP_IN_HOUSE = "{name} en maison {h}"
STEP_IN_SIGN = "{name} {loc}"
STEP_HOUSES = "Les maisons {h} et {r} ensemble"
STEP_OTHER_HOUSE = "{other} et la maison {h}"
STEP_PAIR = "{the} et {other}"
STEP_HOUSES_TEXT = "prenez ce que vous donne votre maison {h} ({gift}) et portez-le {apply}."
STEP_TOOL_TEXT = "votre outil ici, c’est {tool} ; portez-le {apply}."
HOUSE_GIFT = {
    1: "l’énergie du premier pas et la capacité d’exister par vous-même",
    2: "le sentiment d’un sol ferme, le sens pratique et le goût du concret",
    3: "la curiosité, l’aisance avec les mots et la facilité de contact",
    4: "la chaleur, le sens des racines et l’art de créer un vrai chez-soi",
    5: "l’étincelle créative, la joie et un cœur généreux",
    6: "l’application, le savoir-faire et l’œil pour le détail",
    7: "la capacité de voir l’autre et de construire à deux",
    8: "la profondeur, un regard d’enquêteur et le courage dans la crise",
    9: "une vision large, la soif de savoir et la confiance dans le sens des choses",
    10: "la détermination, la responsabilité et l’envie d’atteindre le sommet",
    11: "l’amitié, une vision de l’avenir et l’esprit d’équipe",
    12: "l’intuition, la compassion et le lien avec votre monde intérieur",
}
HOUSE_APPLY = {
    1: "dans vos débuts et dans votre façon de vous présenter : parlez en votre nom et n’attendez pas qu’on vous invite",
    2: "dans vos revenus : faites-en une compétence pour laquelle on paie, et accordez de la valeur à votre travail",
    3: "dans vos échanges et vos apprentissages : écrivez, expliquez, partagez ce que vous savez",
    4: "dans la maison et la famille : créez chez vous un espace où cela ait sa place",
    5: "dans la création et la joie : donnez-lui forme par une passion, un projet, un jeu",
    6: "dans le travail de chaque jour : faites-en une habitude au lieu de le remettre à « un jour »",
    7: "dans les relations : choisissez des personnes et des associés qui apprécient cela en vous",
    8: "dans l’intimité et les projets communs : parlez clairement d’argent, de confiance et de limites",
    9: "dans les études et la recherche de sens : apprenez, voyagez, partagez votre vision du monde",
    10: "dans votre métier : cherchez un rôle où c’est justement cela qu’on apprécie, et ne le cachez pas quand vous parlez "
        "de votre expérience",
    11: "dans l’amitié et les groupes : trouvez un cercle d’esprits proches avec qui le développer",
    12: "dans le travail intérieur : gardez du temps pour le silence, un journal, la création en solitaire",
}
HOUSE_APPLY_ALT = {
    1: "dans vos propres initiatives : lancez ce que vous voulez, vous, sans attendre le moment parfait",
    2: "dans votre base matérielle : faites un plan de ce que cette capacité pourrait vous rapporter cette année",
    3: "dans les échanges de tous les jours : prenez les conversations que d’autres remettent, et expliquez simplement ce "
       "qui est compliqué",
    4: "dans la vie de famille : parlez à vos proches de ce qui compte pour vous, et gardez les rituels de la maison",
    5: "dans ce qui vous donne de la joie : réservez-lui une place dans la semaine avec le même sérieux qu’au travail",
    6: "dans vos habitudes : choisissez une action quotidienne qui le met en pratique, et tenez-la un mois",
    7: "dans la vie à deux et les partenariats : mettez-vous d’accord ouvertement, d’égal à égal, avec vos proches et vos "
       "collègues",
    8: "dans les liens profonds : bâtissez la confiance sans hâte, et parlez de ce qui est difficile avant que la crise "
       "n’arrive",
    9: "dans ce qui élargit l’horizon : choisissez une formation, un voyage ou un livre qui ouvre un regard neuf",
    10: "dans votre carrière : nommez-le parmi vos points forts en entretien, dans votre CV et devant les personnes qui "
        "évaluent votre travail",
    11: "dans les projets collectifs : proposez vos idées à l’équipe et cherchez qui voudra les reprendre",
    12: "dans vos heures calmes de solitude : donnez-lui du temps sans public, pour vous, et voyez l’énergie revenir",
}
TOOL = {
    "Sun": "votre volonté et la capacité d’être pleinement vous",
    "Moon": "votre intuition et votre attention aux autres",
    "Mercury": "votre façon de manier les mots",
    "Venus": "le charme, le goût et l’art de vous entendre avec les gens",
    "Mars": "la détermination et l’élan du premier pas",
    "Jupiter": "l’optimisme et la capacité de voir l’ensemble",
    "Saturn": "la constance, un plan et la discipline",
    "Uranus": "l’originalité et le courage de changer les règles",
    "Neptune": "l’imagination, la compassion et l’intuition",
    "Pluto": "la profondeur et la capacité de mener un changement jusqu’au bout",
    "Mean_North_Lunar_Node": "la volonté de faire des pas qui ne vous sont pas habituels",
    "Chiron": "votre propre expérience de la vulnérabilité et la compréhension de la douleur d’autrui",
    "Mean_Lilith": "l’honnêteté envers vos propres désirs",
}
CHIRON_SIGN_STEP = {
    "Ari": "permettez-vous de petits pas courageux, et remarquez que le monde ne s’écroule pas pour autant.",
    "Tau": "construisez le sentiment d’un sol ferme par le corps et de petites habitudes sûres, et ne mesurez pas votre "
           "valeur au seul argent.",
    "Gem": "parlez et écrivez même si vous craignez de vous tromper : la voix s’affermit avec la pratique.",
    "Can": "prenez soin de vous comme vous le feriez pour un être cher, et laissez les autres en faire autant.",
    "Leo": "avancez à petits pas pour vous laisser voir dans un cercle sûr : montrez votre travail, votre création ou votre "
           "avis à des personnes bienveillantes, puis remarquez que rien de terrible n’est arrivé.",
    "Vir": "menez les choses jusqu’à « assez bien » et non jusqu’à la perfection, et remarquez que cela suffit.",
    "Lib": "exercez-vous à un « non » bienveillant dans les petites choses : les relations qui supportent votre avis sont "
           "celles qui sont solides.",
    "Sco": "ouvrez-vous peu à peu, et éprouvez la confiance par petits pas plutôt qu’en tout ou rien.",
    "Sag": "cherchez le sens non dans des réponses toutes faites mais dans votre expérience : notez ce qui compte pour vous "
           "et mettez-le à l’épreuve de la vie.",
    "Cap": "reconnaissez vous-même vos réussites, sans attendre un verdict venu d’en haut, et reposez-vous sans culpabilité.",
    "Aqu": "cherchez votre cercle : des personnes avec qui vous restez vous-même sans avoir à vous expliquer.",
    "Pis": "protégez vos limites (le silence, le sommeil, la solitude) et aidez les autres sans porter leur douleur comme la "
           "vôtre.",
}
PAIR_STEP_SPARE = {
    "conj": "remarquez quand cette force commune aide et quand un thème recouvre l’autre, et laissez parler les deux.",
    "soft": "appuyez-vous exprès sur ce soutien les jours difficiles : il agit quand vous vous rappelez qu’il existe.",
    "hard": "quand vous sentez cette tension familière, marquez une pause et nommez pour vous les deux besoins qui viennent "
            "de se heurter.",
}
RULE = ("l’aspect majeur le plus serré du point, si son orbe ne dépasse pas 6° ; les maisons que le point gouverne, d’après "
        "le signe de leur cuspide")
