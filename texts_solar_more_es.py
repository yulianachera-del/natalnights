"""Revolución solar: más circunstancias y conclusiones en cada punto, en español (28.12.2026) — los textos de
texts_solar_more.py que muestra la lectura en español, con las mismas claves y la misma forma.

Las circunstancias adicionales (solo en «Completo» y en el PDF, EXTRA_MODE) — al final del archivo: los aspectos del
planeta dentro de la revolución solar, el movimiento retrógrado, las casas que rige en la revolución solar, el regente
del MC, otros puntos de la revolución solar al mismo punto natal, los planetas que comparten casa con el Sol o la
Luna. Los vínculos natales de un punto y las casas que rige en la carta natal vienen de texts_links_es (compartido con
los tránsitos; las mismas claves que las tablas ucranianas de la revolución solar).
"""

# --- un planeta de la revolución solar en una casa: «En la revolución solar, Saturno está en la casa 2, así que…» ----
SOURCE = "En la revolución solar, {planet} está en la casa {h}, así que este año {text}."
SOURCE_AGAIN = "{planet} de la revolución solar, que está en la casa {h}, está al mismo tiempo"
SOURCE_AGAIN_ANGLE = {"Ascendant": "El Ascendente de la revolución solar está al mismo tiempo",
                      "Medium_Coeli": "El MC de la revolución solar está al mismo tiempo"}
SOURCE_TEXT = {
    "Moon": {
        1: "tu ánimo se nota más hacia afuera, y te cuesta más posponer tus necesidades",
        2: "tu paz interior depende más de tener algo de dinero ahorrado",
        3: "quieres hablar las cosas más a menudo, y lo que oyes influye más en tu ánimo",
        4: "necesitas especialmente un hogar acogedor donde puedas relajarte",
        5: "necesitas más alegría, ternura y cosas que alimenten el alma",
        6: "cómo te sientes depende bastante del sueño, la rutina y la cantidad de tareas de cada día",
        7: "tu ánimo depende más de cómo van las cosas con alguien cercano",
        8: "te cuesta más guardar por dentro los sentimientos hondos, y necesitas a alguien en quien confiar",
        9: "te recuperas con más facilidad cuando tienes por delante un viaje, conocimientos nuevos o una meta "
           "interesante",
        10: "lo que pasa en el trabajo toca más tus sentimientos, y te importa que lo que haces te importe",
        11: "necesitas amigos con quienes sientas calidez y frente a quienes no tengas que fingir",
        12: "necesitas más tiempo a solas para entender tus propios sentimientos",
    },
    "Mercury": {
        1: "hablas más por ti y tomas decisiones más rápido",
        2: "piensas más a menudo en ingresos y gastos y buscas mejores formas de manejarlos",
        3: "te esperan más conversaciones, mensajes y aprendizaje, y la información necesita orden",
        4: "en casa hay más conversaciones y decisiones: sobre lo cotidiano, la vivienda o los planes familiares",
        5: "las ideas se convierten con más facilidad en creatividad, juego o conversación ingeniosa",
        6: "tu trabajo se llena de detalles, listas y tareas que piden atención",
        7: "en una relación o al trabajar con alguien mucho depende de lo claro que se pongan de acuerdo",
        8: "tendrás que entender algo complicado: cuentas compartidas, documentos o temas de los que cuesta hablar",
        9: "te atraen los grandes temas, los idiomas extranjeros, el estudio o planificar un viaje",
        10: "en tu profesión importan la escritura, la negociación y la capacidad de explicar tu punto de vista",
        11: "las ideas útiles y las noticias llegan más a menudo de amigos y colegas",
        12: "tus pensamientos necesitan silencio: lo importante se entiende mejor a solas que en una conversación",
    },
    "Venus": {
        1: "quieres que te guste lo que ves en el espejo, renovar tu estilo y tener más calidez con la gente",
        2: "quieres cosas bonitas a tu alrededor, e importa saber qué gastos te hacen feliz de verdad",
        3: "las conversaciones agradables y los conocidos nuevos pueden volverse una parte importante del año",
        4: "quieres embellecer tu casa y pasar más tiempo con las personas que quieres",
        5: "necesitas especialmente amor, creatividad y placeres sencillos",
        6: "quieres que tu trabajo diario sea más agradable y que el trato con tus colegas tenga más calidez",
        7: "importa especialmente que en una pareja o una alianza haya calidez y que ambas partes se sientan en "
           "igualdad",
        8: "en la intimidad importan la confianza y la honestidad, también en las conversaciones sobre el dinero "
           "compartido",
        9: "te atraen los viajes, el arte de otros países y las personas con experiencias distintas",
        10: "la buena disposición, el gusto o la facilidad para llevarte bien con la gente pueden ayudarte en el "
            "trabajo",
        11: "la calidez, la alegría y los conocidos interesantes llegan más a menudo a través de los amigos",
        12: "los sentimientos tiernos pueden quedar ocultos, y la belleza se siente mejor en el silencio",
    },
    "Mars": {
        1: "actúas con más valentía, y también te irritas más rápido que de costumbre",
        2: "buscas formas de ganar más con energía, y también puedes gastar dinero por impulso",
        3: "hablas más directo, te mueves más y te enredas con más facilidad en discusiones",
        4: "en casa se acumula energía: puede ir a una remodelación, y si no, se va en discusiones",
        5: "te atraen el deporte, la competencia, la creatividad audaz y los sentimientos apasionados",
        6: "trabajas mucho y asumes cosas difíciles, y tendrás que planificar el descanso a propósito",
        7: "en una relación o al trabajar con alguien hay más iniciativa, y también más desacuerdos abiertos",
        8: "tienes ganas de encarar con decisión las deudas, el dinero compartido o miedos antiguos",
        9: "quieres viajar, estudiar y defender aquello en lo que crees",
        10: "persigues tus metas profesionales con más insistencia, y también reaccionas con más dureza a la "
            "presión de arriba",
        11: "empiezas proyectos compartidos más a menudo y puedes discutir sobre cómo llevarlos",
        12: "mucha energía se va a lo oculto: preocupaciones interiores, recuperación o un trabajo que nadie ve",
    },
    "Jupiter": {
        1: "te resulta más fácil creer en ti y probar lo que antes no te animabas a hacer",
        2: "pueden aparecer nuevas formas de ganar, aunque también tendrás ganas de gastar con más generosidad",
        3: "un curso o un conocido interesante puede abrirte nuevas oportunidades",
        4: "tu casa puede volverse más amplia o más acogedora, y tu familia puede darte más apoyo",
        5: "puede haber más alegría, creatividad y amor si les haces tiempo",
        6: "tu jornada puede volverse más cómoda, y también pueden acumularse tareas nuevas",
        7: "otra persona, un cliente o un conocido nuevo puede ayudarte a ver oportunidades más grandes",
        8: "puede ser más fácil ponerse de acuerdo sobre el dinero compartido, un préstamo o el apoyo mutuo",
        9: "el estudio, los viajes o una nueva comprensión de la vida pueden darte un fuerte impulso para crecer",
        10: "tu trabajo se nota con más facilidad, y vale la pena tener preparación para un papel o un proyecto nuevo",
        11: "los amigos y la gente afín pueden ayudarte a dar vida a una idea más grande",
        12: "el silencio, el descanso y la ayuda a otros pueden devolverte la fe en algo mejor",
    },
    "Saturn": {
        1: "te exiges más, e importa distinguir la disciplina útil de la autocrítica",
        2: "el dinero necesita un plan: importa saber cuánto ganas, gastas y ahorras",
        3: "el estudio, los documentos y las conversaciones importantes piden precisión y paciencia",
        4: "el hogar o la familia necesitan más de tu tiempo, de tu energía o de acuerdos claros",
        5: "la creatividad, el amor o la relación con los niños necesitan tiempo regular, no solo inspiración",
        6: "el trabajo y la salud necesitan una rutina estable, y la sobrecarga se nota antes",
        7: "en una relación o al trabajar con alguien hace falta decidir con honestidad de qué se encarga cada quien",
        8: "el dinero compartido, las deudas o los temas de confianza necesitan reglas claras",
        9: "el estudio o un viaje largo piden una preparación seria y tiempo",
        10: "puedes tener más responsabilidad en el trabajo, y los resultados son más fáciles de sostener",
        11: "eliges con más cuidado qué amigos y qué proyectos merecen tu tiempo",
        12: "es momento de cerrar asuntos viejos y no cargar a solas con cada preocupación",
    },
}

PAIR_REL = {"soft": "en armonía con", "conj": "justo al lado de", "hard": "en tensión con"}
INST = {"Sun": "el Sol", "Moon": "la Luna", "Mercury": "Mercurio", "Venus": "Venus", "Mars": "Marte",
        "Jupiter": "Júpiter", "Saturn": "Saturno", "Uranus": "Urano", "Neptune": "Neptuno",
        "Pluto": "Plutón", "Ascendant": "el Ascendente", "Medium_Coeli": "el MC"}

