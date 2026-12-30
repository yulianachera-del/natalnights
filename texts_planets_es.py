"""«Planetas en signos y casas» іспанською (етап 4 іспанської версії, частини 2 і 4, 26.12.2026).

Ті самі частини, що в українському кроці (interpret.planets_reading, texts_core, texts_practice) і в англійському
(texts_planets_en): планета в знаку (PLANET_IN — Меркурій…Сатурн і Північний вузол; для Урана, Нептуна, Плутона,
Хірона й Ліліт — що це за точка плюс стиль знака), дім (HOUSE_IN — Меркурій…Плутон; для інших точок — сфера дому),
гідність, ретроградність, найтісніший аспект, доми, якими планета управляє, і практичний крок (HOUSE_STEP — його
«Bases de la carta» бере для управителя й домінанти з частини 2). Ключі українські: планети за атрибутом («mercury»),
знаки «Ari»…, доми 1–12. Нейтральна латиноамериканська іспанська, «tú», без прикметників роду про того, хто читає.
"""

TITLE = "Planetas en signos y casas"
INTRO = ("El signo describe cómo actúa un planeta: su estilo. La casa muestra en qué parte de la vida actúa sobre "
         "todo. Léelos juntos: el mismo planeta se ve distinto en signos y casas distintos.")

NAME = {"mercury": "Mercurio", "venus": "Venus", "mars": "Marte", "jupiter": "Júpiter", "saturn": "Saturno",
        "uranus": "Urano", "neptune": "Neptuno", "pluto": "Plutón", "mean_north_lunar_node": "Nodo Norte",
        "chiron": "Quirón", "mean_lilith": "Lilith"}
ITEM_TITLE = "{name} {loc}"
ITEM_TITLE_HOUSE = "{name} {loc}, casa {nth}"

# Qué es el punto — la primera frase cuando no hay texto para el planeta en su signo
ABOUT = {
    "uranus": "Urano es la necesidad de libertad, de renovación y del derecho a ser tú, aunque eso resulte poco común.",
    "neptune": "Neptuno es la imaginación, la compasión y una sensibilidad fina hacia lo que no se puede medir.",
    "pluto": "Plutón es la fuerza profunda y la capacidad de renovarte después de los cambios más difíciles.",
    "chiron": "Quirón es un punto sensible cuyo dolor, con el tiempo, puede volverse fuente de sabiduría y de "
              "compasión por los demás.",
    "mean_lilith": "Lilith (la Luna Negra) habla de deseos y de partes de ti que quizá te acostumbraste a esconder.",
}
SIGN_LINE = "{Loc}, esta energía se muestra {style}."
GENERATIONAL_NOTE = ("Este planeta pasa mucho tiempo en un mismo signo, así que el signo describe más a tu generación "
                     "que a ti, y el sentido personal lo lleva la casa.")
RETRO_NOTE = ("El planeta está retrógrado: su energía se dirige más hacia dentro, así que a menudo vuelves a estos "
              "temas y los repiensas a tu propio ritmo.")

# La casa: «En la casa 3, …» + HOUSE_IN; para el Nodo Norte, Quirón y Lilith — HOUSE_AREA
HOUSE_LINE = "En la casa {nth}, {text}"
HOUSE_AREA_LINE = "La casa {nth} dirige esto hacia {area}."

# El aspecto más cercano (orbe de hasta 6°)
TIGHT_LINE = "El aspecto más cercano {whose} en tu carta es {a} {label} con {other} (orbe {orb}°), {tail}."
WHOSE = {"mean_north_lunar_node": "del Nodo Norte"}            # los demás: «de» + NAME
ARTICLE = {"conjunction": "una", "square": "una", "opposition": "una"}   # los demás: «un»
TIGHT_TAIL = {"conj": "así que las dos energías funcionan como una sola",
              "soft": "así que aquí tienes un apoyo natural en el que puedes confiar",
              "hard": "así que este tema vive con tensión y crece a través de decisiones conscientes"}
# Casas que el planeta rige (por el signo en la cúspide)
RULES_ONE = ("En tu carta, {planet} rige además la casa {nth} ({topic}), así que esta área también depende del "
             "estado de este planeta.")
RULES_MANY = ("En tu carta, {planet} rige además las casas {houses}, así que estas áreas también dependen del estado "
              "de este planeta.")
RULES_TRADITION = "por regencia tradicional"
PRACTICE = "En la práctica: {step}."

# El Nodo Norte, Quirón y Lilith: la escena de la casa + un paso
POINT_LIFE = {
    "mean_north_lunar_node": "creces sobre todo {scene}: allí los pasos nuevos se sienten extraños, pero te llevan "
                             "hacia adelante",
    "chiron": "el punto sensible se toca más a menudo {scene}, y justo allí tu experiencia luego ayuda más a otras "
              "personas",
    "mean_lilith": "la fuerza oculta se nota con más facilidad {scene}: allí quieres más de lo que «se acostumbra»",
}
POINT_STEP = {
    "mean_north_lunar_node": "en esta área, da cada vez un paso que no sea habitual para ti, aunque una vieja "
                             "costumbre te jale hacia atrás",
    "chiron": "habla de lo que te duele en esta área con personas de confianza, en lugar de aguantarlo en silencio",
    "mean_lilith": "nota aquí los deseos que te dan vergüenza y pregúntate qué necesidad real llevan dentro",
}

