"""«Progresiones» en español (28.12.2026, etapa 5, parte 9): las mismas tablas que texts_progressions.py y
texts_progressions_en.py, con las mismas claves y la misma forma, escritas de nuevo en español (no traducidas a
máquina) con la voz de .claude/skills/natal-texts-voice. Español latinoamericano neutro, tú, comillas «…»; sobre quien
lee, sin género gramatical.

Manera práctica. Los consejos son globales — para los años que dura una posición: un hábito, una meta, una regla
fija (decisión de la usuaria del 07.12.2026). Un consejo para un cambio que todavía está por venir aparece solo
cuando falta menos de un año. Los consejos empiezan con mayúscula y terminan con punto.
"""

TITLE = "Progresiones"
OVERVIEW_LABEL = "Fecha y resumen"
LEAD = "Tu carta natal, avanzada un día por cada año de vida."
BUTTON = "Calcular las progresiones"
SPINNER = "Calculando las progresiones..."
DAY_LABEL = "Progresiones para el"
DAY_HELP = "La carta progresada para esta fecha: un día después de tu nacimiento equivale a un año de tu vida."
EMPTY = (f"Elige una fecha y pulsa «{BUTTON}». Las partes — la Luna progresada y los cambios de signo — aparecerán en "
         "el panel de la izquierda.")
WHEEL_TAB = "Doble rueda"
DAYS_AFTER = "{days} después de"
SAME_DAY = "el mismo día de"
WHEEL_NOTE = "La rueda interior es tu carta natal; la exterior, la carta progresada para el {date}."
MOON_TAB = "Luna progresada"
INGRESS_TAB = "Cambios de signo"

INTRO = ("Las progresiones son tu carta natal avanzada un día por cada año de vida. Para el {day} tomamos el cielo del "
         "{eph}, {days} tu nacimiento. Una carta así cambia despacio, de modo que muestra el ánimo y las tareas de "
         "varios años, y no los acontecimientos de un solo día. La Luna es la que se mueve más rápido, por eso conviene "
         "empezar por ella.")
ACCURACY = ("La carta progresada la calcula una biblioteca astronómica con la regla de «un día por un año» (un año son "
            "365,24219 días). La casa de la Luna progresada se cuenta por las casas de tu carta natal. Las fechas de "
            "los cambios tienen una precisión de un día.")

# --- La Luna progresada -----------------------------------------------------------------------------------------
MOON_INTRO = ("La Luna progresada es la que se mueve más rápido: unos 12–15° al año. Muestra lo que necesitas "
              "emocionalmente en estos años concretos, y cambia de signo más o menos cada dos años y medio.")
MOON_SIGN_TITLE = "Luna progresada {loc}"
MOON_SIGN_FACT = ("Desde el {since}, tu Luna progresada está en {inst}, y alrededor del {until} pasará a "
                  "{next_acc}.")
MOON_SIGN_FACT_OPEN = "Desde el {since}, tu Luna progresada está en {inst}."
MOON_SIGN_FACT_BIRTH = ("Desde tu nacimiento, tu Luna progresada está en {inst}, y alrededor del {until} pasará a "
                        "{next_acc}.")
MOON_SIGN_STEP_LABEL = "Luna {loc}, hasta el {until}"
MOON_SIGN_STEP_LABEL_OPEN = "Luna {loc}"

