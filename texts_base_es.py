"""«Bases de la carta» en español (etapa 4 de la versión española, parte 2, 26.12.2026).

La contraparte española de texts_base_en (y, a través de ella, de texts_base, texts_base_art, texts_detail y de las
partes de texts_figures y texts_core que usa «Основа карти»). Escrito para quien lee en español, no traducido palabra
por palabra; el sentido de cada texto es el mismo que en ucraniano e inglés, así que los tres idiomas dicen lo mismo
de la misma carta. Las claves son las de las tablas ucranianas (signos «Ari», planetas «sun», puntos «Sun», elementos
«вогонь», modalidades «кардинальний»), para que es_base las busque con los datos de chart_base.

Español neutro de Latinoamérica, «tú», comillas «…», y neutral en cuanto al género de quien lee: nada de adjetivos
con género sobre «tú» («tienes constancia», no «eres constante»).
"""

TITLE = "Bases de la carta"
INTRO = ("Lo que destaca primero: los acentos más fuertes de tu carta, del más importante al menos. Cada punto sale "
         "de dónde están los planetas, y cada uno viene con una imagen que te ayuda a sentirlo. Lee sin prisa y "
         "nota lo que resuena contigo.")
STEPS_TITLE = "Qué ayuda:"
IMAGE = "Imagen"

COUNT_WORDS = {1: "un", 2: "dos", 3: "tres", 4: "cuatro", 5: "cinco", 6: "seis", 7: "siete", 8: "ocho", 9: "nueve",
               10: "diez"}

# --- nombres -----------------------------------------------------------------------------------------------------
POINT = {"Sun": "el Sol", "Moon": "la Luna", "Mercury": "Mercurio", "Venus": "Venus", "Mars": "Marte",
         "Jupiter": "Júpiter", "Saturn": "Saturno", "Uranus": "Urano", "Neptune": "Neptuno", "Pluto": "Plutón",
         "Ascendant": "el Ascendente", "Medium_Coeli": "el MC"}
ARCHETYPE = {"sun": "el Soberano", "moon": "la Guardiana", "mercury": "el Mensajero", "venus": "la Artista",
             "mars": "el Guerrero", "jupiter": "el Sabio", "saturn": "el Arquitecto", "uranus": "el Inventor",
             "neptune": "el Soñador", "pluto": "el Alquimista"}
# «signos de fuego», «predominio de agua», «sin tierra»
ELEMENT = {"вогонь": "fuego", "земля": "tierra", "повітря": "aire", "вода": "agua"}
# al comienzo de una oración: «El agua está presente con moderación…»
ELEMENT_THE = {"вогонь": "el fuego", "земля": "la tierra", "повітря": "el aire", "вода": "el agua"}
# «signos cardinales»
MODALITY = {"кардинальний": "cardinales", "фіксований": "fijos", "мутабельний": "mutables"}

# «Marte (energía, acción y valentía)»
PLANET_CORE = {
    "sun": "voluntad, expresión propia y fuerza vital",
    "moon": "sentimientos, necesidades y sensibilidad",
    "mercury": "la mente, el lenguaje y el intercambio de ideas",
    "venus": "amor, belleza y valores",
    "mars": "energía, acción y valentía",
    "jupiter": "crecimiento, fe y expansión",
    "saturn": "responsabilidad, estructura y aguante",
    "uranus": "libertad, renovación y lo inesperado",
    "neptune": "imaginación, compasión e inspiración",
    "pluto": "fuerza profunda, voluntad de cambio e influencia",
}

# «Marte en Capricornio actúa {style}», «el timón te guía {style}»
SIGN_STYLE = {
    "Ari": "con audacia y de frente, como un primer paso hacia algo nuevo",
    "Tau": "con calma y con el cuerpo, a través de la constancia y de sentir suelo firme bajo los pies",
    "Gem": "con ligereza y curiosidad, a través de las palabras, las preguntas y el intercambio de ideas",
    "Can": "con suavidad y protección, a través del cuidado y de la necesidad de sentir seguridad",
    "Leo": "con generosidad y desde el corazón, a través de la creatividad y del deseo de ser plenamente tú",
    "Vir": "con atención y esmero, a través del trabajo útil y de la mirada para el detalle",
    "Lib": "con tacto y pendiente de los demás, a través de la búsqueda de equilibrio y belleza",
    "Sco": "con profundidad y concentración, con la necesidad de llegar al fondo de las cosas",
    "Sag": "con apertura y esperanza, a través de la búsqueda de sentido y la libertad de ir lejos",
    "Cap": "con medida y aguante, a través de una construcción paciente a largo plazo",
    "Aqu": "con independencia y originalidad, mirando hacia un futuro compartido",
    "Pis": "con sutileza e imaginación, a través de la compasión, la fantasía y la sensación de unidad",
}
ACTS_IN_SIGN = "{name} {loc} actúa {style}."

# «cuando te entregas a {HOUSE_AREA}» — con artículo, porque va después de una preposición
HOUSE_AREA = {
    1: "tu propia persona, tu imagen y tu manera de empezar las cosas",
    2: "el dinero, las pertenencias y el valor que te das",
    3: "las conversaciones, el aprendizaje, los viajes cortos y los hermanos",
    4: "el hogar, la familia y las raíces",
    5: "la creatividad, el enamoramiento, los hijos y el placer",
    6: "el trabajo diario, la salud y los buenos hábitos",
    7: "la pareja, el matrimonio y las relaciones cercanas de a dos",
    8: "los cambios profundos, los recursos compartidos y la intimidad",
    9: "tu visión del mundo, el estudio, los viajes y la búsqueda de sentido",
    10: "tu vocación, tu carrera y tu lugar en el mundo",
    11: "los amigos, las almas afines y los sueños de futuro",
    12: "el silencio, tu mundo interior y la vida espiritual",
}
# «la casa 7 (pareja, matrimonio y relaciones de a dos)»
HOUSE_TOPIC = {
    1: "personalidad, apariencia y comienzos nuevos",
    2: "dinero, bienes y valía personal",
    3: "comunicación, aprendizaje, viajes cortos y hermanos",
    4: "hogar, familia y raíces",
    5: "creatividad, romance, hijos y placer",
    6: "trabajo diario, salud y hábitos",
    7: "pareja, matrimonio y relaciones de a dos",
    8: "cambios profundos, recursos compartidos e intimidad",
    9: "visión del mundo, estudio, viajes y búsqueda de sentido",
    10: "vocación, carrera y lugar en el mundo",
    11: "amigos, almas afines y sueños de futuro",
    12: "silencio, mundo interior y vida espiritual",
}
# «Casi todo lo que te pasa ocurre {HOUSE_SCENE}»
HOUSE_SCENE = {
    1: "en tu manera de presentarte y de empezar cosas nuevas",
    2: "alrededor del dinero, las pertenencias y la autoestima",
    3: "en las conversaciones, los estudios y los viajes cortos",
    4: "en casa, con tu familia",
    5: "en la creatividad, en el amor, con los hijos y en tu tiempo libre",
    6: "en tu trabajo diario, tu rutina y el cuidado de tu salud",
    7: "en la relación de pareja, en el matrimonio o con tus socios",
    8: "en la intimidad, el dinero compartido y los momentos de crisis",
    9: "en el estudio, los viajes y la búsqueda de sentido",
    10: "en el trabajo, en tu carrera y allí donde te juzgan en público",
    11: "entre amigos, en equipos y comunidades",
    12: "a solas, en silencio y en el trabajo interior",
}

# --- stelliums ---------------------------------------------------------------------------------------------------
STELLIUM_TITLE = "Stellium {loc}"
STELLIUM_TITLE_HOUSE = "Stellium {loc} y en la casa {h}"
STELLIUM_HOUSE_TITLE = "Stellium en la casa {h}"
STELLIUM_LEAD = ("{count} planetas se reunieron en un mismo signo, {loc}: {names}. Cuando tantos planetas están "
                 "juntos, los temas del signo suenan con especial fuerza en tu vida, como si toda la carta hablara "
                 "un solo idioma.")
STELLIUM_GIFTS = "Cada uno de estos planetas aporta su matiz: {gifts}."
STELLIUM_LIFE_LINE = "En lo cotidiano se ve así: {life}."
STELLIUM_IN_HOUSE = "Todos están en la casa {h}, así que {text}"
STELLIUM_BALANCE_LINE = ("La otra cara de tanta concentración es el desequilibrio. El equilibrio llega del signo "
                         "opuesto, {opp}: la capacidad de {balance}.")
STELLIUM_HOUSE_LEAD = ("{count} planetas se reunieron en una misma casa, la {h}: {names}. Una casa es un área de la "
                       "vida, y cuando tiene tantos planetas, la mayor parte de tu fuerza fluye hacia allí: {text}")
STELLIUM_HOUSE_SCENE = "La mayoría de tus acontecimientos y decisiones ocurren {scene}."
STELLIUM_HOUSE_BALANCE = ("Para no vivir solo de esta área, dedica tiempo a conciencia a la opuesta, la casa {h} "
                          "({topic}): equilibra el stellium y evita que te desgaste.")
STEP_STELLIUM = "Stellium {loc}"
STEP_STELLIUM_HOUSE = "Stellium en la casa {h}"
STEP_STELLIUM_HOUSE_TEXT = "lleva esta fuerza {apply}."
STEP_OPPOSITE_SIGN = "La cualidad del signo opuesto, {opp}"
STEP_OPPOSITE_SIGN_TEXT = "aprende a {balance}."
STEP_OPPOSITE_HOUSE = "La casa opuesta, la {h}"
STEP_OPPOSITE_HOUSE_TEXT = "cada semana, dedica un poco de tiempo también a esta área: {topic}."
STEP_STELLIUM_BOTH = "Stellium {loc} y la cualidad del signo opuesto, {opp}"

