"""«Balance de los elementos» іспанською (етап 4 іспанської версії, частина 3, 26.12.2026).

Ті самі частини, що в українському розділі (interpret.balance_items і texts_core) і в англійському (texts_balance_en):
що таке кожна стихія, які планети в ній стоять, що означає багато, помірно чи мало; активні й сприйнятливі стихії;
хрести. Ключі — українські («вогонь»…, «кардинальний»…), тож es_balance бере ті самі числа й пороги. Нейтральна
латиноамериканська іспанська, «tú», без прикметників роду про того, хто читає. Підписи карток — наприкінці.
"""

TITLE = "Balance de los elementos"
INTRO = ("Cada signo pertenece a uno de los cuatro elementos. Cuántos de tus diez planetas están en los signos de cada "
         "elemento muestra qué tipo de energía te sale de forma natural y cuál conviene sumar a propósito. El "
         "equilibrio perfecto no existe: un elemento fuerte le da color a tu carácter, y uno ausente señala lo que "
         "vale la pena alimentar.")

ELEMENT_NAME = {"вогонь": "Fuego", "земля": "Tierra", "повітря": "Aire", "вода": "Agua"}
ITEM_TITLE = "{E}: {n} de 10"

# Qué es el elemento — la primera frase de su punto
ELEMENT_ROLE = {
    "вогонь": "El fuego es impulso y ganas de actuar: da el valor para empezar, la alegría del movimiento y la fe en "
              "que las cosas van a salir bien.",
    "земля": "La tierra es apoyo en lo tangible: el cuerpo, el dinero, la rutina y un trabajo cuyos resultados se "
             "pueden ver y tocar.",
    "повітря": "El aire es pensamiento y conexión: la conversación, el aprendizaje, el intercambio de ideas y la "
               "capacidad de mirar una situación desde afuera.",
    "вода": "El agua es sentimiento: la empatía, la intuición, la memoria del corazón y la necesidad de cercanía y de "
            "seguridad emocional.",
}
PLANETS_ONE = "Aquí está uno de tus planetas: {planets}."
PLANETS_MANY = "Tus planetas aquí: {planets}."
NO_PLANETS = "No tienes planetas en los signos de este elemento."

# 4 planetas o más
ELEMENT_STRONG = {
    "вогонь": "Mucho fuego: entusiasmo, valentía y necesidad de actuar. Necesitas proyectos que te enciendan, y "
              "también tiempo para recuperar fuerzas.",
    "земля": "Mucha tierra: sentido práctico, aguante y apoyo en lo tangible. Lo que más te llena es un trabajo "
             "donde se ve el resultado.",
    "повітря": "Mucho aire: mente rápida, sociabilidad y necesidad de ideas. Los pensamientos despegan con facilidad, "
               "así que ayuda volver de vez en cuando al cuerpo y a lo que sientes.",
    "вода": "Mucha agua: sensibilidad, intuición y sentimientos profundos. Necesitas un lugar y un tiempo donde lo que "
            "sientes pueda fluir con libertad.",
}
STRONG_STEP = {
    "вогонь": "En la práctica: planea pausas entre tareas y termina al menos una idea que ya empezaste antes de tomar "
              "una nueva.",
    "земля": "En la práctica: deja en tu semana un espacio para algo no planeado: un camino nuevo, un encuentro "
             "inesperado, un juego.",
    "повітря": "En la práctica: haz cada día algo con las manos o con el cuerpo, como caminar, cocinar o hacer "
               "deporte, para que los pensamientos tengan dónde asentarse.",
    "вода": "En la práctica: después de lugares llenos de gente, date tiempo en silencio, y pon en palabras lo que "
            "sientes: así pesa menos.",
}
# 2–3 planetas
ELEMENT_MID = {
    "вогонь": "Tienes fuego con moderación: suficiente impulso para empezar cosas y sentir inspiración, y rara vez "
              "se vuelve prisa.",
    "земля": "Tienes tierra con moderación: puedes ocuparte de los asuntos prácticos sin que la rutina "
             "te atrape.",
    "повітря": "Tienes aire con moderación: intercambias ideas con facilidad sin perderte en reflexiones sin fin.",
    "вода": "Tienes agua con moderación: percibes el ánimo de los demás y tus propios sentimientos sin ahogarte en "
            "ellos.",
}
# 0–1 planetas
ELEMENT_WEAK = {
    "вогонь": "En tu carta escasea: el impulso y la confianza en ti pueden necesitar apoyo; ayudan el movimiento, la "
              "creatividad y las personas que te inspiran.",
    "земля": "En tu carta escasea: la rutina, el dinero y el cuidado del cuerpo pueden no darse solos; unos rituales "
             "diarios sencillos se vuelven tu suelo firme.",
    "повітря": "En tu carta escasea: tomar distancia para ver una situación desde afuera puede costarte; hablarla o "
               "escribir lo que piensas ayuda a aclararla.",
    "вода": "En tu carta escasea: no siempre es fácil reconocer y nombrar lo que sientes, aunque los sentimientos "
            "son igual de profundos; ayudan una pausa y la atención al cuerpo.",
}
FEED_LINE = "En la práctica: este elemento se alimenta con {feed}."
ELEMENT_FEED = {
    "вогонь": "movimiento y deporte, retos nuevos, proyectos que te encienden y personas que te dan ganas de actuar",
    "земля": "una rutina regular, trabajo con las manos, paseos por la naturaleza y un registro sencillo del dinero y "
             "las tareas",
    "повітря": "conversaciones, libros, escribir lo que piensas, aprender y mirar una situación desde afuera",
    "вода": "música, agua, creatividad, silencio y personas con quienes puedes compartir lo que sientes",
}

