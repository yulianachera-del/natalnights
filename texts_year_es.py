"""«Año por meses» en español (28.12.2026, etapa 5, parte 8): los textos de year.py. Solo textos; es_year.py los junta.
Las tablas tienen las mismas claves y el mismo número de variantes que texts_year.py y texts_year_en.py (lo comprueba un
test), así que las tres lenguas eligen la misma variante en el mismo lugar. Fragmentos (minúscula, sin punto) — en
FRAGMENT_TABLES. Un par (ahora, pasado): el primero, para los meses desde la fecha elegida; el segundo, para los que ya
pasaron. Sobre quien lee — sin género (nada de «cansado/a», «dispuesto», «tranquilo»); la casa 7 — «otra persona».
"""

TITLE = "Año por meses"
OVERVIEW_LABEL = "Año y resumen"
LEAD = ("La revolución solar y los tránsitos en un solo resumen: lo más importante de cada mes del año, de un "
        "cumpleaños al siguiente.")
DAY_LABEL = "Año que incluye la fecha"
DAY_HELP = "El resumen abarca el año de un cumpleaños al siguiente: el que incluye esta fecha."
CITY_LABEL = "Ciudad del cumpleaños"
CITY_HELP = "Las casas de la revolución solar dependen del lugar donde pasas tu cumpleaños."
BUTTON = "Preparar el resumen del año"
SPINNER = "Calculando la revolución solar, los tránsitos, las estaciones de los planetas y los eclipses..."
EMPTY = (f"Elige una fecha y pulsa «{BUTTON}». El resumen abarca el año de un cumpleaños al siguiente y calcula por "
         "sí mismo la revolución solar y los tránsitos, así que no hace falta calcularlos por separado.")
INTRO = ("El año de un cumpleaños al siguiente, mes a mes: el acontecimiento principal, lo que sigue en marcha y lo que "
         "puedes hacer. Todas las fechas y los acontecimientos están calculados, y la interpretación se basa solo en "
         "ellos.")
STRIP_HINT = "Haz clic en un mes para ir a él."
PAST_SUMMARY = "Meses pasados ({n}): haz clic para abrirlos"
NOW_MARK = "ahora"
QUIET_MARK = "un mes más tranquilo"
PDF_TITLE = "Año por meses"
PERIOD = "De un cumpleaños al siguiente: {period}."
PDF_PAST = "El mes ya pasó: solo lo principal."
LOCK = ("Año por meses",
        "Lo más importante de cada mes, cómo se relaciona con el tema del año y qué puedes hacer: en el informe "
        "completo. Aquí ves las fechas y los nombres de los acontecimientos, y el mes actual está abierto entero como "
        "ejemplo.")
FREE_SAMPLE = ("Un ejemplo del resumen completo: el mes actual (sin los vínculos con la revolución solar, que está en "
               "el informe completo).")
NO_EVENTS = "Este mes no hay fechas exactas de tránsitos ni de eclipses."
CITY_OTHER_QUERY = "Ciudad para la revolución solar"
CITY_NOT_CHOSEN = ("Escribe el nombre de una ciudad. Mientras no elijas ninguna, el resumen se calcula para el lugar de "
                   "nacimiento.")
PLACE = "ciudad: {place}"

MONTHS = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre",
          "noviembre", "diciembre"]

# --- los puntos de la carta ------------------------------------------------------------------------------------------
NAME = {"Sun": "el Sol", "Moon": "la Luna", "Mercury": "Mercurio", "Venus": "Venus", "Mars": "Marte",
        "Jupiter": "Júpiter", "Saturn": "Saturno", "Uranus": "Urano", "Neptune": "Neptuno", "Pluto": "Plutón",
        "Ascendant": "el Ascendente", "Medium_Coeli": "el MC"}
NATAL = {"Sun": "tu Sol natal", "Moon": "tu Luna natal", "Mercury": "tu Mercurio natal",
         "Venus": "tu Venus natal", "Mars": "tu Marte natal", "Jupiter": "tu Júpiter natal",
         "Saturn": "tu Saturno natal", "Uranus": "tu Urano natal", "Neptune": "tu Neptuno natal",
         "Pluto": "tu Plutón natal", "Ascendant": "tu Ascendente", "Medium_Coeli": "tu MC"}
NATAL_MANY = "{names}"              # «tu Sol natal y tu Mercurio natal»: cada punto con su «tu … natal»
YOUR = {"Sun": "Tu Sol", "Moon": "Tu Luna", "Mercury": "Tu Mercurio", "Venus": "Tu Venus",
        "Mars": "Tu Marte", "Jupiter": "Tu Júpiter", "Saturn": "Tu Saturno", "Uranus": "Tu Urano",
        "Neptune": "Tu Neptuno", "Pluto": "Tu Plutón"}
ASPECT_TO = {"conjunction": "una conjunción con", "sextile": "un sextil con", "square": "una cuadratura con",
             "trine": "un trígono con", "opposition": "una oposición con"}
SOLAR_POINT_NAME = {"Ascendant": "el Ascendente", "Medium_Coeli": "el MC"}

# El Ascendente y el MC no tienen casa natal: en lugar de la casa, qué significan (frases enteras)
POINT_GIST = {"Ascendant": "El Ascendente describe tu primera reacción ante la gente y las circunstancias nuevas.",
              "Medium_Coeli": "El MC muestra tu meta profesional y cómo te ven en tu trabajo."}

