"""Consejos de tránsitos para la fecha exacta, en español (28.12.2026): los mismos consejos que texts_transits_steps y
texts_transits_steps_en.

NEAR[punto][casa] = (apoyo, conjunción, tensión). Cuando el mismo punto vuelve a aparecer, el consejo se toma de
HOUSE[casa][naturaleza], para que las opciones se alternen. Un consejo tiene que servirle a cualquier persona: sin dar
por hecho que hay pareja, hijos, deudas o jefe; si una acción no le sirve a todo el mundo, al lado va otra. Minúscula,
sin punto final, tú, sin género de quien lee.
"""

NEAR = {
    "Sun": {
        1: ("da el primer paso hacia una meta que elegiste tú", "di en voz alta qué quieres este mes, y empieza",
            "antes de aceptar un pedido ajeno, pregúntate si de verdad lo quieres"),
        2: ("pon precio a tu trabajo o pide una paga justa", "anota una habilidad con la que podrías ganar dinero y "
            "averigua quién paga por ella",
            "no te juzgues por el saldo de tu cuenta. Anota tres cosas que haces bien"),
        3: ("comparte tu opinión donde sueles callar", "escribe un texto breve sobre algo que conoces bien",
            "si te interrumpen, haz una pausa y termina tu idea con calma"),
        4: ("elige un cambio en casa que necesites tú, y empiézalo",
            "decide cómo quieres que sea tu hogar y haz una cosa simple en esa dirección",
            "antes de hablar con tu familia, anota en qué puedes ceder y en qué no"),
        5: ("muéstrale a alguien lo que hiciste o aprendiste", "reserva una noche para algo que te dé alegría",
            "no esperes elogios. Anota para ti una cosa que salió bien"),
        6: ("pon la tarea más importante en el momento del día en que tienes más energía",
            "cambia una cosa de tu rutina para que te sirva a ti",
            "tacha de tus planes una tarea opcional y descansa en ese tiempo"),
        7: ("elige una tarea en común con otra persona y repartan el trabajo",
            "dile directamente a alguien cercano qué esperas de su relación",
            "si sus deseos no coinciden, anota primero los tuyos y después busquen una opción en común"),
        8: ("arma un calendario para saldar una deuda o una lista de bienes compartidos que hay que ordenar. Si no "
            "tienes deudas ni bienes compartidos, anota un gran cambio para el que quieras prepararte y el primer paso",
            "nombra un cambio que hace tiempo temes y da el paso más pequeño hacia él",
            "no dejes que otras personas decidan por ti. Pide tiempo para pensar y anota tus condiciones"),
        9: ("elige un estudio o un viaje que te inspire y averigua los detalles",
            "anota qué quieres aprender este año y busca la primera clase",
            "si no te entienden, explica tu punto de vista una vez y no sigas discutiendo"),
        10: ("cuéntale los resultados de tu trabajo a alguien cuya opinión te importa",
             "pon en palabras una meta profesional y da el primer paso hacia ella",
             "antes de demostrar que tienes razón, averigua qué se espera exactamente de ti"),
        11: ("propón tu propia idea a tus amistades o a un equipo", "busca una comunidad que valore lo que te importa",
             "no le des la razón a un grupo solo para mantener la paz. Di brevemente lo que piensas"),
        12: ("pasa una hora a solas y anota qué quieres", "termina algo que solo tú conoces",
             "si lo estás pasando mal, cuéntaselo al menos a una persona"),
    },
    "Moon": {
        1: ("cuéntale a alguien cercano qué te ayuda a sentirte mejor", "anota cómo te sientes antes de planear el día",
            "antes de responder en caliente, toma un vaso de agua y espera diez minutos"),
        2: ("aparta una suma pequeña que te dé más calma", "elige una cosa que te dé comodidad y búscale un lugar",
            "si quieres comprar algo para levantar el ánimo, vuelve a la decisión al día siguiente"),
        3: ("llama a alguien con quien siempre te quedas en calma después de hablar",
            "escribe en papel lo que te preocupa ahora mismo",
            "si un mensaje te dolió, pregunta qué quiso decir la otra persona"),
        4: ("pasa una noche en casa de la forma que de verdad te descansa",
            "arma en casa un pequeño rincón solo para descansar",
            "si hay tensión en casa, sal unos minutos afuera"),
        5: ("encuéntrate con alguien con quien puedas reír a gusto",
            "dile a alguien las palabras cálidas que hace tiempo quieres decirle",
            "no esperes que adivinen lo que necesitas. Pide atención directamente"),
        6: ("acuéstate un poco más temprano al menos una noche", "elige un hábito simple que te deje más calma",
            "cancela una tarea pequeña y usa ese tiempo para descansar"),
        7: ("pregúntale a alguien cercano cómo está y cuéntale de ti",
            "planea una noche para simplemente estar con alguien cercano",
            "antes de ofenderte, di qué es exactamente lo que te falta"),
        8: ("cuéntale a alguien de confianza un sentimiento que te guardabas",
            "escribe libremente sobre un sentimiento que vuelve una y otra vez",
            "si sientes celos o miedo, anota los hechos aparte de las suposiciones"),
        9: ("ve a un lugar donde no estuviste, aunque quede cerca", "elige un libro o un lugar que te levante el ánimo",
            "si las ideas de alguien te alteran, vuelve a la conversación más tarde"),
        10: ("elige una tarea de trabajo que te deje con más energía",
             "anota qué parte de tu trabajo despierta en ti sentimientos cálidos",
             "después de un día difícil, haz una pausa antes de hablar del trabajo en casa"),
        11: ("encuéntrate con tus amistades en un lugar donde te sientas a gusto de verdad",
             "escríbele a alguien a quien extrañas",
             "si sientes que te dejaron de lado, escríbele tú primero a alguien"),
        12: ("pasa al menos media hora en calma y sin el teléfono",
             "anota un sueño o un pensamiento que despierta un sentimiento fuerte",
             "si sientes tristeza sin razón, descansa y pide a alguien que te acompañe"),
    },
    "Mercury": {
        1: ("empieza una conversación que suelen empezar otras personas", "pon una idea importante en pocas palabras",
            "antes de responder, repite para ti qué quieres decir exactamente"),
        2: ("haz un plan simple de ingresos y gastos para el mes",
            "compara tres ofertas antes de una compra importante",
            "revisa los montos y las condiciones antes de pagar cualquier cosa"),
        3: ("envía la carta o el mensaje que vienes postergando", "inscríbete en una clase corta o lee sobre un tema "
            "nuevo", "vuelve a leer un mensaje importante antes de enviarlo"),
        4: ("acuerda una tarea de la casa con la gente con la que vives o, si vives sin compañía, escribe un plan de "
            "tareas de la casa", "junta en un solo lugar los papeles importantes de tu vivienda",
            "si una conversación en casa da vueltas en círculo, anota la pregunta y vuelve a ella más tarde"),
        5: ("anota una idea divertida o creativa y compártela", "prueba un juego o una actividad que pida ingenio "
            "rápido", "antes de bromear, piensa si la broma puede lastimar a la otra persona"),
        6: ("haz una lista de pendientes y empieza por la tarea más corta",
            "busca una forma más simple de hacer una tarea diaria",
            "revisa las fechas y los detalles de un trabajo antes de darlo por terminado"),
        7: ("hablen con otra persona de qué espera cada parte", "anota las condiciones en las que te resulta cómodo "
            "trabajar en conjunto", "repite con tus palabras lo que oíste y pregunta si entendiste bien"),
        8: ("junta los hechos sobre una cuestión difícil antes de hablarla",
            "hazle a alguien de confianza la pregunta que hace tiempo evitas",
            "no firmes papeles de dinero con prisa. Anota primero lo que no está claro"),
        9: ("intercambia ideas con alguien que tiene otra experiencia", "elige un tema grande y busca un buen libro o "
            "un curso sobre él", "si discuten sobre ideas, pregunta en qué se basa la opinión de la otra persona"),
        10: ("describe brevemente los resultados de tu trabajo", "actualiza tu currículum, tu portafolio o la "
             "descripción de lo que sabes hacer", "pide la tarea por escrito antes de empezar a trabajar en ella"),
        11: ("pide consejo a alguien que conoce mejor el tema", "invita a gente que conoces a hablar de una idea útil",
             "anota qué acordó el grupo y quién se encarga de qué"),
        12: ("anota tus pensamientos antes de dormir y deja la decisión para la mañana",
             "escribe una página solo para ti sobre lo que te preocupa",
             "si tus pensamientos dan vueltas en círculo, anótalos y pasa a una tarea simple"),
    },
    "Venus": {
        1: ("cambia algo de tu aspecto que te guste", "ponte algo con lo que te sientas tú y encuéntrate con alguien "
            "agradable", "no cambies solo porque alguien dio su opinión"),
        2: ("compra una sola cosa que de verdad necesites y te encante, o anota lo que ya tienes de sobra",
            "haz una lista de lo que de verdad disfrutas pagar",
            "posterga una compra no planeada al menos un día"),
        3: ("hazle a alguien un elogio sincero", "escríbele un mensaje cálido a alguien que te interesa",
            "si unas palabras te dolieron, explica con calma qué fue exactamente lo desagradable"),
        4: ("haz más acogedor un rincón de tu casa", "cocina algo rico para ti o invita a alguien cercano",
            "no calles solo para mantener la paz en casa. Menciona un deseo sin reproches"),
        5: ("planea una cita o una noche para tu actividad favorita", "haz algo bello con tus propias manos",
            "no pongas a prueba los sentimientos con indirectas. Di directamente qué te gustaría"),
        6: ("haz más agradable una obligación del trabajo o de la casa",
            "suma a tu rutina un pequeño placer diario",
            "no tomes el trabajo ajeno solo para no disgustar a nadie"),
        7: ("elige con alguien cercano una actividad que disfruten ambas partes",
            "dile a alguien cercano qué valoras en esa persona", "anota qué te da una relación y qué te falta. Empieza "
            "la conversación por un punto"),
        8: ("habla con calma con alguien cercano sobre cómo reparten los gastos y anota lo acordado. Si no tienen "
            "gastos en común, cuéntale una cosa que te ayuda a confiar",
            "nombra con sinceridad una necesidad de la que cuesta hablar con alguien cercano",
            "no empieces una conversación sobre dinero o celos con enojo. Anota primero qué te molestó exactamente y "
            "habla cuando estés con calma"),
        9: ("ve a una exposición o a un concierto, o mira una película de otra cultura",
            "conoce la comida, la música o el arte de otro país",
            "si tú y alguien cercano ven el futuro de distinta manera, nombren una meta en común"),
        10: ("agradécele a alguien que te ayudó en el trabajo o en el estudio",
             "presenta tu trabajo de forma que sea agradable de ver",
             "no aceptes condiciones desfavorables solo para caer bien"),
        11: ("invita a tus amistades a un encuentro sencillo", "ve a un lugar donde puedas conocer gente con gustos "
             "parecidos", "cuéntale a una amistad tu límite con amabilidad pero directamente"),
        12: ("escucha a solas tu música favorita", "haz un favor a alguien y no esperes agradecimiento",
             "no rescates a nadie a costa de tus fuerzas. Decide primero para qué te alcanza el tiempo"),
    },
    "Mars": {
        1: ("da el primer paso en algo que hace tiempo postergas", "prueba un ejercicio físico a tu medida",
            "si sientes enojo, sal a caminar antes de responder"),
        2: ("haz una llamada o envía un correo que pueda traerte ingresos", "termina un trabajo por el que podrían "
            "pagarte", "no gastes por impulso. Vuelve a la compra un día después"),
        3: ("haz directamente la pregunta cuya respuesta necesitas", "resuelve un trámite cerca de casa",
            "no respondas enseguida a un mensaje duro y no te apures en el camino"),
        4: ("arregla u ordena una cosa en casa", "empieza una tarea de la casa para la que te faltaba decisión",
            "suelta la irritación con movimiento antes de hablar con tu familia"),
        5: ("participa en un juego o una actividad movida", "da el primer paso hacia una persona o una pasión que te "
            "atrae", "no intentes ganar a cualquier precio. Decide de antemano cuándo vas a parar"),
        6: ("toma una tarea de trabajo que hace tiempo postergas o empieza a entrenar a tu medida",
            "elige una tarea difícil y dale media hora sin pausas",
            "haz una pausa antes de sentir que ya no te quedan fuerzas"),
        7: ("propón hacer una cosa útil en conjunto con otra persona", "di tú primero qué quieres del trabajo en "
            "común", "en una discusión, nombra tu meta y no el error de la otra persona"),
        8: ("da el primer paso en un asunto difícil: haz una llamada, una pregunta o calcula los costos",
            "nombra con calma el miedo que te impide actuar", "no exijas una respuesta inmediata. Anota los hechos y "
            "habla cuando estés con calma"),
        9: ("planea una caminata activa o una escapada de fin de semana", "inscríbete en un curso o haz la primera "
            "tarea", "no intentes convencer a alguien que no quiere escuchar"),
        10: ("propón una solución a un problema del trabajo o del estudio", "toma una tarea en la que puedas mostrar "
             "iniciativa", "si te critican, anota primero los comentarios y después responde"),
        11: ("propón un primer paso concreto a tus amistades o colegas", "empieza un proyecto en común con una tarea "
             "corta y simple", "no hagas todo por el grupo. Pídele a otra persona que tome una parte"),
        12: ("termina algo que hace tiempo ocupa tu atención", "suelta la tensión con una caminata tranquila o "
             "estiramientos", "si se acumuló enojo, escribe sobre él y después ponte en movimiento"),
    },
    "Jupiter": {
        1: ("prueba algo que no hiciste antes pero que tenías ganas de hacer", "di que sí a una oportunidad nueva "
            "que sientes tuya", "antes de prometer, revisa cuánto tiempo libre tienes"),
        2: ("compara dos formas de aumentar tus ingresos", "invierte un poco de tiempo o dinero en una habilidad que "
            "te será útil", "ponte un límite de gasto antes de comprar cualquier cosa"),
        3: ("aprende algo útil y cuéntaselo a otra persona", "conoce a alguien cuya experiencia te interesa",
            "elige un solo tema nuevo y anota los demás para después"),
        4: ("libera espacio en casa para lo que de verdad necesitas", "invita gente o piensa cómo hacer tu hogar más "
            "cómodo", "calcula todos los costos antes de planear grandes cambios en casa"),
        5: ("prueba una actividad nueva solo por el gusto de hacerla", "suma a tus planes un evento alegre para "
            "esperar con ganas",
            "antes de un juego, una celebración o una compra, decide cuánto puedes gastar"),
        6: ("simplifica una cosa que haces todos los días", "suma un hábito útil a tu rutina",
            "no tomes una tarea nueva hasta terminar una vieja"),
        7: ("habla de un plan que pueda beneficiarte a ti y a otra persona",
            "conoce a alguien con quien te resulte interesante crecer",
            "antes de un trato, anota qué promete exactamente cada parte"),
        8: ("pregunta por las condiciones de la ayuda o el apoyo que necesitas", "averigua más sobre un tema difícil "
            "que antes evitabas", "no asumas nuevos compromisos de dinero hasta conocer el monto completo"),
        9: ("planea un viaje o busca un curso para el futuro", "habla con alguien que sabe más de un tema que te "
            "importa", "revisa las fechas y el costo de un viaje o un curso antes de pagar"),
        10: ("cuéntale tu meta a alguien que pueda aconsejarte", "busca una oportunidad de crecer en tu trabajo",
             "no aceptes enseguida una oferta impresionante. Pide las condiciones por escrito y date una pausa"),
        11: ("ve a un encuentro de gente interesada en lo mismo que tú", "propón un proyecto en común y di en qué "
             "ayudaría", "elige un encuentro y rechaza con calma el que sobra"),
        12: ("descansa sin planear ningún resultado útil", "ayuda a alguien en algo que esté a tu alcance",
             "no esperes que todo se resuelva solo. Elige un paso pequeño"),
    },
    "Saturn": {
        1: ("cumple una pequeña promesa que te hiciste", "elige un hábito y ponle una hora cómoda",
            "cambia un reproche duro hacia ti por una descripción de lo que ya hiciste"),
        2: ("aparta una suma que puedas permitirte o anota tus gastos regulares", "haz un plan de dinero para los "
            "próximos tres meses", "recorta un gasto innecesario, pero guarda dinero para lo necesario"),
        3: ("pon por escrito un acuerdo importante y comprueba que todo el mundo lo entiende igual",
            "empieza a estudiar con una sesión corta y regular", "si cuesta empezar una conversación, escribe la "
            "primera frase"),
        4: ("termina una tarea de la casa que lleva mucho tiempo esperando", "haz un plan de tareas de la casa para "
            "el mes", "no cargues con todas las preocupaciones de la casa. Posterga una o pide ayuda"),
        5: ("dedica media hora a una actividad favorita y termina al menos una parte",
            "fija un tiempo regular para la creatividad o para tu gente cercana",
            "guarda al menos media hora para lo que te da alegría"),
        6: ("sostén durante el día una regla útil", "arma un horario con lugar para el trabajo y para el descanso",
            "pasa una tarea a un día más realista y haz una pausa"),
        7: ("aclara por escrito o en voz alta quién se encarga de qué", "habla de un plan en común a largo plazo con "
            "otra persona", "si no se cumplió un acuerdo, revisen con calma sus condiciones"),
        8: ("da un paso a tu medida para ordenar un asunto de dinero difícil. Si no hay un asunto así, quita del "
            "medio un acuerdo que ya no sirve", "averigua qué reglas te ayudan a confiar en los demás",
            "no cargues a solas una preocupación pesada. Pide consejo a alguien de confianza"),
        9: ("marca en tu calendario un tiempo para estudiar o preparar un viaje", "haz un plan de estudio de unas "
            "pocas etapas simples", "si un plan se retrasa, busca un paso que puedas dar ahora mismo"),
        10: ("termina una parte de un trabajo largo", "decide de qué resultado te haces responsable",
             "habla o pon por escrito los límites de tu tarea para no tomar de más"),
        11: ("cumple una promesa que hiciste a tus amistades o a un equipo", "decide tu papel en un proyecto en común "
             "a largo plazo", "si te cansaron las obligaciones compartidas, deja una de ellas"),
        12: ("termina una tarea vieja que todavía recuerdas", "suma a tu semana un tiempo regular de calma",
             "anota lo que te pesa y marca aquello de lo que no eres responsable"),
    },
    "Uranus": {
        1: ("prueba cambiar un detalle de siempre en tu aspecto", "conoce gente nueva de una forma que no sueles usar",
            "si quieres hacer algo por llevar la contraria, nombra primero qué quieres"),
        2: ("averigua una forma poco común de ganar o ahorrar dinero", "revisa tus suscripciones y tus gastos de "
            "siempre", "no cambies tu fuente de ingresos con prisa. Calcula primero tu colchón de dinero"),
        3: ("prueba una aplicación o una forma de aprender nueva", "anota la primera idea poco común que se te ocurra",
            "confirma la hora antes de un encuentro y ten un plan de reserva"),
        4: ("reacomoda algo en casa para que sea más cómodo", "prueba una rutina nueva en casa al menos un día",
            "no cambies todo en casa de golpe. Empieza por lo que es fácil deshacer"),
        5: ("prueba una actividad creativa que nunca probaste", "pasa un día libre de otra manera que la de siempre",
            "si una pasión está cambiando, no te apures a prometer ni a rechazar"),
        6: ("prueba una forma más cómoda de hacer una tarea diaria", "cambia el orden de tus tareas por un día",
            "guarda en tu horario una hora libre por si las cosas cambian"),
        7: ("pregúntale a otra persona cuánto tiempo libre necesita cada parte",
            "propón una forma nueva de pasar tiempo en compañía",
            "si quieres tomar distancia, pide una pausa y di cuándo seguirán la conversación"),
        8: ("suelta un miedo que ya no te ayuda: nómbralo y busca un ejemplo que muestre lo contrario",
            "intenta mirar un viejo problema de otra manera",
            "si las condiciones de dinero cambian de pronto, pide una explicación por escrito"),
        9: ("escucha un punto de vista distinto del tuyo", "ve a algún lugar cercano sin un plan detallado, si es "
            "seguro", "antes de cambiar planes de estudio o de viaje, revisa los costos de cancelación"),
        10: ("propón una solución poco convencional en tu trabajo", "prueba un papel nuevo o una forma nueva de "
             "presentar tu trabajo", "no dejes el trabajo o el estudio por una discusión. Anota otras dos opciones"),
        11: ("pásate por un encuentro de gente con un pasatiempo poco común", "propón un formato nuevo para un "
             "proyecto en común", "no cortes un vínculo en caliente. Di que necesitas tiempo"),
        12: ("cambia un ritual de la noche que ya no te ayuda", "anota un pensamiento inesperado que llega en la "
             "calma", "si sientes inquietud, haz una tarea conocida y simple y posterga cualquier gran decisión"),
    },
    "Neptune": {
        1: ("muestra tu lado creativo de la forma que te guste", "escúchate y anota qué quieres sin consejos de nadie",
            "antes de adaptarte a los demás, nombra un deseo propio"),
        2: ("usa una habilidad creativa o apoya algo que te inspire", "anota qué cosas tienen para ti un valor más "
            "allá del dinero", "revisa el monto, la fecha y las condiciones antes de dar o recibir dinero"),
        3: ("escribe un cuento breve, un poema o unas imágenes", "sal a caminar y anota los pensamientos que lleguen",
            "repite por escrito lo importante y confirma la fecha y el lugar"),
        4: ("crea en casa un ambiente tranquilo con luz, música o silencio", "pasa tiempo en casa sin el teléfono y "
            "piensa qué te hace sentir en casa", "si algo queda sin decir en la familia, pregunta en vez de inventar "
            "la respuesta"),
        5: ("dedica tiempo a la música, el dibujo o la danza", "empieza un proyecto creativo sin juzgar el resultado",
            "anota qué sabes con certeza de una persona y qué solo imaginas"),
        6: ("suma música o una pausa corta a una tarea rutinaria", "haz una tarea con cuidado y sin prisa",
            "si tu horario se desarma, deja solo dos tareas por día"),
        7: ("comparte un sueño con alguien de confianza", "pasa tiempo con alguien cercano sin teléfonos",
            "pide que te aclaren una promesa y no completes los huecos por la otra persona"),
        8: ("escribe una carta sobre lo que viviste que no tengas que enviar", "busca música o arte que te ayude a "
            "atravesar un sentimiento fuerte", "anota por separado los hechos y los miedos sobre una situación "
            "difícil"),
        9: ("elige una película, un libro o un lugar que te inspire", "conoce una enseñanza nueva, pero conserva tus "
            "propias preguntas", "comprueba las promesas de un maestro, un curso o quienes organizan un viaje"),
        10: ("suma creatividad a una tarea", "anota qué sentido quieres ver en tu trabajo",
             "si una tarea no está clara, pide una descripción del resultado esperado"),
        11: ("ayuda en una causa común cercana a tu corazón", "cuéntales a tus amistades un sueño en el que te animas "
             "a trabajar", "aclara quién hace cada parte de un plan en común, y cuándo"),
        12: ("pasa tiempo a solas y escucha música tranquila", "anota un sueño o una imagen que te intrigó",
             "si quieres esconderte de todo, primero duerme y habla con alguien"),
    },
    "Pluto": {
        1: ("cambia una cosa que sueles hacer para protegerte de la gente", "anota cuáles de tus fortalezas quieres "
            "mostrar más a menudo", "si alguien se adueña de la iniciativa, nombra con calma uno de tus límites"),
        2: ("cambia un hábito con el dinero que te perjudica", "anota qué te da sensación de valor además del dinero",
            "no tomes una decisión de dinero bajo presión. Pide tiempo para pensar"),
        3: ("busca la raíz de una cuestión que hace tiempo te interesa", "estudia un tema complejo más a fondo que de "
            "costumbre", "si una conversación se vuelve presión, propón una pausa y un momento para seguir"),
        4: ("deshazte de una cosa en casa ligada a un pasado desagradable", "pregúntale a tu familia por su historia "
            "o anota lo que sabes", "no repitas una vieja discusión de familia. Nombra solo lo que importa ahora"),
        5: ("pon un sentimiento fuerte en un trabajo creativo", "dedica tiempo a lo que de verdad te absorbe",
            "si sientes celos, no vigiles a la persona. Di qué te preocupa"),
        6: ("deja un hábito dañino al menos por un día", "concéntrate en una tarea difícil sin tareas de más",
            "si intentas controlarlo todo, delega o simplifica una tarea"),
        7: ("habla con alguien cercano de lo que te ayuda a confiar", "nombra un cambio importante que quieres en una "
            "relación", "si aparece presión en una conversación, nombra tu límite y haz una pausa"),
        8: ("da un paso pequeño para terminar algo que hace tiempo te pesa", "anota qué te animas a cambiar después "
            "de una experiencia difícil", "anota qué puedes cambiar y qué no. Empieza solo por lo primero"),
        9: ("contrasta con los hechos una de tus creencias de siempre", "averigua sobre un punto de vista que te hace "
            "pensar", "no impongas tu verdad ni aceptes la ajena bajo presión"),
        10: ("decide qué influencia quieres tener en tu trabajo", "emprende un cambio que de verdad importe para tu "
             "trabajo o tu estudio", "no te dejes arrastrar a una lucha de poder. Aclara de qué se encarga cada "
             "persona"),
        11: ("apoya una causa común que pueda cambiar algo", "averigua con quién compartes valores reales",
             "si alguien manda a todo el mundo, propón decidir en conjunto o aléjate de la discusión"),
        12: ("anota un viejo miedo y lo que te ayuda a manejarlo", "despídete de un hábito que ya no te ayuda",
             "si un viejo sentimiento se volvió demasiado fuerte, busca apoyo"),
    },
}

