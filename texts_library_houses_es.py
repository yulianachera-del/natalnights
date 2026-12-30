"""Páginas «Planeta en una casa» en español (seo_library; українською — texts_library_houses.py). 26.12.2026.

PH[planeta][casa] = (esencia, [vida], madurez, [ayuda]) — la misma forma que en texts_library_houses.
Сторінка будується лише для того, що тут написано (як в англійській версії). Статті — частина 2 етапу 2 (26.12.2026).
"""

FRAGMENT_TABLES = []


def prep(planet_name, n):
    return "en la"


PH_TITLE = "{planet} en la casa {nth}: significado en la carta natal"
PH_H1 = "{planet} en la casa {nth}"
PH_DESC = ("{planet} en la casa {nth} de la carta natal: {essence_short} Cómo se manifiesta en la vida, en su mejor "
           "versión y qué ayuda.")
PH_LIFE = "Cómo se manifiesta en la vida"
PH_MATURE = "En su mejor versión, y la trampa"
PH_HELP = "Qué ayuda"
PH_ABOUT_PLANET = "Sobre el planeta"
PH_ABOUT_HOUSE = "Sobre la casa"
PH_OTHER_HOUSES = "{planet} en las demás casas"
PH_OTHER_PLANETS = "Otros planetas en la casa {nth}"
PH_MORE = "Leer más: {planet} en la casa {nth}"
PH_PAGER = "{planet} en las casas"
SLOW_NOTE = ("{planet} pasa años en un mismo signo, así que lo que hace personal esta posición es la casa, más que "
             "el signo.")


def _ph(rows):
    """12 tuplas (esencia, [vida], madurez, [ayuda]) para las casas 1..12 → {1: (...), …}"""
    assert len(rows) == 12
    return dict(enumerate(rows, start=1))


PH = {}

PH["Sun"] = _ph([
    ("El Sol en la casa 1 pone la personalidad en primer plano. La persona destaca desde el primer encuentro, y su "
     "voluntad se ve de forma directa: en sus gestos, su voz y su cuerpo.",
     ["Toma la iniciativa con facilidad y no espera a que otro empiece.",
      "Los demás recuerdan pronto su cara, su voz o su manera de moverse.",
      "Su energía física depende directamente de si vive según sus propias decisiones."],
     "En su mejor versión, es un liderazgo natural que anima a otros a actuar. La trampa es ver el mundo solo a "
     "través de sí y ofenderse cuando la atención pasa a otra persona.",
     ["Dejar espacio a la iniciativa de los demás.",
      "Cuidar el cuerpo como la principal fuente de fuerza.",
      "Antes de empezar algo nuevo, preguntarse qué se quiere de verdad."]),
    ("El Sol en la casa 2 liga la valía personal a lo que la persona tiene y sabe hacer. Sus propios recursos son "
     "la manera en que se siente a sí misma.",
     ["Se enorgullece de lo que ha ganado y hecho con sus propias manos.",
      "Para esta persona el dinero no es solo dinero, sino la prueba de lo que es capaz.",
      "Construye lo suyo despacio pero con firmeza: habilidades, cosas, ahorros."],
     "En su mejor versión, la persona sabe lo que puede hacer y se apoya en ello con calma. La trampa es medir su "
     "propio valor por el saldo de la cuenta y por lo que posee.",
     ["Anotar las habilidades que traen ingresos o alegría.",
      "Separar la valía personal de las ganancias y pérdidas económicas.",
      "Invertir en lo que de verdad importa y no en el estatus."]),
    ("El Sol en la casa 3 hace del pensamiento, la palabra y el estudio el escenario principal. La persona se "
     "encuentra a sí misma cuando explica, escribe e intercambia ideas.",
     ["Habla y lee mucho, y comparte con gusto lo que aprende.",
      "Los hermanos, los vecinos o los viejos conocidos influyen notablemente en su camino.",
      "Los viajes cortos y las rutas nuevas le dan energía."],
     "En su mejor versión, es un pensamiento claro y la capacidad de transmitirlo. La trampa es repartirse entre "
     "decenas de temas sin profundizar en ninguno.",
     ["Elegir un tema y estudiarlo más tiempo del que resulta cómodo.",
      "Escribir las ideas para ver cómo se desarrollan.",
      "Escuchar al otro con la misma atención con la que se habla."]),
    ("El Sol en la casa 4 dirige su luz hacia dentro: al hogar, la familia y las raíces. La fuerza de la persona "
     "crece con la sensación de tener un refugio propio.",
     ["Pone mucha energía en la casa y en las relaciones familiares.",
      "La historia familiar y los adultos importantes de la infancia marcan mucho su carácter.",
      "Se abre por completo entre los suyos y puede mostrar reserva en público."],
     "En su mejor versión, es una base interior firme que la persona construye por sí misma. La trampa es vivir "
     "según lo que la familia espera y temer salir de lo conocido.",
     ["Crear en casa un rincón que sea solo suyo.",
      "Separar las metas propias de los patrones familiares.",
      "Salir al mundo, aunque en casa se esté más a gusto."]),
    ("El Sol en la casa 5 es la alegría de crear y de ser visto. La persona brilla cuando juega, crea y se "
     "enamora.",
     ["Los pasatiempos, el trabajo creativo o el escenario le dan más energía que las obligaciones.",
      "En el amor actúa con generosidad e intensidad, y le encantan los grandes gestos.",
      "Con niños o gente joven siente vida y ligereza."],
     "En su mejor versión, la persona crea desde la alegría y la comparte. La trampa es depender de los aplausos "
     "y aburrirse donde no hay atención.",
     ["Tener algo solo para el alma, sin que nadie lo juzgue.",
      "Notar la alegría en los días comunes, no solo en los festivos.",
      "Dar atención a los demás con la misma generosidad con la que se desea recibirla."]),
    ("El Sol en la casa 6 se despliega en el trabajo diario y en ser útil. La persona se siente ella misma cuando "
     "hace bien su trabajo.",
     ["Disfruta del orden, las tareas claras y los resultados visibles.",
      "Los compañeros a menudo confían en su capacidad de llevar las cosas hasta el final.",
      "Cómo se siente depende mucho del sueño, la comida y el ejercicio."],
     "En su mejor versión, es dignidad en el trabajo cotidiano, incluso en el que no se ve. La trampa es el "
     "perfeccionismo y trabajar sin descanso.",
     ["Planificar el descanso con el mismo cuidado que el trabajo.",
      "Notar los propios logros, no solo los fallos.",
      "Elegir un trabajo donde la aportación se vea y se valore."]),
    ("El Sol en la casa 7 se descubre a sí mismo a través de la pareja y las alianzas. La persona entiende mejor "
     "quién es en el espejo de otra persona.",
     ["Actuar en pareja le sale de forma natural: en una relación, en un proyecto conjunto, en un contrato.",
      "A menudo elige parejas o socios brillantes y fuertes.",
      "La soledad le cuesta más que los compromisos."],
     "En su mejor versión, es una alianza entre iguales donde brillan ambos. La trampa es entregar la propia "
     "voluntad a la pareja y esperar que el otro decida el camino.",
     ["Tener metas propias que no dependan de la pareja.",
      "Hablar las decisiones en vez de dejarlas en manos del otro.",
      "Notar qué rasgos de la pareja todavía no se han reconocido en uno mismo."]),
    ("El Sol en la casa 8 lleva a lo profundo: los recursos compartidos, la confianza y los motivos ocultos. La "
     "persona crece a través de las crisis y la recuperación.",
     ["Siente atracción por lo que hay bajo la superficie: la psicología, los secretos, por qué la gente hace lo que hace.",
      "El dinero compartido, los préstamos o una herencia pueden tener un papel notable en su vida.",
      "Después de los tiempos difíciles vuelve cada vez con más fuerza."],
     "En su mejor versión, es el valor de mirar a lo profundo y de ayudar a otros a atravesar los cambios. La "
     "trampa es querer controlarlo todo y no confiar en nadie.",
     ["Tener a alguien con quien hablar con sinceridad de lo más difícil.",
      "Hacer acuerdos claros sobre el dinero y las obligaciones compartidas.",
      "Soltar lo que ya cumplió su ciclo, sin alargarlo."]),
    ("El Sol en la casa 9 busca sentido y un horizonte amplio. La persona se encuentra a sí misma a través de los "
     "viajes, el estudio y una visión propia del mundo.",
     ["Siente atracción por los países lejanos, los idiomas y las culturas.",
      "Aprende y enseña con gusto, sobre todo filosofía, derecho o historia.",
      "Busca convicciones que expliquen para qué es todo."],
     "En su mejor versión, es una sabiduría probada por la propia experiencia. La trampa es sermonear a los demás "
     "y tomar su visión por la única correcta.",
     ["Seguir descubriendo algo nuevo: un libro, una ciudad, un curso.",
      "Contrastar las convicciones con la práctica.",
      "Escuchar a quien piensa distinto sin intentar convencerlo."]),
    ("El Sol en la casa 10 busca reconocimiento y un lugar visible en el mundo. La vocación y la carrera se "
     "vuelven el escenario principal de la vida.",
     ["Se pone metas ambiciosas y tiene paciencia para trabajar mucho tiempo por ellas.",
      "La gente a menudo ve en esta persona un liderazgo o un ejemplo.",
      "La reputación le importa tanto como la vida privada."],
     "En su mejor versión, es un trabajo del que sentir orgullo y la disposición a responder por él. La trampa es "
     "confundirse con el cargo y vivir solo para el estatus.",
     ["Ponerse metas acordes con los propios valores y no con lo que esperan los demás.",
      "Celebrar las etapas alcanzadas, no solo la próxima cumbre.",
      "Tener una vida fuera del trabajo que también llene."]),
    ("El Sol en la casa 11 brilla entre la gente, en los equipos y las comunidades. La persona se siente más ella "
     "misma cuando trabaja por un sueño compartido.",
     ["Reúne con facilidad a personas afines a su alrededor.",
      "Los amigos y conocidos a menudo le abren oportunidades nuevas.",
      "Siente atracción por los proyectos que miran al futuro."],
     "En su mejor versión, es liderazgo en un equipo de iguales. La trampa es disolverse en el grupo y olvidar "
     "los propios deseos.",
     ["Mantener metas personales junto a las compartidas.",
      "Cuidar unas pocas amistades cercanas, no solo un círculo amplio.",
      "Escribir los sueños y comprobar cuáles son de verdad propios."]),
    ("El Sol en la casa 12 brilla en silencio, como desde detrás del telón. La fuerza de la persona está en su "
     "mundo interior, su imaginación y su compasión.",
     ["Necesita tiempo a solas para recuperarse.",
      "A menudo ayuda a otros sin que se note, sin necesidad de reconocimiento.",
      "La intuición le dice más que los argumentos lógicos."],
     "En su mejor versión, es una ayuda silenciosa, profundidad y una creatividad que cambian a otros. La trampa "
     "es esconderse del mundo y subestimarse.",
     ["Tener cada día un rato de silencio, sin el teléfono.",
      "Permitirse mostrar los resultados del propio trabajo.",
      "Expresar lo vivido en un trabajo creativo o por escrito."]),
])

