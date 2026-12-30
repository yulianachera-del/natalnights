"""«Tu mes» en español (28.12.2026): los mismos sucesos que texts_month (es_month.py los arma con los datos de
month.py), escritos en español con la misma voz práctica: textos cortos, porque los tránsitos rápidos duran de uno a
tres días. Se habla de «tú», sin género de quien lee; neutral latinoamericano, comillas «…».

es_month.transit_item arma cada suceso así:
  1) la casa por la que va el planeta del cielo: «{Planeta} recorre tu casa N, así que {HOUSE_FOCUS}»;
  2) el aspecto a un punto de la carta: «Ese día {VERB} {POINT}, que muestra {POINT_ROLE}»;
  3) la casa de ese punto en la carta natal: «En tu carta natal, la Luna está en la casa N, así que se trata de
     {HOUSE_ABOUT}»;
  4) la conclusión «Por eso {RESULT}» y un consejo.
Marte tiene textos propios (MARS_TEXT, MARS_STEP), como en inglés: en ucraniano vienen de los tránsitos, que en
español todavía no están. Las tablas en minúscula son fragmentos de frases (FRAGMENT_TABLES).
"""

TITLE = "Tu mes"
LEAD = "Un calendario de 30 días: por dónde va la Luna y qué días son especiales para tu carta."
BUTTON = "Calcular el mes"
DAY_LABEL = "Primer día"
DAY_HELP = "El calendario empieza este día y abarca 30 días."
EMPTY = ("Elige el primer día y haz clic en «Calcular el mes». Verás un calendario de 30 días: por cuál de tus casas "
         "va la Luna, los aspectos exactos del Sol, Mercurio, Venus y Marte a tu carta, la luna nueva y la luna "
         "llena, y los días en que un planeta cambia de dirección.")
HINT = "Haz clic en un día para ver sus sucesos debajo del calendario."
QUIET_DAY = "Este día no hay aspectos especiales: la Luna simplemente sigue su camino por tus casas."
QUIET_DAYS = "Días sin aspectos especiales, en que la Luna simplemente sigue su camino por tus casas: {days}."   # PDF
SLOW_NOTE = ("Los planetas lentos (de Júpiter a Plutón) actúan a lo largo de meses, no de días: se explican en el paso "
             "«Tu año · tránsitos», en «El cielo en la fecha elegida».")
SLOW_LINK = "«Tu año · tránsitos»"
ACCURACY = ("Los días van según la hora de tu computadora. La casa de la Luna es la del mediodía UTC; la luna nueva y "
            "la luna llena tienen precisión de un día. El día en que un planeta cambia de dirección sale del momento "
            "exacto que calcula la biblioteca.")
STEPS_LABEL = "Alrededor del {day}"
WEEKDAYS = ["lun", "mar", "mié", "jue", "vie", "sáb", "dom"]
WEEKDAYS_FULL = ["lunes", "martes", "miércoles", "jueves", "viernes", "sábado", "domingo"]
LEGEND = [("soft", "apoyo"), ("conj", "conjunción"), ("hard", "tensión")]
LEGEND_MOON_HOUSE = "la casa de tu carta por la que va la Luna"
LEGEND_MOON_SIGN = "el signo en que está la Luna"
LEGEND_NEW, LEGEND_FULL, LEGEND_STATION = "luna nueva", "luna llena", "un planeta cambia de dirección"
LEGEND_INGRESS = "el Sol pasa a tu siguiente casa"
MOON_IN_HOUSE = "La Luna en tu casa {h}"
MOON_IN_SIGN = "La Luna {loc}"

NAME = {"Sun": "Sol", "Moon": "Luna", "Mercury": "Mercurio", "Venus": "Venus", "Mars": "Marte",
        "Jupiter": "Júpiter", "Saturn": "Saturno", "Uranus": "Urano", "Neptune": "Neptuno", "Pluto": "Plutón",
        "Ascendant": "Ascendente", "Medium_Coeli": "MC"}
THE = {"Sun": "el Sol", "Moon": "la Luna", "Ascendant": "el Ascendente", "Medium_Coeli": "el MC"}   # «el Sol recorre»
ASPECT = {"conjunction": "conjunción", "sextile": "sextil", "square": "cuadratura", "trine": "trígono",
          "opposition": "oposición"}

# El punto de la carta y lo que muestra: «… tu Luna natal, que muestra qué necesitas para sentirte a gusto»
POINT = {"Sun": "tu Sol natal", "Moon": "tu Luna natal", "Mercury": "tu Mercurio natal",
         "Venus": "tu Venus natal", "Mars": "tu Marte natal", "Jupiter": "tu Júpiter natal",
         "Saturn": "tu Saturno natal", "Uranus": "tu Urano natal", "Neptune": "tu Neptuno natal",
         "Pluto": "tu Plutón natal", "Ascendant": "tu Ascendente", "Medium_Coeli": "tu MC"}
WHICH = {"Ascendant": "el punto que muestra", "Medium_Coeli": "el punto que muestra"}       # el resto: «que muestra»
POINT_ROLE = {
    "Sun": "en qué pones tu energía y qué quieres para ti",
    "Moon": "qué necesitas para sentirte a gusto",
    "Mercury": "cómo piensas y cómo llegas a acuerdos",
    "Venus": "qué te resulta agradable y valioso",
    "Mars": "cómo actúas y cómo te defiendes",
    "Jupiter": "dónde quieres crecer",
    "Saturn": "dónde asumes responsabilidades",
    "Uranus": "dónde necesitas libertad y cambio",
    "Neptune": "dónde sueñas y percibes las cosas con más finura",
    "Pluto": "dónde están tus sentimientos más hondos y tus ganas de control",
    "Ascendant": "cómo empiezas cosas nuevas y qué impresión causas",
    "Medium_Coeli": "tu rumbo profesional y tu lugar entre la gente",
}

# Cómo está el planeta del cielo respecto al punto
VERB = {"trine": "forma un ángulo armónico con {point}", "sextile": "forma un ángulo armónico con {point}",
        "square": "forma un ángulo tenso con {point}", "opposition": "queda frente a {point}",
        "conjunction": "se une a {point}", "conjunction_angle": "cruza {point}"}
