"""Textos en español de las circunstancias adicionales (28.12.2026): qué más se activa en tu carta cuando se toca un
punto — sus vínculos cercanos en la carta natal, las casas que rige, otros tránsitos a él al mismo tiempo. Lógica —
es_links.py (refleja natal_links.natal_circumstances); claves y variantes como en texts_links_en.py.

Ritmo como en la muestra ucraniana: el hecho y su conclusión juntos («…, así que…»), el resultado aparte; dos o tres
frases por circunstancia. Las oraciones de ALSO, HELP, RULED, SUPPORT y CAUTION empiezan con minúscula: van tras
«así que» / «Como resultado,» o se ponen en mayúscula como frase propia.
"""

# --- el puente hacia las circunstancias: por qué aparecen -------------------------------------------------------------
BRIDGE = ["A través de {natal}, esta influencia llega también a otras áreas de tu vida.",
          "La influencia no se queda en un solo lado de ti: a través de {natal} va más lejos.",
          "Al tocar {natal}, el tránsito llega también a otras partes de tu carta."]
WHEN = "en este periodo"
ACTOR_NOW = "Ahora mismo, {planet}"
ACTOR_PART = "Durante parte de este periodo, {planet}"

# --- vínculos en la carta natal -----------------------------------------------------------------------------------
NATAL_LEAD = ["En tu carta natal, ", "Al mismo tiempo, desde tu nacimiento ", "También desde tu nacimiento "]
NATAL_NEXT = "Además, "                       # antes de las casas regidas, cuando ya se nombraron vínculos
RESULT = "Como resultado, {text}"             # {Result}: una vez por párrafo y no antes de «esto»
PAIR_REL = {"soft": "está en armonía con", "conj": "está justo al lado de", "hard": "está en tensión con"}
NATAL_ALSO = {          # (este tránsito, el vínculo natal); {when} — «en este periodo»
    ("open", "open"): ["{lead}{n} {rel}, así que este apoyo se extiende más. {Result}.",
                       "{lead}{n} {rel}, así que juntos estos lados de ti ayudan todavía más. {Text}."],
    ("open", "hard"): ["{lead}{n} {rel}, y {when} esa vieja tensión es más fácil de aliviar. {Text}.",
                       "{lead}{n} {rel}, y {when} les resulta más fácil encontrar un terreno común. {Result}."],
    ("hard", "open"): ["{lead}{n} {rel}, y ese es tu sostén interior. {Text}.",
                       "{lead}{n} {rel}, y este vínculo te ayudará a sobrellevar la tensión. {Text}."],
    ("hard", "conj"): ["{lead}{n} {rel}, así que la tensión toca estos dos lados de ti. {Text}.",
                       "{lead}{n} {rel}, y estos dos lados de ti nunca actúan por separado. Por eso {text}."],
    ("conj", "open"): ["{lead}{n} {rel}, y {when} este vínculo se nota más. {Text}.",
                       "{lead}{n} {rel}, así que {when} estos lados de ti aparecen a la vez. {Result}."],
    ("conj", "hard"): ["{lead}{n} {rel}, y {when} esta contradicción interior se nota más. {Text}."],
    ("hard", "hard"): ["{lead}{n} {rel}, así que una contradicción interior conocida puede agudizarse. {Text}.",
                       "{lead}{n} {rel}, y {when} eso se nota más. {Text}."],
}
NATAL_MORE = {("open", "open"): "{lead}{n} {rel}, así que {text}.", ("open", "hard"): "{lead}{n} {rel}, y {when} {text}.",
              ("hard", "open"): "{lead}{n} {rel}, así que {text}.", ("hard", "conj"): "{lead}{n} {rel}, así que {text}.",
              ("hard", "hard"): "{lead}{n} {rel}, así que {text}.", ("conj", "open"): "{lead}{n} {rel}, así que {text}.",
              ("conj", "hard"): "{lead}{n} {rel}, así que {text}."}
# Dos puntos tuyos vinculados desde el nacimiento se tocan a la vez; {actor} — «Ahora mismo, Saturno».
BOTH_HIT = {
    "open": ["{lead}{n} {rel}. {actor} apoya a ambos puntos, así que les resulta más fácil trabajar en equipo. "
             "{Result}."],
    "hard": ["{lead}{n} {rel}. {actor} está en tensión con ambos puntos, así que hará falta más paciencia. {Text}."],
    "mixed": ["{lead}{n} {rel}. {actor} ayuda a uno de estos puntos y está en tensión con el otro. Hace falta "
              "equilibrio, y tienes en qué apoyarte: {text}."],
}
BOTH_MORE = {
    "open": "{lead}{n} {rel}. {actor} apoya tanto a {n_acc} como a {m_acc}, así que {text}.",
    "hard": "{lead}{n} {rel}. {actor} tensa tanto a {n_acc} como a {m_acc}, así que {text}.",
    "mixed": "{lead}{n} {rel}. {actor} apoya a {calm_acc} y está en tensión con {tense_inst}, así que {text}.",
}
LINK_MAX = 2            # vínculos generales («así que les resulta más fácil trabajar en equipo») — como mucho dos veces