# --- hechos (los planetas del cielo) -------------------------------------------------------------------------------
VERB = {   # (futuro, pasado); {again} — «otra vez » o nada
    "soft": ("apoyará {again}de forma exacta a {obj}", "apoyó {again}de forma exacta a {obj}"),
    "hard": ("estará {again}en tensión exacta con {obj}", "estuvo {again}en tensión exacta con {obj}"),
    "conj": ("pasará {again}exactamente sobre {obj}", "pasó {again}exactamente sobre {obj}"),
}
PAIR_OBJ = {"soft": "a ", "hard": "con ", "conj": "sobre "}      # antes del segundo punto de «…, y el 3 de marzo, …»
FACT = "El {d}, {Planet} {verb}."
FACT_AGAIN = "El {d}, {Planet} {verb}, como el {prev}."
FACT_PAIR = "El {d}, {Planet} {verb}, y el {d2}, {obj2}."
NEAR = ("El {d}, {Planet} estará muy cerca de formar {target}, pero retrocederá antes de que el aspecto llegue a ser "
        "exacto.",
        "El {d}, {Planet} estuvo muy cerca de formar {target}, pero retrocedió antes de que el aspecto llegara a ser "
        "exacto.")
NEAR_FAR = ("El {d}, {Planet} se acercará al máximo a formar {target}, pero el aspecto no llegará a ser exacto.",
            "El {d}, {Planet} se acercó al máximo a formar {target}, pero el aspecto no llegó a ser exacto.")
NEAR_CLOSE_ORB = 1.0     # grados: más cerca — «muy cerca»
NEAR_STATION = ("El {d}, {Planet} se detendrá en tu casa {h} y dará la vuelta. No llegará a formar {target}.",
                "El {d}, {Planet} se detuvo en tu casa {h} y dio la vuelta. No llegó a formar {target}.")
PREV = ("La ola anterior de este tipo fue el {prev}.", "La ola anterior de este tipo será el {prev}.")  # (pasó, por venir)
BOTH_FACT = ("El {d}, dos planetas formarán a la vez aspectos exactos con {point}.",
             "El {d}, dos planetas formaron a la vez aspectos exactos con {point}.")
STATE = {"soft": "en armonía con este punto", "hard": "en tensión con este punto", "conj": "justo al lado de este punto"}
BOTH_STATE = ("{P1} estará {s1}, y {P2}, {s2}.", "{P1} estuvo {s1}, y {P2}, {s2}.")   # {s2} — sin «con este punto»
BOTH_SAME = ("Tanto {P1} como {P2} estarán {s1}.", "Tanto {P1} como {P2} estuvieron {s1}.")
BOTH_PREV = "Para {Planet} no es la primera ola: la anterior {was} el {prev}."
WAS = ("fue", "será")                                          # (la ola anterior ya pasó, todavía por venir)
WHERE = "{Point} está en tu casa {h}, así que {area}."
WHERE_MANY = "{count} puntos están en tu casa {h}, así que {area}."
COUNT = {2: "Ambos", 3: "Los tres", 4: "Los cuatro"}
COUNT_OTHER = "Todos los"
LEADS = ["Por eso", "Como resultado,", "Esto significa que"]
RESULT_LINE = "{lead} {result}."

# --- vínculos con la revolución solar (solo de los datos) ------------------------------------------------------------
SOLAR_STATE = {"soft": "en armonía con", "hard": "en tensión con", "conj": "justo al lado de"}
LINK_SAME = ["Todo el año se mantiene el mismo vínculo: {SP} de la revolución solar también está {state} {inst}.",
             "Esto repite un vínculo del año: {SP} de la revolución solar también está {state} {inst}."]
LINK_SAME_END = ["En estos días la tendencia principal del año se ve con especial claridad.",
                 "Estos días refuerzan lo que promete el año.",
                 "Lo que la revolución solar promete para el año se nota más en estos días."]
LINK_MAX = 2
LINK_SUPPORT = ("También hay apoyo: {SP} de la revolución solar está en armonía con {inst} todo el año, así que la "
                "tensión de estos días es más fácil de llevar.")
LINK_SUPPORT_MORE = ("Además, {SP} de la revolución solar está en armonía con {inst} todo el año, y eso también da "
                     "fuerza.")
LINK_EASE = ("Este año {SP} de la revolución solar está en tensión con {inst}, así que este apoyo puede ayudar a "
             "aliviar la tensión del año.")
LINK_BOTH_HARD = ("Este año {subject} ya {be} en tensión con {SP} de la revolución solar, así que conviene guardar "
                  "más fuerzas de reserva que de costumbre.")
LINK_BOTH_SOFT = ("{SP} de la revolución solar también está en armonía con {inst} todo el año, así que el resultado de "
                  "estos días tiene posibilidades de durar.")
RULER = ["{Planet} rige tu año, así que estos días están muy ligados a la tarea principal del año.",
         "Además, {Planet} rige tu año, así que este acontecimiento pesa más que otros tránsitos del mes.",
         "{Planet} también rige tu año, así que conviene planear estas fechas con más cuidado."]
RULER_MAX = 3
TONE = "{Point} está en tu casa {h}, donde cae el Ascendente de la revolución solar, así que {note}."