SENTENCE_ASPECT = "Ese día {subject}{verb}, {which} {role}."       # {subject}: «» tras la frase de la casa o «Mercurio »
SENTENCE_ASPECT_SAME = "Ese mismo día, {planet} también {verb}, {which} {role}."   # segundo suceso del mismo planeta
SENTENCE_HOUSE = "{Planet} recorre tu casa {h}, así que {focus}."
SENTENCE_HOUSE_AGAIN = "{Planet} sigue recorriendo tu casa {h}, como alrededor del {first}."
SENTENCE_NATAL = "En tu carta natal, {point} está en la casa {h}, así que se trata de {about}."
SENTENCE_RESULT = "Por eso {result}."
AGAIN = ("Otra vez, {planet} {verb}, como alrededor del {prev}. Así que puedes volver a lo que se abrió entonces y "
         "terminar lo que empezaste.")

# La casa del punto en la carta natal: «así que se trata de …»
HOUSE_ABOUT = {
    1: "ti: cómo te sientes, cómo te ves y los comienzos nuevos", 2: "el dinero, los ingresos y tu valía",
    3: "las conversaciones, el aprendizaje y la gente de tu entorno", 4: "el hogar, la familia y tu base interior",
    5: "la creatividad, el descanso y lo que te da alegría", 6: "el trabajo diario, los hábitos y la salud",
    7: "la pareja y los acuerdos con otras personas", 8: "la confianza, la intimidad y el dinero compartido",
    9: "el estudio, los viajes y tu manera de ver la vida", 10: "la carrera y la reputación",
    11: "las amistades, las comunidades y los planes de futuro", 12: "el descanso, la soledad y tu mundo interior",
}

# En qué se ocupan los pensamientos y la energía mientras el planeta del cielo recorre tu casa
HOUSE_FOCUS = {
    "Sun": {
        1: "la atención está en ti: tus deseos, tu imagen y cómo te sientes",
        2: "la atención está en el dinero, los ingresos y lo que valoras",
        3: "la atención está en las conversaciones, el aprendizaje y lo que tienes cerca",
        4: "la atención está en el hogar, la familia y en recuperar fuerzas",
        5: "la atención está en la creatividad, el descanso y lo que te hace feliz",
        6: "la atención está en las tareas del trabajo, la rutina y la salud",
        7: "la atención está en la pareja, los acuerdos y las decisiones en común",
        8: "la atención está en la confianza, la intimidad y el dinero compartido",
        9: "la atención está en el estudio, los viajes y las grandes preguntas sobre el sentido",
        10: "la atención está en la carrera, las metas y cómo te ven los demás",
        11: "la atención está en las amistades, las comunidades y los planes de futuro",
        12: "la atención está en el descanso, la calma y el balance de lo vivido",
    },
    "Mercury": {
        1: "tus pensamientos giran en torno a ti y a cómo te ven",
        2: "tus pensamientos y conversaciones vuelven más a menudo al dinero, las compras y los ingresos",
        3: "hay más conversaciones, mensajes y pequeños pendientes, y tu mente va rápido",
        4: "las conversaciones vuelven más a menudo al hogar, la familia y los asuntos de la casa",
        5: "tus pensamientos van hacia ideas creativas, pasatiempos y lo que disfrutas",
        6: "tu mente se ocupa de los detalles del trabajo, las listas y la rutina",
        7: "hay más conversaciones y acuerdos con otras personas",
        8: "tus pensamientos van más hondo: al dinero compartido, la confianza y los temas difíciles",
        9: "tu mente busca algo nuevo: estudios, viajes y una mirada más amplia",
        10: "tus pensamientos y conversaciones vuelven más a menudo al trabajo, los planes y la carrera",
        11: "hay más contacto con amistades, comunidades y gente afín",
        12: "tus pensamientos se vuelven hacia dentro, y quieres calma para pensarlo todo",
    },
    "Venus": {
        1: "es más fácil caer bien, y te dan ganas de cuidarte",
        2: "te apetecen compras agradables y piensas más en el dinero",
        3: "las conversaciones se vuelven más cálidas, y es más fácil entenderte con tu entorno",
        4: "quieres un hogar acogedor y calidez en familia",
        5: "quieres más alegría, creatividad y descanso",
        6: "las relaciones en el trabajo se suavizan, y te dan ganas de ordenar tu rutina",
        7: "las relaciones y la pareja pasan al primer plano",
        8: "la intimidad y la confianza importan más, y el dinero compartido se vuelve un tema delicado",
        9: "te atrae lo nuevo: viajes, estudios, otras culturas",
        10: "es más fácil crear contactos de trabajo y causar buena impresión",
        11: "te atraen las amistades, los proyectos en común y la buena compañía",
        12: "quieres calma, tiempo a solas y placeres simples y tranquilos",
    },
}