# Un planeta en un signo
PLANET_IN = {
    "mercury": {
        "Ari": "Piensas rápido y hablas sin rodeos: las decisiones llegan en un instante, y una discusión te "
               "enciende. Ayuda, de vez en cuando, darle a una idea unos minutos para alcanzar a tus palabras; "
               "entonces tu franqueza convence todavía más.",
        "Tau": "Piensas sin prisa y a fondo. Necesitas tiempo para sopesarlo todo, pero tus conclusiones son "
               "prácticas y confiables. Tu ritmo de pensamiento no es lentitud, sino profundidad.",
        "Gem": "Tienes una mente viva y curiosa: aprendes con facilidad, pasas de un tema a otro y te encantan la "
               "conversación y las noticias. Ayuda tener un lugar donde guardar tus ideas, para que de muchas de "
               "ellas crezca algo entero.",
        "Can": "Piensas con el corazón y recuerdas lo que te conmovió. Tus palabras son cálidas y vivas, y tu ánimo "
               "tiñe tus juicios. Vale la pena notar cuándo tus pensamientos se alimentan de la ansiedad, y darte "
               "entonces tiempo para calmarte.",
        "Leo": "Hablas con seguridad y viveza, y sabes contar una historia de modo que la gente escuche. Ayuda dejar "
               "en la conversación espacio también para las historias de otros: tu voz no se apaga por eso.",
        "Vir": "Tienes una mente precisa y analítica: notas los detalles y sabes explicar lo complicado con "
               "sencillez. Vale la pena cuidar que el ojo para los errores no se vuelva inquietud: no todo necesita "
               "arreglo.",
        "Lib": "Sopesas todos los pros y los contras y buscas una solución justa; hablas con tacto y negocias bien. "
               "Cuando una elección cuesta, ayuda preguntarte no «¿qué es lo correcto?», sino «¿qué me va a hacer "
               "bien?».",
        "Sco": "Tu mente es penetrante: ves los motivos ocultos, sabes guardar un secreto y tus palabras dan en el "
               "blanco. Esta profundidad ayuda a otros cuando la compartes con calidez.",
        "Sag": "Piensas en grande y te encantan las ideas amplias, el estudio y los viajes; hablas con franqueza e "
               "inspiras a la gente. Ayuda bajar de vez en cuando del panorama general a los detalles: allí también "
               "hay descubrimientos.",
        "Cap": "Piensas con sobriedad y paso a paso, valoras lo concreto y planeas con anticipación, así que tus "
               "palabras tienen peso. Vale la pena permitirte también conversaciones ligeras y sin propósito: "
               "también alimentan la mente.",
        "Aqu": "Piensas de manera original e independiente; te atrae lo nuevo y lo poco convencional, y tu propia "
               "verdad te importa más que cualquier autoridad. Ayuda compartir tus ideas para que otros puedan "
               "seguir tu pensamiento.",
        "Pis": "Piensas en imágenes y sentimientos; tienes una imaginación rica y buena intuición. Vale la pena "
               "anotar lo importante y comprobar los hechos: así tu sensibilidad se vuelve una herramienta precisa.",
    },
    "venus": {
        "Ari": "Te enamoras rápido y te encanta conquistar, y en las relaciones necesitas chispa y honestidad. Ayuda "
               "notar lo que viene después del primer impulso: ahí empieza otra alegría, más profunda.",
        "Tau": "Amas con fidelidad y con el cuerpo, a través del contacto, la comodidad, la buena comida y los "
               "regalos, y la estabilidad y la belleza te importan. Esta lealtad es un don mientras no se vuelva "
               "miedo al cambio.",
        "Gem": "En el amor lo que más te importa es la conversación: te atraen las personas listas e ingeniosas. "
               "Ayuda notar que, además de una charla interesante, también necesitas silencio y calidez a tu lado.",
        "Can": "Amas con ternura y cuidado; necesitas cercanía y sensación de familia, y las heridas te duran mucho. "
               "Vale la pena aprender a hablar de lo que sientes antes de que pese demasiado.",
        "Leo": "Amas con generosidad y con estilo; necesitas admirar a la otra persona y sentir que se "
               "enorgullece de ti. "
               "Ayuda recordar que el amor también se muestra en las cosas cotidianas que nadie ve.",
        "Vir": "Demuestras el amor con cuidado y con hechos más que con grandes palabras, y puedes exigir mucho de ti "
               "y de los demás. Vale la pena dejar que te quieran no por ser útil, sino porque sí.",
        "Lib": "Lo tuyo es la vida en pareja: valoras la armonía, las buenas maneras y la belleza, y sabes caer bien. "
               "Ayuda notar dónde te dejas de lado por mantener la paz, porque la armonía real se apoya en la "
               "honestidad de los dos.",
        "Sco": "Amas con profundidad y nunca a medias; necesitas confianza total, y una traición te cuesta mucho "
               "perdonarla. Esta fuerza de sentimiento se vuelve un apoyo allí donde mostrarte vulnerable es seguro.",
        "Sag": "En el amor necesitas libertad y aventuras compartidas, y te atrae alguien con quien crecer. Ayuda "
               "notar que la cercanía no quita libertad: puede volverse un espacio más para ella.",
        "Cap": "Te tomas los sentimientos en serio y no te apresuras a abrirte; valoras la confiabilidad y las "
               "relaciones construidas para durar. Vale la pena permitirte también momentos despreocupados: el amor "
               "no es solo un deber.",
        "Aqu": "En las relaciones necesitas amistad y espacio propio; te atraen las personas poco comunes, y el "
               "control te aleja. Ayuda notar que la cercanía y la libertad pueden convivir.",
        "Pis": "Amas con entrega y romanticismo; sientes compasión con facilidad y tiendes a idealizar a quienes "
               "amas. Importa ver a la persona tal como es, y no olvidar tus propias necesidades.",
    },
    "mars": {
        "Ari": "Actúas rápido, con audacia y de frente; tienes mucha energía y te encanta ir primero. Ayuda tener "
               "ocupaciones donde este impulso pueda volcarse, y notar cuándo necesita descanso.",
        "Tau": "Te cuesta arrancar, pero una vez en marcha sigues con tenacidad hasta el final; no te enojas "
               "fácilmente y es difícil detenerte. Tu aguante es un recurso mientras notes a tiempo cuándo la "
               "terquedad ya no te sirve.",
        "Gem": "Tu energía va a las palabras, a las ideas y a varias cosas a la vez; tienes rapidez e ingenio. Ayuda "
               "llevar de vez en cuando una sola cosa hasta el final: así tu energía no se dispersa.",
        "Can": "Actúas según tu ánimo y defiendes con más fuerza a los tuyos, pero a menudo guardas el enojo "
               "dentro. Vale la pena encontrar maneras seguras de expresarlo, para que esta fuerza no se vuelva "
               "contra ti.",
        "Leo": "Actúas en grande y con toda tu fuerza, y la posibilidad de guiar a otros te enciende. Ayuda notar "
               "cuándo actúas desde el corazón y cuándo para demostrar algo a los demás: lo primero te da más "
               "fuerza.",
        "Vir": "Trabajas con cuidado y método, sin alboroto, y pones tu energía en la utilidad y la calidad. Vale la "
               "pena vigilar el cansancio: tu dedicación también necesita descanso.",
        "Lib": "Actúas a través del acuerdo y la cooperación, defiendes la justicia y evitas el conflicto abierto. "
               "Ayuda recordar que un «no» honesto también puede ser una muestra de respeto por la relación.",
        "Sco": "Tienes una gran fuerza interior y resistencia: actúas con estrategia y no te rindes. Esta fuerza te "
               "sirve mejor cuando eliges por qué vale la pena luchar y qué puedes soltar.",
        "Sag": "Te mueven el entusiasmo y una gran meta; te encantan el movimiento, el deporte y la aventura. Ayuda "
               "dividir los planes grandes en pasos: así la inspiración llega hasta el resultado.",
        "Cap": "Actúas con disciplina y sensatez, y puedes trabajar mucho tiempo hacia una meta. Vale la pena "
               "recordar que el descanso no quita fuerzas: las devuelve.",
        "Aqu": "Haces las cosas a tu manera y no soportas que te obliguen; tu energía está en su punto más alto donde "
               "hay una idea y gente afín. Ayuda notar la diferencia entre luchar por la libertad y resistirte por "
               "resistirte.",
        "Pis": "Tu energía cambia y depende de la inspiración: actúas con suavidad e intuición, y sobre todo por un "
               "sueño o para ayudar a otros. Vale la pena cuidar tus fuerzas y notar cuándo un «sí» a otros "
               "significa un «no» a ti.",
    },
    "jupiter": {
        "Ari": "Creces a través de comienzos audaces y de la iniciativa, y la confianza en ti te abre puertas. Ayuda "
               "notar cuándo vale la pena detenerte a sopesar las cosas antes de saltar.",
        "Tau": "Creces a través de la paciencia y de la capacidad de disfrutar la vida. La abundancia llega cuando "
               "confías en tu propio ritmo y valoras lo que ya tienes.",
        "Gem": "Creces a través del aprendizaje, la conversación y las personas nuevas, y las oportunidades suelen "
               "llegar por la información y por la gente. Ayuda elegir unas pocas direcciones principales, para que "
               "la amplitud dé frutos.",
        "Can": "Tu apoyo y tu fuente de crecimiento son la familia, el hogar y el cuidado de otros. Sabes crear una "
               "calidez en la que la gente florece, y esa calidez vuelve a ti.",
        "Leo": "Creces cuando creas y te compartes con generosidad, y ese gran corazón atrae hacia ti a la gente y "
               "las oportunidades. Ayuda recordar que la generosidad no necesita escenario.",
        "Vir": "Creces a través de la habilidad y del trabajo útil, y la suerte llega donde sigues mejorando. Vale "
               "la pena notar y celebrar lo que ya lograste, no solo lo que está por delante.",
        "Lib": "Creces a través de las relaciones, la cooperación y la capacidad de llegar a acuerdos. La justicia y "
               "la belleza son tu camino hacia el sentido, y las buenas alianzas amplían tu mundo.",
        "Sco": "Creces a través de cambios profundos y de la honestidad contigo, y de cada crisis sales con más "
               "sabiduría. Puede atraerte la psicología, la investigación o todo lo que está bajo la superficie.",
        "Sag": "Tienes optimismo y buscas sentido; creces a través de los viajes, el estudio y una mirada amplia "
               "sobre el mundo. Tu fe en lo bueno es una fuerza que también ayuda a otras personas.",
        "Cap": "Creces despacio pero con firmeza: a través de la disciplina, la responsabilidad y el trabajo. La "
               "suerte llega como un resultado bien ganado, y por eso dura.",
        "Aqu": "Creces a través de ideas nuevas, de amistades y de proyectos compartidos. Tienes suerte allí donde "
               "hacen falta independencia y una mirada puesta en el futuro.",
        "Pis": "Creces a través de la compasión, la fe y la creatividad. La intuición te muestra el camino, y la "
               "generosidad con otros vuelve como bondad.",
    },
    "saturn": {
        "Ari": "Tu camino hacia la madurez es aprender a actuar por tu cuenta y, a la vez, con paciencia. Al "
               "principio el miedo a equivocarte puede frenar tu iniciativa, pero con los años llega un valor "
               "tranquilo.",
        "Tau": "Tu camino hacia la madurez tiene que ver con el sentido de tu propio valor y con una base material. "
               "La seguridad se construye poco a poco, y cada paso te da más confianza en ti.",
        "Gem": "Tu camino hacia la madurez está en el pensamiento enfocado y en las palabras precisas. Puede que "
               "aprender o comunicarte no fuera fácil al principio, pero con el tiempo tu mente se vuelve profunda "
               "y confiable.",
        "Can": "Tu camino hacia la madurez es la seguridad emocional. Mostrar tus sentimientos o pedir apoyo puede "
               "no ser fácil, pero el apoyo que construyes poco a poco dentro de ti se vuelve muy fuerte.",
        "Leo": "Tu camino hacia la madurez es permitirte ser tú y dejarte ver. La confianza llega a través de tus "
               "propios proyectos, y con los años se vuelve real y no de fachada.",
        "Vir": "Tienes sentido de la responsabilidad y precisión. Tu camino hacia la madurez es encontrar una medida "
               "en lo que te exiges, para que la dedicación no se vuelva ansiedad.",
        "Lib": "Te tomas en serio los compromisos y la justicia. Las relaciones pueden formarse más despacio, pero "
               "puedes contar con ellas.",
        "Sco": "Tu camino hacia la madurez es la confianza y la capacidad de soltar el control. Tienes resistencia "
               "en las crisis, y poco a poco aprendes a no temerle a la cercanía.",
        "Sag": "Tus convicciones te costaron trabajo y las puso a prueba la experiencia. No aceptas verdades por fe, "
               "y justamente por eso tu visión del mundo se vuelve un apoyo.",
        "Cap": "Tienes disciplina y disposición a trabajar mucho tiempo hacia una meta. Tu camino hacia la madurez "
               "es acordarte del descanso y de los sentimientos en el camino a la cima.",
        "Aqu": "Tu camino hacia la madurez es unir la libertad con la responsabilidad. Piensas en sistemas y sabes "
               "convertir las ideas nuevas en trabajo útil.",
        "Pis": "Tu camino hacia la madurez es darles forma a los sentimientos y poner límites allí donde te gustaría "
               "disolverte. Una práctica creativa o espiritual se vuelve tu apoyo.",
    },
    "mean_north_lunar_node": {
        "Ari": "Tu dirección de crecimiento es la independencia y el valor. Quizá te acostumbraste a fijarte en los "
               "demás; un paso dado en tu propio nombre te devuelve la fuerza.",
        "Tau": "Tu dirección de crecimiento es la calma, la sencillez y apoyarte en ti. La estabilidad que construyes "
               "con tus propias manos te da más que una vida que salta de una crisis a otra.",
        "Gem": "Tu dirección de crecimiento es la curiosidad y la capacidad de escuchar. Una pregunta hecha con "
               "interés genuino abre más que una respuesta ya preparada.",
        "Can": "Tu dirección de crecimiento es la cercanía y el cuidado. Permitirte sentir y tener un hogar importa "
               "tanto como los logros en el mundo.",
        "Leo": "Tu dirección de crecimiento es la creatividad y el valor de hacerte notar. Vale la pena confiar en tu "
               "propio corazón en lugar de disolverte en la multitud.",
        "Vir": "Tu dirección de crecimiento es el trabajo práctico y las habilidades útiles. Un pequeño paso cada día "
               "acerca un sueño más que esperar un milagro.",
        "Lib": "Tu dirección de crecimiento es la cooperación y la capacidad de escuchar a la otra persona. Una "
               "solución buena para los dos suele ser más fuerte que una victoria en solitario.",
        "Sco": "Tu dirección de crecimiento es la profundidad y la disposición al cambio. La confianza y la "
               "capacidad de soltar lo viejo abren una fuerza nueva.",
        "Sag": "Tu dirección de crecimiento es una mirada amplia, la fe y la búsqueda de sentido. Vale la pena "
               "confiar en tu intuición en lugar de ahogarte en los detalles.",
        "Cap": "Tu dirección de crecimiento es la responsabilidad y las metas propias. Apoyándote en ti, construyes "
               "algo tuyo en el mundo exterior.",
        "Aqu": "Tu dirección de crecimiento es el trabajo compartido y la mirada puesta en el futuro. Ser parte de un "
               "equipo de gente afín puede darte más alegría que la fama personal.",
        "Pis": "Tu dirección de crecimiento es la confianza en la vida, la compasión y la espiritualidad. Puedes "
               "permitirte menos control y más suavidad.",
    },
}

