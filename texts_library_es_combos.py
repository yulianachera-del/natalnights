"""Combinaciones de la Biblioteca en español (seo_library; українською — texts_library.py, англійською —
texts_library_en_combos.py; 26.12.2026, етап 2 іспанської версії, частина 2):
PLANET_IN_SIGN[planeta][signo] y PLANET_IN_HOUSE[planeta][casa] = {"how", "plus", "minus"},
HOUSE_IN_SIGN[casa][signo] = {"text", "feature"}. Тексти авторські іспанською за змістом української й англійської,
довідка від третьої особи («la persona…»), без родових прикметників про людину. texts_library_es імпортує таблиці звідси.
"""

ORDER = ("Ari", "Tau", "Gem", "Can", "Leo", "Vir", "Lib", "Sco", "Sag", "Cap", "Aqu", "Pis")


def _signs(rows):
    """12 tuplas (how, plus, minus), Aries…Piscis → {signo: {...}}"""
    assert len(rows) == 12
    return {k: {"how": h, "plus": p, "minus": m} for k, (h, p, m) in zip(ORDER, rows)}


def _houses(rows):
    """12 tuplas (how, plus, minus) → {1..12: {...}}"""
    assert len(rows) == 12
    return {n: {"how": h, "plus": p, "minus": m} for n, (h, p, m) in enumerate(rows, start=1)}


def _house_signs(rows):
    """12 pares (text, feature), Aries…Piscis → {signo: {...}}"""
    assert len(rows) == 12
    return {k: {"text": t, "feature": f} for k, (t, f) in zip(ORDER, rows)}


PLANET_IN_SIGN = {}
PLANET_IN_HOUSE = {}
HOUSE_IN_SIGN = {}

PLANET_IN_SIGN["Sun"] = _signs([
    ("La vitalidad se va a la acción y a ir por delante: la persona se siente más viva cuando empieza algo nuevo y "
     "supera obstáculos.",
     "valentía, iniciativa, decisiones rápidas, sinceridad",
     "impaciencia, mal genio, cosas que se quedan a medias"),
    ("La fuerza se despliega despacio y con firmeza: a través del cuerpo, del trabajo con las manos y de una "
     "comodidad que dura.",
     "resistencia, sentido práctico, lealtad, gusto por los placeres de la vida",
     "terquedad, lentitud ante el cambio, apego a lo conocido"),
    ("El Sol brilla a través de la curiosidad y la palabra: la persona crece aprendiendo, conversando y uniendo ideas "
     "distintas.",
     "ingenio rápido, flexibilidad, humor, facilidad con la gente",
     "energía dispersa, superficialidad, inconstancia"),
    ("La expresión personal pasa por el cuidado y los sentimientos: el hogar, la familia y la sensación de seguridad "
     "se vuelven la base.",
     "sensibilidad, cuidado de los demás, buena memoria, intuición",
     "susceptibilidad, encierro en sí, dejarse llevar por el humor del momento"),
    ("El Sol en su propio signo: una fuerza cálida y generosa que necesita crear y ser reconocida.",
     "confianza, gran corazón, creatividad, liderazgo",
     "orgullo, necesidad de aplausos, tomarse mal la crítica"),
    ("La fuerza se ve en el trabajo útil: la persona brilla cuando ordena, mejora y ayuda.",
     "atención al detalle, laboriosidad, mente analítica, modestia",
     "crítica excesiva, ansiedad, perfeccionismo"),
    ("El yo se busca a través de los demás: los deseos propios a menudo se comparan con los ajenos, y la fuerza está "
     "en llegar a acuerdos.",
     "diplomacia, sentido de la justicia, buen gusto, trabajo en equipo",
     "indecisión, depender de la opinión ajena, evitar los conflictos"),
    ("La vitalidad es intensa y profunda: la persona quiere el fondo de las cosas, la cercanía verdadera y el control "
     "de su propio destino.",
     "fuerza de voluntad, perspicacia, aguante, capacidad de salir más fuerte de una crisis",
     "celos, desconfianza, tendencia a los extremos"),
    ("El Sol brilla a través de la búsqueda de sentido: los viajes, el estudio y una mirada amplia dan energía.",
     "optimismo, generosidad, franqueza, amor por la libertad",
     "exceso de confianza, falta de tacto, prometer más de lo que se puede cumplir"),
    ("La fuerza se despliega con los años: a través de la responsabilidad, la disciplina y las metas alcanzadas paso "
     "a paso.",
     "resistencia, organización, sentido práctico, fiabilidad",
     "una reserva que roza la frialdad, pesimismo, dureza consigo"),
    ("El yo se expresa en las ideas y las comunidades, y su fuerza está en no parecerse a nadie.",
     "originalidad, independencia, trato amistoso, ideas avanzadas",
     "distancia emocional, convicciones inflexibles, rebeldía por la rebeldía"),
    ("El Sol brilla suave y difuso: la persona vive a través de la imaginación, la compasión y la sensación de un lazo "
     "con algo más grande.",
     "empatía, imaginación creativa, intuición, bondad",
     "límites difusos, huida de la realidad, dejarse influir con facilidad"),
])

PLANET_IN_SIGN["Moon"] = _signs([
    ("Los sentimientos se encienden rápido y se apagan igual de rápido: a la persona la calma más la acción que una "
     "larga conversación.",
     "sentimientos sinceros, recuperación rápida, valentía para defender a los suyos",
     "impaciencia emocional, arrebatos repentinos, dificultad para esperar"),
    ("El equilibrio emocional se apoya en la estabilidad: la buena comida, la comodidad y un ritmo previsible "
     "devuelven la calma enseguida.",
     "estabilidad emocional, lealtad, capacidad de disfrutar de lo sencillo",
     "resistencia al cambio, apego a las cosas y a los hábitos, rencor que tarda en irse"),
    ("Los sentimientos pasan por las palabras: la persona necesita hablarlo para entender qué siente.",
     "soltura al conversar, humor, adaptación rápida a lo nuevo",
     "inquietud, explicar los sentimientos en vez de sentirlos, un zumbido ansioso de pensamientos"),
    ("La Luna en su propio signo: sensibilidad profunda, una memoria emocional fuerte y un don natural para cuidar.",
     "cuidado de los demás, intuición, entrega a la familia y a los seres queridos",
     "vulnerabilidad, aferrarse al pasado, cambios de humor"),
    ("Los sentimientos son intensos y generosos: la persona necesita sentirse valorada y compartir su calidez.",
     "calidez, generosidad, facilidad para levantar el ánimo de otros",
     "necesidad de elogios, orgullo que se hiere fácilmente, drama en los sentimientos"),
    ("La calma llega con el orden y el trabajo útil: la persona muestra su cariño con hechos más que con palabras.",
     "cuidado práctico, atención a la salud y a la vida diaria, fiabilidad",
     "ansiedad, autocrítica, dificultad para relajarse"),
    ("El equilibrio emocional depende de la armonía alrededor: la persona percibe la tensión entre la gente y quiere "
     "suavizarla.",
     "tacto, sensibilidad hacia los demás, amor por la belleza y la comodidad",
     "evitar discusiones a cualquier precio, un ánimo que depende de los demás"),
    ("Los sentimientos son profundos y fuertes, pero quedan ocultos: la persona tarda en confiar, pero se vincula "
     "para largo.",
     "profundidad emocional, entrega, fuerza para atravesar una crisis",
     "celos, desconfianza, guardar una herida mucho tiempo"),
    ("El espacio, las experiencias nuevas y la fe en lo mejor levantan el ánimo; la rutina se siente estrecha.",
     "optimismo, ligereza, sentido del humor, espíritu generoso",
     "inquietud, evitar las conversaciones difíciles, prometer más de lo que se puede dar"),
    ("Los sentimientos se mantienen bajo control: la persona aprende pronto a contar consigo, y el control y un plan "
     "claro le dan seguridad.",
     "autocontrol, responsabilidad, apoyo firme en tiempos difíciles",
     "reserva emocional, dificultad para pedir ayuda, exigencia consigo"),
    ("Los sentimientos necesitan libertad: a la persona le resulta más fácil la cercanía cuando hay espacio y una "
     "igualdad amistosa.",
     "trato amistoso, mente abierta, respeto por la libertad ajena",
     "distancia emocional, dificultad para hablar de sentimientos, cambios de humor repentinos"),
    ("Los sentimientos no tienen bordes: la persona absorbe el ánimo de los demás y vive a través de la imaginación, "
     "los sueños y la compasión.",
     "compasión, imaginación, intuición fina, suavidad",
     "absorber las emociones ajenas, huir de los problemas, límites poco claros"),
])

