"""Los vínculos entre las frases de un tránsito, en español (28.12.2026): la misma cadena que texts_transits_ties y
texts_transits_ties_en.

Un párrafo de tránsito es una cadena de causas: HOUSE_PASS (qué casa recorre el planeta y qué cambia ahí) → LINK +
FACET (con qué punto de tu carta se vincula y qué lado de ese punto entra en juego) → «Por eso» + el texto de autor
(texts_transits_es) → dónde se nota (texts_transits_scenes_es) → qué significa en la práctica. El segundo párrafo da
las olas con fechas, una repetición o «En la práctica…». Los tiempos verbales van según la fecha elegida; todo es
posibilidad, no predicción. Se habla de «tú», sin género de quien lee.
"""

# --- el planeta del cielo recorre una casa de tu carta: «Plutón recorre tu casa 3, así que …» ---------------------
HOUSE_PASS = "{planet} recorre tu casa {h}, así que {text}"
HOUSE_PASS_TEXT = {
    "Mars": {
        1: "quieres actuar por tu cuenta, y la gente nota tu decisión antes de que digas nada.",
        2: "buscas con más ganas formas de ganar dinero, y quieres comprar más rápido de lo que alcanzas a pensarlo.",
        3: "respondes más rápido, discutes más y sales más a menudo a hacer trámites.",
        4: "quieres rehacer algo en casa, y con tu familia es más fácil tanto empezar una tarea en común como pelear.",
        5: "quieres juego, competencia y romance, y tus pasatiempos piden acción más que reflexión.",
        6: "trabajas más rápido en tus tareas diarias, y es fácil pasar por alto el momento en que tu cuerpo necesita "
           "descanso.",
        7: "las cosas se animan en una relación o en el trabajo con otras personas: alguien toma la iniciativa más a "
           "menudo, y las diferencias salen antes.",
        8: "quieres resolver por fin las cuestiones de deudas, gastos compartidos o confianza que vienes postergando.",
        9: "te atraen los viajes, un estudio nuevo o las discusiones sobre lo que crees.",
        10: "en el trabajo tomas las tareas con más decisión y muestras más abiertamente lo que quieres lograr.",
        11: "tomas la iniciativa más a menudo entre tus amistades o en un equipo y quieres pasar antes de los planes a "
            "la acción.",
        12: "tu fuerza se va a lo que los demás no ven: cerrar asuntos, recuperarte, trabajar en ti.",
    },
    "Jupiter": {
        1: "pruebas cosas nuevas con más valentía, y a los demás les resulta más fácil notar tus fortalezas.",
        2: "pueden aparecer nuevas formas de ganar dinero, y con ellas ganas de gastar con más soltura.",
        3: "a tu alrededor hay más conversaciones interesantes, contactos y ocasiones de aprender, y más motivos para "
           "salidas cortas.",
        4: "quieres más espacio y calidez en casa: hay quien planea arreglos o una mudanza, y hay quien reúne más a "
           "menudo a su familia.",
        5: "es más fácil encontrar tiempo para lo que te encanta: la creatividad, las citas, el juego con niñas y niños "
           "o una vieja pasión.",
        6: "tu trabajo y tu horario diario pueden volverse más cómodos, aunque también crece fácilmente el número de "
           "tareas.",
        7: "pueden llegar ofertas que amplían tu mundo a través de una pareja, clientes o nuevos contactos.",
        8: "es más fácil que de costumbre ponerse de acuerdo sobre el dinero compartido, el apoyo o la confianza.",
        9: "te atraen el estudio, los viajes u otras miradas, y las ocasiones para ellos aparecen más a menudo.",
        10: "tu trabajo se nota con más facilidad, y puede aparecer un papel nuevo, un proyecto o una oferta "
            "interesante.",
        11: "tu círculo de amistades y de gente afín puede ampliarse, y los planes en común encuentran apoyo antes.",
        12: "la necesidad de calma y descanso te hace bien: a solas es más fácil recuperarte y entender qué quieres "
            "después.",
    },
    "Saturn": {
        1: "te tomas más en serio: revisas tus hábitos, tus promesas y cómo quieres que te vean.",
        2: "el dinero pide cuentas y un plan: importa saber cuánto ganas, cuánto gastas y cuánto apartas.",
        3: "las palabras y el estudio piden precisión: menos temas, pero cada uno llevado hasta el final, y acuerdos "
           "sin nada sin decir.",
        4: "tu hogar y tu familia necesitan más responsabilidad de tu parte: pueden ser las tareas de la casa, la "
           "vivienda o ayudar a parientes.",
        5: "el amor, la creatividad y el tiempo con niñas y niños necesitan no solo inspiración, sino también "
           "paciencia y tiempo regular.",
        6: "tu trabajo, tu rutina y tu salud necesitan orden: lo que antes iba a las apuradas ahora pide un horario "
           "estable.",
        7: "en una relación o en el trabajo con otras personas importa quién se encarga de qué y para qué está cada "
           "parte de verdad.",
        8: "las cuestiones de deudas, gastos compartidos y confianza ya no se pueden postergar: hay que hablarlas y "
           "ponerlas en orden.",
        9: "tus estudios y tus creencias se ponen a prueba: se queda lo que de verdad te sirve en la vida.",
        10: "puedes tener más obligaciones en el trabajo, y el resultado depende de la constancia con que lo "
            "construyas.",
        11: "eliges con más cuidado con quién tener amistad, en qué participar y qué planes llevar de verdad hasta el "
            "final.",
        12: "es tiempo de cerrar asuntos viejos y descansar más a menudo, aunque desde afuera parezca que no pasa "
            "nada.",
    },
    "Uranus": {
        1: "quieres cambiar tu imagen, tus hábitos o tu forma de vivir, y te importa menos lo que se espera de ti.",
        2: "tus ingresos, tus gastos o tu forma misma de ganar dinero pueden cambiar de manera inesperada.",
        3: "puedes empezar de golpe un tema nuevo o cambiar tu forma de aprender o la gente con la que hablas cada "
           "día. Las salidas también se vuelven menos previsibles: surgen de improviso o cambian a último momento.",
        4: "la forma de vivir de siempre en casa puede cambiar: quién vive ahí, dónde vives o cuánto espacio propio "
           "necesitas.",
        5: "aparece algo poco común en el amor, la creatividad o el tiempo libre, y las viejas reglas ya no parecen "
           "obligatorias.",
        6: "tu horario, tus tareas o tu forma de trabajar pueden cambiar, y tendrás que ajustar tu rutina de siempre.",
        7: "en una relación o en el trabajo con otras personas puede hacer falta más libertad para ambas partes, y "
           "aparece gente nueva de improviso.",
        8: "lo que compartes con otras personas puede cambiar de manera inesperada: un presupuesto común, las deudas o "
           "el nivel de confianza.",
        9: "tus ideas, tus estudios o tus planes de viaje pueden cambiar de dirección de golpe.",
        10: "tu camino profesional puede girar hacia una dirección nueva: cambian tu puesto, tus tareas o tu idea "
            "misma del éxito.",
        11: "tu círculo de amistades y comunidades se renueva: algunas personas se alejan, y aparece gente con ideas "
            "poco comunes.",
        12: "los cambios empiezan por dentro: los viejos miedos o la costumbre de guardártelo todo dejan de funcionar "
            "poco a poco.",
    },
    "Neptune": {
        1: "percibes a la gente con más finura, aunque a veces cuesta más decir qué quieres tú.",
        2: "en los asuntos de dinero es más fácil guiarte por impresiones, por lo que conviene revisar dos veces "
           "condiciones y cifras.",
        3: "hay más imaginación en las conversaciones y el estudio, y también más malentendidos: lo dicho se entiende "
           "fácilmente a tu manera. Las salidas pueden inspirarte más, aunque es fácil confundir algo en los planes.",
        4: "quieres calma y comodidad en casa, mientras a las cuestiones de familia puede faltarles claridad.",
        5: "hay más inspiración en la creatividad y el amor, y es fácil enamorarte no solo de una persona, sino de tu "
           "propio sueño sobre ella.",
        6: "tu horario de siempre se desordena con más facilidad, y cómo te sientes depende más del sueño, el descanso "
           "y el ánimo.",
        7: "hay más compasión en una relación o en el trabajo con otras personas, aunque los límites y las promesas "
           "pueden volverse vagos.",
        8: "la cercanía se vuelve más delicada, y el dinero compartido y las deudas piden acuerdos especialmente "
           "claros.",
        9: "pueden cautivarte temas espirituales, lugares lejanos o una enseñanza nueva, y por eso importa conservar tu "
           "propio criterio.",
        10: "quieres más sentido en el trabajo, y tu meta profesional puede volverse menos clara por un tiempo.",
        11: "entre tus amistades y en las comunidades buscas sobre todo sueños compartidos, aunque la gente no siempre "
            "es lo que parece.",
        12: "necesitas más calma: los sueños, la música o la soledad te ayudan a oír lo que se pierde durante el día.",
    },
    "Pluto": {
        1: "cambia poco a poco quién sientes que eres: la vieja imagen queda estrecha, y quieres actuar desde una "
           "fuerza interior mayor.",
        2: "tu relación con el dinero cambia a fondo: en qué lo gastas, cómo lo ganas y si atas a él tu propio valor.",
        3: "tu forma de comunicarte y de aprender cambia a fondo en estos años. La charla superficial ya no te basta; "
           "quieres llegar al centro de las cosas, y en el estudio entender de verdad en vez de solo memorizar. Las "
           "salidas también pueden cambiar: más frecuentes, con otro propósito o, al contrario, más escasas si antes "
           "viajabas mucho.",
        4: "tu relación con el hogar y la familia cambia a fondo: puede salir a la luz una vieja historia de familia o "
           "la necesidad de organizar tu vida de otra manera.",
        5: "tu forma de amar, de crear y de disfrutar la vida cambia a fondo: las pasiones superficiales ya no te "
           "retienen, y las reales importan más.",
        6: "tus hábitos de trabajo y tu relación con el cuerpo se reconstruyen poco a poco: lo que te agotó durante "
           "años se vuelve más difícil de soportar.",
        7: "en una relación o en el trabajo con otras personas surgen cuestiones de confianza e influencia: quién "
           "decide, quién cede y si eso les sirve a ambas partes.",
        8: "salen a la superficie viejos miedos y cuestiones de confianza o de dinero compartido que durante años no "
           "se hablaron.",
        9: "lo que crees cambia a fondo: las viejas convicciones se ponen a prueba, y el estudio o los viajes pueden "
           "cambiar tu forma de ver la vida.",
        10: "tu relación con tu profesión cambia a fondo: pasan a importar la influencia, el sentido de tu trabajo y "
            "la huella que deja.",
        11: "tu círculo cambia a fondo: se queda la gente con la que compartes algo real, y cambian tus planes de "
            "futuro.",
        12: "los cambios ocurren por dentro, sin que los demás los noten: vuelven sentimientos que es hora de "
            "soltar.",
    },
}