ANGLE = {          # Ascendente y MC: (apoyo), (conjunción), (tensión), tres opciones cada uno
    "Ascendant": {
        "soft": ("conoce a una persona nueva o empieza tú una conversación", "toma un pequeño proyecto nuevo a tu "
                 "nombre", "muéstrale a la gente lo que haces bien"),
        "conj": ("cambia una cosa de tu aspecto o de tu forma de empezar conversaciones", "anota cómo quieres ser en "
                 "una situación nueva, y pruébalo", "empieza algo nuevo con el paso más pequeño"),
        "hard": ("antes de responder a la presión, haz una pausa y nombra tu límite", "antes de un encuentro "
                 "importante, anota cómo quieres comportarte", "si te malinterpretaron, explica tu intención en una "
                 "frase"),
    },
    "Medium_Coeli": {
        "soft": ("muestra los resultados de tu trabajo o de tu estudio", "cuéntale tu meta a alguien que pueda "
                 "aconsejarte", "da un paso que te acerque a una meta importante"),
        "conj": ("escribe tu meta profesional en una frase y empieza por la parte más simple", "prueba un papel o una "
                 "tarea nueva que sientas tuya", "actualiza la descripción de lo que sabes hacer y quieres lograr"),
        "hard": ("aclara qué se espera de tu trabajo o estudio antes de cambiar nada", "anota a qué no "
                 "renunciarías por un logro", "no respondas enseguida a una crítica. Anota primero qué tiene "
                 "de útil"),
    },
}