# La conclusión «Por eso …» y el consejo: RESULT[planeta][punto][naturaleza] = (conclusión, consejo)
RESULT = {
    "Sun": {
        "Sun": {
            "conj": ("tu energía y tus deseos van en la misma dirección, y es fácil sentir qué quieres para ti en el "
                     "nuevo año de tu vida", "anota dos o tres metas para el tiempo que queda hasta tu próximo "
                                             "cumpleaños"),
            "soft": ("es más fácil actuar con confianza: tus deseos y las circunstancias del día no tiran en "
                     "direcciones opuestas", "ocúpate de algo que te importe a ti, no a los demás"),
            "hard": ("puede parecer que las circunstancias te alejan de adonde quieres ir, y tendrás que elegir",
                     "nombra una cosa que quieres ahora mismo y da un paso pequeño hacia ella"),
        },
        "Moon": {
            "conj": ("tus sentimientos y tus intenciones coinciden, y es más fácil entender qué necesitas de verdad",
                     "cuídate como de verdad quieres: sueño, calma, tu comida favorita o un encuentro"),
            "soft": ("es más fácil estar en paz contigo: lo que hay que hacer no choca con tu ánimo",
                     "haz algo por tu hogar o por tu gente querida que también disfrutes"),
            "hard": ("el choque entre tus obligaciones y tus propias necesidades puede agudizarse. El cansancio o "
                     "una herida pueden notarse más que de costumbre",
                     "no tomes decisiones importantes en caliente; primero cuéntale a alguien de confianza qué te "
                     "preocupa"),
        },
        "Mercury": {
            "conj": ("tus pensamientos son más claros y tus palabras llegan mejor. Es un buen día para explicar tu "
                     "postura", "ten la conversación o escribe el mensaje que vienes postergando"),
            "soft": ("es más fácil ponerse de acuerdo y transmitir tu idea sin discusiones innecesarias",
                     "anota la idea que te da vueltas en la cabeza y muéstrasela a alguien"),
            "hard": ("es fácil decir algo con más dureza de la que querías, o aferrarte a tu opinión",
                     "antes de responder en una discusión, relee lo que escribiste y quita las palabras duras"),
        },
        "Venus": {
            "conj": ("te apetece algo agradable, y la gente responde con calidez más fácilmente",
                     "date o regala un pequeño gusto, o pasa la tarde como más te gusta"),
            "soft": ("todo lo que tiene que ver con relaciones, belleza o dinero fluye mejor",
                     "organiza un encuentro agradable o dedica tiempo a tu imagen"),
            "hard": ("las ganas de algo agradable pueden chocar con tus obligaciones, y quizá te tiente gastar más "
                     "de lo previsto", "antes de una compra que no tenías pensada, deja la decisión para mañana"),
        },
        "Mars": {
            "conj": ("hay más energía, aunque también más impaciencia: es fácil apurarse o discutir",
                     "pon tu energía en el ejercicio o en algo que hace tiempo quieres empezar"),
            "soft": ("tienes fuerza y decisión suficientes para llevar una tarea hasta el final",
                     "toma una tarea que pide esfuerzo y llévala hasta un resultado"),
            "hard": ("es fácil irritarse y presionar de más, y las discusiones se encienden más rápido",
                     "descarga la energía con deporte o trabajo físico, y deja las conversaciones tensas para "
                     "mañana"),
        },
        "Jupiter": {
            "conj": ("ves las cosas con más optimismo y quieres ampliar tus posibilidades",
                     "envía una solicitud, propón una idea o pide una oportunidad que te parezca grande"),
            "soft": ("es más fácil ver oportunidades y recibir apoyo",
                     "di que sí a una ocasión de aprender algo nuevo"),
            "hard": ("es fácil sobreestimar tus fuerzas y prometer de más",
                     "antes de asumir un compromiso nuevo, comprueba que tienes tiempo para él"),
        },
        "Saturn": {
            "conj": ("puede parecer que hay más exigencias que fuerzas, aunque es fácil ver qué importa de verdad",
                     "elige un asunto que hay que poner en orden y dedícale tu tiempo"),
            "soft": ("es más fácil ser constante y hacer las cosas bien",
                     "planea algo importante con una semana de anticipación y da el primer paso"),
            "hard": ("puedes sentir el peso de tus obligaciones o la crítica de alguien",
                     "no cargues con lo que no es tuyo: haz lo principal y date un respiro"),
        },
        "Uranus": {
            "conj": ("quieres cambio y libertad, y los límites de siempre pueden quedarte estrechos",
                     "cambia algo pequeño en tu rutina diaria"),
            "soft": ("es más fácil probar algo nuevo y buscar soluciones inesperadas",
                     "prueba una manera nueva de hacer algo conocido"),
            "hard": ("los planes pueden cambiar de golpe, y quizá te den ganas de dejarlo todo",
                     "deja tiempo libre en tu agenda para lo imprevisto, y no rompas de un tirón lo que ya funciona"),
        },
        "Neptune": {
            "conj": ("tienes más sensibilidad, y la línea entre el sueño y la realidad es más delgada",
                     "haz lugar para la música, la creatividad o un paseo, y revisa dos veces los documentos "
                     "importantes"),
            "soft": ("es más fácil percibir a las personas y crear",
                     "haz algo creativo o ayuda a alguien que lo necesita"),
            "hard": ("es fácil cansarse, confundirse o creer en algo que no existe",
                     "comprueba promesas y datos antes de apoyarte en ellos"),
        },
        "Pluto": {
            "conj": ("lo que pasa puede tocarte en lo hondo, y crecen las ganas de controlarlo todo",
                     "fíjate dónde intentas controlarlo todo y suelta al menos una cosa pequeña"),
            "soft": ("tienes fuerza para cambiar algo que hace tiempo te estorba",
                     "deshazte de un objeto o un hábito que te quita energía"),
            "hard": ("puede haber choques por la influencia y el control, y la tensión se siente con más fuerza",
                     "no entres en una pelea por quién manda: di con calma y claridad lo que quieres"),
        },
        "Ascendant": {
            "conj": ("se te ve más, y es más fácil darte a conocer",
                     "muestra tu trabajo o tu idea, o empieza algo nuevo"),
            "soft": ("es más fácil causar buena impresión y encontrar puntos en común",
                     "ve a una reunión o un evento donde puedas conocer gente nueva"),
            "hard": ("tus deseos pueden no coincidir con lo que los demás esperan de ti",
                     "antes de aceptar el plan de otra persona, comprueba si te sirve"),
        },
        "Medium_Coeli": {
            "conj": ("la carrera y las metas pasan al primer plano, y tus esfuerzos se notan más",
                     "muestra los resultados de tu trabajo a quienes influyen en tu crecimiento profesional"),
            "soft": ("es más fácil ver cómo tus habilidades te llevan a tu meta, y decirlo en voz alta",
                     "anota una habilidad por la que la gente está dispuesta a pagarte y piensa dónde mostrarla"),
            "hard": ("el trabajo y la vida personal pueden tirar en direcciones distintas",
                     "anota cuánto tiempo das al trabajo y cuánto a ti, y ajusta una de las dos cosas"),
        },
    },
    "Mercury": {
        "Sun": {
            "conj": ("es más fácil poner en palabras lo que quieres y decirlo en voz alta",
                     "habla de tus planes con alguien cuya opinión te importa"),
            "soft": ("tus palabras suenan convincentes, y la gente te escucha con gusto",
                     "resuelve algo que hace tiempo querías hablar"),
            "hard": ("tus pensamientos pueden no coincidir con tus deseos, y es fácil oír críticas en las "
                     "conversaciones", "escucha la otra opinión hasta el final antes de defender la tuya"),
        },
        "Moon": {
            "conj": ("es más fácil poner los sentimientos en palabras",
                     "cuéntale a alguien de confianza qué te inquieta, o escríbelo para ti"),
            "soft": ("las conversaciones con la familia y la gente cercana fluyen con más suavidad",
                     "llama a alguien de tu familia o a una amistad solo para conversar"),
            "hard": ("la cabeza y el corazón tiran en direcciones distintas. Es fácil decir algo de lo que te "
                     "arrepientas", "en una conversación difícil, nombra primero tus sentimientos y después los "
                                    "hechos"),
        },
        "Mercury": {
            "conj": ("tu mente está muy activa, y es fácil querer hacer varias cosas a la vez",
                     "pon todas tus ideas en una lista y elige una"),
            "soft": ("es fácil aprender, escribir y llegar a acuerdos",
                     "empieza el libro o el curso que te está esperando"),
            "hard": ("puede haber malentendidos y confusiones en mensajes o acuerdos",
                     "relee un mensaje importante antes de enviarlo y confirma los acuerdos por escrito"),
        },
        "Venus": {
            "conj": ("es más fácil hablar de sentimientos, y las palabras amables llegan a quien van dirigidas",
                     "dile a alguien lo bueno que hace tiempo piensas de esa persona"),
            "soft": ("las conversaciones sobre dinero y relaciones van con calma",
                     "habla de planes o compras en común mientras la conversación fluye"),
            "hard": ("pueden surgir discusiones por el dinero o los gustos",
                     "antes de una compra en común, acuerda el monto con la otra persona"),
        },
        "Mars": {
            "conj": ("las palabras salen rápidas y filosas, y hay menos paciencia",
                     "haz una pausa en una discusión antes de responder"),
            "soft": ("es más fácil decidir rápido y pasar de las palabras a los hechos",
                     "termina algo que necesita una conversación decidida"),
            "hard": ("es fácil discutir por una tontería o hablar con más dureza de la necesaria",
                     "deja una conversación acalorada para mañana, y cuídate más en la calle y al volante: ahora "
                     "la prisa juega en contra"),
        },
        "Jupiter": {
            "conj": ("piensas en grande, y aparecen planes ambiciosos",
                     "anota una idea grande y el primer paso realista hacia ella"),
            "soft": ("es fácil aprender, compartir lo que sabes y acordar algo que valga la pena",
                     "inscríbete en un curso o una asesoría que te ayude a crecer"),
            "hard": ("es fácil prometer de más o calcular mal cuánto tiempo y dinero llevará una idea",
                     "antes de aceptar un proyecto nuevo, calcula cuántas horas y cuánto dinero llevará de verdad"),
        },
        "Saturn": {
            "conj": ("tus pensamientos se vuelven más serios, y quieres pensarlo todo bien",
                     "haz un plan para el mes e incluye en él una tarea difícil"),
            "soft": ("es fácil concentrarse en un trabajo mental exigente",
                     "ocúpate de los papeles o las cuentas que piden cuidado"),
            "hard": ("puede parecer que nadie te escucha y que todo va lento",
                     "divide una tarea difícil en partes pequeñas y haz una hoy"),
        },
        "Uranus": {
            "conj": ("surgen ideas y soluciones inesperadas",
                     "anota una idea inesperada, aunque te parezca rara"),
            "soft": ("es fácil ver una salida poco común",
                     "intenta resolver un problema viejo de una forma completamente distinta"),
            "hard": ("los pensamientos saltan de un tema a otro, y los planes cambian a último momento",
                     "deja un margen entre reuniones y comprueba si cambió algo de lo acordado"),
        },
        "Neptune": {
            "conj": ("la imaginación es más rica, aunque los pensamientos son menos claros",
                     "aprovecha el día para ideas creativas y deja para otro momento la firma de papeles "
                     "importantes"),
            "soft": ("es más fácil percibir lo que no se dice y encontrar palabras para lo sutil",
                     "escribe algo creativo o simplemente ten una conversación de corazón"),
            "hard": ("es fácil entender mal a alguien o que te entiendan mal",
                     "confirma los acuerdos por escrito y no te fíes de un «me parece»"),
        },
        "Pluto": {
            "conj": ("las conversaciones van a fondo, y tu mente llega al centro de las cosas",
                     "haz la pregunta que hace tiempo quieres aclarar"),
            "soft": ("es fácil llegar al fondo de un asunto y convencer a los demás",
                     "ocúpate de una cuestión que te inquieta desde hace tiempo y llévala hasta una respuesta"),
            "hard": ("las conversaciones pueden volverse una pelea por quién tiene razón",
                     "si una conversación se vuelve presión, di que la retomarás más tarde"),
        },
        "Ascendant": {
            "conj": ("hablas de ti con más confianza, y la gente te nota",
                     "cuéntales tu idea o tu trabajo a quienes podría interesarles"),
            "soft": ("es fácil encontrar puntos en común con gente nueva",
                     "escríbele a alguien a quien hace tiempo quieres conocer mejor"),
            "hard": ("tus palabras pueden llegar de otra manera de la que querías",
                     "en una conversación importante, pregunta cómo te entendieron"),
        },
        "Medium_Coeli": {
            "conj": ("las conversaciones de trabajo pesan más, y tus ideas se notan",
                     "habla de tus planes profesionales con alguien que pueda ayudarte"),
            "soft": ("es más fácil ponerse de acuerdo en asuntos de trabajo y mostrar lo que sabes",
                     "presenta una idea que vienes pensando a la gente con la que trabajas"),
            "hard": ("las conversaciones de trabajo pueden ser tensas, y los asuntos de casa pueden interferir con "
                     "el trabajo", "deja las conversaciones de trabajo importantes para un momento en que nada te "
                                   "distraiga"),
        },
    },
    "Venus": {
        "Sun": {
            "conj": ("quieres alegría y calidez, y a la gente le gusta estar contigo",
                     "pasa tiempo con alguien con quien te sientes bien"),
            "soft": ("es más fácil recibir calidez y apoyo",
                     "pide ayuda o un consejo: ahora la gente responde con gusto"),
            "hard": ("las ganas de agradar pueden dejar de lado tus propias metas",
                     "fíjate cuándo dices que sí solo para no disgustar a alguien"),
        },
        "Moon": {
            "conj": ("tus sentimientos se suavizan, y quieres un ambiente acogedor",
                     "haz tu casa más acogedora: flores, tu comida favorita, una tarde en calma"),
            "soft": ("es más fácil mostrar ternura y dejarte cuidar",
                     "haz algo lindo por tu familia o por ti"),
            "hard": ("tienes más sensibilidad, y una pequeña herida puede arruinarte el ánimo",
                     "si algo te dolió, dilo con suavidad en lugar de esperar a que pase"),
        },
        "Mercury": {
            "conj": ("las conversaciones se vuelven más cálidas, y tus palabras, más delicadas",
                     "escríbele a alguien unas palabras cálidas o dale las gracias"),
            "soft": ("es fácil llegar a acuerdos y aclarar malentendidos",
                     "haz las paces con alguien con quien discutiste hace poco"),
            "hard": ("puede costar decir una verdad incómoda por miedo a dañar la relación",
                     "di lo que piensas, pero con palabras suaves"),
        },
        "Venus": {
            "conj": ("lo que te resulta agradable y valioso se renueva: tus gustos, tus relaciones y tu manera de "
                     "ver el dinero", "piensa qué te gusta de verdad en tus relaciones y en tus gastos, y cambia "
                                      "una cosa"),
            "soft": ("las relaciones y el disfrute de la vida salen con facilidad",
                     "date un gusto sin sentir culpa"),
            "hard": ("pueden surgir dudas sobre tus relaciones o tus gastos",
                     "no tomes decisiones apuradas sobre relaciones o compras grandes; date unos días"),
        },
        "Mars": {
            "conj": ("aparecen la pasión y las ganas de actuar por lo que amas",
                     "haz algo creativo o deportivo con alguien que te interesa"),
            "soft": ("es más fácil unir deseo y acción, y en las relaciones, ternura e iniciativa",
                     "da el primer paso en un proyecto o una relación en la que venías dudando"),
            "hard": ("en las relaciones pueden saltar chispas: desde la pasión hasta una discusión",
                     "si la tensión crece, pásate al ejercicio o a una tarea en común en vez de discutir"),
        },
        "Jupiter": {
            "conj": ("crecen la generosidad y el optimismo",
                     "invita a alguien o date un gusto, pero dentro de tu presupuesto"),
            "soft": ("es fácil recibir apoyo y buenas noticias",
                     "aprovecha un encuentro que pueda abrirte nuevas posibilidades"),
            "hard": ("es fácil excederse con los gastos, la comida o las promesas",
                     "decide de antemano cuánto gastarás en diversión y compras"),
        },
        "Saturn": {
            "conj": ("los sentimientos se vuelven más reservados, y en las relaciones importa más la confianza a "
                     "largo plazo", "haz algo que fortalezca la confianza: cumple una promesa o acuerda un plan en "
                                    "común"),
            "soft": ("es fácil construir relaciones estables y manejar el dinero con sensatez",
                     "haz un plan sencillo de gastos para el mes"),
            "hard": ("la alegría puede dejar paso al sentido del deber: parece que se espera de ti más de lo que "
                     "puedes dar", "decide de antemano cuánto tiempo y energía puedes dar a los demás, y dilo con "
                                   "calma"),
        },
        "Uranus": {
            "conj": ("te atrae lo nuevo y lo poco común en las relaciones y en los gustos",
                     "prueba un lugar, un estilo o una forma de descansar nuevos"),
            "soft": ("puede haber encuentros inesperados y sorpresas agradables",
                     "acepta una invitación espontánea"),
            "hard": ("la necesidad de libertad puede chocar con las ganas de cercanía",
                     "di con claridad cuánto espacio necesitas ahora"),
        },
        "Neptune": {
            "conj": ("el ánimo romántico y la atracción por la belleza son más fuertes",
                     "ve a un concierto o a una exposición, o haz algo creativo"),
            "soft": ("la sensibilidad y la compasión te ayudan a entender a los demás",
                     "haz algo amable por alguien que está pasando un mal momento"),
            "hard": ("es fácil idealizar a una persona o una compra",
                     "antes de una decisión importante sobre una relación o dinero, pide la opinión de alguien con "
                     "los pies en la tierra"),
        },
        "Pluto": {
            "conj": ("las simpatías y antipatías se sienten con mucha fuerza, y una pequeña herida puede parecer "
                     "más grave de lo que es", "si algo te dolió, date un día antes de responder"),
            "soft": ("los sentimientos se hacen más hondos, y es más fácil abrirte",
                     "habla con alguien cercano de lo que de verdad te importa"),
            "hard": ("pueden aparecer celos, presión o una lucha por la influencia en las relaciones",
                     "fíjate dónde quieres controlar a la otra persona, y di con claridad lo que necesitas"),
        },
        "Ascendant": {
            "conj": ("la gente se acerca con más facilidad, y te resulta más fácil mostrar tu lado amable",
                     "organiza el encuentro que vienes postergando, o cambia algo de tu imagen que hace tiempo "
                     "quieres cambiar"),
            "soft": ("es fácil causar una impresión agradable y llevarse bien",
                     "ve a algún lugar donde puedas conocer gente nueva"),
            "hard": ("las ganas de caer bien pueden llevarte a aceptar algo que no quieres",
                     "antes de aceptar por cortesía, pregúntate si lo necesitas"),
        },
        "Medium_Coeli": {
            "conj": ("es más fácil crear contactos de trabajo, y tu trabajo gusta",
                     "contacta a alguien que pueda ayudarte con tus asuntos profesionales"),
            "soft": ("las relaciones en el trabajo se suavizan, y es más fácil llegar a acuerdos",
                     "agradece su ayuda a la gente con la que trabajas: eso fortalece la relación"),
            "hard": ("la vida personal y el trabajo pueden tirar en direcciones distintas",
                     "reparte tu tiempo entre el trabajo y tu gente querida, sin dárselo todo a uno de los dos"),
        },
    },
}