# Lo que añade el otro punto natal: (open, hard) × 2.
ALSO = {
    "Sun": {"open": ("es más fácil entender qué quieres tú", "tienes más confianza para una decisión importante"),
            "hard": ("cuesta más defender tu propia elección", "las dudas pueden quitarte la fuerza que necesitas para "
                     "lo principal")},
    "Moon": {"open": ("sientes más calma por dentro, y tus necesidades se notan con más facilidad",
                      "es más fácil aceptar el apoyo de las personas cercanas"),
             "hard": ("los sentimientos reaccionan con más fuerza, y el descanso se vuelve imprescindible",
                      "el resentimiento o el cansancio pueden calar más hondo que de costumbre")},
    "Mercury": {"open": ("es más fácil encontrar las palabras justas y pensar bien una decisión",
                         "una idea útil se convierte antes en un plan"),
                "hard": ("cuesta más hablar con calma y escuchar todos los argumentos",
                         "tus pensamientos dan vueltas sobre un mismo tema, y ayuda escribirlos")},
    "Venus": {"open": ("es más fácil cuidar tus relaciones y notar lo que te alegra",
                       "las relaciones cálidas te dan fuerza"),
              "hard": ("las relaciones o los gastos pueden pedir una conversación honesta",
                       "cuesta más distinguir si de verdad necesitas lo que quieres")},
    "Mars": {"open": ("es más fácil pasar de pensar a hacer", "tienes más fuerza para un paso difícil"),
             "hard": ("la irritación puede empujarte a un paso apresurado",
                      "necesitas moverte, o la irritación se vuelve fácilmente una discusión")},
    "Jupiter": {"open": ("es más fácil ver una oportunidad donde antes solo había un problema",
                         "la fe en el éxito sostiene un plan a largo plazo"),
                "hard": ("es fácil sobrestimar lo que puedes hacer o prometer de más",
                         "las esperanzas necesitan algo de cálculo, o pueden terminar en desilusión")},
    "Saturn": {"open": ("es más fácil cumplir una promesa y hacer que un resultado dure",
                        "la paciencia te ayuda a llevar una tarea hasta el final"),
               "hard": ("las obligaciones pesan más, y conviene repartir algunas",
                        "tu crítico interior puede hablar más fuerte de lo que debería")},
    "Uranus": {"open": ("es más fácil dejar un hábito que estorba", "una idea inusual te ayuda a encontrar una salida"),
               "hard": ("crecen las ganas de cambio, y los cambios salen mejor paso a paso",
                        "las sorpresas te desequilibran más que de costumbre")},
    "Neptune": {"open": ("la intuición te dice lo que los hechos no muestran",
                         "la imaginación te ayuda a encontrar un enfoque nuevo"),
                "hard": ("es fácil tomar un deseo por un hecho, y lo importante necesita comprobación",
                         "el cansancio puede borrar la línea entre una suposición y un hecho")},
    "Pluto": {"open": ("encuentras fuerza para cambiar lo que hace tiempo no funciona",
                       "es más fácil soltar un control que no necesitas"),
              "hard": ("pueden crecer las ganas de controlarlo todo", "un miedo viejo puede influir más en tus "
                       "decisiones")},
    "Ascendant": {"open": ("esto lo notarán incluso personas que acaban de conocerte",
                           "es más fácil empezar algo nuevo con confianza"),
                  "hard": ("otras personas pueden notar tu tensión interior",
                           "tu primera impresión puede resultar más reservada o más brusca de lo que te gustaría")},
    "Medium_Coeli": {"open": ("esto puede ayudar también en tu trabajo", "es más fácil dar un paso hacia una meta "
                              "importante"),
                     "hard": ("esto puede influir en las decisiones de trabajo",
                              "antes de un paso grande en el trabajo, ayuda sopesar todas las consecuencias")},
}
# Cuando el punto tocado está bajo tensión y el otro lo apoya: qué ayuda.
HELP = {
    "Sun": ("recuerda qué quieres tú", "apóyate en aquello de lo que ya tienes certeza"),
    "Moon": ("cuidar tu propia calma y hablar con las personas cercanas te ayudará",
             "el descanso te devolverá la claridad"),
    "Mercury": ("ayudará pasar el problema al papel", "una conversación serena te ayudará a encontrar una solución"),
    "Venus": ("la calidez de las personas cercanas y las cosas que disfrutas te devolverán la fuerza",
              "recuerda qué te importa de verdad"),
    "Mars": ("una acción concreta o la actividad física aliviarán la tensión", "tendrás fuerza suficiente para dar el "
             "primer paso"),
    "Jupiter": ("mirar hacia adelante te ayudará a ver otras opciones", "ayudará el consejo de alguien con más "
                "experiencia"),
    "Saturn": ("un plan claro y la paciencia te ayudarán a mantener el equilibrio",
               "apóyate en lo que ya pasó la prueba del tiempo"),
    "Uranus": ("una solución inusual puede ser la salida", "más libertad en tu agenda habitual aliviará la tensión"),
    "Neptune": ("la música, el silencio o el trabajo creativo te ayudarán a calmarte",
                "escucha tu intuición y después contrástala con los hechos"),
    "Pluto": ("puedes apoyarte en las crisis que ya atravesaste",
              "tendrás fuerza para soltar lo que estorba"),
    "Ascendant": ("tu facilidad para empezar algo nuevo ayudará a poner las cosas en marcha",
                  "tu manera natural de tratar con la gente ayudará a que se entiendan"),
    "Medium_Coeli": ("una meta a largo plazo te ayudará a distinguir lo importante de lo pasajero",
                     "tu experiencia en el trabajo te sugerirá una decisión serena"),
}