# --- el cierre: qué significa en la práctica -------------------------------------------------------------------------
# Según el planeta de la revolución solar y su casa: (apoyo o conjunción, tensión).
PRACTICE = {
    "Moon": {
        1: ("En la práctica, puedes notar antes qué te falta y decirlo antes de que llegue el cansancio.",
            "En la práctica, la gente puede percibir tu ánimo antes de que lo expliques, así que conviene decirlo "
            "sin rodeos."),
        2: ("En la práctica, hasta un pequeño colchón de dinero puede darte bastante más paz.",
            "En la práctica, las ganas de comprar algo pueden venir del cansancio o la preocupación, no de una "
            "necesidad."),
        3: ("En la práctica, una conversación sincera puede darte más que varios días de dar vueltas a las cosas.",
            "En la práctica, un mensaje corto puede herirte solo porque en él no se oye el tono de voz."),
        4: ("En la práctica, una noche tranquila en casa puede recuperarte mejor que un fin de semana agitado.",
            "En la práctica, una discusión en casa puede empezar por una tontería cuando en realidad necesitas "
            "descanso."),
        5: ("En la práctica, una alegría sencilla —un juego, una cita o un pasatiempo— puede devolverte la "
            "energía enseguida.",
            "En la práctica, puedes esperar palabras cálidas y no ver que la gente muestra su cariño con hechos."),
        6: ("En la práctica, dormir bien y una agenda cómoda pueden mejorar tu ánimo más rápido de lo que crees.",
            "En la práctica, el mal humor puede ser una señal de que tu día tiene muy pocas pausas."),
        7: ("En la práctica, un simple «¿cómo estás?» entre tú y alguien cercano puede fortalecer la relación.",
            "En la práctica, alguien cercano puede no saber qué te preocupa hasta que se lo cuentes."),
        8: ("En la práctica, una conversación honesta con una persona de confianza puede aliviar lo que hace "
            "tiempo guardas.",
            "En la práctica, los celos o el miedo pueden señalar una falta de seguridad más que algo que hizo la otra "
            "persona."),
        9: ("En la práctica, hasta un viaje corto o un tema nuevo de estudio puede refrescar tus sentimientos.",
            "En la práctica, las ganas de dejarlo todo e irte pueden significar que simplemente necesitas un "
            "descanso común."),
        10: ("En la práctica, puede quedarte claro qué trabajo te da energía y cuál solo te la quita.",
             "En la práctica, la crítica en el trabajo puede dolerte más, así que conviene pensarla después de "
             "descansar."),
        11: ("En la práctica, ver a los amigos puede darte un apoyo que no te animabas a pedir.",
             "En la práctica, el silencio de los amigos no siempre significa indiferencia: a veces conviene escribir "
             "primero."),
        12: ("En la práctica, una hora de silencio puede ayudarte a entender qué sientes exactamente.",
             "En la práctica, la tristeza puede crecer en soledad si no se la cuentas a nadie."),
    },
    "Mercury": {
        1: ("En la práctica, te resulta más fácil explicar de forma breve y directa lo que quieres.",
            "En la práctica, tu primer pensamiento puede salir más brusco de lo que querías, así que conviene "
            "aclararlo."),
        2: ("En la práctica, una tabla sencilla de ingresos y gastos puede mostrarte de dónde sacar dinero extra.",
            "En la práctica, un detalle pasado por alto en una factura puede costar más que unos minutos de "
            "revisión."),
        3: ("En la práctica, una pregunta o un mensaje a tiempo puede poner en marcha un asunto estancado.",
            "En la práctica, ambas partes pueden usar las mismas palabras y entender cosas distintas."),
        4: ("En la práctica, un asunto de la casa se resuelve más fácil si anotas quién hace qué y cuándo.",
            "En la práctica, en tu familia pueden discutir no por el asunto en sí, sino por no sentirse "
            "escuchados."),
        5: ("En la práctica, una idea que parecía solo una broma puede convertirse en un buen plan creativo.",
            "En la práctica, una broma puede sonar hiriente si la otra persona no tiene ganas de reír en ese "
            "momento."),
        6: ("En la práctica, una lista corta de tareas puede liberarte más tiempo que una hora extra de trabajo.",
            "En la práctica, los errores pueden venir de la prisa, no de que no puedas con la tarea."),
        7: ("En la práctica, unas expectativas dichas con claridad pueden evitar muchos malentendidos en una "
            "relación.",
            "En la práctica, un acuerdo puede parecer evidente solo para una de las dos partes."),
        8: ("En la práctica, una conversación difícil puede resultar más fácil si primero reúnes los hechos.",
            "En la práctica, la sospecha crece cuando falta información, así que una pregunta directa ayuda más que "
            "adivinar."),
        9: ("En la práctica, un curso bien elegido puede darte más que varios al azar.",
            "En la práctica, una discusión sobre ideas puede seguir solo porque cada quien entiende la palabra clave "
            "de otra manera."),
        10: ("En la práctica, un buen informe de tu trabajo puede abrirte oportunidades nuevas.",
             "En la práctica, una tarea de trabajo poco clara puede llevarse más energía que el trabajo en sí."),
        11: ("En la práctica, un consejo útil puede venir de alguien con quien hablas poco.",
             "En la práctica, un plan compartido puede no funcionar solo porque cada quien lo entendió a su manera."),
        12: ("En la práctica, la respuesta puede llegar cuando dejas de buscarla con tanto empeño.",
             "En la práctica, los pensamientos inquietantes antes de dormir parecen más serios que por la mañana."),
    },
    "Venus": {
        1: ("En la práctica, una pequeña renovación de tu estilo puede hacer más fácil el trato con la gente.",
            "En la práctica, las ganas de agradar a todos pueden cansarte más que un «no» honesto."),
        2: ("En la práctica, una cosa que de verdad necesitas puede alegrarte por más tiempo que varias compras al "
            "azar.",
            "En la práctica, una compra puede levantarte el ánimo un rato, pero no reemplaza el descanso ni la "
            "atención."),
        3: ("En la práctica, un mensaje cálido puede recuperar un vínculo que parecía perdido.",
            "En la práctica, un silencio cortés puede crear más malentendidos que la verdad dicha con calma."),
        4: ("En la práctica, unos cuantos cambios agradables en casa pueden hacer que en casa se comparta "
            "más tiempo.",
            "En la práctica, la calma aparente en casa todavía no significa que todos estén conformes con todo."),
        5: ("En la práctica, la alegría se nota más fácil si le liberas tiempo de antemano.",
            "En la práctica, alguien puede mostrar su amor de otra forma de la que esperas, aunque el sentimiento "
            "sea real."),
        6: ("En la práctica, un pequeño detalle agradable en tu jornada puede mejorar bastante tu ánimo.",
            "En la práctica, puedes hacer más que los demás esperando un agradecimiento que ni siquiera notan."),
        7: ("En la práctica, es más fácil entenderse si cada quien dice sin rodeos qué le hace sentir calidez.",
            "En la práctica, puede parecer que hay que elegir entre una relación y la libertad. A menudo basta con "
            "acordar cuánto tiempo pasar en compañía y cuánto por separado."),
        8: ("En la práctica, una conversación honesta sobre dinero puede fortalecer la confianza tanto como las "
            "palabras sobre sentimientos.",
            "En la práctica, una discusión por dinero puede esconder un tema de confianza o de respeto."),
        9: ("En la práctica, un lugar o una cultura nuevos pueden ayudarte a entender mejor tus propios gustos.",
            "En la práctica, las ideas distintas no tienen por qué impedir la cercanía si ambas partes respetan los "
            "límites."),
        10: ("En la práctica, una buena relación con la gente puede abrirte una oportunidad profesional antes que tu "
             "currículum.",
             "En la práctica, las ganas de caerle bien a todo el mundo pueden impedirte defender tus resultados."),
        11: ("En la práctica, un encuentro agradable en grupo puede convertirse poco a poco en un vínculo "
             "importante.",
             "En la práctica, las ganas de no disgustar a tus amigos pueden llevarte a aceptar demasiado."),
        12: ("En la práctica, la música, el arte o un paseo tranquilo pueden devolverte la sensación de alegría.",
             "En la práctica, un sentimiento oculto no desaparece, así que conviene decirte la verdad al menos a ti."),
    },
    "Mars": {
        1: ("En la práctica, un pequeño primer paso puede darte más valentía que una larga preparación.",
            "En la práctica, la irritación puede ser una señal de que necesitas movimiento o una pausa."),
        2: ("En la práctica, la insistencia puede ayudarte a conseguir un trabajo o un proyecto mejor pagado.",
            "En la práctica, una compra rápida puede darte un minuto de placer y un mes de gastos de más."),
        3: ("En la práctica, una conversación corta y directa puede resolver rápido un tema que llevas tiempo "
            "posponiendo.",
            "En la práctica, una respuesta apresurada puede crear un problema que antes no existía."),
        4: ("En la práctica, una tarea de casa hecha en conjunto puede acercar a tu familia más que una larga "
            "charla.",
            "En la práctica, una discusión en casa puede empezar por el cansancio que traes del trabajo."),
        5: ("En la práctica, el deporte o un pasatiempo activo pueden darle salida a tu energía y mejorar tu ánimo.",
            "En la práctica, el afán de competir puede empujarte a demostrarle algo a alguien que no lo pidió."),
        6: ("En la práctica, una tarea difícil se hace más fácil si la divides en tramos cortos de trabajo.",
            "En la práctica, el esfuerzo extra puede no acelerar el trabajo, sino solo agotarte."),
        7: ("En la práctica, actuar en conjunto puede mostrar la fuerza de un vínculo mejor que las promesas.",
            "En la práctica, puede parecer que la otra persona está en tu contra, cuando quizá solo defiende su "
            "propio plan."),
        8: ("En la práctica, la primera factura, la primera llamada o una pregunta honesta pueden achicar un miedo "
            "antiguo.",
            "En la práctica, las ganas de resolver rápido un tema de dinero pueden empujarte a condiciones poco "
            "favorables."),
        9: ("En la práctica, un viaje o un curso pueden empezar con una sola decisión audaz.",
            "En la práctica, convencer a otra persona puede ser imposible, y aun así puedes explicar con calma tu "
            "posición."),
        10: ("En la práctica, una propuesta que planteas con valentía puede darte una nueva oportunidad "
             "profesional.",
             "En la práctica, una reacción fuerte a un comentario puede señalar cansancio más que un error tuyo."),
        11: ("En la práctica, una idea compartida puede cobrar vida en cuanto alguien se decide a dar el primer "
             "paso.",
             "En la práctica, un equipo puede resistirse no a tu idea, sino a un ritmo demasiado rápido."),
        12: ("En la práctica, el movimiento tranquilo puede aliviar la tensión mejor que intentar ignorarla.",
             "En la práctica, el enojo reprimido puede aparecer como cansancio o indiferencia."),
    },
    "Jupiter": {
        1: ("En la práctica, una oportunidad puede abrirse si eres quien dice primero lo que quiere.",
            "En la práctica, la confianza puede susurrarte «puedo con todo» cuando lo sensato es elegir una sola "
            "cosa."),
        2: ("En la práctica, una buena idea puede traer ingresos si compruebas la demanda y los costos.",
            "En la práctica, hasta un ingreso mayor puede no dejarte colchón si tus gastos crecen al mismo ritmo."),
        3: ("En la práctica, un conocido o un curso pueden darte conocimientos que necesitarás de inmediato.",
            "En la práctica, demasiados temas nuevos pueden impedirte aprender bien aunque sea uno."),
        4: ("En la práctica, puedes ganar espacio en casa aun sin mudarte, si te deshaces de lo que no necesitas.",
            "En la práctica, un gran plan para tu casa puede verse atractivo hasta que sumas todos los costos."),
        5: ("En la práctica, la alegría puede llegar más a menudo si no esperas una ocasión especial.",
            "En la práctica, la euforia o las grandes expectativas pueden desplazar la alegría sencilla."),
        6: ("En la práctica, una pequeña mejora en tu agenda puede ahorrarte tiempo cada día.",
            "En la práctica, varias tareas nuevas y cómodas juntas pueden volverse una carga agotadora."),
        7: ("En la práctica, una buena colaboración puede darle a cada parte más de lo que lograría por su cuenta.",
            "En la práctica, las promesas atractivas de la otra parte todavía no significan que sus planes coincidan "
            "con los tuyos."),
        8: ("En la práctica, una conversación franca sobre dinero puede abrir una opción mejor para todos.",
            "En la práctica, un préstamo puede parecer una solución fácil hasta que sumas el monto total a "
            "devolver."),
        9: ("En la práctica, hasta un viaje corto o una charla pueden cambiar tu mirada sobre un tema importante.",
            "En la práctica, la seguridad en tus convicciones puede impedirte escuchar una opinión útil."),
        10: ("En la práctica, una oportunidad puede llegar antes si la gente sabe qué papel esperas.",
             "En la práctica, un papel muy visible puede resultar menos útil que una tarea acorde con tus metas."),
        11: ("En la práctica, un conocido puede llevarte hasta personas que comparten tus planes.",
             "En la práctica, una gran idea compartida puede no avanzar hasta que cada quien conozca su propia "
             "tarea."),
        12: ("En la práctica, el descanso puede ayudarte a ver una oportunidad que el cansancio te ocultaba.",
             "En la práctica, la esperanza de que todo se arregle solo puede postergar un paso sencillo y "
             "necesario."),
    },
    "Saturn": {
        1: ("En la práctica, una pequeña promesa que te cumples con regularidad te dará confianza poco a poco.",
            "En la práctica, puedes ver solo tus defectos mientras los demás ya notan lo confiable que eres."),
        2: ("En la práctica, esto significa que hasta una pequeña suma que apartas con regularidad te dará más "
            "confianza en tus propias decisiones.",
            "En la práctica, la falta de dinero puede ser pasajera, y aun así hace falta un plan de gastos ya."),
        3: ("En la práctica, unas sesiones cortas y regulares pueden darte más que un solo intento largo de "
            "aprenderlo todo.",
            "En la práctica, una respuesta que tarda no siempre significa «no»: a veces la gente necesita tiempo."),
        4: ("En la práctica, un reparto claro de las tareas de casa puede darle más paz a toda la familia.",
            "En la práctica, cuidar de tu familia puede agotarte si nadie sabe que necesitas ayuda."),
        5: ("En la práctica, el talento crece con la regularidad de siempre, aun cuando falta inspiración.",
            "En la práctica, las obligaciones pueden comerse todo el tiempo para la alegría si no lo pones en tu "
            "agenda."),
        6: ("En la práctica, un hábito estable puede hacerte más bien que un régimen estricto durante una semana.",
            "En la práctica, trabajar sin pausas puede frenar tu trabajo, aunque parezca que ahorras tiempo."),
        7: ("En la práctica, unas responsabilidades mutuas claras pueden hacer una relación más serena, no más "
            "fría.",
            "En la práctica, la otra persona puede tomar como un acuerdo lo que para ti era solo un deseo."),
        8: ("En la práctica, unas reglas claras sobre el dinero pueden fortalecer la confianza en lugar de "
            "destruirla.",
            "En la práctica, un tema de dinero que sigues posponiendo puede parecer más temible de lo que es."),
        9: ("En la práctica, una buena preparación puede hacer un viaje o un curso más sereno y más útil.",
            "En la práctica, un retraso en los estudios o un viaje puede darte tiempo para prepararte mejor."),
        10: ("En la práctica, el trabajo hecho con constancia puede volverse tu mejor recomendación.",
             "En la práctica, el reconocimiento puede llegar después del esfuerzo, así que conviene celebrar por tu "
             "cuenta los logros intermedios."),
        11: ("En la práctica, unos pocos amigos confiables pueden ayudar más que un círculo amplio de conocidos.",
             "En la práctica, un círculo más pequeño puede ser una elección de calidad y no soledad."),
        12: ("En la práctica, terminar una tarea vieja puede liberar más energía que empezar una nueva.",
             "En la práctica, una carga puede parecer más pesada solo porque no se la has contado a nadie."),
    },
}