PH["Moon"] = _ph([
    ("La Luna en la casa 1 saca los sentimientos a la superficie. Las emociones de la persona se ven enseguida: en "
     "su cara, su voz y sus reacciones.",
     ["Su humor cambia rápido y se nota en cómo actúa.",
      "Reacciona con sensibilidad al ambiente de un lugar nuevo.",
      "La gente a menudo le tiene confianza desde el primer encuentro."],
     "En su mejor versión, es sinceridad y calidez que acercan a la persona a los demás. La trampa es actuar "
     "bajo el dominio del humor del momento.",
     ["Hacer una pausa antes de reaccionar.",
      "Notar cómo responde el cuerpo a las emociones.",
      "Mantener rituales conocidos que traen calma."]),
    ("La Luna en la casa 2 busca seguridad en lo material. La persona se siente más tranquila con dinero guardado "
     "y con cosas conocidas cerca.",
     ["Los ingresos y los gastos pueden subir y bajar según su humor.",
      "Se apega a las cosas que guardan recuerdos.",
      "La sensación de estabilidad le importa más que el lujo."],
     "En su mejor versión, es un don para crear comodidad y un colchón fiable. La trampa es calmar la ansiedad "
     "con compras o con comida.",
     ["Tener una pequeña reserva para gastos imprevistos.",
      "Notar cuándo una compra es solo una manera de calmarse.",
      "Valorar las habilidades y la calidez que el dinero no puede comprar."]),
    ("La Luna en la casa 3 piensa con el corazón. La persona habla de sus sentimientos, y las conversaciones de "
     "cada día le dan equilibrio.",
     ["Habla mucho con familiares, vecinos y viejos conocidos.",
      "Su humor influye notablemente en cómo estudia y escribe.",
      "Un lugar nuevo o un viaje corto cambian pronto cómo se siente."],
     "En su mejor versión, es la capacidad de hablar de los sentimientos con sencillez y calidez. La trampa es "
     "darle vueltas ansiosas a las ideas y saltar de un tema a otro.",
     ["Escribir los pensamientos cuando son demasiados.",
      "Tener a alguien cercano para las conversaciones de cada día.",
      "Dar un paseo corto para ordenar el ánimo."]),
    ("La Luna en la casa 4 se inclina hacia el hogar, la familia y las raíces. Ahí es donde la persona se siente "
     "más protegida.",
     ["Pone mucho en el ambiente acogedor y en las tradiciones familiares.",
      "El lazo con su madre u otra persona cercana de la infancia sigue siendo fuerte.",
      "Después de un día difícil, la casa es el lugar donde mejor se recupera."],
     "En su mejor versión, es un hogar donde todos los que viven ahí se sienten bien. La trampa es encerrarse en "
     "el pasado y temer los cambios.",
     ["Mantener los rituales familiares que de verdad traen alegría.",
      "Renovar de vez en cuando el espacio de la casa.",
      "Crear tradiciones propias, no solo repetir las viejas."]),
    ("La Luna en la casa 5 busca alegría, juego y creatividad. Los sentimientos de la persona se abren en el amor, "
     "los pasatiempos y el tiempo con niños.",
     ["Se enamora con sinceridad y con emoción.",
      "El trabajo creativo es su manera de vivir un estado de ánimo.",
      "Con los niños encuentra fácilmente la calidez y el juego."],
     "En su mejor versión, es un corazón generoso y la capacidad de disfrutar de lo sencillo. La trampa es "
     "necesitar emoción constante para sentir que se vive.",
     ["Tener un pasatiempo que permita expresar los sentimientos.",
      "Planificar pequeños placeres cada semana.",
      "Notar cuándo el deseo de atención estorba a la cercanía."]),
    ("La Luna en la casa 6 liga el ánimo a las tareas diarias y al cuerpo. La persona se siente bien cuando la "
     "vida tiene ritmo.",
     ["Cuida de los demás con ayuda práctica.",
      "El orden y la rutina la calman más que las palabras.",
      "La preocupación a menudo se nota en el cuerpo: en el sueño o el apetito."],
     "En su mejor versión, es un cuidado que facilita la vida de otros. La trampa es controlar con ansiedad cada "
     "detalle y olvidarse de sí.",
     ["Mantener un horario estable de sueño y comidas.",
      "Repartir las obligaciones en vez de cargar con todo.",
      "Notar cómo reacciona el cuerpo al estrés."]),
    ("La Luna en la casa 7 busca apoyo emocional en la pareja. A la persona le importa sentir que alguien a su "
     "lado la necesita.",
     ["Capta con mucha sensibilidad el humor de su pareja.",
      "Siente la soledad con más intensidad que la mayoría.",
      "A menudo la atraen parejas que cuidan, o personas a las que quiere cuidar."],
     "En su mejor versión, son relaciones cálidas y atentas. La trampa es depender del humor de la pareja y "
     "perder el propio.",
     ["Hablar de las propias necesidades directamente.",
      "Tener apoyo fuera de la pareja: amigos, trabajo, pasatiempos.",
      "Notar dónde terminan los sentimientos propios y empiezan los ajenos."]),
    ("La Luna en la casa 8 lo siente todo a fondo. La persona busca una confianza completa y percibe con agudeza "
     "lo oculto.",
     ["Muestra sus sentimientos a pocas personas, pero a ellas se entrega por completo.",
      "El dinero compartido o depender de alguien pueden causarle ansiedad.",
      "Intuye lo que sienten los demás."],
     "En su mejor versión, es valentía emocional y la capacidad de recuperarse después de una pérdida. La trampa "
     "son los celos y el deseo de controlar.",
     ["Compartir los sentimientos con unas pocas personas de confianza.",
      "Tener acuerdos claros sobre los bienes compartidos.",
      "Buscar apoyo profesional cuando las cosas se ponen difíciles."]),
    ("La Luna en la casa 9 busca un sentido emocional. La persona siente paz cuando entiende para qué vive.",
     ["Los viajes y las culturas nuevas le dan calma e inspiración.",
      "Se apega emocionalmente a sus convicciones.",
      "El estudio o la fe se vuelven un segundo hogar."],
     "En su mejor versión, es una visión del mundo cálida y abierta. La trampa es huir de los sentimientos de "
     "cada día hacia sueños lejanos.",
     ["Ir a lugares nuevos, aunque sea de vez en cuando.",
      "Hablar de las convicciones con personas de confianza.",
      "Equilibrar las grandes ideas con tareas sencillas del día."]),
    ("La Luna en la casa 10 liga los sentimientos a la vocación y a la reputación. A la persona le importa que el "
     "trabajo tenga un sentido emocional, no solo estatus.",
     ["Siente atracción por los trabajos que implican cuidar de otros: enseñar, acompañar, dirigir un equipo.",
      "Su humor depende notablemente de los éxitos y los tropiezos en el trabajo.",
      "A veces se refugia en el trabajo para no tocar los sentimientos personales."],
     "En su mejor versión, es un liderazgo que cuida: la persona percibe el ánimo de un grupo y sabe sostenerlo. "
     "La trampa es fundirse con el papel y dejar de descansar, porque el propio valor parece depender del "
     "reconocimiento.",
     ["Tener una vida personal que no dependa de la carrera: amigos, pasatiempos, paseos tranquilos.",
      "Preguntarse de vez en cuando de quién es este éxito: propio o el que esperaban los padres.",
      "No dejar los propios sentimientos para el final de la jornada."]),
    ("La Luna en la casa 11 busca a los suyos entre amigos y comunidades. A la persona le importa pertenecer a un "
     "círculo de personas afines.",
     ["Los amigos son casi su familia.",
      "Percibe el ánimo de un grupo y a menudo ayuda a sostenerlo.",
      "Sus sueños sobre el futuro cambian junto con su humor."],
     "En su mejor versión, es el cuidado de la comunidad y un don para unir a la gente. La trampa es amoldarse al "
     "grupo para no quedar fuera.",
     ["Mantener unas pocas amistades profundas.",
      "Comprobar si las metas compartidas coinciden con las propias.",
      "Participar en causas que de verdad importen."]),
    ("La Luna en la casa 12 esconde los sentimientos muy adentro. La persona siente más de lo que muestra.",
     ["Necesita soledad para entender su propio ánimo.",
      "Absorbe con facilidad las emociones ajenas.",
      "Los sueños a menudo le dicen la verdad sobre sus sentimientos."],
     "En su mejor versión, es una percepción fina del dolor ajeno que se vuelve creatividad o ayuda. La trampa es "
     "reprimir los sentimientos y dejar que el cansancio se acumule.",
     ["Tener cada día un rato de silencio a solas.",
      "Llevar un diario de sueños y estados de ánimo.",
      "Hablar de los sentimientos con alguien de confianza o con un terapeuta."]),
])

