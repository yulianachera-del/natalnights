"""Revolución solar en el estilo práctico, en español (28.12.2026): los textos de texts_solar_art.py que muestra la
lectura, con las mismas claves y la misma forma.

El párrafo de un aspecto es una sola cadena de causas: dónde está el punto de la revolución solar y qué trae ahí
(texts_solar_more_es.SOURCE_TEXT) → con cuál de tus puntos se vincula y qué lado de él → «Por eso, cuando {CAUSE},
{EFFECT}» → en qué situaciones de la vida se nota. CAUSE y EFFECT se combinan en cualquier par, así que los fragmentos
empiezan con minúscula y no llevan punto: CAUSE es una oración tras «cuando», EFFECT es la oración principal.
"""

# Puntos sin casa propia: el Ascendente y el MC de la revolución solar marcan el estilo del año.
SOURCE_ANGLE = {
    "Ascendant": "El Ascendente de la revolución solar {loc} marca el estilo del año: actúas {style}.",
    "Medium_Coeli": "El MC de la revolución solar {loc} muestra tu camino hacia las metas de este año. Avanzas "
                    "hacia ellas {style}.",
}
RESULT = "Por eso, cuando {cause}, {effect}."
CAUSE = {
    "Moon": {"conj": "escuchas tus sentimientos",
             "soft": "cuidas tu paz interior",
             "hard": "tu ánimo oscila y tus propias necesidades quedan para después"},
    "Mercury": {"conj": "lees, piensas y hablas mucho",
                "soft": "aprendes, preguntas y llegas a acuerdos",
                "hard": "tus pensamientos se dispersan o la gente te entiende mal"},
    "Venus": {"conj": "hay más calidez y belleza en tu vida",
              "soft": "te permites la alegría y la cercanía",
              "hard": "tus deseos y tus relaciones tiran en direcciones distintas"},
    "Mars": {"conj": "actúas con decisión",
             "soft": "te pones manos a la obra sin dudas innecesarias",
             "hard": "te apresuras o te enredas en discusiones"},
    "Jupiter": {"conj": "te abres a nuevas oportunidades",
                "soft": "aprovechas las ocasiones con valentía",
                "hard": "asumes demasiado"},
    "Saturn": {"conj": "asumes más responsabilidad",
               "soft": "actúas con constancia y según un plan",
               "hard": "chocas con límites o con retrasos"},
    "Ascendant": {"conj": "adoptas el nuevo estilo del año",
                  "soft": "actúas con el espíritu de este año",
                  "hard": "el nuevo estilo del año no coincide con tu manera habitual"},
    "Medium_Coeli": {"conj": "asumes un papel nuevo o te fijas una meta profesional",
                     "soft": "muestras abiertamente los resultados de tu trabajo",
                     "hard": "tu trabajo te pide algo distinto de lo habitual"},
}
EFFECT = {
    "Sun": {"conj": "tu voluntad y tus ganas de mostrarte pasan a primer plano",
            "soft": "te resulta más fácil mostrarte y sostener tus elecciones con firmeza",
            "hard": "te cuesta más defender tus propias elecciones y seguir siendo tú"},
    "Moon": {"conj": "tu necesidad de calidez, seguridad y hogar se nota especialmente",
             "soft": "sientes más calma por dentro y encuentras apoyo con más facilidad",
             "hard": "te cuesta más calmarte y sentir que tienes apoyo"},
    "Mercury": {"conj": "tu mente y tu palabra se vuelven especialmente vivas",
                "soft": "te resulta más fácil pensar con claridad y encontrar las palabras justas",
                "hard": "te cuesta más concentrarte y tomar una decisión equilibrada"},
    "Venus": {"conj": "el amor y la sensación de tu propio valor se vuelven especialmente importantes",
              "soft": "te resulta más fácil acercarte a la gente y valorarte",
              "hard": "te cuesta más entender qué quieres en las relaciones y qué valoras"},
    "Mars": {"conj": "crecen tus ganas de conseguir lo que quieres",
             "soft": "te resulta más fácil ir por lo que quieres y no abandonar a mitad de camino",
             "hard": "te cuesta más contener la irritación y dirigir tu energía hacia tu meta"},
    "Jupiter": {"conj": "se fortalecen tu fe en ti y tus ganas de crecer",
                "soft": "te resulta más fácil crecer y creer en el éxito",
                "hard": "te cuesta más valorar las oportunidades con sobriedad y detenerte a tiempo"},
    "Saturn": {"conj": "tu necesidad de límites claros y planes a largo plazo se nota especialmente",
               "soft": "te resulta más fácil sostener tus límites y llevar las tareas largas hasta el final",
               "hard": "te cuesta más sobrellevar la carga y mantener tus planes"},
    "Uranus": {"conj": "crecen tus ganas de libertad y de cambio",
               "soft": "te resulta más fácil probar cosas nuevas y vivir a tu manera",
               "hard": "sientes con más fuerza el impulso de liberarte y cambiarlo todo de golpe"},
    "Neptune": {"conj": "tu imaginación y tu sensibilidad se agudizan",
                "soft": "te resulta más fácil oír tu intuición y encontrar inspiración",
                "hard": "te cuesta más distinguir un sueño o una corazonada de la realidad"},
    "Pluto": {"conj": "sale a la superficie lo que hace tiempo espera un cambio",
              "soft": "te resulta más fácil soltar lo viejo y renovarte",
              "hard": "te cuesta más aflojar el control y aceptar los cambios"},
    "Ascendant": {"conj": "se nota enseguida en tu manera de presentarte",
                  "soft": "te resulta más fácil mostrarte y empezar cosas nuevas",
                  "hard": "te cuesta más mostrarte como te gustaría"},
    "Medium_Coeli": {"conj": "influye de inmediato en tu carrera y tus metas",
                     "soft": "te resulta más fácil avanzar hacia tus metas profesionales",
                     "hard": "te cuesta más ver hacia dónde ir en tu profesión"},
}