# Lo que busca la Luna en el signo (dos frases: «…, así que …» y «Como resultado, …») y un consejo para los años.
MOON_SIGN = {
    "Ari": ("Aries busca movimiento e independencia, así que puede que quieras actuar más rápido y decidir sin pedir "
            "consejo. Como resultado, te cuesta menos empezar cosas nuevas, aunque quizá tengas menos paciencia con "
            "las tareas lentas.",
            "Fíjate una meta personal para estos dos años que puedas alcanzar por tu cuenta, y da cada mes un paso "
            "visible hacia ella."),
    "Tau": ("Tauro busca estabilidad y resultados concretos, así que puede importarte más que la vida sea predecible "
            "y cómoda. Como resultado, te resulta más fácil cuidar tu energía y llevar las cosas hasta el final.",
            "Empieza un hábito semanal que dé calma a tu cuerpo — un paseo, un sueño sin prisas o cocinar despacio — "
            "y mantenlo todo este tiempo."),
    "Gem": ("Géminis busca conocimientos nuevos y conversación, así que puede que quieras hablar, leer y hacer "
            "viajes cortos más a menudo. Como resultado, tus pensamientos van más rápido, aunque la atención también "
            "se dispersa con más facilidad.",
            "Elige un tema que quieras aprender durante estos años y resérvale un rato fijo cada semana."),
    "Can": ("Cáncer busca seguridad y cercanía, así que puede importarte más tener un espacio acogedor y personas en "
            "las que apoyarte. Como resultado, el hogar y los lazos cercanos te dan más fuerza que de costumbre.",
            "Crea un ritual de descanso en casa, como una tarde sin planes o una cena compartida con gente cercana, y "
            "protégelo cada semana."),
    "Leo": ("Leo busca reconocimiento y alegría, así que puede que quieras crear, dejarte ver y recibir una respuesta "
            "sincera. Como resultado, te resulta más fácil mostrarte, aunque la indiferencia ajena puede doler más.",
            "Empieza una actividad creativa solo para ti — dibujo, música o baile — y cada pocos meses muestra el "
            "resultado a otras personas."),
    "Vir": ("Virgo busca orden y utilidad, así que puede importarte más poner en orden tu rutina, tu trabajo y tu "
            "salud. Como resultado, las mejoras pequeñas se notan mucho, aunque también puedes volverte más exigente "
            "contigo.",
            "Elige un hábito útil para tu salud o tu rutina de trabajo, incorpóralo poco a poco y una vez al mes anota "
            "lo que ya has logrado."),
    "Lib": ("Libra busca equilibrio y acuerdos justos, así que puede importarte más que tus relaciones sean justas y "
            "tranquilas. Como resultado, te resulta más fácil notar dónde das más de lo que recibes y hablarlo con "
            "calma.",
            "Toma como regla acordar de antemano las tareas compartidas, y una vez al mes revisa si las obligaciones "
            "en tus relaciones están repartidas por igual."),
    "Sco": ("Escorpio busca profundidad y sinceridad, así que la charla superficial puede llenarte menos, y los "
            "sentimientos fuertes pueden salir a la luz. Como resultado, te resulta más fácil soltar lo que ya cumplió "
            "su ciclo y confiar en quienes de verdad están a tu lado.",
            "Lleva un diario de emociones: una vez por semana anota lo que más te tocó y por qué, y relee tus notas "
            "al cabo de unos meses."),
    "Sag": ("Sagitario busca sentido y espacio, así que puede que quieras viajar, estudiar y mirar tu propia vida con "
            "más amplitud. Como resultado, te resulta más fácil encontrar una meta nueva, aunque la rutina puede "
            "agobiarte más.",
            "Fíjate una meta grande para estos años ligada al estudio o a los viajes, y haz un plan con pasos para "
            "cada seis meses."),
    "Cap": ("Capricornio busca solidez y resultados, así que puede importarte más asumir responsabilidades y construir "
            "algo a largo plazo. Como resultado, te resulta más fácil ser constante, aunque es fácil olvidarse del "
            "descanso.",
            "Fíjate una meta de vida o profesional para dos años, divídela en etapas y revisa tu avance cada mes, y "
            "planea tu descanso igual que planeas el trabajo."),
    "Aqu": ("Acuario busca libertad y gente afín, así que puede que quieras cambiar tu forma habitual de vivir y estar "
            "entre personas que comparten tus ideas. Como resultado, te resulta más fácil probar cosas nuevas, aunque "
            "las restricciones pueden irritarte más.",
            "Únete a una comunidad o a un proyecto donde la gente comparta tus ideas, y participa con regularidad, al "
            "menos una vez al mes."),
    "Pis": ("Piscis busca calma y compasión, así que puede importarte más tener tiempo para la soledad, los sueños y "
            "la creatividad. Como resultado, tu sensibilidad crece, y el ruido y las prisas pueden cansarte antes.",
            "Incorpora una pausa diaria de silencio de 15–20 minutos, como un paseo, música o meditación, y mantenla "
            "todo este tiempo."),
}
# El vínculo con el signo de la Luna natal (elementos según los signos de la biblioteca)
MOON_SAME_SIGN = ("Tu Luna natal también está {loc}, así que estas necesidades te resultan familiares desde la "
                  "infancia y ahora suenan con más fuerza.")
MOON_SAME_ELEMENT = ("En tu carta natal la Luna está {loc}, también un signo de {element}, así que el ánimo nuevo no "
                     "choca con el habitual, sino que lo completa.")
MOON_FRIENDLY = ("En tu carta natal la Luna está {loc}, y estos signos combinan bien, así que el ánimo nuevo encaja "
                 "con facilidad en el habitual.")
MOON_OTHER = ("En tu carta natal la Luna está {loc}, así que el ánimo nuevo es distinto del habitual, y acostumbrarte "
              "a él lleva tiempo.")
ELEMENT_LOC = {"Fire": "fuego", "Earth": "tierra", "Air": "aire", "Water": "agua"}

MOON_HOUSE_TITLE = "Luna progresada en la casa {h}"
MOON_HOUSE_FACT = ("Desde el {since}, tu Luna progresada recorre tu casa {h}, y alrededor del {until} pasará a la "
                   "{nxt}.")
MOON_HOUSE_FACT_OPEN = "Desde el {since}, tu Luna progresada recorre tu casa {h}."
MOON_HOUSE_FACT_BIRTH = ("Desde tu nacimiento, tu Luna progresada recorre tu casa {h}, y alrededor del {until} pasará "
                         "a la {nxt}.")