# Cuando el planeta ya tuvo su cierre más arriba, o para el Ascendente y el MC de la revolución solar: según tu punto.
PRACTICE_NATAL = {
    "Sun": {"open": ("En la práctica, puede resultarte más fácil explicarle a la gente lo que quieres sin "
                     "justificarte.",
                     "En la práctica, tu confianza puede crecer con cada decisión que tomas por tu cuenta."),
            "hard": ("En la práctica, las expectativas ajenas pueden sonar más fuerte que tus propios deseos, aunque "
                     "la última palabra es tuya.",
                     "En la práctica, la duda puede ser una señal de que la decisión todavía no es tuya, no de "
                     "debilidad.")},
    "Moon": {"open": ("En la práctica, puedes notar que te calmas más rápido en un lugar conocido o cerca de las "
                      "personas cercanas.",
                      "En la práctica, puede resultarte más fácil pedir cuidado y aceptarlo."),
             "hard": ("En la práctica, un sentimiento fuerte puede pasar tras un descanso, así que no tiene por qué "
                      "dirigir tu decisión.",
                      "En la práctica, la gente puede no notar tu cansancio hasta que se lo digas sin rodeos.")},
    "Mercury": {"open": ("En la práctica, una pregunta bien planteada puede darte más que una larga explicación.",
                         "En la práctica, una idea se aclara en cuanto se la cuentas a otra persona."),
                "hard": ("En la práctica, un pensamiento complejo puede parecer equivocado solo porque todavía no "
                         "tomó forma.",
                         "En la práctica, un malentendido puede desaparecer tras una sola pregunta aclaratoria.")},
    "Venus": {"open": ("En la práctica, una tarde agradable o un agradecimiento sincero pueden acercar más que un "
                       "regalo caro.",
                       "En la práctica, es más fácil valorarte cuando notas lo que haces bien."),
              "hard": ("En la práctica, las ganas de cercanía pueden esconderse tras un resentimiento o una respuesta "
                       "fría.",
                       "En la práctica, una cosa cara puede no darte la atención que de verdad te falta.")},
    "Mars": {"open": ("En la práctica, hasta una acción pequeña puede achicar el miedo a una tarea grande.",
                      "En la práctica, tienes más energía cuando sabes exactamente qué emprender."),
             "hard": ("En la práctica, el enojo puede mostrarte dónde se cruzó uno de tus límites, y eso no tiene por "
                      "qué terminar en discusión.",
                      "En la práctica, una pausa puede ayudarte a llegar a tu meta más rápido que un empujón más.")},
    "Jupiter": {"open": ("En la práctica, alguien con otra experiencia puede ver una oportunidad que se te pasó.",
                         "En la práctica, la esperanza se fortalece cuando tiene al menos un paso concreto."),
                "hard": ("En la práctica, un plan más pequeño puede rendir más si de verdad tienes tiempo para él.",
                         "En la práctica, renunciar a lo innecesario puede dejar espacio para una oportunidad que de "
                         "verdad necesitas.")},
    "Saturn": {"open": ("En la práctica, la regularidad puede dar resultados aunque al principio los cambios no se "
                        "vean.",
                        "En la práctica, una etapa terminada puede darte más paz que una larga lista de planes."),
               "hard": ("En la práctica, un obstáculo puede mostrar qué obligación conviene delegar o posponer.",
                        "En la práctica, el cansancio puede señalar no debilidad, sino demasiado trabajo.")},
    "Uranus": {"open": ("En la práctica, un pequeño cambio en tu rutina habitual puede darte mucha libertad.",
                        "En la práctica, una decisión inusual puede ser más sencilla de lo que parece."),
               "hard": ("En la práctica, las ganas de cambiarlo todo pueden referirse a un solo hábito o acuerdo.",
                        "En la práctica, una sorpresa puede desordenar tu plan un tiempo, pero no anulará la meta "
                        "en sí.")},
    "Neptune": {"open": ("En la práctica, la intuición puede sugerir una dirección, y los hechos te ayudarán a elegir "
                         "el camino.",
                         "En la práctica, la creatividad puede ayudarte a expresar lo que cuesta explicar."),
                "hard": ("En la práctica, puedes oír una promesa donde la otra persona quiso decir solo «quizá», así "
                         "que conviene preguntar directamente.",
                         "En la práctica, un sueño puede seguir importando aunque necesite otro plan.")},
    "Pluto": {"open": ("En la práctica, lo viejo se suelta más fácil cuando entiendes qué lo reemplazará.",
                       "En la práctica, la fuerza interior puede mostrarse en salir con calma de una pelea."),
              "hard": ("En la práctica, el exceso de control puede no reducir el miedo, sino recordártelo todo el "
                       "tiempo.",
                       "En la práctica, un final puede darte fuerza, aunque al principio parezca solo una pérdida.")},
    "Ascendant": {"open": ("En la práctica, la gente nueva puede notar antes tu lado fuerte.",
                           "En la práctica, comportarte con naturalidad puede causar mejor impresión que un papel "
                           "bien ensayado."),
                  "hard": ("En la práctica, la gente puede reaccionar a tu cansancio más que a tus verdaderas "
                           "intenciones.",
                           "En la práctica, un encuentro que no salió bien todavía no decide cómo te ven los demás.")},
    "Medium_Coeli": {"open": ("En la práctica, la gente puede apoyar tu meta si se la cuentas directamente.",
                              "En la práctica, un resultado que muestras puede convencer más que muchas promesas."),
                     "hard": ("En la práctica, un cambio en tu plan profesional puede afinar tu meta en lugar de "
                              "alejarla.",
                              "En la práctica, conviene hablar de las altas expectativas en el trabajo, porque "
                              "algunas pueden ser solo suposiciones.")},
}