# --- un mes tranquilo -------------------------------------------------------------------------------------------------
QUIET = ("En {mon} no empieza ningún tránsito largo nuevo, y {exact}. Por eso el mes puede pasar con más calma, sin "
         "giros bruscos.",
         "En {mon} no empezó ningún tránsito largo nuevo, y {exact_past}. Por eso el mes pudo pasar con más calma, sin "
         "giros bruscos.")
QUIET_EXACT = {0: ("no hay fechas exactas de los planetas lentos", "no hubo fechas exactas de los planetas lentos")}

# --- el fondo: el Sol por tus casas ------------------------------------------------------------------------------------
SUN_ALL = ("Todo el mes el Sol recorre tu casa {h}, así que pasan a primer plano {x}.",
           "Todo el mes el Sol recorrió tu casa {h}, así que pasaron a primer plano {x}.")
SUN_FROM = ("Desde el {d}, el Sol recorrerá tu casa {h}, así que pasarán a primer plano {x}.",
            "Desde el {d}, el Sol recorrió tu casa {h}, así que pasaron a primer plano {x}.")
SUN_NOW = "Desde el {d}, el Sol recorre tu casa {h}, así que pasan a primer plano {x}."
SUN_TONE = "Es también la casa donde cae el Ascendente de la revolución solar: {note}."

# --- eclipses (biblioteca) -------------------------------------------------------------------------------------------
ECL_TYPE = {"solar": {"total": "total", "annular": "anular", "partial": "parcial", "annular-total": "híbrido",
                      "hybrid": "híbrido"},
            "lunar": {"total": "total", "partial": "parcial", "penumbral": "penumbral"}}
ECL_FACT = ("El {d} habrá {name}.", "El {d} hubo {name}.")
ECL_KIND = {"solar": "solar", "lunar": "lunar"}
ECL_WHERE = ("Cae en tu casa {h}{near}, así que {area}.", "Cayó en tu casa {h}{near}, así que {area}.")
ECL_NEAR = ", cerca de {inst}"
ECL_NEAR_NOTIME = ("Ocurre cerca de {inst}.", "Ocurrió cerca de {inst}.")
ECL_MEANS = {"solar": ["Los eclipses solares a menudo abren una etapa nueva.",
                       "Un eclipse solar es un momento propicio para empezar algo nuevo."],
             "lunar": ["Los eclipses lunares a menudo cierran lo que ya empezó.",
                       "Un eclipse lunar suele mostrar lo que ya maduró y lo que ya no hace falta."]}
ECL_RESULT = {"solar": [("algo nuevo que empieces alrededor de esta fecha tiene posibilidades de echar raíces",
                         "algo nuevo empezado alrededor de esa fecha tuvo posibilidades de echar raíces"),
                        ("conviene notar qué pide un nuevo comienzo, sin apresurar el primer paso",
                         "convenía notar qué pedía un nuevo comienzo, sin apresurar el primer paso")],
              "lunar": [("se ve con claridad qué vale la pena terminar o soltar",
                         "se vio con claridad qué valía la pena terminar o soltar"),
                        ("es más fácil hacer balance y reconocer con honestidad lo que ya no funciona",
                         "fue más fácil hacer balance y reconocer con honestidad lo que ya no funcionaba")]}
ECL_NEAR_ORB = 3.0
ECL_STEP = {"solar": "anota una cosa que quieras empezar en los próximos meses y da el primer paso en la semana "
                     "siguiente al eclipse",
            "lunar": "haz una lista de lo que ya cumplió su ciclo entre lo que empezaste, y termina una de esas cosas"}
ECL_STEP_LABEL = "Eclipse del {d}"

# --- las listas en «Completo» ------------------------------------------------------------------------------------------
ALSO = "También este mes: {items}."
ALSO_AGAIN = "{d}: {title}, otra vez"
ALSO_NEAR = "{d}: {title}, máximo acercamiento"
ALSO_EXACT = "{d}: {title}"
ALSO_START = "{d}: empieza {title}"
ALSO_END = "{d}: termina {title}"
ALSO_STATION = {"SR": "{d}: {planet} se vuelve retrógrado (tu casa {h})",
                "SD": "{d}: {planet} vuelve al movimiento directo (tu casa {h})"}
ALSO_ECLIPSE = "{d}: eclipse {kind} {type} (tu casa {h})"
CONTINUE = "Sigue en marcha: {items}."
POINTER = "A principios del mes que viene, el {d}: {title}."
LINKS_TEXT = ("Encontrarás cada tránsito en detalle en el paso «Tu año · tránsitos», y el tema del año, en el paso "
              "«Revolución solar».")
LINKS_TEXT_FREE = "Encontrarás cada tránsito en detalle en el paso «Tu año · tránsitos»."
LINK_TRANSITS = "«Tu año · tránsitos»"
LINK_SOLAR = "«Revolución solar»"

# --- «Qué puedes hacer:» ---------------------------------------------------------------------------------------------
STEP_LABEL = "Alrededor del {d}"
SUN_STEP_LABEL = "Mientras el Sol está en tu casa {h}"