STELLIUM_SIGN = {
    "Ari": ("Con varios planetas en Aries, te sale natural encenderte primero, actuar rápido y abrir caminos "
            "nuevos. Esa valentía es tu recurso. Ayuda notar qué te sostiene hasta el final cuando la primera "
            "chispa se apaga.",
            "Un fósforo que se enciende al primer roce."),
    "Tau": ("Un stellium en Tauro da una gran estabilidad: construyes sin prisa, pero para que dure, y valoras lo "
            "que se puede tocar: tu cuerpo, la naturaleza, la comodidad, la belleza. Apoyarte en tu propio ritmo es "
            "tu fuerza, y los cambios se vuelven más fáciles cuando algo cercano se mantiene igual.",
            "Un roble que crece despacio, pero sobrevive a las tormentas."),
    "Gem": ("Un stellium en Géminis hace de la curiosidad y la mente tu herramienta principal: necesitas ideas "
            "nuevas, conversaciones y gente, aprendes con facilidad y unes cosas distintas. Ayuda tener unos pocos "
            "temas a los que siempre vuelves: así la amplitud se vuelve profundidad.",
            "Un cruce de caminos siempre lleno de tránsito, noticias y encuentros nuevos."),
    "Can": ("Un stellium en Cáncer pone en el centro los sentimientos, la familia y la seguridad: sientes con "
            "profundidad y cuidas a los tuyos. Tu cuidado es un regalo, y necesita volver a ti: permítete también "
            "recibir cuidado.",
            "Una concha que guarda una perla."),
    "Leo": ("Un stellium en Leo trae calidez y fuego creativo: necesitas mostrarte, crear y entregarte de corazón a "
            "lo que haces. Tu fuerza es mayor cuando actúas por alegría y no por el aplauso.",
            "Un sol sobre el escenario que da calor a toda la sala."),
    "Vir": ("Un stellium en Virgo te da maestría en el detalle: notas lo que se puede mejorar y valoras la utilidad "
            "y la calidad. Ayuda dirigir esa mirada atenta no solo a lo que falla, sino también a lo que ya salió "
            "bien.",
            "Un taller donde cada herramienta está en su lugar."),
    "Lib": ("Un stellium en Libra pone en el centro las relaciones y la armonía: ves los dos lados y sabes tender "
            "puentes. El equilibrio se vuelve real cuando en él también hay lugar para tu propia voz.",
            "Un puente que une dos orillas."),
    "Sco": ("Un stellium en Escorpio da profundidad e intensidad: vives con toda tu fuerza, buscas la esencia de las "
            "cosas y sabes volver a la vida. Este poder te sirve mejor donde hay confianza y donde no tienes que "
            "controlarlo todo.",
            "Un pozo hondo con agua clara en el fondo."),
    "Sag": ("Un stellium en Sagitario te llama hacia horizontes lejanos: necesitas libertad, sentido, viajes y "
            "aprendizaje, y sabes inspirar a otros. Ayuda ver sentido no solo en la meta lejana, sino también en "
            "el paso de hoy.",
            "Una flecha lanzada al cielo."),
    "Cap": ("Un stellium en Capricornio hace de ti alguien que construye: te pones metas lejanas y avanzas hacia "
            "ellas con paciencia. Ayuda recordar que vales por algo más que tus resultados, y que el descanso "
            "también es parte del camino a la cima.",
            "Una montaña que se sube paso a paso."),
    "Aqu": ("Un stellium en Acuario da una mente independiente e inventiva: te atraen el futuro, las ideas y las "
            "comunidades de gente afín. Ser diferente es un don, y la calidez con tus seres cercanos evita que te "
            "sientas fuera de lugar.",
            "Una red de estrellas: cada una brilla por su cuenta, pero juntas dibujan una figura."),
    "Pis": ("Un stellium en Piscis llena la personalidad de imaginación y compasión: percibes el mundo con finura y "
            "te entregas con facilidad al arte o al servicio. Los límites que protegen tu sensibilidad evitan que "
            "ese don te agote.",
            "Un océano que refleja el cielo."),
}
STELLIUM_HOUSE = {
    1: "la mayor parte de tu energía va a tu propio camino y a expresarte; ayuda dejarte ver, con audacia.",
    2: "la mayor parte de tu energía va a los recursos y al valor que te das; la estabilidad que creas se vuelve "
       "tu suelo firme.",
    3: "la mayor parte de tu energía va al aprendizaje, la conversación y la gente de tu entorno; las charlas y "
       "el conocimiento te alimentan.",
    4: "la mayor parte de tu energía va al hogar, la familia y las raíces; tu mundo interior y tus seres cercanos "
       "son tu apoyo principal.",
    5: "la mayor parte de tu energía va a la creatividad, el amor y la alegría de vivir; el juego y la inspiración "
       "no son un lujo para ti, sino una necesidad.",
    6: "la mayor parte de tu energía va al trabajo, al servicio y al cuidado de tu salud; un buen ritmo diario te "
       "ayuda a sentir orden y calma.",
    7: "la mayor parte de tu energía va a las relaciones y la pareja; a través de otras personas aprendes mucho de "
       "ti.",
    8: "la mayor parte de tu energía va a los cambios profundos y la intimidad: la confianza, el dinero y los "
       "recursos compartidos, la psicología, todo lo que se esconde bajo la superficie; las crisis que asustan a "
       "otros a menudo se vuelven tus momentos de mayor claridad.",
    9: "la mayor parte de tu energía va a la búsqueda de sentido, el estudio y los viajes; una mirada amplia del "
       "mundo te da fuerza.",
    10: "la mayor parte de tu energía va a tu vocación y tu lugar en el mundo; los logros te llenan cuando están de "
        "acuerdo con tus valores.",
    11: "la mayor parte de tu energía va a la amistad, las comunidades y los sueños de futuro; floreces entre "
        "almas afines.",
    12: "la mayor parte de tu energía va a tu mundo interior, el silencio y la vida espiritual; el tiempo a solas "
        "no es una huida para ti, sino una forma de recuperarte.",
}
STELLIUM_HOUSE_IMAGE = "Un hogar donde se reúne la mayor parte de tu fuerza."
# «Cada uno de estos planetas aporta su matiz: el Sol — voluntad y deseo de mostrarte, …»
PLANET_GIFT = {
    "sun": "voluntad y deseo de mostrarte", "moon": "sentimientos y necesidad de comodidad",
    "mercury": "pensamientos y palabras", "venus": "gusto y amor", "mars": "energía e impulso",
    "jupiter": "fe y amplitud", "saturn": "aguante y seriedad",
    "uranus": "ideas frescas y espíritu de libertad", "neptune": "imaginación y sensibilidad",
    "pluto": "profundidad y fuerza para cambiar",
}
STELLIUM_LIFE = {
    "Ari": "tomas primero lo nuevo, te entusiasmas con facilidad y no soportas esperar, y la rutina aburrida te "
           "cansa más rápido que el trabajo duro",
    "Tau": "no te gusta que te apuren, tardas en elegir, pero luego eliges para siempre; la comodidad física "
           "influye directamente en tu ánimo, y un colchón económico te da paz",
    "Gem": "tienes varios asuntos y conversaciones abiertos a la vez, aprendes rápido y encuentras puntos en común "
           "con facilidad, y sin información nueva enseguida te aburres",
    "Can": "percibes el ánimo de la gente en cuanto entras, recuerdas los detalles que importan a quienes quieres, "
           "y sin un hogar acogedor te sientes a la intemperie",
    "Leo": "te importa que tu trabajo se vea y se valore, te alegras de verdad por los éxitos ajenos y sabes "
           "convertir un día común en una fiesta",
    "Vir": "notas los errores y las imprecisiones antes que nadie, te encanta que todo funcione como un reloj y te "
           "sientes bien cuando eres útil",
    "Lib": "te cuesta decidir a solas, sientes la injusticia y la grosería casi en el cuerpo, y las peleas te "
           "duran mucho tiempo",
    "Sco": "o confías por completo o no confías en absoluto, percibes los motivos ocultos y no soportas las "
           "relaciones superficiales",
    "Sag": "te lanzas rápido a un viaje o a un estudio nuevo, necesitas una gran meta, y la rutina sin sentido "
           "apaga tu fuego",
    "Cap": "planeas con anticipación, asumes responsabilidades aunque nadie te las pida y descansas mejor cuando "
           "el trabajo está hecho",
    "Aqu": "tienes tu propia opinión sobre casi todo, te llevas bien con personas muy distintas, y valoras tu "
           "espacio y no soportas la presión",
    "Pis": "absorbes el ánimo que te rodea como una esponja, empatizas y creas con facilidad, y el ruido y las "
           "prisas te cansan enseguida",
}
# «El equilibrio llega del signo opuesto, Sagitario: la capacidad de {STELLIUM_BALANCE}.» / «aprende a …»
STELLIUM_BALANCE = {
    "Ari": "detenerte a preguntar qué piensan los demás y llegar a un acuerdo antes de lanzarte",
    "Tau": "soltar a veces lo conocido y dejar que el cambio toque lo que parece inamovible",
    "Gem": "elegir unos pocos temas para profundizar y preguntarte para qué necesitas esa información",
    "Can": "ponerte metas propias más allá de la familia y permitirte no solo cuidar, sino también exigir",
    "Leo": "verte como parte de un equipo y disfrutar un éxito compartido tanto como uno propio",
    "Vir": "confiar en el proceso cuando no todo está bajo control y dejar que las cosas sean imperfectas",
    "Lib": "decir primero «yo quiero» y no esperar a que todos estén de acuerdo",
    "Sco": "apoyarte en placeres físicos sencillos y dejar que la vida sea tranquila, sin drama",
    "Sag": "contrastar las grandes ideas con los hechos y escuchar opiniones distintas a la tuya",
    "Cap": "descansar sin culpa y mostrar tu lado más suave a tus seres cercanos",
    "Aqu": "permitirte ser el centro de atención y mostrar tus sentimientos con calidez, no solo tus ideas",
    "Pis": "darles a tus sueños una forma concreta: un horario, una lista, un primer paso pequeño",
}
STELLIUM_STEP = {
    "Ari": "enciéndete primero, pero cada vez acuerda contigo quién terminará el trabajo cuando la chispa se haya "
           "ido.",
    "Tau": "protege tu propio ritmo y construye a largo plazo: un proyecto estable te dará más que diez que "
           "empezaste.",
    "Gem": "elige dos o tres temas para profundizar, y en lo demás permítete simplemente sentir curiosidad.",
    "Can": "organiza tu casa y tu círculo de modo que te llenen, y no solo te quiten fuerza.",
    "Leo": "ten una actividad donde tu creatividad se vea, y no esperes permiso para brillar.",
    "Vir": "lleva las cosas hasta «suficientemente bien», no hasta la perfección, y celebra lo que ya hiciste.",
    "Lib": "antes de buscar un acuerdo, pon en palabras lo que quieres tú.",
    "Sco": "elige unas pocas personas y actividades a las que entregarte por completo, y suelta con honestidad lo "
           "que ya cumplió su ciclo.",
    "Sag": "mantén una gran meta y da cada día un paso pequeño hacia ella.",
    "Cap": "cuando planees las cimas, planea también las paradas para descansar: el descanso es parte del camino.",
    "Aqu": "encuentra una comunidad o un proyecto donde se necesiten tus ideas poco comunes.",
    "Pis": "deja cada día un poco de tiempo para el silencio y la creatividad, para distinguir tus sentimientos de "
           "los ajenos.",
}
# Signos donde el consejo del stellium y el del signo opuesto dicen lo mismo: un solo consejo compartido.
STELLIUM_BOTH = {
    "Gem": "las dos señales llevan al mismo consejo: elige dos o tres temas para profundizar, en lo demás permítete "
           "simplemente sentir curiosidad, y cada vez pregúntate para qué necesitas la información nueva.",
    "Vir": "las dos señales llevan al mismo consejo: lleva las cosas hasta «suficientemente bien», no hasta la "
           "perfección, confía en el proceso cuando no todo está bajo control, y celebra lo que ya hiciste.",
    "Lib": "las dos señales llevan al mismo consejo: antes de buscar un acuerdo, di primero «yo quiero»: pon en "
           "palabras lo que quieres tú, y no esperes a que todos estén de acuerdo.",
    "Cap": "las dos señales llevan al mismo consejo: cuando planees las cimas, planea también las paradas para "
           "descansar, descansa sin culpa y muestra tu lado más suave a tus seres cercanos.",
}

# --- ángulos -----------------------------------------------------------------------------------------------------
# ángulo -> (dónde, forma corta para títulos y etiquetas de los consejos, qué significa para un planeta cercano)
ANGLE_TEXT = {
    "Ascendant": ("en el Ascendente", "en el Ascendente",
                  "Estas cualidades se ven en tu aspecto, en tus modales y en la primera impresión que causas: la "
                  "gente las nota de inmediato."),
    "Descendant": ("en el Descendente", "en el Descendente",
                   "Estas cualidades a menudo te llegan a través de tus parejas y tus seres cercanos: lo que "
                   "encuentras en otros también te dice algo de ti."),
    "Medium_Coeli": ("en el MC, la cima de la carta", "en el MC",
                     "Estas cualidades están ligadas a tu vocación y a tu lugar en el mundo: quieren mostrarse en un "
                     "trabajo que otros puedan ver."),
    "Imum_Coeli": ("en el IC, la base de la carta", "en el IC",
                   "Estas cualidades viven en tus raíces, tu familia y tu mundo interior: esta es la profundidad de "
                   "la que sacas tu fuerza."),
}
ANGLE_LEAD = ("{name} ({core}) está {where} ({near}{orb}° de él). Un planeta cerca de un ángulo es el que más "
              "fuerte suena en una carta, como una voz desde el frente del escenario y no desde los costados.")