PH["Mercury"] = _ph([
    ("Mercurio en la casa 1 hace de la mente un rasgo visible. La persona habla rápido, piensa en voz alta y siente "
     "curiosidad por todo lo que la rodea.",
     ["Su habla y sus gestos vivos se reconocen fácilmente.",
      "Hace muchas preguntas y llega rápido a conclusiones.",
      "La primera impresión es de rapidez y movimiento."],
     "En su mejor versión, es un pensamiento claro y la capacidad de explicar lo complejo. La trampa es hablar "
     "antes de pensar.",
     ["Hacer una pausa antes de una respuesta importante.",
      "Aprender a escuchar hasta el final.",
      "Tener una actividad donde la mente trabaje a fondo, no solo rápido."]),
    ("Mercurio en la casa 2 une la mente con el dinero. La persona gana a través de la palabra, el conocimiento o "
     "el comercio.",
     ["Hace las cuentas con cuidado y compara precios.",
      "A menudo convierte las ideas en maneras de ganar dinero.",
      "Valora el conocimiento práctico que se puede aplicar."],
     "En su mejor versión, es un trato sensato con los recursos y buena cabeza para los negocios. La trampa es "
     "pensar en el dinero todo el tiempo y preocuparse por él.",
     ["Llevar un registro sencillo de ingresos y gastos.",
      "Invertir en un estudio que aumente el propio valor en el mercado laboral.",
      "Separar los pensamientos sobre el dinero de los pensamientos sobre uno mismo."]),
    ("Mercurio en la casa 3 está como en casa. La persona aprende rápido, habla mucho y ama las palabras.",
     ["Capta con facilidad idiomas, datos y noticias.",
      "Los mensajes, las conversaciones y los traslados llenan buena parte de su día.",
      "Los hermanos o los vecinos a menudo se vuelven sus interlocutores."],
     "En su mejor versión, es la capacidad de explicar y de unir distintos conocimientos. La trampa es agarrar "
     "todo a la vez y agotarse con el ruido de la información.",
     ["Limitar el flujo de noticias.",
      "Escribir o enseñar para ordenar lo que se sabe.",
      "De vez en cuando sumergirse en un solo tema durante varias semanas."]),
    ("Mercurio en la casa 4 dirige los pensamientos al hogar y al pasado. La persona reflexiona mucho sobre la "
     "familia y sus raíces.",
     ["A menudo trabaja, lee o estudia en casa.",
      "Las conversaciones y las historias familiares marcaron mucho su manera de pensar.",
      "Recuerda pequeños detalles de la infancia."],
     "En su mejor versión, es una comprensión profunda de la familia y de sí. La trampa es volver una y otra vez, "
     "con la mente, a viejas discusiones familiares.",
     ["Preparar en casa un rincón tranquilo para pensar.",
      "Escribir las historias de la familia.",
      "Hablar abiertamente con los familiares, no solo en la propia cabeza."]),
    ("Mercurio en la casa 5 convierte el pensamiento en juego y creatividad. A la persona le encantan las "
     "palabras, las bromas y las ideas interesantes.",
     ["Escribe, inventa y cuenta historias.",
      "En el amor la atraen la inteligencia y el ingenio.",
      "Los juegos, los acertijos y las actividades con niños son muy de su gusto."],
     "En su mejor versión, es un pensamiento creativo que inspira a otros. La trampa es jugar con las ideas sin "
     "convertirlas nunca en nada.",
     ["Tener un proyecto creativo con palabras o ideas.",
      "Terminar lo que se empieza, aunque sea en pasos pequeños.",
      "Compartir lo que se sabe con gente más joven."]),
    ("Mercurio en la casa 6 dirige la mente al trabajo práctico. La persona piensa en cómo hacer las cosas mejor y "
     "con más precisión.",
     ["Presta atención a los detalles, las listas y los procedimientos.",
      "Se desenvuelve bien en el análisis, la edición o la planificación.",
      "La preocupación puede agotarla a través del cansancio mental."],
     "En su mejor versión, es precisión y utilidad. La trampa es la crítica excesiva y preocuparse por "
     "nimiedades.",
     ["Planificar el día con tiempo de sobra.",
      "Reconocer lo que ya está hecho, no solo corregir lo que falla.",
      "Hacer pausas para que la mente descanse."]),
    ("Mercurio en la casa 7 piensa en diálogo. La persona pone mejor sus ideas en palabras cuando las conversa con "
     "alguien.",
     ["Busca tener mucho de qué hablar con su pareja.",
      "Sabe negociar y cerrar acuerdos.",
      "La opinión de otra persona a menudo le ayuda a decidir."],
     "En su mejor versión, es habilidad para negociar y escuchar a la otra parte. La trampa es no poder decidir "
     "a solas.",
     ["Hablar los planes, pero quedarse con la última palabra.",
      "Poner los acuerdos por escrito.",
      "Buscar compañía con la que sea interesante pensar."]),
    ("Mercurio en la casa 8 busca las causas ocultas. La persona piensa a fondo y le encantan los misterios.",
     ["Siente atracción por la psicología, la investigación y las pesquisas.",
      "Sabe guardar los secretos ajenos.",
      "Tiene buena mano con las finanzas, los préstamos o los impuestos."],
     "En su mejor versión, es una mente que ve el fondo de las cosas y no teme los temas difíciles. La trampa es "
     "ver un motivo oculto donde no lo hay.",
     ["Contrastar las sospechas con los hechos.",
      "Hablar de los temas difíciles con personas de confianza.",
      "Poner a trabajar el don para el análisis."]),
    ("Mercurio en la casa 9 siente atracción por las grandes ideas. La persona aprende toda la vida y le encanta "
     "pensar en el sentido.",
     ["Siente atracción por la filosofía, los idiomas, el derecho o los viajes.",
      "Enseña o escribe con gusto.",
      "Las personas de otras culturas son su compañía más interesante."],
     "En su mejor versión, es una visión amplia y la capacidad de explicar lo complejo. La trampa es jugar con "
     "las teorías y descuidar la práctica.",
     ["Combinar el estudio con el trabajo práctico.",
      "Escribir sobre los propios descubrimientos.",
      "Probar las grandes ideas con ejemplos concretos."]),
    ("Mercurio en la casa 10 hace de la mente parte de la carrera. A la persona se la conoce por su palabra, su "
     "conocimiento o su habilidad para negociar.",
     ["Su profesión a menudo está ligada a escribir, enseñar o negociar.",
      "Planifica con cuidado sus pasos profesionales.",
      "Los superiores y los compañeros valoran su opinión."],
     "En su mejor versión, es competencia y autoridad en su campo. La trampa es pensar en el trabajo todo el "
     "tiempo y no desconectar nunca.",
     ["Mantener las noches libres de mensajes de trabajo.",
      "Desarrollar la habilidad de hablar en público.",
      "Compartir lo que se sabe con colegas de la profesión."]),
    ("Mercurio en la casa 11 piensa junto con personas afines. La persona vive de ideas, redes y conversaciones en "
     "grupo.",
     ["Escribe muchos mensajes y tiene un círculo amplio de conocidos.",
      "Sigue con interés la tecnología nueva y el futuro.",
      "Los amigos a menudo le traen ideas nuevas."],
     "En su mejor versión, es un don para unir a la gente en torno a ideas. La trampa es repartirse entre decenas "
     "de chats y de conocidos.",
     ["Elegir unas pocas comunidades que de verdad interesen.",
      "Llevar a la práctica al menos una de las ideas del grupo.",
      "Reservar tiempo para conversaciones profundas a solas con alguien."]),
    ("Mercurio en la casa 12 piensa en silencio y en imágenes. La persona le da muchas vueltas a las cosas a solas "
     "y no dice todo en voz alta.",
     ["Las ideas a menudo le llegan en el silencio, antes de dormir o en un paseo.",
      "Escribir le resulta más fácil que hablar.",
      "Percibe lo que queda sin decir en una conversación."],
     "En su mejor versión, es un pensamiento que se nutre de sentimientos e imágenes. La trampa es cargar las "
     "preocupaciones por dentro sin contárselas a nadie.",
     ["Tener una libreta para los pensamientos que llegan en la calma.",
      "Compartir las ideas aunque parezcan imperfectas.",
      "Dejar cada día un tiempo para reflexionar sin prisa."]),
])