# --- el vínculo con un punto de la carta: «Al mismo tiempo, Plutón está en tensión con tu Ascendente natal, …» -----
LINK_START = {"house": ["Al mismo tiempo, {planet} está"],
              "again": ["{planet}, que recorre tu casa {h}, también está"],     # segundo par del mismo planeta
              "alone": ["En este periodo, {planet} está", "En este tiempo, {planet} está"]}
LINK = {"soft": "{start} en armonía con {natal}",
        "conj": "{start} justo al lado de {natal}",
        "hard": "{start} en tensión con {natal}"}
# Una ola que se repite: el lado del punto ya se nombró en el punto anterior, así que solo «otra vez».
LINK_AGAIN = {"soft": "{start} otra vez en armonía con {natal}.", "conj": "{start} otra vez justo al lado de {natal}.",
              "hard": "{start} otra vez en tensión con {natal}."}
NATAL = {"Sun": "tu Sol natal", "Moon": "tu Luna natal", "Mercury": "tu Mercurio natal",
         "Venus": "tu Venus natal", "Mars": "tu Marte natal", "Jupiter": "tu Júpiter natal",
         "Saturn": "tu Saturno natal", "Uranus": "tu Urano natal", "Neptune": "tu Neptuno natal",
         "Pluto": "tu Plutón natal", "Ascendant": "tu Ascendente natal", "Medium_Coeli": "tu MC natal"}