MOON_SIGN_IN_HOUSE = "La Luna {loc} suma a esto {need}."
MOON_HOUSE_STEP_LABEL = "Luna en la casa {h}, hasta el {until}"
MOON_HOUSE_STEP_LABEL_OPEN = "Luna en la casa {h}"
# Lo que la Luna en un signo suma a la casa (continúa «La Luna en Libra suma a esto …»)
SIGN_NEED = {
    "Ari": "las ganas de actuar por tu cuenta y sin demora",
    "Tau": "la necesidad de estabilidad y de resultados concretos",
    "Gem": "la curiosidad y las ganas de hablarlo todo",
    "Can": "la necesidad de calidez y protección",
    "Leo": "las ganas de que te vean y te valoren de verdad",
    "Vir": "la necesidad de orden y de un trabajo útil",
    "Lib": "la necesidad de relaciones de igual a igual y de acuerdos sinceros",
    "Sco": "la necesidad de profundidad y de una confianza plena",
    "Sag": "las ganas de espacio, movimiento y un sentido nuevo",
    "Cap": "la necesidad de solidez y de planes a largo plazo",
    "Aqu": "la necesidad de libertad y de gente afín",
    "Pis": "la necesidad de calma, compasión e imaginación",
}
# Lo que significa la casa para la Luna progresada (dos frases: «…, así que …» y «Por eso …») y un consejo para todo
# el tiempo en la casa.
MOON_HOUSE = {
    1: ("La casa 1 habla de ti: de tu aspecto, tu manera de ser y tus primeros pasos, así que ahora el apoyo emocional "
        "viene de ser tú. Por eso puede que quieras renovar tu imagen, tus hábitos o tu forma de tratar con la gente.",
        "Elige un cambio en ti que quieras afianzar durante estos años — una rutina, un estilo o una habilidad nueva — "
        "y cada mes anota cómo va echando raíces."),
    2: ("La casa 2 habla del dinero, de tus cosas y de cómo te valoras, así que ahora tu tranquilidad puede depender "
        "de la estabilidad económica. Por eso te resulta más fácil ordenar tus gastos y notar lo que mejor sabes hacer.",
        "Empieza un repaso mensual de ingresos y gastos, y fíjate una meta económica para estos años, como un ahorro "
        "que cubra unos meses de vida."),
    3: ("La casa 3 habla de la comunicación, el estudio y la gente de tu entorno, así que ahora puedes echar de menos "
        "conversaciones y conocimientos nuevos. Por eso te resulta más fácil estudiar, escribir y crear lazos con "
        "quienes tienes cerca.",
        "Elige un curso corto o un tema para estudiar por tu cuenta, y dedícale tiempo con regularidad, al menos dos "
        "veces por semana."),
    4: ("La casa 4 habla del hogar, las raíces y la paz interior, así que ahora el apoyo emocional viene de tu propio "
        "espacio. Por eso puede que quieras hacer tu casa más cómoda, pasar más tiempo en ella o conocer mejor la "
        "historia de tu familia.",
        "Haz un plan para mejorar tu casa durante estos años, y cumple una parte cada mes."),
    5: ("La casa 5 habla de la creatividad, la alegría y los pasatiempos, así que ahora puedes echar de menos lo que te "
        "da placer. Por eso te resulta más fácil volver a una afición, crear y no avergonzarte de tu propia alegría.",
        "Incorpora una actividad regular solo por gusto, como una afición creativa, y resérvale tiempo cada semana."),
    6: ("La casa 6 habla del trabajo diario, la rutina y la salud, así que ahora tu tranquilidad puede depender de "
        "días bien organizados. Por eso te resulta más fácil cambiar tu horario y cuidar tu cuerpo.",
        "Incorpora un hábito para tu salud — movimiento, sueño o alimentación — y mantenlo todo este tiempo, anotando "
        "el resultado una vez al mes."),
    7: ("La casa 7 habla de la colaboración y de las relaciones de tú a tú, así que ahora puede importar especialmente "
        "quién está a tu lado. Por eso te resulta más fácil crear alianzas y llegar a acuerdos, aunque la soledad "
        "también puede sentirse con más fuerza.",
        "Una vez al mes, pasa una tarde con alguien con quien tengas una relación importante, personal o de trabajo, "
        "y hablen de sus planes en común."),
    8: ("La casa 8 habla de los cambios profundos, la confianza y los recursos compartidos, así que ahora pueden salir "
        "a la luz emociones fuertes. Por eso te resulta más fácil soltar lo que ya cumplió su ciclo y mirar de frente "
        "a tus miedos.",
        "Cada pocos meses, revisa de qué puedes desprenderte — hábitos, cosas o compromisos — y suelta uno cada vez."),
    9: ("La casa 9 habla de los viajes, el estudio y tu visión de la vida, así que ahora puedes echar de menos "
        "experiencias nuevas y sentido. Por eso te resulta más fácil emprender un viaje, empezar un estudio serio o "
        "repensar tus convicciones.",
        "Fíjate una meta para estos años ligada al estudio o a los viajes, y da un paso hacia ella cada mes."),
    10: ("La casa 10 habla de la carrera, la posición y las metas de vida, así que ahora los logros y el "
         "reconocimiento te importan en lo emocional. Por eso te resulta más fácil asumir responsabilidades y avanzar "
         "en lo profesional.",
         "Pon en palabras una meta profesional para estos años, y una vez por trimestre revisa cuánto te has "
         "acercado."),
    11: ("La casa 11 habla de las amistades, las comunidades y los planes de futuro, así que ahora es ahí donde buscas "
         "apoyo emocional. Como resultado, las personas que comparten tus metas pueden volverse más cercanas.",
         "Escribe una meta para los próximos dos años, y con regularidad, al menos una vez al mes, pasa tiempo con "
         "gente que comparte tus intereses."),
    12: ("La casa 12 habla del silencio, el descanso y tu vida interior, así que ahora puedes echar de menos el tiempo "
         "a solas. Por eso te resulta más fácil soltar lo viejo, recuperar fuerzas y escucharte.",
         "Reserva un tiempo fijo para la soledad y la recuperación, al menos una tarde tranquila por semana, y "
         "protégelo de otras tareas."),
}

