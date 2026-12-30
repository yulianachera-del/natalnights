"""«Los aspectos más exactos» іспанською (етап 4 іспанської версії, частина 6, 27.12.2026).

Ті самі частини, що в українському кроці (interpret.aspects_reading / aspect_details, texts_aspects, texts_figures)
і в англійському (texts_aspects_en): текст пари (PAIRS — ключі й варіанти як texts_aspects.ASPECT_PAIRS: «conj»,
«soft», «hard», «all»), як кожна точка діє у своєму знаку (texts_base_es.ACT / SIGN_STYLE), як працює аспект і в
яких сферах життя (доми), орб, коли він щось додає, і практичний крок без повторів у розділі. Нейтральна
латиноамериканська іспанська, «tú», без прикметників роду про того, хто читає.
"""

TITLE = "Los aspectos más exactos"
INTRO = ("Los aspectos muestran cómo se ponen de acuerdo distintas partes de ti. Los aspectos armónicos son "
         "recursos; los tensos, zonas de crecimiento. Aquí están hasta {n} de los más exactos.")
LABEL = {"conjunction": "conjunción", "trine": "trígono", "sextile": "sextil", "square": "cuadratura",
         "opposition": "oposición"}
ITEM_TITLE = "{p1} — {label} — {p2} (orbe {orb}°)"
# Cuando la pareja no tiene texto propio
THEMES_LINE = "Temas: «{a}» y «{b}». {general}"