HOUSE = {          # segundo y tercer consejo para la misma casa
    1: {"soft": ("haz por tu cuenta algo que hace tiempo quieres probar", "saluda tú primero y cuenta un poco de ti"),
        "conj": ("decide qué cosa nueva quieres sumar a tu día", "elige un rasgo que quieras mostrar con más "
                 "valentía"),
        "hard": ("no te apures a cambiar todo en ti. Elige una cosa pequeña", "respira con calma unas veces antes de "
                 "una conversación")},
    2: {"soft": ("calcula qué cubre ya tu dinero", "usa una habilidad que pueda servirles a otras personas"),
        "conj": ("mira en qué gastas más", "anota qué es de verdad valioso para ti"),
        "hard": ("compara una compra con tu presupuesto", "no prestes ni gastes dinero bajo presión")},
    3: {"soft": ("pregunta por algo que hace tiempo no entiendes", "escríbele a alguien con quien disfrutas hablar"),
        "conj": ("aprende algo nuevo en media hora", "camina por una calle desconocida pero segura"),
        "hard": ("aclara lo principal con una pregunta corta", "deja más tiempo para el camino y para las respuestas")},
    4: {"soft": ("quita de en medio una cosa que estorba en casa", "haz en casa algo que te devuelva la calma"),
        "conj": ("averigua qué le falta a tu hogar para sentirse acogedor", "mira fotos viejas o anota un buen "
                 "recuerdo"),
        "hard": ("posterga una conversación difícil en casa hasta que estés con calma", "haz una tarea de la casa en "
                 "vez de todas a la vez")},
    5: {"soft": ("haz algo agradable sin ninguna utilidad", "comparte tu alegría con otra persona"),
        "conj": ("vuelve a un pasatiempo que alguna vez te encantó", "prueba dibujar, jugar o inventar algo nuevo"),
        "hard": ("no compares tu pasatiempo con los resultados ajenos", "descansa primero y después decide si "
                 "quieres seguir")},
    6: {"soft": ("prepara tu lugar de trabajo por la mañana", "suma una caminata corta a tu día"),
        "conj": ("anota la hora del día en que el trabajo te sale más fácil", "cambia un hábito incómodo por uno más "
                 "simple"),
        "hard": ("deja un respiro entre dos tareas", "tacha de tu lista la tarea menos importante")},
    7: {"soft": ("propón encontrarte con alguien para conversar", "agradécele a alguien algo concreto que hizo"),
        "conj": ("pregúntale a otra persona qué le importa", "decide qué tipo de colaboración o cercanía quieres"),
        "hard": ("escucha la respuesta hasta el final antes de objetar", "ofrece un acuerdo intermedio solo donde "
                 "puedas cumplirlo")},
    8: {"soft": ("haz una pregunta que te ayude a confiar más", "anota qué experiencia difícil te hizo más fuerte"),
        "conj": ("nombra una cosa que te animas a soltar", "empieza un diario sobre un cambio difícil"),
        "hard": ("no busques significados ocultos hasta conocer los hechos", "posterga una decisión si sientes miedo "
                 "o presión")},
    9: {"soft": ("mira una charla sobre un tema que te interesa", "averigua sobre un lugar que te gustaría visitar"),
        "conj": ("empieza a leer un libro que podría cambiar tu mirada", "anota una pregunta a la que buscas "
                 "respuesta"),
        "hard": ("revisa la fuente antes de discutir", "no cambies planes de viaje o de estudio sin calcular los "
                 "costos")},
    10: {"soft": ("pide una opinión sobre tu trabajo o tu proyecto", "anota un resultado del que te enorgulleces"),
         "conj": ("decide qué resultado quieres dentro de tres meses", "averigua más sobre un papel o un tipo de "
                  "trabajo que te interesa"),
         "hard": ("anota los requisitos y marca lo que no está claro", "no tomes una tarea nueva hasta calcular tu "
                  "tiempo")},
    11: {"soft": ("pregúntales a tus amistades en qué podrías serles útil", "busca un evento donde se junte gente con "
                  "tus intereses"),
         "conj": ("anota un sueño y a alguien con quien te gustaría hablar de él", "súmate a un proyecto en común "
                  "nuevo"),
         "hard": ("comprueba que todo el mundo entienda igual el plan en común", "no respondas en un chat de grupo "
                  "con enojo")},
    12: {"soft": ("sal a caminar a solas y sin prisa", "tira o termina algo que hace tiempo no necesitas"),
         "conj": ("dedica una noche al descanso y a escribir para ti", "anota qué te gustaría terminar"),
         "hard": ("descansa antes de buscar la causa de tu inquietud", "pide un poco de ayuda en vez de aguantar en "
                  "silencio")},
}

# La introducción con la fecha queda en la etiqueta: «Alrededor del 22 de diciembre de 2026: …».
FRAGMENT_TABLES = ("NEAR", "ANGLE", "HOUSE")