WHICH = {"Ascendant": "el punto que", "Medium_Coeli": "el punto que"}        # el resto: «que»
OWNER = {"Sun": "Tu Sol", "Moon": "Tu Luna", "Mercury": "Tu Mercurio", "Venus": "Tu Venus", "Mars": "Tu Marte",
         "Jupiter": "Tu Júpiter", "Saturn": "Tu Saturno", "Uranus": "Tu Urano", "Neptune": "Tu Neptuno",
         "Pluto": "Tu Plutón", "Ascendant": "Tu Ascendente", "Medium_Coeli": "Tu MC"}
OWNER_SAME = "Tu {planet} natal"      # Marte → Marte: para no confundir los dos
# Qué lado del punto entra en juego con este planeta en particular: FACET[punto][planeta del cielo].
FACET = {
    "Sun": {"Mars": "muestra cómo impones tu voluntad y te das a conocer",
            "Jupiter": "muestra dónde buscas éxito y reconocimiento",
            "Saturn": "representa tu voluntad y tu capacidad de trabajar hacia una meta",
            "Uranus": "muestra qué camino quieres tomar",
            "Neptune": "muestra qué te da sentido y vitalidad",
            "Pluto": "representa tu centro interior y tu derecho a elegir tu propio camino"},
    "Moon": {"Mars": "muestra qué tan rápido reaccionas y qué te afecta",
             "Jupiter": "muestra qué te da calidez y sensación de abundancia",
             "Saturn": "muestra qué te ayuda a sentirte a salvo",
             "Uranus": "muestra qué te calma cuando todo a tu alrededor se mueve",
             "Neptune": "muestra con qué finura captas el ambiente que te rodea",
             "Pluto": "guarda el recuerdo de lo que más hondo te tocó"},
    "Mercury": {"Mars": "muestra qué tan rápido piensas y respondes",
                "Jupiter": "muestra qué te da curiosidad descubrir",
                "Saturn": "muestra cómo piensas las decisiones y llegas a acuerdos",
                "Uranus": "muestra cómo piensas cuando hace falta una solución poco común",
                "Neptune": "muestra cómo recibes lo que oyes y lees",
                "Pluto": "muestra con qué profundidad entras en lo que te interesa"},
    "Venus": {"Mars": "muestra qué te atrae de otras personas",
              "Jupiter": "muestra qué te resulta agradable y bello",
              "Saturn": "muestra cómo amas y qué valoras en tu gente cercana",
              "Uranus": "muestra a quién y qué eliges con el corazón",
              "Neptune": "muestra cómo imaginas el amor y qué te parece bello",
              "Pluto": "muestra cómo te apegas a las personas y qué te es precioso"},
    "Mars": {"Mars": "muestra cómo actúas y consigues lo que quieres",
             "Jupiter": "muestra qué tareas tomas con entusiasmo",
             "Saturn": "muestra cómo dosificas tus fuerzas para una tarea larga",
             "Uranus": "muestra cómo actúas cuando hay que cambiar de rumbo rápido",
             "Neptune": "muestra qué te da ganas de actuar",
             "Pluto": "muestra cómo luchas por lo que de verdad te importa"},
    "Jupiter": {"Mars": "muestra dónde quieres crecer",
                "Jupiter": "muestra dónde crees con facilidad en el éxito",
                "Saturn": "muestra en qué esperanzas te apoyas cuando planeas el futuro",
                "Uranus": "muestra cómo haces planes grandes y con qué soltura arriesgas",
                "Neptune": "muestra en qué crees y en quién te animas a confiar",
                "Pluto": "muestra qué te da esperanza y te lleva hacia adelante"},
    "Saturn": {"Mars": "muestra dónde te contienes y actúas con cautela",
               "Jupiter": "muestra dónde pones más seriedad y cuidado",
               "Saturn": "muestra en qué reglas se apoya tu vida",
               "Uranus": "muestra qué orden acostumbras mantener",
               "Neptune": "muestra en qué te apoyas cuando las cosas se ponen difíciles",
               "Pluto": "muestra lo que construyes durante años y temes perder"},
    "Uranus": {"Mars": "muestra dónde te cuesta más soportar los límites",
               "Jupiter": "muestra en qué te diferencias de los demás",
               "Saturn": "muestra dónde las reglas ajenas te quedan estrechas",
               "Uranus": "muestra dónde más valoras la libertad",
               "Neptune": "muestra qué vida te gustaría crear a tu manera",
               "Pluto": "muestra contra qué tienes ganas de rebelarte"},
    "Neptune": {"Mars": "muestra qué te inspira y qué te quita claridad",
                "Jupiter": "muestra con qué sueñas con más valentía",
                "Saturn": "muestra qué sueños te gustaría hacer realidad",
                "Uranus": "muestra qué te da asombro y sentido",
                "Neptune": "muestra qué alimenta tu imaginación",
                "Pluto": "muestra qué fe te sostiene en los tiempos difíciles"},
    "Pluto": {"Mars": "muestra dónde más quieres tenerlo todo bajo control",
              "Jupiter": "muestra dónde te importa tener peso y voz",
              "Saturn": "muestra cómo te despides de lo que ya cumplió su tiempo",
              "Uranus": "muestra lo que en ti hace tiempo pide un cambio",
              "Neptune": "guarda miedos y deseos de los que rara vez hablas en voz alta",
              "Pluto": "muestra dónde encuentras fuerza después de una crisis"},
    "Ascendant": {"Mars": "muestra cómo entras en una conversación o en una tarea nueva",
                  "Jupiter": "muestra la primera impresión que causas",
                  "Saturn": "muestra cómo acostumbra verte la gente",
                  "Uranus": "muestra tu estilo de siempre y cómo empiezas cosas nuevas",
                  "Neptune": "muestra con qué facilidad los demás leen tus intenciones",
                  "Pluto": "muestra cómo tratas con la gente y proteges tu espacio"},
    "Medium_Coeli": {"Mars": "muestra a qué alturas profesionales apuntas",
                     "Jupiter": "muestra por qué pueden valorarte en el trabajo",
                     "Saturn": "muestra qué meta sostienes durante años",
                     "Uranus": "muestra qué camino profesional imaginas para ti",
                     "Neptune": "muestra en qué trabajo ves tu vocación",
                     "Pluto": "muestra qué huella quieres que deje tu trabajo"},
}