SUN_BASE = ("En tu carta natal, el Sol está en la casa {natal}, así que {habit}. Este año esa fuerza te ayudará en "
            "la casa {h}. {Use}.")
SUN_BASE_SAME = ("En tu carta natal, el Sol también está en la casa {natal}, así que el año es especialmente tuyo. "
                 "Desde siempre {habit}, y este año justamente eso pasa a primer plano. Lo mejor es apoyarte en lo que "
                 "ya sabes hacer y dar el paso que llevas tiempo posponiendo.")
SUN_HABIT = {
    1: "sueles apoyarte en ti y dar el primer paso",
    2: "sueles apoyarte en tu propio trabajo y en lo que construiste por tu cuenta",
    3: "te muestras mejor cuando aprendes, conversas y compartes tus ideas",
    4: "el hogar, las personas cercanas y la sensación de tener tu lugar te dan la mayor fuerza",
    5: "te muestras mejor en la creatividad, el amor y lo que haces con gusto",
    6: "sueles mostrarte a través del trabajo bien hecho y el cuidado de lo cotidiano",
    7: "te entiendes mejor a través de las relaciones cercanas y la colaboración",
    8: "tu fuerza se nota sobre todo en situaciones difíciles que piden confianza y apertura al cambio",
    9: "el estudio, los viajes y las ganas de ver más lejos te dan fuerza",
    10: "te importa alcanzar tus metas y ver los resultados de tu trabajo",
    11: "te muestras mejor entre gente afín y en proyectos compartidos",
    12: "necesitas tiempo a solas y un trabajo cuyos resultados no se vean enseguida",
}
SUN_USE = {
    1: "prueba dirigirla a una meta personal y empezar sin esperar el momento perfecto",
    2: "prueba ponerla en aumentar tus ingresos y en aprender a valorar tu trabajo",
    3: "prueba usarla en el estudio, en la escritura o en la conversación que llevas tiempo posponiendo",
    4: "prueba dirigirla a tu hogar, a tus relaciones familiares y a un lugar donde puedas descansar",
    5: "prueba ponerla en lo que te da alegría: la creatividad, las citas o el tiempo con los niños",
    6: "prueba usarla para hacer tu trabajo más cómodo y tu rutina más saludable",
    7: "prueba llevarla a tus relaciones: hablar directo, escuchar y decidir en conjunto",
    8: "prueba dirigirla a lo que pide confianza: el dinero compartido, la intimidad o un problema antiguo",
    9: "prueba ponerla en un estudio o un viaje que cambie tu mirada",
    10: "prueba usarla para mostrar abiertamente tus resultados y dar un paso profesional",
    11: "prueba ponerla en un proyecto compartido o en conocer a gente que comparte tus ideas",
    12: "prueba dirigirla al descanso, a terminar tareas y a entender tus propias necesidades",
}
TRAD = ("Tradicionalmente, este signo también lo rige {planet}. En la revolución solar está {loc}, en la casa {h}, así "
        "que {text}")
TRAD_SAME = ("Tradicionalmente, este signo también lo rige {planet}. En la revolución solar está {loc}, también en la "
             "casa {h}, así que {text}.")
TRAD_SAME_TEXT = {    # ambos regentes en una casa: qué se refuerza exactamente (no lo mismo que TONE_END de esa casa)
    1: "tu capacidad de cuidarte importa todavía más este año",
    2: "los ingresos y los gastos influyen todavía más en tus decisiones este año",
    3: "las conversaciones y el aprendizaje pueden ocupar todavía más de tu tiempo este año",
    4: "los asuntos de casa pueden pedir todavía más de tu participación este año",
    5: "las ganas de crear y disfrutar la vida pueden ser todavía más fuertes este año",
    6: "cuidar tu energía y tu rutina diaria importa todavía más este año",
    7: "tu capacidad de escuchar a la otra persona importa todavía más este año",
    8: "las ganas de soltar lo viejo y cambiar pueden ser todavía más fuertes este año",
    9: "las ganas de salir de lo conocido pueden ser todavía más fuertes este año",
    10: "los asuntos profesionales pueden pedir todavía más de tu atención este año",
    11: "el tiempo con amigos y gente afín puede ocupar todavía más de tus días este año",
    12: "la necesidad de estar a solas puede notarse todavía más este año",
}
# El regente del año y tu carta: solo los vínculos y una conclusión general; los detalles, en la última sección.
TONE_LINKS = ("El regente del año también se vincula con tu carta natal. {planet} de la revolución solar está {links}. "
              "Por eso {text}.")
TONE_LINKS_TEXT = {
    "soft": "en el tema principal del año te resulta más fácil apoyarte en lo que ya sabes hacer",
    "hard": "en el tema principal del año tendrás que cambiar tus enfoques habituales, y conviene hacerlo poco a poco",
    "conj": "el tema principal del año te toca de manera muy personal, y estos rasgos se muestran con más fuerza",
    "mixed": "en el tema principal del año algunas cosas saldrán con facilidad, y en otras tendrás que cambiar tu "
             "enfoque habitual",
}
TONE_END = {          # según la casa del regente del año
    1: "En la práctica, muchos acontecimientos del año empezarán con una decisión tuya, aunque parezca pequeña.",
    2: "En la práctica, sentir calma con el dinero puede darte fuerzas para encarar con más valentía el resto de tus "
       "planes.",
    3: "En la práctica, una conversación a tiempo o un conocimiento nuevo pueden cambiar más que largos esfuerzos en "
       "solitario.",
    4: "En la práctica, todo lo demás puede resultar más fácil cuando en casa hay calma y un orden claro.",
    5: "En la práctica, el tiempo para la alegría puede darte energía para todo lo demás en lugar de quitártela.",
    6: "En la práctica, un día bien organizado puede ayudarte más que unos cuantos arranques de esfuerzo.",
    7: "En la práctica, las decisiones importantes del año pedirán más a menudo el acuerdo de una persona más.",
    8: "En la práctica, una conversación honesta sobre confianza o dinero puede liberar energía para otros cambios.",
    9: "En la práctica, un conocimiento nuevo o un viaje pueden mostrarte una opción en la que antes no habías "
       "pensado.",
    10: "En la práctica, los resultados de tu trabajo pueden influir también en otras decisiones del año.",
    11: "En la práctica, la oportunidad adecuada puede llegar más a menudo a través de gente que comparte tus metas.",
    12: "En la práctica, el tiempo para descansar y terminar tareas te ayudará a no llevar lo viejo al año nuevo.",
}
ANGULAR_END = {
    "Mercury": {1: "En la práctica, la gente puede pedirte más a menudo que expliques, aconsejes o resuelvas algo "
                   "rápido.",
                4: "En la práctica, las decisiones familiares importantes se toman más fácil cuando todos pueden "
                   "hablar.",
                7: "En la práctica, un acuerdo claro puede proteger una relación mejor que las expectativas calladas.",
                10: "En la práctica, tus palabras, tus textos o tus ideas pueden hacerse más visibles que tu cargo."},
    "Venus": {1: "En la práctica, la gente puede tener más ganas de conocerte y notar tu estilo.",
              4: "En la práctica, incluso un poco de calidez en casa puede acercarte a tu familia.",
              7: "En la práctica, la atención mutua en los detalles puede fortalecer una relación más que las grandes "
                 "promesas.",
              10: "En la práctica, tu facilidad para llevarte bien con la gente puede ayudarte a conseguir un "
                  "proyecto importante."},
    "Mars": {1: "En la práctica, puedes lograr más si notas a tiempo cuándo el impulso se vuelve brusquedad.",
             4: "En la práctica, el trabajo en conjunto en casa puede aliviar una tensión que las palabras no "
                "resuelven.",
             7: "En la práctica, una discusión honesta puede despejar el ambiente en una relación si ambas partes "
                "buscan una solución.",
             10: "En la práctica, las personas de quienes depende tu trabajo pueden notar antes tu insistencia."},
    "Jupiter": {1: "En la práctica, la gente puede apoyarte con más ganas si le cuentas tus planes directamente.",
                4: "En la práctica, puede haber más espacio en casa para invitados, descanso o planes nuevos.",
                7: "En la práctica, una persona nueva o un plan compartido pueden mostrarte oportunidades más amplias.",
                10: "En la práctica, una oportunidad en el trabajo puede llegar si muestras lo que ya sabes hacer."},
    "Saturn": {1: "En la práctica, la gente puede verte como alguien a quien confiarle una tarea seria.",
               4: "En la práctica, un asunto de casa que resuelves puede darte paz por mucho tiempo.",
               7: "En la práctica, una relación puede fortalecerse si cada parte sabe de qué se encarga.",
               10: "En la práctica, los resultados pueden llegar más despacio, y será más fácil conservarlos."},
    "Uranus": {1: "En la práctica, puedes sorprenderte y sorprender a otros al elegir un camino inusual para ti.",
               4: "En la práctica, el orden habitual en casa puede cambiar, así que un plan flexible te dará calma.",
               7: "En la práctica, más libertad para cada parte puede hacer más fuerte una relación.",
               10: "En la práctica, un cambio en tus planes de trabajo puede abrirte una dirección que antes no "
                   "considerabas."},
    "Neptune": {1: "En la práctica, la gente puede verte de maneras distintas, así que conviene decir directamente "
                   "lo importante sobre ti.",
                4: "En la práctica, los asuntos de casa pueden parecer confusos hasta que se averigüen los hechos "
                   "entre todos.",
                7: "En la práctica, la compasión acerca, y aun así las promesas necesitan quedar claras.",
                10: "En la práctica, la inspiración puede ayudarte a encontrar sentido en tu trabajo, y un plan claro, "
                    "a no perder de vista la meta."},
    "Pluto": {1: "En la práctica, otras personas pueden notar cambios en ti incluso antes de que puedas explicarlos.",
              4: "En la práctica, un viejo tema familiar puede abrirse no para un dolor nuevo, sino para una decisión "
                 "honesta.",
              7: "En la práctica, una conversación importante puede cambiar a fondo una relación si no hay presión en "
                 "ella.",
              10: "En la práctica, pueden confiarte más influencia, así que importa conocer con claridad sus "
                  "límites."},
}
# Una segunda causa para el mismo planeta y el mismo carácter, para que «Por eso, cuando…» no se repita palabra por
# palabra.
CAUSE_MORE = {
    "Moon": {"conj": "tienes en cuenta tu ánimo", "soft": "descansas a tiempo",
             "hard": "tienes cansancio o no hablas de tus necesidades"},
    "Mercury": {"conj": "piensas en voz alta o anotas tus ideas",
                "soft": "haces preguntas y aclaras las cosas",
                "hard": "respondes con prisa o se te pasan los detalles"},
    "Venus": {"conj": "le das tiempo a las personas cercanas y a las cosas agradables",
              "soft": "recibes a la gente con buena disposición",
              "hard": "deseas la armonía con mucha fuerza"},
    "Mars": {"conj": "pones tu energía en una sola tarea", "soft": "das el primer paso",
             "hard": "sientes enojo o actúas por llevar la contraria"},
    "Jupiter": {"conj": "te permites soñar en grande", "soft": "buscas oportunidades nuevas",
                "hard": "cuentas con que el éxito llegue demasiado rápido"},
    "Saturn": {"conj": "te tomas en serio tus obligaciones", "soft": "avanzas con pasos pequeños y regulares",
               "hard": "las obligaciones se acumulan"},
    "Ascendant": {"conj": "pruebas a comportarte de una manera nueva", "soft": "te permites un estilo nuevo",
                  "hard": "intentas combinar hábitos nuevos con los viejos"},
    "Medium_Coeli": {"conj": "una meta de trabajo se vuelve más importante", "soft": "avanzas hacia tu meta",
                     "hard": "cambian las exigencias en el trabajo"},
}
# El lado del punto que mejor encaja con este punto de la revolución solar; el resto viene de
# texts_transits_ties_es.FACET.
FACET = {("Uranus", "Venus"): "muestra dónde necesitas libertad",
         ("Neptune", "Venus"): "muestra en qué quieres creer",
         ("Sun", "Saturn"): "muestra cómo avanzas hacia tu meta"}
