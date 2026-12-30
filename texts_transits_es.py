"""Tránsitos en español (28.12.2026): los mismos planetas, periodos y estructura que texts_transits (y que
texts_transits_en), escritos en español con la voz práctica. es_transits.py arma la lectura con los datos de
transits.py y estos textos. Se habla de «tú», sin género de quien lee; neutral latinoamericano, comillas «…».

TRANSIT_TEXT[planeta][punto][naturaleza] — el texto de autor de cada tránsito. Su primera frase tiene la forma
«Saturno pone a prueba tu Sol: <una frase completa>», así es_transits puede convertir la parte tras los dos puntos en
la conclusión («Por eso <frase>») después de explicar la casa y el vínculo con el punto de la carta. Los textos cuya
primera frase no tiene dos puntos (los retornos y los puntos de control del ciclo) se muestran enteros. Marte sale de
texts_month_es.MARS_TEXT, escrito para «Tu mes».
"""
import texts_month_es as TME

TRANSITS_TITLE = "Tránsitos: tu carta natal y el cielo"
TRANSITS_SUMMARY = ("Los tránsitos son la posición de los planetas en la fecha elegida comparada con tu carta natal. No "
                    "deciden los sucesos: describen el clima de un periodo, qué temas pasan al primer plano, qué sale "
                    "más fácil ahora y qué pide más esfuerzo. Se incluyen Marte, Júpiter, Saturno, Urano, Neptuno y "
                    "Plutón, los planetas cuyos tránsitos duran de unos días a varios meses.")

TODAY_TITLE = "El cielo en la fecha elegida"
TODAY_INTRO = ("Aspectos en vigor en esta fecha: un planeta del cielo está a menos de 3° de un ángulo exacto con un punto "
               "de tu carta. «Aplicativo» significa que el aspecto todavía gana fuerza; «separativo», que ya se está "
               "apagando.")
TODAY_NONE = ("En esta fecha ningún planeta lento forma aspectos con tu carta. Es un periodo más tranquilo, en el que "
              "puedes vivir a tu propio ritmo.")

HOUSES_NOW_TITLE = "Dónde están ahora los planetas lentos"
HOUSES_NOW_INTRO = ("Cada planeta del cielo recorre una de las casas de tu carta e ilumina su tema. Cuanto más lento es "
                    "el planeta, más dura: Júpiter, cerca de un año; Saturno, de dos a tres años; Urano, Neptuno y "
                    "Plutón, muchos años.")
HOUSE_NOW_TITLE = "{planet} {loc}{retro}: tu casa {h}"
RETRO_MARK = " (retrógrado)"

YEAR_TITLE = "Los próximos 12 meses: los planetas lentos"
YEAR_INTRO = ("Tránsitos de los planetas lejanos a tu carta: a sus planetas, al Ascendente y al MC. Son periodos de "
              "semanas y meses. En cada uno verás cuándo está en vigor y cuándo el aspecto es exacto. Si un planeta "
              "hace un bucle por su movimiento retrógrado, puede haber varias fechas exactas. Cada tránsito se siente "
              "con más fuerza en las semanas alrededor de la fecha exacta: el tema crece hasta ella y después se "
              "suaviza poco a poco, y puedes hacer balance de lo que cambió.")
YEAR_NONE = "En los próximos 12 meses los planetas lejanos no forman aspectos con tu carta."
MARS_TITLE = "Los próximos 12 meses: Marte"
MARS_INTRO = ("Marte se mueve rápido, así que sus tránsitos duran de unos días a unas semanas. Son olas cortas de "
              "energía: ayuda saber cuándo tienes más fuerza y empuje, y cuándo conviene tener paciencia. Cada una se "
              "siente con más fuerza en los días alrededor de la fecha exacta.")
MARS_NONE = "En los próximos 12 meses Marte no forma aspectos con tu carta."
TIMELINE_NOTE = ("Cada barra muestra cuándo está en vigor un tránsito, y un punto marca el día del aspecto exacto. La "
                 "línea discontinua es la fecha elegida. Pasa el cursor sobre una barra para ver las fechas exactas y "
                 "haz clic en ella para leer el texto de ese tránsito.")
TIMELINE_SLOW_TAB, TIMELINE_MARS_TAB = "El año en un gráfico", "El gráfico de Marte"
CHART_TAB = "Carta"
YEAR_GRAPH = "El año en un gráfico"

MOTION = {"Applying": "aplicativo", "Separating": "separativo", "Static": "exacto", "Fixed": "exacto"}
NOW_ORB = "Orbe ahora: {orb}°"
NOW_MOTION = "; el aspecto es {motion}."
NEAR_EXACT = "se acerca más el"

# Líneas del periodo: «En vigor del … al …. Exacto el ….»
PERIOD_BOTH = "En vigor del {a} al {b}."
PERIOD_END = "En vigor desde hace más de un año, hasta el {b}."
PERIOD_START = "En vigor desde el {a} y durante más de un año después de la fecha elegida."
ALL_PERIOD = "Empezó antes de la fecha elegida y durará más de un año después de ella."
PERIOD_EXACT = " Exacto el {dates}."
PERIOD_NEAR = " Se acerca más el {d} (a {orb}°)."

STEP_MAIN = "Lo principal"
STEP_NEAR = "Alrededor del {dates}"
SEE_TODAY = "La interpretación y los consejos están en «El cielo en la fecha elegida»."
SEE_TODAY_LINK = "«El cielo en la fecha elegida»"

GLANCE_NOW = "En vigor en la fecha elegida"
GLANCE_NEXT = "Próximo aspecto exacto"
GLANCE_SLOW = "Planetas lentos en 12 meses"
COUNT = {"transit": ("tránsito", "tránsitos"), "period": ("periodo", "periodos")}