# Marte: textos y consejos propios (en ucraniano vienen de los tránsitos; aquí están escritos para este paso)
MARS_TEXT = {
    "Sun": {
        "conj": ("Marte refuerza tu Sol: sientes un impulso de energía, de valentía y de ganas de darte a conocer. Es "
                 "un buen momento para empezar lo que vienes postergando; solo cuida que el empuje no se vuelva prisa "
                 "o discusiones."),
        "soft": ("Marte apoya tu Sol: tienes más fuerza y confianza que de costumbre, y los planes salen con más "
                 "facilidad. Estos días sirven para el deporte, los pasos decididos y todo lo que pide iniciativa."),
        "hard": ("Marte tensa tu Sol: puede haber impaciencia, irritación o un choque de voluntades con otras "
                 "personas. Esta energía sirve cuando tiene salida: en el movimiento, el trabajo o una conversación "
                 "sincera."),
    },
    "Moon": {
        "conj": ("Marte toca tu Luna: los sentimientos se encienden y las reacciones llegan más rápido. Ayuda notar "
                 "qué te enciende exactamente y descargar las emociones con el cuerpo y el movimiento."),
        "soft": ("Marte anima con suavidad a tu Luna: encuentras fuerzas para cuidarte y cuidar a tu gente querida, "
                 "y las tareas de la casa salen mejor. La energía emocional de estos días sirve para pasos "
                 "prácticos."),
        "hard": ("Marte presiona tu Luna: puede haber irritabilidad, cansancio o roces en las conversaciones de "
                 "familia. Date más descanso y no resuelvas asuntos importantes en pleno enojo."),
    },
    "Ascendant": {
        "conj": ("Marte cruza tu Ascendente: se te ve más, actúas con más decisión y vas más directo al grano que de "
                 "costumbre. Es tiempo de comienzos nuevos y de actividad física; solo recuerda cuidarte cuando "
                 "vas con prisa."),
        "soft": ("Marte apoya tu Ascendente: es más fácil tomar la iniciativa y defenderte. La gente responde con más "
                 "ganas a tu energía, así que usa estos días para actuar."),
        "hard": ("Marte pone a prueba tu Ascendente: puede haber discusiones, prisa o la sensación de que te apuran. "
                 "Ayuda el ejercicio físico, y también no responder a cada desafío."),
    },
    "Medium_Coeli": {
        "conj": ("Marte cruza tu MC: en el trabajo y la carrera sientes espíritu de lucha y ganas de actuar y de que "
                 "te noten. Es un buen momento para pasos profesionales; cuida la relación con quienes toman las "
                 "decisiones."),
        "soft": ("Marte apoya tu MC: el trabajo avanza con más brío, y tus esfuerzos dan resultados más visibles. "
                 "Estos días son buenos para tomar una tarea ambiciosa."),
        "hard": ("Marte tensa tu MC: puede haber presión en el trabajo, competencia o un choque de prioridades entre "
                 "el trabajo y la casa. Ayuda llevar la energía a acciones concretas en vez de a una carrera por "
                 "llegar primero."),
    },
    "Mercury": {
        "conj": ("Marte cruza tu Mercurio: los pensamientos se aceleran, las palabras se afilan y las decisiones se "
                 "vuelven más audaces. Es un buen momento para negociar y para lo que pide claridad; solo cuida la "
                 "dureza en las conversaciones."),
        "soft": ("Marte apoya tu Mercurio: es fácil ocuparse del estudio, los mensajes y las tareas complejas que "
                 "piden concentración. Ahora el pensamiento y la acción van de la mano."),
        "hard": ("Marte tensa tu Mercurio: puede haber discusiones, palabras apuradas o prisa nerviosa. Ayuda releer "
                 "tus mensajes y no discutir solo por ganar."),
    },
    "Venus": {
        "conj": ("Marte se encuentra con tu Venus: crecen la pasión, el deseo y las ganas de vivir. Es un buen "
                 "momento para el romance y la creatividad; solo recuerda que la intensidad no siempre significa "
                 "profundidad."),
        "soft": ("Marte y tu Venus están en armonía: es más fácil mostrar tus sentimientos, coquetear y crear. Estos "
                 "días sirven para citas, para la belleza y para las cosas agradables."),
        "hard": ("Marte y tu Venus están en tensión: en las relaciones pueden saltar chispas, tanto de pasión como de "
                 "irritación. Di con claridad lo que quieres, sin convertir la cercanía en una lucha."),
    },
    "Mars": {
        "conj": ("Marte cruza tu Marte natal: empieza un nuevo ciclo de acción de dos años, aparece energía fresca y "
                 "ganas de empezar algo. Elige una meta en la que quieras poner esta energía."),
        "soft": ("Marte apoya tu Marte natal: tienes más fuerza y decisión, y el cuerpo agradece el movimiento. Es un "
                 "buen momento para el deporte y para lo que hace tiempo espera un empujón."),
        "hard": ("Marte pone a prueba tu Marte natal: puede haber irritación, cansancio por la presión o ganas de ir "
                 "a contracorriente. Es momento de revisar adónde va tu energía y corregir el rumbo."),
    },
    "Jupiter": {
        "conj": ("Marte refuerza tu Júpiter: aparecen el entusiasmo y la valentía para encarar planes grandes. Es un "
                 "buen momento para pasos audaces hacia el crecimiento; solo no sobreestimes tus fuerzas."),
        "soft": ("Marte apoya tu Júpiter: la fe en el éxito se respalda con acción, y los planes salen bien. Estos "
                 "días son buenos para viajes, estudios e iniciativas audaces."),
        "hard": ("Marte sacude tu Júpiter: quieres todo a la vez, y puede haber demasiado riesgo o promesas "
                 "apuradas. El entusiasmo ayuda cuando va acompañado de un plan."),
    },
    "Saturn": {
        "conj": ("Marte cruza tu Saturno: la energía se topa con límites, y puede parecer que las cosas avanzan con "
                 "rigidez. Es un buen momento para un trabajo constante y metódico, sin apuros."),
        "soft": ("Marte apoya tu Saturno: la disciplina y la fuerza van juntas, y es fácil encarar una tarea larga y "
                 "difícil. El esfuerzo de estos días da resultados duraderos."),
        "hard": ("Marte presiona tu Saturno: puede haber obstáculos, sensación de freno o irritación con las reglas. "
                 "En vez de golpear una puerta cerrada, busca con paciencia otro camino."),
    },
    "Uranus": {
        "conj": ("Marte toca tu Urano: pueden surgir impulsos repentinos, ganas de libertad y decisiones "
                 "inesperadas. Estos días sirven para experimentos audaces; cuídate más en la calle y con las "
                 "máquinas."),
        "soft": ("Marte apoya tu Urano: es fácil probar cosas nuevas y actuar de formas poco comunes. El ingenio de "
                 "estos días ayuda a poner en marcha algo que estaba estancado."),
        "hard": ("Marte sacude tu Urano: puede haber nervios, impulsividad y cambios bruscos de planes. Ayuda la "
                 "prudencia, y también no reaccionar a cada sacudida."),
    },
    "Neptune": {
        "conj": ("Marte cruza tu Neptuno: la energía puede dispersarse y la motivación, flaquear. Estos días conviene "
                 "dedicarlos a la creatividad, el baile o la ayuda a otras personas más que a forzar resultados."),
        "soft": ("Marte apoya tu Neptuno: la inspiración se convierte fácilmente en acción, en el arte, el "
                 "movimiento o el cuidado. Tu intuición te dice hacia dónde llevar tus fuerzas."),
        "hard": ("Marte tensa tu Neptuno: puede haber cansancio, confusión o intenciones poco claras. Cuida tus "
                 "fuerzas y comprueba si de verdad quieres lo que estás por encarar."),
    },
    "Pluto": {
        "conj": ("Marte toca tu Plutón: aparece una fuerza potente y concentrada, y las ganas de llegar hasta el "
                 "final. Lleva esta energía a un trabajo profundo y no a una lucha por el control."),
        "soft": ("Marte apoya tu Plutón: crecen la determinación y la resistencia, y puedes mover incluso algo "
                 "difícil. Es un buen momento para tareas que piden mucha concentración."),
        "hard": ("Marte presiona tu Plutón: puede haber emociones fuertes, luchas de poder o presión de las "
                 "circunstancias. No respondas a las provocaciones y elige qué peleas valen de verdad la pena."),
    },
}
MARS_STEP = {
    "conj": ["empieza estos días algo que vienes postergando y llévalo hasta un primer resultado",
             "planea ejercicio físico para que la energía de más no se vuelva irritación",
             "di con claridad lo que quieres mientras tienes más valentía que de costumbre"],
    "soft": ["ocúpate de lo que pide iniciativa (llamadas, negociaciones, el comienzo de un proyecto)",
             "aprovecha estos días para el deporte o el trabajo físico: tienes fuerza para eso",
             "defiéndete con calma: ahora la gente te escucha con más facilidad"],
    "hard": ["no tomes decisiones importantes con enojo; déjalas al menos para la mañana siguiente",
             "descarga la irritación con movimiento y no con una discusión",
             "cuídate más al manejar, en el deporte y con objetos filosos: ahora la prisa juega en contra"],
}