# --- «Por eso» + el texto de autor después de los dos puntos ------------------------------------------------------
RESULT = "Por eso {text}"
WHOLE_LEAD = "Al mismo tiempo, "      # un texto entero tras la frase de la casa: «Al mismo tiempo, Saturno vuelve…»

# --- dónde se nota (las escenas están en texts_transits_scenes_es) -------------------------------------------------
WHERE = ["En tu carta natal, {point} está en la casa {h}, así que {lead} {scene}.",
         "En tu carta, {point} está en la casa {h}, así que {lead} {scene}.",
         "{Point} está en la casa {h} de tu carta natal, así que {lead} {scene}."]
WHERE_SAME = "En tu carta natal, {point} también está en la casa {h}, así que {lead} {scene}."
WHERE_LEAD = {
    "soft": ["este apoyo ayuda sobre todo", "es más fácil aprovecharlo", "este apoyo se nota más"],
    "conj": ["se nota sobre todo", "se siente con más fuerza", "se nota antes que nada"],
    "hard": ["esta tensión se siente sobre todo", "esta tensión se nota más", "conviene tener más cuidado"],
}

# --- olas: la frase sobre la causa -----------------------------------------------------------------------------------
ASPECT_EXACT = {"conjunction": "una conjunción exacta", "sextile": "un sextil exacto", "square": "una cuadratura exacta",
                "trine": "un trígono exacto", "opposition": "una oposición exacta"}
TIMES = {2: "dos veces", 3: "tres veces"}
TIMES_OPEN = "más de una vez"      # el inicio o el final del periodo quedan fuera del cálculo
WAVES = {"hard": "la tensión llega en olas", "soft": "el apoyo llega en olas",
         "conj": "el tema vuelve en olas"}