# --- el planeta recorre tu casa: TRANSIT_HOUSE[planeta][casa] («Dónde están ahora los planetas lentos») ------------
TRANSIT_HOUSE = {
    "Mars": {
        1: ("Ahora tienes más energía y empuje que de costumbre: quieres actuar, empezar cosas y darte a conocer. Es "
            "un buen momento para el deporte y los pasos audaces; solo fíjate cuándo el empuje se vuelve brusquedad."),
        2: ("Ahora tu fuerza se va a ganar dinero y a los asuntos materiales: quieres ganar más y manejar tus propios "
            "recursos. Ayuda medir los gastos, porque también pueden aparecer compras impulsivas."),
        3: ("Ahora tus pensamientos y tus palabras son más rápidos y filosos: muchas conversaciones, mensajes, "
            "salidas y trámites cerca de casa. Sirve para negociar y aprender; en las discusiones, cuida el tono."),
        4: ("Ahora tu energía se vuelve hacia la casa: arreglos, organizar, una mudanza o asuntos familiares "
            "intensos. Puede haber tensión con tu gente cercana, así que ayuda más hacer algo físico en común que "
            "discutir."),
        5: ("Ahora quieres jugar, crear y amar: más pasión, más entusiasmo y más ganas de disfrutar la vida. Es un buen "
            "momento para pasatiempos, deporte y romance; arriesga con la cabeza fría."),
        6: ("Ahora tu fuerza se va al trabajo y a las tareas diarias: puedes hacer mucho si no te sobrecargas. Ayuda "
            "sumar movimiento a tu rutina y no ignorar las señales de cansancio."),
        7: ("Ahora las relaciones y las sociedades están más vivas: más pasión, más iniciativa de ambos lados, aunque "
            "también más riesgo de discusiones. Una conversación sincera y directa ayuda a convertir la tensión en "
            "acción en común."),
        8: ("Ahora tu energía va a lo hondo: la intimidad, el dinero compartido y la confianza pasan al primer plano. "
            "Es un buen momento para ocuparte de deudas o asuntos en común y para mirar con sinceridad qué te mueve."),
        9: ("Ahora quieres ir más lejos y más amplio: viajes, estudios, ideas audaces y defender lo que crees. Ayuda "
            "dejar lugar también para las opiniones de los demás."),
        10: ("Ahora tu energía se vuelve hacia la carrera y las metas: mucha ambición, iniciativa y ganas de lograr. Es "
             "un buen momento para pasos profesionales decididos; ten más diplomacia con quienes toman las "
             "decisiones."),
        11: ("Ahora tu fuerza se va a proyectos en común, amistades y planes de futuro: quieres actuar junto con gente "
             "afín. Ayuda no cargar con todo y repartir los papeles."),
        12: ("Ahora tu energía es más tranquila y mira hacia dentro: menos fuerza para el mundo de afuera, más "
             "necesidad de descanso. Es un buen momento para el movimiento suave, cerrar asuntos y un trabajo que no "
             "se ve enseguida."),
    },
    "Jupiter": {
        1: ("Este año trae más fe en ti y más optimismo: quieres crecer, probar cosas nuevas y que se te vea más. Las "
            "oportunidades llegan con más facilidad, y el sentido de la medida evita que las desperdicies."),
        2: ("Este periodo favorece el dinero y la conciencia de tu propio valor: aparecen nuevas fuentes de ingresos y "
            "de recursos. Invierte en lo que de verdad importa y no confundas generosidad con derroche."),
        3: ("Este periodo amplía tu círculo y tus conocimientos: cursos nuevos, libros, viajes y contactos útiles "
            "cerca de ti. Es un buen momento para aprender, escribir y compartir ideas."),
        4: ("Este periodo trae amplitud y calidez a tu hogar y tu familia: es posible mejorar la casa, mudarte a un "
            "lugar mejor o que llegue alguien nuevo a la familia. También crece tu sensación interior de seguridad."),
        5: ("Este periodo es generoso en alegría, creatividad y amor: más disfrute, inspiración y ligereza. Es un buen "
            "momento para el romance, los proyectos creativos y el tiempo con niñas y niños."),
        6: ("Este periodo mejora tu trabajo y tu ritmo diario: nuevas tareas, hábitos útiles y más satisfacción con lo "
            "que haces. Cuida que el exceso de algo bueno no dañe tu salud."),
        7: ("Este periodo favorece las relaciones y las sociedades: buenas alianzas, apoyo de otras personas y nuevos "
            "contactos que amplían tu mundo. Es un buen momento para acuerdos y proyectos en común."),
        8: ("Este periodo apoya los recursos compartidos y la profundidad: son posibles decisiones en común "
            "provechosas y apoyo de una pareja o de inversiones. El cambio interior llega con más suavidad que de "
            "costumbre."),
        9: ("Este periodo amplía tus horizontes: los viajes, el estudio, las nuevas creencias y la búsqueda de sentido "
            "salen con especial facilidad. Es un buen momento para soñar en grande y salir de tus límites de "
            "siempre."),
        10: ("Este periodo apoya tu carrera: crecimiento, reconocimiento y nuevas oportunidades profesionales. Tus "
             "esfuerzos se ven más, así que habla de tus metas con más valentía."),
        11: ("Este periodo amplía tu círculo de amistades y gente afín: las comunidades, las redes y los proyectos en "
             "común te dan apoyo. Es un buen momento para planes de futuro y nuevos contactos."),
        12: ("Este periodo es tranquilo pero generoso por dentro: más intuición, compasión y paz interior. Es un buen "
             "momento para descansar, para la práctica espiritual y para prepararte para un nuevo ciclo."),
    },
    "Saturn": {
        1: ("Estos años piden madurez y responsabilidad contigo: menos descuido, más autodisciplina y decisiones "
            "claras. Puedes sentir cansancio, aunque justo ahora se forma una imagen de ti más firme."),
        2: ("Estos años te enseñan a manejar el dinero y los recursos con sensatez: ayuda planear, ahorrar y construir "
            "una base económica. También madura la conciencia de tu propio valor."),
        3: ("Estos años piden tomar más en serio el estudio, las palabras y los acuerdos: importan la precisión y "
            "cumplir. Es un buen momento para aprender a fondo y para conversaciones responsables."),
        4: ("Estos años refuerzan tus cimientos: la responsabilidad por tu hogar, tu familia o tus padres y poner en "
            "orden el lugar donde vives. Lo que construyas aquí te sostendrá durante años."),
        5: ("Estos años te enseñan a tomar más en serio la creatividad y el amor: la alegría pide esfuerzo y el "
            "talento, disciplina. Lo que pase esta prueba será de verdad tuyo."),
        6: ("Estos años piden poner orden en tu trabajo, tu rutina y tu salud: importan los hábitos estables y una "
            "carga razonable. Cuidar el cuerpo ahora es una inversión en el futuro."),
        7: ("Estos años ponen a prueba las relaciones y las sociedades: importan la sinceridad, el compromiso y las "
            "decisiones maduras. Lo que atraviesa este periodo se vuelve más confiable."),
        8: ("Estos años enseñan responsabilidad en los asuntos compartidos: las deudas, los préstamos, el dinero en "
            "común y la confianza piden atención. El trabajo interior con los miedos hondos te da una fuerza "
            "tranquila."),
        9: ("Estos años piden profundidad en tu visión del mundo: el estudio se vuelve más serio y las creencias, "
            "probadas. Es un buen momento para una formación con valor práctico."),
        10: ("Estos años son un tiempo de trabajo serio en tu carrera: más obligaciones, aunque también la ocasión de "
             "afianzar lo logrado y recibir el reconocimiento que te ganaste."),
        11: ("Estos años te enseñan a elegir bien tus amistades y comunidades: se quedan los vínculos que tienen valor "
             "real. Los planes de futuro se vuelven más realistas y de más largo plazo."),
        12: ("Estos años son un tiempo de balance y de cierre: ayuda soltar lo que ya cumplió su ciclo y dar más "
             "tiempo al descanso y al trabajo interior. Eso te prepara para un nuevo ciclo."),
    },
    "Uranus": {
        1: ("Estos años traen sed de renovación y de libertad: cambian la imagen que tienes de ti, tu estilo y tu "
            "forma de vivir. Los giros inesperados aquí son una invitación a ser tú, aunque sorprenda a los demás."),
        2: ("Estos años cambian tu relación con el dinero y los valores: son posibles ingresos y gastos inesperados y "
            "nuevas formas de ganar dinero. Ayuda tener un colchón económico y mantener la flexibilidad."),
        3: ("Estos años renuevan tu forma de pensar y de comunicarte: ideas nuevas, tecnología, contactos y viajes "
            "inesperados. Tus pensamientos se aceleran, y quieres aprender algo poco común."),
        4: ("Estos años pueden cambiar tu forma de vivir en casa: mudanzas, nuevas circunstancias en la familia o "
            "ganas de más libertad en tu propio espacio. Ayuda buscar estabilidad en ti, no solo entre tus paredes."),
        5: ("Estos años traen sorpresas en el amor y la creatividad: nuevas pasiones, ideas originales y relaciones "
            "que no encajan en el molde de siempre. Es un buen momento para experimentar."),
        6: ("Estos años cambian tu trabajo y tu ritmo diario: son posibles nuevas formas de trabajar, horarios "
            "flexibles o cambios inesperados en tus tareas. Tu cuerpo puede pedir enfoques poco comunes para la "
            "salud."),
        7: ("Estos años traen sorpresas a las relaciones: gente nueva, cambios en la pareja y necesidad de más "
            "libertad junto a otras personas. Se fortalecen las relaciones en las que cada quien deja espacio al "
            "otro."),
        8: ("Estos años traen cambios inesperados en los recursos compartidos y en la intimidad: son posibles giros "
            "económicos bruscos y revelaciones interiores repentinas."),
        9: ("Estos años renuevan tu visión del mundo: viajes inesperados, nuevas enseñanzas y miradas que cambian tu "
            "imagen del mundo. Es un buen momento para salir de tus creencias de siempre."),
        10: ("Estos años pueden cambiar tu camino profesional: oportunidades inesperadas, nuevas direcciones y ganas "
             "de trabajar a tu manera. Ayuda dejar lugar para la libertad en tu carrera."),
        11: ("Estos años renuevan tu círculo de amistades y comunidades: gente afín nueva, proyectos poco comunes y "
             "sueños sobre el futuro. Algunos vínculos viejos pueden quedar atrás de forma natural."),
        12: ("Estos años traen cambios interiores silenciosos: revelaciones inesperadas, nuevas formas de descansar y "
             "liberarte de viejos miedos. Mucho cambia primero por dentro."),
    },
    "Neptune": {
        1: ("Estos años te dan más sensibilidad y ensoñación: percibes con más finura a la gente y el "
            "ambiente, y la imagen de ti se vuelve menos nítida. Ayuda proteger tus límites y confiar en tu "
            "intuición."),
        2: ("Estos años desdibujan los límites en los asuntos de dinero: revisa los tratos con cuidado y no te apoyes "
            "en promesas. Al mismo tiempo tus valores se vuelven más sutiles, y el dinero puede llegar por un trabajo "
            "creativo."),
        3: ("Estos años suman imaginación a tu forma de pensar y comunicarte: más imágenes, inspiración y "
            "corazonadas. Ayuda comprobar la información, porque los detalles se escapan con facilidad."),
        4: ("Estos años envuelven tu hogar y tu familia en un ambiente delicado: más necesidad de soledad y armonía, "
            "mientras algunas cuestiones familiares pueden quedar sin resolver. La casa se vuelve un lugar para "
            "recuperarte."),
        5: ("Estos años inspiran la creatividad y el romance: más ensoñación, idealismo e inspiración. Mira a la gente "
            "como es y deja salir tu imaginación a través del arte."),
        6: ("Estos años vuelven más sensibles tu cuerpo y tu ritmo diario: ayuda prestar atención a tu rutina y a "
            "formas más suaves de cuidar tu salud. En el trabajo quieres más sentido."),
        7: ("Estos años traen romance y compasión a las relaciones: es posible una cercanía espiritual profunda, "
            "aunque también idealizar a la otra persona. Ayuda ver con claridad y con cariño a quien está a tu lado."),
        8: ("Estos años hacen más honda tu sensibilidad hacia la cercanía y lo que compartes: la intuición es más "
            "fuerte, y las finanzas compartidas piden un cuidado especial. Es un buen momento para el trabajo "
            "psicológico."),
        9: ("Estos años te llaman a una búsqueda espiritual: inspiración, fe, viajes lejanos e imágenes que inspiran. "
            "Ayuda unir el sueño con tu propia experiencia."),
        10: ("Estos años te invitan a buscar sentido e inspiración en tu trabajo: buenos para las profesiones "
             "creativas y de ayuda. Ayuda revisar tus metas de vez en cuando, porque pueden moverse."),
        11: ("Estos años dan a la amistad y a las comunidades un tinte idealista: quieres sueños compartidos y servir "
             "a algo. Elige con cuidado en quién confías."),
        12: ("Estos años hacen más hondo tu mundo interior: la intuición, los sueños, la meditación y la creatividad "
             "pasan al primer plano. Es importante darte tiempo para la calma y la recuperación."),
    },
    "Pluto": {
        1: ("Estos años traen una renovación profunda de quién eres: cambia la forma en que te ves y aparece más "
            "fuerza interior. Las viejas imágenes de ti quedan atrás poco a poco."),
        2: ("Estos años transforman tu relación con el dinero y los valores: son posibles cambios hondos en tus "
            "finanzas y una revisión de lo que de verdad te importa."),
        3: ("Estos años hacen más hondo tu pensamiento: quieres llegar al centro de las cosas, y las palabras ganan "
            "peso. Son posibles conversaciones importantes que cambian tu forma de ver."),
        4: ("Estos años llegan a tus raíces: las historias de familia, tu hogar y tu sensación más honda de seguridad "
            "cambian en su centro. Lo que sueltas deja lugar para un nuevo apoyo."),
        5: ("Estos años vuelven más intensos el amor y la creatividad: pasión, apegos fuertes y un trabajo creativo "
            "que te transforma. Ayuda recordar que el amor no necesita control."),
        6: ("Estos años cambian a fondo tu trabajo y tu vida diaria: los viejos hábitos quedan atrás, y prestas más "
            "atención a tu salud. Es un buen momento para renovar tu rutina de raíz."),
        7: ("Estos años vuelven las relaciones más hondas e intensas: la confianza, el poder y la cercanía salen a la "
            "superficie. Una relación de pareja o de sociedad puede cambiar a fondo."),
        8: ("Estos años hacen más hondo todo lo que tiene que ver con la intimidad, los recursos compartidos y el "
            "cambio interior. Es un tiempo de cambios profundos tras los que aparece una fuerza nueva."),
        9: ("Estos años cambian tu visión del mundo: las creencias se ponen a prueba, y la búsqueda de sentido se "
            "vuelve honda y personal. Los viajes y el estudio pueden ser puntos de inflexión."),
        10: ("Estos años pueden cambiar a fondo tu carrera y tu lugar en el mundo: más influencia, más responsabilidad "
             "y una revisión de tus metas. Tu fuerza se vuelve más visible."),
        11: ("Estos años transforman tu círculo de amistades y comunidades: se quedan los vínculos hondos, y el "
             "trabajo en común puede tener un gran efecto. También cambian tus sueños sobre el futuro."),
        12: ("Estos años hacen más hondo tu trabajo interior: los viejos miedos y lo oculto salen a la luz para que "
             "puedas soltarlos. Es una liberación lenta pero honda."),
    },
}

