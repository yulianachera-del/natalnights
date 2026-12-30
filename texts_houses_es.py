"""«Las casas de tu carta» іспанською (етап 4 іспанської версії, частина 5, 26.12.2026).

Ті самі частини, що в українському кроці (houses.house_item, texts_houses_chart, texts_houses_art) і в англійському
(texts_houses_en): що таке дім (HOUSE_ABOUT + рядок куспіда — лише «Completo»), знак на куспіді й що він означає в
житті (HOUSE_LIFE за стихією знака: (життя, практичний крок)), перехоплені знаки, планети в домі, управитель і куди
він веде (RULER_IN_HOUSE[дім][дім управителя]), і «Qué ayuda» — куспід, кожна планета, управитель. Ключі українські:
доми 1–12, стихії «вогонь», «земля», «повітря», «вода». Нейтральна латиноамериканська іспанська, «tú», без
прикметників роду про того, хто читає.
"""

TITLE = "Las casas de tu carta"
INTRO = ("Las doce casas son las áreas de la vida, desde la personalidad y el dinero hasta la vocación y el mundo "
         "interior. La cúspide es el punto donde empieza una casa: el signo que está en ella muestra cómo entras en "
         "esa área. Los planetas en una casa la vuelven más notoria, y el regente de la casa (el planeta que rige el "
         "signo de la cúspide) muestra con qué otra área está ligada.")
LEVELS = ("Qué tan notoria es una casa depende de los planetas que tiene (el Sol y la Luna cuentan más) y de si es "
          "una casa angular: la 1, la 4, la 7 o la 10. La casa más fuerte (o las casas fuertes, si son varias) "
          "lleva un título más grande.")
STRONG_ONE = "la casa más fuerte"
STRONG_MANY = "casa fuerte"
ITEM_TITLE = "Casa {nth} — {sign}"

HOUSE_ABOUT = {
    1: "La casa 1 es tu manera de presentarte en el mundo: tu cuerpo, tus modales, la primera impresión que causas "
       "y tu forma de empezar cosas nuevas. Su don es la naturalidad: cuando no actúas un papel, la gente lo "
       "percibe sin palabras. También guarda una zona de crecimiento: notar cuándo actúas como te sale natural y "
       "cuándo por una costumbre que alguna vez te sirvió. Todo lo que te devuelve a tu propio cuerpo y a tu propio "
       "ritmo la sostiene.",
    2: "La casa 2 habla de aquello en lo que te apoyas: el dinero, las pertenencias, las sensaciones del cuerpo, "
       "las habilidades y tus propios valores. Su don es la capacidad de crear estabilidad con tus propias manos. "
       "La zona de crecimiento aquí es separar tu valor de la cifra en tu cuenta o de la opinión ajena, porque la "
       "sensación de «tengo todo lo que necesito» a menudo se apoya en algo más que el dinero.",
    3: "La casa 3 es tu entorno cercano: los pensamientos, las palabras, el aprendizaje, los vecinos, los hermanos "
       "y los viajes cortos. Guarda el don de la curiosidad y de conectar personas e ideas. La zona de crecimiento "
       "es no ahogarte en el flujo de información y escuchar lo que de verdad piensas; ayudan la conversación, la "
       "escritura y la costumbre de sorprenderte con las cosas de todos los días.",
    4: "La casa 4 es el punto más profundo de la carta: el hogar, la familia, las raíces y la sensación de refugio "
       "interior. Su don es un apoyo que puede sostenerte incluso cuando afuera todo tiembla. La zona de "
       "crecimiento es notar qué costumbres familiares llevas por inercia y cuáles eliges tú. Por eso vale la pena "
       "cuidar un lugar donde puedas ser tú, sin ningún papel.",
    5: "La casa 5 habla de la alegría de expresarte: la creatividad, el juego, el enamoramiento, los hijos y todo lo "
       "que haces de corazón. Su don es una vitalidad que aparece cuando te permites dejarte ver. La zona de "
       "crecimiento es crear por el gusto de hacerlo, no solo por el aplauso. Una buena pista aquí es aquello que "
       "te entusiasma tanto que pierdes la noción del tiempo.",
    6: "La casa 6 es la vida de todos los días: el trabajo, el cuidado del cuerpo, la rutina y las pequeñas tareas "
       "útiles. Aquí nace el don de una habilidad que crece con la repetición, junto con la capacidad de ser útil. "
       "La zona de crecimiento es no convertir el cuidado en autocrítica y dejar espacio para el descanso. Tu "
       "cuerpo es un buen consejero en esta área: a menudo es el primero en avisar que el ritmo de tu vida necesita "
       "cambiar.",
    7: "La casa 7 es donde te encuentras con el Otro: la pareja, el matrimonio, los acuerdos cercanos y también los "
       "desacuerdos abiertos. Su don es la capacidad de verte en el espejo de una relación y de crecer en pareja. "
       "Por eso la zona de crecimiento aquí es notar qué rasgos tuyos prefieres ver en tus parejas antes que en ti. "
       "Ayuda un equilibrio honesto entre el «yo» y el «nosotros».",
    8: "La casa 8 habla de la profundidad: la intimidad, la confianza, el dinero compartido, las pérdidas y la "
       "renovación. Su don es la fuerza para atravesar los cambios y salir con más experiencia y sabiduría. La zona "
       "de crecimiento es permitirte confiar sin perderte y soltar lo que ya terminó. Quizá notaste que después de "
       "los cambios más difíciles tenías más fuerza que antes.",
    9: "La casa 9 habla de la mirada amplia: tu visión del mundo, la fe, la educación superior, los viajes y la "
       "búsqueda de sentido. Su don es la capacidad de ver el conjunto e inspirar a otros con tu imagen del mundo. "
       "La otra cara de esta fuerza, y por eso la zona de crecimiento, es la tendencia a confundir tu verdad con la "
       "verdad, así que ayuda mantener abiertas tus convicciones. La sostienen los viajes, el estudio y las "
       "conversaciones con gente que piensa distinto.",
    10: "La casa 10 es el punto más alto de la carta: la vocación, la carrera, la reputación y tu aporte al mundo. "
        "Guarda el don de asumir responsabilidades y construir algo que dure más que un solo día. La zona de "
        "crecimiento es buscar un reconocimiento que vaya con tus propios valores, no solo con las expectativas "
        "ajenas. Una buena guía puede ser un trabajo al que te gustaría dedicarle años.",
    11: "La casa 11 habla de la comunidad: los amigos, la gente afín, los equipos y los sueños de futuro. Su don es "
        "la capacidad de reunir a la gente alrededor de una idea y la sensación de ser parte de algo más grande. La "
        "zona de crecimiento es seguir siendo tú dentro de un grupo y elegir sueños que de verdad sean tuyos. Vale "
        "la pena valorar a las personas con quienes tu futuro parece más cercano.",
    12: "La casa 12 es la parte más silenciosa de la carta: el mundo interior, los sueños, la soledad, la compasión y "
        "lo que actúa sin verse. Su don es la sensibilidad, la imaginación y la capacidad de sentir lo que queda sin "
        "decir. La zona de crecimiento es distinguir tus propios sentimientos de los que absorbiste de otros, y no "
        "disolverte en el dolor ajeno. La sostienen el silencio, la creatividad y el tiempo a solas contigo.",
}

# «En tu carta, el signo de la cúspide es {sign}, así que sueles entrar en {HOUSE_ENTRY} {SIGN_STYLE}.»
HOUSE_ENTRY = {
    1: "cada comienzo nuevo",
    2: "los asuntos de dinero y de valores",
    3: "el aprendizaje y la conversación",
    4: "la vida del hogar y la familia",
    5: "la creatividad y el amor",
    6: "el trabajo diario y el cuidado de ti",
    7: "la vida en pareja",
    8: "la intimidad y los cambios profundos",
    9: "la búsqueda de sentido y los viajes lejanos",
    10: "tu carrera y la vida pública",
    11: "la amistad y los proyectos compartidos",
    12: "el silencio y tu vida interior",
}
CUSP_LINE = "En tu carta, el signo de la cúspide es {sign}, así que sueles entrar en {entry} {style}."
CUSP = "{sign} en la cúspide: {life}"
CUSP_DOT = "{sign} está en la cúspide. {life}"        # cuando el texto ya tiene dos puntos