FACET_LIKE = {"Moon": "Neptune", "Mercury": "Uranus", "Venus": "Jupiter", "Ascendant": "Pluto",
              "Medium_Coeli": "Saturn"}
EXTRA_MODE = "full"

FRAGMENT_TABLES = ("SOURCE_TEXT", "SOURCE_AGAIN", "SOURCE_AGAIN_ANGLE", "TONE_LINKS_TEXT", "PAIR_REL", "INST",
                   "TRAD_SAME_TEXT", "SUN_HABIT", "SUN_USE", "EXTRA_MODE", "CAUSE_MORE", "FACET", "FACET_LIKE",
                   "PAIR", "PAIR_ANGLE", "LIGHT_THEME", "SUN_HELP", "MOON_HELP", "MC_RULER_TEXT", "SHARE_TEXT",
                   "SUPPORT", "CAUTION", "YEAR_LEAD", "MULTI_LEAD")


# === las circunstancias adicionales (28.12.2026): solo «Completo» y el PDF =========================================
# Entradas y puentes: por qué aparecen estas circunstancias (para que el párrafo no sea solo una lista).
YEAR_LEAD = ["En la revolución solar, ", "Además, en la revolución solar, ", "Al mismo tiempo, en la revolución solar, ",
             "Hay una circunstancia más del año: ", "También en la revolución solar, "]
YEAR_BRIDGE = ["Este año {planet} tiene también otros papeles.", "El papel de {planet} este año no termina ahí.",
               "Este año {planet} influye en algo más que esto."]
NATAL_BRIDGE = ["A través de {natal}, esta influencia llega también a otras áreas de tu vida.",
                "La influencia no se queda en un solo lado de ti: a través de {natal} va más lejos.",
                "Al tocar {natal}, el año llega también a otras partes de tu carta."]