ANGLE_NEAR = {True: "justo a ", False: "a "}
ANGLE_IMAGE = {
    "Ascendant": "Una vitrina: todo lo que hay en ella se ve desde la calle.",
    "Descendant": "Un espejo: te ves a través de otras personas.",
    "Medium_Coeli": "Un reflector sobre el escenario: lo que está debajo, lo ve todo el mundo.",
    "Imum_Coeli": "Las raíces de un árbol: no se ven, pero sostienen toda la copa.",
}
ANGLE_USE = {
    "Ascendant": "en los primeros encuentros, las entrevistas y los lugares nuevos, no escondas esta cualidad: "
                 "trabaja a tu favor antes de que digas una palabra.",
    "Descendant": "cuando elijas pareja o socios, nota cuál de tus propias cualidades buscas en ellos, y "
                  "desarróllala también en ti.",
    "Medium_Coeli": "cuando elijas un trabajo o un proyecto, pregúntate si hay lugar en él para esta cualidad; "
                    "donde se necesita, te notan y te valoran.",
    "Imum_Coeli": "organiza tu casa y tu vida diaria para que esta cualidad tenga dónde vivir: así recuperas mejor "
                  "tu fuerza.",
}
ANGLE_PLANET = {
    "Ascendant": {
        "sun": "Irradias confianza y vitalidad, y la gente a menudo ve en ti a alguien que lidera. Ayuda recordar "
               "que no tienes que mostrar fuerza todo el tiempo.",
        "moon": "Tus sentimientos se te ven en la cara; transmites suavidad, calidez y sensibilidad al ambiente, así "
                "que cuidar tu propio ánimo es una parte importante de cuidarte.",
        "mercury": "Transmites vivacidad y curiosidad; la primera impresión es la de una persona rápida y brillante, "
                   "con quien da gusto conversar.",
        "venus": "Tienes encanto a primera vista; la belleza, el gusto y la amabilidad son tu carta de presentación.",
        "mars": "Das la impresión de una persona con energía, directa y decidida, que no le teme a un desafío. La "
                "calma junto a esa fuerza te hace aún más convincente.",
        "jupiter": "Transmites apertura, generosidad y optimismo; la gente siente que a tu lado se respira mejor.",
        "saturn": "Transmites seriedad y reserva, más años de los que tienes, y la gente te confía cosas como a "
                  "alguien de fiar. Con los años, a esa seriedad se le suma ligereza.",
        "uranus": "Tu presencia es poco común e independiente; la gente percibe que no encajas en el molde, y "
                  "justamente eso la atrae.",
        "neptune": "Transmites suavidad, algo de sueño y un poco de misterio; la gente ve en ti sus propios sueños, "
                   "así que importa que sepas quién eres de verdad, y no solo cómo te imaginan otros.",
        "pluto": "Causas una impresión fuerte y magnética; es difícil no notarte y difícil olvidarte.",
    },
    "Descendant": {
        "sun": "Te atraen parejas brillantes y seguras de sí; a través de las relaciones descubres tu propia fuerza.",
        "moon": "Necesitas relaciones cálidas y emocionalmente cercanas; la pareja se vuelve un hogar para ti.",
        "mercury": "Necesitas una pareja con quien conversar; tus relaciones se apoyan en la palabra y las ideas "
                   "compartidas.",
        "venus": "Las relaciones son para ti una fuente de alegría y armonía; atraes a gente amable y bella.",
        "mars": "Te atraen parejas fuertes y firmes; en tus relaciones hay chispa, y las discusiones pueden "
                "ayudarles a entenderse mejor.",
        "jupiter": "Las alianzas amplían tu mundo; tienes suerte con personas que te apoyan y te enseñan.",
        "saturn": "Te tomas en serio las relaciones; la pareja puede llegar más tarde, pero se vuelve un apoyo "
                  "confiable.",
        "uranus": "Necesitas libertad en las relaciones; las parejas pueden ser poco comunes y los vínculos, "
                  "inesperados.",
        "neptune": "Tiendes a idealizar a tus parejas; las relaciones pueden tener una gran profundidad espiritual "
                   "cuando hay claridad en ellas.",
        "pluto": "Las relaciones te cambian a fondo; te atraen las personalidades fuertes, y tienes más felicidad "
                 "donde el poder se comparte por igual.",
    },
    "Medium_Coeli": {
        "sun": "Naciste para que te vean; tu vocación y tu carrera son el escenario principal para expresarte.",
        "moon": "Tu vocación está ligada a las personas, al cuidado o al público, y la sociedad te siente como "
                "alguien de los suyos.",
        "mercury": "Tu profesión está ligada a las palabras, el conocimiento, la comunicación o el comercio.",
        "venus": "Tu vocación está ligada a la belleza, el arte, la diplomacia o el trabajo con personas.",
        "mars": "Tienes ambición e impulso en tu carrera; necesitas un trabajo donde puedas dirigir y lograr.",
        "jupiter": "Tienes suerte en tu carrera; puedes ganarte autoridad, enseñar, dirigir o inspirar.",
        "saturn": "Construyes tu carrera despacio y con firmeza, y con los años te ganas una autoridad real.",
        "uranus": "Tu carrera se sale de lo común: necesitas una profesión donde puedas innovar y cambiar las "
                  "reglas.",
        "neptune": "Te atrae una vocación creativa, espiritual o de ayuda; el camino hacia ella puede ser una larga "
                   "búsqueda, y está bien que así sea.",
        "pluto": "Buscas influencia y tienes capacidad de cambios profundos en tu campo.",
    },
    "Imum_Coeli": {
        "sun": "Tu fuerza se concentra en el hogar y en tu mundo interior; la familia y las raíces son el corazón de "
               "tu vida.",
        "moon": "El hogar y la familia son sagrados para ti; unas raíces emocionales profundas alimentan toda tu "
                "vida.",
        "mercury": "Tu casa está llena de libros, conversaciones y movimiento; piensas mucho en la familia y en el "
                   "pasado.",
        "venus": "Creas un hogar bello y acogedor; la familia es una fuente de armonía y alegría.",
        "mars": "Mucha energía va a la familia, a armar un hogar y a proteger a los tuyos; en casa las cosas pueden "
                "calentarse, pero están vivas.",
        "jupiter": "Tu casa es amplia y acogedora; la familia te da fe y apoyo.",
        "saturn": "Quizás ya en la infancia te tocó crecer pronto y asumir responsabilidades. Con los años, esa "
                  "seriedad temprana puede volverse un apoyo interior en el que te sostienes y que das a otros. De "
                  "vez en cuando vale la pena darte la calidez que tal vez faltó entonces.",
        "uranus": "Tu vida en casa es cambiante y poco común; necesitas libertad incluso en tu propio hogar.",
        "neptune": "El hogar es un refugio tranquilo para tus sueños; puede haber algo no dicho en la historia de "
                   "tu familia, y puedes explorarlo con curiosidad.",
        "pluto": "La historia de tu familia es profunda y nada sencilla; transformas tus raíces y te fortaleces.",
    },
}

# --- el regente de la carta ----------------------------------------------------------------------------------------
RULER_TITLE = "Regente de la carta: {name}"
RULER_LEAD = ("Toda carta tiene un timón: el planeta que rige el signo del Ascendente. Tu Ascendente está {loc}, así "
              "que el timón lo sostiene {name}. {Name} está {ploc}, en tu casa {h}, así que {house_text}")
RULER_STYLE = "Dicho de otro modo, el timón te guía {style}."
RULER_OWN_OUTER = "El planeta está en el signo que él mismo rige, así que su fuerza se muestra aquí con especial claridad."
RULER_TRAD = ("{sign} tiene además un regente más antiguo, el tradicional: {trad}. En tu carta está {loc}, en la casa "
              "{h}, así que parte de tu energía va también hacia {area}.")
RULER_IMAGE = "El timón de tu barco lo sostiene {archetype} ({planet})."
RULER_STEP_RETURN = "Cuando pierdes el rumbo"
RULER_STEP_RETURN_TEXT = "vuelve a {text}."
STEP_IN_HOUSE = "{name} en la casa {h}"
RULER_HOUSE = {
    1: "tú eres tu propio proyecto principal: importa desarrollarte, cuidar tu cuerpo y tu camino, y te sientes "
       "mejor cuando eliges la dirección.",
    2: "la vida gira alrededor de los recursos y los valores: lo que tienes, lo que sabes hacer y cuánto vales a "
       "tus propios ojos.",
    3: "la vida gira alrededor del conocimiento, las palabras y la comunicación; aprendes y llevas mensajes toda "
       "la vida.",
    4: "la vida gira alrededor del hogar, la familia y tu apoyo interior.",
    5: "la vida gira alrededor de la creatividad, el amor y la alegría.",
    6: "la vida gira alrededor del trabajo, el oficio y el ser útil.",
    7: "la vida gira alrededor de la pareja: te abres a través de otras personas.",
    8: "la vida gira alrededor de la transformación profunda, la intimidad y los recursos compartidos.",
    9: "la vida gira alrededor de la búsqueda de sentido, el estudio y los horizontes lejanos.",
    10: "la vida gira alrededor de tu vocación, tu carrera y tus logros.",
    11: "la vida gira alrededor de los amigos, las comunidades y el futuro.",
    12: "la vida gira alrededor de tu mundo interior, la espiritualidad y el servicio.",
}
# «Cuando pierdes el rumbo: vuelve a {RULER_RETURN}.»
RULER_RETURN = {
    1: "lo tuyo: tu cuerpo, tus propios deseos y lo que eliges empezar",
    2: "lo que se puede tocar: ordena tu dinero, haz algo con tus manos, recuerda lo que ya sabes hacer",
    3: "la conversación y el aprendizaje: habla con un hermano, una hermana o una amistad, escribe lo que piensas, "
       "toma un curso corto",
    4: "el hogar y la familia: pon orden en tu espacio, pasa tiempo con tus seres cercanos, recuerda tus raíces",
    5: "la creatividad y la alegría: haz algo solo por el gusto de hacerlo, juega, crea algo propio",
    6: "tu ritmo diario: ordena tu sueño, tu movimiento y tus asuntos, y toma una tarea útil y concreta",
    7: "las personas que tienes al lado: habla de la situación con tu pareja o con alguien de confianza y busquen "
       "juntos una solución",
    8: "la profundidad: mira con honestidad qué vale la pena soltar, y ábrete con alguien cercano",
    9: "el sentido: lee, viaja, habla con un maestro o un mentor",
    10: "tu meta: pon en palabras lo que quieres lograr, y da un paso visible en tu trabajo",
    11: "las almas afines: reúnete con tus amigos o tu comunidad, recuerda el futuro con el que sueñas",
    12: "el silencio: pasa tiempo a solas, descansa, anota tus sueños o tus pensamientos antes de dormir",
}
DIGNITY_TEXT = {
    "обитель": "El planeta está en su propio signo: aquí se siente en casa, y sus cualidades fluyen con facilidad y "
               "nitidez.",
    "екзальтація": "El planeta está en exaltación: aquí sus mejores cualidades parecen iluminadas.",
    "вигнання": "El planeta está en exilio, en el signo opuesto al suyo: sus cualidades se expresan de una manera "
                "poco común, y eso puede volverse tu estilo propio.",
    "падіння": "El planeta está en caída: sus cualidades no siempre salen con facilidad, así que aquí ayudan la "
               "paciencia y la amabilidad contigo, y la fuerza llega con la experiencia.",
}