# --- el texto de autor de cada tránsito ------------------------------------------------------------------------
TRANSIT_TEXT = {
    "Mars": TME.MARS_TEXT,
    "Jupiter": {
        "Sun": {
            "conj": ("Júpiter cruza tu Sol, uno de los tránsitos más generosos: crece tu fe en ti, y aparecen nuevas "
                     "oportunidades y ganas de una vida más plena. Planea con valentía; solo no asumas más de lo que "
                     "puedes cumplir."),
            "soft": ("Júpiter apoya tu Sol: es un periodo de suerte, optimismo y apoyo. Las puertas se abren con más "
                     "facilidad que de costumbre, y ayuda dar un paso al frente en vez de esperar."),
            "hard": ("Júpiter sacude tu Sol: las ganas de crecer son fuertes, aunque hay riesgo de sobreestimar tus "
                     "fuerzas o prometer de más. Este periodo te da la ocasión de crecer si unes amplitud y "
                     "realismo."),
        },
        "Moon": {
            "conj": ("Júpiter da calidez a tu Luna: te sientes con el corazón más abierto, y quieres comodidad, familia "
                     "y generosidad contigo. Son posibles cambios en casa: una mudanza, arreglos o alguien nuevo en la "
                     "familia."),
            "soft": ("Júpiter apoya tu Luna: estás más en calma por dentro, y es más fácil confiar y recibir apoyo. Es "
                     "un buen momento para los asuntos de la casa y todo lo que te llena por dentro."),
            "hard": ("Júpiter amplifica tu Luna sin medida: los sentimientos pueden desbordarse, tanto la alegría como "
                     "la inquietud. Fíjate dónde el cuidado se vuelve exceso, y mantén la medida en gastos y "
                     "promesas."),
        },
        "Ascendant": {
            "conj": ("Júpiter cruza tu Ascendente: muestras más apertura y confianza, y atraes más las oportunidades "
                     "nuevas. Este periodo suele traer nuevos contactos, viajes o una mirada fresca sobre ti."),
            "soft": ("Júpiter apoya tu Ascendente: es más fácil crear contactos y mostrarte. La gente está más dispuesta "
                     "a salir a tu encuentro, y vale la pena aprovecharlo."),
            "hard": ("Júpiter tensa tu Ascendente desde un ángulo difícil: quieres más de lo que permiten las "
                     "circunstancias. El crecimiento es posible si cumples tus acuerdos con los demás y no te "
                     "dispersas."),
        },
        "Medium_Coeli": {
            "conj": ("Júpiter cruza tu MC, uno de los periodos más favorables para la carrera y el reconocimiento. Son "
                     "posibles un ascenso, proyectos nuevos o un papel visible. Prepárate para decir «sí»."),
            "soft": ("Júpiter apoya tu MC: tus asuntos profesionales suben, y se notan tus esfuerzos. Es un buen "
                     "momento para planes de futuro y nuevos contactos profesionales."),
            "hard": ("Júpiter tensa tu MC: crecen tus ambiciones, aunque hay distancia entre lo que quieres y lo que es "
                     "posible. Ayuda revisar si los planes son realistas y no sacrificar la vida en casa por un éxito "
                     "rápido."),
        },
        "Mercury": {
            "conj": ("Júpiter cruza tu Mercurio: tu pensamiento se amplía, y aparecen ideas nuevas y ganas de aprender "
                     "y compartir lo que sabes. Es un buen momento para estudiar, escribir y negociar; solo no tomes "
                     "todo a la vez."),
            "soft": ("Júpiter apoya tu Mercurio: las conversaciones y los acuerdos salen bien, y aprender resulta "
                     "fácil. Estas semanas favorecen los viajes, la escritura y los nuevos contactos."),
            "hard": ("Júpiter sacude tu Mercurio: tienes muchas ideas, aunque es fácil dispersarte o prometer de más. "
                     "Lee las condiciones con cuidado y deja tiempo para los detalles."),
        },
        "Venus": {
            "conj": ("Júpiter se encuentra con tu Venus, uno de los tránsitos más agradables: la vida se llena de amor, "
                     "alegría, belleza y generosidad. Es un buen momento para las relaciones, la creatividad y las "
                     "compras agradables, siempre que mantengas la medida."),
            "soft": ("Júpiter y tu Venus están en armonía: las relaciones se vuelven más cálidas, y la vida parece más "
                     "generosa. Estas semanas sirven para encuentros, celebraciones y todo lo que da placer."),
            "hard": ("Júpiter y tu Venus están en tensión: quieres más placer del que necesitas, y es fácil excederte "
                     "en gastos o expectativas. La alegría dura cuando la acompaña el sentido de la medida."),
        },
        "Mars": {
            "conj": ("Júpiter refuerza tu Marte: aparecen valentía, energía y ganas de actuar en grande. Es un buen "
                     "momento para empezar proyectos grandes; solo no sobreestimes lo que puede tu cuerpo."),
            "soft": ("Júpiter apoya tu Marte: tus esfuerzos rinden con generosidad, y tu iniciativa encuentra apoyo. "
                     "Estas semanas son buenas para el deporte, los viajes y los pasos audaces."),
            "hard": ("Júpiter sacude tu Marte: son posibles la prisa, el riesgo excesivo o las ganas de demostrar que "
                     "tienes razón. Te sobra energía, y ayuda dirigirla a una sola meta."),
        },
        "Jupiter": {
            "conj": ("Júpiter vuelve a su lugar en tu carta, y empieza un nuevo ciclo de crecimiento de doce años. Es un "
                     "buen momento para decidir dónde quieres crecer y sembrar para los años que vienen."),
            "soft": ("Júpiter apoya tu Júpiter natal: tu fe en ti se fortalece, y las oportunidades llegan de forma "
                     "natural. Es un buen momento para estudios, viajes y planes que amplían tu horizonte."),
            "hard": ("Júpiter pone a prueba tu Júpiter natal. Es un punto de control del ciclo de doce años, en el que "
                     "se ve qué planes crecieron y cuáles hay que repensar. Ayuda no dispersarte y elegir lo más "
                     "importante."),
        },
        "Saturn": {
            "conj": ("Júpiter cruza tu Saturno: los límites se aflojan, y los planes a largo plazo tienen la ocasión de "
                     "crecer. Es un buen momento para mover algo que lleva mucho tiempo estancado."),
            "soft": ("Júpiter apoya tu Saturno: el optimismo y el realismo van juntos, y tus planes salen a la vez "
                     "audaces y alcanzables. Estas semanas favorecen los pasos serios en la carrera."),
            "hard": ("Júpiter tensa tu Saturno: las ganas de crecer chocan con obligaciones o recursos limitados. "
                     "Ayuda buscar un equilibrio entre el riesgo y la prudencia."),
        },
        "Uranus": {
            "conj": ("Júpiter toca tu Urano: aparecen oportunidades inesperadas, ideas repentinas y ganas de libertad. "
                     "Es un buen momento para cambios audaces y nuevas direcciones, sobre todo las que se vienen "
                     "gestando hace tiempo."),
            "soft": ("Júpiter apoya tu Urano: la suerte llega a través de lo nuevo, lo poco común y lo original. Estas "
                     "semanas favorecen los experimentos, la tecnología y los nuevos contactos."),
            "hard": ("Júpiter sacude tu Urano: quieres cambios bruscos, y es fácil apurarte. Ayuda distinguir una "
                     "ocasión real de la tentación de dejarlo todo."),
        },
        "Neptune": {
            "conj": ("Júpiter cruza tu Neptuno: se fortalecen los sueños, la compasión, la inspiración y la búsqueda "
                     "espiritual. Es un buen momento para crear y ayudar a otras personas; solo comprueba si las "
                     "promesas son realistas."),
            "soft": ("Júpiter apoya tu Neptuno: la intuición y la imaginación trabajan a tu favor, y tu generosidad te "
                     "vuelve como amabilidad. Estas semanas favorecen el arte, el descanso junto al agua y la calma."),
            "hard": ("Júpiter desdibuja tu Neptuno: es fácil idealizar personas o planes y pasar por alto detalles "
                     "importantes. Deja lugar para los sueños, pero decide a partir de los hechos."),
        },
        "Pluto": {
            "conj": ("Júpiter toca tu Plutón: aparecen fuerza, ambición y ganas de un cambio profundo. Es un buen "
                     "momento para metas grandes y para el trabajo con recursos; recuerda usar el poder con ética."),
            "soft": ("Júpiter apoya tu Plutón: crece tu fuerza interior, y puedes cambiar algo esencial en tu vida. "
                     "Estas semanas favorecen el trabajo profundo contigo y las decisiones económicas."),
            "hard": ("Júpiter tensa tu Plutón: crecen tus ambiciones, y son posibles la competencia por la influencia "
                     "o una presión excesiva. Ayuda no intentar controlarlo todo y elegir caminos honestos."),
        },
    },
    "Saturn": {
        "Sun": {
            "conj": ("Saturno cruza tu Sol, un periodo de balance y de madurez: crece la responsabilidad, y se ve más "
                     "lo que se construyó sobre bases débiles. Es tiempo de poner cimientos para los años que vienen; "
                     "puedes tener menos energía, así que protege tu ritmo y tu descanso."),
            "soft": ("Saturno apoya tu Sol: tus esfuerzos dan resultados duraderos, y tus decisiones salen maduras. Es "
                     "un buen momento para planes a largo plazo, estudios y todo lo que pide constancia."),
            "hard": ("Saturno pone a prueba tu Sol: pueden aparecer obstáculos, cansancio o la sensación de que todo "
                     "cuesta más. Este periodo prueba lo que construyes y te ayuda a soltar lo que sobra; la paciencia "
                     "es aquí tu mejor recurso."),
        },
        "Moon": {
            "conj": ("Saturno cruza tu Luna: tus sentimientos se vuelven más reservados, y puedes necesitar soledad o "
                     "sentir más responsabilidad por tu gente cercana. Ayuda cuidar tu apoyo emocional y no cargar con "
                     "todo a solas."),
            "soft": ("Saturno apoya tu Luna: tienes más estabilidad emocional, y es más fácil poner en orden los asuntos "
                     "de la casa y la familia. Es un buen momento para decisiones que dan sensación de seguridad."),
            "hard": ("Saturno presiona tu Luna: pueden aparecer tristeza, cansancio o la sensación de que te falta "
                     "apoyo. Este periodo te enseña a cuidarte con la misma seriedad que tus obligaciones y a pedir "
                     "ayuda cuando la necesitas."),
        },
        "Ascendant": {
            "conj": ("Saturno cruza tu Ascendente: muestras más seriedad y concentración, y puedes sentir el peso de "
                     "nuevas obligaciones. Es tiempo de repensar cómo te presentas y de ser más tú, con más madurez y "
                     "sinceridad."),
            "soft": ("Saturno apoya tu Ascendente: es más fácil sumar disciplina y hábitos útiles. Das una imagen de "
                     "confianza, y eso abre oportunidades serias."),
            "hard": ("Saturno pone a prueba tu Ascendente: son posibles límites, presión en las relaciones o la "
                     "sensación de que se espera demasiado de ti. Ayuda poner límites claros y no asumir lo que no es "
                     "tuyo."),
        },
        "Medium_Coeli": {
            "conj": ("Saturno cruza tu MC, la cima de un largo ciclo profesional: llega el reconocimiento por lo que "
                     "vienes construyendo, o se ve que es hora de cambiar de rumbo. Crece la responsabilidad, y puede "
                     "sostenerte en los años que vienen."),
            "soft": ("Saturno apoya tu MC: tus esfuerzos profesionales dan resultados duraderos, y tu reputación se "
                     "fortalece. Es un buen momento para decisiones serias de carrera y proyectos largos."),
            "hard": ("Saturno tensa tu MC: el trabajo puede pedir más de lo que quieres dar, o surge un choque entre la "
                     "carrera y la casa. Este periodo te ayuda a entender qué obligaciones son de verdad tuyas."),
        },
        "Mercury": {
            "conj": ("Saturno cruza tu Mercurio: tu pensamiento se vuelve más serio y concentrado, y tus palabras pesan "
                     "más. Es un buen momento para estudiar, hacer trámites y tomar decisiones pensadas; también "
                     "pueden aparecer dudas, así que no te exijas de más."),
            "soft": ("Saturno apoya tu Mercurio: es fácil concentrarte, planear y llevar las cosas hasta el final. "
                     "Estas semanas favorecen los contratos, el estudio y ordenar tus ideas."),
            "hard": ("Saturno presiona tu Mercurio: son posibles retrasos, pensamientos pesimistas o conversaciones "
                     "difíciles. Ayuda no sacar conclusiones apuradas y poner los acuerdos por escrito."),
        },
        "Venus": {
            "conj": ("Saturno se encuentra con tu Venus: las relaciones se ponen a prueba en su madurez y su "
                     "autenticidad. Lo fuerte se vuelve más fuerte, y lo que se sostenía por costumbre puede quedar "
                     "atrás; es tiempo de valorar la profundidad más que la facilidad."),
            "soft": ("Saturno y tu Venus están en armonía: las relaciones se vuelven más estables, y los sentimientos, "
                     "más maduros. Es un buen momento para acuerdos serios en una relación y decisiones económicas "
                     "sensatas."),
            "hard": ("Saturno y tu Venus están en tensión: son posibles frialdad en las relaciones, soledad o menos "
                     "placeres. Este periodo te ayuda a entender qué valoras de verdad y a tratarte con amabilidad."),
        },
        "Mars": {
            "conj": ("Saturno cruza tu Marte: necesitas dosificar tu energía y planear tus acciones. Es un tiempo de "
                     "resistencia y disciplina; la prisa puede agotarte, mientras que el trabajo paciente da "
                     "resultados sólidos."),
            "soft": ("Saturno apoya tu Marte: la fuerza se une a la constancia, y el trabajo largo y exigente sale "
                     "bien. Estas semanas favorecen el entrenamiento y las tareas que piden método."),
            "hard": ("Saturno presiona tu Marte: son posibles obstáculos, la sensación de que tus esfuerzos no dan "
                     "resultado o irritación con los límites. Cuida tu cuerpo, no fuerces las cosas y busca caminos "
                     "alternativos."),
        },
        "Jupiter": {
            "conj": ("Saturno cruza tu Júpiter: tus creencias y planes se comparan con la realidad. Es un buen momento "
                     "para elegir las oportunidades que de verdad valen el esfuerzo y construirlas con paciencia."),
            "soft": ("Saturno apoya tu Júpiter: el crecimiento se vuelve estable, y los planes, alcanzables. Estas "
                     "semanas favorecen los proyectos largos, la formación y los pasos en la carrera."),
            "hard": ("Saturno tensa tu Júpiter: puede tocarte recortar planes o repensar tus creencias. Este periodo te "
                     "enseña a distinguir un sueño de una oportunidad real."),
        },
        "Saturn": {
            "conj": ("Saturno vuelve a su lugar en tu carta, un hito importante de madurez que llega alrededor de los "
                     "29, 58 y 87 años. Es tiempo de hacer balance, asumir la responsabilidad de tu vida y poner la "
                     "base de la siguiente etapa."),
            "soft": ("Saturno apoya tu Saturno natal: los esfuerzos de los años pasados dan resultados duraderos. Es un "
                     "buen momento para decisiones maduras y planes a largo plazo."),
            "hard": ("Saturno pone a prueba tu Saturno natal. Es un punto de control del ciclo, en el que se ve qué "
                     "partes de lo construido se sostienen y cuáles necesitan reparación. Ayuda revisar tus "
                     "compromisos y quedarte con los que de verdad son tuyos."),
        },
        "Uranus": {
            "conj": ("Saturno cruza tu Urano: las ganas de libertad se encuentran con la necesidad de estructura. Este "
                     "periodo te ayuda a dar a las ideas nuevas una forma duradera, siempre que no te apures."),
            "soft": ("Saturno apoya tu Urano: puedes sumar cambios de forma gradual y confiable. Es un buen momento "
                     "para reformas en tu vida que llevan tiempo pendientes."),
            "hard": ("Saturno presiona tu Urano: puedes sentir que lo viejo te frena y lo nuevo no te deja entrar. "
                     "Ayuda buscar un punto medio entre la seguridad y la libertad en vez de elegir solo una."),
        },
        "Neptune": {
            "conj": ("Saturno cruza tu Neptuno: los sueños se comparan con la realidad, y las ilusiones pueden "
                     "apagarse. Es tiempo de dar a la inspiración una forma concreta y soltar lo que solo era "
                     "fantasía."),
            "soft": ("Saturno apoya tu Neptuno: puedes convertir un sueño en un plan y la intuición en acción práctica. "
                     "Es un buen momento para un trabajo creativo y espiritual que pide disciplina."),
            "hard": ("Saturno pone a prueba tu Neptuno: son posibles decepción, cansancio o dudas sobre el sentido. "
                     "Ayuda cuidarte con suavidad y no exigirte claridad de inmediato."),
        },
        "Pluto": {
            "conj": ("Saturno cruza tu Plutón: los cambios profundos piden resistencia y responsabilidad. Es un tiempo "
                     "de trabajo interior serio que da una fuerza duradera."),
            "soft": ("Saturno apoya tu Plutón: tienes fuerza para transformaciones largas y profundas. Es un buen "
                     "momento para decisiones que cambian tu vida por años."),
            "hard": ("Saturno presiona tu Plutón: son posibles la presión de las circunstancias, las luchas por el "
                     "control o finales difíciles. Este periodo te enseña a soltar lo que ya no se sostiene y a no "
                     "aferrarte al poder."),
        },
    },
    "Uranus": {
        "Sun": {
            "conj": ("Urano cruza tu Sol, un tránsito poco frecuente de despertar: aparecen fuertes ganas de libertad, "
                     "de cambio y de ser tú sin concesiones. Los sucesos inesperados pueden abrir caminos nuevos; solo "
                     "no derribes todo de golpe por la novedad."),
            "soft": ("Urano apoya tu Sol: los cambios llegan de forma natural y te inspiran. Es un buen momento para "
                     "probar algo nuevo, renovar tu forma de vivir o descubrir talentos inesperados."),
            "hard": ("Urano sacude tu Sol: son posibles cambios de planes repentinos, inquietud y ganas de salirte del "
                     "marco. Este periodo afloja lo que quedó viejo, y ayuda distinguir una necesidad real de libertad "
                     "de una huida."),
        },
        "Moon": {
            "conj": ("Urano cruza tu Luna: tus sentimientos se vuelven cambiantes, y son posibles cambios inesperados "
                     "en casa o en la familia. Necesitas libertad emocional; date espacio y no temas a lo nuevo."),
            "soft": ("Urano apoya tu Luna: es más fácil soltar viejos hábitos emocionales y probar otro ritmo de vida. "
                     "Lo más probable es que los cambios en casa o en el día a día de este periodo te renueven."),
            "hard": ("Urano sacude tu Luna: son posibles nervios, cambios de ánimo y sucesos inesperados en la familia. "
                     "Ayudan la flexibilidad, los rituales estables y aceptar que no todo se puede controlar."),
        },
        "Ascendant": {
            "conj": ("Urano cruza tu Ascendente: te dan ganas de cambiar tu imagen, tu entorno o tu forma misma de "
                     "vivir. La gente puede notar algo nuevo en ti; vive este periodo como un experimento, no como una "
                     "huida."),
            "soft": ("Urano apoya tu Ascendente: es fácil probar cosas nuevas y conocer gente poco común. Ahora tu "
                     "originalidad atrae."),
            "hard": ("Urano sacude tu Ascendente: son posibles giros inesperados en las relaciones o ganas repentinas "
                     "de cambiarlo todo. Ayuda no actuar a la ligera y dejar tiempo para poner a prueba tus "
                     "decisiones."),
        },
        "Medium_Coeli": {
            "conj": ("Urano cruza tu MC: tu carrera puede cambiar de golpe, con una nueva dirección, una oferta "
                     "inesperada o ganas de trabajar a tu manera. Aprovecha este periodo para encontrar un trabajo que "
                     "te dé más libertad."),
            "soft": ("Urano apoya tu MC: aparecen en el trabajo ideas nuevas, tecnología u oportunidades poco comunes. "
                     "Tu originalidad se vuelve una ventaja profesional."),
            "hard": ("Urano sacude tu MC: son posibles cambios repentinos en el trabajo o en tus planes, o un choque "
                     "con las reglas o con quienes toman las decisiones. Ayuda tener un plan B y buscar la libertad que "
                     "de verdad ofrecen estos cambios."),
        },
        "Mercury": {
            "conj": ("Urano cruza tu Mercurio: tus pensamientos se vuelven más rápidos y originales, y aparecen ideas "
                     "inesperadas e interés por lo nuevo. Es un buen momento para aprender tecnología y cambiar tu "
                     "forma de pensar de siempre."),
            "soft": ("Urano apoya tu Mercurio: las revelaciones llegan con facilidad, y las conversaciones con gente "
                     "poco común te inspiran. Estos meses favorecen los conocimientos nuevos y las soluciones "
                     "creativas."),
            "hard": ("Urano sacude tu Mercurio: son posibles la tensión nerviosa, la atención dispersa y las noticias "
                     "inesperadas. Dale descanso a tu mente y no decidas con prisa."),
        },
        "Venus": {
            "conj": ("Urano se encuentra con tu Venus: aparecen ganas de novedad y de libertad en tus relaciones y tus "
                     "gustos. Son posibles contactos inesperados o cambios en una relación; haz lugar para lo nuevo sin "
                     "destruir lo valioso."),
            "soft": ("Urano y tu Venus están en armonía: las relaciones se sienten más frescas, y tu gusto por la "
                     "belleza se renueva. Estos meses favorecen los nuevos contactos y los experimentos creativos."),
            "hard": ("Urano y tu Venus están en tensión: son posibles cambios repentinos en las relaciones, necesidad "
                     "de espacio o gastos imprevistos. Ayuda hablar con sinceridad de lo que necesitas y no actuar a la "
                     "ligera."),
        },
        "Mars": {
            "conj": ("Urano toca tu Marte: tu energía se vuelve brusca, y aparecen impulsos de libertad y acciones "
                     "inesperadas. Es un buen momento para comienzos audaces; cuídate más con el riesgo y la "
                     "velocidad."),
            "soft": ("Urano apoya tu Marte: es fácil actuar de formas nuevas y romper hábitos viejos. Estos meses "
                     "favorecen un deporte nuevo, proyectos nuevos y cambios decididos."),
            "hard": ("Urano sacude tu Marte: son posibles la impulsividad, la impaciencia y los conflictos repentinos. "
                     "Ayudan el ejercicio físico y una pausa antes de los pasos bruscos."),
        },
        "Jupiter": {
            "conj": ("Urano toca tu Júpiter: aparecen oportunidades inesperadas, ascensos repentinos y ganas de ampliar "
                     "tu libertad. Es un buen momento para cambios audaces en tu visión del mundo, tus estudios o tus "
                     "viajes."),
            "soft": ("Urano apoya tu Júpiter: la suerte llega de donde no la esperabas. Estos meses favorecen las "
                     "nuevas direcciones y las ocasiones poco comunes."),
            "hard": ("Urano sacude tu Júpiter: son posibles cambios de planes repentinos y la tentación de arriesgarlo "
                     "todo. Comprueba qué tan sólida es una ocasión antes de saltar."),
        },
        "Saturn": {
            "conj": ("Urano cruza tu Saturno: las viejas estructuras y reglas se sacuden, y algo necesita renovarse. "
                     "Este periodo te ayuda a liberarte de lo que quedó demasiado estrecho sin perder la base."),
            "soft": ("Urano apoya tu Saturno: puedes sumar cambios con sensatez y sin destruir. Es un buen momento para "
                     "renovar tu trabajo, tu rutina o tus planes a largo plazo."),
            "hard": ("Urano sacude tu Saturno: son posibles cambios inesperados en tus obligaciones, en el trabajo o en "
                     "tu forma de vivir de siempre. Ayuda mantener la flexibilidad y buscar qué parte de lo nuevo puede "
                     "volverse apoyo."),
        },
        "Uranus": {
            "conj": ("Urano vuelve a su lugar en tu carta. Esto ocurre alrededor de los 84 años y cierra un gran ciclo "
                     "de libertad e individualidad. Es tiempo de mirar el camino recorrido y permitirte un paso audaz "
                     "más."),
            "soft": ("Urano apoya tu Urano natal: los cambios se sienten naturales, y es fácil renovar tu vida. Es un "
                     "buen momento para ideas audaces y decisiones frescas."),
            "hard": ("Urano pone a prueba tu Urano natal. Es un hito del ciclo (las cuadraturas, alrededor de los 21 y "
                     "los 63 años; la oposición, alrededor de los 42), en el que quieres con fuerza cambio y libertad. "
                     "Este periodo te ayuda a entender qué quieres de verdad y a cambiar lo que te resulta ajeno."),
        },
        "Neptune": {
            "conj": ("Urano toca tu Neptuno: los sueños y la búsqueda espiritual cobran vida de golpe, y son posibles "
                     "revelaciones e ideales nuevos. Es un buen momento para crear y cambiar tu visión del mundo."),
            "soft": ("Urano apoya tu Neptuno: la intuición y la imaginación se agudizan de forma inesperada. Estos "
                     "meses favorecen los descubrimientos creativos y espirituales."),
            "hard": ("Urano sacude tu Neptuno: son posibles la inquietud, la decepción con los ideales o intenciones "
                     "confusas. Ayuda apoyarte en rituales conocidos y no sacar conclusiones apuradas."),
        },
        "Pluto": {
            "conj": ("Urano toca tu Plutón: los cambios profundos se aceleran y pueden llegar de improviso. Este periodo "
                     "te ayuda a liberarte de lo viejo y descubrir en ti una fuerza nueva."),
            "soft": ("Urano apoya tu Plutón: las transformaciones profundas ocurren con más facilidad que de costumbre. "
                     "Es un buen momento para cambios que se vienen gestando hace tiempo."),
            "hard": ("Urano sacude tu Plutón: son posibles giros bruscos y la sensación de que lo viejo se derrumba. "
                     "Ayuda no resistirte a los cambios que ya empezaron y cuidarte."),
        },
    },
    "Neptune": {
        "Sun": {
            "conj": ("Neptuno cruza tu Sol: los límites se desdibujan, y crecen la sensibilidad, la ensoñación y la "
                     "necesidad de sentido. Es un periodo de inspiración y búsqueda espiritual; al mismo tiempo, "
                     "comprueba los hechos y cuida tus fuerzas."),
            "soft": ("Neptuno apoya tu Sol: se fortalecen la intuición, la imaginación creativa y la compasión. Es un "
                     "buen momento para el arte, la práctica espiritual y ayudar a otras personas."),
            "hard": ("Neptuno desdibuja tu Sol: son posibles la confusión, el cansancio o la decepción con algo que "
                     "parecía seguro. Este periodo te enseña a distinguir un sueño de una ilusión; ayuda no tomar "
                     "decisiones apuradas."),
        },
        "Moon": {
            "conj": ("Neptuno cruza tu Luna: tus sentimientos se hacen más hondos, tus sueños más vívidos, y captas más "
                     "el ánimo de los demás. Protege tus propios límites y date calma."),
            "soft": ("Neptuno apoya tu Luna: aparecen ternura, compasión y una percepción fina de tu gente cercana. Es "
                     "un buen momento para crear, descansar junto al agua o simplemente soñar."),
            "hard": ("Neptuno desdibuja tu Luna: son posibles sentimientos nublados, inquietud o ganas de esconderte de "
                     "la realidad. Ayudan los límites claros, una rutina de sueño y las conversaciones con gente de "
                     "confianza."),
        },
        "Ascendant": {
            "conj": ("Neptuno cruza tu Ascendente: la imagen que tienes de ti se suaviza y cambia, y la gente puede ver "
                     "en ti lo que quiere ver. Ayuda mantener el contacto con tu cuerpo y no perderte en las "
                     "expectativas ajenas."),
            "soft": ("Neptuno apoya tu Ascendente: tienes más encanto y sensibilidad, y percibes a la gente con más "
                     "facilidad. Es un buen momento para crear y expresarte con suavidad."),
            "hard": ("Neptuno desdibuja tu Ascendente: son posibles malentendidos en las relaciones o falta de claridad "
                     "sobre lo que quieres. Aclara los acuerdos y confía más en los hechos que en las impresiones."),
        },
        "Medium_Coeli": {
            "conj": ("Neptuno cruza tu MC: tu camino profesional puede volverse menos definido pero más inspirado. Te "
                     "atrae un trabajo con sentido, creativo, de ayuda o espiritual; ayuda no apurarte a sacar "
                     "conclusiones definitivas."),
            "soft": ("Neptuno apoya tu MC: tu trabajo puede llenarse de creatividad y sentido. Es un buen momento para "
                     "proyectos donde importan la imaginación, la compasión y la intuición."),
            "hard": ("Neptuno desdibuja tu MC: son posibles la incertidumbre en tu carrera o la decepción con tus "
                     "metas. Este periodo te ayuda a soltar lo que ya no es tuyo; revisa con cuidado promesas y "
                     "condiciones."),
        },
        "Mercury": {
            "conj": ("Neptuno cruza tu Mercurio: tu pensamiento se vuelve más imaginativo, y tu intuición, más fuerte. "
                     "Es un buen momento para crear, la poesía y la meditación; al mismo tiempo, revisa dos veces "
                     "hechos y acuerdos."),
            "soft": ("Neptuno apoya tu Mercurio: la imaginación y las palabras van de la mano, y entiendes más a fondo "
                     "a la gente. Estos meses favorecen la escritura, el arte y las conversaciones compasivas."),
            "hard": ("Neptuno desdibuja tu Mercurio: son posibles distracciones, malentendidos o trámites enredados. "
                     "Vuelve a preguntar, anota las cosas y no firmes nada con prisa."),
        },
        "Venus": {
            "conj": ("Neptuno se encuentra con tu Venus: el amor se vuelve más romántico, y tu gusto, más refinado. Son "
                     "posibles un enamoramiento profundo o la inspiración creativa; solo mira a la persona como es de "
                     "verdad."),
            "soft": ("Neptuno y tu Venus están en armonía: se fortalecen la ternura, la compasión y el sentido de la "
                     "belleza. Es un buen momento para el arte, la música y la cercanía suave."),
            "hard": ("Neptuno y tu Venus están en tensión: son posibles la idealización, la decepción o la falta de "
                     "claridad en las relaciones y el dinero. No te sacrifiques por un sueño y comprueba las "
                     "promesas."),
        },
        "Mars": {
            "conj": ("Neptuno cruza tu Marte: tu energía se vuelve más suave y cambiante, y tu motivación puede "
                     "flaquear. Es un buen momento para crear, bailar y ayudar a otras personas, no para pelear."),
            "soft": ("Neptuno apoya tu Marte: la intuición y la inspiración guían tus acciones. Estos meses favorecen "
                     "el arte, el movimiento y el trabajo por el bien de los demás."),
            "hard": ("Neptuno desdibuja tu Marte: son posibles el cansancio, la confusión o la sensación de que tus "
                     "esfuerzos se disuelven. Cuida tus fuerzas, ponte metas realistas y descansa más."),
        },
        "Jupiter": {
            "conj": ("Neptuno toca tu Júpiter: tu fe y tus sueños se amplían, y aparece una atracción por lo espiritual "
                     "y lo elevado. Es un buen momento para la inspiración y la generosidad; mira las promesas con "
                     "sobriedad."),
            "soft": ("Neptuno apoya tu Júpiter: la intuición te señala las oportunidades correctas, y la compasión "
                     "abre puertas. Estos meses favorecen la búsqueda espiritual y la creatividad."),
            "hard": ("Neptuno desdibuja tu Júpiter: es fácil creer en algo demasiado bueno para ser verdad. Comprueba "
                     "los hechos antes de invertir fuerzas o dinero."),
        },
        "Saturn": {
            "conj": ("Neptuno cruza tu Saturno: las estructuras firmes se ablandan, y los límites de siempre pueden "
                     "desdibujarse. Este periodo te ayuda a soltar la rigidez innecesaria y encontrar sentido en tus "
                     "obligaciones."),
            "soft": ("Neptuno apoya tu Saturno: el sueño y la disciplina trabajan juntos. Es un buen momento para dar "
                     "una forma real a una idea creativa o espiritual."),
            "hard": ("Neptuno desdibuja tu Saturno: son posibles la incertidumbre, la pérdida de apoyo o las dudas "
                     "sobre el camino elegido. Ayuda volver con suavidad a los ritmos diarios sencillos."),
        },
        "Uranus": {
            "conj": ("Neptuno toca tu Urano: los ideales y las ganas de libertad se entrelazan, y aparecen nuevas "
                     "visiones del futuro. Es un buen momento para experimentos creativos y espirituales."),
            "soft": ("Neptuno apoya tu Urano: la intuición sugiere soluciones poco comunes. Estos meses favorecen los "
                     "cambios inspirados."),
            "hard": ("Neptuno desdibuja tu Urano: son posibles la inquietud, las metas poco claras o las ganas de huir "
                     "de la realidad. Apóyate en pasos concretos más que en promesas vagas de cambio."),
        },
        "Neptune": {
            "conj": ("Neptuno vuelve a su lugar en tu carta, y el ciclo completo dura cerca de 165 años. Es el símbolo "
                     "de un gran círculo de sueños y búsqueda de sentido que se cierra."),
            "soft": ("Neptuno apoya tu Neptuno natal: la intuición y la compasión se hacen más hondas, y es más fácil "
                     "confiar en tu voz interior. Es un buen momento para crear y crecer espiritualmente."),
            "hard": ("Neptuno pone a prueba tu Neptuno natal. Es un hito del ciclo (la cuadratura, alrededor de los 41 "
                     "años), en el que se revisan los viejos sueños. Este periodo te ayuda a soltar ilusiones y "
                     "encontrar un sentido más hondo."),
        },
        "Pluto": {
            "conj": ("Neptuno toca tu Plutón: los cambios profundos ocurren en silencio, a través de los sentimientos, "
                     "los sueños y la intuición. Este periodo te ayuda a soltar viejos miedos."),
            "soft": ("Neptuno apoya tu Plutón: la renovación interior avanza con suavidad, sin crisis bruscas. Es un "
                     "buen momento para el trabajo espiritual y psicológico."),
            "hard": ("Neptuno desdibuja tu Plutón: son posibles preocupaciones vagas o la sensación de que algo "
                     "importante se escapa. Obsérvate con suavidad y no temas a la profundidad."),
        },
    },
    "Pluto": {
        "Sun": {
            "conj": ("Plutón cruza tu Sol, uno de los tránsitos más profundos: lo viejo queda atrás, y en su lugar "
                     "llegan una fuerza nueva y claridad sobre lo que quieres de la vida. El proceso puede ser intenso, "
                     "pero es justo lo que te da una fuerza interior nueva."),
            "soft": ("Plutón apoya tu Sol: aparecen concentración, fuerza de voluntad y capacidad de cambiar tu vida a "
                     "fondo. Es un buen momento para metas serias y trabajo interior."),
            "hard": ("Plutón presiona tu Sol: son posibles las luchas por el control, la presión de las circunstancias "
                     "o la necesidad de renunciar a algo importante. Este periodo reconstruye a fondo, y ayuda no "
                     "resistirte a cambios que ya tocan."),
        },
        "Moon": {
            "conj": ("Plutón cruza tu Luna: tus sentimientos se vuelven muy hondos, y suben a la superficie viejas "
                     "vivencias y temas de familia. Es un tiempo de renovación emocional, y el apoyo de un psicólogo o "
                     "de tu gente cercana puede valer especialmente."),
            "soft": ("Plutón apoya tu Luna: es más fácil entender tus sentimientos y soltar lo que te frenaba. Los "
                     "cambios emocionales de este periodo dan una fuerza honda."),
            "hard": ("Plutón presiona tu Luna: son posibles emociones fuertes, celos o tensión en la familia. Este "
                     "periodo saca a la luz lo oculto, así que cuídate como cuidarías a la persona que más quieres."),
        },
        "Ascendant": {
            "conj": ("Plutón cruza tu Ascendente: cambia tu forma misma de estar en el mundo, tu imagen, tu cuerpo, tu "
                     "manera de ser. La gente puede notar en ti una fuerza nueva; deja que la piel vieja se caiga."),
            "soft": ("Plutón apoya tu Ascendente: crecen tu fuerza interior y tu influencia sobre los demás. Es un buen "
                     "momento para cambiar lo que hace tiempo quieres cambiar en ti."),
            "hard": ("Plutón presiona tu Ascendente: son posibles relaciones difíciles, luchas por la influencia o la "
                     "sensación de presión. Este periodo te enseña a proteger tus límites y a no ceder tu poder."),
        },
        "Medium_Coeli": {
            "conj": ("Plutón cruza tu MC: tu carrera y tu rumbo en la vida se transforman a fondo. Son posibles más "
                     "influencia, un cambio de profesión o el cierre de una gran etapa; es tiempo de tomar el mando de "
                     "tu propio camino."),
            "soft": ("Plutón apoya tu MC: crece tu influencia en el trabajo, y puedes cambiar a fondo tu papel "
                     "profesional. Es un buen momento para metas ambiciosas y a largo plazo."),
            "hard": ("Plutón presiona tu MC: son posibles la presión en el trabajo, las crisis de poder o "
                     "circunstancias difíciles de influir. Este periodo te ayuda a soltar lo que cumplió su ciclo y "
                     "encontrar un trabajo de verdad tuyo."),
        },
        "Mercury": {
            "conj": ("Plutón cruza tu Mercurio: tu pensamiento se hace más hondo, y necesitas llegar al centro de las "
                     "cosas. Es un buen momento para investigar, la psicología y las conversaciones sinceras que "
                     "cambian puntos de vista."),
            "soft": ("Plutón apoya tu Mercurio: tu mente se vuelve penetrante, y tus palabras, convincentes. Estos "
                     "meses favorecen el estudio a fondo y las negociaciones importantes."),
            "hard": ("Plutón presiona tu Mercurio: son posibles pensamientos obsesivos, discusiones tensas o presión en "
                     "las conversaciones. Fíjate cuándo una idea da vueltas en círculo y dale descanso."),
        },
        "Venus": {
            "conj": ("Plutón se encuentra con tu Venus: tus sentimientos se vuelven hondos y fuertes, y las relaciones "
                     "se transforman. Es posible una cercanía apasionada; recuerda que el amor no necesita control."),
            "soft": ("Plutón y tu Venus están en armonía: la cercanía se hace más honda, y hay más sinceridad en las "
                     "relaciones. Es un buen momento para la honestidad en una relación y para revisar tus valores."),
            "hard": ("Plutón y tu Venus están en tensión: son posibles celos, sentimientos fuertes o crisis en las "
                     "relaciones y el dinero. Este periodo te enseña a distinguir el amor de la dependencia."),
        },
        "Mars": {
            "conj": ("Plutón toca tu Marte: crecen tu fuerza de voluntad y tu resistencia, y tus deseos se vuelven más "
                     "fuertes. Dirige esta energía potente a metas grandes y no a la pelea."),
            "soft": ("Plutón apoya tu Marte: aparece una fuerza honda y concentrada capaz de mover cosas difíciles. "
                     "Estos meses favorecen los proyectos ambiciosos y las prácticas corporales."),
            "hard": ("Plutón presiona tu Marte: son posibles conflictos, presión o la sensación de que tienes que "
                     "pelear. Evita los métodos de fuerza y protege tu cuerpo de la sobrecarga."),
        },
        "Jupiter": {
            "conj": ("Plutón toca tu Júpiter: tu impulso de crecer y tener influencia gana profundidad. Es un buen "
                     "momento para metas grandes; asegúrate de que tus ambiciones sigan siendo honestas."),
            "soft": ("Plutón apoya tu Júpiter: las oportunidades crecen gracias a la fuerza de tus convicciones. Estos "
                     "meses favorecen la formación, los negocios y los cambios hondos en tu visión del mundo."),
            "hard": ("Plutón presiona tu Júpiter: tus creencias y convicciones pueden chocar con la presión de las "
                     "circunstancias. Ayuda no imponer tu verdad ni rendirte a la de otra persona."),
        },
        "Saturn": {
            "conj": ("Plutón cruza tu Saturno: las estructuras de tu vida se reconstruyen a fondo, y algo viejo puede "
                     "terminar. Este periodo pide resistencia, aunque da una base nueva y sólida."),
            "soft": ("Plutón apoya tu Saturno: tienes fuerza para cambios hondos y duraderos. Es un buen momento para "
                     "reconstruir tu carrera o tu forma de vivir."),
            "hard": ("Plutón presiona tu Saturno: son posibles la presión, los finales o la sensación de que tus "
                     "apoyos cambian. Ayuda aceptar los cambios poco a poco y apoyarte en lo que de verdad es sólido."),
        },
        "Uranus": {
            "conj": ("Plutón toca tu Urano: tus ganas de libertad se transforman, y aparecen ideas radicales. Este "
                     "periodo te ayuda a cambiar lo que hace tiempo te frena."),
            "soft": ("Plutón apoya tu Urano: la renovación va a fondo y, al mismo tiempo, con libertad. Es un buen "
                     "momento para cambios audaces y bien pensados."),
            "hard": ("Plutón presiona tu Urano: son posibles sacudidas repentinas o la sensación de que el cambio se "
                     "sale de control. Ayuda mantener la flexibilidad y tu centro interior."),
        },
        "Neptune": {
            "conj": ("Plutón toca tu Neptuno: tus sueños e ideales cambian a fondo. Lo que crees se pone a prueba, y se "
                     "queda la fe que de verdad te ayuda."),
            "soft": ("Plutón apoya tu Neptuno: la intuición y la búsqueda espiritual se hacen más hondas. Es un buen "
                     "momento para el trabajo interior y una creatividad con sentido profundo."),
            "hard": ("Plutón presiona tu Neptuno: son posibles la decepción con los ideales o la niebla en torno a "
                     "cuestiones importantes. Suelta las ilusiones con suavidad, sin perder la fe."),
        },
        "Pluto": {
            "conj": ("Plutón vuelve a su lugar en tu carta, y el ciclo completo dura cerca de 248 años. Es el símbolo "
                     "de la renovación más honda, que ocurre a lo largo de generaciones y no dentro de una sola vida."),
            "soft": ("Plutón apoya tu Plutón natal: tu fuerza interior crece con calma, y es más fácil cambiar tu vida. "
                     "Es un buen momento para un trabajo profundo contigo."),
            "hard": ("Plutón pone a prueba tu Plutón natal. Es un hito de la edad madura, en el que surgen preguntas de "
                     "fuerza, control y sentido. Este periodo te ayuda a soltar lo viejo y encontrar un apoyo más "
                     "hondo."),
        },
    },
}