# --- aspectos dentro de la revolución solar: «En la revolución solar, Marte está en tensión con Saturno, así que…» --
PAIR_LINE = "{lead}{a} {rel}, así que {text}."
PAIR = {
    ("Sun", "Moon"): {
        "conj": "lo que quieres y lo que necesitas van en la misma dirección, y las decisiones salen con más facilidad",
        "soft": "tus metas no perturban tu paz interior, y es más fácil vivir a tu propio ritmo",
        "hard": "tus metas tiran hacia un lado y tu necesidad de calma hacia otro, y tendrás que buscar el equilibrio "
                "entre ambas"},
    ("Sun", "Mercury"): {
        "conj": "tus palabras y tus decisiones van muy unidas, y es más fácil hablar de tus planes directamente",
        "soft": "es más fácil explicarles a los demás lo que quieres",
        "hard": "puede haber huecos entre lo que tienes en mente y cómo lo explicas"},
    ("Sun", "Venus"): {
        "conj": "la amabilidad y el buen gusto te ayudan con lo principal del año",
        "soft": "es más fácil combinar el trabajo con una compañía agradable",
        "hard": "las ganas de caer bien pueden impedirte elegir lo tuyo"},
    ("Sun", "Mars"): {
        "conj": "tienes más fuerza y valentía para lo importante, y también son más probables la prisa y las "
                "decisiones en caliente",
        "soft": "es más fácil pasar de la decisión a la acción y llevarla hasta el final",
        "hard": "el impulso se vuelve fácilmente una discusión si no le das una tarea concreta"},
    ("Sun", "Jupiter"): {
        "conj": "crees más en el éxito, y un plan grande es más fácil de empezar",
        "soft": "las oportunidades y el apoyo aparecen con más facilidad justo cuando actúas",
        "hard": "los planes pueden crecer más rápido que tu tiempo y tu dinero, y conviene contrastarlos con los "
                "números"},
    ("Sun", "Saturn"): {
        "conj": "el año pide madurez: hay más responsabilidad, y lo que construyas durará",
        "soft": "la paciencia y un plan claro traen un resultado que la prisa no trae",
        "hard": "avanzarás hacia tu meta más despacio, y el descanso necesita planificarse con la misma seriedad que "
                "el trabajo"},
    ("Sun", "Uranus"): {
        "conj": "quieres vivir a tu manera, y el año puede cambiar de pronto tus planes habituales",
        "soft": "lo nuevo y lo inusual echa raíces con más facilidad de lo que crees",
        "hard": "los planes pueden cambiar de golpe, e importa tener una opción de reserva"},
    ("Sun", "Neptune"): {
        "conj": "la intuición y los sueños influyen más en tus elecciones, y conviene comprobar los hechos aparte",
        "soft": "la inspiración y la compasión te ayudan a encontrar sentido en lo que haces",
        "hard": "tu meta a veces parece borrosa, y ayuda escribirla con palabras sencillas"},
    ("Sun", "Pluto"): {
        "conj": "el año cambia a fondo tu idea de lo que de verdad quieres",
        "soft": "tienes fuerza para cambiar lo que llevas mucho tiempo soportando",
        "hard": "es posible una lucha por la influencia, y conviene distinguir qué depende de ti y qué no"},
    ("Moon", "Mercury"): {
        "conj": "los sentimientos se vuelven palabras con más facilidad, y una conversación o un diario te ayudan a "
                "calmarte",
        "soft": "es más fácil decir con calma lo que te preocupa",
        "hard": "la cabeza dice una cosa y los sentimientos otra, y las decisiones importantes conviene tomarlas "
                "después de descansar"},
    ("Moon", "Venus"): {
        "conj": "la ternura, la belleza y la gente agradable te ayudan a recuperarte más rápido",
        "soft": "es más fácil aceptar cuidados y devolverlos",
        "hard": "las ganas de complacer a las personas cercanas pueden chocar con tu necesidad de descanso"},
    ("Moon", "Mars"): {
        "conj": "reaccionas rápido y con fuerza, y mover el cuerpo te ayuda a no descargar la tensión en las personas "
                "cercanas",
        "soft": "los sentimientos te empujan con facilidad a una acción útil",
        "hard": "la irritación puede encenderse por cansancio más que por el tema de la discusión"},
    ("Moon", "Jupiter"): {
        "conj": "necesitas más calidez y espacio, y la generosidad te devuelve el buen ánimo",
        "soft": "el buen ánimo y el apoyo de la gente llegan con más facilidad",
        "hard": "es fácil exagerar la alegría o la preocupación, y luego querer demasiado solo para calmarte"},
    ("Moon", "Saturn"): {
        "conj": "los sentimientos se vuelven más contenidos, e importa decir en voz alta que necesitas apoyo",
        "soft": "una rutina serena y personas confiables te dan sensación de seguridad",
        "hard": "las obligaciones pueden dejar tus sentimientos en segundo plano, y conviene pedir apoyo antes"},
    ("Moon", "Uranus"): {
        "conj": "tu ánimo cambia rápido, y necesitas más libertad en lo cotidiano",
        "soft": "las experiencias nuevas te ayudan a sacudirte sentimientos que hace tiempo te cansan",
        "hard": "los cambios bruscos pueden desequilibrarte, y unos pequeños rituales diarios te darán estabilidad"},
    ("Moon", "Neptune"): {
        "conj": "absorbes con más fuerza el ánimo de los demás, y necesitas más silencio",
        "soft": "la música, soñar despierto o una conversación honesta te ayudan a recuperarte con suavidad",
        "hard": "es fácil tomar los sentimientos ajenos por propios, y ayuda comprobar qué sientes de verdad"},
    ("Moon", "Pluto"): {
        "conj": "tus sentimientos son muy hondos, y contenerlos cuesta más que nombrarlos con honestidad",
        "soft": "tienes fuerza para mirar de frente lo que duele desde hace tiempo",
        "hard": "los sentimientos fuertes o los celos pueden pedir una conversación honesta, no control"},
    ("Mercury", "Venus"): {
        "conj": "las palabras amables hacen más bien que los argumentos, tanto en el trabajo como en el amor",
        "soft": "es más fácil decir cosas agradables, reconciliarte y llegar a acuerdos sobre el dinero",
        "hard": "las ganas de ser cortés pueden impedirte decir la verdad"},
    ("Mercury", "Mars"): {
        "conj": "piensas y respondes rápido, y ayuda una breve pausa antes de un mensaje cortante",
        "soft": "es más fácil hablar directo sin herir a nadie e ir al grano",
        "hard": "una palabra brusca puede empezar una discusión que en realidad nadie quería"},
    ("Mercury", "Jupiter"): {
        "conj": "las ideas se agrandan, y el estudio puede abrir una oportunidad nueva",
        "soft": "es más fácil aprender, explicar y convencer",
        "hard": "en las conversaciones es fácil prometer de más, y conviene releer la letra pequeña"},
    ("Mercury", "Saturn"): {
        "conj": "piensas con más seriedad, y una preparación cuidadosa da buen resultado",
        "soft": "es más fácil concentrarte, dominar algo difícil y cerrar un trato confiable",
        "hard": "las dudas o una respuesta que tarda no significan que la idea sea mala"},
    ("Mercury", "Uranus"): {
        "conj": "las ideas inusuales llegan de repente, y conviene anotarlas enseguida",
        "soft": "una solución poco convencional puede resultar la más sencilla",
        "hard": "las noticias y los pensamientos cambian rápido, y ayuda una pausa antes de decidir"},
    ("Mercury", "Neptune"): {
        "conj": "la imaginación enriquece tus palabras, y los hechos y las fechas importantes necesitan comprobación",
        "soft": "entiendes mejor lo que la gente no dice directamente",
        "hard": "es fácil confundir algo en las palabras y los documentos, y lo importante conviene confirmarlo por "
                "escrito"},
    ("Mercury", "Pluto"): {
        "conj": "llegas al fondo de las cosas, y un pensamiento puede retenerte mucho tiempo",
        "soft": "una pregunta honesta te ayuda a encontrar rápido la causa principal",
        "hard": "una conversación puede volverse presión si cada parte solo intenta demostrar que tiene razón"},
    ("Venus", "Mars"): {
        "conj": "la atracción y las ganas de actuar se refuerzan, y los sentimientos cuestan de ocultar",
        "soft": "es más fácil dar el primer paso y aun así escuchar a la otra persona",
        "hard": "las ganas de cercanía y la impaciencia chocan, y en un vínculo puede haber tanto pasión como "
                "discusiones"},
    ("Venus", "Jupiter"): {
        "conj": "puede haber más calidez, encuentros y placeres, y los gastos también crecen con facilidad",
        "soft": "la generosidad y las buenas relaciones pueden traer oportunidades nuevas",
        "hard": "es fácil esperar demasiado de los placeres, de las compras o de una persona"},
    ("Venus", "Saturn"): {
        "conj": "las relaciones y los gastos se vuelven más serios, y la confiabilidad importa más que las "
                "impresiones",
        "soft": "la paciencia fortalece la cercanía, y el gasto sensato trae un beneficio duradero",
        "hard": "las ganas de calidez chocan con las obligaciones o un presupuesto ajustado, y conviene reservar de "
                "antemano tiempo para tus seres queridos y un límite de gastos"},
    ("Venus", "Uranus"): {
        "conj": "quieres algo nuevo en el amor y en tus gustos, y un conocido puede aparecer de forma inesperada",
        "soft": "más libertad puede hacer las relaciones más interesantes, no más frías",
        "hard": "la atracción o el enfriamiento pueden llegar de golpe, y las grandes decisiones conviene no "
                "apresurarlas"},
    ("Venus", "Neptune"): {
        "conj": "hay más romanticismo, y es fácil ver a una persona mejor de lo que es",
        "soft": "la ternura, la música y la compasión acercan a las personas",
        "hard": "un sueño puede ocultar a la persona real o el precio real, y lo importante conviene comprobarlo"},
    ("Venus", "Pluto"): {
        "conj": "los sentimientos son hondos, y en el amor importa no confundir cercanía con control",
        "soft": "la honestidad ayuda a hacer más profunda la cercanía",
        "hard": "son posibles los celos o una lucha por la influencia, también por el dinero, y los acuerdos "
                "necesitan ser claros"},
    ("Mars", "Jupiter"): {
        "conj": "emprendes cosas grandes con entusiasmo, y conviene calcular tus fuerzas y tu tiempo",
        "soft": "un paso audaz tiene más posibilidades de encontrar apoyo",
        "hard": "la euforia puede empujarte a un riesgo que un cálculo sencillo evitaría"},
    ("Mars", "Saturn"): {
        "conj": "quieres actuar y hay límites, y te ayudará un orden claro de pasos",
        "soft": "la insistencia y un plan te permiten terminar incluso una tarea difícil",
        "hard": "puedes sentir que pisas el acelerador y el freno a la vez, y tendrás que bajar el ritmo"},
    ("Mars", "Uranus"): {
        "conj": "quieres actuar enseguida y a tu manera, y hace falta más cuidado en la calle y con las máquinas",
        "soft": "un movimiento poco convencional ayuda a poner las cosas en marcha rápido",
        "hard": "un impulso repentino puede romper un buen plan, y hace falta una pausa antes de un paso brusco"},
    ("Mars", "Neptune"): {
        "conj": "lo que mejor te mueve es la inspiración, y sin ella tu energía se dispersa rápido",
        "soft": "puedes actuar con suavidad y aun así lograr lo que quieres, sobre todo en lo creativo o al ayudar a "
                "otros",
        "hard": "tu energía puede irse a una meta difusa, y conviene dividirla en pasos sencillos"},
    ("Mars", "Pluto"): {
        "conj": "tu voluntad es más fuerte que de costumbre, e importa no imponer decisiones a cualquier precio",
        "soft": "tienes aguante para un cambio difícil",
        "hard": "una discusión se vuelve fácilmente una lucha de poder, y a veces lo sensato es salir de ella a "
                "tiempo"},
    ("Jupiter", "Saturn"): {
        "conj": "un plan grande tiene posibilidades de hacerse realidad si lo divides en etapas",
        "soft": "el optimismo y el cálculo se ayudan, y tus planes resultan realizables",
        "hard": "las ganas de crecer chocan con límites, y tendrás que elegir qué importa de verdad"},
    ("Jupiter", "Uranus"): {
        "conj": "una oportunidad inesperada puede abrir una dirección completamente nueva",
        "soft": "una idea fresca puede encontrar apoyo rápido",
        "hard": "una oferta repentina puede verse mejor que sus condiciones, y conviene leerlas con atención"},
    ("Jupiter", "Neptune"): {
        "conj": "los sueños se vuelven más audaces, y las promesas necesitan hechos y plazos",
        "soft": "la fe y la imaginación te ayudan a encontrar una meta que inspira",
        "hard": "es fácil creer una promesa demasiado buena, y conviene comprobar aparte el dinero y los plazos"},
    ("Jupiter", "Pluto"): {
        "conj": "las ambiciones son fuertes, y una gran influencia necesita reglas justas",
        "soft": "un cambio profundo puede abrir oportunidades nuevas",
        "hard": "las ganas de más pueden volverse presión, e importa recordar para qué lo haces"},
    ("Saturn", "Uranus"): {
        "conj": "las viejas reglas necesitan actualizarse, y conviene hacerlo de forma gradual",
        "soft": "los cambios se asientan con más facilidad si vas con calma, paso a paso",
        "hard": "la estabilidad y la libertad tiran en direcciones distintas, y conviene cambiar una regla, no todo "
                "a la vez"},
    ("Saturn", "Neptune"): {
        "conj": "los sueños tendrán que pasar la prueba de la realidad, y la parte realizable se volverá un plan "
                "concreto",
        "soft": "es más fácil convertir un sueño en una serie de pasos sencillos",
        "hard": "cuando la claridad se desvanece, una agenda sencilla y los hechos comprobados te dan sostén"},
    ("Saturn", "Pluto"): {
        "conj": "un problema viejo es difícil de esquivar, y resolverlo puede cambiar tu vida por mucho tiempo",
        "soft": "el aguante te ayuda a atravesar con calma cambios profundos",
        "hard": "la presión de las circunstancias puede ser fuerte, y conviene aferrarte solo a lo que de verdad "
                "importa"},
}
PAIR_ANGLE = {          # un planeta y un ángulo de la revolución solar: (apoyo o conjunción, tensión)
    "Sun": {"Ascendant": ("es más fácil actuar con apertura y ser tú",
                          "lo que quieres y cómo te comportas con la gente pueden no coincidir"),
            "Medium_Coeli": ("tus esfuerzos se notan más fácil en el trabajo",
                             "las metas personales pueden separarse de lo que pide el trabajo")},
    "Moon": {"Ascendant": ("los demás entienden tus sentimientos con más facilidad",
                           "tu ánimo puede estropear una primera impresión"),
             "Medium_Coeli": ("la sensibilidad te ayuda en el trabajo",
                              "la presión en el trabajo puede alterar tu paz interior")},
    "Mercury": {"Ascendant": ("es más fácil encontrar las palabras justas en el momento justo",
                              "tus primeras palabras pueden entenderse mal"),
                "Medium_Coeli": ("las negociaciones y los textos pueden ayudar a tu carrera",
                                 "los acuerdos de trabajo conviene revisarlos con especial cuidado")},
    "Venus": {"Ascendant": ("es más fácil ganarte a la gente y crear un ambiente agradable",
                            "las ganas de caer bien pueden impedirte actuar con naturalidad"),
              "Medium_Coeli": ("la amabilidad o el buen gusto pueden fortalecer tu reputación",
                               "conviene separar las simpatías personales de las decisiones de trabajo")},
    "Mars": {"Ascendant": ("empiezas cosas nuevas con más valentía",
                           "tu franqueza puede tomarse como dureza"),
             "Medium_Coeli": ("la iniciativa te ayuda a avanzar en el trabajo",
                              "en el trabajo es más fácil chocar con los jefes o la competencia")},
    "Jupiter": {"Ascendant": ("la gente nota antes tu apertura y te ayuda con gusto",
                              "puedes prometer más de lo que puedes cumplir"),
                "Medium_Coeli": ("en el trabajo es más fácil ver una oportunidad nueva",
                                 "los planes de carrera pueden crecer más rápido que tus recursos")},
    "Saturn": {"Ascendant": ("transmites confiabilidad, y es fácil confiarte algo serio",
                             "por fuera puedes transmitir más reserva de la que hay por dentro"),
               "Medium_Coeli": ("la responsabilidad y la constancia fortalecen tu reputación",
                                "el trabajo puede pedir más, e importa acordar límites")},
    "Uranus": {"Ascendant": ("es más fácil mostrar lo distinto de tu manera de ser",
                             "las ganas de cambiarlo todo pueden desconcertar a la gente de tu alrededor"),
               "Medium_Coeli": ("un enfoque inusual puede darte ventaja en el trabajo",
                                "son posibles cambios bruscos en el trabajo o en tus planes de carrera")},
    "Neptune": {"Ascendant": ("tu sensibilidad y tu creatividad se ven más",
                              "la gente puede ver su propia idea de ti en lugar de verte a ti"),
                "Medium_Coeli": ("en el trabajo es más fácil encontrar algo con un sentido más hondo",
                                 "conviene aclarar tu meta de carrera o tus funciones, porque pueden ser difusas")},
    "Pluto": {"Ascendant": ("la gente siente más tu fuerza interior",
                            "alguien puede tomar tu determinación por presión"),
              "Medium_Coeli": ("puedes ganar más influencia en tu campo",
                               "es posible una lucha por la influencia en el trabajo, e importa saber dónde está tu "
                               "responsabilidad")},
}
# Un aspecto al Sol o a la Luna de la revolución solar visto desde el otro planeta: adónde lleva el éxito y por qué
# las preocupaciones estorban.
LIGHT_LINK = {
    "Sun": {"soft": "{lead}{planet} está en armonía con el Sol, es decir, con el área principal del año. Por eso "
                    "{theme} también te ayudarán a {text}.",
            "conj": "{lead}{planet} está justo al lado del Sol, así que este año el camino hacia lo principal pasa "
                    "por {theme}. Así te resulta más fácil {text}.",
            "hard": "{lead}{planet} está en tensión con el Sol, es decir, con el área principal del año. Por eso "
                    "{theme} pueden quitarte el tiempo que necesitas para {text}."},
    "Moon": {"soft": "{lead}{planet} está en armonía con la Luna, así que {theme} te darán más calma. Te ayudarán a "
                     "{text}.",
             "conj": "{lead}{planet} está justo al lado de la Luna, así que {theme} influyen directamente en tu "
                     "ánimo. Cuando van bien, te resulta más fácil {text}.",
             "hard": "{lead}{planet} está en tensión con la Luna, así que {theme} pueden desequilibrarte. Entonces te "
                     "cuesta más {text}."},
}
LIGHT_THEME = {
    "Mercury": "el estudio y los acuerdos", "Venus": "las relaciones y los placeres", "Mars": "los pasos activos",
    "Jupiter": "las nuevas oportunidades", "Saturn": "las obligaciones y los planes a largo plazo",
}
SUN_HELP = {
    1: "empezar con más valentía lo que te importa", 2: "fortalecer tus ingresos y creer en tu propio valor",
    3: "aprender y hablar abiertamente con la gente", 4: "hacer tu casa más cómoda y encontrar tiempo para la familia",
    5: "crear, amar y hacer más a menudo lo que te da alegría", 6: "ordenar tu trabajo y cuidar tu salud",
    7: "construir una relación de igual a igual o una alianza confiable",
    8: "fortalecer la confianza y poner en orden el dinero compartido",
    9: "emprender un viaje o empezar estudios importantes", 10: "acercarte a tu meta profesional",
    11: "encontrar gente afín y dar vida a un plan compartido", 12: "terminar lo viejo y descansar bien",
}
MOON_HELP = {
    1: "decir con honestidad lo que necesitas", 2: "sentir más seguridad con el dinero",
    3: "hablar las cosas y escuchar una respuesta", 4: "descansar en casa, entre los tuyos",
    5: "disfrutar y sentir que te quieren", 6: "dormir lo suficiente y mantener una rutina que te siente bien",
    7: "sentir cuidado mutuo en tu relación",
    8: "confiar en otras personas y no cargar a solas con los sentimientos pesados",
    9: "salir de tu círculo habitual y ver algo nuevo", 10: "recibir de tu trabajo algo más que cansancio",
    11: "sentir el apoyo de tus amigos", 12: "pasar tiempo en silencio y recuperarte",
}
RETRO = {
    "Mercury": "En la revolución solar, Mercurio está retrógrado, así que este año ayuda volver a las conversaciones, "
               "los textos y los acuerdos pendientes, y revisar dos veces las decisiones nuevas.",
    "Venus": "En la revolución solar, Venus está retrógrado, así que este año puedes replantearte a quién y qué "
             "amas. Los gastos grandes y las decisiones sobre relaciones conviene no tomarlos con prisa.",
    "Mars": "En la revolución solar, Marte está retrógrado, así que este año tu energía llega en olas: conviene "
            "terminar lo empezado en lugar de seguir asumiendo cosas nuevas.",
    "Jupiter": "En la revolución solar, Júpiter está retrógrado, así que este año es más fácil crecer por dentro: "
               "primero entiende qué quieres de verdad, y solo después amplía tus planes.",
    "Saturn": "En la revolución solar, Saturno está retrógrado, así que este año ayuda revisar compromisos viejos y "
              "soltar los que ya no son tuyos.",
}
# Las casas que rige el planeta en la revolución solar; las conclusiones de las casas — texts_links_es.RULED.
RULES_YEAR = "{lead}{planet} {rules} {houses}, así que {text}."
RULER_NOTE = ("{planet} es además el regente del año, así que estas circunstancias probablemente se sentirán con más "
              "fuerza que las demás. Volverán una y otra vez durante todo el año.")