REASON_EXACT = "Por su movimiento retrógrado, {planet} forma {aspect} {times}, así que {waves}."
REASON_NEAR = "Por su movimiento retrógrado, {planet} se acerca al aspecto exacto más de una vez, así que {waves}."

# Lo que puedes notar alrededor de la primera fecha: THEME[planeta][naturaleza].
THEME = {
    "Mars": {"hard": "irritación o prisa", "soft": "un impulso de decisión", "conj": "un impulso de energía"},
    "Jupiter": {"hard": "ganas de asumir demasiado", "soft": "una ocasión afortunada", "conj": "una oportunidad nueva"},
    "Saturn": {"hard": "límites o retrasos",
               "soft": "la ocasión de una conversación importante o de un acuerdo confiable",
               "conj": "una responsabilidad nueva"},
    "Uranus": {"hard": "ganas de cambios bruscos", "soft": "una idea fresca",
               "conj": "ganas repentinas de vivir de otra manera"},
    "Neptune": {"hard": "dudas o confusión", "soft": "una ola de inspiración", "conj": "una sensibilidad poco común"},
    "Pluto": {"hard": "presión o una lucha por la influencia", "soft": "la fuerza para cambiar algo importante",
              "conj": "las primeras señales de un cambio profundo"},
}
# Olas en orden (primera, otra vez en el medio, última) y en el tiempo (pasado / futuro desde la fecha elegida).
STAGE = {
    "hard": {
        "first": {"past": ["Alrededor del {d} quizá notaste {theme}.",
                           "Alrededor del {d} quizá surgió una situación que trajo {theme}."],
                  "future": ["Alrededor del {d} quizá notes {theme}.",
                             "Alrededor del {d} puede surgir una situación que traiga {theme}."]},
        "again": {"past": ["Alrededor del {d} quizá se repitió una situación conocida y mostró qué es exactamente lo "
                           "que te afecta.",
                           "Alrededor del {d} quizá volviste a toparte con lo mismo y lo viste de otra manera."],
                  "future": ["Alrededor del {d} puede repetirse una situación conocida, y entonces será más fácil ver "
                             "qué es exactamente lo que te afecta.",
                             "Alrededor del {d} puedes volver a toparte con lo mismo, y es una ocasión para ver la "
                             "situación de otra manera."]},
        "last": {"past": ["Alrededor del {d} hubo ocasión de decidir qué hacer de otra manera. Si entonces no salió, "
                          "todavía puedes volver a ello con calma, sin apuro.",
                          "Alrededor del {d} quizá quedó claro qué toleras y qué no. Puedes seguir apoyándote en esa "
                          "decisión."],
                 "future": ["Alrededor del {d} habrá ocasión de decidir qué hacer de otra manera: qué aceptar y dónde "
                            "decir «no».",
                            "Alrededor del {d} puede quedar claro qué toleras y qué no.",
                            "Alrededor del {d} ya sabrás qué esperar, así que será más fácil reaccionar con más "
                            "calma."]},
    },
    "soft": {
        "first": {"past": ["Alrededor del {d} quizá notaste {theme}.", "Alrededor del {d} la vida quizá trajo {theme}."],
                  "future": ["Alrededor del {d} quizá notes {theme}.", "Alrededor del {d} la vida puede traer {theme}."]},
        "again": {"past": ["Alrededor del {d} pudiste volver a ello y ver qué te sirve de verdad.",
                           "Alrededor del {d} quizá apareció otra ocasión, también para lo que no salió la primera "
                           "vez."],
                  "future": ["Alrededor del {d} podrás volver a ello y ver qué te sirve de verdad.",
                             "Alrededor del {d} puede aparecer otra ocasión, también para lo que no salió la primera "
                             "vez."]},
        "last": {"past": ["Alrededor del {d} hubo ocasión de afianzar lo que te sirve o cambiar condiciones incómodas. "
                          "Vale la pena conservar lo que funcionó.",
                          "Alrededor del {d} pudiste llevar lo empezado hasta un resultado. Si algo quedó sin terminar, "
                          "vuelve a ello mientras la experiencia está fresca."],
                 "future": ["Alrededor del {d} podrás volver a ello: confirmar lo que te sirve o cambiar condiciones "
                            "incómodas.",
                            "Alrededor del {d} será un buen momento para llevar lo empezado hasta un resultado o "
                            "corregir lo que al principio no funcionó.",
                            "Alrededor del {d} se verá qué parte de lo empezado echó raíces, y será más fácil volverlo "
                            "parte de tu vida."]},
    },
    "conj": {
        "first": {"past": ["Alrededor del {d} quizá notaste {theme}."],
                  "future": ["Alrededor del {d} quizá notes {theme}.", "Alrededor del {d} la vida puede traer {theme}."]},
        "again": {"past": ["Alrededor del {d} quizá volvió y mostró qué está cambiando de verdad y qué era solo una "
                           "primera impresión."],
                  "future": ["Alrededor del {d} puede volver y mostrar qué está cambiando de verdad y qué era solo una "
                             "primera impresión."]},
        "last": {"past": ["Alrededor del {d} quizá quedó claro qué parte de lo nuevo es de verdad tuya. Eso es lo que "
                          "conviene seguir desarrollando.",
                          "Alrededor del {d} hubo ocasión de decidir tu siguiente paso. Si todavía no lo diste, empieza "
                          "por uno pequeño."],
                 "future": ["Alrededor del {d} se verá qué parte de lo nuevo es de verdad tuya y cómo vivir con ella.",
                            "Alrededor del {d} habrá ocasión de decidir tu siguiente paso."]},
    },
}