# --- el consejo principal de cada tránsito: TRANSIT_STEP[planeta][naturaleza] (sin repetir en una sección) --------
TRANSIT_STEP = {
    "Mars": {"conj": TME.MARS_STEP["conj"], "soft": TME.MARS_STEP["soft"], "hard": TME.MARS_STEP["hard"]},
    "Jupiter": {
        "conj": ["anuncia una meta que vienes guardando hace tiempo, porque ahora las puertas se abren con más facilidad",
                 "di que sí a un estudio, un viaje o un contacto que amplíe tu horizonte",
                 "anota las oportunidades nuevas y elige una o dos para no dispersarte"],
        "soft": ["envía solicitudes y pide un ascenso o apoyo, porque ahora tus posibilidades son mayores",
                 "invierte en estudios y nuevos contactos, porque darán fruto más adelante",
                 "permítete planear con más valentía de lo habitual"],
        "hard": ["antes de asumir compromisos nuevos, calcula con sobriedad tu tiempo, tus fuerzas y tu dinero",
                 "no prometas más de lo que puedes cumplir, aunque tengas ganas",
                 "fíjate dónde «más» no significa «mejor» y elige la calidad"],
    },
    "Saturn": {
        "conj": ["haz un plan para el próximo año o dos y divídelo en pasos mensuales",
                 "pon en orden lo que hace tiempo lo necesita (trámites, tu rutina, tus obligaciones)",
                 "suelta los compromisos que ya no son tuyos, para tener fuerzas para lo importante"],
        "soft": ["toma tareas a largo plazo (un estudio, un arreglo, un paso en la carrera), porque ahora tus esfuerzos "
                 "se afianzan",
                 "acuerda los asuntos serios y pon por escrito lo acordado",
                 "arma la rutina que quieres mantener mucho tiempo, porque ahora echa raíces con más facilidad"],
        "hard": ["baja la exigencia a algo realista y reconócete cada paso que completas",
                 "pide ayuda antes de que el cansancio pese demasiado",
                 "distingue un obstáculo real del miedo y trabaja con lo que se puede cambiar"],
    },
    "Uranus": {
        "conj": ["deja espacio libre en tu agenda para lo inesperado, para que los cambios no te saquen de rumbo",
                 "una vez por semana haz algo conocido de una forma nueva, por ejemplo cambia tu ruta o el orden de las "
                 "tareas",
                 "fíjate en las revelaciones repentinas y anótalas, porque señalan el camino"],
        "soft": ["prueba soluciones poco comunes, porque ahora funcionan",
                 "renueva un hábito o una regla que hace tiempo te pesa",
                 "conoce gente e ideas nuevas, porque abren caminos inesperados"],
        "hard": ["guarda un colchón de dinero y de tiempo para los cambios repentinos",
                 "no rompas todo de golpe; cambia un paso a la vez y mira el resultado",
                 "date más libertad por adelantado, para que no estalle como rebeldía"],
    },
    "Neptune": {
        "conj": ["deja tiempo para la calma, la creatividad o la práctica espiritual, porque ahora la inspiración está "
                 "cerca",
                 "comprueba los hechos antes de decisiones importantes, porque ahora es fácil ver lo que quieres ver",
                 "cuida tus fuerzas y tu sueño, porque ahora tienes más sensibilidad"],
        "soft": ["deja salir tu inspiración a través de la música, el arte o la ayuda a otras personas",
                 "confía en tu intuición en lo pequeño y compruébala en lo grande",
                 "busca tiempo para soñar, pero anota cuál será el primer paso real"],
        "hard": ["pon los acuerdos por escrito y no firmes nada importante con prisa",
                 "evita decidir entre la niebla del cansancio o la decepción; date tiempo",
                 "protege tus límites y no rescates a otras personas a costa tuya"],
    },
    "Pluto": {
        "conj": ["haz una lista de los hábitos y las cosas que ya no necesitas, y suelta uno",
                 "busca apoyo (gente, terapia) para los cambios profundos; no los atravieses a solas",
                 "permítete cambiar despacio, porque las transformaciones profundas no se llevan con la prisa"],
        "soft": ["emprende cambios profundos, porque ahora tienes fuerza para ellos",
                 "mira con sinceridad dónde cedes tu poder y recupéralo",
                 "confía en la sensación de que es hora de renovar algo de raíz"],
        "hard": ["fíjate en las luchas por el control y elige soltar al menos una cosa",
                 "protege tus límites con calma, sin una guerra",
                 "no retengas lo que ya está terminando; busca lo que nace en su lugar"],
    },
}
# Consejos de reserva cuando los de este planeta ya se usaron en la sección
TRANSIT_STEP_SPARE = {
    "conj": ["nombra la cuestión que más te preocupa ahora y planea un primer paso pequeño para mañana",
             "anota en pocas líneas qué está cambiando para ti ahora y vuelve a leer la nota en un mes",
             "reserva una hora para lo que más te importa ahora y no la llenes con nada más",
             "pregúntale a alguien de confianza qué cosas nuevas nota en ti y compáralo con tus propias impresiones"],
    "soft": ["fíjate en lo que ahora sale más fácil que de costumbre y dale un poco más de tiempo",
             "llega a acuerdos y empieza ahora, mientras las circunstancias están de tu lado",
             "pide lo que hace tiempo quieres, porque ahora es más probable que la respuesta sea «sí»",
             "convierte lo bueno que apareció en un hábito o un acuerdo, para que se quede después del tránsito"],
    "hard": ["reparte la carga en varias semanas y no te exijas todo a la vez",
             "habla de la tensión con alguien cercano en lugar de cargarla a solas",
             "cada noche anota una cosa que salió bien, para que la tensión no tape lo que hiciste",
             "deja para después lo secundario, para tener fuerzas para lo más importante"],
}