# --- el planeta dominante ------------------------------------------------------------------------------------------
DOMINANT_TITLE = "Planeta dominante: {name} ({archetype})"
DOMINANT_TITLE_ANGLE = "Planeta dominante: {name} {short} ({archetype})"
DOMINANT_LEAD = ("Si escuchas tu carta como una orquesta, la voz más fuerte en ella es {name} ({core}). Lo indican "
                 "estas señales: {why}. Así que {name} es el planeta dominante, el instrumento principal de tu "
                 "carta: su melodía se oye a través de todas las demás.")
DOMINANT_LEAD_PLAIN = ("Si escuchas tu carta como una orquesta, la voz más fuerte en ella es {name} ({core}): el "
                       "instrumento principal de tu carta, cuya melodía se oye a través de todas las demás.")
DOMINANT_WHY = {
    "ruler": "rige tu carta",
    "trad": "es el regente tradicional de tu Ascendente",
    "angle": "está {angle} ({orb}°)",
    "own": "está en su propio signo",
    "exalted": "está en exaltación",
    "own_outer": "está en el signo que rige",
    "sun_sign": "rige el signo de tu Sol",
    "moon_sign": "rige el signo de tu Luna",
    "aspects": "tiene {n} aspecto{s} cercano{s}",
}
DOMINANT_WHY_ANGLE = {"Ascendant": "en el Ascendente", "Descendant": "en el Descendente",
                      "Medium_Coeli": "en el MC", "Imum_Coeli": "en el IC"}
DOMINANT_LIFE_LINE = "En lo cotidiano se nota así: {life}."
DOMINANT_ARENA = "{acts} Su escenario principal es la casa {h} ({topic})."
STEP_DOMINANT = "{name} como planeta dominante"
DOMINANT_TEXT = {
    "sun": ("Cuando domina el Sol, la personalidad se construye alrededor de la voluntad y la expresión propia: "
            "importa ser autor de tu propia vida y tener algo que sea tuyo. Tu zona de crecimiento es no depender "
            "del reconocimiento: tu luz es tuya aun sin aplausos.",
            "El Sol en el centro de su propio sistema: todo lo demás gira a su alrededor."),
    "moon": ("Una Luna dominante pone en el centro de la vida los sentimientos, los seres cercanos y la sensación "
             "de hogar: las decisiones se toman con el corazón, y tu fuerza está en sentir y cuidar. Tu zona de "
             "crecimiento es proteger tu propia sensibilidad con el mismo esmero con que proteges a los demás.",
             "Una Luna que refleja la luz: reflejas con finura el ambiente que te rodea."),
    "mercury": ("Un Mercurio dominante pone en el centro la mente y las palabras: conoces el mundo a través de "
                "preguntas, conversaciones e información, y tu fuerza crece donde hay algo que explicar, conectar o "
                "acordar. Tu zona de crecimiento es darle descanso a la mente, para que los pensamientos no den "
                "vueltas sin fin.",
                "Un mensajero entre mundos: llevas las ideas de una persona a otra."),
    "venus": ("Una Venus dominante hace del amor, la belleza y la armonía tus valores principales: quieres que la "
              "vida sea agradable y las relaciones, cálidas. Tu zona de crecimiento es no esquivar los conflictos a "
              "tu propia costa, porque la honestidad también sirve a la armonía.",
              "Una artista que embellece cualquier espacio."),
    "mars": ("Un Marte dominante le da a la personalidad espíritu de lucha: necesitas una meta, movimiento y un "
             "desafío, y tu fuerza se muestra en la acción. Tu zona de crecimiento es elegir por qué vale la pena "
             "luchar y descansar entre una batalla y otra.",
             "Un guerrero que despierta con el sonido de la trompeta: te sientes mejor en movimiento."),
    "jupiter": ("Un Júpiter dominante le da a la personalidad amplitud y optimismo: te importa crecer, aprender y "
                "ver un sentido, y a la gente la atrae tu fe en que las cosas pueden ir mejor. Tu zona de "
                "crecimiento es encontrar la medida justa, para que la amplitud no se vuelva dispersión.",
                "Un sabio caminante para quien el horizonte siempre está un poco más allá."),
    "saturn": ("Un Saturno dominante pone en el centro la responsabilidad, la paciencia y la estructura: construyes "
               "tu vida para que dure, ladrillo a ladrillo, y con los años te vuelves un apoyo para otros. Tu zona "
               "de crecimiento es la suavidad contigo: tienes derecho a equivocarte y a descansar.",
               "Un arquitecto que levanta una casa sólida: despacio, pero para muchos años."),
    "uranus": ("Un Urano dominante le da a la personalidad independencia y originalidad: necesitas libertad, "
               "novedad y el derecho a hacer las cosas a tu manera. Tu zona de crecimiento es cambiar sin destruir "
               "lo que te importa.",
               "Un rayo que ilumina el cielo de repente y con fuerza."),
    "neptune": ("Un Neptuno dominante llena la personalidad de imaginación, compasión y sensibilidad para lo sutil: "
                "percibes más de lo que puedes explicar. Tu zona de crecimiento son unos límites claros que le den "
                "forma a tu inspiración.",
                "Niebla sobre el mar: todo suave, misterioso y profundo a la vez."),
    "pluto": ("Un Plutón dominante le da a la personalidad profundidad, poder y capacidad de transformación: no te "
              "conformas con la superficie, atraviesas crisis y sales de ellas con cambios reales. Tu zona de "
              "crecimiento es confiar en la vida y soltar la necesidad de controlarlo todo.",
              "Un ave fénix que renace de sus cenizas."),
}
DOMINANT_LIFE = {
    "sun": "te sientes mejor donde puedes tomar tus propias decisiones y ver tu aporte, y pierdes energía "
           "enseguida cuando tienes que seguir reglas ajenas que para ti no tienen sentido",
    "moon": "tu ánimo influye notablemente en tu energía, recuerdas cómo te trató la gente y sientes con fuerza el "
            "ambiente en casa o en el trabajo",
    "mercury": "siempre estás leyendo, escribiendo o discutiendo algo, explicas con facilidad las cosas "
               "complicadas, y sin información nueva enseguida te aburres",
    "venus": "te importa cómo se ve el espacio que te rodea, sabes suavizar los conflictos, y la grosería te saca "
             "del equilibrio por mucho tiempo",
    "mars": "decides rápido, compites incluso donde nadie más compite, y sin movimiento te vuelves irritable",
    "jupiter": "te entusiasmas con facilidad con planes nuevos, te encanta aprender y viajar, y la gente acude a ti "
               "en busca de consejo o de esperanza",
    "saturn": "asumes responsabilidades antes que nadie, no te gusta depender del azar, y te exiges más que a "
              "cualquiera",
    "uranus": "los marcos rígidos te quedan estrechos, eres de quienes prueban primero lo nuevo, y en tu vida los "
              "giros inesperados ocurren más a menudo que en la de otros",
    "neptune": "percibes el ánimo de las personas y de los lugares, te sumerges con facilidad en la música, el arte "
               "o la fantasía, y te cuesta decir «no» a quien la está pasando mal",
    "pluto": "la charla superficial no te interesa, percibes los motivos ocultos y atraviesas crisis que te cambian "
             "de verdad",
}
DOMINANT_PRACTICE = {
    "sun": "ten al menos un área donde tú decides (un proyecto, un pasatiempo, un negocio), y cada semana haz en "
           "ella algo que puedas mostrar",
    "moon": "cuida tus necesidades básicas (sueño, comida, calor) con la misma atención que tu trabajo, y ten un "
            "lugar donde puedas simplemente ser tú",
    "mercury": "anota tus pensamientos para que no sigan dando vueltas en tu cabeza, y toma pausas sin pantallas "
               "ni conversaciones",
    "venus": "haz cada día algo solo por placer, y di con honestidad lo que quieres, aunque altere la paz general",
    "mars": "planea ejercicio físico regular, y elige en cada temporada una sola batalla que valga tu fuerza",
    "jupiter": "contrasta los grandes planes con tu calendario y tu presupuesto, y dirige tu generosidad adonde de "
               "verdad hace falta",
    "saturn": "planea el descanso como una tarea que no se negocia, y cada semana anota lo que ya hiciste, no solo "
              "lo que falta",
    "uranus": "guarda para ti una zona de libertad total, e introduce los cambios poco a poco para no romper lo que "
              "te importa",
    "neptune": "dale a tu imaginación una forma regular (la creatividad, una práctica, el servicio) y revisa los "
               "hechos antes de las decisiones importantes",
    "pluto": "encuentra un espacio seguro para la profundidad (terapia, un diario, una amistad honesta) y nota "
             "dónde podrías soltar el control",
}

# --- formas de la carta (Marc Edmund Jones) ------------------------------------------------------------------------
CHART_SHAPES = {
    "bundle": ("Forma de la carta: Haz", "La forma de Haz",
               "Los diez planetas se reúnen en un tercio del círculo. Marc Edmund Jones, que describió las formas "
               "de las cartas, veía en esto concentración: tus fuerzas se enfocan en unos pocos temas, y ahí puedes "
               "llegar a una profundidad real. Vale la pena asomarte de vez en cuando a las áreas vacías: pueden "
               "esperarte allí recursos inesperados.",
               "Un rayo de luz reunido por una lente."),
    "bowl": ("Forma de la carta: Cuenco", "La forma de Cuenco",
             "Todos los planetas están en una mitad del círculo, y la otra mitad está vacía. Una carta así habla de "
             "autosuficiencia y plenitud interior: llevas dentro un cuenco de experiencia. La mitad vacía no es una "
             "carencia, sino un espacio hacia el que tu experiencia puede derramarse cuando la compartes.",
             "Un cuenco que se llena y luego se ofrece a otros."),
    "bucket": ("Forma de la carta: Cubo", "La forma de Cubo",
               "Nueve planetas se reúnen en una mitad del círculo, y {planet} queda aparte, como el asa de un cubo. "
               "A través de este planeta tu energía sale al mundo: sus temas ({core}) se vuelven la palanca que "
               "levanta todo lo demás. Merece tu atención: es tu canal especial.",
               "Un cubo con asa: todo el peso se levanta desde un solo punto."),
    "locomotive": ("Forma de la carta: Locomotora", "La forma de Locomotora",
                   "Los planetas ocupan dos tercios del círculo, y un tercio queda vacío. Una carta así da impulso "
                   "y tenacidad: parece que siempre avanzas hacia una meta. El tercio vacío recuerda que la fuerza "
                   "también necesita descanso.",
                   "Un tren que tira con seguridad de sus vagones."),
    "seesaw": ("Forma de la carta: Balancín", "La forma de Balancín",
               "Los planetas forman dos grupos enfrentados. La vida a menudo transcurre entre dos polos, y ves bien "
               "los dos lados. Tu fuerza no está en elegir uno, sino en encontrar el movimiento entre ellos y "
               "unirlos.",
               "Un balancín que se mueve solo porque tiene dos extremos."),
    "splash": ("Forma de la carta: Salpicadura", "La forma de Salpicadura",
               "Los planetas están repartidos por todo el círculo, sin grandes huecos. Casi todo te interesa, y "
               "puedes desplegarte en muchas áreas. Ayuda tener unas pocas direcciones principales, para que la "
               "riqueza de intereses reúna tu fuerza en lugar de dispersarla.",
               "Un cielo estrellado con luz por todas partes."),
}
SHAPE_BUCKET_TITLE = "{title}, con {planet} como asa"
SHAPE_LEAD = ("El planeta que lidera es {planet} ({core}): está en el borde delantero del grupo y arrastra a los "
              "demás, así que las etapas nuevas de tu vida suelen empezar con sus temas.")
SHAPE_EMPTY = ("La parte vacía del círculo cae en {houses}: {topics}. Estas áreas no desaparecen de tu vida; "
               "simplemente llegas a ellas a propósito y no por costumbre, y allí a menudo te esperan "
               "descubrimientos inesperados.")
