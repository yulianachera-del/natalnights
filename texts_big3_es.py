"""Textos en español de «Головне: Сонце, Місяць і асцендент» (etapa 4 de la versión en español, 26.12.2026).

Las mismas tablas que texts_big3.py / texts_big3_en.py, con las mismas claves, escritas para quien lee en español
(neutro latinoamericano, tú, comillas «…»), no traducidas palabra por palabra. Montaje: es_big3.py. Los pies de
imagen (el segundo elemento de *_ART) se muestran bajo el texto; el dibujo de cada uno se busca por el pie ucraniano
con la misma clave (emblems.picture_for).
"""

TITLE = "Lo esencial: Sol, Luna y Ascendente"
INTRO = ("Piensa en estos tres puntos como tres voces de una misma melodía: el Sol es lo que te enciende, la Luna es "
         "lo que te calma y el Ascendente es la manera en que sales al encuentro del mundo.")
STEPS_TITLE = "Qué ayuda:"

# --- Sol en un signo: (texto, imagen) -------------------------------------------------------------------------------
SUN_ART = {
    "Ari": ("Tu fuerza vital es como la primera chispa de una fogata de primavera: se enciende en cuanto aparece un "
            "desafío, un proyecto nuevo o la oportunidad de ir adonde nadie ha ido. El valor no te cuesta esfuerzo, "
            "es tu estado natural, y donde mejor recargas energía es en movimiento. La impaciencia suele aparecer "
            "cuando no te dejan hacer las cosas a tu manera; en cuanto encuentras algo que merece ese calor, "
            "enciendes también a los demás.", "La primera chispa de una fogata de primavera."),
    "Tau": ("Tu fuerza es como un huerto antiguo: crece sin prisa, pero da fruto cada año. Construyes para que dure "
            "y sabes disfrutar de lo sencillo: el sabor del pan, el sol tibio en la piel, la belleza que se puede "
            "tocar. Cuando el mundo a tu alrededor se acelera, recuerda que tu propio ritmo no es un defecto. Es la "
            "raíz que te sostiene firme en cualquier tormenta.", "Un huerto que da fruto cada año."),
    "Gem": ("Tu fuerza vital es como una brisa que hojea las páginas de un libro: despierta con una idea nueva, una "
            "pregunta inesperada, una conversación animada. Incluso en un día gris, un encuentro interesante puede "
            "devolverte las ganas de vivir. Ves el mundo desde muchos ángulos a la vez, y ese es tu don; para que la "
            "brisa no disperse lo más importante, detente de vez en cuando y pregúntate cuál de todas esas cosas es "
            "de verdad tuya.", "Una brisa que hojea páginas."),
    "Can": ("Tu fuerza vital es como una luz en la ventana de la casa familiar: da calor a las personas que quieres "
            "y les muestra el camino de vuelta. Te dan fuerza tus seres cercanos, las historias de la familia y la "
            "sensación de saber de dónde vienes, y cuidar de otros te sale tan natural como respirar. Solo fíjate en "
            "si junto a esa luz también hay lugar para ti: tu sensibilidad se vuelve fuerza cuando alguien la cuida "
            "a ella también.", "Una luz en la ventana de casa."),
    "Leo": ("Te sale natural brillar como el sol del mediodía: crear, compartir tu calor, ser tú con toda tu fuerza. "
            "Un corazón generoso es tu mayor tesoro, y la gente se acerca a él como se acerca al calor. Vives con "
            "más plenitud cuando haces algo de corazón y no por el aplauso, y justo entonces el reconocimiento llega "
            "solo, sin que lo llames.", "El sol en lo más alto."),
    "Vir": ("Tu fuerza es como las manos de un artesano que encaja piezas pequeñas en un mecanismo preciso. Notas lo "
            "que otros pasan por alto, dónde algo se puede mejorar, ordenar o hacer más útil, y ese es tu talento "
            "silencioso. A veces esa mirada atenta se vuelve contra ti con demasiada dureza; por eso, junto a la "
            "lista de lo que podría salir mejor, ten también la lista de lo que ya salió bien.",
            "Las manos de un artesano sobre un mecanismo fino."),
    "Lib": ("Tu fuerza vital es como una balanza que busca el equilibrio en un mundo que no deja de moverse. Te "
            "importan la armonía, la justicia y la belleza, y sabes ver los dos lados de una historia: tiendes "
            "puentes entre personas que parecían incapaces de escucharse. El equilibrio, sin embargo, empieza por "
            "ti: fíjate en si tu propia voz se pierde en el deseo de paz, porque tú también tienes derecho a querer "
            "cosas.", "Una balanza que busca el equilibrio."),
    "Sco": ("Tu fuerza vital no arde en la superficie sino en lo hondo, como brasas bajo la ceniza: al principio no "
            "se ven, pero no se apagan. Las medias verdades no te bastan; tienes lealtad, voluntad y una capacidad "
            "poco común de salir de una crisis más fuerte de lo que entraste. Esa profundidad se vuelve un recurso "
            "para ti y para otros, sobre todo cuando tienes cerca personas a las que puedes mostrar tanto tu fuerza "
            "como tu vulnerabilidad.", "Brasas bajo la ceniza."),
    "Sag": ("Tu fuerza vital es como una flecha lanzada hacia un horizonte lejano: necesita espacio, movimiento y "
            "sentido. Cobras vida cuando aprendes, viajas o persigues una gran idea por la que vale la pena avanzar, "
            "y tu optimismo entusiasma a los demás. Ayuda bajar de vez en cuando la mirada del horizonte a tus pies: "
            "el sentido no vive solo en lugares lejanos, también en los pasos de cada día.",
            "Una flecha que vuela hacia el horizonte."),
    "Cap": ("Tu fuerza es como un sendero que sube con tenacidad hacia la cima de una montaña: paso a paso, sin "
            "prisa, pero también sin detenerse. Sabes fijarte una meta y trabajar con paciencia hacia ella, y con "
            "los años tu sentido de la responsabilidad y tu constancia te convierten en alguien en quien otros se "
            "apoyan. Solo recuerda que tu valor no se mide por las cimas que alcanzas: las pausas, el descanso y "
            "disfrutar de la subida también son parte del camino.", "Un sendero hacia la cima de una montaña."),
    "Aqu": ("Tu fuerza vital es como una estrella que brilla un poco apartada de su constelación, y justamente por "
            "eso se ve desde lejos. Piensas con independencia, miras al futuro y valoras la libertad, las ideas y a "
            "las personas con las que se puede construir algo nuevo. Ser diferente no es un error sino un don; te "
            "sientes más tú entre almas afines que no te piden ser como todos.",
            "Una estrella apartada de su constelación."),
    "Pis": ("Tu fuerza vital es como la luz de la luna sobre el agua: suave, cambiante, de esas cosas que dan ganas "
            "de tocar. Percibes el mundo con imaginación y compasión, captas los estados de ánimo con facilidad y "
            "entras sin proponértelo en los sentimientos ajenos; este don se abre en el trabajo creativo, en ayudar "
            "a otros y en la búsqueda espiritual. Para no perderte en las olas de los demás, necesitas momentos de "
            "silencio y una manera de distinguir tus sentimientos de los que llegaron de afuera.",
            "Un camino de luz de luna sobre el agua."),
}

