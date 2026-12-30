"""Revolución solar en español (28.12.2026): los textos de texts_solar.py con las mismas claves y la misma forma.

Solo textos; la lógica está en es_solar.py. La revolución solar describe el tema de un año, de un cumpleaños al
siguiente. El tono es «el clima del año»: qué pasa a primer plano y cómo vivir el año con conciencia, sin predecir
acontecimientos. Trato de «tú», neutro en cuanto al género.
"""

SOLAR_SUMMARY = ("La revolución solar es la carta del momento en que el Sol vuelve exactamente al lugar que ocupaba en "
                 "tu carta natal, como ocurre cada año. Describe el tema del año, de un cumpleaños al siguiente: qué "
                 "pasa a primer plano y hacia dónde se dirige tu atención de forma natural. Tu carta natal muestra "
                 "quién eres, y la revolución solar muestra qué lado de ti te invita a vivir este año.")
SOLAR_PLACE = ("Las casas de la revolución solar dependen del lugar donde pasas tu cumpleaños. Si lo pasaste en otra "
               "ciudad, distinta de la de tu nacimiento, elígela arriba.")

YEAR_TONE_TITLE = "El tono del año: el Ascendente de la revolución solar"
YEAR_TONE_INTRO = ("El Ascendente de la revolución solar muestra el ánimo y el estilo con que vives este año, y qué "
                   "tema de tu carta natal saca a la luz.")
SUN_TITLE = "El área principal del año: el Sol de la revolución solar"
SUN_INTRO = ("La casa del Sol de la revolución solar es el área adonde tu energía y tu atención van con más "
             "naturalidad este año. Ahí es donde más creces y donde más claramente te muestras.")
MOON_TITLE = "El foco emocional del año: la Luna de la revolución solar"
MOON_INTRO = ("La Luna de la revolución solar muestra dónde responden con más fuerza tus sentimientos y necesidades "
              "este año, y qué te ayuda a sentir seguridad.")
ANGLES_TITLE = "Planetas en los ángulos del año"
ANGLES_INTRO = ("Los planetas en las casas 1, 4, 7 y 10 de la revolución solar son los más visibles este año: sus "
                "temas son difíciles de pasar por alto.")
ANGLES_NONE = ("Este año no hay planetas, aparte del Sol y la Luna, en las casas angulares de la revolución solar. El "
               "año transcurre de forma más pareja, sin un tema dominante, y depende más de tus propias decisiones.")

# El Ascendente de la revolución solar en un signo (sigue al título «El Ascendente de la revolución solar en {signo}»)
ASC_SIGN = {
    "Ari": "Es un año de iniciativa y de comienzos: tienes ganas de actuar, probar cosas y avanzar sin esperar las "
           "condiciones perfectas. La valentía es tu recurso este año, y la paciencia conviene cultivarla a "
           "propósito.",
    "Tau": "Es un año que pide estabilidad y un avance sin prisas: vale la pena invertir en lo que tiene valor "
           "duradero y cuidar tu cuerpo, tu comodidad y tu base económica. El ritmo es más lento, y lo que construyas "
           "durará.",
    "Gem": "Es un año de movimiento, conversación y curiosidad: más charlas, viajes, conocidos e ideas nuevas. Vale "
           "la pena permitirte aprender y probar cosas distintas, y notar cuándo dispersarte empieza a cansarte.",
    "Can": "Es un año centrado en el hogar, las personas cercanas y los sentimientos: buscas calidez, seguridad y "
           "vínculos cálidos. Ayuda escuchar tus propias necesidades y cuidarte tan bien como cuidas a los demás.",
    "Leo": "Es un año en que quieres que te vean y crear: crece el deseo de mostrarte, disfrutar la vida y hacer lo "
           "que te llena el corazón. Vale la pena permitirte brillar y aceptar el reconocimiento.",
    "Vir": "Es un año de orden, mejoras y cuidado de la salud: buen momento para ajustar tus hábitos diarios, tu "
           "trabajo y tu rutina. La atención al detalle ayuda; la exigencia excesiva contigo, no.",
    "Lib": "Es un año de relaciones y de búsqueda de equilibrio: las alianzas, los acuerdos y la belleza pasan a "
           "primer plano. Ayuda notar dónde renuncias a ti por mantener la paz y dónde de verdad encuentras un "
           "terreno común.",
    "Sco": "Es un año de profundidad y de cambio interior: menos superficialidad, más honestidad contigo. Puede tocar "
           "los recursos compartidos, la intimidad y lo que hace tiempo pide que lo sueltes, y la fuerza llega al "
           "confiar en el proceso.",
    "Sag": "Es un año de horizontes más amplios: viajes, estudios, búsqueda de sentido y nuevas convicciones. Buscas "
           "libertad y espacio, y vale la pena permitirte soñar a mayor escala.",
    "Cap": "Es un año de responsabilidad y metas a largo plazo: buen momento para construir, planificar y asumir "
           "compromisos más serios. Los resultados llegan con constancia, así que conviene dejar espacio también para "
           "el descanso.",
    "Aqu": "Es un año de libertad, ideas nuevas y gente nueva: buscas cambios, experimentos y una comunidad afín. "
           "Vale la pena permitirte ser distinto de lo que los demás esperan de ti.",
    "Pis": "Es un año de sensibilidad, intuición e inspiración: percibes a las personas y los ambientes con más "
           "finura y necesitas más silencio, creatividad y tiempo para recuperarte. Ayuda proteger tus límites y "
           "confiar en tu voz interior.",
}