# Un planeta en una casa — después de «En la casa 3, »
HOUSE_IN = {
    "mercury": {
        1: "tienes una mente rápida y sociable; una idea se vuelve palabra enseguida, y la gente te percibe con "
           "brillo y vivacidad.",
        2: "tu mente es práctica; el conocimiento, las palabras y el olfato para los negocios te ayudan a ganar "
           "dinero.",
        3: "tienes un don natural para la conversación; aprender, escribir y llegar a acuerdos te resulta fácil y "
           "te da alegría.",
        4: "piensas mucho en tu hogar y tu familia; las conversaciones con los tuyos y los recuerdos te ayudan a "
           "entenderte.",
        5: "tu mente es creativa y juguetona; las palabras, el humor, los juegos y el tiempo con niños te llenan.",
        6: "piensas como quien organiza y notas los detalles; vale la pena cuidar que ocuparte de las cosas "
           "pequeñas no te quite la paz.",
        7: "necesitas una pareja con quien conversar; piensas mejor en diálogo.",
        8: "tienes mente de investigación; te interesan la psicología, los secretos y todo lo que está oculto a la "
           "vista.",
        9: "te cautivan las grandes ideas, los idiomas y los países lejanos; aprendes toda la vida, y eso te "
           "mantiene joven por dentro.",
        10: "tus palabras y tus conocimientos trabajan para tu carrera; te conocen como alguien que sabe explicar y "
            "llegar a acuerdos.",
        11: "tienes muchas personas conocidas e ideas compartidas; encuentras puntos en común en un grupo con "
            "facilidad y piensas en el futuro.",
        12: "muchos pensamientos quedan sin decir; piensas con intuición, y un diario o el silencio te ayudan a "
            "escucharlos.",
    },
    "venus": {
        1: "tienes un trato amable y atractivo; sabes caer bien y tienes un sentido natural del gusto.",
        2: "te encantan las cosas bellas y bien hechas; la comodidad te importa, y sabes atraer la abundancia.",
        3: "da gusto conversar contigo; los lazos cálidos con quienes te rodean y una palabra amable te dan "
           "alegría.",
        4: "amas tu hogar y lo llenas de belleza; la familia es una fuente de armonía.",
        5: "tienes un lado romántico y creativo; el enamoramiento, el arte y la diversión te llenan.",
        6: "un buen ambiente en el trabajo te importa; demuestras el amor cuidando los detalles.",
        7: "las relaciones están en el centro de tu vida; puedes construir una pareja armoniosa siempre que también "
           "te tengas en cuenta.",
        8: "anhelas una cercanía profunda; tus sentimientos son fuertes, y la confianza te importa más que la "
           "comodidad.",
        9: "te atraen otras culturas y las personas de mirada amplia; el amor puede llegar de lejos.",
        10: "tu encanto ayuda a tu carrera; la belleza, el arte o el trabajo con personas pueden volverse tu "
            "vocación.",
        11: "tienes muchas amistades, y la amistad se vuelve atracción con facilidad; los proyectos compartidos te "
            "dan alegría.",
        12: "amas en silencio y con entrega; encuentras alegría en la soledad, en la creatividad y en ayudar a "
            "otros.",
    },
    "mars": {
        1: "tienes energía y decisión y actúas de inmediato; ayuda tener un trabajo donde esta fuerza pueda "
           "desplegarse.",
        2: "trabajas duro para ganar dinero y defiendes tu independencia; el dinero es para ti una manera de sentir "
           "tu fuerza.",
        3: "tienes la lengua afilada y la mente rápida; una discusión te enciende, y una pausa antes de responder "
           "vuelve más fuerte tu respuesta.",
        4: "mucha de tu energía va al hogar y a la familia; sabes construir y proteger lo tuyo, y en casa los "
           "ánimos pueden caldearse de vez en cuando.",
        5: "pones pasión en el amor, la creatividad y el deporte; necesitas intensidad y experiencias vivas.",
        6: "trabajas sin descanso; importa cuidar que el trabajo no se lleve todas tus fuerzas.",
        7: "te atraen las parejas de carácter fuerte, y las relaciones pueden ser tormentosas; una discusión "
           "honesta puede ayudarles a entenderse mejor.",
        8: "tienes una voluntad poderosa y una naturaleza apasionada; actúas bien en las crisis y puedes luchar "
           "hasta el final.",
        9: "defiendes tus convicciones con fuego; los caminos, las aventuras y el conocimiento nuevo te llaman.",
        10: "tienes ambición y constancia en tu carrera; necesitas una meta por la que quieras darlo todo.",
        11: "sabes reunir a la gente alrededor de una meta común; la energía de un grupo te inspira.",
        12: "no siempre muestras tu enojo; conviene canalizar tu fuerza hacia el trabajo interior, el deporte o la "
            "ayuda a otros.",
    },
    "jupiter": {
        1: "tienes optimismo y un gran corazón; la gente se acerca a ti, y la vida a menudo te da buenas "
           "oportunidades.",
        2: "tienes suerte en lo material; compartes con generosidad, y vale la pena recordar la moderación en los "
           "gastos.",
        3: "aprender y comunicarte te resulta fácil; las buenas oportunidades llegan por personas conocidas y por "
           "viajes.",
        4: "tu suerte está ligada al hogar y a la familia; tus seres cercanos pueden ser un gran apoyo.",
        5: "tienes suerte en la creatividad y en el amor; los hijos, los pasatiempos y la alegría de vivir traen "
           "mucho bien.",
        6: "tienes suerte en el trabajo; el trabajo te satisface cuando tiene sentido.",
        7: "tienes suerte con tus parejas y socios; las relaciones y la cooperación amplían tus oportunidades.",
        8: "te ayudan los recursos compartidos y el apoyo de tus seres cercanos; sales de las crisis con más "
           "fuerza.",
        9: "los viajes, el estudio y la filosofía son para ti una fuente de crecimiento; puedes tener suerte en el "
           "extranjero y en la educación.",
        10: "tienes suerte en tu carrera y en la vida pública; puedes ganar reconocimiento y autoridad.",
        11: "tienes muchas amistades y apoyos; los planes a menudo se cumplen gracias a la ayuda de la gente.",
        12: "parece que tienes una protección invisible; la fuerza y la sabiduría llegan a través de la soledad, la "
            "fe y la ayuda a otros.",
    },
    "saturn": {
        1: "tienes un aire serio y reservado, y quizá te tocó madurar temprano; la confianza en ti crece con los "
           "años.",
        2: "el dinero llega con trabajo y ahorro; aprendes a valorarte sean cuales sean tus ingresos.",
        3: "piensas a fondo y hablas con cuidado; lo que antes costaba se vuelve tu fortaleza.",
        4: "sientes responsabilidad por tu familia; tu apoyo lo construyes por tu cuenta, y es muy fuerte.",
        5: "puede costarte relajarte y simplemente disfrutar; permitirte jugar se vuelve parte de tu madurez.",
        6: "tienes un gran sentido de la responsabilidad en el trabajo; importa cuidar tu salud y no "
           "sobrecargarte.",
        7: "te tomas en serio las relaciones; la pareja puede llegar más tarde, pero será confiable.",
        8: "cuidas mucho la confianza y la cercanía; las crisis te fortalecen y te dan sabiduría.",
        9: "tus convicciones son medidas y probadas por la experiencia; el estudio cuesta esfuerzo, pero te da "
           "profundidad.",
        10: "tienes disposición a trabajar mucho tiempo por tu lugar en el mundo; el éxito llega poco a poco, pero "
            "dura.",
        11: "tienes pocas amistades, pero probadas; los sueños se cumplen con paciencia y con un plan.",
        12: "puedes cargar miedos ocultos o un sentido del deber excesivo; el silencio y el trabajo interior te "
            "ayudan a soltarlos.",
    },
    "uranus": {
        1: "tienes independencia y un estilo distinto al de cualquiera; necesitas libertad para ser tú.",
        2: "tus ingresos pueden cambiar bruscamente; a menudo te convienen maneras poco convencionales de ganar "
           "dinero.",
        3: "tienes una mente original e ideas inesperadas; tu entorno y tus intereses cambian a menudo.",
        4: "puede haber muchos cambios en tu vida en casa; necesitas libertad incluso en tu propio hogar.",
        5: "en el amor y en la creatividad buscas lo poco común; las pasiones se encienden de repente.",
        6: "te conviene un trabajo poco convencional con horarios flexibles; la monotonía te agota.",
        7: "necesitas relaciones libres y poco comunes; una pareja se sostiene gracias al respeto por el espacio "
           "de cada quien.",
        8: "la vida cambia bruscamente más de una vez, y sabes empezar de nuevo.",
        9: "tienes una visión del mundo independiente; los viajes y el estudio traen descubrimientos inesperados.",
        10: "tu carrera puede ser poco convencional; te conviene una profesión donde puedas innovar.",
        11: "tienes amistades poco comunes y planes audaces; te sientes en casa entre quienes innovan.",
        12: "tu anhelo de libertad está escondido muy dentro; las revelaciones repentinas llegan cuando estás a "
            "solas.",
    },
    "neptune": {
        1: "tienes sensibilidad y un lado soñador, y captas con facilidad el ánimo de los demás; importa proteger "
           "tus propios límites.",
        2: "lo práctico con el dinero no es tu fuerte; la claridad en tus finanzas te protege de las decepciones.",
        3: "piensas en imágenes y tienes una imaginación rica; tus palabras pueden ser poéticas, y vale la pena "
           "revisar que sean precisas.",
        4: "sueñas con un hogar que sea un refugio tranquilo; puede haber algo no dicho en la historia de tu "
           "familia.",
        5: "tienes un lado romántico y talento creativo; en el amor puedes tender a idealizar.",
        6: "te conviene un trabajo donde puedas ayudar o crear; la rutina y el cuidado del cuerpo importan mucho.",
        7: "buscas la pareja ideal; la honestidad te ayuda a ver a la persona real y a amarla.",
        8: "tienes una intuición fuerte e interés por lo oculto; la claridad y la prudencia ayudan con el dinero "
           "compartido.",
        9: "te atraen la búsqueda espiritual y los grandes sueños; tu fe es personal, no formal.",
        10: "te atrae una vocación creativa o de ayuda; encontrar tu camino en el trabajo puede llevar mucho "
            "tiempo, y eso es normal.",
        11: "sueñas con un futuro mejor e idealizas a tus amistades; vale la pena elegir tu círculo con la cabeza "
            "clara.",
        12: "tienes un mundo interior profundo y una intuición fuerte; la soledad y el silencio te llenan.",
    },
    "pluto": {
        1: "tienes una personalidad fuerte y magnética; más de una vez cambias desde la raíz a ti y a tu vida.",
        2: "tu relación con el dinero y las pertenencias pasa por cambios profundos; sabes reconstruir tu "
           "seguridad.",
        3: "tienes una mente penetrante y poder de persuasión; tus palabras influyen en la gente.",
        4: "puede haber procesos difíciles en la historia de tu familia; transformas tus propias raíces y te "
           "fortaleces.",
        5: "amas y creas con pasión; a través de la creatividad y del amor cambias profundamente.",
        6: "puedes trabajar con una entrega total; a través del trabajo o de la salud pasas por renovaciones "
           "profundas.",
        7: "las relaciones son para ti un terreno de cambio profundo; importa construir la pareja de igual a "
           "igual, sin lucha de poder.",
        8: "tienes una gran fuerza interior y el don de renacer; no te dan miedo los temas que otros evitan.",
        9: "tu visión del mundo cambia desde la raíz más de una vez; buscas la verdad hasta el fondo.",
        10: "buscas influencia y eres capaz de grandes logros; tu carrera puede pasar por giros bruscos.",
        11: "las amistades y las comunidades te cambian profundamente; puedes influir en un grupo y en sus metas.",
        12: "tu fuerza está escondida muy dentro; el trabajo interior te renueva.",
    },
}