STEP_TITLE = "Tu año · tránsitos"
TIMELINE_EMPTY = "En estos 12 meses no hay aspectos a tu carta."
SKY_NOTE = ("Las posiciones las calcula la biblioteca Swiss Ephemeris (mediodía UTC). Cómo toca el cielo tu carta se "
            "explica en detalle en el paso «Tu año · tránsitos».")
SKY_NOTE_LINK = {"text": "«Tu año · tránsitos»", "step": STEP_TITLE, "key": None}

# Sin hora de nacimiento (notime.py)
NOTIME_NOTE = ("Sin una hora de nacimiento exacta, aquí solo se muestran los aspectos a los planetas de tu carta, "
               "excepto la Luna. Las casas, el Ascendente y el MC no se conocen, y la Luna avanza cerca de medio grado "
               "por hora, así que las fechas de sus tránsitos serían imprecisas.")
NOTIME_HOUSES = ("Sin hora de nacimiento no se conocen las casas de tu carta, así que no es posible ver qué áreas de tu "
                 "vida recorren ahora los planetas lentos. Sus aspectos a tus planetas están en los pasos «El cielo en "
                 "la fecha elegida» y «Los próximos 12 meses».")
NEXT_YEAR_TAB = "Los próximos 12 meses"
NOTIME_LINKS = ("«El cielo en la fecha elegida»", "«Los próximos 12 meses»")