# El Ascendente de la revolución solar en una casa de la carta natal (sigue a «Cae en tu casa natal {N}.»)
ASC_NATAL_HOUSE = {
    1: "El año te devuelve a ti: tu imagen, cómo te sientes y cómo te presentas se renuevan. Buen momento para "
       "empezar un ciclo nuevo y decir con claridad lo que quieres.",
    2: "El año saca a la luz el dinero, los recursos y la sensación de tu propio valor: ayuda mirar en qué te apoyas "
       "y qué te importa de verdad.",
    3: "El año saca a la luz la comunicación, el aprendizaje y las personas de tu entorno. Las conversaciones, la "
       "escritura, los viajes cortos y tu relación con hermanos o vecinos importan más que de costumbre.",
    4: "El año saca a la luz el hogar, la familia y las raíces: puede haber cambios en el lugar donde vives, en tu "
       "relación con las personas cercanas o un trabajo más hondo con lo que te da sostén interior.",
    5: "El año saca a la luz la creatividad, la alegría, el amor y los hijos: vale la pena darte más juego, placer y "
       "expresión personal.",
    6: "El año saca a la luz el trabajo, tu ritmo diario y tu salud: buen momento para ordenar tu rutina, tus "
       "hábitos y tu manera de cuidar el cuerpo.",
    7: "El año saca a la luz las relaciones de pareja y de colaboración: los vínculos cercanos, el trabajo en "
       "conjunto y los acuerdos se vuelven el tema principal, y las otras personas te devuelven tu propio reflejo.",
    8: "El año saca a la luz lo profundo: la intimidad, el dinero compartido, la confianza y los cambios interiores "
       "hondos. Ayuda mirar con honestidad qué pide cambiar.",
    9: "El año saca a la luz una mirada más amplia: estudios, viajes, filosofía y todo lo que da sentido.",
    10: "El año saca a la luz tu vocación y tu carrera: el mundo te ve con más claridad, y es buen momento para "
        "fijarte metas más ambiciosas y responsabilizarte de tu camino.",
    11: "El año saca a la luz a los amigos, las comunidades y los sueños de futuro: la gente nueva y los proyectos "
        "compartidos te ayudan a entender hacia dónde vas.",
    12: "El año saca a la luz tu mundo interior: descanso, reflexión, cierre de etapas y preparación para un ciclo "
        "nuevo. La quietud de este año no es vacío, sino recuperación.",
}

# El Sol de la revolución solar en una casa de la revolución solar
SUN_HOUSE = {
    1: "El Sol de la revolución solar en la casa 1 hace de este año tu nuevo comienzo personal: estás en el centro de "
       "tu propia vida, y mucho depende de tu iniciativa. Buen momento para cuidarte, renovar tu imagen y decir con "
       "claridad lo que quieres.",
    2: "El Sol de la revolución solar en la casa 2 dirige tu energía al dinero, los recursos y el valor que te das: "
       "este año importa fortalecer tu base material y tomar conciencia de lo que valoras. Vale la pena notar cómo "
       "tus habilidades podrían traerte ingresos.",
    3: "El Sol de la revolución solar en la casa 3 hace de este un año de comunicación y aprendizaje: más "
       "conversaciones, mensajes, viajes cortos y conocimientos nuevos. Ayuda hablar, escribir y compartir ideas.",
    4: "El Sol de la revolución solar en la casa 4 dirige tu atención hacia casa: la familia, el hogar y tu mundo "
       "interior pasan a primer plano. Este año conviene invertir en tus raíces y en tu sensación de seguridad.",
    5: "El Sol de la revolución solar en la casa 5 invita a la creatividad, la alegría y el amor: este año es para lo "
       "que te llena el corazón. Vale la pena permitirte el juego, los pasatiempos, el romance y el tiempo con los "
       "niños.",
    6: "El Sol de la revolución solar en la casa 6 dirige tu energía al trabajo, a tu ritmo diario y a tu salud: este "
       "año mucho pasa por las tareas cotidianas. Ayuda armar una rutina que te sostenga en lugar de agotarte.",
    7: "El Sol de la revolución solar en la casa 7 pone las relaciones en el centro del año: las alianzas, el "
       "matrimonio, la colaboración y los acuerdos. Este año aprendes mucho de ti a través de otras personas.",
    8: "El Sol de la revolución solar en la casa 8 hace el año más profundo: la intimidad, la confianza, los recursos "
       "compartidos y los cambios interiores pasan a primer plano. Es un año en que puedes soltar lo viejo y "
       "encontrar una fuerza nueva.",
    9: "El Sol de la revolución solar en la casa 9 amplía tus horizontes: viajes, estudios, nuevas convicciones y "
       "búsqueda de sentido. Este año quieres ver más lejos y salir de lo conocido.",
    10: "El Sol de la revolución solar en la casa 10 pone la carrera y la vocación en primer plano: este año se te ve "
        "más, y tus esfuerzos se reconocen con más facilidad. Buen momento para metas ambiciosas.",
    11: "El Sol de la revolución solar en la casa 11 dirige tu energía a los amigos, las comunidades y los sueños: "
        "este año importan las personas que comparten tu camino y tus planes de futuro.",
    12: "El Sol de la revolución solar en la casa 12 hace el año más silencioso y más hacia dentro: más necesidad de "
        "descanso, reflexión y cierre de historias viejas. Es una preparación para un ciclo nuevo, y la fuerza de "
        "este año está en escucharte.",
}