# --- «¿Por qué?» -----------------------------------------------------------------------------------------------------
WHY_ECLIPSE = "Eclipse {kind} ({type}, biblioteca): {when}, {pos}"
WHY_HOUSE = ", tu casa {h}"
WHY_SOLAR = "{SP} de la revolución solar → {point}: {aspect}, orbe {orb}"
WHY_RULER = "Regente del año: {planet} (rige el signo del Ascendente de la revolución solar)"
WHY_STATION = "{planet}: movimiento {motion} desde el {when}, {pos}"
WHY_DIRECT, WHY_RETRO = "directo", "retrógrado"
WHY_COMPUTER_TIME = "{date}, {time}, hora de tu computadora"
WHY_SUN_RULE = "el Sol en el cielo: al mediodía UTC de cada día, según las cúspides de tu carta"
WHY_MAIN_RULE = ("lo principal es el acontecimiento de más peso del mes: las fechas exactas de los planetas lentos y "
                 "los tránsitos al Sol, la Luna, el Ascendente, el MC y el regente de la carta{solar} van primero; una "
                 "ola repetida, después")
WHY_MAIN_SOLAR = ", además de los vínculos con la revolución solar,"
HEADLINE_ECLIPSE = "{d} · eclipse {kind}"
EVENT_ECLIPSE = "{d} · eclipse {kind} {type}"

NO_TIME_NOTE = ("Sin hora de nacimiento, el resumen se basa solo en los tránsitos, sin la revolución solar: sin la hora "
                "no se puede calcular.")