# --- Luna en un signo -----------------------------------------------------------------------------------------------
MOON_ART = {
    "Ari": ("Tus sentimientos se encienden como un fósforo al rasparlo: rápido y con fuerza, y se apagan igual de "
            "rápido. Te sientes mejor cuando puedes hacer algo de inmediato: salir a caminar, resolver el problema, "
            "decir con honestidad lo que piensas. El enojo y la impaciencia también son sentimientos tuyos, y no "
            "hay por qué avergonzarse de ellos; lo importante es encontrarles una salida que no lastime a nadie.",
            "Un fósforo que se enciende."),
    "Tau": ("Tus sentimientos buscan suelo firme bajo los pies, como un árbol busca tierra donde echar raíces. La "
            "calma te vuelve a través del cuerpo: buena comida, una noche de sueño completo, un paseo por el parque, "
            "el ritmo conocido del día. Los cambios se llevan mejor cuando algo a tu lado sigue igual y es "
            "confiable: tu taza favorita, un camino conocido, una persona con la que puedes contar.",
            "Un árbol sujeto por sus raíces."),
    "Gem": ("Tus sentimientos viven en las palabras como los pájaros viven en el aire: necesitan espacio y "
            "movimiento. Todo se vuelve más ligero en cuanto una vivencia se puede nombrar, escribir o contar a alguien. "
            "Aun así, de vez en cuando vale la pena plegar las alas y quedarte un poco más con un sentimiento: "
            "detrás del primer pensamiento ligero suele haber una verdad más honda y más callada.",
            "Pájaros que se llaman en el aire."),
    "Can": ("Tus sentimientos son tan profundos como la marea y siguen los mismos ritmos invisibles: a veces suben, "
            "a veces se retiran. Tu hogar y tus seres cercanos te importan muchísimo, y lo que te da seguridad es el "
            "cuidado: el que das y el que recibes. Recuerda que tu propia necesidad de calor importa tanto como las "
            "necesidades de las personas que cuidas.", "La marea del mar."),
    "Leo": ("Tus sentimientos arden como el fuego de una chimenea: dan calor, pero necesitan que alguien sentado "
            "cerca lo note. Te importa sentir que te valoran, y la indiferencia duele más que una discusión abierta. "
            "Parte del reconocimiento que esperas de otros te lo puedes dar tú: elógiate, celebra un logro pequeño "
            "sin esperar aplausos.", "El fuego de una chimenea."),
    "Vir": ("Tus sentimientos se asientan como el agua en un vaso limpio: cuando todo está en su lugar y está claro "
            "qué hacer después. La ansiedad suele calmarse con una tarea concreta: ordenar, hacer un plan, ayudar a "
            "alguien. Fíjate en el momento en que la atención al detalle se vuelve autocrítica: en esos momentos, "
            "la mejor ayuda que puedes darte es amabilidad, no un punto más en la lista.",
            "Agua en un vaso limpio."),
    "Lib": ("Tus sentimientos son como un lago tranquilo: en un día sin viento el cielo se refleja en él, y cada "
            "pelea levanta olas. Necesitas armonía, un entorno agradable y a alguien a tu lado con quien te sientas "
            "a gusto. Recuerda que expresar con honestidad tu molestia también es un camino a la armonía: una paz "
            "en la que lo importante queda sin decir no dura mucho.", "Un lago tranquilo que refleja el cielo."),
    "Sco": ("Tus sentimientos corren hondo, como un río subterráneo: en la superficie todo está en calma, y abajo "
            "hay una corriente fuerte. Rara vez los abres a cualquiera, y necesitas una confianza sin medias "
            "verdades ni cosas no dichas. Esta profundidad tiene un poder sanador, para ti y para quienes te "
            "rodean, sobre todo cuando te permites compartirla con quienes lo merecen.", "Un río subterráneo."),
    "Sag": ("Tus sentimientos son como el viento en las velas: necesitan espacio y la sensación de que algo bueno "
            "espera adelante. Tu ánimo sube con los viajes, las experiencias nuevas, un libro atrapante o una "
            "conversación sobre grandes ideas. Ayuda notar de qué sentimientos huyes a veces hacia los planes para "
            "el futuro: ellos también quieren ser escuchados aquí y ahora.", "Viento en las velas."),
    "Cap": ("Tus sentimientos son como un manantial de montaña bajo el hielo: arriba, contenidos y callados; "
            "abajo, agua que corre. Tienes la costumbre de contar contigo, y encuentras calma en el orden, en un plan "
            "y en la sensación de haber podido. Permítete no ser siempre quien aguanta: pedir apoyo es señal de "
            "madurez, no de debilidad.", "Un manantial bajo el hielo."),
    "Aqu": ("Tus sentimientos son como un cielo que estudias con un telescopio: los miras desde un poco lejos, con "
            "la curiosidad de quien investiga. Necesitas tu espacio personal, y te sientes mejor entre amigos "
            "afines a los que no tienes que explicarles lo obvio. Detrás de esa distancia también viven "
            "sentimientos cálidos e importantes, y de vez en cuando vale la pena dejarlos acercarse.",
            "El cielo a través de un telescopio."),
    "Pis": ("Tus sentimientos son como la neblina sobre un río: suaves y sin bordes claros, absorben con facilidad "
            "el ánimo de quienes te rodean. Recargas energía a solas: con música, agua, sueño, ensoñaciones. Los "
            "límites que protegen tu ternura no son frialdad sino cuidado de ti: te dan un descanso de las "
            "emociones ajenas y te dejan escuchar las tuyas.", "Neblina sobre un río."),
}