# La Luna de la revolución solar en un signo (sigue al título «La Luna de la revolución solar en {signo}»)
MOON_SIGN = {
    "Ari": "Este año los sentimientos son rápidos y ardientes: las emociones se encienden y pasan igual de rápido. "
           "La calma llega con la acción, el movimiento y la posibilidad de decidir por tu cuenta, y conviene notar "
           "la impaciencia antes de que se vuelva brusquedad.",
    "Tau": "Este año los sentimientos son más estables y cálidos: buscas fiabilidad, comodidad física y placeres sin "
           "prisa. La buena comida, la naturaleza, las cosas bonitas y las personas en quienes confías te sostienen.",
    "Gem": "Este año los sentimientos son vivos y cambiantes: tu ánimo varía con las noticias, las conversaciones y "
           "los pensamientos. Ayuda poner en palabras lo que vives y, de vez en cuando, tomarte un descanso del "
           "exceso de información.",
    "Can": "Este año los sentimientos son hondos y tiernos: necesitas más el hogar, la familia y la calidez de las "
           "personas cercanas. Ayuda permitirte la vulnerabilidad y cuidarte con el mismo esmero con que cuidas a los "
           "demás.",
    "Leo": "Este año los sentimientos son generosos y luminosos: buscas calidez, atención y alegría, y el corazón se "
           "abre con más facilidad. La creatividad, el juego y el reconocimiento sincero te llenan, y conviene notar "
           "cuándo la necesidad de aplausos se vuelve demasiado fuerte.",
    "Vir": "Este año los sentimientos son más contenidos y prácticos: el orden, las tareas útiles y el cuidado del "
           "cuerpo te dan calma. Vale la pena tratar con más suavidad tus propias imperfecciones.",
    "Lib": "Este año los sentimientos buscan armonía: importan la paz en las relaciones, la belleza alrededor y la "
           "sensación de dar y recibir. Ayuda notar cuándo el deseo de evitar conflictos deja de lado tus "
           "necesidades reales.",
    "Sco": "Este año los sentimientos son hondos y fuertes: quieres menos superficialidad y más cercanía y "
           "honestidad reales. Las emociones pueden ser intensas, y vivirlas hasta el final es lo que te da fuerza.",
    "Sag": "Este año los sentimientos piden espacio y esperanza: los viajes, los estudios, las experiencias nuevas y "
           "la fe en algo mejor levantan tu ánimo. Este año los límites estrechos se soportan peor que de costumbre.",
    "Cap": "Este año los sentimientos son más contenidos y enfocados: la sensación de control, los planes y los "
           "logros te dan calma. Ayuda dejar espacio para el descanso y no guardarte todo.",
    "Aqu": "Este año los sentimientos piden libertad: quieres estar entre gente afín y conservar tu propio espacio. "
           "Ayudan los amigos, las ideas nuevas y la posibilidad de ser tú sin las expectativas ajenas.",
    "Pis": "Este año los sentimientos son delicados y compasivos: captas con facilidad el ánimo de los demás y el "
           "ambiente a tu alrededor. La creatividad, la música, el silencio y los sueños te llenan, y conviene "
           "proteger tus límites para no diluirte en los sentimientos ajenos.",
}