PLANET_IN_SIGN["Mercury"] = _signs([
    ("El pensamiento es rápido y directo: la persona decide en el momento y dice lo que piensa.",
     "ingenio rápido, conclusiones decididas, palabras honestas",
     "conclusiones precipitadas, brusquedad, impaciencia con las explicaciones largas"),
    ("La mente no tiene prisa, pero es minuciosa: lo que la persona aprende se queda, y su pensamiento es práctico.",
     "mente práctica, buena memoria, habla tranquila",
     "opiniones fijas, lentitud para aceptar ideas nuevas"),
    ("Mercurio en su propio signo: una mente viva y curiosa que une con facilidad datos, ideas y personas.",
     "pensamiento rápido, elocuencia, facilidad para estudiar e idiomas",
     "atención dispersa, conocimientos superficiales, locuacidad"),
    ("El pensamiento está ligado a los sentimientos y a la memoria: la persona recuerda mejor lo que la conmovió.",
     "memoria viva, atención al ánimo del otro, mente intuitiva",
     "subjetividad, tomarse las palabras como algo personal, pensamientos teñidos por el humor"),
    ("El habla es viva y convincente: la persona habla con el corazón y le gusta que la escuchen.",
     "capacidad de convencer, una manera creativa de contar, habla segura",
     "tono categórico, dificultad para reconocer errores, querer ser el centro de la conversación"),
    ("Mercurio en su propio signo y exaltado: una mente precisa y analítica que ve los detalles y pone orden.",
     "capacidad de análisis, precisión, facilidad para explicar lo complejo con sencillez",
     "quisquillosidad, crítica, pensamientos ansiosos"),
    ("La mente busca el equilibrio: la persona sopesa todos los pros y contras y sabe escuchar a ambas partes.",
     "diplomacia, habilidad para negociar, palabras elegantes",
     "indecisión, dudas largas, dar la razón contra la propia opinión"),
    ("El pensamiento es penetrante: la persona busca motivos ocultos y llega al fondo de las cosas.",
     "perspicacia, mente de investigación, capacidad de guardar secretos",
     "desconfianza, lengua afilada, dificultad para soltar una idea"),
    ("La mente piensa en grande: a la persona la atraen las grandes ideas, el sentido y los horizontes lejanos.",
     "visión amplia, inspiración, palabras sinceras",
     "poca atención al detalle, tono de sermón, promesas apresuradas"),
    ("El pensamiento es práctico y estratégico: la persona piensa a largo plazo y va al grano.",
     "pensamiento organizado, realismo, capacidad de planificar",
     "conclusiones pesimistas, habla seca, desconfianza ante las ideas nuevas"),
    ("La mente es original e independiente: la persona ve soluciones nuevas y piensa con facilidad fuera de lo "
     "habitual.",
     "inventiva, objetividad, interés por la ciencia y la tecnología",
     "terquedad en las discusiones, lógica fría donde hace falta calidez"),
    ("El pensamiento es imaginativo e intuitivo: la persona intuye la respuesta antes de poder explicarla.",
     "imaginación, vena poética, sensibilidad a lo que no se dice",
     "distracción, confundir los detalles, dificultad para expresarse con claridad"),
])

PLANET_IN_SIGN["Venus"] = _signs([
    ("El amor llega a primera vista: la persona corteja abiertamente y no le gusta esperar.",
     "pasión, sinceridad, valentía en el amor",
     "impulsividad en las relaciones, perder el interés rápido, centrarse en los propios deseos"),
    ("Venus en su propio signo: sensual, leal y serena, valora el tacto, la belleza y la fiabilidad.",
     "lealtad, sensualidad, buen gusto, un don para crear comodidad y abundancia",
     "afán de posesión, pereza en la comodidad, apego a las cosas"),
    ("La atracción nace en la conversación: a la persona la atraen el ingenio, el humor y la ligereza.",
     "coqueteo fácil, curiosidad por la gente, ingenio",
     "inconstancia, sentimientos poco profundos, aburrirse con la rutina"),
    ("Amar significa cuidar y tener un hogar: la persona siente la cercanía en el cuidado mutuo y en un nido "
     "compartido.",
     "ternura, cuidado, lealtad a los seres queridos",
     "sobreprotección, susceptibilidad, miedo a que los seres queridos se vayan"),
    ("Los sentimientos son intensos y generosos: la persona ama los grandes gestos, el romance y la admiración de su "
     "pareja.",
     "generosidad, romanticismo, calidez, lealtad en el amor",
     "necesidad de admiración, celos por la atención, gastar de más en cosas bonitas"),
    ("El amor se nota en los pequeños cuidados: la persona demuestra sus sentimientos con hechos más que con "
     "palabras.",
     "atención, cuidado en los detalles, modestia",
     "criticar a la pareja, contener la ternura, dudar del propio atractivo"),
    ("Venus en su propio signo: elegante y con tacto, hecha para la pareja y la armonía.",
     "encanto, tacto, ojo para la belleza, un don para la vida en pareja",
     "necesidad de aprobación, evitar los conflictos, indecisión al elegir"),
    ("Los sentimientos son profundos y apasionados: la persona quiere una intimidad completa y no soporta las medias "
     "tintas.",
     "pasión, entrega, intimidad profunda",
     "celos, afán de posesión, tendencia a controlar en el amor"),
    ("El amor es una aventura: a la persona la atraen la libertad, los viajes y las ideas compartidas.",
     "apertura, optimismo en el amor, gusto por las aventuras compartidas",
     "miedo a atarse, inconstancia, promesas a la ligera"),
    ("Los sentimientos son serios y probados por el tiempo: la persona elige la fiabilidad y construye relaciones "
     "para que duren.",
     "lealtad, responsabilidad, constancia en las relaciones",
     "contener los sentimientos, pragmatismo en el amor, miedo al rechazo"),
    ("El amor empieza como amistad: a la persona le importan la igualdad, la libertad y las ideas en común.",
     "calidez amistosa, originalidad, respeto por la libertad de la pareja",
     "distancia emocional, imprevisibilidad, dificultad con la cercanía"),
    ("Venus exaltada: el amor es incondicional, romántico y compasivo.",
     "ternura, compasión, romanticismo, capacidad de perdonar",
     "idealizar a la pareja, sacrificio de sí, dificultad para ver a alguien tal como es"),
])

PLANET_IN_SIGN["Mars"] = _signs([
    ("Marte en su propio signo: la energía es directa, rápida y audaz; la persona da el primer paso.",
     "decisión, valentía, reacciones rápidas, iniciativa",
     "mal genio, impaciencia, arriesgarse sin pensar"),
    ("La energía no tiene prisa, pero aguanta: a la persona le cuesta arrancar, pero no se detiene a mitad de "
     "camino.",
     "resistencia, constancia, esfuerzo práctico",
     "terquedad, arranque lento, un enojo que se acumula mucho tiempo"),
    ("La energía se va a las palabras y al movimiento: la persona lucha con argumentos y hace muchas cosas a la vez.",
     "agilidad, mente aguda en el debate, capacidad de hacer varias cosas a la vez",
     "dispersarse, discutir por discutir, nerviosismo"),
    ("La energía está ligada a los sentimientos: la persona tiene más determinación cuando protege a los suyos.",
     "proteger a los seres queridos, constancia en el cuidado, actuar por instinto",
     "agresión indirecta, enfurruñarse en vez de hablar claro, actuar según el humor"),
    ("La energía es orgullosa y creativa: la persona actúa a lo grande y quiere que su esfuerzo se note.",
     "valentía, liderazgo, impulso creativo, esfuerzo generoso",
     "orgullo en los conflictos, necesidad de ganar, valentía de escaparate"),
    ("La energía es precisa y metódica: la persona trabaja con cuidado, paso a paso, y hace las cosas bien.",
     "laboriosidad, precisión, facilidad para mejorar las cosas",
     "crítica mezquina, exceso de trabajo, irritación ante el desorden"),
    ("La energía se va a la colaboración: la persona actúa junto con otros y lucha por la justicia.",
     "firmeza diplomática, sentido de la justicia, buen trabajo en pareja",
     "indecisión, enojo oculto, actos que dependen de la opinión ajena"),
    ("Marte en su signo propio tradicional: la energía es concentrada, profunda e inquebrantable.",
     "fuerza de voluntad, aguante, firmeza en una crisis",
     "rencor, extremos, luchas ocultas por el control"),
    ("La energía apunta a una meta más allá del horizonte: la persona actúa con entusiasmo y fe.",
     "entusiasmo, valentía, gusto por el movimiento y el deporte",
     "descuido, impaciencia ante los límites, abandonar las cosas cuando se apaga el interés"),
    ("Marte exaltado: la energía es disciplinada, resistente y enfocada en los resultados.",
     "disciplina, ambición, eficacia, aguante en los proyectos largos",
     "dureza, adicción al trabajo, frialdad al perseguir una meta"),
    ("La energía se va a las ideas y a las causas comunes: la persona actúa con independencia y lucha por el cambio.",
     "inventiva, independencia, audacia con las ideas nuevas",
     "rebeldía, terquedad, movimientos repentinos e incoherentes"),
    ("La energía es suave y cambiante: la persona actúa por inspiración y es más fuerte cuando ayuda a otros.",
     "fuerza compasiva, energía creativa, flexibilidad",
     "pasividad, esquivar los conflictos, una voluntad dispersa"),
])

PLANET_IN_SIGN["Jupiter"] = _signs([
    ("El crecimiento llega con los comienzos audaces: la persona tiene suerte cuando actúa primero.",
     "espíritu emprendedor, confianza en sí, valentía",
     "exceso de confianza, riesgos apresurados"),
    ("El crecimiento es pausado y tangible: la riqueza se acumula con paciencia y decisiones prácticas.",
     "facilidad para hacer crecer las cosas, generosidad, gusto por la comodidad",
     "excesos, avidez por las cosas"),
    ("Crecimiento a través del conocimiento y los contactos: la persona se expande aprendiendo, escribiendo y "
     "conversando.",
     "curiosidad, un círculo amplio de contactos, talento para aprender",
     "conocimientos dispersos, muchos planes sin profundidad"),
    ("Júpiter exaltado: un corazón generoso, cuidado y un fuerte apoyo familiar.",
     "bondad, hospitalidad, cuidado generoso",
     "sobreprotección, aferrarse al pasado y a lo conocido"),
    ("Crecimiento a través de la creatividad y la generosidad: la persona inspira a otros y sabe disfrutar de la "
     "vida.",
     "gran corazón, ganas de vivir, chispa creativa",
     "arrogancia, derroche, ansia de reconocimiento"),
    ("Crecimiento a través del trabajo útil: la persona se expande mejorando las cosas y ayudando.",
     "sabiduría práctica, responsabilidad, facilidad para mejorar lo que toca",
     "exceso de meticulosidad, preocuparse por nimiedades, venderse por debajo de su valor"),
    ("Crecimiento a través de la colaboración: la persona tiene suerte en las alianzas, el trabajo en conjunto y los "
     "asuntos de justicia.",
     "sentido de la justicia, un don para encontrar aliados, generosidad al colaborar",
     "depender de los socios, indecisión ante las grandes elecciones"),
    ("Crecimiento a través de la profundidad: la persona se expande explorando lo oculto y atravesando crisis.",
     "perspicacia, fuerza para recuperarse, habilidad con los recursos compartidos",
     "extremos, ansia de poder, vena de jugador en los negocios arriesgados"),
    ("Júpiter en su propio signo: fe, optimismo y sed de conocer el mundo.",
     "sabiduría, optimismo, amor por los viajes y el estudio",
     "optimismo excesivo, tono de sermón, un alma inquieta"),
    ("El crecimiento es lento y bien ganado: la suerte llega con la disciplina, la experiencia y la responsabilidad.",
     "aguante, construir a largo plazo, una mirada sobria a las oportunidades",
     "pesimismo, exceso de cautela, tacañería con la alegría"),
    ("Crecimiento a través de las ideas y la comunidad: la persona se expande trabajando por un futuro común.",
     "humanidad, pensamiento avanzado, un círculo amplio de personas afines",
     "idealismo sin práctica, distancia con quienes tiene más cerca"),
    ("Júpiter en su signo propio tradicional: compasión generosa, fe y profundidad espiritual.",
     "compasión, generosidad, sabiduría intuitiva",
     "ingenuidad, evitar la realidad, dificultad para decir «no»"),
])