RESULT = {   # [planeta del cielo][naturaleza] → [(ahora, pasado)]: la conclusión tras «Por eso / Como resultado, / …»
    "Jupiter": {
        "soft": [("es más fácil aprovechar una oportunidad que te ofrecen otras personas",
                  "fue más fácil aprovechar una oportunidad que te ofrecían otras personas"),
                 ("un plan más audaz tiene más posibilidades de cumplirse",
                  "un plan más audaz tuvo más posibilidades de cumplirse"),
                 ("una petición de ayuda o de una oportunidad nueva recibe respuesta positiva más a menudo",
                  "una petición de ayuda o de una oportunidad nueva recibió respuesta positiva más a menudo"),
                 ("es más fácil creer en ti y mostrar lo que sabes hacer",
                  "fue más fácil creer en ti y mostrar lo que sabías hacer")],
        "conj": [("dan ganas de ir más allá de tus límites habituales y abarcar más",
                  "daban ganas de ir más allá de tus límites habituales y abarcar más"),
                 ("las oportunidades nuevas se ven mejor si no las rechazas de entrada",
                  "las oportunidades nuevas se veían mejor si no las rechazabas de entrada"),
                 ("quieres más, y conviene medir cuánto puedes abarcar de verdad",
                  "querías más, y convenía medir cuánto podías abarcar de verdad"),
                 ("un proyecto conocido puede crecer a otra escala", "un proyecto conocido pudo crecer a otra escala")],
        "hard": [("es fácil aceptar más de lo que permiten tu tiempo y tus fuerzas",
                  "fue fácil aceptar más de lo que permitían tu tiempo y tus fuerzas"),
                 ("conviene comprobar las promesas, las tuyas y las ajenas, con números",
                  "convenía comprobar las promesas, las tuyas y las ajenas, con números"),
                 ("el optimismo puede adelantarse a tus recursos, y ayuda dejar un margen",
                  "el optimismo pudo adelantarse a tus recursos, y ayudaba dejar un margen"),
                 ("las ganas de hacerlo todo a la vez pueden dispersar tu energía",
                  "las ganas de hacerlo todo a la vez pudieron dispersar tu energía")]},
    "Saturn": {
        "soft": [("los proyectos pensados a meses, y no a días, salen especialmente bien",
                  "los proyectos pensados a meses, y no a días, salieron especialmente bien"),
                 ("los acuerdos de estas semanas pueden resultar confiables",
                  "los acuerdos de esas semanas pudieron resultar confiables"),
                 ("los pasos pequeños y regulares dan un resultado en el que puedes apoyarte",
                  "los pasos pequeños y regulares dieron un resultado en el que podías apoyarte"),
                 ("es más fácil poner orden en tus asuntos y terminar lo empezado",
                  "fue más fácil poner orden en tus asuntos y terminar lo empezado")],
        "conj": [("toca tomarte más en serio las obligaciones y los plazos",
                  "tocó tomarte más en serio las obligaciones y los plazos"),
                 ("lo que se sostiene solo por costumbre puede pedir una revisión",
                  "lo que se sostenía solo por costumbre pudo pedir una revisión"),
                 ("crece la responsabilidad, pero también la solidez del resultado",
                  "creció la responsabilidad, pero también la solidez del resultado"),
                 ("conviene revisar con honestidad cuáles de tus promesas están a tu alcance",
                  "convenía revisar con honestidad cuáles de tus promesas estaban a tu alcance")],
        "hard": [("las cosas pueden avanzar más despacio de lo que quisieras y pedir paciencia",
                  "las cosas pudieron avanzar más despacio de lo que querías y pedir paciencia"),
                 ("se ve dónde falta apoyo o un plan", "se vio dónde faltaba apoyo o un plan"),
                 ("los límites te ayudan a ver lo que de verdad importa",
                  "los límites te ayudaron a ver lo que de verdad importaba"),
                 ("el cansancio se acumula más rápido, y conviene planear el descanso con tiempo",
                  "el cansancio se acumulaba más rápido, y convenía planear el descanso con tiempo")]},
    "Uranus": {
        "soft": [("es más fácil cambiar una rutina conocida sin pérdidas innecesarias",
                  "fue más fácil cambiar una rutina conocida sin pérdidas innecesarias"),
                 ("una idea o un encuentro inesperado puede abrir un camino nuevo",
                  "una idea o un encuentro inesperado pudo abrir un camino nuevo"),
                 ("probar algo nuevo es más fácil, y arraiga rápido",
                  "probar algo nuevo fue más fácil, y arraigó rápido"),
                 ("tienes más libertad y puedes dirigirla hacia lo que hace tiempo quieres cambiar",
                  "tuviste más libertad y pudiste dirigirla hacia lo que hacía tiempo querías cambiar")],
        "conj": [("son posibles cambios de planes repentinos y un fuerte deseo de libertad",
                  "fueron posibles cambios de planes repentinos y un fuerte deseo de libertad"),
                 ("tu forma de vida habitual puede cambiar de pronto",
                  "tu forma de vida habitual pudo cambiar de pronto"),
                 ("los marcos de siempre se quedan estrechos, y dan ganas de probar otra manera",
                  "los marcos de siempre se quedaban estrechos, y daban ganas de probar otra manera"),
                 ("las decisiones pueden llegar de improviso, y conviene anotarlas",
                  "las decisiones podían llegar de improviso, y convenía anotarlas")],
        "hard": [("los planes pueden cambiar en el último momento, y un plan de reserva es útil",
                  "los planes podían cambiar en el último momento, y un plan de reserva era útil"),
                 ("dan ganas de cambiarlo todo de golpe, aunque a menudo basta con cambiar una cosa",
                  "daban ganas de cambiarlo todo de golpe, aunque a menudo bastaba con cambiar una cosa"),
                 ("la tensión nerviosa es más alta de lo habitual y necesita una salida",
                  "la tensión nerviosa era más alta de lo habitual y necesitaba una salida"),
                 ("las sorpresas piden flexibilidad, no decisiones apresuradas",
                  "las sorpresas pedían flexibilidad, no decisiones apresuradas")]},
    "Neptune": {
        "soft": [("es más fácil confiar en tu intuición y ver lo que compartes con otras personas",
                  "fue más fácil confiar en tu intuición y ver lo que compartías con otras personas"),
                 ("la imaginación y la compasión se vuelven un apoyo notable",
                  "la imaginación y la compasión se volvieron un apoyo notable"),
                 ("las ideas creativas llegan con más facilidad de lo habitual",
                  "las ideas creativas llegaron con más facilidad de lo habitual"),
                 ("es más fácil perdonar y soltar un viejo resentimiento",
                  "fue más fácil perdonar y soltar un viejo resentimiento")],
        "conj": [("los límites se difuminan, y es importante preguntar en lugar de adivinar",
                  "los límites se difuminaban, y era importante preguntar en lugar de adivinar"),
                 ("hay más sueños e inspiración, pero también más cansancio si no descansas",
                  "hubo más sueños e inspiración, pero también más cansancio sin descanso"),
                 ("tu sensibilidad crece, y el silencio y el descanso hacen falta más a menudo",
                  "tu sensibilidad creció, y el silencio y el descanso hicieron falta más a menudo"),
                 ("es fácil idealizar a personas o planes, y ayuda tener los hechos a la vista",
                  "fue fácil idealizar a personas o planes, y ayudaba tener los hechos a la vista")],
        "hard": [("es fácil tomar lo que deseas por real, y conviene contrastar las decisiones con los hechos",
                  "fue fácil tomar lo que deseabas por real, y convenía contrastar las decisiones con los hechos"),
                 ("puedes tener menos fuerzas de lo habitual, y vale la pena cuidarlas",
                  "pudiste tener menos fuerzas de lo habitual, y valía la pena cuidarlas"),
                 ("las cosas se vuelven más confusas, y es mejor confirmar por escrito lo importante",
                  "las cosas se volvieron más confusas, y era mejor confirmar por escrito lo importante"),
                 ("es posible una decepción donde esperabas más",
                  "fue posible una decepción donde esperabas más")]},
    "Pluto": {
        "soft": [("tienes fuerza para cambiar lo que hace tiempo te estorba",
                  "tuviste fuerza para cambiar lo que hacía tiempo te estorbaba"),
                 ("una conversación o una decisión profunda puede cambiar la situación para bien",
                  "una conversación o una decisión profunda pudo cambiar la situación para bien"),
                 ("es más fácil llegar al fondo de las cosas y deshacerte de lo que sobra",
                  "fue más fácil llegar al fondo de las cosas y deshacerte de lo que sobraba"),
                 ("tu fuerza interior crece, y puedes ponerla en algo importante",
                  "tu fuerza interior creció, y pudiste ponerla en algo importante")],
        "conj": [("lo viejo se va, y queda espacio para lo nuevo", "lo viejo se fue, y quedó espacio para lo nuevo"),
                 ("se produce una renovación interior, aunque no siempre es fácil",
                  "se produjo una renovación interior, aunque no siempre fue fácil"),
                 ("lo esencial gana importancia, y lo secundario pierde peso",
                  "lo esencial ganó importancia, y lo secundario perdió peso"),
                 ("algo profundo está cambiando, y estos cambios necesitan tiempo",
                  "algo profundo estaba cambiando, y esos cambios necesitaban tiempo")],
        "hard": [("es más fácil decidir de una vez por todas dónde ya no cedes",
                  "fue más fácil decidir de una vez por todas dónde ya no cedías"),
                 ("es posible una presión externa, y es importante no renunciar a lo que más te importa",
                  "fue posible una presión externa, y era importante no renunciar a lo que más te importaba"),
                 ("la lucha por la influencia gasta energía, y conviene elegir por qué luchar de verdad",
                  "la lucha por la influencia gastaba energía, y convenía elegir por qué luchar de verdad"),
                 ("los viejos miedos pueden hacerse notar, y es más fácil mirarlos con calma",
                  "los viejos miedos pudieron hacerse notar, y era más fácil mirarlos con calma")]},
    "Mars": {
        "soft": [("es más fácil ponerte manos a la obra y llegar hasta el final",
                  "fue más fácil ponerte manos a la obra y llegar hasta el final"),
                 ("la determinación ayuda en lugar de estorbar", "la determinación ayudó en lugar de estorbar"),
                 ("tienes energía para lo que sueles posponer", "tuviste energía para lo que sueles posponer"),
                 ("tu iniciativa encuentra eco en la gente", "tu iniciativa encontró eco en la gente")],
        "conj": [("tu energía sube y necesita una tarea clara", "tu energía subió y necesitaba una tarea clara"),
                 ("se te ve más y actúas con más decisión que de costumbre",
                  "se te veía más y actuabas con más decisión que de costumbre"),
                 ("dan ganas de actuar enseguida, y ayuda tener un plan",
                  "daban ganas de actuar enseguida, y ayudaba tener un plan"),
                 ("tu empuje es alto y conviene dirigirlo a un solo proyecto",
                  "tu empuje era alto y convenía dirigirlo a un solo proyecto")],
        "hard": [("la prisa se convierte fácilmente en discusiones, y las decisiones importantes conviene consultarlas "
                  "con la almohada",
                  "la prisa se convertía fácilmente en discusiones, y las decisiones importantes convenía consultarlas "
                  "con la almohada"),
                 ("la irritación aparece por pequeñeces y necesita salir en movimiento",
                  "la irritación aparecía por pequeñeces y necesitaba salir en movimiento"),
                 ("la impaciencia te empuja, mientras que la tarea pide cuidado",
                  "la impaciencia te empujaba, mientras que la tarea pedía cuidado"),
                 ("una discusión puede encenderse rápido, y es mejor hacer una pausa antes",
                  "una discusión podía encenderse rápido, y era mejor hacer una pausa antes")]},
}