# La última ola, cuando el planeta solo se acerca: primero el hecho, después qué significa para ti.
# El artículo del aspecto: «la cuadratura no fue exacta», «el trígono no fue exacto» (NEAR_FACT_MASC).
NEAR_FACT = {"past": "Alrededor del {d}, {planet} volvió a acercarse, aunque la {aspect} no fue exacta.",
             "future": "Alrededor del {d}, {planet} volverá a acercarse, aunque la {aspect} no será exacta."}
NEAR_FACT_MASC = {"past": "Alrededor del {d}, {planet} volvió a acercarse, aunque el {aspect} no fue exacto.",
                  "future": "Alrededor del {d}, {planet} volverá a acercarse, aunque el {aspect} no será exacto."}
MASC_ASPECTS = ("sextile", "trine")
ASPECT_NO = {"conjunction": "conjunción", "sextile": "sextil", "square": "cuadratura", "trine": "trígono",
             "opposition": "oposición"}
NEAR_MEANS = {
    "hard": {
        "past": ["En la práctica, quizá te recordó una situación conocida, normalmente con más suavidad. Si "
                 "reaccionaste con más calma que antes, la nueva forma ya funciona.",
                 "En la práctica, fue más bien una prueba: si podías actuar de otra manera que antes. Si no, no se "
                 "perdió nada, porque ahora ves qué falta cambiar."],
        "future": ["En la práctica, puede recordarte una situación conocida, normalmente con más suavidad. Por "
                   "ejemplo, {example}",
                   "En la práctica, es más una prueba que un desafío nuevo: puede surgir una situación parecida, y "
                   "verás si te ayuda lo que ya cambiaste."]},
    "soft": {
        "past": ["En la práctica, quizá volvió una ocasión conocida, aunque con menos brillo. Si no la tomaste, "
                 "todavía puedes seguir lo empezado con tu propio esfuerzo."],
        "future": ["En la práctica, puede volver una ocasión conocida, aunque con menos brillo. Si vienes postergando "
                   "algo, es un buen momento para dar un paso más en vez de esperar el momento perfecto.",
                   "En la práctica, el apoyo será más tranquilo, así que se nota más si das un paso por tu cuenta: "
                   "escribirle a alguien, preguntar o volver a algo sin terminar."]},
    "conj": {
        "past": ["En la práctica, el tema quizá volvió por un momento. Si todavía te preocupa, ahí hay algo que cambiar "
                 "o terminar."],
        "future": ["En la práctica, el tema puede volver por un momento. Es una buena ocasión para terminar lo empezado "
                   "o decidir seguir sin ello.",
                   "En la práctica, podrás ver cuánto cambiaste desde la primera vez y decidir qué falta hacer."]},
}
# Un ejemplo para la última ola tensa, propio de cada planeta.
NEAR_EXAMPLE = {
    "Mars": ("quizá otra vez quieras responder con dureza o hacerlo todo a las apuradas. Si ya puedes hacer una pausa, "
             "esta vez también te ayudará, y si no, es una ocasión para intentarlo."),
    "Jupiter": ("quizá otra vez quieras aceptar más de lo que puedes manejar. Si ya aprendiste a calcular tu tiempo, "
                "elegir será fácil, y si no, empieza por un «no»."),
    "Saturn": ("alguna tarea puede volver a retrasarse, o tus obligaciones pueden acumularse. Si ya repartiste la "
               "carga, pasará con más calma, y si no, verás qué delegar o postergar."),
    "Uranus": ("quizá otra vez quieras cambiarlo todo de golpe, o un plan puede caerse. Si ya te diste más libertad, "
               "te molestará menos, y si no, empieza por un cambio pequeño."),
    "Neptune": ("pueden volver las dudas, o puede faltar claridad. Si ya tienes la costumbre de comprobar los hechos, "
                "apóyate en ellos, y si no, no te apures a decidir y pide más detalles."),
    "Pluto": ("alguien puede poner a prueba un límite que pusiste. Si ya aprendiste a decir «no» con calma, solo "
              "mantén tu decisión. Si todavía cuesta, tendrás la ocasión de acordar de otra manera."),
}