PLANET_IN_SIGN["Saturn"] = _signs([
    ("Una lección de independencia: la persona aprende a actuar con decisión, pero sin prisa ni enojo.",
     "autodisciplina, aguante en la lucha, iniciativa responsable",
     "voluntad contenida, miedo a empezar, irritación ante los límites"),
    ("Una lección sobre los valores y el dinero: la persona construye su patrimonio despacio y con seguridad.",
     "paciencia, sentido práctico, ahorro",
     "miedo a la escasez, tacañería, resistencia a cambiar lo conocido"),
    ("Una lección de pensamiento y de palabra: la persona aprende a pensar a fondo y a hablar con responsabilidad.",
     "mente seria, precisión, lógica",
     "dudar de lo que sabe, torpeza al conversar"),
    ("Una lección sobre la seguridad emocional: la persona aprende a ser un apoyo para sí y para sus seres queridos.",
     "responsabilidad con la familia, aguante, fiabilidad",
     "reserva emocional, miedo a depender de otros, frialdad en los sentimientos"),
    ("Una lección de expresión personal: la persona aprende a dejarse ver sin miedo a que la juzguen.",
     "disciplina creativa, dignidad, liderazgo responsable",
     "timidez, miedo a la crítica, contener la alegría"),
    ("Una lección de trabajo y orden: la persona llega a la maestría a través de la responsabilidad.",
     "responsabilidad, minuciosidad, oficio",
     "perfeccionismo, preocupación por la salud, autocrítica"),
    ("Saturno exaltado: justicia, relaciones maduras y acuerdos honestos.",
     "sentido de la justicia, responsabilidad en la pareja, diplomacia",
     "miedo a la soledad, cautela ante la cercanía, formalidad en las relaciones"),
    ("Una lección de confianza y control: la persona aprende a atravesar las crisis y a soltar.",
     "resiliencia, profundidad, fuerza de carácter",
     "desconfianza, necesidad de controlar, miedo a perder"),
    ("Una lección sobre la fe y el sentido: la persona construye su propia visión del mundo a través de la "
     "experiencia.",
     "convicciones maduras, responsabilidad en el estudio, la sabiduría de la experiencia",
     "dogmatismo, escepticismo, miedo a ampliar sus horizontes"),
    ("Saturno en su propio signo: aguante, ambición y capacidad de construir a largo plazo.",
     "organización, resistencia, ambición, autoridad",
     "rigidez, frialdad, exigir demasiado"),
    ("Saturno en su signo propio tradicional: disciplina con las ideas nuevas y responsabilidad hacia la comunidad.",
     "pensamiento sistemático, compromiso con una causa común, independencia",
     "distancia emocional, terquedad, racionalismo frío"),
    ("Una lección sobre los límites y la fe: la persona aprende a unir la compasión con límites claros.",
     "compasión con responsabilidad, profundidad, paciencia",
     "miedos y preocupaciones, culpa, huir de las obligaciones"),
])

PLANET_IN_SIGN["Uranus"] = _signs([
    ("La generación con Urano en Aries cambia el mundo con una acción personal audaz y valora la libertad de ir "
     "por delante.",
     "audacia ante lo nuevo, espíritu pionero", "impaciencia con lo viejo, rebeldía sin plan"),
    ("La generación con Urano en Tauro repiensa el dinero, la propiedad, la comida y la naturaleza.",
     "inventos prácticos, enfoques nuevos de los recursos", "inquietud por la estabilidad, resistencia a los "
     "cambios en casa"),
    ("La generación con Urano en Géminis cambia la manera de hablar, de aprender y de compartir noticias.",
     "comunicación inventiva, aprendizaje rápido", "exceso de información, una mente inquieta"),
    ("La generación con Urano en Cáncer repiensa el hogar y la familia: junto a la familia de siempre aparecen "
     "formas nuevas de cercanía.",
     "libertad en los papeles familiares, ideas nuevas del hogar", "inestabilidad emocional, ruptura con las raíces "
     "familiares"),
    ("La generación con Urano en Leo busca la libertad de expresarse: creatividad, estilo y un camino propio.",
     "audacia creativa, una individualidad vibrante", "rebeldía para llamar la atención, egocentrismo"),
    ("La generación con Urano en Virgo cambia el trabajo, la salud y la tecnología cotidiana.",
     "simplificar las cosas, enfoques nuevos de la salud y el trabajo", "tensión nerviosa, impaciencia con los "
     "métodos de siempre"),
    ("La generación con Urano en Libra repiensa el matrimonio y la pareja: las relaciones se vuelven más iguales y "
     "más libres.",
     "igualdad en la pareja, nuevos tipos de unión", "relaciones inestables, miedo a atarse"),
    ("La generación con Urano en Escorpio habla abiertamente de los tabúes: la intimidad, el poder, la muerte y el "
     "dinero compartido.",
     "valentía con los temas profundos, el poder de la renovación", "extremos, destruir por el afán de cambiar"),
    ("La generación con Urano en Sagitario cambia la mirada sobre la fe, la educación y los viajes.",
     "pensamiento libre, apertura al mundo", "desdén por la tradición, búsqueda inquieta"),
    ("La generación con Urano en Capricornio reconstruye las instituciones, las carreras y las reglas de la "
     "sociedad.",
     "reformas prácticas, estructuras nuevas", "choques con la autoridad, presión entre lo viejo y lo nuevo"),
    ("Urano en su propio signo: la generación de las redes, la tecnología y los ideales humanitarios.",
     "pensamiento avanzado, humanismo, mente tecnológica", "distancia emocional, ideales que importan más que las "
     "personas reales"),
    ("La generación con Urano en Piscis abre caminos nuevos en el arte, la espiritualidad y la imaginación.",
     "intuición creativa, nuevas búsquedas espirituales", "ideales brumosos, huida a las ilusiones"),
])

PLANET_IN_SIGN["Neptune"] = _signs([
    ("La generación con Neptuno en Aries sueña con el heroísmo y con empezar de cero.",
     "valentía inspirada, fe en lo nuevo", "idealizar la lucha, impaciencia con lo cotidiano"),
    ("La generación con Neptuno en Tauro idealiza la naturaleza, la belleza y la paz material.",
     "sensibilidad a la belleza y a la naturaleza", "ilusiones sobre el dinero y la estabilidad"),
    ("La generación con Neptuno en Géminis sueña a través de las palabras: cuentos, libros y nuevas formas de "
     "contar historias.",
     "imaginación con las palabras, pensamiento creativo", "confusión ante la información, credulidad"),
    ("La generación con Neptuno en Cáncer idealiza el hogar, la patria y la familia.",
     "entrega a la familia, sensibilidad hacia las raíces", "nostalgia, idealizar el pasado"),
    ("La generación con Neptuno en Leo sueña con el gran romance, el cine y la creatividad.",
     "romanticismo, la chispa creativa de una generación", "ilusiones de fama, dramatismo"),
    ("La generación con Neptuno en Virgo busca un ideal en el servicio, la salud y el trabajo útil.",
     "servicio desinteresado, cuidado de los demás", "desencanto con el trabajo, preocupación por la salud"),
    ("La generación con Neptuno en Libra sueña con la paz y con relaciones ideales.",
     "anhelo de armonía, espíritu pacífico", "idealizar el amor, desengaños en la pareja"),
    ("La generación con Neptuno en Escorpio se sumerge en lo profundo de la psique, la intimidad y los secretos.",
     "profundidad psicológica, intuición fuerte", "atracción por los extremos, miedos ocultos"),
    ("La generación con Neptuno en Sagitario busca sentido en los viajes, la filosofía y los maestros espirituales.",
     "búsqueda espiritual, apertura a otras culturas", "fe ciega, búsqueda de un gurú"),
    ("La generación con Neptuno en Capricornio idealiza el orden y a la vez cuestiona la autoridad.",
     "idealismo práctico, sueños responsables", "desencanto con quienes tienen el poder, reglas difusas"),
    ("La generación con Neptuno en Acuario sueña con un solo mundo, las redes y la igualdad.",
     "humanismo, imaginación colectiva", "utopismo, disolverse en la comunidad"),
    ("Neptuno en su propio signo: una generación de sensibilidad fina, compasión e imaginación creativa.",
     "compasión, sensibilidad artística", "propensión a las ilusiones, límites débiles entre uno mismo y los demás"),
])