# La Luna de la revolución solar en una casa de la revolución solar (sigue al título «… en la casa {N}»)
MOON_HOUSE = {
    1: "Este año los sentimientos están a flor de piel: tu ánimo se nota más, y quieres que se tengan en cuenta tus "
       "necesidades. Ayuda reconocer con honestidad lo que sientes.",
    2: "Este año tu calma emocional está muy ligada a la estabilidad material: una base económica y cosas agradables "
       "a tu alrededor te dan sensación de seguridad.",
    3: "Este año los sentimientos buscan palabras: las conversaciones, los mensajes y las personas cercanas te ayudan "
       "a procesar tus emociones. Ayuda compartir lo que tienes en la cabeza.",
    4: "La Luna está en su área natural: este año el hogar, la familia y la calidez importan especialmente. Tu propio "
       "espacio y el tiempo con las personas cercanas te dan calma interior.",
    5: "Este año tu corazón se abre a la alegría: la creatividad, el romance, el juego y los niños te llenan "
       "emocionalmente. Vale la pena darte tiempo para lo que te hace feliz.",
    6: "Este año tu ánimo depende de tu ritmo diario: la rutina, el trabajo y el cuidado del cuerpo influyen en cómo "
       "te sientes. Ayuda notar qué te desgasta y qué te sostiene.",
    7: "Este año los sentimientos se abren en las relaciones: las personas cercanas y quien está a tu lado importan "
       "especialmente, y buscas un intercambio emocional de ida y vuelta.",
    8: "Este año los sentimientos son más hondos e intensos: la confianza, la intimidad y los asuntos compartidos te "
       "tocan con más fuerza que de costumbre. Ayuda permitirte sentir lo que surge y no guardártelo.",
    9: "Este año tu alma pide espacio: los viajes, los conocimientos nuevos y la búsqueda de sentido te alimentan "
       "emocionalmente. Vale la pena permitirte ir más allá de tus límites habituales.",
    10: "Este año los sentimientos están ligados a tu carrera y a cómo te ven los demás: importa sentir que tu "
        "trabajo le habla a tu corazón. Tus emociones se notan más hacia afuera.",
    11: "Este año los amigos y la comunidad te dan sostén emocional: ayuda estar entre personas con quienes te "
        "sientes a gusto y alimentar tus sueños.",
    12: "Este año los sentimientos son más silenciosos y profundos: más necesidad de soledad, descanso y trabajo "
        "interior. Ayuda dejar tiempo para el silencio y la recuperación.",
}