SHAPE_STEP = {
    "bundle": "cada pocos meses, permítete algo de un área «vacía»: allí pueden esperarte recursos.",
    "bowl": "nota hacia qué apunta la mitad vacía del círculo, y busca allí a conciencia personas y cosas que te "
            "complementen.",
    "bucket": "dale al planeta del asa una tarea donde pueda llevar la delantera: toda tu energía pasa por él.",
    "locomotive": "da cada día un paso hacia tu meta principal: tu fuerza está en un movimiento que no se detiene.",
    "seesaw": "no elijas un lado para siempre: busca maneras de que los dos grupos de planetas trabajen juntos.",
    "splash": "elige unos pocos temas principales para cada año, para que la amplitud de tus intereses no disperse "
              "tu fuerza.",
}

# --- figuras de aspectos -------------------------------------------------------------------------------------------
# «por un lado, la necesidad de {NEED}»
NEED = {
    "Sun": "mostrarte y que te noten",
    "Moon": "sentir seguridad y tener apoyo emocional",
    "Mercury": "entender, explicar y tener tu propia opinión",
    "Venus": "amar, sentir que te aman y vivir en armonía",
    "Mars": "actuar, ganar y defender lo tuyo",
    "Jupiter": "crecer, tener espacio y creer en un sentido",
    "Saturn": "ser de fiar, mantener el orden y cumplir tus compromisos",
    "Uranus": "tener libertad y vivir a tu manera",
    "Neptune": "soñar, sentir compasión y sentirte parte de algo más grande",
    "Pluto": "tener poder sobre tu propia vida y llegar al fondo de las cosas",
    "Ascendant": "ser tú en la manera en que te presentas ante la gente",
    "Medium_Coeli": "recibir reconocimiento y tener tu propio lugar en el mundo",
}
# «Bajo presión, se ve así: {STRESS}.»
STRESS = {
    "Sun": "o demuestras tu valía más allá de tus fuerzas, o te escondes para no arriesgarte a que te juzguen",
    "Moon": "el ánimo cambia de golpe, aparece la ansiedad, y te dan ganas de esconderte en casa o de «comerte» las "
            "preocupaciones",
    "Mercury": "los pensamientos dan vueltas y las discusiones se encienden con facilidad, o al revés, te da miedo "
               "decir lo que piensas",
    "Venus": "cedes por la paz, sientes celos o intentas «ganarte» el amor con regalos y favores",
    "Mars": "aparecen la irritación, las palabras duras y las decisiones apuradas, o el enojo se queda apretado por "
            "dentro",
    "Jupiter": "tomas demasiados planes y promesas a la vez, sobrestimas tus fuerzas y vives con un «todo o nada»",
    "Saturn": "aparecen el miedo a equivocarte, una autocrítica dura y la costumbre de cargar con todo sin pedir "
              "ayuda",
    "Uranus": "llegan las rupturas bruscas y la rebeldía contra las reglas, y sientes encierro incluso donde no hay "
              "límites",
    "Neptune": "aparecen la confusión y la desilusión con la gente, y te tienta escapar a la fantasía, a las series "
               "o a rescatar a otros",
    "Pluto": "quieres controlarlo todo, las reacciones se vuelven «todo o nada», surgen luchas de poder y las "
             "crisis te obligan a cambiar",
    "Ascendant": "cuidas demasiado cómo te ves, o te escondes detrás de una máscara que no deja ver lo que de verdad "
                 "sientes",
    "Medium_Coeli": "el trabajo se lo lleva todo, y temes fracasar en público o empiezas a depender de la opinión "
                    "ajena",
}
# «lo que surge es {MATURE}.»
MATURE = {
    "Sun": "una confianza que no necesita demostrar nada",
    "Moon": "la capacidad de darte seguridad a ti",
    "Mercury": "una palabra clara y convincente, y la capacidad de llegar a acuerdos",
    "Venus": "una cercanía en la que también caben tus deseos",
    "Mars": "una valentía dirigida a una meta y no contra las personas",
    "Jupiter": "una generosidad y una fe respaldadas por pasos reales",
    "Saturn": "una confiabilidad tranquila y la capacidad de llevar las cosas hasta el final",
    "Uranus": "una libertad que no destruye nada",
    "Neptune": "creatividad, compasión e intuición con límites claros",
    "Pluto": "una fuerza profunda: la capacidad de soltar, renovarte y acompañar a otros en sus crisis",
    "Ascendant": "la soltura con que entras en cualquier situación",
    "Medium_Coeli": "una vocación que de verdad es tuya, no ajena",
}
STEP = {
    "Sun": "cada semana, haz una cosa solo para ti y muestra el resultado al menos a una persona",
    "Moon": "crea un ritual sencillo que te calme (una caminata, una ducha tibia, unas líneas en un diario), y en "
            "los días tensos pregúntate: «¿Qué me falta ahora?»",
    "Mercury": "antes de una conversación importante, escribe tu punto de vista en tres oraciones, y al final "
               "acuerden un próximo paso concreto",
    "Venus": "antes de aceptar, pregúntate qué quieres tú, no solo qué mantendrá la paz",
    "Mars": "dale a tu energía una salida física (deporte, una caminata rápida, un empujón en el trabajo) antes de "
            "que estalle contra la gente",
    "Jupiter": "elige una gran meta al año, y pon a prueba cada plan con la pregunta: «¿cuánto tiempo y energía me "
               "va a llevar de verdad?»",
    "Saturn": "divide las tareas grandes en pasos pequeños, celebra lo hecho y entrega a conciencia una parte de la "
              "responsabilidad a otros",
    "Uranus": "guarda en tu agenda un espacio que sea solo tuyo, y cambia las cosas poco a poco y no de golpe",
    "Neptune": "revisa los hechos antes de decidir, y dale forma a tus sueños: la creatividad, el voluntariado, una "
               "práctica espiritual",
    "Pluto": "nota los momentos en que quieres controlarlo todo, y suelta al menos una parte; la terapia o una "
             "charla honesta con alguien cercano te ayudan a atravesar una crisis en lugar de pelear contra ella",
    "Ascendant": "permítete mostrarte sin perfección: en tu aspecto, en tus modales, en tus primeros pasos "
                 "en algo nuevo",
    "Medium_Coeli": "separa tu valía de tu cargo y de las calificaciones ajenas, y ponte metas que te queden bien a "
                    "ti y no a las expectativas de otros",
}
CROSS_STYLE = {
    "кардинальний": "La figura es cardinal: la tensión se enciende con las crisis y exige actuar de inmediato. "
                    "Reaccionas rápido y tomas la situación en tus manos, aunque corres el riesgo de actuar con "
                    "prisa y cargar con todo a la vez.",
    "фіксований": "La figura es fija: la tensión se acumula despacio y dura mucho. Tienes aguante y no te rindes, "
                  "aunque puedes aferrarte con terquedad a lo que ya no funciona y cambiar solo bajo una presión "
                  "fuerte.",
    "мутабельний": "La figura es mutable: la tensión se dispersa en muchas tareas y preocupaciones pequeñas. Tienes "
                   "flexibilidad e ingenio, aunque puedes ir de una opción a otra, así que te ayuda una prioridad "
                   "clara.",
}
# «cuando la presión crece, te ayuda {RELEASE_HOUSE}.»
RELEASE_HOUSE = {
    1: "tomar las cosas en tus manos y elegir por dónde empezar, sin esperar permiso",
    2: "apoyarte en tus propios recursos (dinero, habilidades, tu cuerpo) y hacer algo tangible con las manos",
    3: "hablar y escribir lo que está pasando, consultar a tus hermanos o a tus amistades, y aprender algo nuevo",
    4: "volver a casa, a tu familia y a tus raíces, y armar un espacio donde recuperarte",
    5: "crear, jugar y hacer algo por alegría y no por el resultado",
    6: "ordenar tu ritmo diario: sueño, movimiento, orden en tus asuntos y pequeñas acciones útiles",
    7: "acudir a tu pareja o a alguien cercano: hablar de lo que pasa, pedir apoyo y buscar una solución en "
       "conjunto, no en soledad",
    8: "mirar con honestidad qué vale la pena soltar, y confiar en alguien con quien puedas abrirte",
    9: "buscar un sentido más amplio: estudiar, viajar, consultar a quienes te guían",
    10: "ponerte una meta clara y dar pasos visibles en el trabajo del que te haces cargo",
    11: "apoyarte en tus amigos y en las almas afines, y recordar para qué futuro es todo esto",
    12: "retirarte, descansar y darte silencio para poder escucharte",
}
# «aprende a {RELEASE_SIGN}.»
RELEASE_SIGN = {
    "Ari": "actuar enseguida y de frente, sin postergar",
    "Tau": "tomarte tu tiempo y apoyarte en el cuerpo (sueño, comida, una caminata) y en lo que ya demostró su valor",
    "Gem": "hablar, preguntar, reunir opiniones distintas y mantener abiertas varias opciones",
    "Can": "cuidar los sentimientos, los tuyos y los ajenos, y crear una sensación de seguridad",
    "Leo": "actuar con sinceridad y desde el corazón, sin esconderte ni esconder lo que quieres",
    "Vir": "dividir la situación en pasos concretos y dar el primero que sea útil",
    "Lib": "buscar un equilibrio justo, escuchar a la otra parte y llegar a un acuerdo",
    "Sco": "hablar con honestidad de las cosas profundas, aunque incomoden, y no conformarte con medias verdades",
    "Sag": "mirar el panorama completo, buscar sentido y no temerle a la experiencia nueva",
    "Cap": "asumir responsabilidad, planear y construir poco a poco, paso a paso",
    "Aqu": "mirar la situación desde afuera, dejar lugar a la libertad, la tuya y la de los demás, y probar lo poco "
           "convencional",
    "Pis": "confiar en tu intuición, dejar lugar a la compasión y al silencio, y no exigirte claridad inmediata",
}

TSQUARE_TITLE = "Cuadratura en T: {a} y {b} en oposición, {c} en el vértice"
TSQUARE_LEAD = ("Tu carta tiene una figura que parece un arco tenso: tres puntos unidos por la tensión. Los dos "
                "extremos del arco, {a} y {b}, están uno frente al otro, y {c} sostiene la flecha: toda la tensión "
                "converge en el vértice.")
TSQUARE_NEEDS = ("La tensión principal está entre dos necesidades: por un lado, la necesidad de {need_a}; por otro, "
                 "la necesidad de {need_b}. Busca salida a través de {c}: la necesidad de {need_c}.")
TSQUARE_OUT = "Esta tensión sale a la luz{where}."
TSQUARE_OUT_WHERE = " a través de {area}"
TSQUARE_APEX = "Bajo presión, se ve así: {stress}."
TSQUARE_MATURE = "Cuando trabajas esta tensión a conciencia, lo que surge es {mature}."
TSQUARE_RELEASE = ("El arco tiene además un punto vacío: frente al vértice, en tu casa {h} ({topic}), en {sign}. Allí "
                   "no hay planetas, y justamente por eso esta área se vuelve tu llave del equilibrio: te ayuda a "
                   "vivir con más calma la tensión que llevas.")
STEP_RELEASE_HOUSE = "La casa {h}, tu apoyo"
STEP_RELEASE_HOUSE_TEXT = "cuando la presión crece, te ayuda {text}."
STEP_RELEASE_SIGN = "El signo de {sign}"
STEP_RELEASE_SIGN_TEXT = "aprende a {text}."
STEP_APEX = "{c} en el vértice"
STEP_SWING = "{a} y {b}"
SWING_STEP = "planea tu semana para que haya tiempo para las dos áreas: así el balancín no tendrá que moverse tan fuerte."
SWING = ("{a} y {b} están uno frente al otro, así que la vida se siente como un balancín: cuando te entregas a "
         "{area_a}, algo te jala hacia {area_b}, y de vuelta.")