PLANET_IN_SIGN["Pluto"] = _signs([
    ("La generación con Plutón en Aries renueva el mundo con valentía y defendiéndose a sí misma.",
     "fuerza de voluntad, la valentía de una generación", "presión agresiva, culto a la fuerza"),
    ("La generación con Plutón en Tauro cambia a fondo la manera de ver la propiedad y los valores.",
     "resiliencia, el poder de los recursos", "afán de posesión, miedo a perder lo que se tiene"),
    ("La generación con Plutón en Géminis entiende el poder de las palabras y de la información.",
     "mente penetrante, el poder de la palabra", "manipulación con palabras y noticias"),
    ("La generación con Plutón en Cáncer atraviesa cambios profundos del hogar, la familia y la patria.",
     "lazos familiares fuertes, aguante", "traumas familiares, miedo por la seguridad"),
    ("La generación con Plutón en Leo descubre el poder de la personalidad y de la expresión propia.",
     "poder creativo, carisma", "afán de poder sobre los demás"),
    ("La generación con Plutón en Virgo transforma el trabajo, la medicina y la tecnología.",
     "el poder de mejorar, profundidad analítica", "obsesión por controlar los detalles"),
    ("La generación con Plutón en Libra cambia a fondo el matrimonio y la pareja.",
     "el poder de las relaciones, compromiso con la justicia", "luchas de poder dentro de la pareja"),
    ("Plutón en su propio signo: una generación que habla abiertamente de la intimidad, las crisis y lo oculto.",
     "fuerza psicológica, capacidad de renacer", "extremos, atracción por el peligro"),
    ("La generación con Plutón en Sagitario cambia la fe, la educación y los lazos entre culturas.",
     "convicciones fuertes, apertura al mundo", "fanatismo, imponer las propias ideas"),
    ("La generación con Plutón en Capricornio reconstruye el Estado, la economía y las instituciones.",
     "el poder de construir, pensamiento estratégico", "dureza, presión de la autoridad"),
    ("La generación con Plutón en Acuario cambia la sociedad a través de la tecnología y las comunidades.",
     "el poder de las comunidades, pensamiento avanzado", "el individuo que se disuelve en lo colectivo"),
    ("La generación con Plutón en Piscis atraviesa cambios profundos en la fe, el arte y los sueños compartidos.",
     "fuerza espiritual, compasión", "ilusiones colectivas, pérdida de límites"),
])

PLANET_IN_HOUSE["Sun"] = _houses([
    ("La personalidad va por delante: a la persona se la nota enseguida, y su energía marca el tono de todo lo que "
     "la rodea.",
     "carisma, vitalidad, iniciativa", "centrarse en sí, dificultad para ceder"),
    ("La valía personal está ligada a lo que la persona crea y posee: el dinero, las cosas, las habilidades.",
     "capacidad de ganar, sentido práctico, estabilidad", "medirse por lo que se tiene, miedo a perder"),
    ("La fuerza se ve en la palabra, el estudio y los traslados: la persona brilla al conversar, al escribir y en "
     "los viajes cortos.",
     "sociabilidad, curiosidad, facilidad para aprender", "atención dispersa, ajetreo nervioso"),
    ("El hogar, la familia y las raíces son el centro de la vida; con los años, cada vez más energía se va a un "
     "espacio propio.",
     "entrega a los seres queridos, un don para crear un hogar acogedor, raíces fuertes",
     "encerrarse en casa, repetir los patrones familiares"),
    ("La alegría, la creatividad, el amor y el juego son las principales fuentes de energía.",
     "creatividad, generosidad, ligereza, buena relación con los niños", "necesidad de atención, gusto por el "
     "riesgo y el juego"),
    ("La fuerza se despliega en el trabajo diario: la persona brilla cuando es útil y todo funciona como un reloj.",
     "laboriosidad, oficio, cuidado de la salud", "sobrecarga, autocrítica, preocuparse por nimiedades"),
    ("El yo se despliega en la pareja y en las alianzas: los demás se vuelven un espejo en el que la persona se ve.",
     "diplomacia, trabajo en equipo, entrega a sus socios", "depender de la pareja, perderse en una relación"),
    ("La energía va hacia lo profundo: las crisis, los recursos compartidos, la psicología y todo lo oculto.",
     "perspicacia, fuerza de renovación, habilidad con los recursos ajenos", "tendencia a controlar, dramatismo, "
     "desconfianza"),
    ("La persona florece cuando amplía sus horizontes: viajando, estudiando, buscando sentido.",
     "visión amplia, optimismo, un don para enseñar e inspirar", "tono de sermón, inquietud, perder el contacto "
     "con lo cotidiano"),
    ("El lugar más visible de la carta: la carrera, el estatus y el papel público se vuelven una forma de "
     "expresarse.",
     "ambición, liderazgo, responsabilidad, reconocimiento", "una autoestima que depende del éxito, adicción al "
     "trabajo"),
    ("La fuerza se ve entre amigos e ideas compartidas: la persona brilla en un equipo que mira al futuro.",
     "trato amistoso, compromiso cívico, un don para reunir a la gente", "disolverse en el grupo, idealismo sin "
     "acción"),
    ("El Sol detrás del telón: la fuerza actúa en silencio, a través de la imaginación, la ayuda a otros y la vida "
     "interior.",
     "intuición, compasión, profundidad creativa y espiritual", "timidez, quedarse en la sombra, tendencia al "
     "sacrificio de sí"),
])

PLANET_IN_HOUSE["Moon"] = _houses([
    ("Los sentimientos se notan enseguida: el humor de la persona se le ve en la cara y en cómo actúa.",
     "apertura, sensibilidad, olfato para la gente", "dejarse llevar por el humor, sensibilidad al juicio ajeno"),
    ("La calma está ligada a tener lo suficiente: a la persona le importa tener ahorros y tener sus necesidades cubiertas.",
     "olfato para lo que la gente necesita en los negocios, uso cuidadoso de los recursos", "ganar y gastar según "
     "el humor, preocupaciones por el dinero"),
    ("Los sentimientos viven en la conversación: la persona se calma cuando puede contar lo que vivió.",
     "soltura al conversar, cercanía con hermanos y vecinos", "inquietud, pensamientos teñidos por el humor"),
    ("El hogar y la familia son la principal fuente de apoyo emocional: ahí la persona se recupera más rápido.",
     "un hogar acogedor, un lazo fuerte con la familia y las raíces", "vivir en el pasado, dificultad para "
     "separarse de la familia"),
    ("Los sentimientos buscan salida en la creatividad, el juego y el enamoramiento: la persona necesita alegría.",
     "imaginación creativa, calidez con los niños, sentido del juego", "entusiasmos cambiantes, necesidad de "
     "atención"),
    ("La calma llega con las tareas útiles del día y con el cuidado del cuerpo.",
     "cuidado de los demás, ayuda práctica", "ansiedad, un cuerpo que reacciona a las emociones"),
    ("Los sentimientos se abren en la pareja: la persona busca cercanía emocional y el apoyo del otro.",
     "sensibilidad hacia la pareja, capacidad de estar presente", "un ánimo que depende de la relación"),
    ("Los sentimientos son profundos y ocultos: la persona vive con intensidad las crisis, la confianza y la "
     "intimidad.",
     "intuición, profundidad psicológica, fuerza para sobrevivir a una pérdida", "tormentas emocionales fuertes, "
     "desconfianza"),
    ("El alma pide espacio: los viajes, el estudio y las miradas nuevas traen calma.",
     "apertura al mundo, fe, amor por los viajes", "inquietud, huir de lo cotidiano"),
    ("Los sentimientos están ligados al trabajo y a la reputación: a la persona se la nota, y su carrera puede "
     "avanzar por olas.",
     "olfato para lo que la gente necesita, presencia pública, liderazgo que cuida", "una reputación cambiante, "
     "sensibilidad al juicio público"),
    ("Los amigos y la comunidad traen calma: a la persona le importa sentirse entre los suyos.",
     "trato amistoso, cuidado de los amigos", "necesitar la aprobación del grupo, planes cambiantes"),
    ("Los sentimientos se esconden incluso de la propia persona: para recuperarse necesita soledad.",
     "intuición profunda, compasión, un mundo interior rico", "dificultad para mostrar lo que siente, tendencia a "
     "encerrarse"),
])

PLANET_IN_HOUSE["Mercury"] = _houses([
    ("La mente va por delante: la persona reacciona rápido, habla mucho y da una impresión de ingenio.",
     "ingenio, viveza, saber presentarse", "nerviosismo, locuacidad"),
    ("El pensamiento trabaja para ganar dinero: a la persona se le dan bien los números, el comercio y ganar con "
     "la palabra.",
     "inteligencia práctica, habilidad para los negocios", "pensamientos ansiosos sobre el dinero"),
    ("Una mente viva a la que le gustan el estudio, los mensajes y los viajes cortos.",
     "elocuencia, curiosidad, facilidad para aprender", "atención dispersa, superficialidad"),
    ("Los pensamientos giran en torno al hogar y la familia: la persona habla mucho con los suyos.",
     "memoria para la historia familiar, facilidad para aprender en casa", "quedarse en el pasado, discusiones "
     "familiares"),
    ("La mente es creativa y juguetona: a la persona le gustan los juegos, la escritura y hablar con los niños.",
     "pensamiento creativo, humor, talento para contar historias", "ligereza, dificultad para concentrarse en lo "
     "aburrido"),
    ("La mente se enfoca en el trabajo y los detalles: a la persona le gustan el orden y la precisión.",
     "capacidad de análisis, organización, minuciosidad", "ansiedad, perderse en los detalles"),
    ("El pensamiento se orienta a los demás: la persona negocia, consulta y aprende a través del diálogo.",
     "habilidad para negociar, diplomacia", "depender de la opinión ajena, discusiones en la pareja"),
    ("Una mente de investigación: a la persona la atraen los secretos, la psicología y el sentido oculto.",
     "perspicacia, un don para investigar", "desconfianza, pensamientos obsesivos"),
    ("La mente piensa en grande: a la persona la atraen la filosofía, los idiomas, los viajes y los estudios "
     "superiores.",
     "visión amplia, un don para los idiomas y el estudio", "intereses dispersos, tono de sermón"),
    ("La mente trabaja para la carrera: la persona tiene éxito a través de la palabra, la escritura y la "
     "negociación.",
     "comunicación profesional, pensamiento estratégico", "presión del juicio profesional, preocupación por el "
     "estatus"),
    ("La mente se aviva entre personas afines: la persona intercambia ideas con amigos y con su comunidad.",
     "un círculo amplio de conocidos, ideas originales", "repartirse entre demasiados contactos"),
    ("Los pensamientos van hacia dentro: la persona piensa mucho a solas y no dice todo en voz alta.",
     "mente intuitiva, imaginación, capacidad de guardar secretos", "encierro en sí, dificultad para hablar, "
     "pensamientos ansiosos"),
])