# Un planeta en una casa angular de la revolución solar: ANGULAR[planeta][casa]
ANGULAR = {
    "Mercury": {
        1: "Mercurio en la casa 1 de la revolución solar hace de este un año de pensamientos y palabras: hablas, "
           "preguntas y aprendes más. Es bueno para estudiar, escribir y hacer contactos nuevos.",
        4: "Mercurio en la casa 4 de la revolución solar lleva las conversaciones y los planes a casa: piensas mucho "
           "en la familia, en el lugar donde vives o en una mudanza. Ayuda hablar abiertamente con las personas "
           "cercanas.",
        7: "Mercurio en la casa 7 de la revolución solar refuerza el diálogo en las relaciones: los acuerdos, los "
           "contratos y las conversaciones con quien está a tu lado importan especialmente.",
        10: "Mercurio en la casa 10 de la revolución solar dirige tus pensamientos y tus palabras a la carrera: las "
            "negociaciones, las presentaciones, la escritura y el aprendizaje ligado al trabajo se vuelven "
            "importantes.",
    },
    "Venus": {
        1: "Venus en la casa 1 de la revolución solar suma encanto y soltura al año: buscas belleza, armonía y "
           "encuentros agradables. Buen momento para cuidarte con cariño.",
        4: "Venus en la casa 4 de la revolución solar llena de calidez el hogar y la familia: buscas comodidad, "
           "armonía con las personas cercanas y belleza en tu propio espacio.",
        7: "Venus en la casa 7 de la revolución solar favorece las relaciones: el amor, las alianzas y la "
           "colaboración fluyen con más facilidad, y son posibles encuentros importantes.",
        10: "Venus en la casa 10 de la revolución solar trae buena disposición y apoyo a tu carrera: la gente nota y "
            "valora tu gusto y tu facilidad para llevarte bien con los demás.",
    },
    "Mars": {
        1: "Marte en la casa 1 de la revolución solar le da energía y determinación al año: quieres actuar, defender "
           "lo tuyo y emprender cosas nuevas. Ayuda darle a esa fuerza una salida en el movimiento para que no se "
           "convierta en prisa.",
        4: "Marte en la casa 4 de la revolución solar lleva energía a los asuntos de casa: una remodelación, una "
           "mudanza o cambios activos en la familia. Conviene vigilar con suavidad la tensión con las personas "
           "cercanas.",
        7: "Marte en la casa 7 de la revolución solar aviva las relaciones: más pasión, y también más discusiones. "
           "Una conversación honesta y abierta ayuda a convertir la tensión en acción conjunta.",
        10: "Marte en la casa 10 de la revolución solar dirige tu energía a la carrera: es un año de ambición, "
            "competencia y pasos decididos hacia tus metas.",
    },
    "Jupiter": {
        1: "Júpiter en la casa 1 de la revolución solar abre un año de optimismo y oportunidades nuevas: más fe en ti "
           "y más ganas de crecer. Vale la pena aprovechar las ocasiones sin olvidar la medida.",
        4: "Júpiter en la casa 4 de la revolución solar le da más espacio a tu hogar: son posibles mejores "
           "condiciones de vivienda, un nuevo miembro en la familia o una sensación más honda de seguridad.",
        7: "Júpiter en la casa 7 de la revolución solar favorece las alianzas: uniones que salen bien, apoyo de los "
           "demás y relaciones nuevas que amplían tu mundo.",
        10: "Júpiter en la casa 10 de la revolución solar apoya tu carrera: crecimiento, reconocimiento y nuevas "
            "oportunidades profesionales. Es un buen año para apuntar más alto.",
    },
    "Saturn": {
        1: "Saturno en la casa 1 de la revolución solar hace el año más serio: más responsabilidad, madurez y "
           "necesidad de autodisciplina. Lo que construyas este año será una base sólida.",
        4: "Saturno en la casa 4 de la revolución solar te pide reforzar tus cimientos: responsabilidad por el hogar o "
           "la familia, poner en orden tu espacio y tu sostén interior.",
        7: "Saturno en la casa 7 de la revolución solar pone a prueba la solidez de las relaciones: importan la "
           "honestidad, los acuerdos y las decisiones maduras. Lo que resista este año se volverá más fiable.",
        10: "Saturno en la casa 10 de la revolución solar significa un año de trabajo serio en tu carrera: más "
            "obligaciones, y también una ocasión para consolidar lo logrado.",
    },
    "Uranus": {
        1: "Urano en la casa 1 de la revolución solar trae un año de cambios y libertad: quieres renovarte, renovar tu "
           "imagen y tu manera de vivir. Este año lo inesperado te empuja a vivir como quieres y no por "
           "costumbre.",
        4: "Urano en la casa 4 de la revolución solar puede cambiar el funcionamiento de tu hogar. Son posibles una "
           "mudanza, circunstancias nuevas en la familia o ganas de más libertad en tu propio espacio.",
        7: "Urano en la casa 7 de la revolución solar trae sorpresas a las relaciones: gente nueva, cambios en las "
           "alianzas y necesidad de más libertad junto a otras personas.",
        10: "Urano en la casa 10 de la revolución solar puede cambiar tu camino profesional: oportunidades "
            "inesperadas, nuevas direcciones y ganas de trabajar a tu manera.",
    },
    "Neptune": {
        1: "Neptuno en la casa 1 de la revolución solar hace el año más sensible y soñador: más inspiración e "
           "intuición, límites menos claros. Ayuda ahorrar fuerzas y confiar en tu percepción interior.",
        4: "Neptuno en la casa 4 de la revolución solar envuelve el hogar y la familia en un ambiente sutil. Más "
           "necesidad de soledad y armonía, y algunos asuntos domésticos pueden quedar sin resolver.",
        7: "Neptuno en la casa 7 de la revolución solar le da a las relaciones romance y compasión: importa ver a la "
           "persona que está a tu lado como es, y no solo como te gustaría verla.",
        10: "Neptuno en la casa 10 de la revolución solar te invita a buscar sentido e inspiración en tu trabajo: es "
            "bueno para profesiones creativas y de cuidado, y ayuda aclarar tus metas de vez en cuando.",
    },
    "Pluto": {
        1: "Plutón en la casa 1 de la revolución solar hace de este un año de renovación profunda. Cambia la forma "
           "en que te ves, y ganas más fuerza interior.",
        4: "Plutón en la casa 4 de la revolución solar toca tus raíces: las historias familiares, el hogar y tu "
           "sensación más honda de seguridad cambian desde la base.",
        7: "Plutón en la casa 7 de la revolución solar intensifica las relaciones. Salen a la superficie temas de "
           "confianza, poder e intimidad, y los vínculos pueden cambiar a fondo.",
        10: "Plutón en la casa 10 de la revolución solar puede cambiar a fondo tu carrera y tu lugar en el mundo: es "
            "un año de influencia, responsabilidad y replanteamiento de metas.",
    },
}

# --- aspectos de la revolución solar a la carta natal --------------------------------------------------------------
NATAL_TITLE = "La revolución solar y tu carta natal"
NATAL_INTRO = ("Aspectos de hasta 3° de los planetas de la revolución solar a los planetas y puntos de tu carta natal. "
               "Muestran qué lados de tu naturaleza toca más este año. El Sol de la revolución solar está cada año en "
               "su lugar natal, y Urano, Neptuno y Plutón se mueven despacio y se describen en los tránsitos. Por eso "
               "aquí se incluyen estos puntos de la revolución solar: la Luna, Mercurio, Venus, Marte, Júpiter, "
               "Saturno, el Ascendente y el MC.")