# El signo de la cúspide según su elemento: (cómo se ve en la vida, un paso práctico)
HOUSE_LIFE = {
    1: {
        "вогонь": ("Arrancas rápido: la primera impresión que causas es de energía, las decisiones se toman sobre la "
                   "marcha, y el aburrimiento te agota más que el cansancio.",
                   "empieza el día con movimiento o con una tarea corta que puedas terminar enseguida: eso le da "
                   "dirección a tu energía."),
        "земля": ("Entras en lo nuevo con cuidado: primero miras bien, después actúas con constancia y llegas hasta "
                  "el final; la gente suele percibir en ti calma y serenidad.",
                  "date tiempo para acostumbrarte a un lugar nuevo o a gente nueva, y no compares tu ritmo con el de "
                  "nadie."),
        "повітря": ("Haces amistades con facilidad, con una conversación o una broma, y la primera impresión que "
                    "causas es de viveza y sociabilidad.",
                    "cuando tengas que tomar una decisión sobre ti, háblala con alguien o escríbela: en palabras ves "
                    "con más claridad lo que quieres."),
        "вода": ("Primero percibes el ambiente y solo después te muestras; el ánimo de quienes te rodean se te "
                 "contagia rápido.",
                 "antes de una reunión importante o de un comienzo nuevo, date unos minutos de silencio para "
                 "distinguir tu propio ánimo del de los demás."),
    },
    2: {
        "вогонь": ("El dinero llega por la iniciativa: un proyecto propio, una propuesta audaz, algo que empezaste "
                   "antes que nadie; pero se va igual de rápido, por un impulso.",
                   "antes de una compra grande, espera un día, y para ganar dinero busca un trabajo donde el "
                   "resultado dependa de tu propia energía."),
        "земля": ("El dinero crece despacio pero seguro: con un trabajo constante, un oficio, cosas que se pueden "
                  "tocar con las manos.",
                  "lleva un registro sencillo de tus gastos y una pequeña reserva para imprevistos: te calma más que "
                  "cualquier promesa."),
        "повітря": ("Tus ingresos suelen estar ligados a las palabras, los contactos y las ideas: asesorías, "
                    "enseñanza, intermediación, varias fuentes de ingreso a la vez.",
                    "anota cada acuerdo de dinero, y de vez en cuando revisa cuántas de tus fuentes de ingreso "
                    "funcionan de verdad."),
        "вода": ("Tu relación con el dinero está muy ligada a lo que sientes: gastas más cuando hay ansiedad o "
                 "tristeza, y ahorras cuando te sientes a salvo.",
                 "nota de qué ánimo estás cuando compras, y compra cosas que de verdad te hagan sentir en casa."),
    },
    3: {
        "вогонь": ("Hablas con fuego y convicción, te entusiasman los temas nuevos, y los detalles aburridos te "
                   "cansan pronto.",
                   "antes de una conversación importante, anota tus tres ideas principales, para que el entusiasmo "
                   "no deje de lado lo esencial."),
        "земля": ("Piensas de manera práctica: aprendes mejor con ejemplos y con tu propia experiencia que con "
                  "teoría, y hablas al grano.",
                  "afianza lo que aprendes con la acción: prueba enseguida lo que leíste o escuchaste."),
        "повітря": ("Los pensamientos y las palabras son tu elemento natural: sostienes una conversación con "
                    "facilidad, aprendes rápido y te encanta intercambiar noticias.",
                    "ten al menos una fuente que leas con atención y hasta el final, y de vez en cuando tómate un "
                    "descanso del flujo de mensajes."),
        "вода": ("Recuerdas el ánimo de una conversación más que las palabras, y percibes bien cuando alguien no lo "
                 "dice todo.",
                 "para las conversaciones importantes, elige un lugar tranquilo y una persona de confianza, y "
                 "escribe primero los sentimientos difíciles."),
    },
    4: {
        "вогонь": ("Para ti, el hogar es un lugar de movimiento y calidez: visitas, celebraciones en familia, "
                   "arreglos o muebles que cambian de lugar; en tu familia se valoran la sinceridad y el entusiasmo.",
                   "arma en casa un rincón para un pasatiempo o para moverte, y habla de los desacuerdos familiares "
                   "cuando las emociones ya se calmaron."),
        "земля": ("Te importan un hogar propio, el orden y una casa bien llevada; tu familia suele transmitir "
                  "habilidades prácticas y sentido del deber.",
                  "invierte en tu hogar poco a poco y con sensatez: en cosas que usas a diario y en lo que te da "
                  "sensación de estabilidad."),
        "повітря": ("El hogar es un lugar de conversaciones, libros y gente; necesitas un espacio donde pensar y una "
                    "familia con la que puedas hablar de todo.",
                    "haz en casa un lugar para leer o conversar, y de vez en cuando pregúntale a tu familia por su "
                    "historia."),
        "вода": ("El hogar es ante todo un refugio emocional: percibes con finura el ánimo de tu familia, y los "
                 "recuerdos de la infancia te acompañan por mucho tiempo.",
                 "asegúrate de tener en casa un lugar donde nadie te moleste, y nota cuándo viejos sentimientos de "
                 "familia reviven en el presente."),
    },
    5: {
        "вогонь": ("La alegría llega a través del juego, la emoción y el escenario: te gusta dejarte ver, enamorarte "
                   "con intensidad y probar cosas nuevas.",
                   "busca algo donde puedas mostrarte (deporte, escenario, hablar en público) y no esperes el "
                   "«momento perfecto» para crear."),
        "земля": ("Creas con las manos y con el cuerpo: cocina, jardinería, manualidades, baile; en el amor valoras "
                  "la confiabilidad y el contacto más que las grandes palabras.",
                  "reserva un tiempo fijo para un pasatiempo con un resultado tangible, y permítete el placer sin "
                  "culpa."),
        "повітря": ("La alegría llega con las ideas, las conversaciones y el coqueteo ligero; tu creatividad suele "
                    "estar ligada a las palabras, la música o la fotografía.",
                    "comparte tu creatividad con la gente (publicaciones, un club, un proyecto en conjunto), porque "
                    "la respuesta de otros es lo que más te inspira."),
        "вода": ("La creatividad y el amor te tocan muy hondo: la música, las imágenes y las historias te conmueven "
                 "hasta las lágrimas, y enamorarte te llega al alma.",
                 "dales forma a tus sentimientos (un dibujo, una canción, un diario) y, en el amor, no te apresures "
                 "a darlo todo de una vez."),
    },
    6: {
        "вогонь": ("En el trabajo necesitas ritmo y tareas que sean un reto: la rutina aburre pronto, y cómo se "
                   "siente tu cuerpo depende del movimiento.",
                   "divide las tareas aburridas en tramos cortos de 20 a 30 minutos, y dale a tu cuerpo algo de "
                   "ejercicio cada día."),
        "земля": ("Trabajas bien con un plan y te gusta el trabajo bien hecho; tu cuerpo es sensible a tus hábitos "
                  "de sueño y de comida.",
                  "mantén una rutina estable, pero planea tu descanso con la misma seriedad que tu trabajo."),
        "повітря": ("Tu jornada está llena de conversaciones, mensajes y cambios de una tarea a otra; tus nervios se "
                    "cansan antes que tus músculos.",
                    "pon tus tareas en una lista para liberar la cabeza, y toma pausas sin el teléfono."),
        "вода": ("El ambiente en el trabajo te importa: en un equipo amable trabajas con entrega, y la tensión a tu "
                 "alrededor pronto se nota en cómo te sientes.",
                 "nota cómo reacciona tu cuerpo ante los conflictos, y no tomes tareas ajenas solo por lástima."),
    },
    7: {
        "вогонь": ("Te atraen las parejas audaces y de mucho brillo, y las relaciones avanzan rápido y con pasión; "
                   "las discusiones pueden ser intensas pero cortas.",
                   "en una pelea, haz una pausa antes de responder, y no olvides decirle en voz alta a la otra persona "
                   "que la valoras."),
        "земля": ("En la pareja valoras la confiabilidad, los planes compartidos y las cosas que hacen juntos; "
                  "primero observas largo rato, pero después construyes una relación para años.",
                  "acuerda con la otra persona cosas concretas (dinero, tareas de la casa, tiempo en común) y no pospongas "
                  "la conversación sobre lo que no te convence."),
        "повітря": ("Necesitas una pareja con quien conversar: los intereses compartidos, la igualdad y el respeto "
                    "por el espacio personal importan muchísimo.",
                    "en tu relación, habla no solo de ideas sino también de sentimientos, y di con honestidad cuánta "
                    "libertad necesitas."),
        "вода": ("Para ti, una relación es cercanía emocional: percibes a fondo a la otra persona y buscas a alguien con "
                 "quien sentirte a salvo.",
                 "di con claridad lo que necesitas en lugar de esperar a que lo adivinen, y nota cuándo cuidar a la "
                 "otra persona desplaza el cuidado de ti."),
    },
    8: {
        "вогонь": ("Atraviesas las crisis de forma activa: actúas en cuanto algo se rompe y empiezas de nuevo "
                   "pronto; en la intimidad valoras la pasión y la franqueza.",
                   "en los momentos difíciles, primero suelta las emociones con movimiento, y solo después toma "
                   "decisiones sobre el dinero compartido o las relaciones."),
        "земля": ("El dinero compartido, los préstamos, las herencias y los seguros te piden claridad y orden; la "
                  "confianza en la intimidad crece a partir de actos confiables.",
                  "pon por escrito las finanzas compartidas y revísalas cada pocos meses."),
        "повітря": ("Los cambios se viven con más facilidad cuando puedes hablar de lo que pasó y encontrar una "
                    "explicación; el dinero y la intimidad los acuerdas con palabras.",
                    "en una crisis, habla con alguien de confianza, y recuerda que entender algo no es lo mismo que "
                    "sentirlo y soltarlo."),
        "вода": ("Los cambios profundos te afectan con fuerza: las pérdidas y las despedidas te duran mucho, pero la "
                 "intimidad para ti es casi una fusión.",
                 "date tiempo para el duelo después de un final, y conserva dinero y espacio propios incluso en tus "
                 "relaciones más cercanas."),
    },
    9: {
        "вогонь": ("Buscas sentido a través de la aventura: viajes, maestros nuevos, ideas audaces que quieres "
                   "compartir.",
                   "planea al menos un viaje o un estudio nuevo al año, y pon a prueba tus convicciones en la "
                   "práctica."),
        "земля": ("Tu visión del mundo es práctica: confías en lo que probó la experiencia, y valoras el estudio "
                  "cuando te da una profesión o una habilidad.",
                  "elige cursos con un resultado concreto, y de vez en cuando lee algo fuera de tus ideas de "
                  "siempre."),
        "повітря": ("Te inspiran las ideas, los libros, los idiomas y las conversaciones con gente de otros países; "
                    "tu visión del mundo toma forma en el intercambio de pensamientos.",
                    "aprende un idioma o una cultura que te interese, y comenta lo que lees con alguien que piense "
                    "distinto."),
        "вода": ("Sientes el sentido con el corazón: la fe, la búsqueda espiritual, la música y el arte de otros "
                 "pueblos te llegan más hondo que las teorías.",
                 "en los viajes, deja tiempo simplemente para estar en un lugar nuevo, y pon a prueba tus "
                 "convicciones con tu propia experiencia y no solo con las palabras de otros."),
    },
    10: {
        "вогонь": ("En tu carrera necesitas una meta que se vea de lejos y libertad para actuar; tomas la iniciativa "
                   "con naturalidad y guías a otros.",
                   "ponte metas profesionales con un plazo claro, y elige un trabajo donde veas el resultado de tus "
                   "propias decisiones."),
        "земля": ("Tu carrera se construye paso a paso: valoras un estatus ganado con trabajo, y la estabilidad más "
                  "que un ascenso rápido.",
                  "haz un plan para varios años, y celebra cada etapa que completas, no solo la meta final."),
        "повітря": ("Tu profesión suele estar ligada a las personas, la información y las ideas: negociación, "
                    "medios, enseñanza, asesoría; tu reputación crece a través de tus contactos.",
                    "cultiva tus contactos profesionales, y aprende a explicar en pocas palabras en qué puedes ser "
                    "útil."),
        "вода": ("Te importa que tu trabajo tenga un sentido emocional: ayudar, cuidar, crear; tu reputación se "
                 "apoya en la confianza de la gente.",
                 "busca un trabajo que le hable a tu corazón, y protege tus límites para que el trabajo no se lleve "
                 "todas tus fuerzas."),
    },
    11: {
        "вогонь": ("Para ti, los amigos son un equipo con el que empezar algo: deporte, proyectos, viajes; a menudo "
                   "eres quien inspira al grupo.",
                   "súmate a proyectos compartidos donde puedas tomar la delantera, y escucha con atención las "
                   "ideas de los demás."),
        "земля": ("Tus amistades son pocas y duraderas: valoras a la gente con la que puedes contar, y las "
                  "comunidades con una meta concreta.",
                  "dedica tu tiempo a unos pocos lazos probados, y divide tus sueños de futuro en pasos reales."),
        "повітря": ("Tienes muchas personas conocidas y grupos de interés: clubes, comunidades en línea, gente afín "
                    "de distintos campos.",
                    "de vez en cuando revisa qué comunidades te apoyan de verdad, y deja las que solo te quitan "
                    "tiempo."),
        "вода": ("En las amistades buscas cercanía de corazón: un grupo es casi una familia para ti, y te importa "
                 "que haya calidez.",
                 "elige un círculo donde puedas mostrar tu lado vulnerable, y nota cuándo cargas con los problemas "
                 "ajenos solo por sentido del deber."),
    },
    12: {
        "вогонь": ("Tu mundo interior guarda muchos deseos que no siempre muestras; tu fuerza se recupera mejor con "
                   "paseos a solas, deporte por tu cuenta o una creatividad tranquila.",
                   "cada semana, planea un tiempo solo para ti, en el que puedas moverte y no tengas que explicarle "
                   "nada a nadie."),
        "земля": ("Te recuperas a través del cuerpo y del silencio: el sueño, la naturaleza, un trabajo manual "
                  "sencillo sin nadie que mire.",
                  "cuida un sueño regular y el tiempo en la naturaleza, y escribe tus preocupaciones: en papel se "
                  "vuelven más concretas y más pequeñas."),
        "повітря": ("En el silencio tus pensamientos no se callan: reflexionas mucho a solas, y tus mejores ideas "
                    "suelen llegar antes de dormir.",
                    "ten una libreta junto a la cama, y de vez en cuando date días sin noticias ni redes sociales."),
        "вода": ("Tienes una gran sensibilidad para lo que no se ve: los sueños, la intuición, el ánimo de los "
                 "demás; para ti la soledad es una manera de recuperarte, no una huida.",
                 "después de lugares llenos de gente, date tiempo para recuperarte (una ducha, música, silencio) y "
                 "aprende a distinguir qué sentimientos son tuyos y cuáles absorbiste de otros."),
    },
}