PLANET_IN_HOUSE["Venus"] = _houses([
    ("El encanto se ve enseguida: la persona atrae por su suavidad, su gusto y su buena disposición.",
     "atractivo, tacto, ojo para la belleza", "depender de la impresión que causa"),
    ("El dinero y la belleza van juntos: la persona gana gracias a su buen gusto y le encantan las cosas "
     "agradables.",
     "olfato para el dinero, un don para crear belleza", "gastar en placeres"),
    ("Amor por la palabra y la conversación: la persona habla con suavidad y encuentra puntos en común con "
     "facilidad.",
     "habla agradable, relaciones armoniosas con quienes la rodean", "evitar las conversaciones difíciles"),
    ("El hogar es un lugar de belleza y comodidad: la persona pone su cariño en la familia y en la casa.",
     "un hogar acogedor, relaciones familiares cálidas", "apego a la casa, evitar los conflictos familiares"),
    ("El amor, la creatividad y el placer ocupan mucho espacio en la vida.",
     "romanticismo, talento creativo, capacidad de disfrutar", "tomarse el amor a la ligera, entusiasmo sin "
     "límites"),
    ("El amor se ve en el cuidado y en el trabajo útil: importa un buen ambiente en el trabajo.",
     "buena relación con los compañeros, cuidado de los demás", "ceder demasiado en el trabajo"),
    ("La persona está hecha para la pareja: la armonía con el otro le da fuerza.",
     "capacidad de amar y de llegar a acuerdos, armonía en la pareja", "depender de la pareja, miedo a la "
     "soledad"),
    ("Los sentimientos son profundos y apasionados: la intimidad, la confianza y los recursos compartidos ocupan "
     "mucho espacio.",
     "pasión, intimidad profunda, apoyo económico a través de los demás", "celos, extremos emocionales"),
    ("Amor por lo lejano: a la persona la atraen otras culturas, los viajes y la sabiduría.",
     "apertura, amor por los viajes y el arte", "idealizar lo que está lejos"),
    ("El encanto ayuda en la carrera: la persona tiene éxito gracias a la diplomacia y la belleza.",
     "buena reputación, talento para el arte o para el trato con la gente", "depender de la aprobación"),
    ("Amor por los amigos y la comunidad: la persona hace amistades con facilidad, y una amistad puede volverse "
     "amor.",
     "buena disposición, un círculo amplio de amigos", "relaciones superficiales"),
    ("Los sentimientos están ocultos: la persona ama en silencio y sabe estar presente sin condiciones.",
     "compasión, amor incondicional, imaginación creativa", "sentimientos secretos, sacrificio de sí"),
])

PLANET_IN_HOUSE["Mars"] = _houses([
    ("La energía se ve enseguida: la persona actúa con decisión y de frente, y no teme empezar.",
     "valentía, iniciativa, fuerza física", "mal genio, impaciencia"),
    ("La energía se va a ganar dinero: la persona reúne recursos con empeño y defiende lo suyo.",
     "espíritu emprendedor, energía en los negocios", "gastos impulsivos, discusiones por dinero"),
    ("La energía se va a la palabra y al movimiento: la persona discute con agudeza y siempre está en marcha.",
     "mente decidida, habla enérgica", "lengua afilada, conflictos con quienes la rodean"),
    ("La energía se va al hogar: la persona protege a la familia y se ocupa de arreglar la casa.",
     "proteger a los seres queridos, energía para las tareas de la casa", "conflictos en casa, tensión en la "
     "familia"),
    ("La energía se va a la creatividad, al deporte y al amor: a la persona le gustan la competencia y la "
     "emoción.",
     "pasión, energía creativa, espíritu deportivo", "gusto por el riesgo, vena de jugador"),
    ("La energía se va al trabajo: la persona trabaja con empeño y hace mucho.",
     "laboriosidad, eficacia", "exceso de trabajo, conflictos con los compañeros"),
    ("La energía se despliega en la pareja: la alianza da fuerza, pero también puede traer discusiones.",
     "alianzas enérgicas, franqueza en las relaciones", "conflictos con la pareja o los socios"),
    ("La energía es profunda y concentrada: la persona sabe actuar en una crisis y no teme el riesgo.",
     "valentía en una crisis, fuerza de voluntad", "luchas por el control, gusto por el riesgo"),
    ("La energía apunta más allá del horizonte: la persona lucha por sus convicciones y ama la aventura.",
     "entusiasmo, valentía en los viajes y el estudio", "tono categórico, discusiones por creencias"),
    ("Marte en la casa de la carrera: la energía se va a los logros y al liderazgo.",
     "ambición, liderazgo, decisión", "conflictos con los superiores, dureza"),
    ("La energía se va a las causas comunes: la persona participa activamente en grupos y movimientos.",
     "iniciativa en un equipo, energía para metas compartidas", "discusiones con los amigos"),
    ("La energía está oculta: la persona actúa en silencio y no siempre muestra su enojo.",
     "fuerza interior, determinación silenciosa, energía para ayudar a otros",
     "enojo oculto, dificultad para defenderse abiertamente"),
])

PLANET_IN_HOUSE["Jupiter"] = _houses([
    ("La persona da una impresión de generosidad y confianza: el optimismo le abre puertas.",
     "optimismo, atractivo, generosidad", "exceso de confianza"),
    ("Suerte con el dinero: la riqueza crece cuando la persona confía en sus propias capacidades.",
     "suerte económica, generosidad", "derroche, demasiado optimismo con el dinero"),
    ("Crecimiento a través del estudio y la conversación: la persona aprende mucho y comparte lo que sabe.",
     "curiosidad, buena relación con quienes la rodean", "atención dispersa, conocimientos superficiales"),
    ("Suerte en el hogar y en la familia: la persona siente el apoyo de los suyos y le gusta una casa amplia.",
     "un hogar generoso, apoyo familiar", "gastar de más en la casa"),
    ("La alegría y la creatividad son generosas: la persona tiene suerte en el juego, en el trabajo creativo y con "
     "los niños.",
     "chispa creativa, ganas de vivir", "vena de jugador, excesos"),
    ("Crecimiento a través del trabajo y el cuidado: la persona tiene suerte en el trabajo y al servir a otros.",
     "responsabilidad, buenas relaciones en el trabajo", "asumir demasiadas obligaciones"),
    ("Suerte en las alianzas: la pareja y los socios traen crecimiento y oportunidades.",
     "socios generosos, un don para colaborar", "idealizar a la pareja"),
    ("Suerte con los recursos compartidos y los cambios profundos: la persona sabe volver a la vida.",
     "apoyo a través de los demás, fuerza para recuperarse", "vena de jugador en los negocios arriesgados"),
    ("La persona se expande a través de los viajes, el estudio y la fe.",
     "sabiduría, optimismo, amor por el conocimiento", "tono de sermón"),
    ("Suerte en la carrera: la persona llega al reconocimiento y a una posición alta.",
     "éxito profesional, autoridad", "arrogancia, metas demasiado grandes"),
    ("Suerte en la amistad y en las comunidades: la persona tiene muchos amigos y personas afines.",
     "un círculo amplio de amigos, apoyo de la comunidad", "esperar demasiado de los demás"),
    ("Ayuda oculta: en los momentos difíciles, el apoyo parece llegar de la nada.",
     "fe interior, compasión, protección oculta", "evitar la realidad"),
])

PLANET_IN_HOUSE["Saturn"] = _houses([
    ("La persona da una impresión seria y reservada: la confianza en ella crece con los años.",
     "aguante, responsabilidad, seriedad", "rigidez, dureza consigo"),
    ("El patrimonio se construye despacio: la persona aprende a valorarse y a ahorrar.",
     "ahorro, estabilidad económica con el tiempo", "miedo a la escasez"),
    ("La mente es seria y precisa: la persona habla con cuidado y estudia a fondo.",
     "mente profunda, responsabilidad por sus palabras", "torpeza al conversar, inseguridad"),
    ("Una lección dentro de la familia: la persona asume responsabilidades pronto y construye su propia base.",
     "responsabilidad con la familia, fiabilidad", "reserva emocional, el peso de las obligaciones familiares"),
    ("La alegría necesita permiso: la persona aprende a crear y a disfrutar sin miedo a que la juzguen.",
     "disciplina creativa, una actitud responsable con los niños", "contener la alegría, miedo a la crítica"),
    ("Saturno en la casa del trabajo: la persona es responsable y llega a la maestría a través de la rutina.",
     "responsabilidad, fiabilidad, oficio", "exceso de trabajo, exigir demasiado"),
    ("La pareja es algo serio: la persona construye relaciones para que duren y elige despacio.",
     "responsabilidad en la pareja, lealtad", "miedo a la cercanía, uniones tardías"),
    ("Una lección de confianza: la persona aprende a compartir y a atravesar las crisis.",
     "resiliencia en una crisis, responsabilidad en los asuntos compartidos", "miedo a perder, desconfianza"),
    ("La fe se construye con la experiencia: la persona se toma en serio el conocimiento y su visión del mundo.",
     "convicciones maduras, estudio a fondo", "dogmatismo, escepticismo"),
    ("La carrera se construye despacio pero con firmeza: el reconocimiento llega con la experiencia.",
     "ambición, autoridad, resistencia", "miedo al fracaso, el peso de la responsabilidad"),
    ("Amistad probada por el tiempo: la persona tiene pocos amigos, pero de confianza.",
     "lealtad en la amistad, responsabilidad en la comunidad", "sensación de estar al margen"),
    ("Una lección de soledad: la persona aprende a estar a solas y a trabajar con sus miedos.",
     "disciplina interior, profundidad", "miedos ocultos, soledad"),
])