STEP_MAIN = "Lo principal"
# El primer consejo en lugar de texts_solar_es.SR_STEP donde este se apoyaba en «esto», «aquí», poco claros por sí solos.
MAIN_STEP = {
    "Moon": {"conj": "Pon en palabras lo que sientes y no se lo ocultes a las personas cercanas",
             "soft": "Cuando sientas cansancio, vuelve a las personas y actividades que te dan calma",
             "hard": "Cuando haya demasiadas emociones, haz una pausa y cuida primero tu sueño y tu calma"},
    "Mercury": {"conj": "Anota los pensamientos y las ideas en cuanto lleguen: este año dan especialmente en el "
                        "blanco"},
    "Venus": {"conj": "Trae belleza y encuentros agradables a tu día a día; este año te llenan"},
    "Mars": {"conj": "Emprende las cosas con energía, y date una salida física para que el impulso no se vuelva "
                     "irritación",
             "soft": "Empieza la tarea que llevas tiempo posponiendo: este año la determinación da frutos"},
    "Jupiter": {"conj": "Di que sí a las oportunidades nuevas, y no prometas más de lo que puedes cumplir",
                "soft": "Di «sí» a las ocasiones que sientes como tuyas; este año a menudo salen bien",
                "hard": "Decide de antemano un límite para los gastos y las promesas, y no lo pases"},
    "Saturn": {"conj": "Asume la nueva responsabilidad poco a poco y planifica con margen",
               "soft": "Elige un proyecto a largo plazo y dale tiempo cada semana: la regularidad traerá un resultado "
                       "duradero"},
    "Ascendant": {"conj": "No escondas tus fortalezas: este año la gente las nota a primera vista",
                  "soft": "Emprende cosas nuevas y muestra lo que sabes hacer; este año te sale con facilidad"},
    "Medium_Coeli": {"conj": "Piensa cuál de tus talentos podría volverse parte de tu carrera, y da el primer paso",
                     "hard": "Decide contigo qué no vas a sacrificar por el trabajo, y mantente en esa decisión"},
}
# El segundo consejo para el mismo punto y el mismo carácter: el primero ya se dio más arriba en la sección.
SPARE_STEP = {
    "Moon": {"conj": "Cada noche anota en una frase qué sentiste durante el día",
             "soft": "Repite lo que te da calma y conviértelo en un hábito semanal",
             "hard": "Antes de responder desde la emoción, comprueba si dormiste y comiste"},
    "Mercury": {"conj": "Elige un tema para el año y lee al menos tres libros sobre él",
                "soft": "Planifica la conversación que vienes posponiendo y anota tres puntos principales",
                "hard": "Confirma por escrito los acuerdos importantes"},
    "Venus": {"conj": "Diles más a menudo a las personas cercanas qué valoras exactamente de ellas",
              "soft": "Planifica este año algunos encuentros con personas con quienes te sientes bien",
              "hard": "Antes de una compra o una promesa grande, espera un día"},
    "Mars": {"conj": "Elige una meta y anota el resto de tus ideas audaces para más adelante",
             "soft": "Ponte una fecha límite y cuéntasela a alguien de confianza",
             "hard": "Incluye tiempo de reserva en tus planes para no actuar con prisa"},
    "Jupiter": {"conj": "Este año prueba algo que antes nunca te animaste a hacer",
                "soft": "Haz una lista de las oportunidades del año y elige una cada trimestre",
                "hard": "Antes de aceptar algo nuevo, decide a qué vas a renunciar"},
    "Saturn": {"conj": "Escribe tus compromisos y quédate con los que de verdad puedes sostener",
               "soft": "Fíjate metas para todo el año y divídelas en pasos mensuales",
               "hard": "Mueve los plazos donde no sean realistas, y pide ayuda"},
    "Ascendant": {"conj": "Renueva algo de tu imagen para que vaya con el año nuevo",
                  "soft": "Conoce gente nueva: este año te resulta fácil causar buena impresión",
                  "hard": "Pídele a alguien cercano que te diga qué cambió en ti este año"},
    "Medium_Coeli": {"conj": "Escribe tu meta profesional del año en una frase y tenla a la vista",
                     "soft": "Cuéntale tus resultados a alguien de quien depende tu crecimiento",
                     "hard": "Habla con la persona con quien o para quien trabajas sobre lo que se espera de ti "
                             "este año"},
}
# El tercero y los siguientes: un consejo desde tu propio punto (soft y conj — «open»).
NATAL_STEP = {
    "Sun": {"open": "Elige una tarea en la que se te vea tal como eres, y llévala hasta un resultado",
            "hard": "Una vez al mes, contrasta tus planes con lo que tú quieres"},
    "Moon": {"open": "Arma un rincón en casa donde sientas calma",
             "hard": "Acuerda con las personas con quienes vives un momento en que nadie te moleste"},
    "Mercury": {"open": "Haz un curso corto y pon en práctica enseguida lo que aprendas",
                "hard": "Toma las decisiones difíciles sobre papel: anota todos los pros y los contras"},
    "Venus": {"open": "Reserva en tu presupuesto una suma para lo que te da alegría",
              "hard": "Anota qué es innegociable para ti en las relaciones y en qué puedes ceder"},
    "Mars": {"open": "Elige una forma de ejercicio regular que disfrutes",
             "hard": "Cuando sientas enojo, sal primero a caminar y vuelve a la conversación después"},
    "Jupiter": {"open": "Planifica un viaje o un curso que amplíe tu mirada",
                "hard": "Contrasta los planes grandes con los números: cuánto cuestan en dinero y en tiempo"},
    "Saturn": {"open": "Decide a qué le dices «no» este año, y mantente firme",
               "hard": "Reparte tu carga de trabajo y guarda una tarde libre a la semana"},
    "Uranus": {"open": "Una vez al mes prueba algo totalmente inusual para ti",
               "hard": "Empieza los cambios con un paso pequeño y fácil de deshacer"},
    "Neptune": {"open": "Busca tiempo para la música, el dibujo u otra creatividad sin un fin concreto",
                "hard": "Antes de creer en una promesa, pide hechos y plazos"},
    "Pluto": {"open": "Deshazte de una cosa o un hábito que hace tiempo dejó de servirte",
              "hard": "Nombra una cosa que no puedes controlar e intenta soltarla"},
    "Ascendant": {"open": "Emprende un proyecto nuevo en tu propio nombre",
                  "hard": "Antes de una reunión importante, decide qué impresión quieres dejar"},
    "Medium_Coeli": {"open": "Actualiza tu currículum o tu portafolio y muéstralo a las personas indicadas",
                     "hard": "Anota qué te importa de verdad en tu trabajo y qué es solo costumbre"},
}
# El cuarto: cuando el consejo desde tu punto también se dio ya en la sección.
NATAL_SPARE = {
    "Sun": {"open": "Anota qué te enorgullece este año y cuéntaselo a las personas cercanas",
            "hard": "Antes de aceptar un pedido ajeno, pregúntate si de verdad lo quieres"},
    "Moon": {"open": "Empieza una tradición familiar o de casa que dé gusto esperar",
             "hard": "Pide sin rodeos a las personas cercanas el apoyo que necesitas"},
    "Mercury": {"open": "Cuéntale a alguien algo que aprendiste hace poco: así se te queda mejor",
                "hard": "Apaga las notificaciones cuando necesites concentrarte"},
    "Venus": {"open": "Invita a un encuentro a alguien con quien te gustaría tener más cercanía",
              "hard": "Haz una lista de lo que valoras en ti y reléela cuando dudes de ti"},
    "Mars": {"open": "Anota una meta para el mes y da un paso hacia ella cada semana",
             "hard": "Toma las tareas de una en una: termina una antes de empezar la siguiente"},
    "Jupiter": {"open": "Busca a alguien que ya logró lo que quieres y pregúntale por su camino",
                "hard": "Aparta una pequeña suma por si un plan grande resulta más caro"},
    "Saturn": {"open": "Termina una tarea que hace tiempo espera su cierre",
               "hard": "Revisa los plazos de tus planes y date más tiempo para cada uno"},
    "Uranus": {"open": "Cambia una rutina habitual de tu día y mira si funciona mejor",
               "hard": "Antes de una decisión brusca, espera una semana y comprueba si el deseo sigue ahí"},
    "Neptune": {"open": "Anota sueños y corazonadas, y más adelante revisa cuáles se cumplieron",
                "hard": "Conversa una idea importante con alguien que piense con los pies en la tierra"},
    "Pluto": {"open": "Revisa cosas o papeles viejos y quédate solo con lo que necesitas",
              "hard": "Pasa a otra persona una tarea que sueles controlar, y no revises cada paso"},
    "Ascendant": {"open": "Sé quien empieza la conversación con gente nueva",
                  "hard": "Pregúntale a alguien cercano qué primera impresión causas"},
    "Medium_Coeli": {"open": "Habla del siguiente paso en tu profesión con alguien cuya experiencia valoras",
                     "hard": "Compara dos direcciones posibles para tu trabajo: anota qué te daría cada una en un "
                             "año"},
}