# Un solo punto de máximo acercamiento, y ya pasó: la influencia se apaga.
FADING = {
    "hard": ["{planet} se acercó más el {d}, así que ahora la tensión se suaviza poco a poco. En la práctica, ahora es "
             "más fácil volver a mirar con sobriedad lo que entonces parecía urgente y decidir qué hace falta cambiar "
             "de verdad.",
             "{planet} se acercó más el {d}, así que ahora la tensión se suaviza poco a poco. En la práctica, ahora es "
             "más fácil volver con calma a una conversación o una decisión para la que entonces no tenías fuerzas."],
    "soft": ["{planet} se acercó más el {d}, así que ahora este apoyo se apaga poco a poco. En la práctica, conviene "
             "terminar pronto lo que empezaste entonces, mientras todavía sale con facilidad.",
             "{planet} se acercó más el {d}, así que ahora este apoyo se apaga poco a poco. En la práctica, los cambios "
             "buenos no desaparecerán, pero de ahora en adelante tendrás que sostenerlos con tus propias acciones."],
    "conj": ["{planet} se acercó más el {d}, así que ahora la influencia se apaga poco a poco. En la práctica, ahora "
             "puedes valorar con calma qué cambió y elegir qué conservar en tu vida.",
             "{planet} se acercó más el {d}, así que ahora la influencia se apaga poco a poco. En la práctica, las "
             "primeras impresiones se asentaron, y se ve mejor qué parte de lo nuevo necesitas de verdad."],
}

# La repetición del mismo par: la fecha de la ola anterior; tiempo verbal según la fecha elegida.
REPEAT = {"past": "La ola anterior de este tipo fue alrededor del {d}. ",
          "future": "La ola anterior de este tipo llega alrededor del {d}. "}
REPEAT_MEANS = {
    "hard": {
        "past": ["Si entonces algo quedó sin resolver, esta vez ya sabes qué esperar y puedes actuar con más calma.",
                 "Recuerda qué te ayudó entonces y qué solo sumó tensión: esa experiencia también te servirá ahora.",
                 "Si vuelve la misma discusión, intenta responder de otra manera que la vez anterior."],
        "future": ["Fíjate entonces en qué te afecta más: esta vez será más fácil prepararte.",
                   "Anota entonces qué te ayudó y qué solo sumó tensión: esta vez la nota te servirá.",
                   "Si entonces algo queda sin resolver, esta vez podrás volver a ello con más calma."]},
    "soft": {
        "past": ["Si entonces algo funcionó, esta vez puedes dar el siguiente paso, y si no, vuelve a intentarlo.",
                 "Recuerda qué salió fácil entonces: lo más probable es que ahí convenga usar otra vez el apoyo.",
                 "Si entonces dudaste y dejaste pasar la ocasión, ahora puedes volver a ella."],
        "future": ["Si entonces empiezas algo, esta vez podrás continuarlo, y si no lo logras, tendrás otra ocasión.",
                   "Fíjate entonces en qué sale fácil: esta vez podrás hacer lo mismo con más valentía.",
                   "Entonces puedes probar un poco, y esta vez desarrollar lo que te gustó."]},
    "conj": {
        "past": ["Si entonces empezaste algo nuevo, esta vez puedes dar el siguiente paso. Por ejemplo, desarrollar lo "
                 "que funcionó o cambiar lo que no.",
                 "Compara qué cambió desde entonces: así es más fácil ver dónde poner ahora tus fuerzas."],
        "future": ["Si entonces empiezas algo nuevo, esta vez podrás dar el siguiente paso. Por ejemplo, desarrollar lo "
                   "que funcionó o cambiar lo que no.",
                   "Entonces es un buen momento para empezar, y esta vez, para mirar qué salió y decidir qué hacer "
                   "después."]},
}