NATAL_NONE = ("Este año los planetas de la revolución solar no forman aspectos cercanos con tu carta natal. El año "
              "transcurre de forma más pareja, y sus temas se despliegan sobre todo a través de las casas de la "
              "revolución solar.")
YEAR_RULER_HOUSE = {
    1: "El regente del año en la casa 1 de la revolución solar vuelve a poner el foco en ti: el año pide decisiones "
       "personales, cuidado del cuerpo y quizá un estilo nuevo. En la práctica: Fíjate tus propias metas para el "
       "año y no pospongas lo que hace tiempo quieres empezar por tu cuenta.",
    2: "El regente del año en la casa 2 de la revolución solar: el año gira en torno al dinero, los ingresos, las "
       "pertenencias y la autoestima. En la práctica: Haz un plan financiero para el año e invierte en habilidades "
       "por las que la gente te pague con gusto.",
    3: "El regente del año en la casa 3 de la revolución solar: el año está lleno de conversaciones, aprendizaje, "
       "viajes cortos y trato con hermanos o vecinos. En la práctica: Inscríbete en un curso corto o empieza a "
       "escribir, y revisa con cuidado documentos y acuerdos.",
    4: "El regente del año en la casa 4 de la revolución solar: los acontecimientos principales del año tienen que "
       "ver con el hogar, la familia, el lugar donde vives y tus padres. En la práctica: Planifica lo que hay que "
       "hacer en casa y el tiempo con tu familia, y arma en casa un rincón tranquilo para ti.",
    5: "El regente del año en la casa 5 de la revolución solar: el año habla de alegría, creatividad, amor e hijos. "
       "En la práctica: Reserva tiempo para un pasatiempo o un proyecto creativo y permítete disfrutar sin culpa.",
    6: "El regente del año en la casa 6 de la revolución solar: el año gira en torno al trabajo, la rutina y la "
       "salud. En la práctica: Ordena tu agenda diaria, hazte chequeos preventivos y pon en orden tus asuntos de "
       "trabajo.",
    7: "El regente del año en la casa 7 de la revolución solar: el año pasa por las alianzas — el matrimonio, las "
       "uniones de negocios, los tratos y a veces los desacuerdos abiertos. En la práctica: Haz acuerdos claros y "
       "por escrito, y si compartes la vida con alguien, conversen sobre sus planes comunes para el año.",
    8: "El regente del año en la casa 8 de la revolución solar: el año toca el dinero compartido, los préstamos, la "
       "intimidad y los cambios profundos. En la práctica: Pon en orden tus deudas y tus finanzas compartidas y "
       "suelta lo que ya terminó.",
    9: "El regente del año en la casa 9 de la revolución solar: el año te llama a estudiar, viajar y revisar tus "
       "ideas. En la práctica: Planifica un viaje o un curso y busca a un maestro o un libro que amplíe tu visión "
       "del mundo.",
    10: "El regente del año en la casa 10 de la revolución solar: el año habla de carrera, posición y logros "
        "visibles. En la práctica: Fíjate una meta profesional para el año y prepárate para asumir más "
        "responsabilidad.",
    11: "El regente del año en la casa 11 de la revolución solar: el año pasa por los amigos, los equipos y los "
        "planes de futuro. En la práctica: Súmate a comunidades y proyectos compartidos, y nombra un sueño que "
        "quieras acercar este año.",
    12: "El regente del año en la casa 12 de la revolución solar: el año es más silencioso y más vuelto hacia dentro "
        "— descanso, balance, procesar sentimientos. En la práctica: Planifica más tiempo para recuperarte y termina "
        "tareas viejas en lugar de asumir muchas nuevas a la vez.",
}

SUN_STEP = {
    1: "En la práctica: Elige una meta personal para el año —tu cuerpo, tu estilo, un proyecto nuevo— y empieza en el "
       "primer mes después de tu cumpleaños.",
    2: "En la práctica: Decide cuánto quieres ganar y ahorrar este año, y mira por qué te paga la gente con más gusto.",
    3: "En la práctica: Hazte el hábito de aprender algo nuevo cada semana y de anotar tus ideas, y no pospongas las "
       "conversaciones importantes.",
    4: "En la práctica: Dedica el año a hacer tu casa más cómoda y a tus relaciones familiares; hasta un pequeño "
       "arreglo o una cena juntos cuenta.",
    5: "En la práctica: Empieza el proyecto creativo o el pasatiempo que llevas tiempo posponiendo, y haz algo solo "
       "por gusto cada semana.",
    6: "En la práctica: Elige dos o tres hábitos saludables para el año —sueño, movimiento, comida— e incorpóralos "
       "poco a poco.",
    7: "En la práctica: Presta atención a las relaciones y los acuerdos; si compartes la vida con alguien, conversen "
       "sobre lo que cada quien espera de este año.",
    8: "En la práctica: Revisa las finanzas compartidas, las deudas y los seguros, y permítete soltar lo que ya "
       "cumplió su ciclo.",
    9: "En la práctica: Planifica un viaje o un curso que amplíe tus horizontes, y anota al comienzo del año en qué "
       "crees.",
    10: "En la práctica: Pon en palabras una meta profesional para el año y muestra tus resultados a las personas de "
        "quienes depende tu crecimiento.",
    11: "En la práctica: Busca gente afín —un club, un equipo, una comunidad— y anota un sueño que quieras acercar "
        "antes de tu próximo cumpleaños.",
    12: "En la práctica: Deja más tiempo libre en tu agenda, haz balance de los últimos años y ahorra fuerzas para el "
        "ciclo nuevo.",
}