SWING_PLAIN = ("{a} y {b} están uno frente al otro: dos necesidades tiran hacia lados distintos, y el equilibrio "
               "entre ellas rara vez es estable.")
SWING_SHORT = ("Así que la vida se siente como un balancín: cuando te entregas a {area_a}, algo te jala hacia "
               "{area_b}, y de vuelta.")
SWING_SHORT_PLAIN = "Dos necesidades tiran hacia lados distintos, y el equilibrio entre ellas rara vez es estable."

CROSS_TITLE = "Gran cruz: {names}"
CROSS_LEAD = ("Cuatro puntos de tu carta ({names}) forman una gran cruz: dos pares de necesidades que tiran hacia "
              "lados opuestos, como cuatro vientos de los cuatro puntos cardinales.")
CROSS_PAIR = "{nth} par: por un lado, la necesidad de {need_a}; por otro, la necesidad de {need_b}. {swing}"
CROSS_PAIR_NTH = ("El primer", "El segundo")
CROSS_STRESS = ("Bajo presión intentas sostenerlo todo a la vez, «apagas incendios» uno tras otro y te desgastas. "
                "Una cruz trabajada da un aguante poco común: puedes sostener varias áreas de la vida sin quebrarte.")
CROSS_STEP_LABEL = "Gran cruz"
CROSS_STEP = ("en cada período (un mes, una temporada), haz que un lado de la cruz sea el principal y deja los demás "
              "en «modo mantenimiento», en lugar de tirar de los cuatro a la vez.")

TRINE_TITLE = "Gran trígono: {names}"
TRINE_LEAD = ("Tres puntos de tu carta, {links}, están unidos por trígonos en un círculo cerrado, como tres ríos que "
              "desembocan uno en otro. Tu talento natural es {theme}: lo que a otros les cuesta mucho trabajo "
              "parece llegarte solo.")
TRINE_MIXED = "la capacidad de unir áreas distintas de la vida"
TRINE_AREAS = "Así que unes con facilidad áreas distintas de la vida: {areas}. "
TRINE_TRAP = ("La trampa de un gran trígono es la inercia: lo que sale fácil es fácil de subestimar, así que un "
              "talento puede quedarse años como «un rasgo agradable y nada más».")
TRINE_STEP_LABEL = "Gran trígono"
# «Tu talento natural es {ELEMENT_TRINE}»
ELEMENT_TRINE = {
    "вогонь": "la inspiración, la confianza en ti y el fuego creativo",
    "земля": "lo práctico, el dinero y el mundo material",
    "повітря": "el pensamiento, el aprendizaje y la comunicación",
    "вода": "los sentimientos, la intuición y la compasión",
}
TRINE_STEP = {
    "вогонь": "toma un proyecto donde tu entusiasmo tenga que dar un resultado en una fecha fija: una charla, un "
              "lanzamiento, una competencia",
    "земля": "convierte una habilidad en un producto o un servicio por el que la gente pague, y lleva un registro "
             "sencillo de los resultados",
    "повітря": "dale a tus ideas una forma terminada: un curso, un artículo, una charla o encuentros regulares",
    "вода": "dale a tu sensibilidad forma y límites: la creatividad, ayudar a la gente en horarios fijos y no a "
            "toda hora",
    "mixed": "elige un proyecto donde tus tres fortalezas trabajen juntas, y llévalo hasta un resultado visible",
}

KITE_TITLE = "Cometa: {names} y {tails}"
KITE_TITLE_MANY = "Cometa: {names}; los hilos son {tails}"
KITE_LEAD = ("El gran trígono de tu carta tiene además un hilo: un cuarto punto, {d}, está frente a uno de los "
             "vértices y en sextil con los otros dos. Esto le da dirección a la facilidad del trígono, como a una "
             "cometa sostenida por una mano.")
KITE_NEED = "Tus talentos se despliegan mejor a través de la necesidad de {need}."
KITE_LEAD_MANY = ("El gran trígono de tu carta tiene además {n} hilos: {ds}. Cada uno de estos puntos está frente a "
                  "uno de los vértices y en sextil con los otros dos. Esto le da dirección a la facilidad del "
                  "trígono, como a una cometa sostenida por varios hilos.")
KITE_NEED_MANY = "Tus talentos se despliegan mejor a través de varias necesidades: {needs}."
KITE_WHERE = " Funcionan mejor cuando se trata de {areas}."
KITE_STEP_LABEL = "Cometa"
KITE_STEP = ("elige una meta ligada a este punto, y da cada semana un paso hacia ella, apoyándote justamente en lo "
             "que te sale con facilidad.")
KITE_STEP_MANY = ("elige una meta ligada a estos puntos, y da cada semana un paso hacia ella, apoyándote justamente "
                  "en lo que te sale con facilidad.")

YOD_TITLE = "Yod («el Dedo de Dios»): {a}, {b} → {c}"
YOD_LEAD = ("Tu carta tiene una figura poco común, el yod o «Dedo de Dios»: dos puntos apuntan a un tercero, {c}, "
            "como la aguja de una brújula. Ahí vive tu tarea especial: la necesidad de {need}.")
YOD_INTRO = ("{a} y {b} están unidos por un sextil, y el tercer punto, {c}, forma un quincuncio (150°) con los dos. "
             "Un quincuncio une cosas que se entienden mal, así que aquí no hay ni facilidad ni conflicto abierto: "
             "solo la sensación de que siempre hay algo que ajustar.")
YOD_WHERE = " Lo sientes más a menudo cuando se trata de {area}."
YOD_STRESS = ("Bajo presión, se ve así: {stress}. Cuando aceptas esta incomodidad como tu camino, lo que surge es "
              "{mature}.")
STEP_YOD = "{c} en el vértice del yod"

PATTERN_IMAGE = {
    "tsquare": "Un arco tenso antes del disparo: una tensión que da fuerza para avanzar.",
    "gtrine": "Un círculo cerrado donde la energía fluye sin obstáculos.",
    "cross": "Cuatro vientos que enseñan a mantenerse en pie.",
    "tight": "Un diapasón que da el tono a toda la melodía.",
    "kite": "Una cometa: la ligereza recibe un hilo y una dirección.",
    "yod": "La aguja de una brújula: una señal callada pero insistente del rumbo.",
    "reception": "Dos anfitriones que son huéspedes el uno del otro.",
}

# --- recepción mutua ---------------------------------------------------------------------------------------------------
RECEPTION_TITLE = "Recepción mutua: {a} y {b}"
RECEPTION_LEAD = ("{a} y {b} en tu carta parecen haber intercambiado de hogar: {a} está de visita {la}, el signo que "
                  "rige {b}, y {b} está {lb}, el signo que rige {a}. En astrología esto se llama recepción mutua: "
                  "los planetas se ayudan con gusto, como buenos vecinos. Así que en tu vida los temas «{ta}» y "
                  "«{tb}» están entrelazados, y cuando uno se traba, el otro acude en su ayuda.")
RECEPTION_WHERE = ("{a} está en la casa {ha} ({ta}), y {b}, en la {hb} ({tb}). Así que cuando te atascas en una de "
                   "estas áreas, la salida suele llegar a través de la otra.")
RECEPTION_SAME = "Los dos planetas están en la casa {h} ({t}), así que en esta área tienes dos aliados a la vez."
STEP_RECEPTION = "Si te atascas en la casa {h}"
RECEPTION_STEP = "busca la salida a través de {area}."
STEP_RECEPTION_SAME = "Los dos en la casa {h}"
RECEPTION_SAME_STEP = ("cuando algo en esta área no sale, apóyate en el otro tema: donde falta «{ta}», ayuda «{tb}», "
                       "y al revés.")

# --- el aspecto más exacto ---------------------------------------------------------------------------------------------
TIGHT_TITLE = "El aspecto más exacto: {a} — {aspect} — {b} (orbe {orb}°)"
TIGHT_LEAD = ("Cuanto menor es el orbe, más nítido suena un aspecto: uno casi exacto, como un diapasón, da el tono a "
              "toda tu vida.")
# Hasta que exista la parte 6 («Los aspectos más exactos» en español) el texto de la pareja es el general, como el
# respaldo ucraniano de interpret.aspect_text: los dos temas + qué hace el aspecto.
TIGHT_PAIR = "Este aspecto une dos temas: «{ta}» y «{tb}». {general}"
ASPECTS_STEP = "Los aspectos más exactos"          # el título del paso (parte 6)
ASPECTS_QUOTED = f"«{ASPECTS_STEP}»"
TIGHT_MORE = f"Hay más sobre este aspecto en el paso {ASPECTS_QUOTED}."
ASPECT_NAME = {"conjunction": "conjunción", "sextile": "sextil", "square": "cuadratura", "trine": "trígono",
               "opposition": "oposición"}
ASPECT_GENERAL = {
    "conjunction": "Estos temas se funden en uno y se refuerzan entre sí.",
    "trine": "Estos temas se apoyan de forma natural: es un recurso en el que puedes apoyarte.",
    "sextile": "Estos temas funcionan bien juntos cuando los combinas a propósito.",
    "square": "Entre estos temas hay tensión, y con el tiempo esa misma tensión se vuelve una fuente de crecimiento.",
    "opposition": "Estos temas tiran hacia lados distintos; el equilibrio entre ellos a menudo se encuentra a través "
                  "de las relaciones con otras personas.",
}
ASPECT_THEMES = {"Sun": "voluntad y expresión propia", "Moon": "emociones y necesidades",
                 "Mercury": "pensamiento y palabra", "Venus": "amor y valores", "Mars": "acción y deseo",
                 "Jupiter": "crecimiento y fe", "Saturn": "deber y límites", "Uranus": "libertad y cambio",
                 "Neptune": "sueños e intuición", "Pluto": "transformación profunda",
                 "Ascendant": "tu manera de presentarte y la primera impresión",
                 "Medium_Coeli": "tu vocación y tu lugar en el mundo"}
# «Venus en Acuario {ACT} {SIGN_STYLE}»
ACT = {"Sun": "se expresa", "Moon": "siente", "Mercury": "piensa y habla", "Venus": "ama", "Mars": "actúa",
       "Jupiter": "busca sentido", "Saturn": "construye", "Ascendant": "sale al encuentro del mundo",
       "Medium_Coeli": "te lleva hacia tus metas", "Chiron": "sana heridas antiguas",
       "Mean_Lilith": "revela su fuerza oculta", "Mean_North_Lunar_Node": "te llama a crecer"}
SAME_SIGN = "Los dos puntos están {loc}, así que actúan {style}."

# --- elementos (un solo punto) -----------------------------------------------------------------------------------------
ELEMENTS_TITLE = "Elementos: {parts}"
ELEMENT_T_DOMINANT = "predominio de {e}"
ELEMENT_T_NONE = "sin {e}"
ELEMENT_T_ONE = "{e} solo a través de {planet}"
ELEMENT_T_SINGLES = "{es} con una sola voz cada uno"
ELEMENT_T_MODERATE = "{es} con moderación"
ELEMENT_LEAD = "{N} de tus diez planetas están en signos de {e} ({names}). {meaning}"
ELEMENT_SINGLE = ("{E} suena en tu carta con una sola voz, {planet} {loc}{house}: este único planeta lleva todas las "
                  "cualidades del elemento ({trine}), así que a través de él tocas con más facilidad lo que en tu "
                  "carta escasea.{scene}")
ELEMENT_SINGLE_HOUSE = ", en la casa {h}"
ELEMENT_SINGLE_SCENE = " Este elemento se enciende con más facilidad {scene}."
ELEMENT_NONE = ("{text} Lo que falta desde el nacimiento a menudo se vuelve lo que buscas y valoras a conciencia en "
                "las personas y en lo que haces.")