# --- «El tono del año» como un solo punto ------------------------------------------------------------------------
TONE_TITLE = "El Ascendente de la revolución solar {loc}, en tu casa natal {h}"
TONE_HOUSE = "El Ascendente de la revolución solar cae en tu casa natal {h}. {text}"
SIGN_INST = {"Ari": "Aries", "Tau": "Tauro", "Gem": "Géminis", "Can": "Cáncer", "Leo": "Leo", "Vir": "Virgo",
             "Lib": "Libra", "Sco": "Escorpio", "Sag": "Sagitario", "Cap": "Capricornio", "Aqu": "Acuario",
             "Pis": "Piscis"}
RULER = ("El regente del año es {planet}, porque rige {sign}, el signo del Ascendente de la revolución solar. En la "
         "revolución solar, {planet} está {loc}, en la casa {h}, así que {text}")
RULER_FIRST_HOUSE = "el foco vuelve a ti: "        # la casa 1: en la tabla esto va antes de los dos puntos
STEP_RULER = "El regente del año en la casa {h}"
STEP_TONE_BOTH = "El regente del año y el Ascendente señalan los dos la casa {h}"
TONE_BOTH = "Un mismo consejo sirve para ambos: {step}"      # la casa del regente = la casa natal del Ascendente
STEP_TONE_HOUSE = "El Ascendente en la casa natal {h}"
TONE_HOUSE_STEP = {
    1: "Renueva un detalle de tu imagen y emprende un proyecto nuevo en tu propio nombre.",
    2: "Elige una habilidad que podría traerte ingresos, y cobra por ella al menos una vez durante el año.",
    3: "Elige un curso o una habilidad de comunicación (escribir, hablar en público, un idioma) y llévalo hasta un "
       "resultado.",
    4: "Planifica un cambio concreto en casa y un tiempo regular con tu familia.",
    5: "Pon en tu agenda un tiempo semanal para un pasatiempo o la creatividad.",
    6: "Elige un hábito saludable y mantenlo al menos tres meses.",
    7: "Una vez al mes habla con alguien con quien compartes la vida o el trabajo sobre lo que va bien entre "
       "ambos y lo que conviene cambiar.",
    8: "Haz una lista del dinero compartido, las deudas y los acuerdos, y ponla en orden.",
    9: "Planifica un viaje o un curso y fija la fecha enseguida.",
    10: "Decide un resultado profesional para el año y a quién se lo vas a mostrar.",
    11: "Súmate a una comunidad o un equipo y ve al menos unas cuantas veces.",
    12: "Deja una tarde a la semana libre de tareas, y anota lo que quieres terminar este año.",
}