MIX = {   # dos planetas al mismo punto en una semana: la conclusión según sus naturalezas
    ("hard", "soft"): [("es posible una discusión, aunque un acuerdo tranquilo en estos días puede sostenerse bien",
                        "fue posible una discusión, aunque un acuerdo tranquilo en esos días pudo sostenerse bien"),
                       ("la tensión y el apoyo llegan a la vez, y la prisa hace más daño que la paciencia",
                        "la tensión y el apoyo llegaron a la vez, y la prisa hacía más daño que la paciencia"),
                       ("una cuestión difícil puede resolverse si no la decides en caliente",
                        "una cuestión difícil pudo resolverse si no la decidías en caliente")],
    ("soft", "soft"): [("el apoyo es doble, y lo planeado sale con más facilidad",
                        "el apoyo fue doble, y lo planeado salió con más facilidad"),
                       ("estos días son buenos para un paso importante", "esos días fueron buenos para un paso importante"),
                       ("las personas y las circunstancias te salen al encuentro con más facilidad",
                        "las personas y las circunstancias te salieron al encuentro con más facilidad")],
    ("hard", "hard"): [("la carga es mayor, y conviene planear estos días con margen",
                        "la carga fue mayor, y convenía planear esos días con margen"),
                       ("hay más presión de lo habitual, y es importante no cargar con todo",
                        "hubo más presión de lo habitual, y era importante no cargar con todo"),
                       ("es mejor dejar las decisiones para un día más tranquilo",
                        "era mejor dejar las decisiones para un día más tranquilo")],
}

HOUSE_AREA = {   # tras «así que»: dónde exactamente en la vida (varias formas, para que una casa no suene siempre igual)
    1: ["se trata de cómo te presentas y de cómo te sientes",
        "se nota sobre todo en tu iniciativa y en tu manera de actuar",
        "se trata de tu bienestar y de tus planes personales"],
    2: ["se trata de tu propio dinero, tus ingresos y tus cosas", "se nota sobre todo en cuánto ganas y gastas",
        "se trata de tu autoestima y de cuánto valoras tu trabajo"],
    3: ["se trata de conversaciones, estudios y viajes cortos",
        "se nota sobre todo en los mensajes, los acuerdos y el trato con vecinos o hermanos",
        "se trata de cómo aprendes e intercambias noticias"],
    4: ["se trata del hogar, la familia y la vida diaria",
        "se nota sobre todo en los asuntos de la casa y el trato con tus parientes",
        "se trata de tu sensación de apoyo y de tu vivienda"],
    5: ["se trata de la creatividad, los pasatiempos y la alegría",
        "se nota sobre todo en el romance, los pasatiempos y el tiempo para ti",
        "se trata de lo que te da placer"],
    6: ["se trata del trabajo diario, la rutina y la salud",
        "se nota sobre todo en tus obligaciones de trabajo y tus hábitos",
        "se trata de tu horario diario y de cómo cuidas tu cuerpo"],
    7: ["se trata de las relaciones uno a uno y de la colaboración",
        "se nota sobre todo en los acuerdos con otra persona o con alguien del trabajo",
        "se trata de las personas con quienes haces las cosas"],
    8: ["se trata de la confianza y del dinero que compartes con alguien",
        "se nota sobre todo en papeles, cuentas y acuerdos pospuestos hace tiempo",
        "se trata de la cercanía y de las conversaciones que piden franqueza"],
    9: ["se trata de los estudios, los viajes y tus ideas sobre el mundo",
        "se nota sobre todo en los planes lejanos y las experiencias nuevas",
        "se trata de aquello en lo que crees y de lo que quieres aprender"],
    10: ["se trata del trabajo, la reputación y las metas profesionales",
         "se nota sobre todo en tu carrera y en cómo te ven los demás",
         "se trata de tu meta y de los resultados de tu trabajo"],
    11: ["se trata de amistades, personas afines y planes de futuro",
         "se nota sobre todo en proyectos compartidos con amistades o colegas",
         "se trata de tus esperanzas y de las personas que las comparten"],
    12: ["se trata del descanso, la soledad y la calma interior", "se nota sobre todo en lo que pasa entre bastidores",
         "se trata del tiempo para recuperarte y de las ocupaciones tranquilas"],
}