PLANET_IN_HOUSE["Uranus"] = _houses([
    ("La persona es notablemente distinta: original, independiente, inesperada.",
     "originalidad, independencia", "imprevisibilidad, rebeldía"),
    ("Los ingresos son inestables, pero pueden llegar de forma inesperada: la persona gana dinero de maneras poco "
     "habituales.",
     "inventiva con el dinero, nuevas fuentes de ingresos", "cambios económicos repentinos"),
    ("La mente es original: la persona piensa rápido y fuera de lo habitual.",
     "inventiva, interés por la tecnología", "inquietud, cambios de planes repentinos"),
    ("El hogar y la familia son poco comunes: son probables las mudanzas y una vida doméstica poco habitual.",
     "libertad dentro de la familia, un hogar poco común", "inestabilidad, mudanzas repentinas"),
    ("La creatividad y el amor llegan de forma inesperada: a la persona la atrae lo nuevo y lo poco común.",
     "originalidad creativa, libertad en el amor", "inconstancia"),
    ("El trabajo necesita libertad: a la persona le importa trabajar a su manera.",
     "métodos nuevos, inventiva en el trabajo", "inconstancia en el trabajo, tensión nerviosa"),
    ("La pareja es libre: la persona necesita relaciones con espacio para respirar.",
     "igualdad en la pareja, uniones poco comunes", "relaciones inestables"),
    ("Las crisis llegan de repente y renuevan la vida con rapidez.",
     "capacidad de renovarse rápido", "cambios repentinos en los recursos compartidos"),
    ("Las ideas son independientes: la persona busca su propia verdad y ama los viajes poco comunes.",
     "pensamiento libre, apertura a lo nuevo", "ideas radicales"),
    ("Una carrera poco convencional: la persona tiene éxito siguiendo su propio camino.",
     "un camino original, innovación", "cambios de carrera repentinos"),
    ("La amistad, las comunidades y los sueños sobre el futuro ocupan mucho espacio.",
     "un círculo amplio de personas afines, pensamiento avanzado", "amigos poco fiables"),
    ("La originalidad está oculta: la persona tiene un mundo interior poco común.",
     "chispazos de intuición, libertad interior", "ansiedad repentina, inquietud oculta"),
])

PLANET_IN_HOUSE["Neptune"] = _houses([
    ("La persona da una impresión suave, misteriosa y soñadora.",
     "encanto, sensibilidad, imaginación creativa", "límites difusos, sensibilidad a lo que otros esperan"),
    ("El dinero puede llegar e irse sin que se note: importa la claridad en las finanzas.",
     "ganar con la creatividad, generosidad", "niebla en las finanzas, ilusiones sobre el dinero"),
    ("El pensamiento es imaginativo: la persona piensa en imágenes y percibe lo que no se dice.",
     "vena poética, pensamiento intuitivo", "distracción, malentendidos"),
    ("El hogar es un lugar de sueños: la persona idealiza a la familia o busca el hogar perfecto.",
     "una percepción fina del ambiente de un hogar", "idealizar a la familia, asuntos familiares poco claros"),
    ("La creatividad es inspirada: la persona tiene una imaginación fuerte y sentimientos románticos.",
     "talento artístico, romanticismo", "idealizar a quienes ama"),
    ("Un trabajo con sentido: a la persona le importa ayudar y crear.",
     "servicio, compasión en el trabajo", "falta de claridad en el trabajo, una salud sensible"),
    ("La pareja se idealiza: la persona busca un vínculo espiritual.",
     "compasión hacia la pareja", "desengaños, idealizar a la pareja"),
    ("La intuición es profunda: la persona percibe con finura lo oculto y lo misterioso.",
     "intuición fuerte, sensibilidad psicológica", "falta de claridad con los recursos compartidos"),
    ("La fe y los sueños de lugares lejanos: a la persona la atraen lo espiritual y lo desconocido.",
     "profundidad espiritual, inspiración", "fe ciega"),
    ("La carrera está ligada al arte, a la ayuda a otros o a la inspiración.",
     "una carrera creativa, una imagen que inspira", "metas poco claras, una reputación cambiante"),
    ("Amistad con otras personas soñadoras: la persona idealiza a su comunidad.",
     "compasión con los amigos, sueños compartidos", "desengaños con los amigos"),
    ("Un mundo interior rico: intuición fuerte y compasión por todo lo que vive.",
     "espiritualidad, imaginación, compasión", "tendencia a huir de la realidad"),
])

PLANET_IN_HOUSE["Pluto"] = _houses([
    ("La persona tiene una presencia fuerte: su energía se siente incluso sin palabras.",
     "fuerza de voluntad, carisma", "necesidad de control, hermetismo"),
    ("El dinero está ligado al poder y a los cambios profundos: la persona sabe reconstruir sus recursos.",
     "capacidad de ganar, capacidad de rehacer el patrimonio", "luchas por los recursos"),
    ("La mente es penetrante: las palabras tienen una influencia real.",
     "el poder de la palabra, mente de investigación", "pensamientos obsesivos"),
    ("Cambios profundos en la familia: la persona repiensa la historia familiar.",
     "raíces familiares fuertes, fuerza para cambiar los patrones familiares", "secretos de familia, luchas de "
     "poder en casa"),
    ("Pasión en la creatividad y en el amor: la persona se entrega por completo.",
     "poder creativo, pasión", "celos, extremos"),
    ("El trabajo necesita profundidad: la persona puede transformar los métodos y las condiciones de trabajo.",
     "el poder de mejorar", "obsesión por el trabajo"),
    ("La pareja es profunda e intensa: las relaciones cambian a la persona.",
     "entrega, el poder de la intimidad", "rivalidad con la pareja, intentos de controlarse mutuamente"),
    ("La persona sabe atravesar las crisis y salir más fuerte.",
     "fuerza psicológica, capacidad de renacer", "tendencia a los extremos"),
    ("Las convicciones son profundas: la persona busca la verdad y está lista para cambiar sus ideas.",
     "convicciones fuertes, una búsqueda profunda", "fanatismo"),
    ("La carrera está ligada al poder y a la influencia: la persona quiere cambiar el mundo.",
     "influencia, ambición", "luchas de poder"),
    ("Las comunidades cambian a la persona, y ella cambia a las comunidades.",
     "fuerza en un grupo, influencia en los asuntos comunes", "luchas por la influencia dentro del grupo"),
    ("Profundidad oculta: la persona tiene una intuición fuerte y trabaja con lo secreto.",
     "profundidad psicológica, fuerza en la soledad", "miedos ocultos"),
])

HOUSE_IN_SIGN[1] = _house_signs([
    ("La persona recibe lo nuevo de frente y rápido, como a la carrera. Primera impresión: energía, valentía y "
     "ganas de actuar.",
     "La prisa y la franqueza son a la vez una fuerza y una trampa; la paciencia hay que aprenderla."),
    ("La persona se acerca a lo nuevo despacio, tanteando primero el terreno. Primera impresión: calma, "
     "fiabilidad y una serenidad agradable.",
     "Los cambios no llegan con facilidad, pero lo que se empieza se termina."),
    ("La persona hace amistades con facilidad, a través de la conversación y las preguntas. Primera impresión: "
     "viveza, curiosidad y un aire juvenil a cualquier edad.",
     "Muchos intereses a la vez; importa elegir en qué poner la energía."),
    ("La persona primero observa y se abre solo después. Primera impresión: suavidad, atención y cautela.",
     "El humor influye mucho en el aspecto y en la conducta; sentirse a salvo va primero."),
    ("La persona hace una entrada, con calidez y dignidad. Primera impresión: brillo, generosidad y una confianza "
     "natural.",
     "La necesidad de reconocimiento es fuerte, por eso la crítica duele."),
    ("La persona se acerca a lo nuevo con orden, fijándose en los detalles. Primera impresión: modestia, pulcritud "
     "y disposición a ayudar.",
     "Tendencia a la autocrítica y a preocuparse por las cosas pequeñas."),
    ("La persona se acerca a lo nuevo con tacto, mirando a los demás. Primera impresión: amabilidad, tacto y buen "
     "gusto.",
     "Cuesta decidir a solas y decir «no»."),
    ("La persona guarda distancia hasta sentir que puede confiar. Primera impresión: reserva, una mirada intensa y "
     "profundidad interior.",
     "Todo o nada: la persona nota lo oculto y no soporta el fingimiento."),
    ("La persona se acerca a lo nuevo con apertura y esperanza. Primera impresión: alegría, franqueza y amor por "
     "los espacios abiertos.",
     "La franqueza puede herir; la libertad y una meta en el horizonte son imprescindibles."),
    ("La persona se acerca a lo nuevo con seriedad y cuidado. Primera impresión: compostura, reserva y fiabilidad.",
     "La responsabilidad llega pronto, y la soltura llega con los años."),
    ("La persona se acerca a lo nuevo a su manera, no según las reglas. Primera impresión: amabilidad, "
     "independencia y un toque de lo poco común.",
     "Valora la libertad y la amistad, pero tarda en abrirse emocionalmente."),
    ("La persona se acerca a lo nuevo con suavidad, sintonizando con el ambiente. Primera impresión: "
     "sensibilidad, aire soñador y apertura.",
     "Absorbe con facilidad el ánimo de los demás, por eso necesita límites claros."),
])