# --- La fase (8 fases de 45°, como en la revolución solar) -----------------------------------------------------------
PHASE_NAME = ["Luna nueva", "Luna creciente", "Cuarto creciente", "Luna gibosa", "Luna llena", "Luna diseminante",
              "Cuarto menguante", "Luna balsámica"]
PHASE_GEN = ["de Luna nueva", "creciente", "de cuarto creciente", "gibosa", "de Luna llena", "diseminante",
             "de cuarto menguante", "balsámica"]
PHASE_TITLE = "Fase de la Luna progresada: {name}"
PHASE_FACT = ("El ángulo entre el Sol y la Luna progresados es ahora de {angle}°: es la fase {gen}, que va del {since} "
              "al {until}.")
PHASE_FACT_OPEN = ("El ángulo entre el Sol y la Luna progresados es ahora de {angle}°: es la fase {gen}, que dura "
                   "desde el {since}.")
PHASE_FACT_BIRTH = ("El ángulo entre el Sol y la Luna progresados es ahora de {angle}°: es la fase {gen} en la que "
                    "naciste, y dura hasta el {until}.")
PHASE_CYCLE = ("Un ciclo completo de fases dura unos 30 años, y el actual empezó con una Luna nueva progresada "
               "alrededor del {start}.")
PHASE_CYCLE_BIRTH = ("Un ciclo completo de fases dura unos 30 años, y la primera Luna nueva progresada de tu vida "
                     "llegará alrededor del {next}.")
PHASE_CYCLE_BIRTH_PAST = "Un ciclo completo de fases dura unos 30 años, y el actual empezó antes de tu nacimiento."
PHASE_NEXT = "Alrededor del {until} empezará la fase {gen}."
PHASE_STEP_LABEL = "Fase {gen}, hasta el {until}"
PHASE_STEP_LABEL_OPEN = "Fase {gen}"
# El sentido de la fase para los años (dos frases: «Así, …» y «Como resultado, …») y un consejo.
PHASE = [
    ("Así empieza un ciclo nuevo: las metas viejas pierden fuerza, y las nuevas apenas toman forma. Como resultado, "
     "estos años sirven para probar cosas distintas y escuchar los deseos nuevos.",
     "Escribe lo que te gustaría empezar en los próximos años, y cada seis meses revisa la lista y quédate con lo que "
     "todavía te interesa."),
    ("Así los planes nuevos pasan su primera prueba frente a viejos hábitos y dudas. Como resultado, estos años sirven "
     "para proteger lo nuevo y trabajar en ello con regularidad, sin esperar resultados rápidos.",
     "Reserva cada semana un tiempo fijo para algo que empezaste en los últimos años, y no lo canceles por pequeñeces."),
    ("Así llega el momento de actuar con decisión: tus planes necesitan tomar forma, y los viejos hábitos pueden "
     "frenarte. Como resultado, estos años sirven para tomar decisiones y poner las bases de algo nuevo.",
     "Fíjate una meta para estos años, divídela en etapas y termina al menos una cada mes."),
    ("Así lo que has hecho pide ajustes: ya se ve qué funcionó y qué falta pulir. Como resultado, estos años sirven "
     "para aprender, perfeccionar tus habilidades y prepararte para los resultados.",
     "Una vez por trimestre, valora qué funciona ya en tu proyecto principal y qué no, y elige una cosa para mejorar."),
    ("Así se ve adónde llevaron los esfuerzos de los últimos años, y las relaciones con la gente pasan a primer plano. "
     "Como resultado, estos años traen claridad: es más fácil entender qué funcionó y qué no.",
     "Cada seis meses haz balance de lo que has logrado, y anota lo que más te importa ahora."),
    ("Así llega el momento de compartir tu experiencia: lo que aprendiste puede servir a otras personas. Como "
     "resultado, estos años sirven para enseñar, contar y transmitir lo que has hecho.",
     "Elige una forma de compartir tus conocimientos con regularidad, como la mentoría, un blog o charlas, y hazlo al "
     "menos una vez al mes."),
    ("Así las metas viejas pueden perder sentido, y tu manera de ver las cosas puede cambiar. Como resultado, estos "
     "años sirven para repensar tus prioridades y liberarte de lo que ya no encaja.",
     "Cada seis meses revisa tus compromisos y hábitos, y deja uno que ya no corresponda a tus metas."),
    ("Así el ciclo llega a su fin: son años de balance, descanso y preparación tranquila para lo nuevo. Como "
     "resultado, es más fácil soltar el pasado, mientras los planes nuevos maduran por dentro.",
     "Reserva un tiempo fijo para descansar y reflexionar, y anota las ideas que surjan: te servirán al empezar el "
     "ciclo nuevo."),
]