# --- Ascendente en un signo -----------------------------------------------------------------------------------------
ASC_ART = {
    "Ari": ("Entras al mundo como un trueno de primavera: rápido, directo, abriendo las puertas de par en par. La "
            "gente siente que en ti siempre hay ganas de actuar, y la vida a menudo te pide ir primero: en un "
            "proyecto, en una discusión, en algo nuevo. Solo vale la pena notar cuándo el impulso nace de un deseo "
            "genuino y cuándo es simplemente la costumbre de no esperar.", "Un trueno de primavera."),
    "Tau": ("Entras a una habitación como la sombra de un árbol grande en un día de calor: a tu lado enseguida todo "
            "se siente más tranquilo y cómodo. La gente te ve como alguien confiable, que no tiene prisa y no habla "
            "a la ligera. Tu propio ritmo no es un obstáculo sino un recurso: es justo lo que hace sentir a otros "
            "que pueden apoyarse en ti.", "La sombra de un árbol grande en el calor."),
    "Gem": ("Entras al mundo como una brisa fresca por una ventana abierta: con vida, con una sonrisa, con una "
            "pregunta lista. La gente te recuerda por la conversación, y tu curiosidad por todo lo que te rodea "
            "hace que sea fácil hablar contigo desde el primer minuto. Es interesante notar qué pasa dentro de ti "
            "cuando todo se queda en silencio: ahí también hay algo que vale la pena escuchar.",
            "Una brisa por una ventana abierta."),
    "Can": ("Entras al mundo como una concha que solo se abre en agua tranquila: con suavidad, con atención, "
            "mirando bien alrededor primero. La gente percibe tu cuidado y tu calidez incluso antes de que te "
            "abras. Esa cautela protege tu sensibilidad, y es bueno tener cerca personas con las que puedas quitarte "
            "la concha sin miedo.", "Una concha que se abre en agua tranquila."),
    "Leo": ("Entras a una habitación como un rayo de sol a través de una cortina: te notan enseguida, y cerca de ti "
            "hace más calor. La gente percibe tu seguridad, tu generosidad y tu dignidad natural. Solo recuerda que "
            "no tienes que brillar todo el tiempo: también te valoran en los días tranquilos y nublados.",
            "Un rayo de sol a través de una cortina."),
    "Vir": ("Entras al mundo en silencio y con serenidad, como un jardinero atento que ve enseguida dónde hace falta "
            "ayuda. La gente percibe tu confiabilidad y tu disposición a echar una mano, y de verdad se puede contar "
            "contigo. Solo recuerda que tu valor no se mide por lo útil que eres: pueden quererte simplemente por "
            "quien eres.", "Un jardinero atento."),
    "Lib": ("Entras a una habitación como una melodía suave: con delicadeza, con calidez, con tacto y buen gusto. A "
            "tu alrededor la gente se siente en equilibrio, y las discusiones parecen apagarse solas. Solo escucha "
            "también lo que quieres tú, no solo lo que les conviene a todos los demás.", "Una melodía suave."),
    "Sco": ("Entras a una habitación como el agua quieta y profunda: superficie en calma, corriente por debajo. La "
            "gente siente tu fuerza antes de que digas una palabra, y a menudo no sabe explicar por qué. La reserva "
            "es tu escudo, y la confianza es la llave con la que abres tú la puerta a tus vínculos más "
            "valiosos.", "Agua quieta y profunda."),
    "Sag": ("Entras al mundo como un viajero con la mochila al hombro: con apertura, con alegría, con una historia lista para "
            "contar. Dices lo que piensas, amas el espacio, y a tu alrededor el mundo parece más amplio que un "
            "minuto antes. Ayuda notar cuándo tu ligereza es una ayuda y cuándo tapa algo importante de lo que hace "
            "falta hablar.", "Un viajero con mochila."),
    "Cap": ("Entras a una habitación como una montaña en el horizonte: con calma, con serenidad, con la sensación de que "
            "sabes adónde vas. La gente te confía tareas de responsabilidad, y tu palabra tiene peso. Permítete "
            "también algo de ligereza: la seriedad es solo una parte de ti, y una sonrisa te queda muy bien.",
            "Una montaña en el horizonte."),
    "Aqu": ("Entras al mundo como un viento fresco de cambio, amistoso, independiente y un poco inesperado. La "
            "gente percibe en ti una mirada distinta y fresca, y a menudo eres tú quien dice lo que otros solo "
            "pensaban. Ser diferente es un don, y no necesitas explicarlo ni justificarlo.",
            "Un viento fresco de cambio."),
    "Pis": ("Entras a una habitación como una ola suave en una playa de arena: con delicadeza, como en un sueño, "
            "casi sin que se note, y aun así todo a tu alrededor se calma. A la gente le resulta fácil hablarte de "
            "lo que más lleva en el corazón, porque percibe tu empatía. Cuida tus propios límites para que esa "
            "apertura no te agote: no toda ola que llega de otro tiene que volverse tuya.",
            "Una ola suave en una playa de arena."),
}

# --- Sol en una casa ------------------------------------------------------------------------------------------------
SUN_HOUSE_ART = {
    1: ("La casa 1 lleva esta fuerza directo a la superficie: tu personalidad, tu aspecto y tu manera de empezar "
        "cosas nuevas son lo más luminoso de ti. La gente ve enseguida quién eres, y te resulta natural estar a la "
        "vista, actuar en tu propio nombre y poner en marcha proyectos nuevos. Te sientes con más vida cuando "
        "vives según tus propias reglas y no según el guion de otra persona."),
    2: ("La casa 2 orienta esta fuerza hacia lo tangible: el dinero, las pertenencias, las habilidades y el valor "
        "que te das. Te importa tener tu propio suelo firme (un ingreso, capacidades, un espacio que sea tuyo), y "
        "de ahí viene tu confianza. Floreces cuando tus talentos se convierten en algo real: un resultado, un "
        "ingreso, algo que puedes sostener en las manos."),
    3: ("La casa 3 teje esta fuerza con la conversación, el aprendizaje y los desplazamientos. Brillas cuando "
        "explicas, escribes, negocias, aprendes algo nuevo o haces viajes cortos, y tus hermanos o vecinos pueden "
        "tener un papel notable en tu vida. Las palabras no son solo una herramienta para ti: son una manera de "
        "ser tú."),
    4: ("La casa 4 guarda esta fuerza muy adentro, como el fuego del hogar familiar. Se alimenta de tus raíces: "
        "la familia, la casa, la historia de las personas de las que vienes, un lugar donde puedes quitarte la "
        "máscara. Te abres más plenamente donde te sientes en casa, y con los años a menudo te conviertes en el "
        "corazón de tu propia familia."),
    5: ("La casa 5 le da a esta fuerza un aire de fiesta: la creatividad, el amor, el juego, los niños, todo lo "
        "que se hace por el gusto de hacerlo. Cobras vida cuando puedes crear, entusiasmarte y compartir tu "
        "generosidad, y la gente se acerca a tu calidez. Lo que mejor te sale es aquello en lo que el trabajo se "
        "siente como juego y no como obligación."),
    6: ("La casa 6 canaliza esta fuerza hacia el trabajo de todos los días: tu empleo, tu rutina, el cuidado de tu "
        "cuerpo y de otras personas. Brillas cuando ves el bien que hacen tus manos y cuando el día tiene un buen "
        "ritmo, y tu salud responde de forma notable a tu ánimo y a tu estilo de vida. Un oficio que dominas de "
        "verdad es una de tus alegrías más hondas."),
    7: ("La casa 7 pone esta fuerza frente a otra persona: te conoces con más facilidad a través de las "
        "relaciones, en la pareja, el matrimonio, los proyectos en común. Junto a alguien cercano te abres más "
        "plenamente, y las parejas que eliges a menudo muestran qué cualidades estás aprendiendo a desarrollar en "
        "ti. Solo cuida de no entregar toda tu fuerza a los demás y guarda una parte para ti."),
    8: ("La casa 8 lleva esta fuerza a lo profundo, a las cosas de las que nadie habla tomando un café: el dinero "
        "y los recursos compartidos, la confianza y la intimidad, las pérdidas y los grandes cambios. Te atrae lo "
        "que está oculto bajo la superficie: la psicología, los motivos de la gente, cómo funcionan de verdad el "
        "dinero y el poder. Cuando algo termina, se rompe o exige honestidad, a menudo es cuando más fuerza "
        "sientes, porque entonces hay algo que llegar a entender hasta el fondo."),
    9: ("La casa 9 llama a esta fuerza hacia horizontes lejanos: el estudio, los viajes, la fe, la búsqueda de un "
        "sentido más grande. Brillas cuando descubres algo nuevo, enseñas a otros o exploras otros países y "
        "culturas, y tu visión de la vida es una parte importante de quien eres. Una vida sin una meta hacia la "
        "cual avanzar pronto empieza a quedarte chica."),
    10: ("La casa 10 eleva esta fuerza a la cima: tu vocación, tu carrera, tu lugar en la sociedad. Te resulta "
         "natural apuntar alto y hacerte visible en tu campo, y el reconocimiento por tu trabajo te llena. Tienes "
         "más energía cuando tu trabajo coincide con aquello en lo que crees, y no cuando solo te da estatus."),
    11: ("La casa 11 reparte esta fuerza entre la gente: los amigos, las almas afines, las comunidades, los "
         "sueños compartidos. Brillas en equipo, cuando juntos pueden crear algo más grande de lo que nadie "
         "lograría por su cuenta, y a menudo eres tú quien reúne a las personas. Los sueños sobre el futuro no "
         "son para ti fantasías ociosas sino combustible."),
    12: ("La casa 12 esconde esta fuerza detrás de una cortina de silencio: no se abre en el escenario sino en la "
         "soledad, el trabajo creativo, la ayuda a otros y el trabajo interior. Necesitas tiempo a solas y un "
         "espacio donde nadie espere una reacción de ti: ahí vuelve tu energía. Muestras lo más hondo de ti donde "
         "sirves a algo más grande que tú."),
}