PAIRS = {
    ("Sun", "Moon"): {
        "conj": "Tu voluntad y tus sentimientos van a una: tienes un sentido de unidad interior y sabes lo que "
                "quieres. Ayuda mirarte de vez en cuando desde afuera, porque ese acuerdo interior puede ser tan "
                "fuerte que otras miradas no se notan enseguida.",
        "soft": "Lo que quieres y lo que sientes están de acuerdo; eso te da una calma interior y una confianza en "
                "las que puedes apoyarte en tiempos difíciles.",
        "hard": "Lo que quieres y lo que necesitas para estar en paz a veces se separan. El equilibrio llega cuando "
                "les das voz a los dos: a tu voluntad y a tus sentimientos.",
    },
    ("Sun", "Mercury"): {
        "conj": "Piensas y hablas desde ti, así que tus palabras suenan convincentes. Ayuda notar de vez en cuando "
                "dónde tu opinión es solo una entre varias posibles.",
    },
    ("Sun", "Venus"): {
        "conj": "Tienes encanto y buen gusto; el amor y la belleza son parte de quien eres, y sabes hacer más "
                "agradable el mundo a tu alrededor.",
    },
    ("Sun", "Mars"): {
        "conj": "Tienes mucha energía y determinación, y actúas con rapidez y fuerza. Ayuda tener algo que hacer "
                "que pueda contener ese fuego, y tiempo para recuperarte.",
        "soft": "Tu voluntad se convierte con facilidad en acción: tienes iniciativa y aguante. Es un recurso "
                "confiable en todo lo que haces.",
        "hard": "Tu energía a veces se desborda en discusiones o en prisa. Cuando la diriges a una meta y no a una "
                "pelea, se vuelve una gran fuerza.",
    },
    ("Sun", "Jupiter"): {
        "conj": "Tienes optimismo y un corazón generoso, y tu fe en ti abre puertas. Solo ayuda medir tus fuerzas, "
                "para que los grandes planes se vuelvan reales.",
        "soft": "Tienes optimismo y generosidad de espíritu; el apoyo suele llegar justo cuando crees en él.",
        "hard": "Tiendes a cargar con mucho y a prometer con generosidad. El sentido de la medida convierte tu "
                "amplitud en un éxito real.",
    },
    ("Sun", "Saturn"): {
        "conj": "Tienes seriedad y sentido de la responsabilidad, y quizá maduraste temprano. El éxito llega "
                "despacio pero dura, y con los años aparece una ligereza que antes te faltaba.",
        "soft": "Tienes aguante y disciplina: sabes ponerte metas lejanas y trabajar hacia ellas con constancia.",
        "hard": "Creer en ti a veces cuesta, y los obstáculos te frenan. Justamente al superarlos construyes una "
                "confianza que no se va, y aquí ayuda mucho la amabilidad contigo.",
    },
    ("Sun", "Uranus"): {
        "conj": "Tienes una individualidad muy marcada y no soportas que te encasillen; necesitas libertad para "
                "ser tú, y ser diferente es un don.",
        "soft": "Tienes originalidad y te abres a lo nuevo con facilidad; las ideas y los cambios inesperados "
                "suelen jugar a tu favor.",
        "hard": "Tu anhelo de libertad a veces choca con las circunstancias. Los giros bruscos te enseñan a unir "
                "independencia y estabilidad sin sacrificar ninguna de las dos.",
    },
    ("Sun", "Neptune"): {
        "conj": "Tienes sensibilidad, un lado soñador y talento creativo. Los límites claros te ayudan a no "
                "disolverte en las expectativas ajenas y a seguir en tu propio camino.",
        "soft": "Tienes una gran imaginación e intuición; la inspiración y la compasión te ayudan en la "
                "creatividad y en el cuidado de otras personas.",
        "hard": "Los sueños y la realidad a veces se separan. Ayuda revisar los hechos y ver a la gente como es: "
                "así un sueño se vuelve una guía y no una trampa.",
    },
    ("Sun", "Pluto"): {
        "conj": "Tienes una voluntad poderosa y una fuerza interior; la vida te invita más de una vez a cambios "
                "profundos, y sabes crecer con ellos.",
        "soft": "Sabes concentrarte y cambiar a fondo; en los tiempos difíciles se nota tu aguante.",
        "hard": "Puedes toparte con temas de poder y de control. Tu fuerza crece cuando sueltas la necesidad de "
                "dirigirlo todo y confías en el proceso.",
    },
    ("Sun", "Ascendant"): {
        "conj": "Te muestras con intensidad: quién eres se ve a primera vista.",
        "soft": "Tu personalidad sale hacia fuera con armonía, y la gente te acepta con facilidad tal como eres.",
        "hard": "Quién eres y la impresión que causas no siempre coinciden; a menudo te conoces mejor a través de "
                "otras personas.",
    },
    ("Sun", "Medium_Coeli"): {
        "conj": "Buscas un papel visible en el mundo, y tu vocación está muy ligada a tu personalidad.",
        "soft": "Tus fortalezas encuentran uso con facilidad en tu trabajo, y el reconocimiento llega de forma "
                "natural.",
        "hard": "Los deseos personales y las exigencias de la carrera o de la familia a veces tiran hacia lados "
                "distintos; buscas un trabajo en el que puedas ser tú.",
    },
    ("Moon", "Mercury"): {
        "conj": "Piensas con los sentimientos y recuerdas bien los detalles emocionales; hablas con sinceridad, y "
                "la gente la percibe.",
        "soft": "Expresas los sentimientos con facilidad y entiendes a los demás; tu cabeza y tu corazón se ponen "
                "de acuerdo.",
        "hard": "Tu cabeza y tu corazón a veces discuten. Ayuda darles voz a los dos: escribe lo que piensas y, "
                "aparte, lo que sientes.",
    },
    ("Moon", "Venus"): {
        "conj": "Tienes ternura y suavidad, sabes hacer que un lugar se sienta como un hogar, y das amor a través "
                "del cuidado.",
        "soft": "Te resulta fácil amar y que te amen; tienes un trato amable y creas armonía a tu alrededor.",
        "hard": "La necesidad de seguridad y el deseo de placer a veces se separan. Ayuda notar cuándo buscas "
                "consuelo afuera y cuándo hace falta cuidarte por dentro.",
    },
    ("Moon", "Mars"): {
        "conj": "Tus sentimientos se encienden rápido y con fuerza, y defiendes con fiereza a tus seres cercanos. "
                "Ayuda tener maneras seguras de soltar presión.",
        "soft": "Tienes energía y valentía emocional; tus sentimientos te dan energía en lugar de quitártela.",
        "hard": "Las emociones se vuelven irritación con facilidad. Una pausa antes de reaccionar, y el "
                "movimiento, ayudan a que esta fuerza te sirva y no te lastime.",
    },
    ("Moon", "Jupiter"): {
        "conj": "Tienes generosidad, calidez y optimismo, y tu bondad atrae a la gente. La moderación en las "
                "emociones y los placeres evita que esa generosidad te agote.",
        "soft": "Tienes generosidad emocional y fe en lo bueno; el apoyo suele llegar cuando más hace falta.",
        "hard": "Tiendes a los extremos emocionales. El equilibrio llega cuando sabes detenerte a tiempo y "
                "preguntarte qué quieres de verdad.",
    },
    ("Moon", "Saturn"): {
        "conj": "Guardas tus sentimientos con reserva y aprendiste temprano a contar contigo. La ternura hacia ti "
                "es lo que, con los años, se vuelve tu mayor apoyo.",
        "soft": "Tienes estabilidad emocional y la gente puede contar contigo; tus sentimientos son profundos y "
                "leales.",
        "hard": "Mostrar lo que sientes o pedir apoyo puede costarte. Cada vez que te permites un momento de "
                "debilidad, tu fuerza interior no hace más que crecer.",
    },
    ("Moon", "Uranus"): {
        "conj": "Tu ánimo es cambiante y tus sentimientos poco comunes; necesitas libertad emocional y espacio "
                "propio.",
        "soft": "Te adaptas con facilidad a los cambios y valoras la independencia en las relaciones; lo nuevo te "
                "inspira.",
        "hard": "Tus sentimientos cambian de forma inesperada, y la necesidad de libertad discute con la de "
                "cercanía. Tu propio ritmo es la clave de la calma.",
    },
    ("Moon", "Neptune"): {
        "conj": "Tienes una sensibilidad y una compasión poco comunes y absorbes con facilidad el ánimo de los "
                "demás; el silencio y tus propios límites te ayudan a recuperarte.",
        "soft": "Tienes una intuición fina y una imaginación rica; percibes a la gente y sabes llevar los "
                "sentimientos a la creatividad.",
        "hard": "Los sentimientos pueden ser confusos, y la idealización lleva a la decepción. Ayuda aprender a "
                "distinguir tus propias emociones de las ajenas.",
    },
    ("Moon", "Pluto"): {
        "conj": "Tus sentimientos son profundos e intensos; la confianza es algo grande para ti, y una vez que "
                "existe, es casi inquebrantable.",
        "soft": "Tienes fuerza emocional y sabes volver a la vida después del dolor; los sentimientos profundos "
                "no te asustan.",
        "hard": "Las emociones fuertes o la necesidad de control pueden pesar. La honestidad contigo y el apoyo de "
                "personas de confianza convierten esa profundidad en fuerza.",
    },
    ("Moon", "Ascendant"): {
        "conj": "Tus sentimientos se notan enseguida; transmites calidez, sensibilidad y apertura.",
        "soft": "Tienes un trato amable y atento con la gente, y a tu lado se está a gusto.",
        "hard": "Tu ánimo interior y tu comportamiento en público suelen ser distintos, y las personas cercanas "
                "influyen mucho en cómo te sientes; ayuda notar qué necesitas tú.",
    },
    ("Moon", "Medium_Coeli"): {
        "conj": "Tu vocación está ligada a la gente y al cuidado, y la vida pública influye mucho en tu ánimo.",
        "soft": "Te resulta fácil combinar familia y carrera; tus sentimientos señalan el camino profesional "
                "adecuado.",
        "hard": "El hogar y el trabajo compiten por tu tiempo y tus fuerzas, así que equilibrarlos es una "
                "habilidad importante para ti.",
    },
    ("Mercury", "Venus"): {
        "conj": "Hablas con suavidad y belleza, tienes sensibilidad para las palabras y te resulta fácil llegar a "
                "acuerdos.",
        "soft": "Tu manera de hablar es amable y diplomática; sabes decir algo desagradable sin herir.",
    },
    ("Mercury", "Mars"): {
        "conj": "Piensas rápido y hablas con filo; tienes fuerza en el debate, y una pausa antes de responder te "
                "vuelve aún más convincente.",
        "soft": "Tu mente es activa y decidida: conviertes rápido los pensamientos en acciones.",
        "hard": "Tiendes a las discusiones y a las palabras cortantes. Una mente aguda funciona mejor cuando "
                "primero escuchas y después respondes.",
    },
    ("Mercury", "Jupiter"): {
        "conj": "Piensas con amplitud y te encanta aprender; hablas con facilidad de grandes ideas, y la atención "
                "al detalle les da peso.",
        "soft": "Tienes un don para aprender, enseñar y usar las palabras; explicar e inspirar te sale con "
                "facilidad.",
        "hard": "Tiendes a abarcar muchas ideas a la vez. La precisión convierte tu amplitud en sabiduría.",
    },
    ("Mercury", "Saturn"): {
        "conj": "Piensas con seriedad y coherencia; tus conclusiones tienen buen fundamento, y la confianza en tu "
                "propia opinión crece con los años.",
        "soft": "Tienes una mente disciplinada y práctica; planeas bien y llevas un pensamiento hasta el final.",
        "hard": "Puede costarte tomar la palabra o creer en tus propias ideas. La preparación y la experiencia te "
                "dan confianza poco a poco.",
    },
    ("Mercury", "Uranus"): {
        "conj": "Piensas a la velocidad del rayo y fuera de lo común; las ideas inesperadas parecen salir de la "
                "nada.",
        "soft": "Tienes una mente inventiva y olfato para lo nuevo; dominas con facilidad la tecnología y las "
                "ideas audaces.",
        "hard": "Tus pensamientos saltan de un lado a otro, y la impaciencia no te deja terminar las cosas. Tu "
                "originalidad florece cuando le das un foco.",
    },
    ("Mercury", "Neptune"): {
        "conj": "Piensas en imágenes y tienes un don poético y una fuerte intuición; revisar los hechos vuelve "
                "confiable este don.",
        "soft": "La imaginación y la intuición te sugieren soluciones; se te dan bien la creatividad, la música y "
                "una comprensión fina de la gente.",
        "hard": "Tus pensamientos pueden ser difusos y tus palabras imprecisas. Anota lo importante y verifica lo "
                "que escuchaste: así la intuición se vuelve clara.",
    },
    ("Mercury", "Pluto"): {
        "conj": "Tienes una mente penetrante y fuerza para convencer; ves el fondo de las cosas y rara vez te "
                "conformas con la superficie.",
        "soft": "Sabes investigar a fondo y hablar de forma convincente; se te dan bien el análisis y la "
                "psicología.",
        "hard": "Tus pensamientos a veces se fijan demasiado en una sola cosa, y tus palabras suenan más duras de "
                "lo que querías. La fuerza de tu mente crece cuando no necesitas ganar.",
    },
    ("Mercury", "Ascendant"): {
        "conj": "Transmites agilidad mental y sociabilidad, y tu mente es tu carta de presentación.",
        "soft": "Encuentras con facilidad un terreno común con la gente y te expresas con claridad.",
        "hard": "Lo que piensas y cómo te entienden a veces no coinciden; las palabras claras te ayudan a evitar "
                "malentendidos.",
    },
    ("Mercury", "Medium_Coeli"): {
        "conj": "Tu vocación está ligada a las palabras, el conocimiento o la comunicación.",
        "soft": "El conocimiento y la capacidad de hablar ayudan a tu trabajo.",
        "hard": "Puede costarte encontrar cómo aplicar tus conocimientos en tu profesión; ayudan un plan claro y "
                "la paciencia.",
    },
    ("Venus", "Mars"): {
        "conj": "Tienes pasión y atractivo; en el amor necesitas tanto ternura como fuego.",
        "soft": "Unes la ternura y la pasión en armonía; te resulta fácil mostrar tus sentimientos y que te "
                "correspondan.",
        "hard": "El deseo y el sentimiento no siempre coinciden; en tus relaciones hay chispas, y una "
                "conversación honesta te ayuda a encontrar la armonía.",
    },
    ("Venus", "Jupiter"): {
        "conj": "Tienes generosidad y hospitalidad, amas los placeres de la vida y tienes suerte en el amor y la "
                "amistad.",
        "soft": "Tienes buena voluntad y generosidad; la gente te responde con calidez.",
        "hard": "Tiendes a los excesos en el gasto o en el placer y puedes idealizar el amor; la moderación hace "
                "que la alegría dure.",
    },
    ("Venus", "Saturn"): {
        "conj": "En el amor tienes seriedad y lealtad; abres tus sentimientos despacio, pero por mucho tiempo.",
        "soft": "En las relaciones la gente puede contar con tu entrega; construyes el amor sobre la confianza y "
                "valoras la calidad más que la cantidad.",
        "hard": "Puede costarte creer que te aman tal como eres. La experiencia y la madurez derriten poco a poco "
                "esa cautela, y el amor se vuelve tranquilo y confiable.",
    },
    ("Venus", "Uranus"): {
        "conj": "Te atraen las personas y las relaciones poco comunes; valoras la libertad incluso en el amor.",
        "soft": "Unes el apego y la independencia; el amor llega de forma inesperada y trae frescura.",
        "hard": "Anhelas la cercanía y al mismo tiempo temes perder tu libertad. Las mejores relaciones para ti "
                "son las que dejan espacio a las dos necesidades.",
    },
    ("Venus", "Neptune"): {
        "conj": "Tienes un lado romántico y soñador, con un gusto artístico fino; mirar sin lentes color de rosa "
                "protege tus sentimientos.",
        "soft": "Tienes ternura, compasión y creatividad; sientes la belleza, la música y el arte.",
        "hard": "Tiendes a idealizar el amor. Una mirada honesta a la persona que tienes al lado protege tus "
                "sentimientos y hace el amor más profundo.",
    },
    ("Venus", "Pluto"): {
        "conj": "Amas con profundidad y pasión, y las relaciones te cambian de raíz.",
        "soft": "Tus sentimientos son fuertes y profundos; el amor te permite renovarte.",
        "hard": "El amor puede traer celos o dependencia. La fuerza de tus sentimientos se vuelve sanadora cuando "
                "sueltas el control y eliges la confianza.",
    },
    ("Venus", "Ascendant"): {
        "conj": "Tienes encanto y un trato amable, y sabes agradar; la belleza y el gusto son parte de tu imagen.",
        "soft": "Causas una impresión agradable y encuentras con facilidad un terreno común.",
        "hard": "Agradar te importa; ayuda recordar que tienes valor incluso cuando no te adaptas a los demás.",
    },
    ("Venus", "Medium_Coeli"): {
        "conj": "Tu vocación puede estar ligada a la belleza, el arte o el trabajo con personas, y tu encanto "
                "ayuda a tu carrera.",
        "soft": "Tu amabilidad y tu gusto ayudan en tu profesión, y las relaciones con colegas salen bien.",
        "hard": "La vida personal y la carrera a veces compiten; buscas una manera de unir el amor y el trabajo.",
    },
    ("Mars", "Jupiter"): {
        "conj": "Tienes mucha energía y entusiasmo; emprendes cosas grandes, y un plan te ayuda a llevarlas hasta "
                "el final.",
        "soft": "Tienes energía, audacia y suerte en la acción, y tu entusiasmo se contagia.",
        "hard": "Tiendes a la prisa y al riesgo. Tu impulso trae éxito cuando planeas con antelación.",
    },
    ("Mars", "Saturn"): {
        "conj": "Tienes persistencia y resistencia, aunque el miedo o el deber a veces frenan tu energía; paso a "
                "paso logras muchísimo.",
        "soft": "Puedes trabajar largo rato y con concentración; la disciplina vuelve tu energía notablemente "
                "eficaz.",
        "hard": "Parece que pisas el acelerador y el freno al mismo tiempo. Cuando actúas poco a poco y con un "
                "plan, la irritación y el cansancio pasan.",
    },
    ("Mars", "Uranus"): {
        "conj": "Actúas con audacia y de forma inesperada; necesitas libertad de acción.",
        "soft": "Tienes inventiva en la acción y reaccionas rápido a los cambios; las decisiones audaces te salen "
                "bien.",
        "hard": "Tiendes a las acciones impulsivas. El cuidado con la velocidad, el riesgo y las máquinas protege "
                "tu valentía.",
    },
    ("Mars", "Neptune"): {
        "conj": "Tu energía se alimenta de la inspiración; actúas mejor por un sueño o para ayudar a otros.",
        "soft": "Sabes actuar con intuición y creatividad; tu energía rinde bien en el arte, el baile o el "
                "servicio.",
        "hard": "Tu energía puede ser inestable y tus metas borrosas. Una meta clara y el descanso te ayudan a no "
                "dispersar tus fuerzas.",
    },
    ("Mars", "Pluto"): {
        "conj": "Tienes una fuerza de voluntad y un aguante enormes; no te echas atrás, y eres capaz de cambios "
                "profundos.",
        "soft": "Tienes persistencia y fuerza, y en las situaciones difíciles sabes reponerte.",
        "hard": "Puedes toparte con una rivalidad feroz o con tu propia ira. Tu fuerza se vuelve creadora cuando "
                "la diriges de forma consciente.",
    },
    ("Mars", "Ascendant"): {
        "conj": "Transmites energía y decisión; actúas de forma directa y no te gusta esperar.",
        "soft": "Muestras iniciativa y energía, y la gente ve en ti fuerza y confianza.",
        "hard": "Tu fuerza a veces sale con brusquedad o en discusiones con otros; la calma la vuelve más "
                "convincente.",
    },
    ("Mars", "Medium_Coeli"): {
        "conj": "Tienes ambición y persistencia en tu carrera; necesitas un trabajo donde puedas actuar y guiar.",
        "soft": "Tu energía encuentra uso con facilidad en tu profesión, y sabes alcanzar tus metas.",
        "hard": "Las ambiciones de carrera pueden chocar con las autoridades o con asuntos de familia; aprendes a "
                "defender tu posición con sabiduría.",
    },
    ("Jupiter", "Saturn"): {
        "conj": "Unes el optimismo y la cautela; llevas a cabo los grandes planes despacio, pero de verdad.",
        "soft": "Sabes unir la fe y el sentido común, y tu crecimiento es estable y bien medido.",
        "hard": "El deseo de crecer y el miedo al riesgo tiran hacia lados distintos; el equilibrio llega con la "
                "confianza en los pasos graduales.",
    },
    ("Jupiter", "Uranus"): {
        "conj": "Anhelas la libertad y las oportunidades inesperadas, y la suerte suele llegar de repente.",
        "soft": "Tienes suerte con lo nuevo y lo poco común; las ideas audaces te abren puertas.",
        "hard": "Tiendes a las decisiones bruscas; vale la pena sopesar primero las oportunidades inesperadas.",
    },
    ("Jupiter", "Neptune"): {
        "conj": "Tienes idealismo, generosidad y espiritualidad; la fe y los sueños te inspiran a ti y a otros.",
        "soft": "Tienes compasión e imaginación creativa, y sabes inspirar a la gente.",
        "hard": "Tiendes a las ilusiones y al exceso de optimismo; una mirada sobria protege tus sueños.",
    },
    ("Jupiter", "Pluto"): {
        "conj": "Buscas grandes logros e influencia, y tienes fuerza para cambiar las circunstancias.",
        "soft": "Sabes aprovechar las oportunidades de cambio profundo y de crecimiento.",
        "hard": "El afán de éxito puede llevarte a los extremos; tu fuerza crece cuando sirve a buenos fines.",
    },
    ("Jupiter", "Ascendant"): {
        "conj": "Transmites optimismo y generosidad, y a menudo tienes suerte.",
        "soft": "Tienes un trato amable y abierto, así que la gente te ayuda con gusto.",
        "hard": "Tiendes a prometer mucho y a esperar mucho de los demás; la moderación hace convincente tu "
                "generosidad.",
    },
    ("Jupiter", "Medium_Coeli"): {
        "conj": "Tienes suerte en tu carrera; puedes ganar autoridad y reconocimiento.",
        "soft": "Tu profesión está ligada al crecimiento y a las oportunidades, y avanzas con facilidad.",
        "hard": "Te pones metas altas en la carrera; ir paso a paso trae un éxito real.",
    },
    ("Saturn", "Uranus"): {
        "conj": "Unes el amor por el orden y el amor por lo nuevo; sabes convertir las ideas audaces en un "
                "trabajo real.",
        "soft": "Sabes renovar lo viejo sin destruirlo; la disciplina y la originalidad trabajan juntas.",
        "hard": "La necesidad de estabilidad y el deseo de cambio discuten; aprendes a cambiar poco a poco.",
    },
    ("Saturn", "Neptune"): {
        "conj": "Sabes darles forma a los sueños; los ideales se cumplen con paciencia y trabajo.",
        "soft": "Unes el realismo y la imaginación, y se te da bien llevar a cabo planes creativos o "
                "espirituales.",
        "hard": "Los sueños chocan con la realidad, y los miedos pueden ser difusos; ayudan los límites claros y "
                "un plan.",
    },
    ("Saturn", "Pluto"): {
        "conj": "Tienes un aguante enorme; puedes atravesar tiempos difíciles y reconstruir.",
        "soft": "Puedes trabajar largo y a fondo, y tu fuerza está en la persistencia.",
        "hard": "Puedes sentir la presión de las circunstancias; una vez vivida, te curte y te da más fuerza.",
    },
    ("Saturn", "Ascendant"): {
        "conj": "Transmites seriedad y reserva, y la gente te ve como alguien confiable.",
        "soft": "Transmites serenidad y responsabilidad, así que la gente confía en ti.",
        "hard": "Puede costarte relajarte con otras personas; la soltura en las relaciones llega con los años y "
                "la experiencia.",
    },
    ("Saturn", "Medium_Coeli"): {
        "conj": "Tienes ambición y sentido de la responsabilidad; tu carrera se construye despacio pero con "
                "solidez.",
        "soft": "Construyes tu carrera con persistencia y coherencia, y la autoridad llega con merecimiento.",
        "hard": "El camino al reconocimiento pide paciencia; los obstáculos en la carrera te enseñan resiliencia.",
    },
    ("Uranus", "Neptune"): {
        "all": "Este aspecto dura años y describe a toda una generación: el deseo de unir la libertad, la "
               "tecnología nueva y la búsqueda espiritual.",
    },
    ("Uranus", "Pluto"): {
        "all": "Este aspecto dura años y describe a toda una generación: un tiempo de cambios bruscos, cuando lo "
               "viejo se va para dejar lugar a lo nuevo.",
    },
    ("Neptune", "Pluto"): {
        "all": "Este aspecto dura décadas y describe a varias generaciones: una renovación silenciosa y profunda "
               "de los valores y de la fe.",
    },
    ("Uranus", "Ascendant"): {
        "conj": "Transmites independencia y algo poco común; necesitas libertad para ser tú.",
        "soft": "Tienes originalidad y te adaptas con facilidad a los cambios.",
        "hard": "Tu comportamiento puede ser imprevisible y tus relaciones cambiantes; necesitas personas que "
                "acepten tu libertad.",
    },
    ("Uranus", "Medium_Coeli"): {
        "conj": "Tu carrera es poco convencional y cambiante; necesitas libertad en tu profesión.",
        "soft": "Puedes innovar en tu profesión, y los cambios te traen éxito.",
        "hard": "Los giros bruscos en la carrera o en casa te enseñan flexibilidad.",
    },
    ("Neptune", "Ascendant"): {
        "conj": "Transmites suavidad, misterio y sensibilidad, y absorbes con facilidad el ánimo de los demás.",
        "soft": "Atraes a la gente con tu suavidad y tu creatividad; perciben tu compasión.",
        "hard": "La gente puede ver en ti algo distinto de lo que eres, y tú en ella; importa marcar tus límites "
                "con claridad.",
    },
    ("Neptune", "Medium_Coeli"): {
        "conj": "Te atrae una vocación creativa o espiritual, o el servicio a las personas.",
        "soft": "Tu imaginación y tu compasión encuentran uso en tu profesión.",
        "hard": "Tu camino profesional puede no estar claro; una meta clara te ayuda a no perder el rumbo.",
    },
    ("Pluto", "Ascendant"): {
        "conj": "Transmites fuerza y magnetismo; es difícil no notarte.",
        "soft": "Tienes fuerza interior e influencia sobre la gente.",
        "hard": "Las relaciones pueden incluir una lucha por la influencia; tu fuerza se muestra mejor a través "
                "del dominio de ti.",
    },
    ("Pluto", "Medium_Coeli"): {
        "conj": "Buscas influencia y eres capaz de grandes logros en tu carrera.",
        "soft": "Sabes transformar tu trabajo y provocar cambios profundos.",
        "hard": "Tu carrera pasa por crisis y luchas por la influencia; te dan más fuerza.",
    },
    ("Sun", "Chiron"): {
        "conj": "Tu punto sensible está ligado a la autoestima y al derecho a ser tú; después de vivir ese dolor, "
                "sabes ayudar a otros a creer en sí.",
        "soft": "Sabes convertir tu propio dolor en sabiduría; la gente percibe en ti apoyo y comprensión.",
        "hard": "La duda sobre tu propio valor a veces vuelve. Al aceptar tu vulnerabilidad no pierdes fuerza: la "
                "ganas.",
    },
    ("Moon", "Chiron"): {
        "conj": "Tus sentimientos se hieren con facilidad, y las viejas heridas emocionales se hacen sentir mucho "
                "tiempo; a la vez, sientes una compasión profunda por los demás.",
        "soft": "Tienes sensibilidad para el dolor ajeno y sabes consolar; tus propias vivencias se vuelven una "
                "fuente de compasión.",
        "hard": "La necesidad de cuidado y el miedo al rechazo pueden doler. La sanación llega cuando aprendes a "
                "cuidarte como cuidas a los demás.",
    },
    ("Mercury", "Chiron"): {
        "conj": "Quizá te costó tomar la palabra o aprender, pero justamente por eso sabes explicar lo "
                "complicado y escuchar a los demás.",
        "soft": "Tus palabras pueden sanar; se te dan bien el consejo, la orientación y el apoyo a través de la "
                "conversación.",
        "hard": "Te duele la crítica a tus ideas y tus palabras; la confianza llega cuando te permites "
                "equivocarte.",
    },
    ("Venus", "Chiron"): {
        "conj": "En el amor tienes un lado vulnerable y temes que no te acepten; después de atravesar ese dolor, "
                "aprendes a amar con profundidad y sinceridad.",
        "soft": "Sabes amar con comprensión y aceptar a las personas con sus heridas; tus relaciones pueden "
                "sanar.",
        "hard": "Viejas decepciones amorosas o la duda sobre tu propio atractivo pueden doler; quererte se vuelve "
                "la clave de la cercanía.",
    },
    ("Mars", "Chiron"): {
        "conj": "Defenderte o mostrar tu fuerza puede costarte; una vez que lo aprendes, proteges a quienes lo "
                "tienen más difícil.",
        "soft": "Sabes actuar donde otros sufren, y tu valentía ayuda a la gente a atravesar las dificultades.",
        "hard": "La ira y la impotencia pueden turnarse; una acción tranquila y constante sana mejor que la "
                "pelea.",
    },
    ("Jupiter", "Chiron"): {
        "conj": "Buscas sentido en el dolor que viviste y sabes inspirar a otros a sanar.",
        "soft": "La fe y el optimismo te ayudan a sanar tus heridas; puedes ser una buena guía para otros.",
        "hard": "Puedes dudar de tu propia fe o de tu conocimiento; la sabiduría llega cuando aceptas que no todo "
                "tiene respuesta.",
    },
    ("Saturn", "Chiron"): {
        "conj": "Las heridas ligadas a los límites y la severidad se vuelven, con el tiempo, tu apoyo y tu fuerza "
                "profesional.",
        "soft": "Trabajas con paciencia tus puntos débiles y ayudas a otros a hacer lo mismo.",
        "hard": "El miedo al fracaso y la sensación de no ser suficiente pueden frenarte; la paciencia contigo "
                "levanta poco a poco esa presión.",
    },
    ("Uranus", "Chiron"): {
        "conj": "Tu vulnerabilidad está ligada a la sensación de no ser como los demás; una vez que lo aceptas, "
                "ayudas a otros a ser quienes son.",
        "soft": "Los enfoques poco convencionales te ayudan a sanar y a apoyar a otros.",
        "hard": "Los cambios repentinos pueden doler; la flexibilidad y la aceptación de lo inesperado te dan "
                "más resiliencia.",
    },
    ("Neptune", "Chiron"): {
        "conj": "Tienes una compasión profunda y sientes el dolor ajeno como propio; importa proteger tus propios "
                "límites.",
        "soft": "La creatividad, la música o la práctica espiritual ayudan a sanar heridas, las tuyas y las "
                "ajenas.",
        "hard": "Tiendes a rescatar a otros a costa de ti; la sanación llega cuando ves la línea entre ayudar y "
                "sacrificarte.",
    },
    ("Pluto", "Chiron"): {
        "conj": "Atravesaste un dolor profundo y puedes sostener a otros en las crisis más duras.",
        "soft": "Sabes convertir las heridas en fuerza, y tu sanación puede ser profunda y duradera.",
        "hard": "Las viejas heridas pueden volver en una crisis, y cada vez sales de ella con una renovación.",
    },
    ("Ascendant", "Chiron"): {
        "conj": "Tu vulnerabilidad se nota en tu manera de mostrarte; es tu honestidad sobre tus puntos débiles "
                "lo que acerca a la gente.",
        "soft": "La gente percibe comprensión en ti y viene a buscar apoyo.",
        "hard": "Te duele cómo te ven los demás, y las viejas heridas reviven en las relaciones; aceptarte sana "
                "poco a poco.",
    },
    ("Medium_Coeli", "Chiron"): {
        "conj": "Tu vocación puede estar ligada a ayudar, sanar o acompañar a otros en su crecimiento.",
        "soft": "Tu propia experiencia de superar dificultades se vuelve tu fuerza profesional.",
        "hard": "Las dudas sobre tu lugar en la profesión o en la familia pueden doler; el camino se encuentra "
                "con un trabajo que ayuda a otros.",
    },
    ("Sun", "Mean_Lilith"): {
        "conj": "Llevas dentro una rebeldía y una fuerza que tu entorno no siempre acepta; te importa ser tú sin "
                "pedir permiso.",
        "soft": "Sabes mostrar tu lado incómodo y rebelde de forma creativa y sin destruir.",
        "hard": "Los deseos ocultos chocan con cómo «deberías» ser; la honestidad contigo libera la tensión "
                "interior.",
    },
    ("Moon", "Mean_Lilith"): {
        "conj": "Tus sentimientos son fuertes e indomables; no te gusta que te digan qué sentir.",
        "soft": "Aceptas tus emociones de sombra y puedes hablar con honestidad de lo oculto.",
        "hard": "Quizá te avergüenzan tus propias necesidades o sentimientos; aceptarte te da más libertad.",
    },
    ("Mercury", "Mean_Lilith"): {
        "conj": "Dices lo que otros no se atreven a decir; tus ideas pueden ser provocadoras e incómodas.",
        "soft": "Sabes hablar de temas tabú con profundidad y tacto.",
        "hard": "Los pensamientos que escondes presionan por dentro; vale la pena encontrar maneras seguras de "
                "expresarlos.",
    },
    ("Venus", "Mean_Lilith"): {
        "conj": "En el amor te atrae lo prohibido y lo poco común; valoras la libertad del deseo.",
        "soft": "Sabes unir la ternura y la sensualidad sin avergonzarte de tus deseos.",
        "hard": "El deseo y lo aceptable pueden chocar; en el amor importa elegir lo que te nutre, no lo que te "
                "agota.",
    },
    ("Mars", "Mean_Lilith"): {
        "conj": "Tienes una energía y una pasión fuertes e indomables; no soportas los límites.",
        "soft": "Sabes canalizar la pasión y la ira en una acción audaz y creativa.",
        "hard": "La ira reprimida puede estallar de forma inesperada; ayudan el movimiento, el deporte y las "
                "conversaciones honestas.",
    },
    ("Jupiter", "Mean_Lilith"): {
        "conj": "Anhelas la libertad de pensamiento y no aceptas las reglas ajenas solo porque sí.",
        "soft": "Sabes ampliar los límites de lo permitido de maneras que te benefician a ti y a otros.",
        "hard": "Tiendes a los extremos en la búsqueda de libertad o de placer; la moderación te protege.",
    },
    ("Saturn", "Mean_Lilith"): {
        "conj": "Frenas tus propios deseos con demasiada severidad; permitirte desear es un paso importante para "
                "ti.",
        "soft": "Sabes trabajar con disciplina tus lados de sombra y convertirlos en fuerza.",
        "hard": "Las reglas y las prohibiciones presionan tus deseos; la madurez llega cuando eliges tus propios "
                "límites.",
    },
    ("Uranus", "Mean_Lilith"): {
        "conj": "La rebeldía está en tu naturaleza: anhelas liberarte de cualquier marco.",
        "soft": "Tu independencia te ayuda a mostrar con audacia lo oculto.",
        "hard": "Los arranques hacia la libertad pueden ser destructivos; importa no romperlo todo de una vez.",
    },
    ("Neptune", "Mean_Lilith"): {
        "conj": "Tus deseos secretos están envueltos en sueños; importa distinguir la fantasía de la realidad.",
        "soft": "Sabes expresar lo oculto a través del arte, las imágenes y los símbolos.",
        "hard": "Puedes engañarte sobre tus propios deseos; la claridad te protege de las dependencias.",
    },
    ("Pluto", "Mean_Lilith"): {
        "conj": "Tienes una fuerza de sombra profunda y deseos intensos; piden un manejo consciente.",
        "soft": "No te asustan los lados oscuros de la psique, y sabes transformarlos.",
        "hard": "Las pasiones y el afán de control pueden ser destructivos; la fuerza llega con la conciencia.",
    },
    ("Ascendant", "Mean_Lilith"): {
        "conj": "Transmites misterio y algo poco común que no cabe en ningún marco.",
        "soft": "Tu originalidad y tu libertad interior atraen a la gente.",
        "hard": "Quizá escondes en público quién eres de verdad o atraes parejas difíciles; la sinceridad hace "
                "más fáciles las relaciones.",
    },
    ("Medium_Coeli", "Mean_Lilith"): {
        "conj": "Buscas una profesión donde puedas romper las reglas y seguir tu propio camino.",
        "soft": "Tu independencia ayuda a tu carrera; no te asustan las decisiones poco convencionales.",
        "hard": "La carrera y los deseos ocultos pueden chocar; importa no sacrificarte por las expectativas "
                "ajenas.",
    },
    ("Sun", "Mean_North_Lunar_Node"): {
        "conj": "Tu camino de crecimiento coincide con la expresión de ti: cuanto más plenamente eres tú, mejor "
                "avanzas.",
        "soft": "Tus fortalezas sostienen tu desarrollo; avanzas por tu camino con naturalidad.",
        "hard": "Los deseos personales y la dirección de crecimiento a veces se separan; vale la pena buscar una "
                "manera de unirlos.",
    },
    ("Moon", "Mean_North_Lunar_Node"): {
        "conj": "Tu desarrollo está ligado a los sentimientos y al cuidado; la intuición te muestra el camino "
                "correcto.",
        "soft": "Tus sentimientos sostienen tu camino; percibes hacia dónde ir.",
        "hard": "Los hábitos y las necesidades emocionales tiran hacia atrás; el crecimiento pide salir con "
                "suavidad de tu zona de comodidad.",
    },
    ("Mercury", "Mean_North_Lunar_Node"): {
        "conj": "Tu desarrollo está ligado al aprendizaje, las palabras y la comunicación.",
        "soft": "El conocimiento y la capacidad de hablar te ayudan a seguir tu camino.",
        "hard": "Las maneras de pensar de siempre pueden frenar tu crecimiento; el conocimiento nuevo abre el "
                "camino.",
    },
    ("Venus", "Mean_North_Lunar_Node"): {
        "conj": "El amor, la belleza y las relaciones son una parte importante de tu camino de crecimiento.",
        "soft": "Las relaciones y los valores sostienen tu desarrollo.",
        "hard": "Las preferencias de siempre en las relaciones pueden tirar hacia atrás; el crecimiento llega con "
                "valores nuevos.",
    },
    ("Mars", "Mean_North_Lunar_Node"): {
        "conj": "Tu camino pide valentía y acciones decididas.",
        "soft": "Tu energía y tu valentía trabajan con facilidad para tu desarrollo.",
        "hard": "Las viejas maneras de pelear estorban el crecimiento; vale la pena buscar nuevas maneras de "
                "actuar.",
    },
    ("Jupiter", "Mean_North_Lunar_Node"): {
        "conj": "El crecimiento y las oportunidades nuevas son tu camino; la suerte llega cuando avanzas.",
        "soft": "La suerte y el apoyo de la gente te ayudan en tu camino de desarrollo.",
        "hard": "El exceso de optimismo o la búsqueda del camino fácil pueden desviarte.",
    },
    ("Saturn", "Mean_North_Lunar_Node"): {
        "conj": "Tu desarrollo pide madurez y responsabilidad; los frutos llegan con el tiempo.",
        "soft": "La disciplina te ayuda a avanzar con confianza por tu camino.",
        "hard": "Los límites y los miedos frenan tu desarrollo; la paciencia te ayuda a superarlos.",
    },
    ("Uranus", "Mean_North_Lunar_Node"): {
        "conj": "Tu camino está ligado a lo nuevo, a la libertad y a los cambios inesperados.",
        "soft": "Los cambios y las ideas nuevas te ayudan a desarrollarte.",
        "hard": "Los cambios repentinos pueden desviarte; importa no perder la dirección.",
    },
    ("Neptune", "Mean_North_Lunar_Node"): {
        "conj": "Tu camino está ligado a la espiritualidad, la creatividad o la compasión.",
        "soft": "La intuición y la inspiración te muestran hacia dónde seguir.",
        "hard": "Las ilusiones pueden sacarte del camino; la claridad te ayuda a no perderte.",
    },
    ("Pluto", "Mean_North_Lunar_Node"): {
        "conj": "Tu camino pasa por una transformación profunda.",
        "soft": "Las crisis se vuelven para ti puntos de crecimiento y renovación.",
        "hard": "Una lucha por el control puede distraerte de tu desarrollo; la capacidad de soltar abre el "
                "camino.",
    },
    ("Ascendant", "Mean_North_Lunar_Node"): {
        "conj": "Tu desarrollo está ligado a tu manera de mostrarte en el mundo.",
        "soft": "La gente y las amistades nuevas te ayudan a avanzar.",
        "hard": "Tu imagen y tu dirección de crecimiento se separan; vale la pena escucharte a ti y no a las "
                "expectativas ajenas.",
    },
    ("Medium_Coeli", "Mean_North_Lunar_Node"): {
        "conj": "Tu camino está ligado a tu vocación y a tu lugar en el mundo.",
        "soft": "La carrera y la vocación sostienen tu desarrollo con naturalidad.",
        "hard": "La carrera y la familia tiran hacia lados distintos; tu camino de crecimiento pasa entre ellas.",
    },
    ("Mean_North_Lunar_Node", "Chiron"): {
        "conj": "Sanar tus propias heridas es una parte importante de tu camino de crecimiento.",
        "soft": "La experiencia de atravesar el dolor te ayuda a avanzar.",
        "hard": "Las viejas heridas pueden frenar tu crecimiento; al trabajar con ellas abres el camino.",
    },
    ("Mean_North_Lunar_Node", "Mean_Lilith"): {
        "conj": "Aceptar tus deseos ocultos es parte de tu desarrollo.",
        "soft": "Tu originalidad te ayuda a seguir tu propio camino.",
        "hard": "Los deseos ocultos pueden distraerte de tu camino; la conciencia te ayuda a elegir.",
    },
    ("Chiron", "Mean_Lilith"): {
        "conj": "Tu vulnerabilidad y tus deseos ocultos están muy ligados; cuanta más suavidad tengas con los "
                "dos, menos duelen.",
        "soft": "Sabes hablar con comprensión de lo doloroso y lo prohibido.",
        "hard": "Los deseos ocultos y las viejas heridas se alimentan entre sí; la honestidad contigo rompe el "
                "círculo.",
    },
}

