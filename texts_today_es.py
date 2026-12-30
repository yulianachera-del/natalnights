"""Тексти картки «Hoy para ti» («Сьогодні для вас») іспанською (етап 4 іспанської версії, частина 9, 27.12.2026).

Ключі — як у texts_today і texts_today_en. У видимому тексті немає астрологічних слів і чисел (правило 13 навика);
дані — лише під «¿Por qué?». Нейтрально щодо роду читача: «tu sensibilidad es mayor», а не «estás más sensible»
з прикметниками на -o/-a.
"""

TITLE = "Hoy para ti"
MAIN_LABEL = "Lo importante ahora"
MOOD_LABEL = "El ánimo del día"
PACE_LABEL = "El ritmo"

# (qué está pasando, consejo); easy — apoyo, intense — una influencia fuerte, hard — tensión
MAIN = {
    "Sun": {
        "easy": ("Estos días te resulta más fácil ser tú: tienes más energía y confianza que de costumbre, y los "
                 "demás lo notan.",
                 "Es un buen momento para emprender algo que hace tiempo quieres mostrar."),
        "intense": ("Estos días hay mucha atención puesta en ti: quieres hacer las cosas a tu manera, y la energía se "
                    "te acaba más rápido.",
                    "Elige una sola cosa que de verdad importe y no te disperses."),
        "hard": ("Estos días tus planes pueden chocar con los de otras personas o con las circunstancias, y tu "
                 "confianza flaquea.",
                 "Ayuda no demostrar a cada minuto que tienes razón, sino seguir con lo tuyo con calma."),
    },
    "Moon": {
        "easy": ("Tus sentimientos están más en calma ahora, y te resulta más fácil cuidarte y cuidar a quienes "
                 "quieres.",
                 "Es un buen momento para las cosas del hogar y las conversaciones cálidas."),
        "intense": ("Tus sentimientos son más fuertes que de costumbre ahora, y las cosas pequeñas pueden afectarte "
                    "más.",
                    "Déjate tiempo para la quietud y el descanso."),
        "hard": ("Tu ánimo cambia con facilidad ahora: quieres comodidad, y las circunstancias piden otra cosa.",
                 "Ayuda ponerle nombre a lo que exactamente te inquieta: así es más fácil soltarlo."),
    },
    "Mercury": {
        "easy": ("Tus ideas están más claras ahora, y las conversaciones y los mensajes fluyen mejor.",
                 "Es un buen momento para acordar algo importante o aprender algo nuevo."),
        "intense": ("Tu cabeza está muy ocupada ahora: hay más ideas y conversaciones, y te quitan mucha energía.",
                    "Anota lo importante para que nada se pierda."),
        "hard": ("Ahora es más fácil malinterpretarse en una conversación, y las decisiones pueden venir con dudas.",
                 "Antes de responder con dureza, vale la pena preguntar qué quiso decir la otra persona."),
    },
    "Venus": {
        "easy": ("Ahora es más fácil disfrutar de lo agradable y encontrar puntos en común con la gente.",
                 "Es un buen momento para ver a personas queridas o comprar algo que llevas tiempo pensando."),
        "intense": ("Las ganas de placer y de cercanía son más fuertes que de costumbre ahora.",
                    "Fíjate en qué te alegra de verdad y qué solo te distrae."),
        "hard": ("Puede haber cierta tensión ahora en el trato con la gente o en asuntos de dinero: lo que quieres y "
                 "lo que es posible no coinciden.",
                 "Antes de un gasto grande, date un día para pensarlo."),
    },
    "Mars": {
        "easy": ("Tienes más energía ahora, y es fácil ponerla en algo útil.",
                 "Es un buen momento para moverte o para encarar algo que pide determinación."),
        "intense": ("Tienes mucha energía ahora, y busca salida, a veces en forma de prisa o irritación.",
                    "Dale movimiento a tu cuerpo: una caminata o un poco de ejercicio aliviarán la tensión de más."),
        "hard": ("Ahora es fácil apurarse o perder la paciencia, y los obstáculos molestan más.",
                 "Ayuda hacer una pausa antes de las palabras y las decisiones bruscas."),
    },
    "Jupiter": {
        "easy": ("Ahora tienes más fe en ti y más apertura a nuevas oportunidades.",
                 "Es un buen momento para empezar a estudiar, viajar o hacer algo que amplíe tu mundo."),
        "intense": ("Ahora quieres más: se acumulan planes, promesas y oportunidades.",
                    "Elige las que de verdad puedas manejar."),
        "hard": ("Ahora es fácil sobrestimar tus fuerzas o prometer de más.",
                 "Revisa que tengas tiempo y energía para todo lo que asumes."),
    },
    "Saturn": {
        "easy": ("Ahora es más fácil mantener la concentración, y la paciencia da resultados visibles.",
                 "Es un buen momento para tareas que piden orden y constancia."),
        "intense": ("Tus obligaciones pesan más ahora, y las cosas piden un enfoque serio.",
                    "Divide la carga en pasos pequeños y no te exijas todo de una vez."),
        "hard": ("Las circunstancias pueden sentirse estrictas ahora, y las cosas pueden avanzar más despacio de lo "
                 "que quisieras.",
                 "Ayuda recordar que lo que se construye despacio dura mucho tiempo."),
    },
    "Uranus": {
        "easy": ("Ahora es más fácil probar cosas nuevas y cambiar lo que ya te cansa.",
                 "Es un buen momento para una idea fresca o una decisión inesperada."),
        "intense": ("Ahora las ganas de libertad y de cambio son más fuertes, y lo conocido puede sentirse estrecho "
                    "de repente.",
                    "Cambia las cosas poco a poco, sin romper lo que te importa."),
        "hard": ("Los planes pueden cambiar de forma inesperada ahora, y eso puede inquietarte.",
                 "Ayuda dejar un margen en tu agenda para las sorpresas."),
    },
    "Neptune": {
        "easy": ("Tu imaginación y tu sensibilidad hacia los demás son más fuertes ahora.",
                 "Es un buen momento para el trabajo creativo, la música o ayudar a alguien."),
        "intense": ("Tu sensibilidad es mayor que de costumbre ahora, y la línea entre el sueño y la realidad se "
                    "vuelve fina.",
                    "Ten algo concreto junto a tus sueños: una lista de tareas o un plan."),
        "hard": ("Ahora es más fácil confundirse o pasar algo por alto, y puede que tengas menos energía.",
                 "Revisa dos veces los documentos y acuerdos importantes."),
    },
    "Pluto": {
        "easy": ("Ahora es más fácil llegar a la raíz de las cosas y cambiar lo que hace tiempo pedía un cambio.",
                 "Es un buen momento para deshacerte de lo que ya no necesitas: cosas, hábitos o tareas."),
        "intense": ("Tus sentimientos son más profundos y fuertes ahora, y quieres tenerlo todo bajo control.",
                    "Fíjate dónde el control ayuda y dónde solo te desgasta."),
        "hard": ("Pueden encenderse ahora temas de poder y de control, en ti o a tu alrededor.",
                 "Ayuda soltar lo que de verdad no puedes cambiar."),
    },
    "Ascendant": {
        "easy": ("Las personas y situaciones nuevas fluyen mejor ahora, y las primeras impresiones salen bien.",
                 "Es un buen momento para conocer gente, ir a una entrevista o renovar tu imagen."),
        "intense": ("Ahora los demás te ven más, y la forma en que te presentas cuenta más.",
                    "Cuida tu cuerpo: el sueño, el movimiento y la comida influyen en cómo te sientes más que de "
                    "costumbre."),
        "hard": ("Otras personas o las circunstancias pueden presionarte ahora, y quizá quieras defenderte.",
                 "Ayuda no tomarte cada comentario como algo personal."),
    },
    "Medium_Coeli": {
        "easy": ("Tu esfuerzo en el trabajo y hacia tus metas se nota más ahora, y las cosas avanzan con más "
                 "facilidad.",
                 "Es un buen momento para mostrar los resultados de tu trabajo o ir por tu siguiente meta."),
        "intense": ("Ahora hay mucha atención puesta en tus metas y en lo que haces en la vida.",
                    "Decide qué meta te importa más en este momento."),
        "hard": ("Pueden aparecer ahora obstáculos o exigencias ajenas en el camino hacia tus metas.",
                 "Ayuda no renunciar a la meta, sino buscar otro camino hacia ella."),
    },
}