HOUSE_IN_SIGN[2] = _house_signs([
    ("El dinero se gana con iniciativa y decisiones rápidas. A la persona le gusta conseguir recursos por su "
     "cuenta.",
     "Gana rápido y gasta igual de rápido."),
    ("El dinero se acumula despacio y con seguridad. La persona valora las cosas de calidad y un ingreso estable.",
     "La estabilidad económica es la principal fuente de tranquilidad."),
    ("Los ingresos pueden llegar de varias fuentes: la palabra, el comercio, la intermediación.",
     "Varias fuentes de ingresos son mejor que una."),
    ("El dinero está ligado al hogar y a la familia. La persona ahorra para sentirse a salvo.",
     "Algo guardado para los días difíciles tranquiliza más que cualquier palabra."),
    ("El dinero llega a través de la creatividad y la expresión personal. A la persona le gusta gastar con "
     "generosidad.",
     "La generosidad es a la vez una alegría y una trampa para el bolsillo."),
    ("El dinero se gana con trabajo cuidadoso y habilidades útiles. La persona lleva la cuenta de sus gastos.",
     "Las habilidades prácticas valen más que la suerte."),
    ("El dinero está ligado a la colaboración y a la belleza. La persona gana trabajando con otros.",
     "Los proyectos conjuntos a menudo rinden más que ir por libre."),
    ("El dinero está ligado a los cambios profundos y a los recursos compartidos. La persona sabe rehacer su "
     "patrimonio.",
     "Las crisis económicas enseñan fuerza y cautela."),
    ("El dinero llega con el estudio, los viajes y las oportunidades amplias. La persona mira la prosperidad con "
     "optimismo.",
     "La fe en la suerte ayuda cuando hay un plan al lado."),
    ("El dinero se construye despacio, con disciplina y planes a largo plazo.",
     "El patrimonio crece con los años."),
    ("El dinero llega por caminos poco convencionales: la tecnología, las comunidades, las ideas nuevas.",
     "Las fuentes de ingresos poco comunes funcionan mejor que las habituales."),
    ("La relación con el dinero es intuitiva y no siempre clara. La persona es generosa con los demás.",
     "Unas cuentas claras ayudan a conservar lo ganado."),
])

HOUSE_IN_SIGN[3] = _house_signs([
    ("El pensamiento es rápido y directo. La persona habla con franqueza y disfruta de una discusión animada.",
     "Primero habla y luego piensa, y vale la pena aprender a cambiarlo."),
    ("El pensamiento es pausado y práctico. La persona estudia a fondo y habla con cuidado.",
     "Lo aprendido se queda mucho tiempo."),
    ("El pensamiento es vivo y curioso. La persona aprende con facilidad y habla mucho.",
     "La curiosidad por todo es una fuerza y, a la vez, una fuente de dispersión."),
    ("El pensamiento está ligado a los sentimientos. La persona recuerda cómo se sintieron las conversaciones y es "
     "cercana a su familia.",
     "Las palabras se toman muy a pecho."),
    ("El pensamiento es creativo y seguro. La persona habla con viveza y le gusta que la escuchen.",
     "Sabe captar a un público con una historia."),
    ("El pensamiento es analítico y preciso. La persona nota los detalles y le gusta el orden en sus ideas.",
     "Las palabras precisas valen más que las bonitas."),
    ("El pensamiento es diplomático. La persona sabe escuchar y busca el acuerdo al conversar.",
     "Encuentra acuerdos con facilidad, pero tarda en decidir."),
    ("El pensamiento es penetrante. La persona habla poco pero va al grano y busca lo oculto.",
     "Las palabras tienen peso y poder."),
    ("El pensamiento es amplio. A la persona la atraen las grandes ideas, los idiomas y los viajes.",
     "Ve el cuadro completo, pero puede pasar por alto los detalles."),
    ("El pensamiento es serio y estructurado. La persona va al grano y piensa a largo plazo.",
     "El conocimiento se gana con constancia."),
    ("El pensamiento es original. La persona ve soluciones poco convencionales y le encantan las ideas nuevas.",
     "Las ideas se adelantan a su tiempo."),
    ("El pensamiento es imaginativo e intuitivo. La persona siente más de lo que puede poner en palabras.",
     "La imaginación es más fuerte que la lógica."),
])

HOUSE_IN_SIGN[4] = _house_signs([
    ("El hogar es un lugar de acción y energía. En la familia pasan muchas cosas, y la persona quiere "
     "independencia desde pronto.",
     "En casa hace falta espacio para las decisiones propias."),
    ("El hogar es una fortaleza de comodidad y estabilidad. La persona valora un ambiente acogedor y las "
     "tradiciones familiares.",
     "Un hogar acogedor es la principal fuente de fuerza."),
    ("El hogar es un lugar de conversación y movimiento. En la familia se habla mucho, y las mudanzas son "
     "probables.",
     "La casa cobra vida cuando está llena de libros y de visitas."),
    ("El hogar es el corazón de la vida. La persona tiene un lazo muy fuerte con la familia y sus raíces.",
     "La familia y el hogar dan el apoyo más profundo."),
    ("El hogar es un escenario para la alegría y la hospitalidad. La persona quiere que su casa sea bonita.",
     "Orgullo por la familia y un hogar cálido."),
    ("El hogar es un lugar de orden. La persona cuida la casa y valora la limpieza y la organización.",
     "Orden en casa es orden en la cabeza."),
    ("El hogar es un lugar de armonía. La persona quiere paz en la familia y belleza en la casa.",
     "Las discusiones en casa se llevan mal."),
    ("El hogar es un lugar de sentimientos profundos. La familia puede tener sus secretos y emociones fuertes.",
     "La historia de la familia necesita comprenderse."),
    ("El hogar está abierto al mundo. La persona puede vivir lejos de donde nació.",
     "Cualquier lugar con libertad puede volverse hogar."),
    ("El hogar es un lugar de deber. La persona se siente responsable de la familia desde pronto.",
     "Un hogar propio se construye con constancia y para largo."),
    ("El hogar es poco común. La persona valora la libertad dentro de la familia y una vida doméstica poco "
     "convencional.",
     "Una familia de personas afines puede ser más cercana que la de sangre."),
    ("El hogar es un lugar de sueños. La persona idealiza a la familia o busca el hogar perfecto.",
     "El hogar debe ser un puerto tranquilo para el alma."),
])

HOUSE_IN_SIGN[5] = _house_signs([
    ("La alegría está en la acción rápida, la competencia y la aventura. La persona se enamora a primera vista.",
     "La emoción inspira, pero necesita límites."),
    ("La alegría está en los placeres sencillos: la buena comida, la naturaleza, el arte.",
     "La creatividad es lenta, pero segura."),
    ("La alegría está en las palabras, los juegos y la conversación. A la persona le encantan el coqueteo y el "
     "ingenio.",
     "Los juegos de la mente dan más placer que los físicos."),
    ("La alegría está en la comodidad y el cuidado. La persona vive la creatividad a través de la familia y los "
     "niños.",
     "Los niños y los seres queridos son la principal fuente de alegría."),
    ("La alegría está en la creatividad y el reconocimiento. A la persona le encantan las fiestas, el escenario y "
     "el romance.",
     "La fuerza creativa es vibrante y generosa."),
    ("La alegría está en la creatividad útil y el oficio. A la persona le encanta perfeccionar las cosas.",
     "Un pasatiempo puede volverse profesión."),
    ("La alegría está en la belleza, el arte y el romance. A la persona le encantan las citas bonitas.",
     "La creatividad se abre en la colaboración."),
    ("La alegría está en las experiencias profundas. El amor es apasionado, y la creatividad va a fondo.",
     "Las pasiones absorben por completo."),
    ("La alegría está en los viajes y la aventura. A la persona le encantan el deporte y las experiencias nuevas.",
     "La libertad importa más que dedicarse a un solo pasatiempo."),
    ("La alegría está en los logros. La persona crea con seriedad y paso a paso.",
     "Disfrutar es algo que hay que aprender."),
    ("La alegría está en lo poco común. A la persona le encantan las ideas nuevas y el trabajo creativo original.",
     "El amor empieza como amistad."),
    ("La alegría está en los sueños y el arte. La persona es romántica y tiene talento creativo.",
     "La imaginación es la principal fuente de inspiración."),
])

HOUSE_IN_SIGN[6] = _house_signs([
    ("El trabajo es rápido y enérgico. A la persona le gusta actuar más que esperar.",
     "El cuerpo necesita movimiento, o la tensión se acumula."),
    ("El trabajo es pausado y fiable. A la persona le gusta un ritmo estable.",
     "Una rutina y una buena alimentación son la base de la salud."),
    ("El trabajo es variado. A la persona le gusta llevar varias tareas a la vez y hablar con la gente.",
     "El sistema nervioso necesita descansos de la información."),
    ("El trabajo es cálido y atento. A la persona le importa el ambiente entre compañeros.",
     "Las emociones influyen pronto en cómo se siente el cuerpo."),
    ("El trabajo es creativo. La persona quiere que su trabajo se valore.",
     "El reconocimiento le da todavía más ganas de trabajar."),
    ("El trabajo es minucioso y preciso. A la persona le encantan el orden y ser útil.",
     "El perfeccionismo trae a la vez maestría y agotamiento."),
    ("El trabajo se hace en colaboración. A la persona le importa la armonía con los compañeros.",
     "Un lugar de trabajo bonito aumenta la productividad."),
    ("El trabajo es profundo y concentrado. La persona puede cambiar la manera de trabajar.",
     "La salud agradece aprender a soltar la tensión."),
    ("El trabajo necesita perspectivas y sentido. A la persona no le gusta la rutina.",
     "Un trabajo aburrido agota más rápido que uno difícil."),
    ("El trabajo es disciplinado. La persona es responsable y tiene aguante.",
     "El descanso hay que planificarlo, igual que el trabajo."),
    ("El trabajo es poco convencional. La persona necesita un horario flexible.",
     "La tecnología nueva facilita el trabajo."),
    ("El trabajo consiste en ayudar. La persona es sensible al ambiente que la rodea.",
     "Vale la pena proteger el límite entre el trabajo y el descanso."),
])