# --- Luna en una casa -----------------------------------------------------------------------------------------------
MOON_HOUSE_ART = {
    1: ("La casa 1 pone estos sentimientos en tu cara: tu ánimo se nota enseguida, incluso cuando intentas "
        "ocultarlo. Reaccionas con sensibilidad a los lugares y las personas nuevas, y tus primeras impresiones a "
        "menudo las guía la emoción. Es bueno tener cerca personas con las que no tengas que guardar las "
        "apariencias."),
    2: ("La casa 2 ata estos sentimientos a lo tangible: el dinero, las pertenencias, tu propio espacio. La "
        "estabilidad material te da calma (algunos ahorros, cosas que quieres, un entorno conocido), y la "
        "incertidumbre económica golpea tu ánimo más de lo que parece desde afuera. La calma vuelve cuando tienes "
        "en las manos algo en lo que puedes confiar."),
    3: ("La casa 3 saca estos sentimientos en la conversación: todo se vuelve más ligero cuando puedes hablar, "
        "mandar un mensaje o salir a algún lugar cercano. Tu ánimo depende mucho del contacto con la gente "
        "cercana: hermanos, vecinos, amigos de todos los días. El silencio sin nadie con quien hablar puede pesar "
        "más de lo que realmente pesa."),
    4: ("La casa 4 es el hogar natural de la Luna, así que estos sentimientos están muy ligados a la casa y a la "
        "familia. Necesitas un rincón propio donde esconderte del mundo, y las relaciones familiares, sobre todo "
        "con tu madre, influyen de forma notable en tu estado interior. Un hogar acogedor no es para ti un lujo "
        "sino la base de tu tranquilidad."),
    5: ("La casa 5 vuelve estos sentimientos juguetones y generosos: todo se aligera con la creatividad, los "
        "pasatiempos, el romance, el juego con los niños. Tu ánimo sube cuando en tu vida hay algo que da alegría "
        "sin ningún propósito. En lo emocional, te importa que te vean y te valoren en tu trabajo creativo y en "
        "el amor."),
    6: ("La casa 6 ata estos sentimientos a la vida diaria: el trabajo, la rutina, la salud. Tu ánimo depende "
        "mucho de si tu día está en orden, y el estrés a menudo aparece en el cuerpo: el sueño, la digestión, el "
        "cansancio. Te ayuda un buen ritmo diario, y también un trabajo en el que ves el bien que hace tu "
        "cuidado."),
    7: ("La casa 7 ata estos sentimientos a la pareja: en lo emocional vives con más plenitud en una relación, y "
        "tener cerca a alguien querido te da calma. El ánimo de la persona que tienes al lado se te contagia con facilidad, así que "
        "importa distinguir tus sentimientos de los suyos. La soledad puede costarte más que a otros, por eso es "
        "bueno tener también dentro de ti algo en qué apoyarte."),
    8: ("La casa 8 da a estos sentimientos profundidad y cautela. Por fuera puedes hablar con soltura, y aun así "
        "callas durante mucho tiempo lo que más importa. Es algo típico de la Luna en la casa 8: los sentimientos "
        "son fuertes, y justamente por eso se esconden, para no quedar en una posición vulnerable; abres tu "
        "interior solo a alguien en quien confías profundamente. A veces parece que hablas de todo menos de lo "
        "que de verdad duele. Las sacudidas que has vivido (una pérdida, una traición, el final de una relación) "
        "no pasan sin dejar huella, y después de cada una entiendes mejor lo que de verdad necesitas y les tienes "
        "menos miedo a tus propios sentimientos."),
    9: ("La casa 9 pone estos sentimientos en camino: todo se aligera con los viajes, el estudio y las "
        "conversaciones sobre el sentido y las creencias. En lo emocional necesitas sentir que la vida va hacia "
        "algún lado, y la sensación de estancamiento te pesa más que las dificultades de afuera. Un libro, un "
        "curso o un viaje nuevo a menudo te devuelve el equilibrio."),
    10: ("La casa 10 pone estos sentimientos a la vista de todos: tu ánimo está muy ligado a tu trabajo, a tu "
         "reputación y a cómo te juzgan. Reaccionas con sensibilidad a los elogios y las críticas en el trabajo, y "
         "a la gente a menudo le atrae tu capacidad de percibir a los demás: en el trabajo con personas, en el "
         "cuidado, en la crianza. Importa que la carrera no ocupe todo el espacio destinado a tu vida personal."),
    11: ("La casa 11 ata estos sentimientos a los amigos: a menudo encuentras apoyo emocional no solo en tu "
         "familia sino entre almas afines, en un grupo de amigos, un equipo, una comunidad. Todo se vuelve más "
         "ligero cuando formas parte de algo compartido y tienes con quién soñar el futuro. Los amigos son para "
         "ti una segunda familia."),
    12: ("La casa 12 esconde estos sentimientos muy adentro: puedes tardar en notar tus propias emociones o "
         "mostrarlas únicamente cuando no hay nadie cerca. Necesitas silencio y soledad para recuperarte, y sientes el dolor ajeno casi "
         "como si fuera tuyo. Los sueños, el trabajo creativo, la música o una práctica espiritual te ayudan a "
         "oír lo que durante el día no se oye."),
}