# Signos interceptados: un signo entero dentro de la casa, sin cúspide propia
INTERCEPTED_LINE = ("Dentro de esta casa queda entero un signo más: {sign}. Se llama interceptado porque ninguna "
                    "cúspide cae en él, así que en esta área aprendes con la experiencia a actuar {style}. El regente "
                    "de este signo, {planet} ({sign_loc}, casa {nth}), también influye en esta casa.")
INTERCEPTED_TWO = ("Dentro de esta casa quedan enteros dos signos más: {sign1} y {sign2}. Se llaman interceptados "
                   "porque ninguna cúspide cae en ellos: sus cualidades se abren en esta área no de inmediato, sino "
                   "con la experiencia. Los regentes de estos signos, {planet1} ({sign_loc1}, casa {nth1}) y "
                   "{planet2} ({sign_loc2}, casa {nth2}), también influyen en esta casa.")

# Planetas en la casa
PLANETS_ONE = "Aquí está {planet} {loc}, que trae a esta área {gift}."
PLANETS_TWO = "Aquí hay dos planetas."
PLANETS_TWO_SAME = "Aquí hay dos planetas, los dos {loc}."
PLANETS_MANY = ("Aquí se reunieron {count} planetas: es una de las áreas más concurridas de tu carta, y hacia ella "
                "fluye mucha de tu fuerza.")