ELEMENT_MODERATE_LEAD = "{E} está presente con moderación en tu carta, con {n} planeta{s}: {names}."
ELEMENT_MODERATE = {
    "вогонь": "Hay suficiente fuego y confianza en ti para empezar cosas y sentir inspiración, sin demasiada prisa.",
    "земля": "Hay suficiente sentido práctico y apoyo en lo tangible para llevar las cosas hasta un resultado, sin "
             "caer en la rutina.",
    "повітря": "Hay suficiente curiosidad y soltura en la conversación para llegar a acuerdos y ver una situación "
               "desde afuera.",
    "вода": "Hay suficiente sentimiento y compasión para entender a la gente sin disolverte en sus estados de ánimo.",
}
ELEMENT_MODERATE_TAIL = ("Este elemento no necesita una atención especial: funciona de forma pareja, como un fondo "
                         "confiable para lo demás.")
ELEMENT_DOMINANT = {
    "вогонь": ("Vives de entusiasmo, acción y confianza en ti: te enciendes rápido, inspiras a otros y no le temes al "
               "riesgo. Ayuda notar cuándo vale la pena bajar el ritmo y escuchar los sentimientos, los tuyos y los "
               "ajenos.",
               "Una fogata que da calor y llama a actuar."),
    "земля": ("Miras las cosas con sensatez y confías en lo que se puede ver y tocar: valoras los resultados, la "
              "estabilidad y los pasos concretos. Ayuda dejar lugar también para la intuición y las sorpresas.",
              "Tierra fértil donde todo crece."),
    "повітря": ("Vives de pensamientos, ideas y conversaciones: ves con facilidad una situación desde afuera, "
                "explicas y llegas a acuerdos. Ayuda volver de vez en cuando de los pensamientos al cuerpo y a los "
                "sentimientos: ahí también hay mucha sabiduría.",
                "Un viento que esparce las semillas de las ideas."),
    "вода": ("Vives de sentimientos e intuición: percibes a la gente con finura, sientes con profundidad y empatizas "
             "con facilidad. Tu sensibilidad es un don que necesita límites y tiempo para recuperarte.",
             "Un río profundo con corrientes fuertes."),
}
ELEMENT_MISSING = {
    "вогонь": "No hay ni un solo planeta en signos de fuego. El entusiasmo y la confianza en ti pueden no encenderse "
              "solos, y eso no es un defecto, sino un rasgo: puedes avivarlos a propósito, con movimiento, "
              "creatividad y personas que te den ganas de actuar.",
    "земля": "No hay ni un solo planeta en signos de tierra. La rutina, el dinero y el cuidado del cuerpo pueden no "
             "salir en automático, así que los rituales diarios sencillos se vuelven un apoyo especialmente valioso "
             "para ti.",
    "повітря": "No hay ni un solo planeta en signos de aire. Tomar distancia para mirar una situación y hablarla "
               "puede costarte; una conversación con una amistad o escribir lo que piensas te ayuda a encontrar "
               "distancia y claridad.",
    "вода": "No hay ni un solo planeta en signos de agua. Los sentimientos no siempre son fáciles de reconocer y "
            "nombrar, aunque no por eso son menos reales; una pausa, la música o la atención al cuerpo te ayudan a "
            "escucharlos.",
}
ELEMENT_MISSING_IMAGE = {
    "вогонь": "Una fogata que enciendes con tus propias manos.",
    "земля": "Un barco que tiene que echar el ancla a propósito.",
    "повітря": "Una habitación cuyas ventanas abres a propósito.",
    "вода": "Un pozo al que hay que encontrarle el camino.",
}
SINGLETON_IMAGE = "Una sola voz en el coro, que se oye con especial claridad."
ELEMENT_FEED = {
    "вогонь": "el movimiento y el deporte, los desafíos nuevos, los proyectos que te encienden y las personas que te "
              "dan ganas de actuar",
    "земля": "una rutina regular, el trabajo con las manos, las caminatas en la naturaleza, un registro sencillo del "
             "dinero y las tareas",
    "повітря": "la conversación, los libros, escribir lo que piensas, aprender y mirar una situación desde afuera",
    "вода": "la música, el agua, la creatividad, el silencio y las personas con quienes puedes compartir lo que "
            "sientes",
}
ELEMENT_FEED_STEP = "alimenta este elemento: {feed}."
ELEMENT_DOM_STEP = {
    "вогонь": "deja cada día lugar para el silencio y los sentimientos, los tuyos y los ajenos, para que tu fuego no "
              "se consuma.",
    "земля": "permítete experimentos y alegrías no planeadas, para que el sentido práctico no se vuelva rutina.",
    "повітря": "cada día, vuelve de tus pensamientos al cuerpo: una caminata, el deporte, el trabajo con las manos.",
    "вода": "dale a tus sentimientos una forma (palabras, creatividad) y cuida tus límites para no disolverte en los "
            "ajenos.",
}
STEP_ELEMENT_DOM = "Predominio de {e}"
STEP_ELEMENT_ONE = "{E} a través de {planet}"
STEP_ELEMENT_NONE = "Sin {e}"

# --- modalidad, hemisferios, fase lunar, sin aspectos, retrógrados --------------------------------------------------
MODALITY_TITLE = "Mayoría de signos {adj}: {n} de 10 planetas"
MODALITY_LEAD = "{N} de tus diez planetas están en signos {adj} ({names}). {meaning}"
STEP_MODALITY = "Signos {adj}"
MODALITY_DEEP = {
    "кардинальний": ("Tienes el don de arrancar: empiezas con facilidad, tomas la iniciativa y guías a otros. Ayuda "
                     "notar qué te sostiene hasta el final cuando la novedad se acaba.",
                     "Un motor que arranca al primer toque."),
    "фіксований": ("Sabes sostener y profundizar: llevas las cosas hasta el final y mantienes la lealtad a lo que "
                   "elegiste. Ayuda revisar de vez en cuando si las viejas maneras todavía te sirven.",
                   "Un ancla que sostiene un barco en la tormenta."),
    "мутабельний": ("Tienes flexibilidad y te adaptas con facilidad, combinas cosas distintas y cambias rápido de "
                    "tarea. Ayuda tener unos pocos puntos de apoyo fijos, para que la flexibilidad no disperse tu "
                    "fuerza.",
                    "Agua que rodea las piedras y siempre encuentra un camino."),
}
MODALITY_PRACTICE = {
    "кардинальний": "lleva una lista de lo que empezaste, y no tomes nada nuevo hasta terminar, o cerrar a "
                    "conciencia, al menos un proyecto viejo.",
    "фіксований": "una vez por temporada, revisa tus hábitos, planes y compromisos, y pregúntate cuáles mantienes "
                  "solo por inercia.",
    "мутабельний": "elige dos o tres puntos de apoyo fijos (un ritual matutino, una meta principal, una persona en "
                   "quien confiar) y vuelve a ellos cuando todo a tu alrededor cambia.",
}

HEMISPHERE_TITLE = "{title}: {n} de 10"
HEMISPHERE_LEAD = "{N} de tus diez planetas están {where} ({names}). {text}"
HEMISPHERE_WHERE = {"below": "bajo el horizonte, en la mitad nocturna de la carta",
                    "above": "sobre el horizonte, en la mitad diurna de la carta",
                    "east": "en la mitad oriental de la carta, la de «por mi cuenta»,",
                    "west": "en la mitad occidental de la carta, la de «a través de otros»,"}
HEMISPHERE_TEXT = {
    "below": ("La mayoría de los planetas bajo el horizonte",
              "Tu fuerza madura por dentro: tu vida personal, tus seres cercanos y tu mundo interior importan más "
              "que el reconocimiento externo. Confía en este ritmo: lo que maduró por dentro, con el tiempo, también "
              "se ve por fuera."),
    "above": ("La mayoría de los planetas sobre el horizonte",
              "Tu energía se dirige hacia fuera: hacia la sociedad, el trabajo y la gente. Te importa ver que tus "
              "esfuerzos tienen eco en el mundo, y vale la pena guardar tiempo para ti fuera de tus roles."),
    "east": ("La mayoría de los planetas en la mitad oriental de la carta",
             "Creas mucho por iniciativa propia. Eso es una fuerza; solo ayuda notar cuándo puedes dejar que otros "
             "te echen una mano."),
    "west": ("La mayoría de los planetas en la mitad occidental de la carta",
             "Tu fuerza está en la cooperación y la sensibilidad hacia los demás; ayuda no olvidar también tus "
             "propios deseos."),
}
HEMISPHERE_IMAGE = {
    "below": "Raíces que crecen hacia abajo antes de que el árbol suba.",
    "above": "Un árbol de copa alta que se ve desde lejos.",
    "east": "Quien lleva el timón de su propio barco.",
    "west": "Un baile de a dos: el movimiento nace junto con la pareja.",
}
HEMISPHERE_PRACTICE = {
    "below": "no te midas por los éxitos públicos ajenos; tu avance a menudo es interior, así que anota qué cambió "
             "en cómo te entiendes y en tus relaciones con tus seres cercanos.",
    "above": "planea un tiempo en el que no le debas nada a nadie: sin roles, sin calificaciones y sin público.",
    "east": "cada semana, deja en manos de alguien una tarea que sueles cargar tú, y nota que nada se derrumba.",
    "west": "antes de aceptar el plan de otra persona, pregúntate qué quieres tú, y di tu respuesta en voz alta.",
}

PHASE_LEAD = ("Naciste cuando la Luna se había alejado {angle}° del Sol: es {phase}. Dane Rudhyar, que describió "
              "ocho tipos lunares de personalidad, veía la fase del nacimiento como una estación del ciclo lunar: "
              "tu ritmo natural. {text}")
PHASE_SAME_SIGN = ("Y como el Sol y la Luna están en el mismo signo ({loc}), tu voluntad y tus sentimientos actúan "
                   "como uno solo, y las cualidades de este signo son muy fuertes.")
PHASE_DATA = "El Sol está {sun}, y la Luna, {moon}."
STEP_PHASE = "Tu ritmo lunar"
PHASE_NAMES = ["la luna nueva, el comienzo del ciclo lunar", "una luna joven, una fina media luna creciente",
               "el cuarto creciente", "una luna gibosa, que crece hacia la luna llena", "la luna llena",
               "una luna recién pasada la llena, que empieza a menguar", "el cuarto menguante",
               "una luna balsámica, los últimos días del ciclo antes de la siguiente luna nueva"]