RULER_NOTE_ONLY = ("{planet} es además el regente del año, así que este aspecto probablemente se sentirá con más "
                   "fuerza que los demás. Se hará notar una y otra vez durante todo el año.")
MC_RULER = ("El signo de este MC lo rige {planet}. En la revolución solar está en la casa {h}, así que también puedes "
            "llegar a tu meta a través de {text}.")
MC_RULER_TEXT = {
    1: "tu propia iniciativa: conviene proponerte en lugar de esperar una invitación",
    2: "un plan financiero sensato y la capacidad de ponerle precio a tu trabajo",
    3: "una conversación a tiempo, un texto bien escrito o un curso corto",
    4: "una base firme en casa: cuando en casa hay calma, es más fácil arriesgar en el trabajo",
    5: "el trabajo creativo: muestra lo que disfrutas hacer",
    6: "el buen trabajo cotidiano, aunque al principio poca gente lo note",
    7: "el trabajo con otras personas: la persona indicada puede ayudar más que tus esfuerzos en solitario",
    8: "la capacidad de manejar asuntos difíciles: el dinero ajeno, la confianza o las crisis",
    9: "el estudio, un viaje o alguien con más experiencia",
    10: "el trabajo visible: muestra tus resultados y pide tareas de más responsabilidad",
    11: "el apoyo de amigos, colegas y tu comunidad profesional",
    12: "una preparación silenciosa, sin público, que dará frutos más adelante",
}

# --- otros puntos de la revolución solar al mismo punto natal («Además, Marte de la revolución solar está…») ------
MULTI_LEAD = ["Además, ", "Al mismo tiempo, ", "También "]
SUPPORT = {
    "Moon": ("escucha lo que te da más calma", "ayudarán el cuidado y la apertura con las personas cercanas"),
    "Mercury": ("ayudarán una conversación, un plan por escrito o una pregunta a tiempo",
                "es más fácil encontrar una explicación que los demás entiendan"),
    "Venus": ("ayudarán la amabilidad y el gusto por lo agradable", "la gente tendrá más ganas de ceder un poco"),
    "Mars": ("un paso decidido pero bien pensado dará frutos", "tendrás fuerza para pasar a la acción"),
    "Jupiter": ("una oportunidad nueva puede mostrarte una elección más amplia",
                "el consejo de alguien con experiencia puede abrir otro camino"),
    "Saturn": ("la paciencia y un plan te ayudarán a sostener el resultado",
               "los pasos constantes harán que el apoyo sea confiable"),
    "Ascendant": ("tu nueva manera de comportarte te ayudará a dar el primer paso",
                  "la apertura ayudará a que la gente te entienda"),
    "Medium_Coeli": ("la experiencia de trabajo o un papel nuevo te darán más confianza",
                     "una meta de carrera clara te ayudará a elegir lo más importante"),
}
CAUTION = {
    "Moon": ("cuando cambie tu ánimo, no te apresures a sacar conclusiones",
             "primero piensa si no es el cansancio el que habla"),
    "Mercury": ("aclara lo que se dijo y pon los acuerdos por escrito",
                "no resuelvas nada complicado en el calor de una conversación"),
    "Venus": ("no aceptes solo por mantener la paz", "comprueba si tus deseos caben en tu presupuesto"),
    "Mars": ("antes de un movimiento brusco, haz una pausa", "pon tu impulso en la tarea, no en una discusión"),
    "Jupiter": ("calcula el tiempo y el dinero antes de aceptar más", "no midas el éxito solo por su tamaño"),
    "Saturn": ("cuida tu cansancio y déjate tiempo de reserva", "no asumas responsabilidades ajenas"),
    "Ascendant": ("fíjate cuándo una nueva manera de comportarte va en contra de tus necesidades",
                  "no intentes cumplir las expectativas de todo el mundo"),
    "Medium_Coeli": ("cuida que las exigencias del trabajo no desplacen lo importante",
                     "separa lo que necesitas de lo que necesitas solo por estatus"),
}