# La Luna recorre tu casa (todo el día; la casa cambia cada 2 o 3 días)
MOON_HOUSE = {
    1: ("La Luna recorre tu casa 1, así que tu ánimo se nota enseguida y sientes con más fuerza tus propias "
        "necesidades. Buenos días para cuidarte y empezar algo nuevo."),
    2: ("La Luna recorre tu casa 2, así que buscas estabilidad y la sensación de que todo está en orden. Buenos días "
        "para asuntos de dinero y pequeños placeres."),
    3: ("La Luna recorre tu casa 3, así que te dan ganas de hablar, escribir y estar con gente. Buenos días para "
        "conversaciones, salidas cortas y aprender."),
    4: ("La Luna recorre tu casa 4, así que te atraen el hogar y la familia. Buenos días para las tareas de la casa "
        "y el descanso."),
    5: ("La Luna recorre tu casa 5, así que quieres alegría, juego y creatividad. Buenos días para tus pasatiempos, "
        "el descanso y lo que te inspira."),
    6: ("La Luna recorre tu casa 6, así que quieres orden en tus asuntos y cuidar tu cuerpo. Buenos días para "
        "tareas de trabajo, ordenar y hábitos saludables."),
    7: ("La Luna recorre tu casa 7, así que importa más cómo te va con la gente. Buenos días para tareas en común y "
        "acuerdos."),
    8: ("La Luna recorre tu casa 8, así que los sentimientos van más hondo y la necesidad de confianza es más "
        "fuerte. Buenos días para una conversación sincera con alguien de confianza o para revisar con calma los "
        "gastos compartidos."),
    9: ("La Luna recorre tu casa 9, así que te atrae lo nuevo: conocimientos, viajes, una mirada más amplia. Buenos "
        "días para estudiar y planear viajes."),
    10: ("La Luna recorre tu casa 10, así que el trabajo pasa al primer plano, y tu ánimo depende de cómo vaya. "
         "Buenos días para mostrar los resultados de tu trabajo."),
    11: ("La Luna recorre tu casa 11, así que te dan ganas de estar con tus amistades y con gente afín. Buenos días "
         "para encuentros y planes en común."),
    12: ("La Luna recorre tu casa 12, así que tienes menos energía y necesitas más calma. Buenos días para "
         "descansar, dormir bien y pasar tiempo a solas."),
}