# --- las casas que rige un punto en la carta natal ----------------------------------------------------------------
RULES_NATAL = "{lead}{point} {rules} {houses}, así que {text}."
RULES_TRAD = ", y tradicionalmente también "       # «rige la casa 2, y tradicionalmente también la 5»
RULES_AND = ". Además, "                           # las conclusiones de dos casas — frases separadas
RULED = {
    1: {"open": ("es más fácil empezar algo en tu propio nombre", "la gente nota antes tu confianza"),
        "hard": ("puede parecer que la gente no te ve como eres", "empezar algo nuevo puede costar más que de "
                 "costumbre")},
    2: {"open": ("ganar o ahorrar puede resultar más fácil", "es más fácil ponerle un precio justo a tu trabajo"),
        "hard": ("pueden aparecer gastos de más o dudas sobre tu propio valor",
                 "antes de una compra grande ayuda revisar una vez más tu presupuesto")},
    3: {"open": ("el estudio, o una conversación que llevas tiempo posponiendo, sale con más facilidad",
                 "una noticia útil puede llegar de parientes, vecinos o conocidos"),
        "hard": ("los mensajes o las charlas con parientes pueden llevar a malentendidos",
                 "un estudio o un viaje corto pueden llevar más tiempo de lo previsto")},
    4: {"open": ("en casa puede haber más calma, y es más fácil ponerte de acuerdo con la familia",
                 "es buen momento para los asuntos de tu hogar"),
        "hard": ("la tensión puede pasar a los asuntos de casa o a las charlas con la familia",
                 "la vivienda o las tareas cotidianas pueden quitarte la fuerza que necesitas para otras cosas")},
    5: {"open": ("es más fácil encontrar inspiración y tiempo para la alegría", "tu relación con alguien a quien "
                 "quieres o con los niños puede ganar calidez"),
        "hard": ("es fácil posponer la alegría, lo creativo o una cita, aunque es justo lo que te da fuerza",
                 "el amor o el tiempo con los niños pueden pedir más paciencia")},
    6: {"open": ("es más fácil ordenar tus tareas y afianzar un hábito útil", "tu trabajo diario puede fluir con "
                 "más soltura"),
        "hard": ("las tareas pequeñas en el trabajo pueden acumularse, e importa proteger tu sueño y tu energía",
                 "la tensión puede sacarte fácilmente de tu rutina, y ayuda dejar en ella espacio para descansar")},
    7: {"open": ("es más fácil ponerte de acuerdo con otra persona o encontrar con quién trabajar",
                 "las relaciones cercanas pueden volverse más estables y serenas"),
        "hard": ("en una relación o una colaboración puede hacer falta volver a hablar de lo que esperan el uno del "
                 "otro", "la otra persona puede reaccionar con más dureza a lo que antes dejaba pasar")},
    8: {"open": ("es más fácil hablar del dinero compartido, las deudas o la confianza",
                 "puede resultar más fácil despedirte de un miedo viejo"),
        "hard": ("el dinero compartido o la confianza pueden volverse un tema sensible que conviene hablar de "
                 "antemano", "un miedo viejo o una historia sin cerrar pueden volver a hacerse notar")},
    9: {"open": ("es más fácil encontrar un curso, un libro o un viaje que amplíe tu mirada",
                 "alguien con otra experiencia puede ayudarte a ver una salida"),
        "hard": ("los planes de estudio o de viaje pueden necesitar ajustes",
                 "en las discusiones sobre ideas puede costar escuchar a la otra parte")},
    10: {"open": ("es más fácil mostrar los resultados de tu trabajo y conseguir el apoyo de quienes deciden",
                  "una meta de carrera puede acercarse"),
         "hard": ("en el trabajo puede llevar más tiempo obtener reconocimiento",
                  "antes de cambiar tu plan de carrera, conviene averiguar qué se espera de ti")},
    11: {"open": ("amigos o colegas pueden darte una pista o una mano a tiempo", "es más fácil encontrar gente con "
                  "planes parecidos"),
         "hard": ("las expectativas pueden separarse en una amistad o un equipo", "un plan compartido puede "
                  "necesitar un replanteamiento")},
    12: {"open": ("el descanso y el tiempo a solas te ayudarán a recuperarte más rápido", "es más fácil terminar lo "
                  "que hace tiempo te desgasta"),
         "hard": ("la tensión puede acumularse sin que lo notes, e importa descansar a tiempo",
                  "lo que callas puede llevarse más fuerza de lo que parece")},
}