PLANETS_MANY_SAME = "Todos están {loc}."
COUNT = {3: "tres", 4: "cuatro", 5: "cinco", 6: "seis", 7: "siete", 8: "ocho", 9: "nueve", 10: "diez"}
ADDS_FIRST = "{Planet}{loc} trae {gift}"
ADDS_NEXT = "{planet}{loc}, {gift}"

# Una casa vacía, en breve; las variantes se turnan entre las casas vacías de la carta
EMPTY = (
    "Aquí no hay planetas: esta área vive con más calma, y su historia la cuenta el regente.",
    "Aquí no hay planetas: esta área se abre poco a poco, con la experiencia, y el regente da la pista.",
    "Esta casa está vacía, algo común en cualquier carta: su tema lo revela el regente.",
    "Sin planetas, esta área rara vez se vuelve el centro de los acontecimientos; hacia dónde fluye su energía se "
    "ve por el regente.",
)

RULER = "El regente es {planet} {sign_loc}, en la casa {nth}. {text}"
RULER_SAME = "El regente es {planet}, aquí mismo, en la casa {nth}. {text}"
RULER_TRAD = "El regente tradicional es {planet} {sign_loc}, en la casa {nth}. {text}"
RULER_TRAD_SAME = ("El regente tradicional es {planet} {sign_loc}, también en la casa {nth}, así que el lazo entre "
                   "estas áreas es especialmente fuerte.")
RULER_FALLBACK = "La energía de esta casa se dirige hacia {area}."

