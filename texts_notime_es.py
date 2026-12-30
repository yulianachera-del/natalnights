"""Тексти карти без часу народження іспанською (етап 4 іспанської версії, частина 10, 27.12.2026).
Ключі — як у texts_notime і texts_notime_en. Звертання tú, нейтрально щодо роду; лапки «…»."""

BANNER = ("No se conoce tu hora exacta de nacimiento, así que aquí solo aparece lo que es igual a cualquier hora "
          "{span}. Los grados y los orbes de las líneas de posición corresponden a {mid}.")
SPAN_RANGE = "del {date} entre las {start} y las {end}"
SPAN_DAY = "del {date}"
SPAN_BEFORE = "del {date} antes de las {time}"
SPAN_AFTER = "del {date} después de las {time}"
MID_NOON = "el mediodía"
MID_AT = "las {time}"
MONTHS = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre",
          "noviembre", "diciembre"]

PLANETS_TITLE = "Planetas en signos"
PLANETS_NOTE = "Sin hora de nacimiento no se conocen las casas, así que aquí solo están los signos y los aspectos que se mantienen todo el día."

# --- en lugar del Ascendente
ASC_TITLE = "Ascendente: hace falta la hora de nacimiento"
ASC_TEXT = ("El Ascendente es el signo que salía por el este en el momento de tu nacimiento. Muestra cómo sales al "
            "encuentro del mundo. Desde él se cuentan también las casas, así que sin él no se puede ver en qué áreas "
            "de la vida actúa cada planeta. En un solo día salen por el este los doce signos, en promedio uno cada dos "
            "horas. Por eso el Ascendente no se puede calcular sin la hora de nacimiento, y cualquier suposición aquí "
            "sería inventada y no tu carta.")
ASC_STEP_LABEL = "Hora de nacimiento"
ASC_STEP = ("búscala en tu acta de nacimiento o en los registros del hospital, o pregunta a familiares mayores. "
            "Incluso «temprano en la mañana» o «después del almuerzo» ayuda. Cuando tengas la hora, escríbela en "
            "«✏️», y el Ascendente y las casas aparecerán en tu lectura.")

# --- un planeta que cambió de signo ese día
TWO_TITLE = "{name} {sign1} o {sign2}"
TWO_TEXT = ("Ese día {the_name} pasó de {from_sign} a {to_sign} a las {time}, hora local. Si naciste antes, tu "
            "{name} está {sign1}; si naciste después, está {sign2}. Por eso abajo están las dos descripciones. Quizá "
            "te reconozcas más en una de ellas, y eso también es una pista.")
IF_SIGN = "Si tu {name} está {sign}."
WHY_TWO = "{name}: el signo cambia de {from_sign} a {to_sign} a las {time}"
RULE_TWO = ("el signo del planeta es distinto al comienzo y al final del día; el momento del cambio sale de las "
            "posiciones de la biblioteca, con precisión de un minuto")
RULE_ASC = "el Ascendente y las casas se calculan a partir de la hora local de nacimiento; sin ella no los hay"

# un planeta lento: la nota habitual remite a su casa, y aquí no hay casas
GENERATIONAL_NOTE = ("Este planeta pasa mucho tiempo en un mismo signo, así que el signo describe más a tu generación "
                     "que a ti.")

# --- en lugar de las casas
HOUSES_TITLE = "Casas: hace falta la hora de nacimiento"
HOUSES_TEXT = ("Las casas muestran en qué áreas de la vida actúa cada planeta: el trabajo, el hogar, las relaciones, el "
               "dinero, la salud. Se cuentan desde el Ascendente, que recorre los doce signos en un día. Por eso, sin "
               "la hora de nacimiento, las casas no se pueden calcular. Los signos de los planetas, los elementos y los "
               "aspectos casi no dependen de la hora: los encontrarás en los pasos «Planetas en signos» y «Los "
               "aspectos más exactos».")
PLANETS_QUOTED = "«Planetas en signos»"
ASPECTS_QUOTED = "«Los aspectos más exactos»"
RULE_HOUSES = "las casas se cuentan desde el Ascendente, y este depende de la hora de nacimiento"

# --- «Bases de la carta»
BASE_NOTE = ("Sin hora de nacimiento aquí no están los rasgos que dependen de las casas y los ángulos de la carta: los "
             "planetas en los ángulos, el regente de la carta, las concentraciones en casas y los hemisferios.")
BASE_PHASE = ("Tampoco se pudo saber la fase lunar, porque cambió ese día a las {time}: antes era {before}, y después, "
              "{after}.")
PHASE_SHORT = ["la luna nueva", "una luna joven", "el cuarto creciente", "una luna gibosa", "la luna llena",
               "una luna recién pasada la llena", "el cuarto menguante", "una luna balsámica"]

# --- «Balance de los elementos», cuando el signo de un planeta depende de la hora
BALANCE_NOTE = ("Ese día {name} cambió de signo, así que los elementos también dependen de la hora. Aquí solo están "
                "las conclusiones que valen para los dos signos; las tarjetas de los elementos no se muestran, porque "
                "habría que elegir uno de los signos.")