# --- «Qué ayuda»: el punto en una casa (primera frase) + una frase más ----------------------------------------------
SUN_HOUSE_STEP = {
    1: "toma tareas en las que se te vea a ti, y no escondas tu iniciativa detrás de nombres ajenos",
    2: "gana dinero con lo que haces bien, y di el precio de tu trabajo sin pedir disculpas",
    3: "escribe, enseña, conversa: tu fuerza crece cuando la pones en palabras",
    4: "arma en casa un rincón que sea de verdad tuyo, y mantén los rituales familiares que te llenan",
    5: "reserva cada semana tiempo para crear o jugar por puro gusto, sin pensar en el resultado",
    6: "elige una tarea diaria de la que sientas orgullo y hazla a tu manera, no solo «como se hace»",
    7: "en la pareja, acuerden dónde le toca brillar a cada uno, para no vivir solo a la luz del otro",
    8: "en una crisis, pregúntate qué es exactamente lo que termina ahora, y déjalo ir",
    9: "planea al menos un viaje o un curso al año que amplíe tu mirada",
    10: "fíjate metas profesionales a un año y habla abiertamente de lo que has logrado",
    11: "asume un papel en una comunidad o un equipo donde tus ideas puedan guiar a otros",
    12: "mantén un tiempo regular a solas: ahí es donde mejor te escuchas",
}
MOON_HOUSE_STEP = {
    1: "fíjate en cómo tu ánimo se ve en tu cara, y date una pausa antes de salir a encontrarte con la gente",
    2: "ten un pequeño fondo «de tranquilidad»: un colchón económico te calma de forma directa",
    3: "cuando sientas ansiedad, habla de lo que sientes o escríbelo, y todo se aligerará",
    4: "haz de tu casa un lugar para recuperarte: la luz, los aromas, las cosas que te dan calor",
    5: "cuando estés triste, vuelve a lo que te da alegría: el juego, la creatividad, el tiempo con los niños",
    6: "cuida tu sueño y tus comidas: tu ánimo está muy ligado a tu cuerpo",
    7: "dile con palabras a la persona cercana lo que necesitas, en lugar de esperar que lo adivine",
    8: "elige solo a personas de confianza para las conversaciones francas, y no te abras a todos a la vez",
    9: "cuando sientas un encierro emocional, cambia de ambiente: un viaje o un libro nuevo te devuelve el "
       "equilibrio",
    10: "separa tu papel en el trabajo de tus propios sentimientos, para que las críticas laborales no se vuelvan "
        "algo personal",
    11: "cuida un grupo de amigos con los que puedas ser tú, y no te dé vergüenza pedir apoyo",
    12: "guarda una tarde tranquila para ti para «digerir» el día, o el cansancio se acumula sin que lo notes",
}
SUN_HOUSE_EXTRA = {
    1: "Antes de una decisión importante, pregúntate: «¿Esto es lo que yo quiero o lo que otros esperan de mí?».",
    2: "Cada pocos meses, revisa cuáles de tus habilidades ya te dan dinero y cuáles todavía esperan su turno.",
    3: "Mantén un blog, unas notas o una correspondencia: escribir con regularidad te ayuda a oír tus propios "
       "pensamientos.",
    4: "Pregunta a tus familiares mayores por la historia de la familia: tus raíces te dan fuerza.",
    5: "Ten al menos un pasatiempo en el que no importe el resultado sino el gusto de hacerlo.",
    6: "Cuida que la atención a otros y a tu trabajo no desplace el cuidado de tu propio cuerpo: el sueño y el "
       "ejercicio también son trabajo.",
    7: "Fíjate en qué te fascina de tus parejas: a menudo es una cualidad que vale la pena desarrollar en ti.",
    8: "Habla del dinero compartido y de los acuerdos con claridad y a tiempo, no cuando la crisis ya se acumuló.",
    9: "Comparte tu visión del mundo (enseña, escribe, cuéntala): al enseñar a otros te entiendes con más "
       "profundidad.",
    10: "Una vez al año, revisa si tu carrera todavía te lleva adonde quieres llegar y no solo adonde te elogian.",
    11: "Escribe tus sueños para el futuro y busca personas con las que puedas hacerlos realidad.",
    12: "Encuentra una práctica tranquila (un diario, una caminata a solas, la meditación) y cuídala como un "
        "recurso.",
}
MOON_HOUSE_EXTRA = {
    1: "Si por la mañana tu ánimo está pesado, no tomes decisiones importantes de inmediato: date una hora.",
    2: "Fíjate en cuándo comprar cosas se vuelve una manera de calmarte, y busca otro camino hacia la calma.",
    3: "Ten a unas cuantas personas a las que puedas escribir simplemente «ahora me está costando» sin dar "
       "explicaciones.",
    4: "Fíjate en qué patrones familiares repites, y elige cuáles conservar y cuáles dejar ir.",
    5: "Permítete jugar y hacer tonterías: la ligereza no es para ti una pérdida de tiempo sino una manera de "
       "recuperarte.",
    6: "Cuando tu cuerpo te avise que hay cansancio, tómalo como una pista sobre tus sentimientos y no solo sobre "
       "tu salud.",
    7: "Antes de reaccionar al ánimo de alguien cercano, pregúntate: «¿Este sentimiento es mío o vino de la otra "
       "persona?».",
    8: "Si notas que hablas de todo menos de lo principal, tómalo como una señal: nombra para ti un sentimiento "
       "real en una sola frase. Ten al menos a una persona (un amigo, tu pareja o un terapeuta) con la que "
       "puedas hablar de cosas profundas con seguridad: con la casa 8, trabajar con un psicólogo no es una "
       "debilidad sino un camino natural.",
    9: "Cuando tus emociones se enreden, busca una mirada más amplia: una charla con alguien sabio o un buen libro "
       "ayudan a poner todo en su lugar.",
    10: "Tener un mundo propio fuera del trabajo te importa tanto como tu carrera: planea tardes y fines de semana "
        "sin temas laborales.",
    11: "Participa en proyectos compartidos que sientas cercanos: la sensación de pertenencia es para ti una "
        "fuente de calma.",
    12: "Lleva un diario de sueños o de sentimientos: en el papel, las emociones que apenas notas se vuelven más "
        "fáciles de entender.",
}