# Cómo funciona el aspecto y en qué áreas de la vida (las casas de los dos puntos)
HOW = {
    "conjunction": "Una conjunción los funde en uno: actúan juntos y se refuerzan, así que cuesta distinguirlos, "
                   "incluso para ti.",
    "trine": "Un trígono es un apoyo natural: estas necesidades se ayudan sin esfuerzo. Justamente por eso un "
             "recurso así es fácil de pasar por alto y de no aprovechar del todo.",
    "sextile": "Un sextil es una oportunidad: estas necesidades se llevan bien, pero solo se activan cuando las "
               "unes de forma consciente.",
    "square": "Una cuadratura es fricción interior: estas necesidades se estorban, y es esa misma incomodidad la "
              "que te empuja a actuar y a cambiar.",
    "opposition": "Una oposición es un balancín: estas necesidades tiran en direcciones opuestas, y a menudo notas "
                  "una de ellas en otras personas: tu pareja, tus colegas, tu familia.",
}
PLACES = {
    "square": [
        "Una cuadratura es una fricción que te empuja a actuar. La sientes {s1} ({p1}), y resuena {s2} ({p2}): "
        "una decisión en un área toca la otra.",
        "En una cuadratura las necesidades se estorban, y en la vida se ve de forma concreta: {s1} ({p1}) quieres "
        "una cosa, y {s2} ({p2}), otra. Aquí hay que inventar un acuerdo, y justamente así creces.",
        "La tensión de esta cuadratura tiene dirección: lo que pasa {s2} ({p2}) toca una y otra vez tu vida {s1} "
        "({p1}). Esos choques no son un defecto, sino el lugar donde más rápido aprendes.",
    ],
    "opposition": [
        "Una oposición funciona como un balancín entre dos áreas: {s1} ({p1}) y {s2} ({p2}). Cuando te vuelcas en "
        "una, la otra te recuerda que existe.",
        "En una oposición a menudo ves un lado en otras personas: {s2} ({p2}) alguien parece encarnar lo que en "
        "realidad también es tuyo, mientras que {s1} ({p1}) sostienes tu propio lado. El equilibrio llega cuando "
        "aceptas los dos como tuyos.",
        "Aquí dos áreas de la vida tiran hacia lados distintos: {s1} ({p1}) y {s2} ({p2}). No tienes que elegir "
        "una: el camino maduro es turnarte entre ellas de forma consciente y tender un puente.",
    ],
    "trine": [
        "Un trígono es un apoyo natural: lo que sale bien {s1} ({p1}) ayuda con facilidad también {s2} ({p2}). Un "
        "recurso así es fácil de dar por sentado.",
        "Entre estas áreas fluye la facilidad: {s1} ({p1}) y {s2} ({p2}) a menudo tienes suerte sin mucho esfuerzo. "
        "Un trígono da un talento, no una garantía: se abre cuando se usa.",
        "Un trígono une dos áreas, {s1} ({p1}) y {s2} ({p2}), y se sostienen como dos manos acostumbradas a "
        "trabajar juntas.",
    ],
    "sextile": [
        "Un sextil es una puerta abierta que tienes que cruzar tú: las oportunidades surgen donde se encuentran dos "
        "áreas, {s1} ({p1}) y {s2} ({p2}).",
        "Un sextil da una oportunidad, no un regalo: cuando unes de forma consciente dos áreas, {s1} ({p1}) y {s2} "
        "({p2}), las cosas salen notablemente más fáciles.",
        "Un sextil es un ayudante silencioso: no llama la atención, pero {s1} ({p1}) y {s2} ({p2}) sugiere "
        "soluciones si recuerdas que está ahí.",
    ],
    "conjunction": [
        "Una conjunción funde estas fuerzas en una, aunque están en el límite de dos casas, así que actúan tanto "
        "{s1} ({p1}) como {s2} ({p2}).",
    ],
}
SAME_HOUSE = "Los dos puntos están en la casa {nth}, así que todo esto se despliega ante todo {s}."
CONJ_SAME_HOUSE = [
    "Una conjunción funde estas dos fuerzas en una, y se nota con más claridad {s} (casa {nth}).",
    "Estos puntos actúan como un todo, y se ve sobre todo {s} (casa {nth}): ahí no se pueden distinguir, ni "
    "siquiera para ti.",
    "Fundidas, estas fuerzas actúan ante todo {s} (casa {nth}).",
]
POINT_LABEL = "{n}, casa {nth}"
ANGLE_LABEL = "{n}, inicio de la casa {nth}"
GENERATION_NOTE = ("Todas las personas nacidas en los mismos años que tú tienen este aspecto de los planetas lentos; "
                   "lo vuelven personal las casas en las que cae.")