# --- el Sol, la Luna, los ángulos -------------------------------------------------------------------------------
SUN_TITLE = "El Sol de la revolución solar en la casa {h}"
STEP_SUN = "El Sol de la revolución solar en la casa {h}"

STEP_MOON_SIGN = "La Luna de la revolución solar {loc}"
STEP_MOON_HOUSE = "La Luna de la revolución solar en la casa {h}"
STEP_PHASE = "El ritmo del año"
MOON_SIGN_STEP = {
    "Ari": "Cuando se acumule tensión, suéltala con movimiento antes de hablar o decidir.",
    "Tau": "Anota tres cosas sencillas que te dan calma, y haz tiempo para al menos una cada día.",
    "Gem": "Una vez a la semana reúnete o llama a alguien con quien puedas hablar de todo con soltura.",
    "Can": "Planifica con antelación las noches en casa y el tiempo con las personas con quienes te sientes a gusto.",
    "Leo": "Comparte lo que creas con personas que saben alegrarse contigo.",
    "Vir": "Cuando sientas inquietud, ordena una cosa pequeña y detente ahí.",
    "Lib": "Cuando algo te moleste en una relación, dilo con calma, sin esperar el momento perfecto.",
    "Sco": "Elige a una persona con quien puedas hablar con franqueza, y no cargues a solas con lo pesado.",
    "Sag": "Planifica al menos un viaje o una experiencia nueva en cada estación del año.",
    "Cap": "Planifica el descanso con la misma seriedad que el trabajo, y deja que las personas cercanas te ayuden.",
    "Aqu": "Guarda un espacio libre en tu semana y ve a los amigos que te aceptan tal como eres.",
    "Pis": "Después de días intensos, recupérate a solas: la música, el agua o el silencio te ayudarán más.",
}