# --- Cambios de signo ---------------------------------------------------------------------------------------------
INGRESS_INTRO = ("En las progresiones el Sol avanza alrededor de 1° al año, de modo que cambia de signo una vez cada 30 "
                 "años. Mercurio y Venus se mueven de forma irregular, y Marte y los planetas lentos, todavía más "
                 "despacio. Por eso cada cambio de signo es un fondo para muchos años.")
PROG = {"Sun": "Sol progresado", "Mercury": "Mercurio progresado", "Venus": "Venus progresada",
        "Mars": "Marte progresado", "Jupiter": "Júpiter progresado", "Saturn": "Saturno progresado",
        "Uranus": "Urano progresado", "Neptune": "Neptuno progresado", "Pluto": "Plutón progresado"}
YOUR = {"Sun": "tu", "Venus": "tu"}                         # los demás — también «tu»
PAST_GO = {"Sun": "pasó", "Venus": "pasó"}                  # los demás — «pasó»
PAST_BACK = {"Sun": "volvió", "Venus": "volvió"}            # los demás — «volvió»
ING_TITLE = "{planet} {loc} desde el {date}"
ING_PAST = "Alrededor del {date}, {your} {prog} {go} {old} {new}"
ING_PAST_BACK = "Alrededor del {date}, por su movimiento retrógrado, {your} {prog} {back} {old} {new}"
ING_UNTIL = " y seguirá allí hasta el {until}."
ING_STAYS = "y no volverá a cambiar de signo en los 100 años desde tu nacimiento."
ING_FUTURE = "Alrededor del {date}, tu {prog} pasará {old} {new}."
ING_FUTURE_BACK = "Alrededor del {date}, por su movimiento retrógrado, tu {prog} volverá {old} {new}."
ING_NOW = "Por eso ahora {phrase}."
ING_THEN = "Después del cambio, {phrase}."
ING_THEN_BACK = "Después de que vuelva, {phrase}."
ING_STEP_LABEL = "{planet} {loc}, hasta el {until}"
ING_STEP_LABEL_OPEN = "{planet} {loc}"
ING_STEP_LABEL_SOON = "{planet} {loc}, desde el {date}"
NO_CHANGE = ("En los 100 años desde tu nacimiento, {names} no {it} de signo: en las progresiones {moves} muy "
             "despacio.")
NO_CHANGE_TITLE = "Sin cambio de signo"
TABLE_TITLE = "Todos los cambios de signo en 100 años"
TABLE_LINE = "{date} ({age}) — {planet}: {old} {new}{mark}"
TABLE_AHEAD = " — todavía por venir"
TABLE_BACK = " (retrógrado)"
NONE_AT_ALL = "En los 100 años desde tu nacimiento, ningún planeta progresado cambia de signo."