PH["Venus"] = _ph([
    ("Venus en la casa 1 hace visible el encanto. La persona atrae a los demás con sus maneras, su gusto y su "
     "amabilidad.",
     ["Cuida su aspecto y su estilo.",
      "Cae bien con facilidad desde el primer encuentro.",
      "Prefiere suavizar los conflictos con una sonrisa."],
     "En su mejor versión, es una armonía natural que agrada a los demás. La trampa es depender demasiado de "
     "cómo la perciben.",
     ["Expresar el desacuerdo en vez de solo asentir.",
      "Cuidarse por el propio placer, no por la aprobación.",
      "Valorar las cualidades que no tienen nada que ver con el aspecto."]),
    ("Venus en la casa 2 ama la belleza, la comodidad y la abundancia. La persona sabe atraer recursos y valora "
     "las cosas de calidad.",
     ["Tiene buen gusto para las cosas, la comida y la ropa.",
      "Sus ingresos pueden estar ligados a la belleza, el arte o el trato con la gente.",
      "El dinero es su manera de hacer la vida más agradable."],
     "En su mejor versión, es una relación equilibrada con el dinero y consigo. La trampa es gastar para sentir "
     "que se vale algo.",
     ["Planificar las compras agradables en vez de hacerlas por impulso.",
      "Apreciar lo que ya se tiene.",
      "Convertir el buen gusto en una habilidad o en una fuente de ingresos."]),
    ("Venus en la casa 3 vuelve las palabras suaves y agradables. La persona habla de una manera que da gusto "
     "escuchar.",
     ["Tiene relaciones cálidas con hermanos o vecinos.",
      "Las cartas, las conversaciones y el estudio le dan placer.",
      "Disfruta de los buenos libros, la música y los viajes cortos."],
     "En su mejor versión, es diplomacia y la capacidad de reconciliar a la gente con palabras. La trampa es "
     "decir lo que los demás quieren oír y no lo que se piensa.",
     ["Hablar con honestidad sin perder la calidez.",
      "Escribir o estudiar arte.",
      "Mantener el contacto con los seres queridos en conversaciones de verdad."]),
    ("Venus en la casa 4 lleva belleza y armonía al hogar. La persona ama los ambientes acogedores y aprecia la "
     "calidez familiar.",
     ["Arregla su casa con cariño.",
      "Las relaciones familiares le importan, y procura protegerlas.",
      "Recibe visitas con gusto."],
     "En su mejor versión, es un hogar al que dan ganas de volver. La trampa es evitar los conflictos familiares "
     "a cualquier precio.",
     ["Hablar los desacuerdos en casa en vez de callarlos.",
      "Crear en casa un rincón bonito solo para sí.",
      "Mantener las tradiciones familiares que traen alegría."]),
    ("Venus en la casa 5 es amor por la alegría, la creatividad y el romance. La persona sabe disfrutar de la "
     "vida y hacer de cada día una fiesta para otros.",
     ["Se enamora con facilidad y con belleza.",
      "El arte, la música o el baile son su manera de relajarse.",
      "Con los niños muestra ternura y ganas de jugar."],
     "En su mejor versión, son una creatividad y un amor que inspiran. La trampa es buscar solo lo agradable y "
     "huir de todo lo serio.",
     ["Tener una actividad creativa solo para el alma.",
      "Unir el romance con la responsabilidad.",
      "No dejar la alegría para más tarde."]),
    ("Venus en la casa 6 lleva armonía al trabajo y a la vida diaria. A la persona le importa que el trabajo sea "
     "agradable.",
     ["Hace acogedor su lugar de trabajo.",
      "Trata a los compañeros con amabilidad y tacto.",
      "Cómo se siente depende notablemente de la armonía en sus relaciones."],
     "En su mejor versión, es alegría en el trabajo útil. La trampa es aguantar un trabajo desagradable para "
     "mantener la paz.",
     ["Alegrar las tareas diarias con pequeños detalles agradables.",
      "Acordar las obligaciones con honestidad.",
      "Cuidar el cuerpo con cariño y no por obligación."]),
    ("Venus en la casa 7 lleva amor y sentido de la belleza a la pareja y las alianzas. Es en las relaciones de "
     "uno a uno donde la persona entiende mejor lo que valora.",
     ["Siente más vida cuando construye algo junto con alguien: en pareja, en un proyecto común, en un "
      "acuerdo.",
      "A menudo la atrae gente con cualidades que todavía no ha reconocido en sí: confianza, soltura, gusto.",
      "En una discusión busca antes que nadie un punto medio, y sabe hacer que ambas partes se sientan "
      "escuchadas."],
     "En su mejor versión, es una alianza de dos personas completas, cada una con sus propios gustos. La trampa "
     "es ceder demasiado a menudo y callar las propias necesidades para mantener la paz. Entonces el sentido del "
     "propio valor empieza a depender de tener pareja.",
     ["Mantener intereses y gustos propios fuera de la pareja.",
      "Plantear el desacuerdo pronto y de forma concreta, antes de que se acumule.",
      "Ver el tiempo a solas como una ocasión para conocerse, no como un fracaso."]),
    ("Venus en la casa 8 busca una intimidad profunda. La persona ama con pasión y quiere una confianza completa.",
     ["Siente más atracción por los sentimientos fuertes que por el coqueteo ligero.",
      "El dinero compartido y los regalos pueden ser un tema notable en la pareja.",
      "Sabe reconstruir una relación después de una crisis."],
     "En su mejor versión, es entrega profunda y honestidad. La trampa es querer poseer por completo a la otra "
     "persona.",
     ["Hablar abiertamente de los miedos en la relación.",
      "Hacer acuerdos claros sobre las finanzas compartidas de la pareja.",
      "Dejar espacio a la libertad de la pareja."]),
    ("Venus en la casa 9 ama lo lejano y lo desconocido. A la persona la atraen otras culturas, otras ideas y los "
     "viajes.",
     ["Se enamora de gente que ve el mundo de otra manera o que viene de otro país.",
      "Los viajes le traen alegría e inspiración.",
      "El arte, la filosofía y los idiomas extranjeros le tocan el corazón."],
     "En su mejor versión, es la capacidad de amar lo distinto y lo desconocido. La trampa es idealizar lo lejano "
     "y menospreciar lo cercano.",
     ["Viajar, aunque sea de vez en cuando.",
      "Aprender un idioma o una cultura que interese.",
      "Buscar la belleza también en las cosas conocidas de alrededor."]),
    ("Venus en la casa 10 lleva el encanto a la carrera. La persona tiene éxito gracias a su capacidad de "
     "llevarse bien con la gente.",
     ["A menudo trabaja en el arte, la belleza o la comunicación.",
      "Los superiores y el público la miran con buenos ojos.",
      "Tener buena reputación le importa."],
     "En su mejor versión, es un liderazgo armonioso y un trabajo que se ama. La trampa es cuidar más la imagen "
     "que el fondo.",
     ["Elegir un trabajo que se disfrute.",
      "Desarrollar el conocimiento profesional, no solo el estilo.",
      "Construir las relaciones de trabajo sobre la confianza."]),
    ("Venus en la casa 11 ama la amistad y las comunidades. La persona atrae a personas afines y sabe reunir a la "
     "gente.",
     ["Tiene muchos amigos y hace conocidos nuevos con facilidad.",
      "Los amigos a menudo se vuelven pareja o amores.",
      "Siente atracción por la beneficencia y los proyectos conjuntos."],
     "En su mejor versión, es una amistad cálida y apoyo dentro del círculo. La trampa son los lazos "
     "superficiales y el deseo de caerle bien a todo el mundo.",
     ["Cuidar unas pocas amistades cercanas.",
      "Sumarse a causas acordes con los propios valores.",
      "Decir que no cuando algo no se siente bien."]),
    ("Venus en la casa 12 ama en silencio y sin esperar nada. La persona a menudo guarda en secreto sus "
     "sentimientos.",
     ["Puede tener sentimientos ocultos o atracciones secretas.",
      "La compasión y las ganas de ayudar le salen de forma natural.",
      "El arte y la soledad le dan una alegría profunda."],
     "En su mejor versión, es un amor que no pide nada a cambio, y creatividad. La trampa es el sacrificio de sí "
     "y las relaciones en las que la persona no es vista.",
     ["Mostrar los sentimientos abiertamente cuando sea seguro hacerlo.",
      "Tener una actividad creativa que alimente el alma.",
      "Notar cuándo ayudar a otros empieza a hacer daño a uno mismo."]),
])

PH["Mars"] = _ph([
    ("Marte en la casa 1 llena a la persona de energía y franqueza. Actúa rápido y no teme ir primero.",
     ["Toma decisiones con firmeza y disfruta del deporte y del movimiento.",
      "Las discusiones no la asustan, y a veces incluso le dan energía.",
      "La primera impresión es de valentía y fuerza."],
     "En su mejor versión, es la capacidad de asumir primero algo difícil y llevar a otros detrás. La trampa es "
     "encenderse y decidir sin pensar.",
     ["Hacer ejercicio físico con regularidad.",
      "Contar hasta diez antes de una respuesta brusca.",
      "Dirigir la energía a una meta concreta."]),
    ("Marte en la casa 2 dirige la energía a ganar dinero. La persona reúne recursos con empeño y defiende lo "
     "suyo.",
     ["Trabaja duro por su independencia económica.",
      "El dinero le llega rápido y se va igual de rápido.",
      "Defiende con firmeza sus bienes y sus valores."],
     "En su mejor versión, es iniciativa en los negocios y trabajo honesto por lo propio. La trampa es comprar por "
     "impulso y pelear por dinero.",
     ["Planificar con tiempo las compras grandes.",
      "Tener una meta económica que motive.",
      "Desarrollar habilidades que traigan ingresos."]),
    ("Marte en la casa 3 afila los pensamientos y las palabras. A la persona le encanta el debate y reacciona "
     "rápido.",
     ["Habla sin rodeos y a menudo discute.",
      "Siempre está en movimiento: manejando, haciendo trámites, yendo de un lado a otro.",
      "Las relaciones con hermanos o vecinos pueden ser animadas y con discusiones."],
     "En su mejor versión, son palabras valientes y una mente rápida. La trampa es la brusquedad y la prisa, "
     "sobre todo en el camino.",
     ["Prestar atención al volante y cuando hay prisa.",
      "Aprender a discutir sin herir a nadie.",
      "Dirigir la energía al estudio o a la escritura."]),
    ("Marte en la casa 4 lleva energía y tensión al hogar. La persona pone mucho esfuerzo en la familia y en su "
     "espacio.",
     ["Disfruta de reformar y arreglar la casa.",
      "Puede haber discusiones o luchas por imponerse en casa.",
      "Defiende a su familia con fiereza."],
     "En su mejor versión, es la fuerza para construir un hogar sólido. La trampa es la irritación y los "
     "conflictos con la familia.",
     ["Mantenerse en actividad física para no descargar la tensión en casa.",
      "Hablar con calma de los problemas familiares.",
      "Poner la energía en mejorar la casa."]),
    ("Marte en la casa 5 añade pasión a la diversión, el amor y la creatividad. A la persona le encantan la "
     "competencia y la emoción.",
     ["Se enamora con pasión y busca la atención de forma activa.",
      "El deporte, los juegos y los retos creativos la inspiran.",
      "Con los niños tiene energía y se suma con gusto al juego."],
     "En su mejor versión, es el valor de crear y de amar. La trampa es arriesgarse por la adrenalina.",
     ["Practicar un deporte o un trabajo creativo que tenga un reto.",
      "Sopesar los riesgos antes de una apuesta.",
      "Dejar ganar a otros de vez en cuando."]),
    ("Marte en la casa 6 hace a la persona trabajadora y enérgica en las tareas diarias. Prefiere actuar a "
     "esperar.",
     ["Termina las tareas rápido y no soporta la lentitud.",
      "Pueden surgir discusiones con los compañeros sobre cómo hacer las cosas.",
      "El ejercicio físico la ayuda a mantenerse en forma."],
     "En su mejor versión, es un trabajo hecho rápido y hasta el final. La trampa es trabajar hasta el "
     "agotamiento e irritarse con la gente más lenta.",
     ["Hacer pausas entre tarea y tarea.",
      "Pasar parte del trabajo a otros en vez de hacerlo todo a solas.",
      "Hacer ejercicio con regularidad."]),
    ("Marte en la casa 7 lleva energía a la pareja y a las alianzas. La persona busca a alguien fuerte al lado y "
     "relaciones con vida.",
     ["Siente atracción por personas decididas y audaces.",
      "Sus relaciones tienen discusiones y pasión.",
      "En un proyecto común actúa con energía y espera lo mismo de los demás."],
     "En su mejor versión, es una alianza de dos personas fuertes. La trampa son las luchas de poder y el "
     "conflicto constante.",
     ["Expresar el malestar enseguida en vez de dejar que se acumule.",
      "Aprender a ceder.",
      "Compartir la iniciativa con la pareja."]),
    ("Marte en la casa 8 actúa a fondo y con pasión. La persona tiene una voluntad fuerte y no teme las crisis.",
     ["Atraviesa los tiempos difíciles con determinación.",
      "El dinero compartido o una herencia pueden volverse motivo de discusiones.",
      "Siente atracción por los sentimientos fuertes y la intimidad profunda."],
     "En su mejor versión, es el valor de cambiar y de ayudar a otros a atravesar las crisis. La trampa es "
     "presionar a los seres queridos para que todo salga a su manera.",
     ["Hacer acuerdos claros sobre las finanzas compartidas con la familia y la pareja.",
      "Tener una salida para las emociones fuertes: el deporte o la creatividad.",
      "Pedir apoyo cuando las cosas se ponen difíciles."]),
    ("Marte en la casa 9 defiende sus convicciones. La persona busca activamente la verdad y ama la aventura.",
     ["Defiende sus ideas con firmeza.",
      "Los viajes y las experiencias nuevas la inspiran.",
      "Estudiar es para esta persona un reto, no una obligación."],
     "En su mejor versión, es el valor de descubrir cosas nuevas. La trampa es el fanatismo y la intolerancia "
     "ante otras ideas.",
     ["Viajar y probar cosas nuevas.",
      "Escuchar la otra opinión hasta el final antes de discutir.",
      "Dirigir el fuego interior al estudio."]),
    ("Marte en la casa 10 dirige la energía a la carrera. La persona tiene ambición y ganas de luchar por el "
     "éxito.",
     ["Busca liderazgo e independencia en el trabajo.",
      "La competencia la motiva.",
      "Puede chocar con sus superiores."],
     "En su mejor versión, son metas audaces y logros que los demás ven. La trampa es tratar a cada jefe como un "
     "rival.",
     ["Fijar metas profesionales claras.",
      "Aprender a trabajar con los superiores y no contra ellos.",
      "Descansar entre proyecto y proyecto."]),
    ("Marte en la casa 11 da energía para las causas comunes. La persona es activa en grupos y movimientos "
     "ciudadanos.",
     ["Pone en marcha proyectos conjuntos.",
      "Entre amigos a menudo toma la delantera.",
      "En el grupo pueden surgir discusiones por ideas distintas."],
     "En su mejor versión, es una energía que hace avanzar una causa común. La trampa es decidir por todo el "
     "grupo sin consultar.",
     ["Compartir el liderazgo dentro del grupo.",
      "Elegir metas comunes que inspiren.",
      "Decir a los amigos sin rodeos cuando no se está de acuerdo, sin rencores."]),
    ("Marte en la casa 12 actúa entre bastidores. La persona contiene el enojo y la energía, y estos se acumulan "
     "por dentro.",
     ["Rara vez muestra abiertamente su malestar.",
      "Actuar entre bastidores le resulta más fácil que a la vista de todos.",
      "El cansancio puede llegar de forma inesperada."],
     "En su mejor versión, es una fuerza silenciosa y ayuda a los demás. La trampa es tragarse el malestar hasta "
     "que empieza a dañar los propios asuntos.",
     ["Moverse con regularidad para que la tensión no se acumule.",
      "Expresar el malestar a tiempo.",
      "Buscar un trabajo donde la energía sirva para algo bueno."]),
])