# --- otros tránsitos al mismo punto al mismo tiempo -----------------------------------------------------------------
# {q} — «Del 5 al 30 de marzo de 2027, Júpiter» o «Hasta el 9 de febrero de 2027, Marte».
SPAN = {"both": "Del {a} al {b}, {planet}", "end": "Hasta el {b}, {planet}", "start": "Desde el {a}, {planet}",
        "open": "Al mismo tiempo, {planet}"}
MULTI = {          # (este tránsito, el otro tránsito)
    ("open", "open"): ["{q} {rel}, y ese es un apoyo más. {Text}.", "{q} {rel}: hay todavía más ayuda. "
                       "{Text}."],
    ("open", "hard"): ["{q} {rel}, así que las cosas pueden no ir de forma pareja. {Text}.",
                       "{q} {rel}, de modo que no todo saldrá a la primera. {Text}."],
    ("hard", "open"): ["{q} {rel}: las dificultades también tienen salida. {Text}.",
                       "{q} {rel}, y eso ayudará a suavizar la tensión. {Text}."],
    ("hard", "hard"): ["{q} {rel}, así que hace falta más atención. {Text}.",
                       "{q} {rel}, de modo que conviene dejarte algo de tiempo y energía de reserva. {Text}."],
}
MULTI_MORE = "{q} {rel}: {text}."
SUPPORT = {
    "Mars": ("un paso decidido pero bien pensado dará frutos", "tendrás fuerza para pasar a la acción"),
    "Jupiter": ("una oportunidad nueva puede mostrarte una elección más amplia", "el consejo de alguien con "
                "experiencia puede ayudar"),
    "Saturn": ("la paciencia y un plan te ayudarán a sostener el resultado", "los pasos constantes harán que el "
               "apoyo sea confiable"),
    "Uranus": ("una solución inusual puede resultar la más sencilla", "es más fácil probar un camino nuevo"),
    "Neptune": ("la intuición puede señalar el camino", "lo creativo o el silencio te ayudarán a recuperarte"),
    "Pluto": ("tendrás fuerza para un cambio profundo", "es más fácil soltar lo que estorba"),
}
CAUTION = {
    "Mars": ("antes de un movimiento brusco, haz una pausa", "pon tu impulso en la tarea, no en una discusión"),
    "Jupiter": ("calcula el tiempo y el dinero antes de aceptar más", "no midas el éxito solo por su tamaño"),
    "Saturn": ("cuida tu cansancio y déjate tiempo de reserva", "no asumas responsabilidades ajenas"),
    "Uranus": ("ten un plan de reserva por si las cosas cambian", "cambia una cosa, no todo a la vez"),
    "Neptune": ("comprueba los hechos y las promesas", "no decidas nada importante con cansancio"),
    "Pluto": ("no intentes controlarlo todo", "si sientes presión, haz una pausa"),
}

FRAGMENT_TABLES = ("ALSO", "HELP", "RULED", "SUPPORT", "CAUTION", "PAIR_REL", "SPAN", "NATAL_LEAD", "NATAL_NEXT",
                   "RULES_TRAD", "RULES_AND", "WHEN", "ACTOR_NOW", "ACTOR_PART")