ORB_EXACT = [
    "El orbe es de apenas {orb}°: es uno de los motivos centrales de tu carta, y lo sientes todo el tiempo, no de "
    "vez en cuando.",
    "El aspecto es casi exacto (orbe {orb}°), así que su efecto se nota en tu vida todo el tiempo.",
    "Con un orbe de {orb}°, este aspecto funciona sin pausa, como una melodía de fondo.",
]
ORB_WIDE = "El orbe de {orb}° es bastante amplio: el aspecto se activa más bien en situaciones concretas."

# Un paso práctico: para un aspecto tenso, el del punto más pesado; para uno armónico, el del más personal
STEP_HARD = {
    "Sun": "elige a favor de tu propio camino, al menos en cosas pequeñas, y no esperes a que todos estén de acuerdo",
    "Moon": "antes de reaccionar, date un minuto y pregúntate qué sientes ahora y qué necesitas",
    "Mercury": "habla en voz alta o en papel los pensamientos que chocan, y verás dónde está el conflicto real y "
               "dónde son solo palabras",
    "Venus": "di lo que quieres de forma directa, sin esperar a que lo adivinen, y no compres la paz a costa de ti",
    "Mars": "convierte la irritación en acción (movimiento, deporte, una tarea concreta) y no en una discusión",
    "Jupiter": "antes de una promesa o una compra nueva, pregúntate si tendrás tiempo y fuerzas para ella",
    "Saturn": "divide lo que te asusta en pasos pequeños, y reconócete cada uno",
    "Uranus": "reserva con antelación un espacio para la libertad, para no tener que arrancarla con una ruptura "
              "repentina",
    "Neptune": "revisa los hechos y pon los acuerdos por escrito, sobre todo donde tienes muchas ganas de creer",
    "Pluto": "nota dónde intentas controlarlo todo, y suelta al menos una cosa",
    "Ascendant": "permítete que te vean tal como eres, sin adaptarte a las expectativas",
    "Medium_Coeli": "separa tu valor de las calificaciones y los cargos, y ponte metas que de verdad sean tuyas",
    "Mean_North_Lunar_Node": "da un paso en una dirección poco habitual para ti, aunque una vieja costumbre tire "
                             "hacia atrás",
    "Chiron": "habla de lo que duele con personas de confianza, en lugar de aguantarlo en silencio",
    "Mean_Lilith": "nota los deseos que te avergüenzan, y pregúntate qué necesidad real llevan dentro",
}
STEP_SOFT = {
    "Sun": "emprende cosas donde puedas ser tú, porque aquí el apoyo te llega con facilidad",
    "Moon": "confía en tus sentimientos al elegir personas y lugares, porque aquí rara vez te fallan",
    "Mercury": "usa las palabras (escribe, explica, negocia), porque aquí la gente te escucha bien",
    "Venus": "apóyate en tu encanto y tu gusto, porque algo bien presentado avanza con más facilidad",
    "Mars": "toma la iniciativa primero, porque aquí la energía va al trabajo sin fricciones innecesarias",
    "Jupiter": "ponte metas más audaces de lo habitual, porque aquí la fe y el apoyo llegan con más facilidad",
    "Saturn": "planea a largo plazo, porque aquí la paciencia da un resultado confiable y visible",
    "Uranus": "prueba soluciones poco convencionales, porque aquí los movimientos inesperados suelen funcionar",
    "Neptune": "deja espacio a la creatividad y la intuición, porque aquí la inspiración llega sola",
    "Pluto": "emprende cambios profundos, porque aquí tienes fuerza para llevarlos hasta el final",
    "Ascendant": "muestra esta cualidad desde el principio, en los primeros encuentros, porque juega a favor de la "
                 "impresión que causas",
    "Medium_Coeli": "lleva esta facilidad a tu trabajo, porque otros la notan y fortalece tu reputación",
    "Mean_North_Lunar_Node": "avanza en una dirección poco habitual para ti, porque aquí ese camino es más fácil "
                             "de lo que parece",
    "Chiron": "comparte tu propia experiencia de haber salido adelante, porque aquí es justamente lo que mejor "
              "ayuda a otros",
    "Mean_Lilith": "permítete desobedecer donde sea seguro, porque aquí tu fuerza real se acepta con más facilidad",
}
STEP_SPARE_HARD = [
    "cuando se active esta tensión, nombra para ti las dos necesidades y busca un paso que tenga en cuenta a cada "
    "una, aunque sea un poco",
    "nota en qué situaciones se repite este conflicto, y decide de antemano cómo actuarás la próxima vez",
    "habla de esto con alguien de confianza: desde afuera a menudo se ve una solución que desde dentro no se ve",
]
STEP_SPARE_SOFT = [
    "recuerda cuándo esta facilidad ya te sacó de un apuro, y apóyate en ella de forma consciente en lo nuevo",
    "une estas dos áreas a propósito, no solo cuando pasa sola",
    "comparte esta habilidad con otras personas, porque así ves mejor su valor",
]
STEP_LEAD_HARD = ["Qué ayuda: ", "En la práctica: ", "Prueba esto: "]
STEP_LEAD_SOFT = ["Cómo aprovecharlo: ", "Para que el recurso funcione: ", "En la práctica: "]

# «¿Por qué?»
RULE = ("los {n} aspectos mayores con el orbe más pequeño (los orbes de la biblioteca), sin el Descendente, el IC ni "
        "la pareja Ascendente — MC")