# Luna nueva y luna llena en tu casa
NEW_TITLE = "Luna nueva {loc}, tu casa {h}"
FULL_TITLE = "Luna llena {loc}, tu casa {h}"
NEW_LEAD = "La luna nueva es el comienzo del ciclo lunar, y esta vez cae en tu casa {h}."
NEW_START = {
    1: "en el cuidado de ti: tu rutina, tu imagen, un proyecto personal",
    2: "en el dinero y tus propios recursos: un plan de ahorro, una nueva forma de ganar dinero o un estudio que "
       "suba tus ingresos",
    3: "en la comunicación y el aprendizaje: un curso, mensajes pendientes, gente nueva de tu entorno",
    4: "en casa: arreglos, hábitos del hogar, tradiciones familiares tranquilas",
    5: "en la creatividad y el descanso: un pasatiempo, un proyecto creativo, lo que te da alegría",
    6: "en los hábitos diarios y el trabajo: una rutina nueva, ejercicio, orden en tus asuntos",
    7: "en las relaciones y la pareja: un acuerdo nuevo o un proyecto en común",
    8: "en el dinero compartido y la confianza: ordenar un presupuesto común, deudas o viejos miedos",
    9: "en el estudio y los viajes: un curso, un viaje, un libro nuevo",
    10: "en tu carrera: una meta nueva, un proyecto o un paso hacia el crecimiento",
    11: "en la amistad y las comunidades: un grupo nuevo, un plan en común con tus amistades",
    12: "en el descanso y el trabajo interior: calma, un diario, cerrar lo viejo",
}
NEW_THEN = "Por eso conviene empezar algo nuevo {start}."
NEW_STEP = {
    1: "ponte una meta personal para el mes que empieza", 2: "ponte una meta de dinero para el mes que empieza",
    3: "inscríbete en un curso o retoma los mensajes que vienes postergando",
    4: "elige una cosa de la casa que harás este mes", 5: "empieza un proyecto creativo que te haga feliz",
    6: "adopta un hábito útil y mantenlo durante un mes", 7: "propón un proyecto en común a alguien",
    8: "por tu cuenta o con alguien cercano, anota los gastos compartidos o grandes",
    9: "elige qué vas a aprender este mes", 10: "anota una meta profesional para el mes y el primer paso",
    11: "escríbeles a tus amistades y propón un plan en común", 12: "reserva una tarde para la calma y el balance",
}
FULL_LEAD = "La luna llena es el punto culminante del ciclo lunar, y esta vez ilumina tu casa {h}."
FULL_SEE = {
    1: "con tus planes personales", 2: "con el dinero y los gastos", 3: "en las conversaciones y el aprendizaje",
    4: "en casa y en la familia", 5: "en la creatividad y en lo que te hace feliz", 6: "en el trabajo y los hábitos",
    7: "en las relaciones y los acuerdos", 8: "con el dinero compartido y la confianza",
    9: "en el estudio y los planes de viaje", 10: "en tu carrera", 11: "en la amistad y los proyectos en común",
    12: "con el descanso y tu mundo interior",
}
FULL_THEN = ("Por eso se ve con claridad cómo van las cosas {see}. Las emociones pueden estar a flor de piel, así que "
             "conviene tomar las decisiones importantes con calma.")