# El regente de la casa X está en la casa Y: RULER_IN_HOUSE[X][Y]
RULER_IN_HOUSE = {
    1: {
        1: "Tu energía vuelve a ti: tu personalidad, tu cuerpo y tu propio camino son uno de los temas principales "
           "de tu vida. Eso te da un sentido fuerte de ti; solo vale la pena notar de vez en cuando dónde la "
           "independencia se vuelve soledad.",
        2: "Lo más probable es que te afirmes a través de lo que creas y tienes: tus habilidades, el dinero, las "
           "cosas. Tu amor propio se fortalece cuando te apoyas en tus propios recursos, y ayuda notar que tu valor "
           "no es igual a tu riqueza.",
        3: "A menudo te encuentras a través de las palabras, el aprendizaje y los lazos con quienes te rodean. Una "
           "conversación, un texto o una habilidad nueva se vuelven tu manera de contarle al mundo quién eres.",
        4: "Tu personalidad crece desde tus raíces: el hogar, la familia y un refugio interior influyen mucho en "
           "cómo te sientes en el mundo. Quizá notaste que tu fuerza aparece cuando en casa todo está en su lugar.",
        5: "Te abres de la manera más plena a través de la creatividad, el juego y el amor. Cuando haces algo de "
           "corazón, te pareces más a ti, así que la alegría puede ser para ti una verdadera guía.",
        6: "Puedes mostrarte bien a través de tu trabajo, tu habilidad y tu utilidad. El trabajo y tu ritmo diario "
           "dan forma a tu personalidad, y vale la pena cuidar que ese ritmo deje lugar para cuidarte.",
        7: "Te conoces a través de los demás: la pareja y los acuerdos cercanos parecen tener un gran papel en tu "
           "vida. Tu recurso es la capacidad de llegar a acuerdos; tu zona de crecimiento es no darles a otros el "
           "derecho de decidir quién deberías ser.",
        8: "Tu camino pasa por la profundidad: las crisis, la intimidad y la renovación pueden darte más fuerza y "
           "sabiduría. Ayuda notar que cada final deja espacio para una etapa nueva de la vida.",
        9: "Creces a través de la búsqueda de sentido, el estudio y los viajes. Necesitas un horizonte amplio, y "
           "cuanto más amplia se vuelve tu imagen del mundo, más confianza sientes en él.",
        10: "Tu personalidad se dirige hacia una vocación y un papel visible en el mundo. Los logros te importan, y "
            "los que más te alegran son aquellos en los que te reconoces, no solo los que cumplen expectativas "
            "ajenas.",
        11: "Te encuentras con facilidad entre gente afín y en los sueños de futuro. La amistad y los proyectos "
            "compartidos te fortalecen, y la zona de crecimiento es conservar tu propia voz incluso en el equipo "
            "más cercano.",
        12: "Parte de tu fuerza puede estar oculta: mucho de lo importante pasa en tu mundo interior, en el silencio "
            "y en la imaginación. Vale la pena darte tiempo a solas, porque ahí suele aparecer la respuesta a "
            "quién eres.",
    },
    2: {
        1: "Tus recursos están muy ligados a ti: el dinero y los valores suelen llegar por tu iniciativa personal y "
           "tus talentos. Ayuda notar que ganas mejor cuando actúas a tu manera.",
        2: "El tema de los recursos se sostiene solo: sabes crear tu propia estabilidad y cuidar lo que "
           "construiste. Es un gran apoyo; solo vale la pena no confundir la seguridad con la resistencia a "
           "cambiar algo.",
        3: "Los recursos pueden llegar a través de las palabras, el conocimiento y los contactos: enseñanza, "
           "escritura, comercio, intermediación. Tus ideas y tu capacidad de explicar tienen un valor real, y vale "
           "la pena reconocerlo.",
        4: "El sentido de tu propio valor está ligado al hogar y a la familia: una propiedad, un negocio familiar o "
           "simplemente un lugar propio y acogedor. Quizá notaste que un hogar seguro te importa más que cualquier "
           "suma de dinero.",
        5: "El dinero y los valores se entrelazan con la creatividad y la alegría: lo que te encanta hacer puede "
           "volverse una fuente de ingresos. La zona de crecimiento es distinguir la generosidad del corazón del "
           "riesgo por la emoción.",
        6: "Los recursos llegan sobre todo con el trabajo diario y la habilidad. Sabes ganar dinero con dedicación, "
           "y vale la pena recordar que la salud y el descanso también son parte de tu capital.",
        7: "Tus recursos están ligados a tus socios o a tu pareja: los negocios en conjunto, los clientes o el "
           "matrimonio pueden influir mucho en tu bienestar. Ayuda cuidar que tus propios valores no se pierdan en "
           "los acuerdos de dinero.",
        8: "Tu dinero propio a menudo se vuelve compartido: préstamos, herencias, el dinero de una pareja o la "
           "confianza en los negocios. Tu recurso es la capacidad de manejar recursos ajenos; la zona de "
           "crecimiento es mantener límites claros entre lo tuyo y lo compartido.",
        9: "Tus valores están muy ligados a tu visión del mundo, al estudio y a los horizontes lejanos: la "
           "educación, los lazos con el extranjero o la enseñanza pueden darte ingresos. Tu sensación de tener "
           "suficiente a menudo se mide más en sentido que en dinero.",
        10: "Los recursos llegan sobre todo a través de tu carrera y tu reputación profesional. Puedes ganar bien "
            "con tu trabajo, y el ingreso que más te satisface es el que va con tus valores.",
        11: "Los recursos están ligados a los amigos, las comunidades y los planes de futuro: un equipo o un "
            "círculo de conocidos puede sostener tu bienestar. Vale la pena invertir en lo que acerca tus sueños.",
        12: "Tu relación con el dinero y los valores tiene un lado silencioso e interior: los recursos pueden "
            "llegar a través de la creatividad, la ayuda a otros o un trabajo que no se ve. Ayuda notar cuándo la "
            "generosidad se vuelve renuncia a ti.",
    },
    3: {
        1: "Tu mente y tus palabras son parte de tu imagen: la gente suele reconocerte por cómo hablas y piensas. "
           "Es un don para convencer; solo vale la pena dejar espacio para escuchar a otros.",
        2: "Tus ideas y tus conocimientos quieren un uso práctico: sabes convertir las ideas en un recurso. Ayuda "
           "notar cuáles de tus conocimientos ya valen más de lo que sueles pensar.",
        3: "El tema de la comunicación y el aprendizaje se refuerza: lo más probable es que tengas un don natural "
           "para conversar, estudiar y llevar mensajes. El don es una curiosidad viva; la zona de crecimiento es "
           "terminar lo que empezaste antes de entusiasmarte con algo nuevo.",
        4: "Tus pensamientos y conversaciones están muy ligados al hogar y a la familia: muchas charlas importantes "
           "ocurren entre los tuyos. Quizá notaste que piensas mejor donde te sientes en casa.",
        5: "Las palabras y la mente se vuelven una manera de crear: sabes contar una historia, jugar con las "
           "palabras y captar la atención. Vale la pena darles un escenario a tus ideas: escritura, enseñanza o "
           "simplemente historias para tus seres cercanos.",
        6: "Tu mente se dirige a lo práctico: el análisis, la organización, el trabajo diario con información. Es "
           "un don para ser útil; la zona de crecimiento es no darles vueltas y vueltas a las pequeñas "
           "preocupaciones.",
        7: "Parece que piensas mejor en diálogo: tus parejas y las personas con quienes conversas afinan tus "
           "ideas. Tu recurso es la capacidad de llegar a acuerdos con palabras; ayuda notar cuándo aceptas algo "
           "solo por mantener la paz.",
        8: "Tu mente busca la profundidad: los secretos, la psicología, las conversaciones difíciles. Puedes hablar "
           "de lo que otros callan, y quienes te rodean sienten que de verdad les escuchas.",
        9: "Los pensamientos de todos los días llevan a las grandes preguntas: de la conversación y la lectura "
           "pasas a una visión del mundo y a la filosofía. El don es la capacidad de explicar lo complicado; vale "
           "la pena contrastar tus conclusiones con otras miradas.",
        10: "Las palabras y el conocimiento trabajan para tu carrera: la comunicación, la escritura, la enseñanza "
            "o los medios pueden volverse un apoyo profesional. Tu voz tiene peso cuando la respaldan tus propias "
            "convicciones.",
        11: "Tus pensamientos y conversaciones están ligados a los amigos y las comunidades: encuentras gente afín "
            "con facilidad e intercambias ideas en un círculo. Ayuda notar qué conversaciones te acercan a tu "
            "propio futuro.",
        12: "Gran parte de tu pensamiento ocurre por dentro: la imaginación, los sueños, la reflexión en silencio. "
            "Las palabras vienen de muy hondo, y escribir o llevar un diario puede ayudarte a escucharte.",
    },
    4: {
        1: "La familia y las raíces se notan en tu personalidad: parece que llevas tu hogar contigo, y la gente a "
           "menudo lo percibe en tu manera de ser. Ayuda notar qué rasgos familiares eliges de forma consciente y "
           "cuáles vives por costumbre.",
        2: "El hogar y la familia están muy ligados a tus recursos: una propiedad, el apoyo de la familia o un "
           "hogar propio te dan sensación de estabilidad. Vale la pena invertir en un lugar donde sientas una paz "
           "verdadera.",
        3: "La vida en casa se entrelaza con la conversación, el aprendizaje y las personas más cercanas: los "
           "hermanos, los vecinos y los parientes tienen un papel notorio. Bien puede ser que tu hogar esté siempre "
           "lleno de conversaciones, libros y visitas.",
        4: "El tema del hogar se sostiene solo y es fuerte: tus raíces te dan un apoyo profundo. Vale la pena "
           "cuidar tu refugio, porque de ahí sacas fuerza para todo lo demás.",
        5: "El hogar puede ser para ti un lugar de alegría, creatividad e hijos. Tu fuerza llega sobre todo cuando "
           "en casa puedes jugar, crear y amar, y no solo cumplir con tus deberes.",
        6: "La vida en casa está ligada al trabajo diario y al cuidado: tu hogar puede ser a la vez lugar de "
           "trabajo y espacio para hábitos de cuidado. Ayuda notar cuándo cuidar a todos deja poco lugar para "
           "cuidarte.",
        7: "Tu sensación de hogar está ligada a la pareja: una persona cercana a menudo se vuelve tu refugio. Tu "
           "recurso es la capacidad de crear un bienestar compartido; la zona de crecimiento es no buscar en tu "
           "pareja todo tu apoyo.",
        8: "Tus raíces pueden tener una historia profunda y difícil: secretos de familia, herencias o pérdidas que "
           "viviste influyen en tu sensación de hogar. Trabajar con ese pasado puede volverse una fuente de gran "
           "fuerza.",
        9: "Tu sensación de hogar está ligada a horizontes lejanos: otro país, otra cultura o tu propia visión del "
           "mundo pueden volverse un verdadero refugio. Ayuda notar dónde te sientes en casa incluso lejos de donde "
           "naciste.",
        10: "El hogar y la carrera están muy entretejidos: tu familia puede influir en la elección de tu vocación, "
            "y los logros profesionales, en tu sensación de apoyo. Vale la pena encontrar un equilibrio, para que "
            "un área no le quite toda la fuerza a la otra.",
        11: "Los amigos y la gente afín pueden volverse para ti una segunda familia. Para ti, el hogar es donde "
            "compartes valores y sueños, y vale la pena valorar ese círculo.",
        12: "Tus raíces tienen un lado silencioso y oculto: sentimientos e historias de familia de los que no "
            "siempre se habla. El tiempo a solas, la memoria y el trabajo interior te ayudan a encontrar un apoyo "
            "profundo y firme.",
    },
    5: {
        1: "La creatividad y la alegría son parte de tu personalidad: la gente nota tu vitalidad y tus ganas de "
           "jugar. Te abres mejor cuando te permites dejarte ver, y para eso no necesitas esperar una ocasión "
           "especial.",
        2: "La creatividad y el placer pueden volverse un recurso: un pasatiempo que da ingresos, o la capacidad de "
           "disfrutar las cosas sencillas. Ayuda notar cuándo gastar en placeres de verdad te llena y cuándo solo "
           "te distrae.",
        3: "La alegría suele llegar a través de las palabras, el aprendizaje y la conversación: historias, cartas, "
           "juegos de ingenio. Tu creatividad quizá sale con más facilidad al escribir o al conversar con tus seres "
           "cercanos.",
        4: "La creatividad y la alegría están muy ligadas al hogar: los hijos, las celebraciones en familia o un "
           "taller acogedor en casa. Parece que te resulta más fácil crear donde te sientes a salvo.",
        5: "La creatividad y la alegría ocupan un lugar especialmente notorio en tu vida: necesitas espacio para el "
           "juego, el amor y la expresión. Vale la pena alimentar este don con regularidad, no solo cuando sobra "
           "tiempo.",
        6: "Tu creatividad quiere volverse un oficio: puedes convertir la inspiración en una habilidad de todos los "
           "días. La zona de crecimiento es no convertir lo que amas en un deber más, y dejar en ello espacio para "
           "el juego.",
        7: "La alegría y la creatividad florecen en una relación: el amor, los proyectos en conjunto o una alianza "
           "creativa pueden inspirarte más que nada. Ayuda notar cuándo creas para ti y cuándo para agradar a tu "
           "pareja.",
        8: "Tu creatividad y tu amor tienen profundidad y fuerza: puedes poner en ellos todo tu corazón. Tus "
           "pasiones pueden ser intensas, y esa pasión se vuelve un recurso cuando deja lugar para la confianza y "
           "la ligereza.",
        9: "La alegría está ligada a los horizontes amplios: los viajes, el estudio, las culturas y las ideas "
           "nuevas te inspiran a crear. Quizá notaste que te enamoras de lo que amplía tu imagen del mundo.",
        10: "La creatividad puede volverse parte de tu vocación: lo que haces de corazón puede ganar "
            "reconocimiento. Vale la pena conservar en tu trabajo profesional la alegría que alguna vez te llevó "
            "hacia él.",
        11: "La alegría llega a través de los amigos y las comunidades: creatividad, juegos y celebraciones con "
            "gente afín. Los amigos pueden volverse público y coautores de tus planes, y vale la pena valorar ese "
            "círculo.",
        12: "Tu creatividad tiene un lado silencioso e interior: la imaginación, los sueños y las horas a solas a "
            "menudo dan vida a tus mejores ideas. Ayuda darte tiempo para crear sin público, solo para ti.",
    },
    6: {
        1: "El trabajo diario y el cuidado del cuerpo se notan en tu imagen: la gente puede ver en ti a alguien que "
           "hace que las cosas pasen. Cómo te sientes está muy ligado al ritmo de tu día, así que vale la pena "
           "darle a ese ritmo una forma que te siente bien.",
        2: "El trabajo y los recursos están muy ligados: puedes ganar dinero con dedicación y habilidad. Ayuda "
           "recordar que la salud también es un recurso, e invertir en ella no menos que en tu trabajo.",
        3: "Tu trabajo diario está ligado a las palabras y los contactos: correspondencia, aprendizaje, viajes, "
           "intercambio de información. Quizá trabajas mejor cuando tu rutina deja lugar para el movimiento y para "
           "conversaciones nuevas.",
        4: "El trabajo y el hogar están muy entrelazados: trabajo a distancia, un negocio familiar o el cuidado de "
           "parientes. La zona de crecimiento es separar el tiempo de trabajo del tiempo de casa, para que el hogar "
           "siga siendo un lugar de descanso.",
        5: "Las tareas de todos los días salen mejor cuando tienen alegría y creatividad. Necesitas un trabajo "
           "donde puedas jugar e inventar, y no solo seguir instrucciones.",
        6: "El tema del trabajo y del cuidado de ti se refuerza: sabes construir hábitos útiles. Este don te "
           "sostiene cuando tu rutina deja espacio para el descanso, no solo para los deberes.",
        7: "Tu trabajo suele estar ligado a otras personas: socios, colegas, clientes. Puedes trabajar bien en "
           "pareja, y ayuda notar cuándo ayudar a otra persona te quita fuerza para tus propias tareas.",
        8: "El trabajo diario puede tocar temas profundos: psicología, finanzas, trabajo con crisis. Tu cuerpo "
           "puede sentir el estrés con fuerza, así que vale la pena tomarte la recuperación tan en serio como el "
           "trabajo.",
        9: "Tu trabajo busca sentido y un horizonte amplio: estudio, enseñanza, lazos con el extranjero. Te importa "
           "entender por qué haces lo que haces, y esa comprensión te da fuerza para el día a día.",
        10: "El trabajo diario lleva a una carrera: tu dedicación y tu habilidad pueden hacerse visibles. Solo vale "
            "la pena cuidar que la ambición no le quite a tu cuerpo el tiempo de descanso.",
        11: "Tu trabajo está ligado a equipos y comunidades: proyectos en conjunto, voluntariado, colegas afines. "
            "Ayuda buscar un círculo donde el trabajo de cada día acerque un sueño compartido.",
        12: "Tu trabajo suele tener un lado silencioso: trabajo tras bambalinas, en papeles de apoyo o donde hace "
            "falta compasión. Vale la pena escuchar a tu cuerpo, porque puede avisarte en silencio cuándo necesitas "
            "una pausa.",
    },
    7: {
        1: "La vida en pareja está muy ligada a tu personalidad: las relaciones dan forma, de manera notoria, a cómo "
           "te muestras. Puedes poner mucha iniciativa propia en una pareja, y ayuda dejar espacio para la voz de "
           "la otra persona.",
        2: "Las relaciones están ligadas a los recursos y los valores: dinero compartido, apoyo mutuo, miradas "
           "parecidas sobre lo que importa. Quizá sientes más seguridad con una pareja que comparte tus valores.",
        3: "Tus relaciones viven de la conversación: te importa que la persona cercana sea interesante para hablar "
           "y pensar en compañía. Una pareja puede aparecer entre tus vecinos, en la escuela o la universidad, o en "
           "un viaje.",
        4: "Las relaciones están muy ligadas al hogar y a la familia: una pareja a menudo se vuelve parte de tus "
           "raíces. Pueden crear en pareja un verdadero refugio, y vale la pena notar qué patrones familiares "
           "llevas a una relación.",
        5: "La vida en pareja florece cuando hay alegría, juego y romance. Te importa que una relación no pierda "
           "con los años su ligereza ni su chispa creativa.",
        6: "Las relaciones están ligadas a la vida diaria y al trabajo en común: una pareja también puede ser tu "
           "colega, y el cuidado puede ser el idioma cotidiano del amor. Ayuda notar cuándo ayudar se vuelve un "
           "deber que no se devuelve.",
        7: "El tema de la pareja se sostiene solo y es fuerte: las relaciones ocupan un lugar notorio en tu vida. "
           "Sabes cuidar a la persona que tienes al lado, y la zona de crecimiento es conservar tu propia voz en cualquier relación.",
        8: "La vida en pareja busca la profundidad: las relaciones pueden cambiarte, y tocan la confianza, los "
           "recursos compartidos y la intimidad. Esta profundidad se vuelve un recurso cuando cada quien tiene "
           "derecho a sus propios límites.",
        9: "Las relaciones están ligadas a horizontes lejanos: una pareja puede venir de otra cultura u otro país, o "
           "compartir tu búsqueda de sentido. Te importa crecer en pareja y ver el mundo más amplio al lado de la "
           "persona cercana.",
        10: "La vida en pareja está ligada a tu carrera y a tu vida pública: las relaciones pueden influir en tu "
            "reputación, y las sociedades de trabajo pueden salir especialmente bien. Vale la pena cuidar que la "
            "pareja siga teniendo espacio para la vida privada.",
        11: "Las relaciones suelen nacer de la amistad: una pareja puede volverse tu mejor amistad, y la pareja, parte de "
            "un círculo más amplio. La libertad y los sueños compartidos te importan, y esa es una buena base para "
            "una relación.",
        12: "La vida en pareja tiene un lado silencioso y oculto: mucho en una relación ocurre sin palabras, en el "
            "plano del sentimiento. Puedes sentir una compasión profunda por la persona cercana, y ayuda notar dónde la "
            "compasión se vuelve renuncia a ti.",
    },
    8: {
        1: "La profundidad y la fuerza de renovación se notan en tu personalidad: la gente puede percibir en ti "
           "intensidad y perspicacia. Los cambios que viviste parecen darte forma de una manera más visible que a "
           "muchas otras personas.",
        2: "Los recursos compartidos están ligados a los tuyos: el dinero de una pareja, una herencia o los "
           "préstamos pueden influir en tu bienestar. Sabes manejar recursos con habilidad, y ayuda mantener "
           "límites claros entre lo tuyo y lo compartido.",
        3: "Los temas profundos cobran vida en las palabras: puedes hablar y escribir de lo que otros evitan. Puede "
           "atraerte la psicología, la investigación o las conversaciones después de las cuales algo en la vida "
           "cambia.",
        4: "El tema de la profundidad está ligado a la familia y a las raíces: una herencia, secretos de familia o "
           "una experiencia de pérdida pueden ser parte de tu historia. Trabajar con ese pasado puede darte un "
           "apoyo interior profundo.",
        5: "La pasión y la profundidad se notan en la creatividad y en el amor: puedes entregarte por completo a lo "
           "que te apasiona. Ayuda notar cuándo la intensidad te inspira y cuándo empieza a desgastarte.",
        6: "Los temas profundos tocan tu trabajo diario: investigación, finanzas, psicología, trabajo con crisis. "
           "Tu cuerpo suele responder con sensibilidad a los cambios interiores, así que vale la pena cuidar una "
           "recuperación suave.",
        7: "La profundidad y la confianza se viven a través de la pareja: las relaciones cercanas se vuelven el "
           "espacio principal de tus cambios. Tu recurso es la capacidad de una intimidad real; la zona de "
           "crecimiento es conservarte mientras confías en otra persona.",
        8: "El tema de la profundidad se concentra en sí mismo: sabes atravesar crisis y renovarte. Este don "
           "funciona mejor cuando te permites no solo aguantar el cambio, sino también descansar después.",
        9: "Las experiencias profundas llevan a la búsqueda de sentido: las crisis pueden empujarte hacia una nueva "
           "visión del mundo. Te atraen la filosofía, las prácticas espirituales o los viajes lejanos que cambian "
           "tu manera de ver las cosas.",
        10: "La profundidad está ligada a tu vocación: el trabajo con crisis, finanzas, psicología o poder puede "
            "volverse parte de tu carrera. Puedes asumir responsabilidades en los momentos difíciles, y vale la "
            "pena reconocer esa fuerza.",
        11: "El tema de la profundidad toca la amistad y las comunidades: los recursos compartidos de un equipo o "
            "los lazos profundos con gente afín. Ayuda notar qué amistades te sostienen en los cambios, y "
            "valorarlas.",
        12: "La profundidad tiene un lado silencioso: muchos cambios ocurren por dentro, sin nadie que mire. El "
            "tiempo a solas, los sueños y el trabajo interior pueden ayudarte a vivir las pérdidas y a renovarte.",
    },
    9: {
        1: "La búsqueda de sentido se nota en tu personalidad: la gente puede percibir en ti apertura, fe y sed de "
           "lo nuevo. Puedes inspirar a otros con tu visión, y ayuda dejar espacio para la verdad de los demás.",
        2: "Tu visión del mundo está ligada a los valores y los recursos: la educación, la enseñanza o los lazos "
           "con el extranjero pueden darte ingresos. Quizá notaste que el dinero te importa más cuando abre "
           "horizontes nuevos.",
        3: "Las grandes ideas llegan a través de la conversación de todos los días, la lectura y los viajes cortos. "
           "Sabes explicar lo complicado con palabras sencillas, y vale la pena desarrollar esa capacidad.",
        4: "Tu visión del mundo está muy ligada a tu familia: los valores, la fe o las tradiciones de tu hogar "
           "parecen haber marcado mucho cómo ves el mundo. Ayuda notar qué convicciones tomaste de tu familia y "
           "cuáles encontraste por tu cuenta.",
        5: "La búsqueda de sentido se nota en la creatividad, el juego y el amor: te pueden inspirar las culturas y "
           "las ideas nuevas. Tu mayor alegría quizá llega con los viajes y los estudios que te atrapan como un "
           "juego.",
        6: "Tu visión del mundo quiere llevarse a la práctica: sabes convertir las ideas en trabajo de todos los "
           "días. Te importa que el trabajo tenga sentido y que el estudio tenga una utilidad práctica.",
        7: "A menudo encuentras sentido a través de la pareja: la persona cercana puede ser tu maestra o tu maestro, tu "
           "compañía de viaje o alguien de otra cultura. Ayuda notar dónde una mirada compartida del mundo les une "
           "y dónde vale la pena conservar la tuya.",
        8: "Tu visión del mundo busca la profundidad: los secretos, la psicología, las prácticas espirituales. "
           "Puedes encontrar sentido incluso en una crisis, y quizá justamente las crisis son lo que más cambió tu "
           "mirada sobre el mundo.",
        9: "El tema del sentido se refuerza: el estudio, los viajes y una filosofía propia ocupan un lugar notorio "
           "en tu vida. Este don florece cuando mantienes tus convicciones abiertas a la experiencia nueva.",
        10: "Tu visión del mundo lleva a una vocación: la enseñanza, la ciencia, el derecho, la edición o el "
            "trabajo internacional pueden volverse una carrera. Un papel profesional te llena más cuando tiene un "
            "sentido más profundo.",
        11: "La búsqueda de sentido está ligada a los amigos y las comunidades: la gente afín comparte tus ideas y "
            "tus sueños. Sabes reunir a la gente alrededor de una idea, y vale la pena valorar un círculo donde "
            "puedes pensar con libertad.",
        12: "Tu visión del mundo tiene un lado silencioso e interior: la búsqueda espiritual, la meditación, los "
            "sueños y la reflexión a solas. Tus respuestas más importantes quizá no llegan en las discusiones, sino "
            "en el silencio.",
    },
    10: {
        1: "Tu vocación está muy ligada a tu personalidad: tu manera de mostrarte puede volverse en sí misma tu "
           "trabajo. Puedes guiar a otros, y ayuda notar dónde tu papel profesional ocupa el lugar de ti: de tus "
           "sentimientos, tus deseos y tu descanso.",
        2: "Tu carrera está ligada a los recursos y los valores: las finanzas, el trabajo práctico o tus propias "
           "habilidades pueden volverse el apoyo de tu profesión. Te importa que el trabajo dé estabilidad y vaya "
           "con tus valores.",
        3: "Tu vocación está ligada a las palabras y los contactos: comunicación, enseñanza, escritura, medios o "
           "comercio. Tu voz puede volverse una herramienta profesional, y vale la pena desarrollarla.",
        4: "La carrera y el hogar están muy entrelazados: un negocio familiar, el trabajo desde casa o una "
           "profesión ligada a la vivienda y al cuidado. Ayuda buscar un equilibrio en el que los logros no te "
           "quiten el refugio.",
        5: "Tu vocación está ligada a la creatividad, el juego y la alegría: el arte, el trabajo con niños, el "
           "entretenimiento o todo lo que se hace de corazón. El mayor reconocimiento probablemente llegará por lo "
           "que haces con gusto.",
        6: "Tu carrera se construye con la habilidad de todos los días y con la utilidad: puedes crecer en tu "
           "profesión gracias a tu dedicación. Vale la pena recordar que la salud es la base de cualquier logro.",
        7: "Tu vocación está ligada a otras personas: sociedades, asesoría, trabajo con clientes. Una carrera en "
           "sociedad a menudo te sale mejor, y ayuda notar qué metas son tuyas y cuáles de la otra persona.",
        8: "Tu carrera toca temas profundos: finanzas, psicología, investigación, trabajo con crisis o con recursos "
           "ajenos. Puedes asumir responsabilidades donde a otros les cuesta, y esa fuerza puede volverse un apoyo "
           "profesional.",
        9: "Tu vocación está ligada a horizontes amplios: la educación, la ciencia, el derecho, los viajes o los "
           "lazos internacionales. Te importa que tu camino profesional tenga sentido y amplíe tu imagen del mundo.",
        10: "El tema de la vocación se sostiene solo y es fuerte: tu carrera y tu lugar en el mundo ocupan un lugar "
            "notorio en tu vida. Sabes construir a largo plazo, y la zona de crecimiento es recordar que tu valor "
            "no se reduce a tu cargo.",
        11: "Tu carrera está ligada a equipos, comunidades y al futuro: trabajo social, redes, ideas nuevas. Los "
            "amigos y la gente afín pueden abrirte puertas profesionales, y vale la pena valorar ese círculo.",
        12: "Tu vocación tiene un lado silencioso: trabajo tras bambalinas, en profesiones de apoyo, creativas o "
            "espirituales. Tu mayor aporte al mundo quizá no se vea desde afuera, y eso no lo hace menos valioso.",
    },
    11: {
        1: "La amistad y los sueños de futuro se notan en tu personalidad: la gente puede ver en ti a alguien de "
           "comunidad y de ideas nuevas. Encuentras gente afín con facilidad, y ayuda conservar tu propio camino "
           "entre ella.",
        2: "Tus sueños están ligados a los recursos: los amigos y las comunidades pueden sostener tu bienestar, y "
           "el dinero puede acercar el futuro que quieres. Vale la pena invertir en lo que va con tus valores "
           "verdaderos.",
        3: "Tus amistades viven de la conversación: los amigos suelen aparecer entre vecinos, compañeros de escuela "
           "o de estudios. Sabes unir a la gente con palabras, y las ideas compartidas nacen en un intercambio "
           "vivo de pensamientos.",
        4: "Los amigos y la familia pueden entrelazarse: los parientes se vuelven amigos, y los amigos, parte del "
           "hogar. Ayuda notar cómo tus sueños se ligan al deseo de un refugio seguro.",
        5: "La amistad está ligada a la alegría, el juego y la creatividad: celebraciones, pasatiempos y proyectos "
           "creativos en compañía. Quizá es entre amigos donde con más facilidad te permites dejarte ver.",
        6: "Los amigos suelen llegar por el trabajo y las tareas compartidas: los colegas pueden volverse gente "
           "afín. Puedes acercar tus sueños con el trabajo de cada día, y vale la pena guardar en la vida diaria "
           "tiempo para la compañía sencilla.",
        7: "La amistad y la pareja están muy ligadas: una pareja puede ser tu mejor amistad, y los amigos pueden "
           "llevarte a relaciones importantes. Ayuda cuidar que la pareja deje espacio para un círculo propio.",
        8: "La amistad busca la profundidad: valoras unas pocas amistades verdaderas con las que puedes atravesar "
           "los cambios. Esos lazos pueden volverse un apoyo en los tiempos difíciles.",
        9: "Tus amistades están ligadas a horizontes amplios: gente afín de otros países, comunidades unidas por "
           "ideas comunes o un círculo de compañeros de estudio. Encuentras a los tuyos donde comparten tu búsqueda "
           "de sentido.",
        10: "Los sueños y la amistad trabajan para tu vocación: los lazos con una comunidad pueden abrirte "
            "oportunidades profesionales. Parece que tu carrera te llena más cuando sirve a una meta común.",
        11: "La amistad y los sueños de futuro te importan muchísimo: las comunidades y la gente afín ocupan un "
            "lugar notorio en tu vida. Sabes reunir a la gente, y la zona de crecimiento es seguir siendo tú "
            "incluso en tu círculo más cercano.",
        12: "Tus sueños y amistades tienen un lado silencioso: algunos lazos importantes pueden no verse desde "
            "fuera, y tus sueños pueden ser íntimos. Ayuda notar qué deseos guardas para ti, y darles poco a poco "
            "un lugar en tu vida.",
    },
    12: {
        1: "Tu mundo interior influye mucho en tu personalidad: la gente puede percibir en ti sensibilidad y "
           "profundidad incluso cuando callas. Captas con finura el ánimo de los demás, y vale la pena proteger tus "
           "propios límites.",
        2: "Tu mundo interior está ligado a los recursos: la creatividad, la ayuda a otros o el trabajo espiritual "
           "pueden darte no solo sentido, sino también ingresos. Ayuda notar cuándo la generosidad se vuelve "
           "excesiva.",
        3: "Tu vida interior sale en pensamientos y palabras: la imaginación, la escritura, un diario o la poesía. "
           "Quizá te resulta más fácil decir lo más importante en papel que en voz alta.",
        4: "Tu mundo interior está muy ligado al hogar y a la familia: tu casa puede ser tu lugar de silencio y "
           "recuperación. Ayuda notar los sentimientos e historias de familia que te influyen sin palabras.",
        5: "Una profundidad silenciosa se nota en tu creatividad: la imaginación y la inspiración pueden parecer "
           "salir de la nada. Puedes crear con un sentimiento hondo, y vale la pena darte espacio para esa "
           "creatividad.",
        6: "Tu mundo interior está ligado al trabajo diario: el servicio, la ayuda a otros, el trabajo que pide "
           "compasión. Tu cuerpo suele responder con sensibilidad al cansancio, así que las pausas y el descanso "
           "son especialmente importantes para ti.",
        7: "Tu mundo interior se abre más en la pareja: mucho en una relación ocurre sin palabras. Puedes sentir "
           "una compasión profunda por la persona cercana, y la zona de crecimiento es no disolverte en la otra persona.",
        8: "El silencio y la profundidad se juntan: pueden atraerte la psicología, los secretos y el trabajo con lo "
           "inconsciente. Los sueños y la intuición parecen decirte más de lo que aparentan.",
        9: "Tu mundo interior lleva a la búsqueda de sentido: prácticas espirituales, viajes a lugares especiales o "
           "la filosofía. Quizá encuentras tus respuestas más hondas cuando te permites quedarte a solas con las "
           "grandes preguntas.",
        10: "Tu mundo interior está ligado a tu vocación: las profesiones creativas, de apoyo o espirituales pueden "
            "volverse tu trabajo. Puedes llevar al mundo sutileza y compasión, y esa es una gran fuerza.",
        11: "El silencio está ligado a las comunidades: la beneficencia, los grupos de apoyo o un círculo de amigos "
            "con quienes puedes estar en silencio. Ayuda valorar a las personas con quienes tu mundo interior se "
            "siente a salvo.",
        12: "El tema del mundo interior se concentra en sí mismo: la soledad, la imaginación y la compasión ocupan "
            "un lugar notorio en tu vida. Este don te sostiene cuando te tomas tiempo para el silencio y no olvidas "
            "volver al mundo.",
    },
}