# Activos (fuego + aire) y receptivos (tierra + agua)
POLARITY_TITLE = "Elementos activos y receptivos"
POLARITY_LINE = ("Elementos activos (fuego y aire): {active} de 10; elementos receptivos (tierra y agua): "
                 "{receptive} de 10.")
POLARITY_TEXT = {
    "active": "Predomina el lado activo: te sale natural actuar, hablar y salir al encuentro de la gente y de los "
              "acontecimientos. El equilibrio llega con tiempo en silencio, descanso y atención a lo que siente tu "
              "cuerpo.",
    "receptive": "Predomina el lado receptivo: sientes con profundidad, acumulas experiencia y actúas cuando notas "
                 "suelo firme bajo los pies. El equilibrio llega con pequeños pasos valientes y con la capacidad de "
                 "hablar por ti a tiempo.",
    "equal": "Los lados activo y receptivo están en equilibrio: puedes actuar, y también detenerte a sentir lo que "
             "pasa. Ayuda notar cuál de los dos te falta en este momento.",
}

# Modalidades (en ucraniano, «хрести», cruces)
MODALITY_TITLE = "Modalidades: cómo actúas"
MODALITY_NAME = {"кардинальний": "cardinales", "фіксований": "fijos", "мутабельний": "mutables"}
MODALITY_LINE = "Por modalidad: cardinales {кардинальний}, fijos {фіксований}, mutables {мутабельний}."
MODALITY_ROLE = ("La modalidad describe cómo actúas: los signos cardinales empiezan las cosas, los fijos las sostienen "
                 "y las llevan hasta el final, los mutables se adaptan y cambian.")
MODALITY_TEXT = {
    "кардинальний": "Predominan los signos cardinales: empezar y tomar la iniciativa te resulta fácil; vale la pena "
                    "notar qué te ayuda a llevar las cosas hasta el final.",
    "фіксований": "Predominan los signos fijos: tienes constancia y lealtad a lo que elegiste; ayuda revisar de vez "
                  "en cuando si las viejas maneras todavía te sirven.",
    "мутабельний": "Predominan los signos mutables: tienes flexibilidad y te adaptas con facilidad; ayuda tener unas "
                   "cuantas cosas que nunca cambian, para no dispersarte demasiado.",
}
MODALITY_MID = {
    "кардинальний": "Tienes algo más de planetas en signos cardinales: empezar te resulta más fácil que esperar.",
    "фіксований": "Tienes algo más de planetas en signos fijos: la estabilidad te importa, y valoras lo que ya está "
                  "construido.",
    "мутабельний": "Tienes algo más de planetas en signos mutables: te adaptas a los cambios con facilidad y ves "
                   "distintas opciones.",
}
MODALITY_EVEN = ("Las modalidades están repartidas casi por igual: puedes empezar cosas, mantener el rumbo y cambiar "
                 "el plan.")
MODALITY_WEAK = {
    "кардинальний": "Tienes pocos planetas en signos cardinales, así que el primer paso puede costarte más; ayudan "
                    "los plazos claros y las personas a quienes les encanta empezar cosas.",
    "фіксований": "Tienes pocos planetas en signos fijos, así que terminar lo empezado y mantener hábitos puede "
                  "costarte más; ayudan pequeños rituales diarios.",
    "мутабельний": "Tienes pocos planetas en signos mutables, así que un cambio de planes puede desestabilizarte; "
                   "ayuda tener una opción de reserva preparada de antemano.",
}

# «¿Por qué?»
WHY_ACTIVE = "Fuego y aire (activos)"
WHY_RECEPTIVE = "Tierra y agua (receptivos)"
WHY_MODALITY = "Signos {m}"
RULE_ELEMENTS = ("contamos los 10 planetas según el elemento de su signo; fuerte significa 4 o más, débil significa 1 "
                 "o ninguno")
RULE_MODALITY = "contamos los 10 planetas según la modalidad de su signo; una modalidad predomina con 5 o más"

# Tarjetas sobre el texto (elements_view.elements_html con labels=CARDS)
CARDS = {
    "name": ELEMENT_NAME,
    "keys": {"вогонь": "acción, inspiración, confianza en ti", "земля": "cuerpo, sentido práctico, resultados",
             "повітря": "pensamientos, palabras, conexiones", "вода": "sentimientos, intuición, cercanía"},
    "of": "de 10",
    "leading": "predomina",
    "quietest": "el menor",
    "none": "sin planetas",
    "active": "Elementos activos",
    "receptive": "Receptivos",
    "polarity_note": "fuego y aire: acción y movimiento hacia fuera; tierra y agua: sentir y acumular",
    "modality": {"кардинальний": "Cardinales", "фіксований": "Fijos", "мутабельний": "Mutables"},
    "modality_short": {"кардинальний": "empezar", "фіксований": "sostener", "мутабельний": "adaptarse"},
    "planet": {"Sun": "Sol", "Moon": "Luna", "Mercury": "Mercurio", "Venus": "Venus", "Mars": "Marte",
               "Jupiter": "Júpiter", "Saturn": "Saturno", "Uranus": "Urano", "Neptune": "Neptuno", "Pluto": "Plutón"},
}

# La nota en «Bases de la carta» (texts_base_art.ELEMENT_BALANCE_NOTE)
BALANCE_NOTE = "Hay más sobre esto en el paso «Balance de los elementos»."
BALANCE_QUOTED = "«Balance de los elementos»"