FULL_STEP = {
    1: "haz balance de lo que lograste hacer por ti este mes",
    2: "repasa los gastos del mes y salda una deuda o una cuenta",
    3: "termina una conversación o un intercambio de mensajes que se viene alargando",
    4: "saca de la casa algo que hace tiempo estorba",
    5: "muéstrale a alguien lo que creaste", 6: "fíjate qué hábitos se quedaron y cuáles conviene soltar",
    7: "cuéntale a tu pareja o a un colega lo que lograron en común",
    8: "cuéntale con sinceridad a alguien cercano lo que te preocupa",
    9: "anota lo que aprendiste este mes", 10: "evalúa lo que salió bien en el trabajo y celébralo",
    11: "agradece a tus amistades su apoyo", 12: "regálate una tarde de descanso sin nada que hacer",
}

# El Sol pasa a una nueva casa tuya (por cerca de un mes)
INGRESS_TITLE = "El Sol pasa a tu casa {h}"
INGRESS = "El Sol pasa a tu casa {h} y se quedará ahí cerca de un mes. Por eso, en las próximas semanas {focus}."

# Un planeta cambia de dirección (el día sale del momento exacto que calcula la biblioteca)
STATION_TITLE = {"retro": "{planet} se vuelve retrógrado", "direct": "{planet} retoma su marcha directa"}
STATION_MEANING = {"Mercury": "las conversaciones, los trámites y los acuerdos",
                   "Venus": "las relaciones y las decisiones de dinero",
                   "Mars": "los asuntos que piden fuerza y decisión",
                   "Jupiter": "los planes de crecimiento y el estudio",
                   "Saturn": "las tareas a largo plazo y las obligaciones"}