QUIET = ("Estos días no hay influencias externas fuertes sobre ti.",
         "Es un buen momento para vivir a tu ritmo y terminar lo que empezaste.")

MOOD_HOUSE = {
    1: "Hoy quieres pensar más en ti: cómo te sientes, cómo te ves y qué quieres.",
    2: "Hoy tu atención se va hacia el dinero, tus cosas y la sensación de estabilidad.",
    3: "Hoy es un día para conversaciones, mensajes, noticias y trayectos cortos.",
    4: "Hoy te atraen el hogar, la quietud y la gente cercana.",
    5: "Hoy quieres alegría, creatividad y cosas que simplemente sean divertidas.",
    6: "Hoy salen bien las tareas de cada día, el orden y el cuidado de la salud.",
    7: "Hoy los demás van primero: las charlas de tú a tú y lo que se hace en común.",
    8: "Hoy los sentimientos son más profundos, y pueden surgir temas de dinero compartido o de confianza.",
    9: "Hoy quieres una mirada más amplia: leer, aprender, pensar en un viaje.",
    10: "Hoy tu atención va al trabajo, a las obligaciones y a cómo te ven los demás.",
    11: "Hoy es bueno ver a amistades y personas afines y pensar en el futuro.",
    12: "Hoy ayuda bajar el ritmo: pasar tiempo a solas, descansar y escucharte.",
}