# --- «Qué ayuda»: el punto en un signo ------------------------------------------------------------------------------
SUN_SIGN_STEP = {
    "Ari": "planea al menos una cosa a la semana que empieces tú, y fíjate en cómo eso te devuelve la energía.",
    "Tau": "protege tu propio ritmo: no asumas más de lo que puedes hacer sin prisa.",
    "Gem": "una vez por semana, repasa tus ideas y elige una para llevarla hasta el final.",
    "Can": "recarga energía en casa y entre los tuyos, y pon el cuidado de ti en tu agenda igual que el cuidado de "
           "otros.",
    "Leo": "busca un trabajo en el que tu creatividad se vea, y no esperes permiso para brillar.",
    "Vir": "cuando escribas una lista de pendientes, agrega una lista de lo que ya hiciste.",
    "Lib": "antes de buscar un acuerdo, pon en palabras lo que quieres tú.",
    "Sco": "de vez en cuando haz un inventario honesto: qué en tu vida ya cumplió su ciclo y espera que lo dejes "
           "ir.",
    "Sag": "ten en tu vida una meta grande y un paso pequeño diario hacia ella.",
    "Cap": "cuando planees tus metas, planea también tu descanso: es parte del camino a la cima.",
    "Aqu": "encuentra una comunidad o un proyecto donde tus ideas poco comunes sean justo lo que hace falta.",
    "Pis": "deja cada día un poco de tiempo para el silencio y la creatividad, para poder oír tu propia voz.",
}
MOON_SIGN_STEP = {
    "Ari": "cuando el enojo te domine, déjalo salir primero con movimiento (una caminata rápida, deporte) y deja "
           "la conversación para una hora después.",
    "Tau": "arma tu propio «kit de calma»: la comida, el lugar y los hábitos que te devuelven el equilibrio.",
    "Gem": "si te cuesta decir las cosas en voz alta, escribe: un diario, una carta que no hace falta enviar o "
           "notas en el teléfono te ayudan a nombrar lo que sientes.",
    "Can": "arma en casa un rincón donde puedas recuperarte, y permítete pedir que te cuiden.",
    "Leo": "cada noche, piensa en algo por lo que puedas felicitarte.",
    "Vir": "cuando sientas ansiedad, toma una tarea pequeña y concreta, y detente en cuanto esté hecha.",
    "Lib": "si algo te molesta, dilo con calma y en el momento, sin dejar que se acumule.",
    "Sco": "ten al menos a una persona a la que puedas confiarle cosas profundas, y no pongas a prueba a tus seres "
           "cercanos con el silencio.",
    "Sag": "cuando sientas ganas de escapar hacia los planes, pregúntate primero qué sientes ahora mismo.",
    "Cap": "planea no solo tareas sino también momentos en los que puedas mostrar debilidad y aceptar apoyo.",
    "Aqu": "fíjate en tus sentimientos cálidos y dilos en voz alta a tus seres cercanos, aunque te resulte "
           "extraño.",
    "Pis": "después de estar con gente, date un tiempo a solas para separar tus sentimientos de los ajenos.",
}
ASC_STEP = {
    "Ari": "date un segundo antes de reaccionar: tu primer impulso es un recurso, y una pausa lo vuelve preciso.",
    "Tau": "no dejes que te apuren: di con calma cuánto tiempo necesitas para decidir.",
    "Gem": "cuando conozcas a alguien, después de la charla ligera haz una pregunta más profunda: así empiezan los "
           "lazos cercanos.",
    "Can": "conoce gente nueva en lugares acogedores y seguros, y en un grupo desconocido date tiempo para "
           "acomodarte.",
    "Leo": "permite que te noten, pero no asumas la tarea de entretener a todos todo el tiempo.",
    "Vir": "cuando aceptes ayuda, no te apresures a devolverla de inmediato: deja que el cuidado simplemente esté.",
    "Lib": "cuando sientas la tentación de aceptar por la paz, dite primero qué quieres de verdad.",
    "Sco": "ábrete a la gente poco a poco, ese es tu ritmo natural; solo hazles saber a tus seres cercanos que tu "
           "silencio no es frialdad.",
    "Sag": "en las conversaciones importantes, revisa si tu franqueza se recibió como honestidad y no como dureza.",
    "Cap": "en un equipo nuevo, muestra no solo tu competencia sino también tu calidez: es más fácil confiar en "
           "alguien que sonríe.",
    "Aqu": "no expliques en qué eres diferente, pero deja a la gente un camino para llegar a tu calidez.",
    "Pis": "antes de ver a mucha gente, ponte en sintonía contigo, y después date tiempo a solas para recuperarte.",
}

# --- el aspecto más cerrado -----------------------------------------------------------------------------------------
# «self» — la parte de la persona que representa el punto; «be» y «backed» concuerdan con ella; «the» — con artículo
SELF_FORMS = {
    "sun": {"self": "tu fuerza vital", "be": "está", "backed": "respaldada", "name": "Sol", "the": "El Sol"},
    "moon": {"self": "tus sentimientos", "be": "están", "backed": "respaldados", "name": "Luna", "the": "La Luna"},
    "ascendant": {"self": "tu manera de entrar al mundo", "be": "está", "backed": "respaldada", "name": "Ascendente",
                  "the": "El Ascendente"},
}
ASPECT_NAME = {"conjunction": "conjunción", "sextile": "sextil", "square": "cuadratura", "trine": "trígono",
               "opposition": "oposición"}