GIST = {
    "Sun": "El Sol muestra hacia dónde diriges tu fuerza vital.",
    "Mercury": "Mercurio muestra cómo piensas y hablas.",
    "Venus": "Venus muestra lo que disfrutas y lo que esperas de las personas cercanas.",
    "Mars": "Marte muestra cómo actúas y qué persigues.",
    "Jupiter": "Júpiter muestra dónde buscas crecimiento y sentido.",
    "Saturn": "Saturno muestra dónde aprendes a asumir responsabilidades.",
    "Uranus": "Urano muestra dónde necesitas libertad y renovación.",
    "Neptune": "Neptuno muestra con qué sueñas y dónde buscas inspiración.",
    "Pluto": "Plutón muestra dónde ocurren los cambios profundos de tu vida.",
}
# Lo que cambia con el signo nuevo (continúa «Por eso ahora …» / «Después del cambio, …») y un consejo para los años.
PLANET_SIGN = {
    "Sun": {
        "Ari": ("pasan a primer plano el valor y tu propia iniciativa, y tienes menos ganas de esperar el permiso de "
                "nadie",
                "Fíjate una gran meta personal, y cada año elige un paso audaz hacia ella."),
        "Tau": ("pasan a primer plano la estabilidad, la calma del cuerpo y los resultados concretos, y las prisas te "
                "cansan antes",
                "Crea una rutina estable con tiempo para el trabajo y para el descanso, y revísala una vez al año."),
        "Gem": ("pasan a primer plano la curiosidad, el estudio y la conversación, y la monotonía te cansa antes",
                "Haz del aprendizaje una parte fija de tu vida: cada año domina una habilidad o un tema nuevo."),
        "Can": ("pasan a primer plano el hogar, las personas cercanas y la sensación de seguridad, y un apoyo firme "
                "importa más que las impresiones nuevas",
                "Ponle nombre a un lugar o un hábito donde recuperas fuerzas, y guárdale tiempo incluso en las semanas "
                "llenas."),
        "Leo": ("pasan a primer plano la creatividad, la generosidad y las ganas de que te vean, y una vida sin "
                "alegría se siente vacía",
                "Encuentra algo con lo que puedas expresarte, y muestra su resultado a la gente cada año."),
        "Vir": ("pasan a primer plano la utilidad, el oficio y el cuidado de tu salud, y el desorden te molesta más",
                "Elige un oficio o una habilidad que quieras dominar, y trabaja en ello cada semana."),
        "Lib": ("pasan a primer plano las relaciones, la cooperación y la armonía, y las decisiones salen con más "
                "facilidad junto con otras personas",
                "Haz un hábito de las conversaciones sinceras y regulares con quienes vives o trabajas sobre lo que te "
                "importa."),
        "Sco": ("pasan a primer plano la profundidad, la confianza y la fuerza interior, y lo superficial ya no te "
                "llena",
                "Una vez al año, mira qué en tu vida ya cumplió su ciclo, y suelta una cosa de forma consciente."),
        "Sag": ("pasan a primer plano la búsqueda de sentido, los viajes y una mirada más amplia al mundo, y los "
                "límites estrechos pesan más",
                "Fíjate una meta ligada a los viajes o al estudio, y da cada año un paso grande hacia ella."),
        "Cap": ("pasan a primer plano la responsabilidad, los logros y los planes a largo plazo, y los resultados "
                "importan más que los elogios",
                "Haz un plan para varios años, y una vez al año revisa lo que ya se ha cumplido."),
        "Aqu": ("pasan a primer plano la libertad, las ideas nuevas y la gente afín, y las reglas ajenas agobian más",
                "Encuentra una comunidad o un proyecto donde tus ideas sean útiles, y participa en él con regularidad."),
        "Pis": ("pasan a primer plano la compasión, la imaginación y la búsqueda espiritual, y crece tu necesidad de "
                "calma",
                "Empieza una práctica regular que te llene — creatividad, voluntariado o meditación — y guárdale "
                "tiempo cada semana."),
    },
    "Mercury": {
        "Ari": ("piensas y hablas más rápido y de forma más directa, y decides sin largas dudas",
                "Hazte el hábito de hacer una breve pausa y comprobar los hechos antes de una respuesta importante."),
        "Tau": ("piensas más despacio pero más a fondo, y el conocimiento práctico se te queda mejor que la teoría",
                "Cada año domina una habilidad práctica que dé un resultado concreto."),
        "Gem": ("tus pensamientos se vuelven más vivos y tus intereses más amplios: quieres saber y comentar muchas "
                "cosas distintas",
                "Lleva un cuaderno de ideas, y una vez al mes elige una de ellas para desarrollarla."),
        "Can": ("piensas más con el corazón, y los recuerdos y los sentimientos pesan más en tus decisiones",
                "Lleva un diario y escribe en él al menos una vez por semana, para separar los sentimientos de los "
                "hechos."),
        "Leo": ("tu manera de hablar se vuelve más segura y personal: no solo quieres explicar tu idea, sino que te "
                "escuchen",
                "Al menos cada pocos meses, cuéntale lo que haces a gente que todavía no te conoce."),
        "Vir": ("tu pensamiento se vuelve más preciso y atento a los detalles, y el desorden en tus ideas y tareas te "
                "molesta más",
                "Incorpora una planificación semanal: al final de cada semana, anota las tareas principales de la "
                "siguiente."),
        "Lib": ("te resulta más fácil ver distintos puntos de vista y llegar a acuerdos, aunque las decisiones también "
                "pueden llevar más tiempo",
                "Antes de una decisión importante, toma el hábito de escribir los argumentos a favor y en contra y "
                "comentarlos con alguien de confianza."),
        "Sco": ("tu pensamiento se vuelve más profundo y penetrante, y las explicaciones simples ya no te bastan",
                "Elige un tema que quieras explorar a fondo, y dedícale tiempo fijo cada semana."),
        "Sag": ("tus pensamientos se dirigen a las grandes ideas, el estudio y otras culturas, y los detalles pequeños "
                "te interesan menos",
                "Fíjate la meta de aprender un idioma o una materia, y trabaja en ello con regularidad."),
        "Cap": ("tu pensamiento se vuelve más práctico y centrado en las metas, y tus palabras, más medidas",
                "Haz un plan de estudio o de crecimiento profesional para varios años, y revísalo una vez por "
                "trimestre."),
        "Aqu": ("tu pensamiento se vuelve más independiente y atrevido, y las ideas poco comunes llegan con más "
                "facilidad",
                "Intercambia ideas con regularidad con gente de otros campos o con otras opiniones, por ejemplo en un "
                "club o una comunidad."),
        "Pis": ("tu pensamiento se vuelve más imaginativo e intuitivo, y la lógica a veces cede ante el sentimiento",
                "Toma el hábito de anotar las ideas en el momento, y reléelas con mirada serena una vez por semana."),
    },
    "Venus": {
        "Ari": ("en las relaciones buscas más pasión y sinceridad, y las experiencias nuevas te dan alegría",
                "Cada mes, permítete una aventura nueva: un lugar, una actividad o una persona por conocer."),
        "Tau": ("disfrutas de la calma, la comodidad y los placeres del cuerpo, y en las relaciones valoras la solidez",
                "Incorpora un ritual de placer regular, como un paseo por la naturaleza o el cuidado de tu cuerpo, y "
                "protégelo cada semana."),
        "Gem": ("disfrutas de la conversación ligera, de conocer gente y de la variedad, y en las relaciones importa "
                "que las cosas sigan siendo interesantes",
                "Al menos una vez al mes, descubre lugares y actividades nuevas con amistades o personas cercanas."),
        "Can": ("disfrutas del cuidado, la comodidad y la cercanía, y en las relaciones lo que más importa es sentir "
                "seguridad",
                "Crea una tradición duradera con las personas cercanas, como una cena o una charla semanal "
                "compartida."),
        "Leo": ("disfrutas de las celebraciones, la creatividad y el reconocimiento sincero, y en las relaciones "
                "quieres brillo y generosidad",
                "Empieza la tradición de celebrar tus logros y los ajenos, incluso los pequeños, y mantenla con "
                "regularidad."),
        "Vir": ("disfrutas de las cosas útiles y del cuidado práctico, y el cariño es más fácil de mostrar con hechos "
                "que con palabras",
                "Toma el hábito de hacer cada semana algo útil para ti o para alguien cercano, y nota cómo influye en "
                "tu ánimo."),
        "Lib": ("disfrutas de la armonía, la belleza y las relaciones de igual a igual, y la grosería o la injusticia "
                "duelen más",
                "Lleva más belleza a tu día con regularidad — flores, música, arte — y ve a una exposición o un "
                "concierto una vez al mes."),
        "Sco": ("tus sentimientos se vuelven más profundos y fuertes, y en las relaciones lo que más importa es la "
                "confianza y la franqueza",
                "Toma el hábito de hablar abiertamente una vez al mes con alguien cercano sobre lo que te alegra y lo "
                "que te preocupa."),
        "Sag": ("disfrutas de los viajes, la libertad y los descubrimientos compartidos, y las relaciones necesitan "
                "dejar espacio para crecer",
                "Planea al menos un viaje u otra gran experiencia nueva cada año."),
        "Cap": ("en las relaciones valoras la solidez y las intenciones serias, y la alegría viene de los logros y de "
                "la calidad",
                "Cada año, fíjate una meta que haga tu vida más agradable por mucho tiempo, como mejorar tu casa, y "
                "avanza hacia ella paso a paso."),
        "Aqu": ("disfrutas de la amistad, la libertad y las sorpresas, y las relaciones necesitan dejar espacio para "
                "la independencia",
                "Al menos una vez al mes, pasa tiempo con gente afín: en un club, un curso o como voluntariado."),
        "Pis": ("tus sentimientos se vuelven más suaves y compasivos, y la alegría viene del arte, la música y los "
                "sueños",
                "Dedícate al arte o a la música solo para ti, y dales tiempo cada semana."),
    },
    "Mars": {
        "Ari": ("actúas más rápido y con más decisión, y tienes energía de sobra para los comienzos",
                "Incorpora entrenamientos intensos y regulares, y cada año dirige tu energía a una meta principal."),
        "Tau": ("actúas más despacio pero con más tenacidad, y los resultados llegan con paciencia",
                "Elige una meta a largo plazo que pida resistencia, y da al menos un paso hacia ella cada semana."),
        "Gem": ("tu energía se reparte entre muchas tareas, y es más fácil actuar con palabras que con fuerza",
                "Cada mes, elige no más de tres tareas principales y termínalas antes de tomar otras nuevas."),
        "Can": ("actúas con más cautela y más a menudo por las personas cercanas, y tu energía depende de tu ánimo",
                "Empieza un tipo de movimiento que calme — natación, paseos o yoga — y practícalo con regularidad."),
        "Leo": ("actúas con más seguridad y quieres mostrar lo que sabes hacer, y la creatividad y el reconocimiento "
                "te dan energía",
                "Asume algo en lo que puedas guiar a otras personas, y sube el listón cada año."),
        "Vir": ("actúas con más precisión y método, y es más fácil dirigir tu energía al trabajo y a los hábitos "
                "útiles",
                "Incorpora una rutina clara de trabajo y descanso, cúmplela y revísala una vez por trimestre."),
        "Lib": ("es más fácil actuar junto con otras personas, y la decisión a veces cede ante las ganas de quedar "
                "bien con todo el mundo",
                "Toma el hábito de resolver los desacuerdos con calma y en el momento, sin aplazarlos."),
        "Sco": ("actúas con foco y tenacidad, y tu fuerza se ve en la resistencia y en la capacidad de no rendirte",
                "Elige una meta difícil para varios años, y pon en ella tu energía con regularidad, sin dispersarte."),
        "Sag": ("tu energía te lleva al camino, al deporte y a horizontes nuevos, y quieres actuar con un gran "
                "propósito",
                "Fíjate una meta deportiva o de viaje para el año, y prepárate para ella con regularidad."),
        "Cap": ("actúas con disciplina y pensando en el resultado, y tu energía va a la carrera y a los proyectos "
                "largos",
                "Haz un plan para el año con etapas claras, revísalo cada mes y planea tu descanso de la misma "
                "manera."),
        "Aqu": ("actúas con más independencia y de forma menos convencional, y los proyectos compartidos y las ideas "
                "nuevas te dan energía",
                "Súmate a una causa o una iniciativa compartida, y participa en ella con regularidad."),
        "Pis": ("actúas con más suavidad y más por inspiración, y la energía se gasta más fácil de lo que se recupera",
                "Reserva un tiempo fijo para recuperarte — sueño, agua, un paseo tranquilo — y planéalo igual que "
                "planeas el trabajo."),
    },
}
# En las progresiones los planetas lentos cambian de signo muy rara vez: el lado general del signo y un consejo.
SIGN_TONE = {
    "Ari": "valor e iniciativa", "Tau": "estabilidad y sentido práctico", "Gem": "curiosidad y flexibilidad",
    "Can": "cuidado y sensibilidad", "Leo": "seguridad y creatividad", "Vir": "precisión y utilidad",
    "Lib": "armonía y cooperación", "Sco": "profundidad y fuerza", "Sag": "amplitud y búsqueda de sentido",
    "Cap": "responsabilidad y resistencia", "Aqu": "libertad y renovación", "Pis": "compasión e imaginación",
}
# Continúa «Por eso ahora …» para los planetas lentos: qué toma los rasgos del signo (remite a GIST, así la frase no
# lo repite)
SLOW_PHRASE = {
    "Jupiter": "esa búsqueda gana {tone}",
    "Saturn": "esas lecciones llegan con más {tone}",
    "Uranus": "esa necesidad gana {tone}",
    "Neptune": "tus sueños ganan {tone}",
    "Pluto": "esos cambios llegan con más {tone}",
}
SLOW_STEP = {
    "Ari": "Cada año, elige una tarea en la que puedas tomar la iniciativa, y llévala hasta el final.",
    "Tau": "Crea una rutina estable que proteja tu energía, y revísala una vez al año.",
    "Gem": "Haz del aprendizaje un hábito duradero: cada año empieza un tema nuevo.",
    "Can": "Guarda un tiempo fijo para las personas cercanas y para tu casa, al menos una tarde por semana.",
    "Leo": "Encuentra una actividad creativa duradera, y muestra su resultado a la gente cada año.",
    "Vir": "Incorpora un hábito útil para tu salud o tu trabajo, y mantenlo durante años.",
    "Lib": "Toma el hábito de acordar las cosas de antemano, y cada pocos meses revisa si tus relaciones están "
           "equilibradas.",
    "Sco": "Una vez al año, mira qué en tu vida ya cumplió su ciclo, y suelta una cosa.",
    "Sag": "Fíjate una meta lejana ligada al estudio o a los viajes, y da un paso hacia ella cada año.",
    "Cap": "Haz un plan para varios años, y una vez al año revisa lo que ya se ha cumplido.",
    "Aqu": "Participa con regularidad en una comunidad o un proyecto donde la gente comparta tus ideas.",
    "Pis": "Empieza una práctica regular de silencio o de creatividad, y guárdale tiempo cada semana.",
}