# Consejo práctico para un planeta en una casa («En la práctica: …»; «Qué ayuda» en «Bases de la carta»)
HOUSE_STEP = {
    "mercury": {
        1: "habla primero y haz preguntas: tus palabras forman la impresión que causas",
        2: "aprende a contar y planear tu dinero en papel, porque una cifra clara te da tranquilidad",
        3: "toma notas, escribe a la gente, aprende con cursos cortos: este es tu elemento natural",
        4: "habla en voz alta con tu familia de las cosas importantes en lugar de guardarlas en la cabeza",
        5: "deja que tus ideas jueguen: escribe, juega con las palabras, cuenta historias",
        6: "ordena tus tareas con listas y planea tu día la noche anterior",
        7: "pon las cosas en claro directamente con tu pareja o tus socios, y anota los acuerdos importantes",
        8: "estudia a fondo la psicología o los temas difíciles, y guarda los secretos ajenos",
        9: "aprende un idioma o una materia que te abra otra mirada sobre el mundo",
        10: "desarrolla tu voz profesional: charlas, textos, negociaciones",
        11: "comparte tus ideas en grupos y comunidades, donde otros las retoman",
        12: "anota tus sueños y tus pensamientos antes de dormir: así la intuición se vuelve palabras",
    },
    "venus": {
        1: "cuida tu aspecto como una forma de disfrutar, no de agradar a otros",
        2: "gasta en lo que de verdad te da un placer duradero, y nota en qué se diferencia de un impulso",
        3: "di en voz alta las cosas lindas que piensas de la gente: una palabra cálida fortalece tus lazos",
        4: "haz que tu casa sea bonita, porque la belleza a tu alrededor influye directamente en tu ánimo",
        5: "regálate citas, pasatiempos y arte: aquí la alegría es una necesidad para ti",
        6: "haz que tu lugar de trabajo sea agradable, y tus relaciones laborales, amables y cálidas",
        7: "en la relación, pongan las cosas en claro abiertamente, y no compres la paz a costa de tus deseos",
        8: "habla con honestidad del dinero compartido y de los deseos: así la confianza se hace más profunda",
        9: "viaja por la belleza: ciudades, museos y otras culturas alimentan tu corazón",
        10: "elige un trabajo que tenga belleza, personas o armonía",
        11: "cuida tus amistades con el mismo esmero que el amor: los amigos son un gran recurso para ti",
        12: "ten una fuente secreta de alegría que te alimente, y no te entregues sin límites",
    },
    "mars": {
        1: "dale movimiento a tu cuerpo cada día, porque si no la energía se convierte en irritación",
        2: "ponte una meta económica concreta y avanza hacia ella por pasos, no a saltos",
        3: "discute ideas, no con personas, y relee los mensajes duros antes de enviarlos",
        4: "pon tu energía en que tu casa sea cómoda, y resuelve las discusiones familiares en el momento",
        5: "lánzate al deporte o a la creatividad: es una salida sana para tu fuego",
        6: "alterna el trabajo intenso con el descanso, y no cargues con más de lo que puedes llevar",
        7: "acuerda con las personas cercanas reglas para discutir, para que una discusión no se convierta en pelea",
        8: "dirige tu fuerza a los cambios profundos, no a una lucha por el control",
        9: "defiende tus convicciones, y pregúntate si tienes disposición para escuchar a los demás",
        10: "ponte metas profesionales ambiciosas, y habla con franqueza, sin dureza, con quienes tienen más "
            "rango",
        11: "toma la iniciativa en el equipo, y deja lugar para las ideas de los demás",
        12: "deja salir el enojo escondido a través del cuerpo, la respiración o un diario",
    },
    "jupiter": {
        1: "permítete pensar en grande, y revisa las promesas que haces",
        2: "invierte en aprendizaje y habilidades: vuelven a ti en forma de dinero",
        3: "enseña a otros y sigue aprendiendo, porque las oportunidades te llegan por la conversación",
        4: "abre tu casa a tus seres cercanos: la generosidad en la familia vuelve como apoyo",
        5: "muestra en público lo que creas, y no le restes valor a tus talentos",
        6: "dale sentido al trabajo de todos los días, sin cargarte de más",
        7: "elige parejas y socios con quienes crecer, y amplíen juntos sus planes",
        8: "confía en proyectos compartidos con gente de fiar: multiplican tus recursos",
        9: "estudia, viaja, busca maestros: ahí está tu suerte",
        10: "di abiertamente cuáles son tus metas, porque las oportunidades llegan a través de tu reputación",
        11: "súmate a comunidades y redes: por medio de los amigos se abren puertas nuevas",
        12: "confía en tu fe interior, y ayuda a otros en silencio, sin alardes",
    },
    "saturn": {
        1: "construye tu confianza con logros pequeños, y no te juzgues con tanta dureza",
        2: "arma un sistema para tu dinero (un presupuesto, ahorros) y reconoce tu propia estabilidad",
        3: "aprende con método y prepara tus intervenciones: así retrocede el miedo a que te juzguen",
        4: "pon tus propias reglas en casa, y suelta los viejos deberes familiares que ya no son tuyos",
        5: "permítete jugar y crear sin exigir un resultado perfecto",
        6: "fija una rutina razonable, y no te hagas responsable de todo a la vez",
        7: "elige relaciones a largo plazo, y acuerden de qué se hace cargo cada quien",
        8: "resuelve las cuestiones de dinero compartido y de confianza con claridad, por escrito y de antemano",
        9: "construye tu propia visión del mundo paso a paso, no con dogmas ajenos",
        10: "planea tu carrera a largo plazo: tu éxito es lento, pero firme",
        11: "elige pocos amigos y de confianza, y asume responsabilidad dentro del equipo",
        12: "dedica tiempo al trabajo interior (terapia, meditación) para que los miedos escondidos pierdan fuerza",
    },
    "uranus": {
        1: "conserva el derecho a cambiar, y no te ajustes a las expectativas ajenas",
        2: "ten una reserva para los cambios bruscos en tus finanzas, y busca formas poco comunes de ganar",
        3: "aprovecha las ideas inesperadas, y llévalas hasta el final",
        4: "acuerda con tus seres cercanos un espacio personal, también en casa",
        5: "prueba pasatiempos y formas de creatividad nuevas cuando te aburras",
        6: "lleva flexibilidad a tu trabajo (trabajo a distancia, horarios cambiantes) para no rebelarte contra "
           "la rutina",
        7: "deja en la relación un lugar para la libertad, para ambas partes",
        8: "prepárate para cambios repentinos en los recursos compartidos, y ten un colchón económico",
        9: "busca enseñanzas y lugares fuera de lo común que amplíen tu mirada",
        10: "elige una carrera donde se valore la originalidad, y no temas cambiar de rumbo",
        11: "busca almas afines entre personas y comunidades poco comunes",
        12: "presta atención a las revelaciones repentinas que llegan en el silencio, y anótalas",
    },
    "neptune": {
        1: "cuida tus límites en el trato con la gente, para no disolverte en sus expectativas",
        2: "contrasta con los hechos tus decisiones de dinero, y no prestes por lástima",
        3: "escribe, dibuja, sueña, y relee dos veces los acuerdos importantes",
        4: "haz de tu casa un puerto tranquilo donde descansar del mundo",
        5: "dale a tu imaginación una salida en el arte, y en el amor mira a la persona tal como es",
        6: "cuida tu cuerpo con suavidad, y nota cómo tu ánimo influye en tu salud",
        7: "revisa si ves a quien amas como una persona real y no como una imagen ideal",
        8: "en la intimidad y en los proyectos compartidos, mantén la claridad sobre el dinero y la confianza",
        9: "explora prácticas espirituales, sin perder el sentido crítico",
        10: "busca un trabajo con sentido, creatividad o ayuda a los demás",
        11: "elige comunidades donde los sueños vayan de la mano con el trabajo real",
        12: "deja tiempo para el silencio, la música o la meditación: así recargas energía",
    },
    "pluto": {
        1: "nota con cuánta fuerza influyes en la gente, y usa esa fuerza con suavidad",
        2: "construye tu independencia económica para no depender de recursos ajenos",
        3: "habla con profundidad y con honestidad, y recuerda que aquí las palabras tienen mucho poder",
        4: "trabaja las historias familiares para que los viejos patrones no se repitan",
        5: "pon pasión en lo que creas, y en el amor no intentes controlar",
        6: "cambia tus hábitos de forma gradual y profunda, no a la fuerza",
        7: "en las relaciones, nota cualquier lucha por la influencia y elige la igualdad",
        8: "permítete atravesar las crisis con apoyo, no en soledad",
        9: "revisa tus creencias cuando la vida te muestre que ya caducaron",
        10: "usa tu influencia en el trabajo con responsabilidad, y gana autoridad sin presionar",
        11: "elige comunidades cuyo objetivo común de verdad cambie algo",
        12: "trabaja con lo oculto (terapia, un diario), porque ahí está tu fuerza",
    },
}

# «¿Por qué?»
WHY_DIGNITY = "Dignidad en el signo: {d}"
DIGNITY_NAME = {"обитель": "su propio signo", "екзальтація": "exaltación", "вигнання": "exilio", "падіння": "caída"}
RULE = ("el aspecto mayor más cercano del punto, si el orbe es de hasta 6°; una casa que el planeta rige se reconoce "
        "por el signo en su cúspide")