HOUSE_IN_SIGN[7] = _house_signs([
    ("La valentía atrae a la pareja. Las relaciones son enérgicas, con discusiones y pasión.",
     "La pareja es a la vez rival de igual a igual y aliada."),
    ("La pareja es estable y tranquila. La persona busca lealtad y estabilidad.",
     "Se valoran más las relaciones largas que las deslumbrantes."),
    ("La pareja es viva y conversadora. La persona necesita alguien con quien hablar.",
     "Sin temas en común, una relación se apaga."),
    ("La pareja es protectora. La persona busca calidez familiar en la relación.",
     "La pareja se vuelve familia."),
    ("La pareja es vibrante. La persona busca a alguien que le despierte orgullo.",
     "Una relación necesita generosidad por ambas partes."),
    ("La pareja es práctica. La persona valora la fiabilidad y el cuidado demostrado con hechos.",
     "Conviene suavizar la crítica con calidez."),
    ("La pareja es armoniosa. La persona sabe vivir en pareja y busca la igualdad.",
     "Las relaciones son su elemento natural."),
    ("La pareja es profunda y apasionada. Las relaciones cambian a la persona.",
     "La confianza es la principal prueba de la pareja."),
    ("La pareja es libre. A la persona la atraen gente de otras culturas y con otras ideas.",
     "La libertad en la pareja importa más que el control."),
    ("La pareja es algo serio. La persona elige despacio y para largo.",
     "Las relaciones se fortalecen con los años."),
    ("La pareja es poco convencional. La persona necesita libertad y amistad en la relación.",
     "La pareja tiene que ser también una amistad."),
    ("La pareja se idealiza. La persona busca un vínculo espiritual.",
     "Importa ver a la pareja como alguien real, no como un ideal."),
])

HOUSE_IN_SIGN[8] = _house_signs([
    ("Las crisis pasan rápido y con decisión. La persona actúa cuando hace falta un cambio.",
     "El cambio empieza con un paso decidido."),
    ("El cambio llega despacio. A la persona le cuesta soltar lo viejo.",
     "Los recursos compartidos necesitan acuerdos sólidos."),
    ("Las crisis se procesan con palabras. A la persona le encanta explorar los misterios.",
     "Hablar ayuda a atravesar los momentos difíciles."),
    ("Los sentimientos profundos están ligados a la familia. La persona vive las pérdidas con mucha intensidad.",
     "La historia familiar marca cómo se viven las crisis."),
    ("Las crisis despiertan el orgullo y la fuerza. La persona vuelve a la vida con estilo.",
     "La fuerza está en saber pedir ayuda."),
    ("Las crisis se superan con orden y análisis. La persona estudia el problema con cuidado.",
     "Los pasos prácticos ayudan en los momentos más duros."),
    ("Los cambios profundos llegan a través de la pareja. Los recursos compartidos están ligados a la relación.",
     "Los acuerdos honestos protegen la intimidad."),
    ("La intuición es profunda y la fuerza de renovación es grande: la persona no teme los temas oscuros.",
     "Las crisis la hacen más fuerte."),
    ("Las crisis se entienden a través de la fe y la filosofía. La persona ve sentido en los cambios.",
     "El optimismo ayuda en los tiempos más duros."),
    ("Las crisis se superan con disciplina. La persona se toma en serio las finanzas compartidas.",
     "El cambio necesita tiempo y paciencia."),
    ("El cambio llega de forma inesperada. La persona se adapta rápido.",
     "Las crisis repentinas abren oportunidades nuevas."),
    ("Los sentimientos profundos son difusos. La persona intuye lo oculto.",
     "Los límites en la intimidad protegen de los desengaños."),
])

HOUSE_IN_SIGN[9] = _house_signs([
    ("Las ideas son audaces. A la persona le encanta la aventura y defiende su verdad.",
     "Los viajes son la mejor escuela."),
    ("Las ideas son prácticas. La persona aprende despacio, pero a fondo.", "La fe se construye con la "
     "experiencia."),
    ("Las ideas son variadas. A la persona le encantan los idiomas y los conocimientos nuevos.",
     "Muchas escuelas de pensamiento son mejor que una."),
    ("Las ideas están ligadas a la tradición familiar. Los viajes llevan de vuelta a las raíces.",
     "La sabiduría está en la experiencia de la familia."),
    ("Las ideas son vibrantes y seguras. A la persona le encanta enseñar e inspirar.",
     "Enseñar es un don natural."),
    ("Las ideas son analíticas. La persona valora el conocimiento preciso y una filosofía práctica.",
     "Los estudios superiores sirven cuando tienen una salida práctica."),
    ("Las ideas son equilibradas. La persona valora la justicia y el arte.",
     "Los viajes en pareja son los que más aportan."),
    ("Las ideas son profundas. La persona busca la verdad oculta.",
     "Las convicciones cambian con la experiencia de las crisis."),
    ("Las ideas son amplias y optimistas. A la persona le encantan los viajes y el estudio.",
     "El mundo es una escuela sin fin."),
    ("Las ideas son conservadoras y sólidas. La persona se toma en serio la educación.",
     "La sabiduría llega con los años."),
    ("Las ideas son avanzadas. A la persona le interesan la ciencia y las ideas nuevas.",
     "Pensar con independencia es el valor más importante."),
    ("Las ideas son espirituales. La persona busca sentido en el arte y en la fe.",
     "La intuición lleva más lejos que la lógica."),
])

HOUSE_IN_SIGN[10] = _house_signs([
    ("Una carrera a través del liderazgo y la valentía. La persona quiere ir por delante.",
     "Un negocio propio le sienta mejor que rendir cuentas a otros."),
    ("La carrera se construye despacio y con seguridad. La persona valora la estabilidad.",
     "La reputación es como un capital que crece con los años."),
    ("Una carrera a través de la palabra y la comunicación. La persona puede tener varias profesiones.",
     "La variedad ayuda a la carrera."),
    ("La carrera está ligada al cuidado. La persona puede trabajar con gente o desde casa.",
     "El trabajo debe dar una sensación de seguridad emocional."),
    ("Una carrera brillante. La persona busca reconocimiento y liderazgo.",
     "Estar a la vista del público la inspira."),
    ("Una carrera a través de la habilidad y la utilidad. A la persona se la conoce por su minuciosidad.",
     "La profesionalidad es su principal capital."),
    ("Una carrera a través de la cooperación y la diplomacia. La persona logra cosas junto con otros.",
     "Las alianzas abren puertas."),
    ("Una carrera profunda y poderosa. La persona busca influencia.",
     "La carrera cambia a través de las crisis."),
    ("Una carrera con perspectivas. A la persona la atraen la educación, los viajes y los asuntos "
     "internacionales.",
     "Los horizontes amplios son el camino al éxito."),
    ("La carrera es la meta principal. La persona es ambiciosa y llega a lo más alto con constancia.",
     "El éxito llega más tarde, pero dura."),
    ("Una carrera poco convencional. La persona tiene éxito gracias a las ideas nuevas.",
     "El camino propio importa más que el tradicional."),
    ("La carrera está ligada al arte o a la ayuda a otros. La meta puede cambiar.",
     "La vocación importa más que el estatus."),
])

HOUSE_IN_SIGN[11] = _house_signs([
    ("Los amigos son enérgicos y activos. A la persona le gusta liderar el grupo.",
     "Las metas compartidas inspiran a actuar."),
    ("Los amigos son fiables y probados. La persona valora las amistades estables.",
     "Pocos amigos, pero para toda la vida."),
    ("Los amigos son muy variados. La persona hace contactos con facilidad.",
     "Una red de contactos es su principal recurso."),
    ("Los amigos son como de la familia. La persona valora una cercanía cálida en su círculo.",
     "Los amigos se vuelven familia."),
    ("Los amigos son llamativos. A la persona le encanta ser el alma de la fiesta.",
     "La generosidad en la amistad vuelve."),
    ("Los amigos son útiles y fiables. La persona ayuda a sus amigos de forma práctica.",
     "Amistad a través de una causa común."),
    ("Las amistades son armoniosas. La persona valora las relaciones iguales y pacíficas.",
     "La amistad necesita equilibrio."),
    ("Pocos amigos, pero profundos. La persona elige a sus amistades con cuidado.",
     "En la amistad lo que más importa es la confianza."),
    ("Los amigos vienen de culturas distintas. A la persona le encanta un círculo amplio de personas afines.",
     "La amistad amplía los horizontes."),
    ("Los amigos son serios y a menudo mayores. La persona valora la fiabilidad.",
     "La amistad se construye con los años."),
    ("Los amigos son personas afines. La persona se siente en su elemento en las comunidades.",
     "Los ideales compartidos unen."),
    ("Los amigos son atentos. La persona idealiza la amistad y está dispuesta a ayudar.",
     "Importa ver a los amigos tal como son."),
])

HOUSE_IN_SIGN[12] = _house_signs([
    ("La energía y el enojo a menudo quedan ocultos: la persona actúa en silencio y no siempre muestra lo que "
     "quiere.",
     "La actividad física ayuda a soltar la tensión."),
    ("Detrás de la calma hay una necesidad de seguridad: la persona se recupera en lugares tranquilos y en la "
     "naturaleza.",
     "La paz está en los placeres sencillos disfrutados a solas."),
    ("Muchos pensamientos quedan sin decir: la persona piensa mucho a solas.",
     "Escribir ayuda a ordenar las ideas."),
    ("Los sentimientos a menudo quedan ocultos: la persona se recupera en casa, en silencio.",
     "Los recuerdos familiares tienen un gran poder."),
    ("La creatividad puede quedar oculta: la persona crea para sí, sin necesidad de reconocimiento.",
     "El orgullo a veces impide pedir ayuda."),
    ("La ansiedad a menudo queda oculta: la persona se recupera con orden y tareas útiles.",
     "Cuidar el cuerpo calma el alma."),
    ("Lo que siente por la gente a menudo queda sin decir: la persona se recupera con armonía y belleza.",
     "El silencio y las cosas bonitas devuelven la fuerza."),
    ("La intuición es profunda: la persona tiene un mundo interior fuerte y reservado.",
     "Trabajar con la psicología ayuda."),
    ("La fe vive por dentro: la persona busca sentido en la soledad.",
     "La búsqueda espiritual devuelve la fuerza."),
    ("Los miedos a menudo quedan ocultos: la persona se siente responsable incluso a solas.",
     "Importa darse permiso para descansar."),
    ("El deseo de libertad está oculto: la persona se recupera cuando tiene espacio.",
     "Las ideas repentinas llegan en el silencio."),
    ("La compasión es profunda: la persona está en sintonía fina con el mundo y con el dolor ajeno.",
     "La soledad es una fuente natural de fuerza."),
])