MOON_STEP = {
    1: "En la práctica: Los días de cansancio no te cargues de más, y di sin rodeos qué necesitas en ese momento.",
    2: "En la práctica: Ten un pequeño colchón de dinero —este año da especial tranquilidad— y no compres cosas para "
       "espantar la tristeza.",
    3: "En la práctica: Habla de tus sentimientos con las personas cercanas o lleva un diario; así las emociones de "
       "este año se vuelven más claras.",
    4: "En la práctica: Pasa más tiempo en casa y con tu familia, y si puedes, arma un rincón en casa solo para ti.",
    5: "En la práctica: Date pequeños placeres cada semana: un paseo, algo creativo, tiempo con niños o con alguien "
       "a quien quieres.",
    6: "En la práctica: Cuida tu sueño y tu alimentación; este año el cuerpo es el primero en mostrar que lo estás "
       "pasando mal emocionalmente.",
    7: "En la práctica: Di sin rodeos a las personas cercanas qué te falta, y no esperes que adivinen tu ánimo sin "
       "palabras.",
    8: "En la práctica: Para las conversaciones francas elige a personas en quienes de verdad confías, y date tiempo "
       "para los sentimientos fuertes.",
    9: "En la práctica: Cuando todo te quede estrecho, cambia de ambiente: un viaje o incluso un camino nuevo a casa "
       "te devuelve el equilibrio.",
    10: "En la práctica: Separa las preocupaciones del trabajo de las personales, y no dejes que las opiniones ajenas "
        "en el trabajo marquen tu ánimo.",
    11: "En la práctica: Mantente cerca de los amigos con quienes sientes calidez, y no temas pedir apoyo.",
    12: "En la práctica: Antes de dormir, pasa al papel los pensamientos inquietantes, y toma las decisiones "
        "importantes de día, después de descansar.",
}

# La fase lunar de la revolución solar: el ángulo Luna–Sol (ocho fases de 45°, como en la carta natal)
SR_PHASE_TITLE = "La fase lunar de la revolución solar: {name}"
SR_PHASE_LINE = ("La Luna de la revolución solar ha recorrido {angle}° de su ciclo desde la Luna nueva (el ciclo "
                 "completo son 360°).")
SR_PHASE = [
    ("un año de Luna nueva", "El año es como el comienzo de un ciclo nuevo: aparecen planes nuevos, y los resultados "
                             "llegarán después. En la práctica: Empieza cosas y pruébalas sin esperar resultados "
                             "rápidos."),
    ("un año de Luna creciente", "Un año en que lo nuevo apenas se abre paso entre los viejos hábitos y las dudas. "
                                 "En la práctica: Protege tus planes de la crítica ajena y da pasos pequeños cada "
                                 "día."),
    ("un año de cuarto creciente", "Un año de acción y decisiones: tendrás que superar obstáculos y elegir. En la "
                                   "práctica: No pospongas las decisiones importantes, y divide los grandes cambios "
                                   "en pasos concretos."),
    ("un año de Luna gibosa", "Un año de pulir: lo que ya empezaste necesita mejoras y paciencia. En la práctica: "
                              "Dale forma a tus tareas, y decide de antemano cuándo estará «bastante bien»."),
    ("un año de Luna llena", "La Luna y el Sol de la revolución solar están frente a frente: el año trae resultados, "
                             "claridad y encuentros en que mucho se vuelve visible. En la práctica: Haz balance, "
                             "muestra lo que hiciste y busca el equilibrio entre tus deseos y las necesidades de las "
                             "personas cercanas."),
    ("un año de Luna diseminante", "Un año para compartir la experiencia: enseñar, contar, transmitir lo que hiciste. "
                                   "En la práctica: Dale a tu experiencia una forma que se pueda compartir: una "
                                   "clase, un texto, un consejo."),
    ("un año de cuarto menguante", "Un año de revisión: las viejas creencias y tareas ya no encajan, y quieres un "
                                   "cambio. En la práctica: Revisa tus compromisos y deja lo que ya no es tuyo."),
    ("un año de Luna balsámica", "La Luna de la revolución solar está cerrando su ciclo antes de una nueva Luna "
                                 "nueva: es un año de cerrar un ciclo, de silencio y de preparación para algo nuevo. "
                                 "En la práctica: Termina lo que empezaste, descansa y escucha las ideas que "
                                 "aparecen en el silencio."),
]