# «Qué ayuda»
STEP_CUSP = "{sign} en la cúspide"
STEP_PLANET = "{Planet} en la casa {nth}"
STEP_RULER = "Regente en la casa {nth}"
# Según la casa donde está el regente: cómo sostener esta área a través de aquella a la que lleva el regente
RULER_STEP = {
    1: "desarrolla esta área con tu propia iniciativa: tómala en tus manos, sin esperar a que alguien te la "
       "proponga.",
    2: "sostén esta área con una base económica: los ingresos y las habilidades que dan dinero son aquí sus "
       "mejores aliados.",
    3: "desarrolla esta área con aprendizaje y conversación: cursos, libros, intercambio de ideas con tus seres "
       "cercanos.",
    4: "sostén esta área a través del hogar y la familia: lo importante aquí a menudo se resuelve entre los tuyos.",
    5: "vive esta área con creatividad y alegría: cuanto más juego haya, con más facilidad se abre.",
    6: "construye esta área con hábitos diarios: aquí los pasos pequeños y regulares logran más que nada.",
    7: "desarrolla esta área en compañía: busca a alguien aliado con quien hacerlo.",
    8: "profundiza esta área con confianza y conversaciones honestas: aquí ayudan la psicología y la disposición "
       "al cambio.",
    9: "amplía esta área con estudio y viajes: aquí el conocimiento nuevo abre oportunidades nuevas.",
    10: "desarrolla esta área a través de tu profesión y tu reputación: invierte en tu crecimiento profesional.",
    11: "desarrolla esta área a través de amigos y comunidades: aquí la gente afín abre puertas.",
    12: "sostén esta área con silencio y trabajo interior: un diario, los sueños, el tiempo a solas.",
}

# «¿Por qué?»
WHY_INTERCEPTED = "Signo interceptado (queda entero dentro de la casa): {sign}"
WHY_EMPTY = "En esta casa no está ninguno de los 10 planetas"
RULE = ("una casa va de su cúspide a la cúspide de la siguiente; el signo de la cúspide marca el tono, y el regente "
        "de ese signo muestra hacia dónde lleva el área")