STATION_RETRO = ("{planet} se vuelve retrógrado, así que por ahora conviene revisar y terminar {meaning} más que "
                 "empezar de cero. {planet} recorre tu casa {h}, así que se trata de {about}.")
STATION_DIRECT = ("Después de su movimiento retrógrado, {planet} retoma su marcha directa, así que {meaning} empiezan "
                  "a moverse poco a poco. {planet} recorre tu casa {h}, así que se trata de {about}.")
STATION_HOUSE_SPLIT = " {planet} recorre tu casa"        # sin hora de nacimiento la frase de la casa se quita (es_month)
STATION_STEP = {"retro": "vuelve a una tarea pendiente antes de empezar una nueva",
                "direct": "retoma la tarea que dejaste de lado mientras el planeta estaba retrógrado"}

# Sin hora de nacimiento (sin casas)
NOTIME_NEW_TITLE = "Luna nueva {loc}"
NOTIME_NEW_TEXT = ("La luna nueva es el comienzo de un nuevo ciclo lunar: el Sol y la Luna se encuentran en un mismo "
                   "signo. Sin hora de nacimiento no se sabe qué área de tu vida toca, así que aquí solo se muestra "
                   "el día.")
NOTIME_NEW_STEP = "anota una cosa que quieres empezar este mes y da un primer paso pequeño."
NOTIME_FULL_TITLE = "Luna llena {loc}"
NOTIME_FULL_TEXT = ("La luna llena es el punto culminante del ciclo lunar: la Luna queda frente al Sol. A menudo es "
                    "entonces cuando se ve adónde llevó lo que empezaste en la luna nueva. Sin hora de nacimiento no "
                    "se sabe en qué área de tu vida se nota más.")
NOTIME_FULL_STEP = "haz balance de lo que funcionó en las últimas dos semanas y deja de lado una tarea que ya no necesitas."
NOTIME_NOTE = ("Sin hora de nacimiento el calendario no tiene casas ni la Luna de tu carta: muestra solo los aspectos a "
               "los planetas que se conocen con seguridad.")

# «¿Por qué?»
WHY_SKY = "{planet} en el cielo al mediodía del {day}: {pos}"
WHY_SKY_HOUSE = ", tu casa {h}"
WHY_EXACT = "Aspecto exacto ({aspect}): {when}, hora de tu computadora"
WHY_RULE_TRANSIT = ("el día del aspecto exacto (orbe en el punto hasta {exact}°), orbe de tránsito {orb}°, como en "
                    "los tránsitos")
WHY_LUNATION = "{what}: la Luna {loc}"
WHY_LUNATION_RULE = ("el momento se busca entre dos mediodías por el ángulo entre el Sol y la Luna (0°: luna nueva, "
                     "180°: luna llena), con precisión de un día")
WHY_LUNATION_RULE_NOTIME = WHY_LUNATION_RULE + "; sin hora de nacimiento no hay casas"
WHY_INGRESS_RULE = "la casa del Sol es la del mediodía UTC, según las cúspides de tu carta"
WHY_STATION = "Momento de la estación: {when}, hora de tu computadora"
WHY_STATION_RULE = ("el momento del cambio de dirección sale del cálculo exacto de la biblioteca; el día va según la "
                    "hora de tu computadora")
NEW_WORD, FULL_WORD = "Luna nueva", "Luna llena"

FREE_TEXT = "Los textos y consejos de cada día están en el informe completo."

FRAGMENT_TABLES = ("POINT_ROLE", "HOUSE_ABOUT", "HOUSE_FOCUS", "RESULT", "NEW_START", "NEW_STEP", "FULL_SEE",
                   "FULL_STEP", "STATION_MEANING", "STATION_STEP", "POINT", "WHICH", "VERB", "MARS_STEP", "THE")