# Planetas en los ángulos de la revolución solar: un paso práctico
ANGULAR_STEP = {
    "Mercury": "En la práctica: Este año revisa con cuidado documentos y acuerdos, y anota las ideas mientras están "
               "frescas.",
    "Venus": "En la práctica: Planifica encuentros, celebraciones y belleza en lo cotidiano; este año te sostienen más "
             "que de costumbre.",
    "Mars": "En la práctica: Dale a tu energía una salida en el deporte o el trabajo físico, y no tomes decisiones "
            "con enojo.",
    "Jupiter": "En la práctica: Aprovecha las oportunidades, contrasta las promesas con los números y no te cargues "
               "de demasiado.",
    "Saturn": "En la práctica: Asume responsabilidades poco a poco, planifica con margen y no olvides descansar.",
    "Uranus": "En la práctica: Deja espacio en tus planes para las sorpresas, y no derribes lo viejo antes de que "
              "aparezca lo nuevo.",
    "Neptune": "En la práctica: Comprueba los hechos antes de confiar, y dale a tu imaginación una salida en la "
               "creatividad o la música.",
    "Pluto": "En la práctica: Fíjate en lo que pide un cambio profundo, y cámbialo con conciencia, paso a paso, y no "
             "a la fuerza.",
}

# El consejo principal de un aspecto cuando texts_solar_art_es.MAIN_STEP no tiene uno
SR_STEP = {
    "Moon": {
        "conj": "En la práctica: Escucha con atención lo que sientes al respecto y no se lo ocultes a las personas "
                "cercanas.",
        "soft": "En la práctica: Apóyate en este sostén cuando sientas cansancio; aquí te cuesta menos recuperarte.",
        "hard": "En la práctica: Cuando las emociones suban, haz una pausa y cuida primero tu sueño y tu calma.",
    },
    "Mercury": {
        "conj": "En la práctica: Anota tus pensamientos e ideas; este año dan especialmente en el blanco.",
        "soft": "En la práctica: Aprovecha tu soltura para conversar y aprender, y ponte de acuerdo en lo importante.",
        "hard": "En la práctica: Vuelve a preguntar y aclara antes de sacar conclusiones, y no discutas con prisa.",
    },
    "Venus": {
        "conj": "En la práctica: Trae belleza y encuentros agradables a tu vida; este año te llenan.",
        "soft": "En la práctica: Aprovecha el año para reconciliarte, conocer gente y todo lo que da placer.",
        "hard": "En la práctica: Aclara con honestidad qué quieres antes de ceder por la paz o gastar por impulso.",
    },
    "Mars": {
        "conj": "En la práctica: Emprende las cosas con energía, y date una salida física para que el impulso no se "
                "vuelva irritación.",
        "soft": "En la práctica: Este año la determinación funciona bien: empieza lo que llevas tiempo posponiendo.",
        "hard": "En la práctica: En una discusión haz una pausa antes de responder, y canaliza la tensión en el "
                "deporte o el trabajo.",
    },
    "Jupiter": {
        "conj": "En la práctica: Ábrete a nuevas oportunidades, y cuida no prometer de más.",
        "soft": "En la práctica: Di «sí» a las ocasiones que se presentan; este año a menudo salen bien.",
        "hard": "En la práctica: Mantén la medida, porque es fácil excederse, tanto en gastos como en expectativas.",
    },
    "Saturn": {
        "conj": "En la práctica: Asume responsabilidades poco a poco y planifica con margen.",
        "soft": "En la práctica: Construye a largo plazo; este año el esfuerzo da resultados duraderos.",
        "hard": "En la práctica: No te exijas todo de una vez; divide la tarea en pasos y celebra cada uno.",
    },
    "Ascendant": {
        "conj": "En la práctica: Muestra abiertamente esta parte de ti; este año la gente la nota a primera vista.",
        "soft": "En la práctica: Aprovecha lo fácil que te resulta este año mostrar este lado tuyo, y prueba cosas "
                "nuevas.",
        "hard": "En la práctica: Fíjate dónde el estilo del año choca con tu manera habitual de actuar, y busca un "
                "punto medio en lugar de los extremos.",
    },
    "Medium_Coeli": {
        "conj": "En la práctica: Vincula este lado tuyo con tu trabajo o tu papel público; este año puede volverse "
                "parte de tu carrera.",
        "soft": "En la práctica: Usa este apoyo para dar pasos profesionales y lograr resultados visibles.",
        "hard": "En la práctica: Busca formas de combinar las exigencias del trabajo con esta parte de ti, y no "
                "sacrifiques una por la otra.",
    },
}