# Cuando no hay olas ni repetición: qué significa en el día a día. No es un consejo (los consejos van aparte).
PRACTICE_MAX = 2       # no más a menudo en una lectura de tránsitos; después el punto termina con el texto de autor
PRACTICE = {
    "Mars": {
        "soft": ["En la práctica, lo que suele pedir impulso ahora es más fácil simplemente ir y hacerlo.",
                 "En la práctica, puede ser un día común en el que por fin te animas a dar el primer paso.",
                 "En la práctica, quizá notes que dudas menos antes de empezar algo."],
        "conj": ["En la práctica, la energía se junta rápido y necesita una tarea clara, o se irá en ajetreo.",
                 "En la práctica, quizá te cueste estar sin hacer nada hasta ponerte manos a la obra.",
                 "En la práctica, pasas de la idea a la acción más rápido que de costumbre."],
        "hard": ["En la práctica, pueden irritarte pequeñeces que otro día ni notarías.",
                 "En la práctica, puede parecer que todo el mundo va demasiado lento o te estorba a propósito, aunque "
                 "muchas veces es solo tu cansancio.",
                 "En la práctica, una discusión puede encenderse por una tontería, aunque la causa real está en otro "
                 "lado."],
    },
    "Jupiter": {
        "soft": ["En la práctica, pueden ser cosas simples: un consejo a tiempo, un buen contacto o un «sí» fácil a tu "
                 "pedido.",
                 "En la práctica, la suerte llega más a menudo cuando preguntas algo o te acercas a alguien por tu "
                 "cuenta.",
                 "En la práctica, quizá notes que la gente acepta ayudarte con más ganas."],
        "conj": ["En la práctica, hay más opciones que de costumbre, y lo principal es elegir las que de verdad son "
                 "tuyas.",
                 "En la práctica, puede ser una invitación o una idea tras la que tus planes de siempre parecen "
                 "demasiado pequeños.",
                 "En la práctica, quizá quieras más de lo que hasta ahora parecía posible."],
        "hard": ["En la práctica, es fácil decir «sí» a todo a la vez y después descubrir que te faltan tiempo y "
                 "fuerzas.",
                 "En la práctica, una idea muy buena puede resultar más cara o más larga de lo que parecía al principio.",
                 "En la práctica, puede costar frenar a tiempo: con las compras, las promesas o la cantidad de tareas."],
    },
    "Saturn": {
        "soft": ["En la práctica, conviene dar pasos pequeños pero regulares: son los que darán un resultado en el que "
                 "después puedas apoyarte.",
                 "En la práctica, es más fácil sostener un plan, y lo que hagas ahora no habrá que rehacerlo.",
                 "En la práctica, quizá notes que una tarea complicada se volvió simplemente una serie de pasos "
                 "claros."],
        "conj": ["En la práctica, tus obligaciones pueden crecer, pero se ve cuáles de ellas valen de verdad tus "
                 "fuerzas.",
                 "En la práctica, el resultado llega despacio, pero lo que hagas con cuidado durará mucho tiempo.",
                 "En la práctica, quizá tengas que renunciar a lo innecesario para llevar lo principal hasta el "
                 "final."],
        "hard": ["En la práctica, una tarea conocida puede llevar más tiempo del que planeaste. Eso no significa que "
                 "estés haciendo algo mal.",
                 "En la práctica, puede parecer que nadie te apoya, aunque muchas veces la gente simplemente no sabe que "
                 "necesitas ayuda.",
                 "En la práctica, los puntos débiles de tus planes se vuelven visibles, y conviene corregirlos ahora y "
                 "no después."],
    },
    "Uranus": {
        "soft": ["En la práctica, puede aparecer una solución nueva donde llevas años haciendo todo igual.",
                 "En la práctica, un cambio que temías puede resultar más simple de lo que parecía.",
                 "En la práctica, quizá te cruces con una persona o una idea que sugiera otra forma de vivir tu vida de "
                 "siempre."],
        "conj": ["En la práctica, lo que te sirvió durante años puede de pronto quedarte estrecho.",
                 "En la práctica, los planes pueden cambiar más rápido de lo que alcanzas a acostumbrarte.",
                 "En la práctica, quizá te atraiga algo que nunca esperabas de ti."],
        "hard": ["En la práctica, quizá quieras dejarlo todo de una vez, aunque en realidad hace falta cambiar una sola "
                 "cosa.",
                 "En la práctica, los planes pueden caerse a último momento, así que una opción de reserva cuidará tu "
                 "tranquilidad.",
                 "En la práctica, pueden irritarte reglas que antes parecían normales."],
    },
    "Neptune": {
        "soft": ["En la práctica, una buena idea puede llegar durante un paseo, con música o en sueños, y no en el "
                 "escritorio.",
                 "En la práctica, quizá entiendas mejor a la gente, aun cuando no lo dice todo.",
                 "En la práctica, puede ser más fácil descansar el alma y ver belleza en un día común."],
        "conj": ["En la práctica, la línea entre lo que quieres y lo que es real se vuelve más delgada, así que ayuda "
                 "comparar los sentimientos con los hechos.",
                 "En la práctica, quizá absorbas más el ánimo de los demás, así que necesitas más calma.",
                 "En la práctica, quizá te inspiren más cosas sin una utilidad visible: la música, el arte, la "
                 "oración."],
        "hard": ["En la práctica, puede faltar claridad aunque lo intentes: a veces la respuesta todavía no maduró.",
                 "En la práctica, quizá oigas una promesa donde la otra persona solo quiso decir «tal vez».",
                 "En la práctica, quizá te canses más rápido que de costumbre, y eso es una señal para descansar más a "
                 "menudo."],
    },
    "Pluto": {
        "soft": ["En la práctica, algo que durante años temiste emprender puede resultar bastante manejable.",
                 "En la práctica, quizá hables con más calma y brevedad, y la gente te escuche más.",
                 "En la práctica, puede volverse más fácil despedirte de lo que hace tiempo te quita fuerzas."],
        "conj": ["En la práctica, quizá ya no se pueda volver a la vieja forma de vivir, y la nueva toma forma poco a "
                 "poco.",
                 "En la práctica, quizá veas a qué te aferras solo por miedo.",
                 "En la práctica, los cambios pueden ir despacio, pero tocan lo que lleva mucho tiempo sin cambiar."],
        "hard": ["En la práctica, puede parecer que o ganas o te rindes, aunque muchas veces hay una tercera vía.",
                 "En la práctica, cuanto más intentas controlarlo todo, más rápido te cansas.",
                 "En la práctica, quizá tengas que soltar lo que ya no funciona, aunque sea una costumbre de años."],
    },
}

FRAGMENT_TABLES = ("HOUSE_PASS_TEXT", "LINK_START", "LINK", "LINK_AGAIN", "NATAL", "WHICH", "OWNER", "FACET",
                   "WHERE_LEAD", "ASPECT_EXACT", "ASPECT_NO", "TIMES", "TIMES_OPEN", "WAVES", "THEME", "NEAR_EXAMPLE",
                   "WHOLE_LEAD")