# --- El resumen de arriba ------------------------------------------------------------------------------------------
TILE_MOON = "Luna progresada"
TILE_HOUSE = "Casa de la Luna"
TILE_PHASE = "Fase"
TILE_NEXT = "Próximo cambio de signo"
TILE_TABS = {TILE_MOON: MOON_TAB, TILE_HOUSE: MOON_TAB, TILE_PHASE: MOON_TAB, TILE_NEXT: INGRESS_TAB}
NEXT_TILE = "{planet}: {sign}, {date}"
HOUSE_TILE = "casa {h}"

# --- Sin hora de nacimiento (notime.py): solo el signo de la Luna progresada ---------------------------------------
NOTIME_MOON = ("Sin la hora exacta de nacimiento, la Luna progresada se conoce solo de forma aproximada: cada hora que "
               "no conoces mueve las fechas de las progresiones unas dos semanas. Por eso aquí se muestra solo su "
               "signo, sin fechas, casa ni fase.")
NOTIME_IF = "si naciste a las {time}"
NOTIME_RULE = "sin hora de nacimiento — solo lo que coincide al principio y al final de la hora posible de nacimiento"

# --- «¿Por qué?» ---------------------------------------------------------------------------------------------------
WHY_DATE = "Carta progresada: el cielo del {eph}, {time} UTC"
WHY_MOON = "Luna progresada: {pos}"
WHY_SUN = "Sol progresado: {pos}"
WHY_NATAL_MOON = "Luna en tu carta natal: {pos}"
WHY_ANGLE = "Ángulo del Sol progresado a la Luna: {angle}°"
WHY_PLANET = "{planet}: {natal} en tu carta natal, {prog} en la carta progresada"
WHY_RULE_DAY = "un día después del nacimiento equivale a un año de vida"
WHY_RULE_HOUSE = "la casa se cuenta por las cúspides de tu carta natal"
WHY_RULE_PHASE = "8 fases de 45° del ángulo del Sol a la Luna, como en la revolución solar"
WHY_RULE_INGRESS = "la fecha de un cambio es el primer día en que el planeta progresado ya está en el signo nuevo"

# Fragmentos de frase (minúscula, sin punto) — para el test de tono
FRAGMENT_TABLES = ("SIGN_NEED", "SIGN_TONE", "ELEMENT_LOC", "ING_STAYS", "SLOW_PHRASE", "DAYS_AFTER", "SAME_DAY",
                   "PHASE_NAME", "PHASE_GEN", "PROG", "YOUR", "PAST_GO", "PAST_BACK", "PLANET_SIGN",
                   "WHY_RULE_DAY", "WHY_RULE_HOUSE", "WHY_RULE_PHASE", "WHY_RULE_INGRESS", "NOTIME_IF", "NOTIME_RULE")