# --- planetas que comparten casa con el Sol o la Luna de la revolución solar -----------------------------------------
SHARE = "Junto a {light}, en la misma casa {h}, está {planet}, así que {text}."
SHARE_MORE = "{planet} también está ahí, así que {text}."
SHARE_TEXT = {
    "Sun": {          # solo junto a la Luna
        1: "quieres no solo sentir, sino también hablar por ti directamente",
        2: "te importa no solo tener dinero ahorrado, sino también ganarlo con lo que sabes hacer",
        3: "quieres no solo compartir tus sentimientos, sino también dar tu opinión con más valentía",
        4: "en casa quieres no solo descansar, sino también decidir cómo se organiza todo",
        5: "quieres no solo disfrutar, sino también mostrar a otros lo que creas",
        6: "te importa no solo ahorrar energía, sino también ver los resultados de tu trabajo diario",
        7: "en las relaciones necesitas no solo cuidado, sino también respeto por tus metas",
        8: "quieres no solo sentir con hondura, sino también elegir con conciencia en quién confiar",
        9: "quieres no solo soñar con estudiar o viajar, sino también dar el primer paso",
        10: "necesitas un trabajo que no solo te llegue al corazón, sino que también muestre lo que aportas",
        11: "entre amigos quieres no solo calidez, sino también voz en las decisiones compartidas",
        12: "cuando estás a solas, quieres no solo descansar, sino también entender hacia dónde vas",
    },
    "Moon": {         # solo junto al Sol
        1: "cómo te ven los demás influye más en tu ánimo",
        2: "los ingresos y los gastos grandes influyen más en tu ánimo",
        3: "hasta una conversación corta o un mensaje pueden cambiar tu ánimo",
        4: "tu ánimo depende más de la calma que haya en casa",
        5: "una actividad favorita puede devolverte rápido el buen ánimo",
        6: "cuando hay demasiado que hacer, se nota antes en tu ánimo",
        7: "las palabras y los actos de alguien cercano o con quien trabajas te afectan más",
        8: "la falta de sinceridad de alguien cercano puede herirte más que de costumbre",
        9: "las experiencias nuevas pueden levantar tu ánimo, y la monotonía te cansa antes",
        10: "los elogios o las críticas a tu trabajo te afectan más que de costumbre",
        11: "una invitación de tus amigos, o su silencio, puede cambiar bastante tu ánimo",
        12: "sin tiempo a solas, las emociones ajenas pueden cansarte antes",
    },
    "Mercury": {
        1: "es más fácil explicarles a los demás qué quieres y qué planeas",
        2: "puedes comparar precios más a menudo, hablar de pagos o aprender algo que te ayude a ganar",
        3: "es más fácil estudiar, escribir y hacer las preguntas que hace tiempo te interesan",
        4: "es más fácil conversar los planes para tu casa y llegar a una decisión",
        5: "quieres hablar, escribir o saber más de lo que te encanta hacer",
        6: "es más fácil notar qué te quita tiempo de más durante el día",
        7: "en las relaciones y al trabajar con alguien es más fácil hacer una pregunta directa en lugar de adivinar",
        8: "es más fácil encontrar palabras para una conversación difícil sobre confianza o dinero",
        9: "un curso, un idioma o un libro pueden despertar tu interés y mostrar algo conocido desde otro lado",
        10: "es más fácil contarles tus planes de carrera a quienes pueden ayudar",
        11: "hablar con amigos puede convertir rápido tu idea en un plan",
        12: "un diario o unas notas pueden ayudarte a entender lo que cuesta decir en voz alta",
    },
    "Venus": {
        1: "la gente nueva puede tener más ganas de acercarse a ti, y cuidarte resulta más agradable",
        2: "puedes preferir comprar una cosa bonita en lugar de varias al azar",
        3: "un tono suave puede ayudar a aclarar antes un malentendido en una conversación o en los mensajes",
        4: "en casa puedes disfrutar especialmente las noches acogedoras y los pequeños cambios",
        5: "un concierto, una cita o una noche creativa pueden darte mucha calidez",
        6: "los pequeños placeres del día te ayudan a mantener la energía",
        7: "es más fácil encontrar una solución que les convenga a ti y a la otra persona",
        8: "es más fácil hablar de lo íntimo con suavidad y sin reproches",
        9: "un conocido agradable puede aparecer en un viaje o mientras estudias",
        10: "en tu trabajo es más fácil ganarte a la gente para tus ideas",
        11: "puede haber más calidez entre amigos, y conocer gente nueva se vuelve más fácil",
        12: "la música, la naturaleza y el tiempo sin prisa pueden ayudarte especialmente",
    },
    "Mars": {
        1: "es más fácil dar el primer paso, aunque puede faltarte paciencia para esperar a los demás",
        2: "es más fácil hablar de pagos, y las compras grandes conviene no apresurarlas",
        3: "es más fácil defender tu postura, y ayuda una pausa antes de una respuesta brusca",
        4: "en casa quieres cambiarlo todo a la vez, y es más fácil encarar una sola cosa",
        5: "los pasatiempos pueden despertar tu afán de competir, y la alegría importa más que ganar",
        6: "puedes sacar muchas tareas rápido, y es fácil olvidarte de hacer una pausa",
        7: "propones una solución más rápido, y la otra persona puede necesitar más tiempo",
        8: "es más fácil empezar una conversación franca, y la respuesta conviene esperarla sin presionar",
        9: "quieres salir de viaje o empezar a estudiar cuanto antes, y prepararte también lleva tiempo",
        10: "es más fácil asumir una tarea difícil en el trabajo, y tus fuerzas necesitan dosificarse hasta el final",
        11: "puedes liderar a tus amigos, y conviene escuchar primero su opinión",
        12: "quieres terminar antes los asuntos viejos, y conviene dejar tiempo también para descansar",
    },
    "Jupiter": {
        1: "es más fácil notar las oportunidades que abre tu propia iniciativa",
        2: "es más fácil ver cuál de tus habilidades podría traerte más dinero",
        3: "una conversación, un libro o un viaje corto pueden darte una pista útil",
        4: "en casa es más fácil encontrar lugar para invitados, actividades nuevas o un descanso sereno",
        5: "un pasatiempo nuevo puede revelar capacidades que no habías notado en ti",
        6: "incluso un pequeño cambio en tu agenda puede liberar tiempo para lo importante",
        7: "el consejo o la experiencia de otra persona pueden ayudarte a animarte a más",
        8: "en un momento difícil es más fácil aceptar ayuda y ver una salida",
        9: "una invitación a estudiar o viajar puede llegar de donde no la esperabas",
        10: "es más fácil ver una oportunidad de carrera que encaje con tus planes",
        11: "los conocidos nuevos pueden hablarte de oportunidades que no veías",
        12: "en los momentos de calma es más fácil notar lo bueno que ya hay en tu vida",
    },
    "Saturn": {
        1: "tu confianza puede crecer poco a poco a medida que cumples las promesas que te haces",
        2: "incluso un ahorro pequeño y regular puede darte más paz",
        3: "los conocimientos nuevos pueden asentarse más despacio, y también con más firmeza",
        4: "las grandes tareas de casa son más fáciles de hacer en etapas pequeñas",
        5: "la habilidad en lo creativo o en un pasatiempo puede crecer despacio, y conviene notar los pequeños logros",
        6: "una rutina nueva puede echar raíces despacio, y es más fácil cambiar un hábito a la vez",
        7: "la confianza en las relaciones y en el trabajo compartido crece cuando cada quien cumple su palabra",
        8: "la confianza puede llegar despacio, y tienes derecho a no apresurarte a abrirte",
        9: "una gran meta de estudio o de viaje es más fácil de dividir en varias etapas",
        10: "un resultado de carrera puede no llegar de inmediato, e importa notar cada etapa cumplida",
        11: "puedes ver a los amigos menos a menudo y valorar más a aquellos con quienes puedes contar",
        12: "los asuntos viejos son más fáciles de terminar uno por uno, no todos a la vez",
    },
    "Uranus": {
        1: "de pronto puedes querer cambiar tu aspecto o tu manera habitual de comportarte",
        2: "puedes encontrar una forma inusual de ganar o de reducir tus gastos",
        3: "una conversación o una noticia inesperadas pueden darte una idea útil",
        4: "un cambio repentino en casa puede ayudar a hacer más práctica la vida cotidiana",
        5: "de pronto puede entusiasmarte algo que nunca probaste",
        6: "tu rutina habitual puede cambiar de pronto y volverse más flexible",
        7: "un conocido inesperado puede cambiar tus ideas sobre las relaciones o el trabajo en conjunto",
        8: "de pronto puedes ver un problema viejo de otra manera y encontrar una salida nueva",
        9: "tu plan de estudio o de viaje puede cambiar, y la nueva opción puede resultar más interesante",
        10: "una idea inusual puede ayudarte a resolver una tarea de trabajo de otra manera",
        11: "entre tus conocidos pueden aparecer personas con ideas inusuales",
        12: "una comprensión importante puede llegar de la nada mientras descansas",
    },
    "Neptune": {
        1: "la intuición puede indicarte cuándo actuar, y antes de un paso importante conviene comprobar los hechos",
        2: "una compra puede parecer más necesaria de lo que es, y conviene revisar el monto dos veces",
        3: "percibes con más finura lo que no se dijo en voz alta, y una suposición conviene aclararla",
        4: "en casa puedes anhelar silencio, y aun así las cuentas y los documentos necesitan revisión",
        5: "la imaginación puede sugerirte una idea creativa, y en el amor conviene no apresurar conclusiones",
        6: "percibes con más finura cuándo toca una pausa, y los plazos conviene anotarlos",
        7: "es fácil idealizar a la otra persona, y conviene guiarte por sus actos además de sus palabras",
        8: "puedes intuir que te ocultan algo, y una sospecha conviene comprobarla con una pregunta",
        9: "un sueño de viaje o de estudio puede inspirarte, y conviene revisar las condiciones y los costos",
        10: "puede atraerte un trabajo con un sentido más hondo, y conviene leer con atención las condiciones de una "
            "oferta",
        11: "una idea compartida puede entusiasmarte, y conviene acordar de antemano las tareas de cada quien",
        12: "los sueños pueden insinuar lo que te inquieta, y las conclusiones conviene sacarlas sin prisa",
    },
    "Pluto": {
        1: "la forma en que hablas de tus deseos y proteges tus límites puede cambiar a fondo",
        2: "tu relación con el dinero y con el precio de tu trabajo puede cambiar a fondo",
        3: "en las conversaciones y los estudios puedes querer llegar al fondo de las cosas",
        4: "puedes replantearte costumbres familiares que antes parecían las únicas posibles",
        5: "una actividad favorita puede volverse para ti más que una forma de descansar",
        6: "puedes renunciar con firmeza a un hábito que hace tiempo te desgasta",
        7: "puedes notar dónde cedes contra tu voluntad y empezar a negociar de otra manera",
        8: "un miedo viejo puede debilitarse si lo nombras y no te quedas a solas con él",
        9: "una experiencia nueva puede ayudarte a replantearte creencias con las que vives hace tiempo",
        10: "puedes replantearte qué tipo de éxito profesional te importa de verdad",
        11: "tu círculo de amigos puede cambiar, y quedará más claro con quién compartes el camino",
        12: "poco a poco puedes soltar un sentimiento que guardas por dentro hace tiempo",
    },
}