PH["Jupiter"] = _ph([
    ("Júpiter en la casa 1 llena a la persona de optimismo y generosidad. Irradia confianza y fe en que las cosas "
     "saldrán bien.",
     ["Encuentra con facilidad puntos en común con los demás.",
      "La suerte suele llegar cuando actúa con audacia.",
      "Disfruta del espacio, los viajes y las oportunidades nuevas."],
     "En su mejor versión, es una fe en lo bueno que inspira a quienes la rodean. La trampa es sobrestimar sus "
     "fuerzas y no saber cuándo parar.",
     ["Sopesar los riesgos, no solo las oportunidades.",
      "Cuidar el cuerpo sin excesos.",
      "Compartir el optimismo con quien lo está pasando mal."]),
    ("Júpiter en la casa 2 amplía los recursos. La persona sabe atraer dinero y oportunidades.",
     ["Sus ingresos a menudo crecen gracias a su optimismo.",
      "Comparte con generosidad y con gusto.",
      "Puede gastar más de lo que planeaba."],
     "En su mejor versión, es una abundancia que sabe compartir. La trampa es gastar sin medida y creer que el "
     "dinero aparecerá solo.",
     ["Llevar un presupuesto, incluso en los buenos tiempos.",
      "Invertir en el crecimiento, no solo en el placer.",
      "Compartir con sensatez."]),
    ("Júpiter en la casa 3 amplía la mente y la comunicación. A la persona le encanta aprender, leer y compartir "
     "lo que sabe.",
     ["Tiene un círculo amplio de conocidos.",
      "Aprende con facilidad.",
      "Los viajes cortos a menudo le traen suerte."],
     "En su mejor versión, son palabras sabias y generosidad con el conocimiento. La trampa es hablar demasiado "
     "y quedarse en la superficie.",
     ["Ayudar a quien está aprendiendo.",
      "Comprobar los datos antes de transmitirlos.",
      "Elegir la profundidad antes que la cantidad."]),
    ("Júpiter en la casa 4 lleva generosidad al hogar y a la familia. La persona valora el espacio y la "
     "comodidad.",
     ["Sueña con una casa grande o un hogar amplio.",
      "La familia a menudo es una fuente de apoyo.",
      "Recibe visitas con mucho gusto."],
     "En su mejor versión, es un hogar acogedor y unas raíces sólidas. La trampa es gastar de más en la casa.",
     ["Dejar en casa espacio para crecer.",
      "Mantener la tradición familiar de la hospitalidad.",
      "Planificar los gastos de la casa."]),
    ("Júpiter en la casa 5 amplía la alegría y la creatividad. A la persona le encantan la vida, las fiestas y "
     "el romance.",
     ["Ama con generosidad y disfruta de hacer regalos.",
      "El trabajo creativo y los pasatiempos le traen éxito.",
      "Con los niños da calidez y apoyo."],
     "En su mejor versión, son una creatividad alegre y un corazón generoso. La trampa es el exceso en la "
     "diversión y en los riesgos.",
     ["Tener un proyecto creativo.",
      "Divertirse sin pasarse.",
      "Compartir la alegría con los demás."]),
    ("Júpiter en la casa 6 trae suerte al trabajo y a la vida diaria. A la persona le gusta el trabajo útil y "
     "ayuda a los demás.",
     ["Los compañeros a menudo la valoran y la apoyan.",
      "Encuentra sentido en el trabajo de cada día.",
      "Puede asumir más de lo que puede abarcar."],
     "En su mejor versión, es alegría en el trabajo útil. La trampa es cargar con más de lo que se puede hacer.",
     ["Medir las propias fuerzas con realismo.",
      "Cuidar la salud a través de la moderación.",
      "Notar a quién ayuda de verdad el propio trabajo diario."]),
    ("Júpiter en la casa 7 trae suerte a la pareja y a las alianzas. La persona encuentra socios y parejas "
     "generosos y sabios.",
     ["La pareja o los socios a menudo la ayudan a crecer.",
      "Actúa con generosidad y justicia en las relaciones.",
      "Los contratos a menudo salen a su favor."],
     "En su mejor versión, es una alianza que hace crecer a ambos. La trampa es esperar demasiado de la pareja.",
     ["Hablar abiertamente de las expectativas.",
      "Compartir los éxitos con la pareja.",
      "Leer los contratos con atención, incluso cuando todo va bien."]),
    ("Júpiter en la casa 8 trae suerte con los recursos compartidos y la recuperación. La persona crece a través "
     "de las crisis y la profundidad.",
     ["El dinero compartido, una herencia o los préstamos pueden salirle bien.",
      "Atraviesa los cambios con relativa facilidad.",
      "Siente interés por la psicología y los misterios de la existencia."],
     "En su mejor versión, es sabiduría en una crisis y generosidad en la intimidad. La trampa son las decisiones "
     "económicas arriesgadas.",
     ["Revisar con cuidado las ofertas económicas.",
      "Apoyar a quien atraviesa una crisis.",
      "Estudiar psicología o prácticas espirituales."]),
    ("Júpiter en la casa 9 está como en casa. La persona busca sentido y ama los viajes y el estudio.",
     ["Sigue aprendiendo toda la vida.",
      "Los viajes le traen suerte y oportunidades nuevas.",
      "Enseña y comparte su sabiduría con gusto."],
     "En su mejor versión, es una visión amplia del mundo y las ganas de compartir lo que se sabe. La trampa es "
     "creer que la propia imagen del mundo es la única correcta.",
     ["Viajar y aprender.",
      "Compartir lo que se sabe sin sermonear.",
      "Contrastar las convicciones con la experiencia."]),
    ("Júpiter en la casa 10 trae suerte a la carrera. La persona gana reconocimiento con generosidad y "
     "confianza.",
     ["Tiene buena reputación.",
      "Los superiores a menudo la apoyan.",
      "Puede ocupar puestos de responsabilidad."],
     "En su mejor versión, es un liderazgo con responsabilidad y generosidad. La trampa son la arrogancia y una "
     "ambición desbocada.",
     ["Fijar metas acordes con los propios valores.",
      "Compartir el éxito con el equipo.",
      "Mantener la apertura a la crítica."]),
    ("Júpiter en la casa 11 trae suerte en la amistad y las comunidades. La persona tiene muchos amigos y sueños "
     "grandes.",
     ["Los amigos a menudo le echan una mano.",
      "Disfruta de los proyectos conjuntos y de la beneficencia.",
      "Sus sueños son grandes e inspiran a otros."],
     "En su mejor versión, es generosidad en la amistad y servicio a la comunidad. La trampa es prometer "
     "demasiado.",
     ["Prometer solo lo que se puede cumplir.",
      "Apoyar a los amigos como ellos apoyan.",
      "Hacer realidad los sueños en pasos pequeños."]),
    ("Júpiter en la casa 12 trae una suerte silenciosa y fe interior. La persona se siente protegida por algo más "
     "grande.",
     ["En los momentos más difíciles, la ayuda a menudo le llega de forma inesperada.",
      "Actúa con generosidad y compasión.",
      "La búsqueda espiritual le trae paz."],
     "En su mejor versión, es una fe profunda y servicio. La trampa es huir de los problemas y el exceso de "
     "sacrificio de sí.",
     ["Reservar tiempo para el silencio y la reflexión.",
      "Ayudar a otros sin hacerse daño.",
      "Confiar en la intuición, pero comprobar los hechos."]),
])