TONE_NOTE = {   # la casa del Ascendente de la revolución solar: qué pesa más este año (tras «así que»)
    1: "este año van primero los planes personales y el bienestar",
    2: "este año los ingresos piden más atención",
    3: "este año las conversaciones y los estudios ocupan más espacio",
    4: "este año el hogar y la familia necesitan más de tu participación",
    5: "este año la creatividad y la alegría importan más de lo habitual",
    6: "este año la rutina y los hábitos de trabajo deciden mucho",
    7: "este año las relaciones y la colaboración están en el centro de la atención",
    8: "este año el dinero compartido y la confianza piden franqueza",
    9: "este año los estudios y los viajes abren más posibilidades",
    10: "este año la carrera y la reputación están a la vista",
    11: "este año las amistades y los planes compartidos cuentan mucho",
    12: "este año el descanso y el silencio hacen falta más a menudo",
}

SUN_FOCUS = {   # el Sol en una casa: qué pasa a primer plano (en plural)
    1: "tus planes personales y tu bienestar", 2: "tus propios ingresos y gastos",
    3: "las conversaciones, los estudios y los viajes cortos", 4: "el hogar, la familia y la vida diaria",
    5: "la creatividad, los pasatiempos y el ocio", 6: "el trabajo diario, la rutina y la salud",
    7: "la colaboración y los proyectos compartidos", 8: "el dinero compartido, los papeles y la confianza",
    9: "los estudios, los viajes y las ideas nuevas", 10: "el trabajo, las metas y la reputación",
    11: "las amistades, las personas afines y los planes de futuro", 12: "el descanso, el silencio y el balance",
}

SUN_STEP = {   # un consejo para el tiempo en que el Sol está en una casa
    1: "reserva media hora al día para lo que cuida tu bienestar: un paseo, el sueño o el ejercicio",
    2: "repasa los gastos del mes pasado y elige una partida que podrías recortar",
    3: "apúntate a un curso corto o lee el libro que vienes posponiendo",
    4: "ordena un rincón de tu casa, el que hace tiempo te molesta",
    5: "reserva una tarde a la semana solo para un pasatiempo o un encuentro agradable",
    6: "elige un hábito útil y repítelo cada día durante dos semanas",
    7: "acuerda con otra persona o con alguien del trabajo una tarea en común y quién hace qué",
    8: "haz una lista de las cuentas y los papeles que piden atención y cierra el primer punto",
    9: "planea el viaje o el curso en el que piensas hace tiempo y averigua el precio o las fechas",
    10: "anota una meta profesional para los próximos seis meses y el primer paso hacia ella",
    11: "escribe a una amistad o a alguien afín con quien no hablas desde hace tiempo y propón verse",
    12: "reserva una tarde a la semana sin tareas ni pantallas para descansar",
}