BRIDGE = {
    "conj": "Con {self} se funde otro punto de tu carta: {other} está justo al lado de tu {name} "
            "({aspect}, orbe {orb}°).",
    "soft": "{Self} {be} {backed} por otro punto de tu carta: {other} forma un ángulo armonioso con tu {name} "
            "({aspect}, orbe {orb}°).",
    "hard": "Tu carta tiene también un punto que pone a prueba {self}: {other} forma un ángulo tenso con tu {name} "
            "({aspect}, orbe {orb}°).",
}
# el otro punto: cómo se nombra dentro de una frase y al comienzo de una
OTHER = {
    "Sun": ("el Sol", "El Sol"), "Moon": ("la Luna", "La Luna"), "Mercury": ("Mercurio", "Mercurio"),
    "Venus": ("Venus", "Venus"), "Mars": ("Marte", "Marte"), "Jupiter": ("Júpiter", "Júpiter"),
    "Saturn": ("Saturno", "Saturno"), "Uranus": ("Urano", "Urano"), "Neptune": ("Neptuno", "Neptuno"),
    "Pluto": ("Plutón", "Plutón"), "Ascendant": ("el Ascendente", "El Ascendente"),
    "Medium_Coeli": ("el MC", "El MC"), "Mean_North_Lunar_Node": ("el Nodo Norte", "El Nodo Norte"),
    "Chiron": ("Quirón", "Quirón"), "Mean_Lilith": ("Lilith", "Lilith"),
}
POINT_ABOUT = {
    "Sun": "En astrología, el Sol es tu fuerza vital y tu voluntad: lo que te enciende y en quién buscas "
           "convertirte.",
    "Moon": "La Luna son tus sentimientos y tus necesidades: lo que te da calma y cómo reaccionas cuando algo te "
            "toca.",
    "Mercury": "En astrología, Mercurio es tu mente y tu voz: cómo piensas, aprendes, hablas y llegas a acuerdos.",
    "Venus": "Venus es tu capacidad de amar y de disfrutar: lo que te parece bello y valioso, y cómo construyes la "
             "cercanía.",
    "Mars": "Marte es tu impulso de actuar: cómo vas tras lo que quieres, defiendes tus límites y expresas el "
            "enojo.",
    "Jupiter": "Júpiter es el punto del crecimiento y de la fe: donde tienes suerte, lo que amplía tu mundo y te da "
               "optimismo.",
    "Saturn": "Saturno es tu maestro y constructor interior: la responsabilidad, los límites, los miedos y lo que "
              "logras despacio pero para mucho tiempo.",
    "Uranus": "Urano es el impulso de libertad y de cambio: donde quieres ser diferente a todos y donde la vida trae "
              "sorpresas.",
    "Neptune": "Neptuno es la imaginación, los sueños y la compasión: donde los límites se desdibujan y la "
               "inspiración parece llegar de la nada.",
    "Pluto": "Plutón es la fuerza del cambio profundo: donde atraviesas crisis, sueltas lo viejo y encuentras una "
             "autoridad real sobre tu propia vida.",
    "Ascendant": "El Ascendente es tu «puerta de entrada» al mundo: cómo te comportas con gente nueva y la primera "
                 "impresión que causas.",
    "Medium_Coeli": "El MC es el punto más alto de la carta: tu vocación y la manera en que la sociedad te ve.",
    "Mean_North_Lunar_Node": "El Nodo Norte es tu dirección de crecimiento: las cualidades hacia las que la vida "
                             "te sigue llamando, aunque todavía te resulten poco familiares.",
    "Chiron": "Los astrólogos llaman a Quirón «el sanador herido», porque muestra dónde alguien sintió desde "
              "temprano dolor, incomprensión o la sensación de estar «mal». Ese dolor no desaparece sin dejar "
              "huella, y con los años se convierte en una comprensión profunda de otras personas que pasaron por "
              "lo mismo.",
    "Mean_Lilith": "Lilith (la Luna Negra) representa los deseos ocultos y una fuerza que a veces da vergüenza "
                   "mostrar: lo que quienes te rodeaban te enseñaron a contener.",
}
SIGN_ESSENCE = {
    "Ari": "Aries es el signo del valor, la iniciativa y el derecho a ir primero.",
    "Tau": "Tauro es el signo de la estabilidad, el cuerpo y el valor que se puede tocar.",
    "Gem": "Géminis es el signo de la curiosidad, las palabras y una mente en movimiento.",
    "Can": "Cáncer es el signo del hogar, el cuidado y la seguridad emocional.",
    "Leo": "Leo es el signo del derecho a brillar, a hacerse ver y a recibir reconocimiento.",
    "Vir": "Virgo es el signo de la destreza, la utilidad y la atención al detalle.",
    "Lib": "Libra es el signo de las relaciones, el equilibrio y la justicia.",
    "Sco": "Escorpio es el signo de la profundidad, la confianza y la fuerza interior.",
    "Sag": "Sagitario es el signo del sentido, la fe y los horizontes lejanos.",
    "Cap": "Capricornio es el signo de la responsabilidad, las metas y la madurez.",
    "Aqu": "Acuario es el signo de la libertad, la diferencia y el futuro.",
    "Pis": "Piscis es el signo de la compasión, la imaginación y los límites difusos.",
}
WHERE = "En tu carta, {other} está {loc}, en la casa {h}."
WHERE_SAME = "{Other} está muy cerca en tu carta: también {loc} y también en la casa {h}."
WHERE_SAME_SIGN = "{Other} también está {loc} en tu carta, aunque en la casa {h}."
WHERE_ANGLE = "En tu carta, {other} está {loc}, al comienzo de la casa {h}."
HOUSE_MEANS = "La casa {h} trata de {topic}."
# temas de las casas para «trata de …» y «es la casa de …» (sin «tú», que no va tras preposición)
HOUSE_TOPIC = {
    1: "la personalidad, el cuerpo y la impresión que causas", 2: "el dinero, los bienes y la valía personal",
    3: "las conversaciones, los estudios y la gente cercana", 4: "el hogar, la familia y las raíces",
    5: "la creatividad, el amor y la alegría", 6: "el trabajo, la rutina diaria y la salud",
    7: "la pareja y las relaciones cercanas", 8: "los recursos compartidos, la confianza y los cambios profundos",
    9: "la visión del mundo, el estudio, los viajes y la búsqueda de sentido",
    10: "la vocación, la carrera y la reputación", 11: "los amigos, las comunidades y los planes de futuro",
    12: "el descanso, la soledad y el mundo interior",
}
CHIRON_LEAD = "Por eso la pregunta más sensible aquí suena más o menos así: "
CHIRON_QUESTION = {
    "Ari": "«¿Tengo derecho a actuar con valentía y a ocupar mi lugar, y no me castigarán por ello?».",
    "Tau": "«¿Valgo algo por lo que soy, y tendré en qué apoyarme: dinero, calor, seguridad?».",
    "Gem": "«¿Alguien me escuchará, no diré una tontería, entiendo lo suficiente?».",
    "Can": "«¿Tengo un hogar donde me acepten, y tengo derecho a necesitar cuidados?».",
    "Leo": "«¿Tengo derecho a que me vean y a brillar, y no se burlarán de mí por ello?».",
    "Vir": "«¿Lo hago lo bastante bien, y tengo derecho a equivocarme?».",
    "Lib": "«¿Me seguirán queriendo si no estoy de acuerdo, y puedo ser yo en una relación?».",
    "Sco": "«¿Se puede confiar en la gente, y no me traicionarán si muestro mi vulnerabilidad?».",
    "Sag": "«¿En qué debo creer, y tiene sentido mi vida?».",
    "Cap": "«¿Lograré lo suficiente, y reconocerán mis esfuerzos?».",
    "Aqu": "«¿Hay un lugar para mí entre la gente si soy diferente a los demás?».",
    "Pis": "«¿Dónde termino yo y empieza otra persona, y cómo no disolverme en el dolor ajeno?».",
}
LIVE = {
    "conj": "Cuando dos puntos se funden, actúan como uno solo, así que ayuda notar dónde su fuerza conjunta te "
            "sostiene y dónde uno de ellos tapa al otro.",
    "soft": "Un ángulo armonioso ofrece una posibilidad, pero no actúa solo: se enciende cuando te apoyas en él a "
            "conciencia.",
    "hard": "Un ángulo tenso significa que estos temas se enganchan una y otra vez; vivirlo a conciencia es notar "
            "el momento en que se activa una reacción vieja y elegir una nueva.",
}

# --- casas que rigen el Sol o la Luna -------------------------------------------------------------------------------
RULES_ART = ("Tu {name} rige además tu casa {h}, que tiene {sign} en la cúspide: es la casa de {topic}. {link}")
RULES_ART_MANY = "Tu {name} rige además varias de tus casas: {houses}. {link}"
RULES_LINK = {
    "sun": "Así que lo que te llena de fuerza vital resuena de forma natural también en esta parte de tu vida.",
    "moon": "Así que lo que pasa con tus sentimientos resuena también en esta parte de tu vida.",
}
RULES_LINK_MANY = {
    "sun": "Así que lo que te llena de fuerza vital resuena también en estas partes de tu vida.",
    "moon": "Así que lo que pasa con tus sentimientos resuena también en estas partes de tu vida.",
}