PH["Saturn"] = _ph([
    ("Saturno en la casa 1 da a la persona seriedad y sentido de la responsabilidad. Madura pronto y se muestra "
     "con reserva.",
     ["La primera impresión es de compostura y contención.",
      "Administra su energía y actúa con deliberación.",
      "Con los años gana confianza y libertad."],
     "En su mejor versión, es la fuerza tranquila de quien ha pasado por mucho. La trampa es no permitirse nunca "
     "un error y esconder cualquier debilidad.",
     ["Permitirse equivocarse.",
      "Cuidar el cuerpo con regularidad y calma.",
      "Notar los propios logros."]),
    ("Saturno en la casa 2 enseña a construir una base propia, despacio y con seguridad. El dinero, las cosas y "
     "la valía personal se vuelven aquí una cuestión de disciplina.",
     ["Cuenta, planifica y ahorra, incluso cuando no falta nada.",
      "Para esta persona, el tema del dinero a menudo se enreda con el del propio valor.",
      "Ganar el dinero por su cuenta le resulta más fácil que pedir ayuda o aceptar un regalo. Elige inversiones "
      "prudentes que crecen despacio pero seguras."],
     "En su mejor versión, es una estabilidad construida con cosas pequeñas: habilidades, ahorros, una idea clara "
     "de lo que importa. La trampa es vivir como en una escasez que ya no existe de verdad y negarse el descanso "
     "y la alegría.",
     ["De vez en cuando, contrastar las preocupaciones por el dinero con las cifras reales.",
      "Notar y valorar las habilidades que ya se tienen.",
      "Planificar no solo el ahorro, sino también los gastos en placeres."]),
    ("Saturno en la casa 3 vuelve el pensamiento cuidadoso y minucioso. La persona habla con deliberación y "
     "estudia con constancia.",
     ["Puede que el estudio no le resulte fácil, pero lo que aprende va a fondo.",
      "Elige sus palabras con cuidado.",
      "Las relaciones con hermanos o vecinos pueden ser frías."],
     "En su mejor versión, es un pensamiento preciso y una palabra en la que se puede confiar. La trampa es "
     "dudar de las propias capacidades y temer hablar.",
     ["Aprender poco a poco, sin prisa.",
      "Decir lo que se piensa, aunque la idea no sea perfecta.",
      "Valorar el conocimiento ganado con el propio esfuerzo."]),
    ("Saturno en la casa 4 lleva responsabilidad al hogar y a la familia. La persona aprende pronto a cuidar de "
     "sí y de los demás.",
     ["Su infancia pudo ser estricta o exigente.",
      "Se toma en serio la vivienda y las obligaciones familiares.",
      "Construye su sensación de seguridad con su propio esfuerzo."],
     "En su mejor versión, es un hogar sólido construido con las propias manos. La trampa es la frialdad y el "
     "miedo a mostrar los sentimientos en casa.",
     ["Crear calidez en casa, no solo orden.",
      "Permitirse descansar en casa.",
      "Revisar las reglas familiares que ya no encajan."]),
    ("Saturno en la casa 5 convierte la alegría y la creatividad en cuestión de esfuerzo. La persona aprende a "
     "permitirse jugar.",
     ["Se toma en serio el amor y la creatividad.",
      "Puede costarle relajarse y simplemente divertirse.",
      "Desarrolla sus habilidades creativas con constancia, durante mucho tiempo."],
     "En su mejor versión, es maestría en el trabajo creativo y responsabilidad en el amor. La trampa es el miedo "
     "a hacer el ridículo y renunciar a la alegría.",
     ["Jugar sin ninguna meta, aunque sea unos minutos al día.",
      "Desarrollar un pasatiempo paso a paso.",
      "Celebrar las pequeñas victorias."]),
    ("Saturno en la casa 6 da a la persona disciplina en el trabajo. Actúa con responsabilidad y minuciosidad.",
     ["Se toma en serio sus obligaciones.",
      "El trabajo puede ser duro, pero es estable.",
      "El cuerpo necesita un cuidado regular y tranquilo."],
     "En su mejor versión, es un trabajo en el que se puede confiar durante años. La trampa es trabajar sin "
     "límites y reprocharse constantemente.",
     ["Poner el descanso en la agenda, igual que el trabajo.",
      "Mantener hábitos sencillos y constantes de cuidado de la salud.",
      "Celebrar las tareas terminadas, no solo mirar las pendientes."]),
    ("Saturno en la casa 7 hace de la pareja algo serio. La persona busca parejas y socios fiables y maduros.",
     ["No tiene prisa por empezar una relación.",
      "Siente atracción por personas mayores o responsables.",
      "Las relaciones requieren trabajo, pero pueden volverse muy sólidas."],
     "En su mejor versión, es una unión larga en la que ambos maduran. La trampa es guardar distancia incluso con "
     "quienes se tiene más cerca.",
     ["Hablar abiertamente de las expectativas en la pareja.",
      "Dar tiempo a las relaciones.",
      "No confundir responsabilidad con control."]),
    ("Saturno en la casa 8 enseña cautela en la intimidad y en los recursos compartidos. La persona tarda en "
     "confiar.",
     ["Trata con cuidado las finanzas compartidas.",
      "La intimidad llega de forma gradual.",
      "Las crisis le enseñan aguante."],
     "En su mejor versión, es una confianza profunda construida a lo largo de los años. La trampa es no dejar "
     "acercarse a nadie para no perder nunca nada.",
     ["Confiar poco a poco, pero confiar.",
      "Poner por escrito los acuerdos sobre los bienes compartidos.",
      "No enfrentar una crisis a solas."]),
    ("Saturno en la casa 9 da seriedad a la visión del mundo. La persona construye sus convicciones despacio y a "
     "fondo.",
     ["Desconfía de las respuestas ya hechas.",
      "Su formación puede llevar mucho tiempo, pero da un conocimiento profundo.",
      "Planifica sus viajes con cuidado."],
     "En su mejor versión, es una sabiduría probada por el tiempo. La trampa es aferrarse a las ideas conocidas y "
     "rechazar todo lo desconocido.",
     ["Abrirse poco a poco a las ideas nuevas.",
      "Elegir un estudio que tenga sentido.",
      "Viajar, aunque dé un poco de miedo."]),
    ("Saturno en la casa 10 hace de la carrera la prueba principal. La persona llega a lo más alto con trabajo "
     "duro.",
     ["Siente pronto responsabilidad por su futuro.",
      "El éxito llega despacio pero seguro.",
      "Respeta la jerarquía y las reglas."],
     "En su mejor versión, son logros ganados con el propio trabajo y el respeto que traen. La trampa es trabajar "
     "sin descanso y temer no estar a la altura.",
     ["Fijar metas para años, no para semanas.",
      "Tener intereses que no tengan nada que ver con el trabajo.",
      "Mirar atrás y ver cuánto camino se ha recorrido."]),
    ("Saturno en la casa 11 vuelve selectiva la amistad. La persona tiene pocos amigos, pero de confianza.",
     ["Se suma a los grupos con cautela.",
      "Sus amigos a menudo son mayores o muy serios.",
      "Hace realidad sus sueños despacio y con método."],
     "En su mejor versión, es una amistad leal y la disposición a ofrecer el hombro a los suyos. La trampa es "
     "quedarse al margen para que nadie pueda apartarla primero.",
     ["Cuidar unas pocas amistades de confianza.",
      "Fijar metas realistas para el futuro.",
      "Elegir comunidades que compartan los propios valores."]),
    ("Saturno en la casa 12 trae un trabajo interior silencioso. La persona a menudo se guarda sus miedos y no "
     "habla de ellos.",
     ["Carga con obligaciones que otros no ven.",
      "La soledad es para esta persona a la vez descanso y prueba.",
      "Puede sentir culpa sin una razón clara."],
     "En su mejor versión, es una autodisciplina profunda y ayuda a los demás. La trampa es cerrarse a la gente y "
     "callar lo que da miedo.",
     ["Hablar de los miedos con alguien de confianza o con un terapeuta.",
      "Mantener algo de orden y rutina incluso en el tiempo a solas.",
      "Soltar la culpa por lo que no dependía de uno mismo."]),
])