# sin hora de nacimiento: el ánimo según el signo de la Luna
MOOD_SIGN = {
    "Ari": "Hoy el ánimo es impulsivo: quieres actuar rápido y empezar algo nuevo.",
    "Tau": "Hoy el ánimo es sereno: quieres comodidad, buena comida y nada de prisas.",
    "Gem": "Hoy el ánimo es animado: te atraen las conversaciones, las noticias y las impresiones nuevas.",
    "Can": "Hoy el ánimo es suave: quieres calidez, hogar y cuidado.",
    "Leo": "Hoy el ánimo es luminoso: quieres alegría, atención y creatividad.",
    "Vir": "Hoy el ánimo es práctico: salen bien el orden y las tareas pequeñas.",
    "Lib": "Hoy el ánimo es amable: quieres armonía y buena compañía.",
    "Sco": "Hoy el ánimo es profundo: los sentimientos son más fuertes y quieres sinceridad.",
    "Sag": "Hoy el ánimo es ligero: te atraen lo nuevo, aprender y los espacios abiertos.",
    "Cap": "Hoy el ánimo es de concentración: salen bien las tareas serias y los planes.",
    "Aqu": "Hoy el ánimo es libre: quieres algo poco común y gente que piense como tú.",
    "Pis": "Hoy el ánimo es soñador: tu sensibilidad es mayor y necesitas descanso.",
}

PACE = {
    "Mercury": "Es un buen momento para revisar, releer y terminar lo empezado; ten más cuidado con los mensajes y los "
               "acuerdos.",
    "Venus": "Es un buen momento para repensar qué valoras en las relaciones y en los gastos; piensa bien las compras "
             "grandes.",
    "Mars": "Conviene poner tu energía en lo que tienes pendiente más que en empezar algo nuevo; la prisa rinde menos "
            "que de costumbre.",
}
PACE_NONE = "Ahora no hay mucho que frene proyectos nuevos, conversaciones o compras."

WHY_MAIN = "El tránsito más exacto de hoy: {title}, orbe {orb}°."
WHY_QUIET = "Hoy, de Marte a Plutón, ningún planeta forma aspectos a tu carta con un orbe de hasta 3°."
WHY_MOON_HOUSE = "La Luna hoy (mediodía, tiempo universal) está en tu casa {nth}, {sign}."
WHY_MOON_SIGN = "La Luna hoy (mediodía, tiempo universal) está {sign}; sin hora de nacimiento no hay casas."
WHY_RETRO = "Retrógrados hoy: {names}."
WHY_RETRO_NONE = "Mercurio, Venus y Marte avanzan en movimiento directo hoy."

# el enlace a «Tu mes» — cuando ese paso esté traducido (etapa 5)
MORE = "Lo que viene después, día a día, está en el paso «Tu mes»."
MORE_LINK = "«Tu mes»"