# --- rótulos de «Qué ayuda» y plantillas de enlace ------------------------------------------------------------------
STEP_IN_HOUSE = "{name} en la casa {h}"
STEP_IN_SIGN = "{name} {loc}"
STEP_HOUSES = "Las casas {h} y {r} juntas"
STEP_OTHER_HOUSE = "{other} y la casa {h}"
STEP_PAIR = "{the} y {other}"
STEP_HOUSES_TEXT = "toma lo que te da tu casa {h} ({gift}) y llévalo {apply}."
STEP_TOOL_TEXT = "tu herramienta aquí es {tool}; llévala {apply}."
HOUSE_GIFT = {
    1: "la energía para dar el primer paso y la capacidad de ser tú",
    2: "la sensación de suelo firme, el sentido práctico y el gusto por lo tangible",
    3: "la curiosidad, la facilidad de palabra y la soltura para conversar",
    4: "la calidez, el sentido de las raíces y el don de hacer que un lugar se sienta hogar",
    5: "una chispa creativa, alegría y un corazón generoso",
    6: "la dedicación, la destreza y el ojo para el detalle",
    7: "la capacidad de ver a la otra persona y de construir una sociedad",
    8: "la profundidad, una mirada de investigador y el valor en una crisis",
    9: "una visión amplia, la sed de conocimiento y la fe en que las cosas tienen sentido",
    10: "el propósito, la responsabilidad y el deseo de llegar a la cima",
    11: "la amabilidad, una visión del futuro y el espíritu de equipo",
    12: "la intuición, la compasión y el vínculo con tu mundo interior",
}
HOUSE_APPLY = {
    1: "a los comienzos nuevos y a cómo te presentas: habla en tu propio nombre y no esperes a que te inviten",
    2: "a cómo ganas dinero: haz de esto una habilidad por la que la gente paga, y valora tu trabajo",
    3: "a la conversación y al aprendizaje: escribe, explica, comparte lo que sabes",
    4: "a la casa y a la familia: crea en casa un espacio donde tenga lugar",
    5: "a la creatividad y a la alegría: dale forma con un pasatiempo, un proyecto, un juego",
    6: "a tu trabajo diario: incluye esto en tu rutina en lugar de dejarlo para «algún día»",
    7: "a las relaciones: elige parejas y socios que valoren esto en ti",
    8: "a la intimidad y a los proyectos compartidos: habla con claridad del dinero, la confianza y los límites",
    9: "al aprendizaje y a la búsqueda de sentido: estudia, viaja, comparte tu visión del mundo",
    10: "a tu profesión: busca un puesto donde se valore justamente esto, y no lo escondas cuando hables de tu "
        "experiencia",
    11: "a la amistad y a las comunidades: encuentra un círculo de almas afines con el que desarrollar esto",
    12: "al trabajo interior: guarda tiempo para el silencio, un diario, la creatividad a solas",
}
HOUSE_APPLY_ALT = {
    1: "a tus propias iniciativas: pon en marcha lo que tú quieres, sin esperar el momento perfecto",
    2: "a tu base económica: haz un plan de cómo esta habilidad podría darte dinero este año",
    3: "a la conversación de todos los días: asume las charlas que otros siguen posponiendo, y explica con "
       "sencillez lo complicado",
    4: "a la vida familiar: habla con tus seres cercanos de lo que te importa, y mantén los rituales de casa",
    5: "a lo que te da alegría: resérvale tiempo en tu semana con la misma seriedad que al trabajo",
    6: "a tus hábitos: elige una acción diaria que lo ponga en práctica y hazla un mes seguido",
    7: "a la vida en pareja y en sociedad: llega a acuerdos con tus seres cercanos y tus colegas de forma abierta, "
       "de igual a igual",
    8: "a los vínculos profundos: construye la confianza despacio y habla de lo difícil antes de que se vuelva "
       "una crisis",
    9: "a ampliar tus horizontes: elige un curso, un viaje o un libro que te abra una mirada nueva",
    10: "a tu carrera: nombra esto como una de tus fortalezas en las entrevistas, en tu currículum y ante quienes "
        "evalúan tu trabajo",
    11: "a los proyectos compartidos: ofrece tus ideas al equipo y busca personas que las retomen",
    12: "a las horas tranquilas a solas: dedícale tiempo sin público, para ti, y nota cómo vuelve tu energía",
}
TOOL = {
    "Sun": "tu voluntad y la capacidad de ser tú",
    "Moon": "tu intuición y tu cuidado",
    "Mercury": "tu manera de usar las palabras",
    "Venus": "el encanto, el buen gusto y la capacidad de llevarte bien con la gente",
    "Mars": "la determinación y la disposición a dar el primer paso",
    "Jupiter": "el optimismo y la capacidad de ver el panorama completo",
    "Saturn": "la constancia, un plan y la disciplina",
    "Uranus": "la originalidad y el valor de cambiar las reglas",
    "Neptune": "la imaginación, la compasión y la intuición",
    "Pluto": "la profundidad y la capacidad de llevar un cambio hasta el final",
    "Mean_North_Lunar_Node": "la disposición a dar pasos que no son habituales en ti",
    "Chiron": "tu propia experiencia de vulnerabilidad y la capacidad de entender el dolor ajeno",
    "Mean_Lilith": "la honestidad sobre tus propios deseos",
}
CHIRON_SIGN_STEP = {
    "Ari": "permítete pasos pequeños y valientes, y nota que el mundo no se derrumba por ellos.",
    "Tau": "construye la sensación de suelo firme a través del cuerpo y de pequeños hábitos confiables, y no midas "
           "tu valor solo por el dinero.",
    "Gem": "habla y escribe aunque te dé miedo equivocarte: la voz se fortalece con la práctica.",
    "Can": "cuídate como cuidarías a alguien querido, y deja que otros te cuiden.",
    "Leo": "da pasos pequeños para dejarte ver en un círculo seguro: muestra tu trabajo, tu creatividad o tu "
           "opinión a personas que te apoyen, y luego nota que no pasó nada terrible.",
    "Vir": "lleva las cosas a «suficientemente bien» y no a la perfección, y nota que alcanza.",
    "Lib": "practica un «no» amable en cosas pequeñas: las relaciones que aguantan tu opinión son las confiables.",
    "Sco": "ábrete poco a poco y pon a prueba la confianza en pasos pequeños, no con un todo o nada.",
    "Sag": "busca el sentido no en respuestas hechas sino en tu propia experiencia: escribe lo que te importa y "
           "ponlo a prueba con la vida.",
    "Cap": "reconoce tú tus logros, sin esperar un veredicto de arriba, y permítete descansar sin culpa.",
    "Aqu": "busca tu propio círculo: personas con las que puedas ser tú sin dar explicaciones.",
    "Pis": "protege tus límites (silencio, sueño, tiempo a solas) y ayuda a otros sin cargar su dolor como si "
           "fuera tuyo.",
}
PAIR_STEP_SPARE = {
    "conj": "fíjate en cuándo esta fuerza conjunta ayuda y cuándo un tema tapa al otro, y dales voz a los dos.",
    "soft": "apóyate a propósito en este respaldo en los días difíciles: funciona cuando recuerdas que está ahí.",
    "hard": "cuando sientas esa tensión conocida, haz una pausa y nombra para ti qué dos necesidades acaban de "
            "chocar.",
}
RULE = ("el aspecto mayor más cerrado del punto, si su orbe es de hasta 6°; una casa que rige el punto, según el signo "
        "en su cúspide")