PH["Uranus"] = _ph([
    ("Urano en la casa 1 da a la persona originalidad e independencia. Se distingue de la multitud y no le gusta "
     "que la encasillen.",
     ["Su estilo y sus actos a menudo sorprenden a los demás.",
      "Lleva mal las restricciones y las reglas ajenas.",
      "Los cambios repentinos en la vida no la asustan, y a veces hasta la atraen."],
     "En su mejor versión, es el valor de ser uno mismo y de animar a otros a probar algo nuevo. La trampa es la "
     "rebeldía por la rebeldía.",
     ["Elegir el cambio de forma consciente y no por llevar la contraria.",
      "Respetar la libertad ajena tanto como la propia.",
      "Buscar maneras poco comunes, pero útiles, de hacer las cosas."]),
    ("Urano en la casa 2 trae sorpresas al dinero. La persona gana de maneras poco comunes y tiene valores "
     "propios.",
     ["Sus ingresos pueden subir o bajar de golpe.",
      "Gana dinero con gusto a través de la tecnología nueva o de ideas poco convencionales.",
      "Sus valores difieren de los que se aceptan en general."],
     "En su mejor versión, es inventiva con los recursos. La trampa es la inestabilidad y los gastos "
     "arriesgados.",
     ["Tener en reserva el dinero de unos cuantos meses.",
      "Convertir las ideas originales en ingresos.",
      "Evitar los movimientos económicos drásticos hechos por impulso."]),
    ("Urano en la casa 3 vuelve el pensamiento rápido y poco común. La persona ve soluciones poco "
     "convencionales.",
     ["Las ideas le llegan como chispazos.",
      "Disfruta de la tecnología y de las formas nuevas de comunicarse.",
      "Puede saltar de un tema a otro en mitad de una conversación."],
     "En su mejor versión, es un pensamiento original que muestra algo nuevo a los demás. La trampa es la "
     "atención dispersa y las palabras bruscas.",
     ["Anotar las ideas enseguida, mientras están frescas.",
      "Terminar una idea antes de pasar a la siguiente.",
      "Compartir las ideas poco comunes con calma, sin presionar."]),
    ("Urano en la casa 4 lleva cambios al hogar y a la familia. La persona busca libertad incluso en casa.",
     ["Puede haberse mudado mucho en la infancia.",
      "Su familia pudo ser poco común o inestable.",
      "Incluso en familia necesita un espacio propio para mantener su independencia."],
     "En su mejor versión, es un hogar donde cada quien es libre de ser como es. La trampa es la incertidumbre "
     "constante y alejarse de la familia.",
     ["Tener en casa una habitación o un rincón para estar a solas.",
      "Prepararse con tiempo para las mudanzas.",
      "Buscar la estabilidad dentro de uno mismo, no solo en un lugar."]),
    ("Urano en la casa 5 vuelve impredecibles la creatividad y el amor. A la persona le encanta lo original y "
     "valora la libertad.",
     ["Sus historias de amor a menudo empiezan de repente.",
      "Su trabajo creativo toma formas poco comunes.",
      "Con los niños es más una amistad que una autoridad estricta."],
     "En su mejor versión, es el valor de crear de maneras nuevas. La trampa es la inestabilidad en el amor.",
     ["Experimentar en el trabajo creativo.",
      "Unir la libertad con la responsabilidad.",
      "Hablar con la pareja de la necesidad de espacio."]),
    ("Urano en la casa 6 sacude la vida diaria y el trabajo. La persona lleva mal la rutina.",
     ["Busca horarios flexibles o trabajo a distancia.",
      "Introduce con gusto maneras nuevas de trabajar y tecnología nueva.",
      "Su cuerpo reacciona con sensibilidad a la tensión nerviosa."],
     "En su mejor versión, es el valor de cambiar formas de trabajo anticuadas. La trampa es el caos en los "
     "asuntos y el agotamiento nervioso.",
     ["Mantener una rutina flexible pero constante.",
      "Introducir los cambios poco a poco.",
      "Cuidar el sistema nervioso: sueño, paseos, silencio."]),
    ("Urano en la casa 7 lleva libertad y sorpresas a la pareja. La persona necesita relaciones iguales y "
     "libres.",
     ["Siente atracción por personalidades poco comunes.",
      "Las relaciones pueden empezar y terminar de repente.",
      "La libertad personal dentro de la pareja le importa."],
     "En su mejor versión, es una alianza de dos personas libres. La trampa es el miedo al compromiso.",
     ["Hablar sin rodeos de la necesidad de espacio.",
      "Construir relaciones con reglas flexibles.",
      "No huir de una relación ante la primera dificultad."]),
    ("Urano en la casa 8 trae cambios repentinos a los recursos compartidos y a la intimidad. La persona atraviesa "
     "crisis inesperadas, pero se recupera rápido.",
     ["Las finanzas compartidas pueden cambiar de forma drástica.",
      "Siente interés por las miradas poco convencionales sobre la psicología y la naturaleza humana.",
      "En la intimidad necesita libertad."],
     "En su mejor versión, es adaptarse rápido al cambio. La trampa es la inestabilidad y la distancia emocional.",
     ["Tener un colchón económico por si cambian los asuntos compartidos.",
      "Hablar abiertamente de la intimidad.",
      "Ver los cambios inesperados como una oportunidad."]),
    ("Urano en la casa 9 vuelve la visión del mundo libre y poco común. La persona busca su propia verdad.",
     ["Rechaza las respuestas ya hechas.",
      "Sus viajes a menudo son improvisados.",
      "Elige una formación poco convencional."],
     "En su mejor versión, es una sabiduría original. La trampa es rebelarse contra toda tradición.",
     ["Estudiar las distintas ideas antes de rechazarlas.",
      "Viajar de forma espontánea, pero segura.",
      "Compartir las ideas sin imponerlas."]),
    ("Urano en la casa 10 trae sorpresas a la carrera. La persona busca un trabajo independiente.",
     ["Su carrera puede cambiar de rumbo de repente.",
      "No se lleva bien con jefes autoritarios.",
      "Siente atracción por la tecnología, la innovación o un negocio propio."],
     "En su mejor versión, es un camino profesional completamente propio. La trampa es cambiar de trabajo "
     "constantemente y chocar con la autoridad.",
     ["Buscar un trabajo que dé libertad.",
      "Construir la carrera sobre las propias ideas.",
      "No renunciar ante el primer desacuerdo."]),
    ("Urano en la casa 11 está como en casa. La persona busca personas afines y sueña con un futuro mejor.",
     ["Entre sus amigos hay mucha gente poco común.",
      "Se suma a movimientos y comunidades que miran hacia delante.",
      "Sueña con grandes cambios que beneficien a muchas personas."],
     "En su mejor versión, es innovación dentro de una comunidad. La trampa es alejarse de los seres queridos "
     "por las ideas.",
     ["Encontrar comunidades de personas afines.",
      "Hacer realidad los sueños con pasos concretos.",
      "Mantener la calidez en las amistades, no solo las ideas en común."]),
    ("Urano en la casa 12 trae una necesidad oculta de libertad. La persona cambia por dentro, en silencio.",
     ["Sus decisiones a menudo maduran sin que se note y luego aparecen de repente.",
      "Puede guardarse durante mucho tiempo el deseo de cambio.",
      "Su intuición se activa de forma inesperada, y acierta."],
     "En su mejor versión, es una independencia tranquila de la opinión ajena y una intuición fina. La trampa "
     "son los impulsos reprimidos y la tensión nerviosa.",
     ["Dejar tiempo para reflexionar a solas sin prisa.",
      "Expresar el deseo de cambio en vez de guardárselo.",
      "Anotar las corazonadas repentinas para comprobarlas después."]),
])

PH["Neptune"] = _ph([
    ("Neptuno en la casa 1 da a la persona suavidad y un aire de misterio. Sintoniza con finura con los demás y "
     "cambia de imagen con facilidad.",
     ["Su imagen cambia una y otra vez, y a los demás puede costarles leerla.",
      "Absorbe con facilidad el ánimo que la rodea.",
      "Los demás a menudo ven en esta persona sus propios sueños."],
     "En su mejor versión, es olfato para la gente y un don para convertir las impresiones en imágenes. La "
     "trampa es adaptarse a todos y perderse.",
     ["Mantener límites personales claros.",
      "Cuidar el sueño y el descanso físico.",
      "Expresar la sensibilidad a través del trabajo creativo."]),
    ("Neptuno en la casa 2 difumina la relación con el dinero y los valores. A la persona le importa más lo "
     "espiritual que lo material.",
     ["Llevar la cuenta del dinero puede costarle.",
      "Puede ganar con el trabajo creativo o ayudando a otros.",
      "Su generosidad a veces la perjudica."],
     "En su mejor versión, es armonía entre lo material y lo espiritual. La trampa es el desorden en las "
     "finanzas.",
     ["Anotar ingresos y gastos al menos una vez por semana.",
      "Revisar las ofertas económicas con alguien de confianza que sepa del tema.",
      "Buscar ingresos en el trabajo creativo."]),
    ("Neptuno en la casa 3 vuelve imaginativo el pensamiento. La persona piensa en imágenes y sentimientos.",
     ["Escribe, dibuja o cuenta historias con imaginación.",
      "Puede pasar por alto los detalles y los datos.",
      "La intuición le dice más que la lógica."],
     "En su mejor versión, es un lenguaje creativo y una comprensión intuitiva. La trampa es la confusión en los "
     "acuerdos.",
     ["Comprobar los datos antes de las decisiones importantes.",
      "Tener una libreta para imágenes y planes.",
      "Volver a comprobar que un acuerdo se entendió bien."]),
    ("Neptuno en la casa 4 hace del hogar un lugar de sueños. La persona busca un refugio ideal.",
     ["Puede idealizar a su familia o verla como algo enredado.",
      "Crea en casa un ambiente de paz.",
      "En la historia familiar puede haber cosas que nunca se dijeron."],
     "En su mejor versión, es un hogar que es refugio para el alma. La trampa son las ilusiones sobre la "
     "familia.",
     ["Ver a los familiares tal como son.",
      "Tener en casa un rincón tranquilo para la calma.",
      "Hablar de lo que nunca se dijo en la familia cuando se sienta el momento."]),
    ("Neptuno en la casa 5 vuelve románticos el amor y la creatividad. A la persona le encanta soñar.",
     ["Se enamora de un ideal.",
      "El trabajo creativo es su principal fuente de alegría.",
      "Con los niños muestra ternura y atención."],
     "En su mejor versión, es una creatividad inspirada. La trampa son los desengaños en el amor.",
     ["Crear con regularidad, no solo cuando llega la inspiración.",
      "Ver a la persona amada sin adornos.",
      "Unir los sueños con pasos reales."]),
    ("Neptuno en la casa 6 convierte el trabajo en servicio. La persona quiere ayudar.",
     ["Elige trabajos donde puede ayudar a otros o crear.",
      "Puede distraerse con la rutina.",
      "Su cuerpo reacciona con sensibilidad al cansancio y al estrés."],
     "En su mejor versión, es un trabajo hecho con el corazón. La trampa son el cansancio y las obligaciones sin "
     "límites claros.",
     ["Mantener un horario claro de tareas.",
      "Cuidar el sueño y las comidas.",
      "Acordar con claridad de qué se es responsable en el trabajo."]),
    ("Neptuno en la casa 7 idealiza la pareja. La persona busca un alma afín.",
     ["Puede idealizar a su pareja.",
      "Siente atracción por personas creativas o sensibles.",
      "Puede sacrificar mucho por una relación."],
     "En su mejor versión, es una cercanía emocional profunda. La trampa es entregarse sin límites y despertar "
     "después ante una verdad amarga.",
     ["Ver a la pareja con realismo.",
      "Proteger los propios límites en la relación.",
      "Decir lo que se espera en vez de esperar a que el otro lo adivine."]),
    ("Neptuno en la casa 8 vuelve la intimidad profunda y misteriosa. La persona percibe lo invisible.",
     ["Siente atracción por los misterios y la espiritualidad.",
      "Las finanzas compartidas pueden enredarse.",
      "Para esta persona, la intimidad es una fusión de almas."],
     "En su mejor versión, es una intuición profunda y compasión. La trampa son el desorden en las finanzas y "
     "la pérdida de límites.",
     ["Mantener el dinero compartido transparente para ambos.",
      "No disolverse por completo en la persona amada.",
      "Estudiar prácticas espirituales con fuentes fiables."]),
    ("Neptuno en la casa 9 busca un sentido espiritual. La persona sueña con una visión del mundo ideal.",
     ["Siente atracción por las enseñanzas espirituales.",
      "Un viaje puede ser para esta persona una peregrinación.",
      "Tiende a idealizar a sus maestros."],
     "En su mejor versión, es una fe que da fuerza y sentido. La trampa es aceptar enseñanzas ajenas sin "
     "ponerlas a prueba.",
     ["Contrastar las enseñanzas con la propia experiencia.",
      "Viajar con una intención, con un propósito.",
      "Tener convicciones propias, no solo prestadas."]),
    ("Neptuno en la casa 10 convierte la carrera en vocación. La persona busca un trabajo con sentido.",
     ["Siente atracción por el arte, la ayuda a otros o las profesiones espirituales.",
      "Su camino profesional puede no estar claro.",
      "La gente puede ver en esta persona una imagen idealizada."],
     "En su mejor versión, es una vocación que inspira. La trampa son las metas vagas.",
     ["Fijar metas concretas.",
      "Elegir un trabajo que tenga sentido.",
      "Construir la reputación con hechos reales."]),
    ("Neptuno en la casa 11 vuelve idealista la amistad. La persona sueña con una sociedad mejor.",
     ["Sus amigos a menudo son gente creativa o con inquietudes espirituales.",
      "Idealiza las comunidades.",
      "Sus sueños sobre el futuro son grandes y brumosos."],
     "En su mejor versión, es trabajar por el bien común. La trampa es esperar que los amigos sean perfectos.",
     ["Ver a los amigos sin adornos.",
      "Convertir los sueños en un plan.",
      "Elegir comunidades con metas claras."]),
    ("Neptuno en la casa 12 está como en casa. La persona tiene un mundo interior profundo y una intuición "
     "fuerte.",
     ["Necesita tiempo a solas.",
      "Los sueños y la intuición son pistas importantes.",
      "Siente compasión con facilidad ante el dolor ajeno."],
     "En su mejor versión, es profundidad espiritual y creatividad. La trampa es huir de la realidad.",
     ["Tener unos minutos de silencio cada día.",
      "Anotar los sueños que se recuerdan.",
      "Mantener el contacto con la realidad: las tareas, la gente, el cuerpo."]),
])