ANGULAR_TITLE = "{planet} de la revolución solar en la casa {h}, {loc}"
STEP_ANGULAR = "{planet} de la revolución solar en la casa {h}"
# El estilo del signo ligado al tema del planeta: «En Acuario estos cambios profundos ocurren con independencia…».
ANGULAR_STYLE = {
    "Mercury": "{Loc}, este año piensas y hablas {style}.",
    "Venus": "{Loc}, esta calidez se expresa {style}.",
    "Mars": "{Loc}, esta energía se expresa {style}.",
    "Jupiter": "{Loc}, este crecimiento ocurre {style}.",
    "Saturn": "{Loc}, llevas esta responsabilidad {style}.",
    "Uranus": "{Loc}, estos cambios ocurren {style}.",
    "Neptune": "{Loc}, esta sensibilidad se expresa {style}.",
    "Pluto": "{Loc}, estos cambios profundos ocurren {style}.",
}

FRAGMENT_TABLES = ("CAUSE", "EFFECT", "SPARE_STEP", "NATAL_STEP", "NATAL_SPARE", "MAIN_STEP", "TONE_BOTH",
                   "SIGN_INST", "RULER_FIRST_HOUSE", "TONE_HOUSE_STEP", "MOON_SIGN_STEP", "STEP_RULER", "STEP_PHASE")