LUNAR_PHASES = [
    ("Naciste en luna nueva",
     "Te acercas a la vida de forma directa, como por primera vez: haces mucho por un impulso interior, antes de "
     "tener tiempo de explicarlo. Ayuda notar de vez en cuando cómo ven otros lo que haces: así tu impulso encuentra "
     "respuesta."),
    ("Naciste con una luna creciente",
     "Pareces abrirte paso a través de la tierra: tienes el impulso de liberarte del peso del pasado y afirmar lo "
     "tuyo. A veces lo viejo te jala hacia atrás, y superar esa resistencia es justamente lo que te da confianza."),
    ("Naciste en cuarto creciente",
     "Tienes la acción en el centro: te importa construir, decidir y superar obstáculos. Una crisis es una señal "
     "para actuar, y la fuerza llega con cada paso que das."),
    ("Naciste con una luna gibosa",
     "Quieres pulir, entender y hacer bien las cosas, y te importa que tus esfuerzos tengan sentido. Ayuda notar el "
     "momento en que ya está suficientemente bien, para dejar salir el trabajo al mundo."),
    ("Naciste en luna llena",
     "Tu vida se despliega a través de las relaciones y la conciencia: ves las cosas en sus opuestos y buscas un "
     "equilibrio entre tú y los demás. En el encuentro con otra persona a menudo te descubres."),
    ("Naciste después de la luna llena",
     "Te sale natural compartir lo que entendiste: enseñar, contar, transmitir experiencia. Tu fuerza está en "
     "llevar las ideas a la gente."),
    ("Naciste en cuarto menguante",
     "Cuestionas las creencias viejas y buscas otras nuevas. Los giros interiores pueden ser difíciles, aunque son "
     "justamente los que abren tu propia mirada, auténtica, sobre la vida."),
    ("Naciste con una luna balsámica",
     "Percibes con finura lo que se va y lo que apenas nace: los finales de ciclo y el presentimiento del futuro te "
     "salen naturales. El silencio, los balances y el tiempo a solas son el espacio donde algo nuevo madura en ti."),
]
LUNAR_IMAGES = [
    "Una semilla plantada en la tierra: toda su fuerza está todavía dentro, tendiendo hacia arriba.",
    "El primer brote que se abre paso a través de la tierra.",
    "Alguien que levanta muros contra el viento.",
    "Un escultor que pule la obra antes de mostrarla.",
    "Una luna llena sobre el agua: todo está iluminado, se ven las dos orillas.",
    "Un maestro que comparte la cosecha.",
    "Un jardín en otoño: tiempo de soltar lo viejo y guardar lo más importante.",
    "El silencio antes del amanecer.",
]
LUNAR_PRACTICE = [
    "empieza las cosas importantes en cuanto sientas el impulso, explica después, y pregunta a tus seres cercanos "
    "cómo se ven tus acciones desde afuera.",
    "cuando los viejos hábitos te jalen hacia atrás, da cada día un paso pequeño hacia adelante en lugar de esperar "
    "un gran salto.",
    "divide los grandes cambios en decisiones que puedas tomar hoy, y no postergues una conversación difícil.",
    "fija una fecha en la que el trabajo cuente como terminado, y muéstralo antes de que sea perfecto.",
    "en las relaciones, hablen de lo que ves tú y de lo que ve la otra persona, y busquen una solución que tenga en "
    "cuenta a ambas partes.",
    "comparte tu experiencia con regularidad (enseña, escribe, cuéntala): así entiendes mejor lo que viviste.",
    "una vez al año, revisa con honestidad tus creencias y compromisos, y suelta los que ya no son tuyos.",
    "planea tiempo para el silencio y para cerrar asuntos antes de cada etapa nueva, y anota tus presentimientos "
    "para comprobarlos después.",
]

UNASPECTED_TITLE = "Planeta sin aspectos: {name}"
UNASPECTED_LEAD = ("{name} ({core}) no forma ningún aspecto mayor con los demás planetas ni con los ángulos de tu "
                   "carta: es como una isla en medio del mar. Un planeta así funciona aparte: sus cualidades suenan "
                   "con brillo y nitidez, aunque mezclarlas con el resto de tu carácter puede costar. {text}")
UNASPECTED_WHERE = "Su lugar en la carta: {loc}{house}, así que esta separación se nota sobre todo {scene}."
UNASPECTED_IMAGE = "Una isla: separada del continente, pero autosuficiente."
STEP_UNASPECTED = "{name} como una isla"
UNASPECTED_TEXT = {
    "sun": "La voluntad y la expresión propia parecen vivir aparte del resto: puedes pasar mucho tiempo buscando "
           "quién eres, y cuando lo encuentras, brillas por tu cuenta.",
    "moon": "Tus sentimientos viven su propia vida: pueden costar de explicar, y tu mundo emocional es de verdad "
            "tuyo.",
    "mercury": "Tu mente trabaja por su cuenta: los pensamientos pueden ser inesperados e independientes de tu "
               "ánimo y tus deseos.",
    "venus": "El amor y el gusto viven aparte: amas a tu manera y no doblegas tus sentimientos a las circunstancias.",
    "mars": "Tu energía parece encenderse y apagarse sola: un arranque de acción, luego una pausa; ayuda notar qué "
            "la despierta.",
    "jupiter": "La fe y la suerte parecen llegar de la nada: tienes una filosofía propia, distinta a la de "
               "cualquiera.",
    "saturn": "La disciplina y el deber viven aparte: o te exiges muchísimo, o pareces libre de reglas, y el "
              "equilibrio entre ambas cosas es tu búsqueda.",
    "uranus": "Tu necesidad de libertad irrumpe de forma inesperada y no siempre está ligada al resto de tu vida.",
    "neptune": "Los sueños y la intuición viven en un mundo propio, al que vuelves para recuperarte.",
    "pluto": "Una fuerza profunda duerme y despierta en las crisis, como si fuera independiente de tu voluntad.",
}
UNASPECTED_PRACTICE = {
    "sun": "une a conciencia quién eres con lo que haces, y elige actividades en las que puedas ser tú.",
    "moon": "nombra tus sentimientos en voz alta o en papel, para que no vivan aparte de tus decisiones.",
    "mercury": "anota los pensamientos inesperados, y antes de decidir revisa si encajan con lo que quieres.",
    "venus": "pregúntate si tus relaciones y tus compras responden de verdad a tu gusto, y no a la costumbre o a las "
             "expectativas ajenas.",
    "mars": "nota qué enciende tu energía, y crea a conciencia esas condiciones cuando necesites actuar.",
    "jupiter": "pon en palabras tu filosofía de vida, y revisa si tus acciones diarias la sostienen.",
    "saturn": "ponte marcos externos (plazos, acuerdos), para que la disciplina llegue a tiempo y no a arranques.",
    "uranus": "planea cambios pequeños y regulares, para que la necesidad de libertad no estalle de golpe.",
    "neptune": "reserva un tiempo aparte para los sueños y la creatividad, para que te alimenten en lugar de "
               "alejarte de la realidad.",
    "pluto": "en una crisis, apóyate en personas y en profesionales, no solo en ti: así la fuerza profunda trabaja "
             "a tu favor.",
}

RETRO_TITLE = "Planetas personales retrógrados: {names}"
RETRO_LEAD = ("En tu carta, {names} {are} en movimiento retrógrado: desde la Tierra {they} retroceder por el cielo. "
              "Planetas así vuelven sus temas hacia dentro: piensas, sientes y revisas las cosas durante más tiempo "
              "antes de actuar. Este ritmo propio no es un retraso, sino profundidad, y las conclusiones a las que "
              "llegas son profundamente tuyas.")
RETRO_ARE = {False: "está", True: "están"}
RETRO_THEY = {False: "parece", True: "parecen"}
RETRO_IMAGE = "Un río que vuelve a su antiguo cauce para llenarlo de nuevo."
RETRO_PLANET = {
    "mercury": "Mercurio retrógrado: piensas a fondo y no en línea recta, vuelves a menudo a lo que ya se dijo, y "
               "tus mejores ideas llegan cuando relees y repiensas.",
    "venus": "Venus retrógrado: formas tus propios valores y tu gusto en lugar de seguir la moda, y en las "
             "relaciones necesitas tiempo para entender lo que de verdad sientes.",
    "mars": "Marte retrógrado: la energía primero se acumula por dentro, sopesas las cosas mucho tiempo antes de "
            "actuar, y luego actúas con una profunda convicción interior.",
}
STEP_RETRO = "Planetas retrógrados"
RETRO_PRACTICE = ("date tiempo para pensar antes de responder, y no compares tu ritmo con el de otros: es distinto, "
                  "no más lento.")

# --- reglas de «¿Por qué?» -------------------------------------------------------------------------------------------
RULE_STELLIUM = "un stellium son {n} o más de los 10 planetas en un mismo signo"
RULE_STELLIUM_SAME_HOUSE = " (aquí además están en una misma casa)"
RULE_STELLIUM_HOUSE = "un stellium son {n} o más de los 10 planetas en una misma casa"
RULE_ANGLE = "un planeta a menos de {orb}° de un ángulo es angular; a menos de 3° tiene su máxima fuerza"
RULE_RULER = "el regente de la carta es el planeta que rige el signo del Ascendente"
RULE_DOMINANT = ("el planeta dominante es el que suma más de estas señales: regente de la carta, un ángulo (hasta "
                 "8°), su propio signo o exaltación, regir el signo del Sol o de la Luna, aspectos cercanos (hasta "
                 "6°); el Sol y la Luna tienen un peso extra")
RULE_SHAPE = {
    "bundle": "Haz: los 10 planetas dentro de 120°",
    "bowl": "Cuenco: los 10 planetas dentro de 180°",
    "bucket": "Cubo: 9 planetas dentro de 180°, y uno aparte, a 30° o más de los demás",
    "seesaw": "Balancín: dos grupos de 3 o más planetas con dos huecos de 60° o más entre ellos",
    "locomotive": "Locomotora: un hueco de 120° o más, y el resto del círculo ocupado",
    "splash": "Salpicadura: ningún hueco mayor de 60°, y planetas en al menos 7 signos",
}
RULE_CROSS = ("una gran cruz son dos oposiciones, y cada punto forma una cuadratura con los dos puntos de la otra "
              "oposición")
RULE_TSQUARE = "una cuadratura en T es una oposición cuyos dos puntos forman una cuadratura con un tercero (el vértice)"
RULE_TRINE = "un gran trígono son tres puntos, cada uno en trígono con los otros dos"
RULE_KITE = ("una cometa es un gran trígono más un punto en oposición a uno de sus vértices y en sextil con los otros "
             "dos")
RULE_FIGURE_TAIL = "; los aspectos y los orbes salen de la biblioteca de cálculo"
RULE_YOD = ("un yod son dos planetas en sextil, ambos en quincuncio (150° ± {orb}°) con un tercero; el quincuncio se "
            "mide con las longitudes calculadas")
RULE_RECEPTION = "recepción mutua: cada uno de los dos planetas está en el signo que rige el otro"
RULE_TIGHT = ("el más exacto de los aspectos mayores, si el orbe es de hasta {orb}°; no se cuentan los aspectos entre "
              "Urano, Neptuno y Plutón (pertenecen a toda una generación)")
RULE_ELEMENTS = ("un elemento predomina con 5 o más de los 10 planetas, falta si no tiene ninguno, tiene «una sola "
                 "voz» con un planeta y es moderado con 2 a 4")
RULE_MODALITY = "una modalidad predomina si reúne 5 o más de los 10 planetas"
RULE_HEMISPHERE = "un acento son {n} o más de los 10 planetas en una mitad de la carta; {where}"
HEMISPHERE_RULE = {"below": "bajo el horizonte son las casas 1 a 6", "above": "sobre el horizonte son las casas 7 a 12",
                   "east": "el oriente son las casas 10 a 3", "west": "el occidente son las casas 4 a 9"}
RULE_PHASE = "ocho fases de 45° cada una (según Dane Rudhyar); esta va de {a}° a {b}°"
RULE_UNASPECTED = ("ninguno de los cinco aspectos mayores (con los orbes de la biblioteca) con los demás planetas, el "
                   "Ascendente o el MC")
RULE_RETRO = "el movimiento retrógrado sale de la biblioteca de cálculo; se cuentan Mercurio, Venus y Marte"
WHY_ANGLE_DIST = "Distancia entre {a} y {b}: {deg}"
WHY_SIGN_RULER = "Regente de {sign}: {planet}"
WHY_SIGN_RULER_TRAD = "Regente tradicional de {sign}: {planet}"
WHY_FEATURE = "Señal: {text}"
WHY_SPAN = "Los 10 planetas ocupan {deg} del círculo; el primero es {a}, el último, {b}"
WHY_GAP = "El tramo vacío más grande: {deg}"
WHY_HANDLE = "{a}: {deg} hasta el planeta más cercano"
WHY_LEADING = "El primer planeta después del hueco (el que lidera): {a}"
WHY_QUINCUNX = "{a} — quincuncio — {b}: {deg} entre sus longitudes"
WHY_COUNT = "{label}: {n} — {names}"
WHY_PHASE = "La Luna respecto al Sol, en el orden de los signos: {deg}"