STEP = {   # [casa natal del punto][naturaleza] → dos consejos (el Ascendente cuenta como casa 1, el MC como casa 10)
    1: {"soft": ["toma un proyecto pequeño en tu nombre y muestra el resultado",
                 "pide lo que hace tiempo quieres, directamente y sin excusas"],
        "conj": ["cambia una cosa en tu manera de empezar proyectos o conversaciones",
                 "anota lo que quieres para ti y da el primer paso"],
        "hard": ["cuando alguien te presione, responde al día siguiente y no en el momento",
                 "nombra un límite que ya no quieres cruzar y mantenlo"]},
    2: {"soft": ["pide un pago justo por el trabajo que haces bien",
                 "aparta una pequeña suma y decide para qué la ahorras"],
        "conj": ["haz una lista de tus fuentes de ingresos y piensa cuál podrías reforzar",
                 "decide qué vale la pena comprar para que dure y a qué renunciar"],
        "hard": ["no compres nada caro sin comparar al menos tres opciones",
                 "fija una cantidad que este mes no vas a gastar de ninguna manera, y respétala"]},
    3: {"soft": ["escribe la carta o el mensaje que vienes posponiendo",
                 "apúntate a una clase que te ayude en el trabajo o en la vida"],
        "conj": ["comprueba que todos los acuerdos importantes estén por escrito",
                 "elige un tema que quieras entender y lee un poco sobre él cada día"],
        "hard": ["relee los mensajes importantes antes de enviarlos",
                 "antes de una conversación que podría acabar en discusión, anota tus tres ideas principales"]},
    4: {"soft": ["invita a tu familia a una cena o a un paseo en común",
                 "haz un cambio en casa que la vuelva más acogedora"],
        "conj": ["resuelve una cuestión doméstica que todos vienen posponiendo",
                 "habla con tu familia de los planes que tienen que ver con la vivienda"],
        "hard": ["antes de discutir en casa, date una hora para calmarte",
                 "reparte por escrito las tareas de la casa, para no cargar con todo"]},
    5: {"soft": ["empieza el proyecto creativo o el pasatiempo que hace tiempo quieres probar",
                 "planea una cita o un encuentro que te alegre"],
        "conj": ["dedica un día libre entero a lo que te da alegría",
                 "enséñale a alguien tu trabajo creativo, aunque no esté terminado"],
        "hard": ["no le prometas a nadie más tiempo del que tienes, aunque sea para algo agradable",
                 "si la alegría se ha vuelto una obligación, cambia durante una semana la forma de tu pasatiempo"]},
    6: {"soft": ["ocúpate de la tarea de trabajo que vienes posponiendo",
                 "pide la cita para el chequeo médico que hace tiempo planeas"],
        "conj": ["reorganiza tu rutina diaria para que tenga tiempo para moverte",
                 "quita de tu jornada una cosa que ocupa tiempo y no aporta nada"],
        "hard": ["no aceptes tareas extra hasta terminar las de ahora",
                 "planea el día con margen y haz una pausa cada hora"]},
    7: {"soft": ["propón a otra persona o a alguien del trabajo un proyecto común que beneficie a ambas partes",
                 "agradece a la persona con quien trabajas o vives una cosa concreta"],
        "conj": ["habla con otra persona o con alguien del trabajo de lo que cada parte espera de la colaboración",
                 "revisa las condiciones de un proyecto común y anota qué debería cambiar"],
        "hard": ["en una discusión, primero repite con tus palabras la postura de la otra persona y luego da la tuya",
                 "no firmes acuerdos conjuntos con prisa: tómate un día para pensarlo"]},
    8: {"soft": ["cierra un asunto económico pendiente o pon en orden tus papeles",
                 "habla con franqueza con alguien cercano de lo que te importa"],
        "conj": ["haz una lista de tus gastos o compromisos compartidos y revisa qué ha cambiado",
                 "decide de qué hábito o cosa vieja puedes desprenderte ya"],
        "hard": ["deja las decisiones sobre el dinero compartido hasta tener todos los datos",
                 "si se acerca una conversación sobre dinero o confianza, empieza por los puntos de acuerdo"]},
    9: {"soft": ["inscríbete en el curso o en el viaje en el que piensas hace tiempo",
                 "habla con alguien que sepa más que tú de algo que te interesa"],
        "conj": ["elige un campo nuevo para estudiar y resérvale una hora a la semana",
                 "revisa tus viejas creencias y anota cuáles ya no encajan con la realidad"],
        "hard": ["revisa tus documentos y billetes con tiempo antes de un viaje",
                 "no discutas de ideas si el objetivo de la conversación es llegar a un acuerdo"]},
    10: {"soft": ["muestra a las personas de quienes depende tu trabajo un resultado del que te enorgulleces",
                  "envía el currículum, la solicitud o la propuesta que llevas tiempo preparando"],
         "conj": ["anota la meta profesional que quieres alcanzar en un año y el primer paso",
                  "toma una tarea que muestre de qué eres capaz"],
         "hard": ["no prometas en el trabajo más de lo que puedes entregar a tiempo",
                  "antes de una conversación de trabajo importante, prepara hechos y cifras"]},
    11: {"soft": ["propón un proyecto común a tus amistades o a personas afines",
                  "únete a un grupo o una comunidad cercana a tus intereses"],
         "conj": ["revisa tus planes para el año y tacha los que ya no son tuyos",
                  "queda con alguien que comparta tus metas"],
         "hard": ["no aceptes planes en grupo que no te gustan solo por acompañar",
                  "si hay tensión en un grupo, habla del asunto y no de las personas"]},
    12: {"soft": ["planea un día de descanso sin tareas ni mensajes",
                  "ayuda a alguien en silencio, sin esperar agradecimiento"],
         "conj": ["anota por la noche los pensamientos que no te dejan dormir",
                  "reserva un rato a solas para pensar en lo que te importa ahora"],
         "hard": ["acuéstate a tu hora y no dejes el descanso para después",
                  "si la ansiedad no se va, habla con alguien de confianza"]},
}

FRAGMENT_TABLES = ("RESULT", "MIX", "HOUSE_AREA", "TONE_NOTE", "SUN_FOCUS", "SUN_STEP", "STEP", "ECL_RESULT",
                   "ECL_STEP", "NATAL", "ASPECT_TO", "STATE", "SOLAR_STATE", "ECL_TYPE", "ECL_KIND", "QUIET_EXACT",
                   "SOLAR_POINT_NAME", "VERB", "NEAR", "NEAR_STATION", "ECL_NEAR", "COUNT", "LEADS", "PREV",
                   "NEAR_FAR", "BOTH_SAME", "ECL_WHERE", "LINK_SAME_END", "PAIR_OBJ", "WAS")