PH["Pluto"] = _ph([
    ("Plutón en la casa 1 da a la persona fuerza y magnetismo. Deja una impresión profunda.",
     ["La gente siente su presencia enseguida.",
      "Ha atravesado cambios profundos de personalidad.",
      "Los demás pueden verla como alguien cerrado o demasiado intenso."],
     "En su mejor versión, es fuerza interior y capacidad de renovarse. La trampa es controlarlo todo y no dejar "
     "entrar a nadie.",
     ["Confiar en la gente poco a poco.",
      "Usar la propia influencia para el bien.",
      "Soltar la necesidad de controlarlo todo."]),
    ("Plutón en la casa 2 trae cambios profundos al dinero y a los valores. La persona puede recorrer el camino "
     "de la escasez a la abundancia.",
     ["Para esta persona, el dinero está ligado a una sensación de poder.",
      "Puede tener un don para las finanzas.",
      "Sus valores cambian a fondo con el tiempo."],
     "En su mejor versión, es fuerza en los recursos y en la valía personal. La trampa es la obsesión por el "
     "dinero.",
     ["Separar la valía personal del dinero.",
      "Aprender de finanzas de forma consciente, sin prisa.",
      "Soltar las cosas que ya no se necesitan."]),
    ("Plutón en la casa 3 vuelve el pensamiento profundo y penetrante. La persona ve el fondo de las cosas.",
     ["Habla poco, pero va al grano.",
      "Siente atracción por los misterios y la investigación.",
      "Sus palabras pueden tener un gran poder."],
     "En su mejor versión, es una mente penetrante. La trampa es usar las palabras para manipular.",
     ["Poner las palabras al servicio de la verdad.",
      "Explorar temas profundos.",
      "Escuchar sin sospechar."]),
    ("Plutón en la casa 4 trae cambios profundos a la familia, el hogar y los cimientos interiores. La persona "
     "siente que sus raíces son más complejas de lo que parecen desde afuera.",
     ["Nota en la familia corrientes ocultas que otros no ven.",
      "Sus reacciones ante los familiares a veces son más fuertes de lo que pide la situación: en ellas se repite "
      "una historia antigua.",
      "Trata el hogar a todo o nada: un día quiere dejarlo todo atrás y al otro se aferra demasiado tiempo a lo "
      "viejo."],
     "En su mejor versión, son honestidad y profundidad: la persona revisa los hábitos familiares y decide por sí "
     "misma qué llevarse. La trampa es repetir viejos patrones familiares de control o confundir la lealtad a la "
     "familia con el deber.",
     ["Cambiar el espacio de la casa poco a poco, en pasos pequeños.",
      "Notar cuándo una reacción es más grande que la situación presente.",
      "Tener una manera constante de desahogarse: un diario, alguien cercano o un terapeuta."]),
    ("Plutón en la casa 5 vuelve apasionados el amor y la creatividad. La persona los vive a fondo.",
     ["Su amor es intenso y la transforma.",
      "Su trabajo creativo es profundo y poderoso.",
      "Su relación con los niños es profunda e importante."],
     "En su mejor versión, es una creatividad que cambia tanto a quien crea como a su público. La trampa es "
     "mantener bajo control a la persona amada o a los niños.",
     ["Expresar la pasión en el trabajo creativo.",
      "Dar libertad en el amor.",
      "No controlar en exceso a los niños."]),
    ("Plutón en la casa 6 hace del trabajo un lugar de cambio. La persona se esfuerza por mejorarlo todo.",
     ["Se entrega a fondo a su trabajo.",
      "Cambia con gusto los métodos de trabajo para mejorarlos.",
      "Su cuerpo le avisa cuando es momento de cambiar su forma de vida."],
     "En su mejor versión, es la capacidad de transformar una forma de trabajar desde la raíz. La trampa es vivir "
     "solo para el trabajo.",
     ["Mantener el equilibrio entre trabajo y descanso.",
      "Escuchar las señales del cuerpo.",
      "Cambiar los hábitos de trabajo poco a poco."]),
    ("Plutón en la casa 7 hace de la pareja un lugar de cambio profundo. La persona atrae a parejas y socios "
     "fuertes.",
     ["Las relaciones la transforman a fondo.",
      "Puede haber una lucha de poder en la pareja.",
      "Sus alianzas son muy intensas."],
     "En su mejor versión, es una alianza profunda que fortalece a ambos. La trampa son el control y los celos.",
     ["Construir relaciones entre iguales.",
      "Hablar con la pareja de los propios miedos.",
      "Renunciar a controlar a la pareja."]),
    ("Plutón en la casa 8 está como en casa. La persona tiene una fuerza de recuperación profunda.",
     ["Atraviesa las crisis y renace.",
      "Siente atracción por los misterios de la existencia.",
      "Los recursos compartidos pueden tener un gran papel en su vida."],
     "En su mejor versión, es una fuerza que sana a uno mismo y a otros. La trampa es la obsesión por el "
     "control.",
     ["Confiar en el proceso de cambio.",
      "Acompañar a otros en sus crisis.",
      "Mantener acuerdos claros sobre lo compartido."]),
    ("Plutón en la casa 9 da profundidad a la visión del mundo. La persona busca la verdad hasta el final.",
     ["Sus convicciones pueden cambiar de forma radical.",
      "Estudia a fondo la filosofía o la espiritualidad.",
      "Los viajes pueden transformarla."],
     "En su mejor versión, es una sabiduría profunda. La trampa es exigir que los demás crean lo mismo.",
     ["Abrirse a otros puntos de vista.",
      "Estudiar a fondo los temas que interesan.",
      "Compartir la propia verdad sin presionar."]),
    ("Plutón en la casa 10 hace de la carrera un lugar de poder. La persona busca influencia.",
     ["Puede llegar a tener una gran influencia.",
      "Su carrera puede cambiar desde la raíz.",
      "Las relaciones con las figuras de autoridad pueden ser difíciles."],
     "En su mejor versión, es un poder que cambia la sociedad para bien. La trampa es la sed de poder.",
     ["Usar la influencia con responsabilidad.",
      "Construir la carrera sobre los propios valores.",
      "Compartir el poder con el equipo."]),
    ("Plutón en la casa 11 da profundidad a la amistad. La persona quiere cambiar su comunidad.",
     ["Los amigos influyen mucho en esta persona.",
      "Puede liderar grupos.",
      "Sus amistades pueden ser intensas."],
     "En su mejor versión, es una fuerza que une a la gente. La trampa es el control dentro del grupo.",
     ["Construir amistades entre iguales.",
      "Dirigir la influencia en el grupo hacia el bien común.",
      "Elegir las comunidades con sensatez."]),
    ("Plutón en la casa 12 esconde una fuerza profunda. La persona atraviesa los cambios por dentro.",
     ["Algunos de sus miedos están tan hondo que al principio ni la propia persona los nota.",
      "Su intuición es muy profunda.",
      "Puede ayudar a otros entre bastidores."],
     "En su mejor versión, es una sanación profunda. La trampa es guardar dentro lo que da miedo en vez de "
     "hablarlo.",
     ["Trabajar los miedos profundos con un profesional.",
      "Prestar atención a los sueños que se repiten.",
      "Confiar en la propia percepción interior."]),
])