# «¿Por qué?»
WHY_SKY = "{planet} en el cielo el {day} (mediodía UTC): {pos}"
WHY_SKY_ONLY = "{planet} en el cielo: {pos}"
WHY_HOUSE = ", tu casa {h}"
WHY_ASPECT = "{planet} en el cielo, {aspect}, {point} de tu carta; orbe {orb}"
WHY_EXACT = "Aspecto exacto: {d}, orbe {orb}"
WHY_NEAREST = "Máximo acercamiento: {d}, orbe {orb}"
WHY_SPAN = "Dentro del orbe de 3°: {span}"
WHY_RULE = ("un tránsito está en vigor mientras el ángulo entre el planeta del cielo y el punto de la carta se aleja del "
            "exacto como mucho 3°; la fecha exacta es cuando la diferencia es la menor")
WHY_HOUSE_RULE = ("un planeta del cielo recorre la casa de tu carta entre cuya cúspide y la siguiente cae su grado")
WHY_RETRO = ", retrógrado"
WHY_IN_CHART = " de tu carta:"
WHY_FROM, WHY_TO = "del {d}", "al {d}"

FRAGMENT_TABLES = ("TRANSIT_STEP", "TRANSIT_STEP_SPARE")

STEPS_LEAD = "Qué ayuda:"       # en «text» (búsqueda, recuento), como cards.STEPS_TITLE en español
WHY_SINCE, WHY_UNTIL = "desde el {d}", "hasta el {d}"      # cuando se conoce solo un extremo del periodo
