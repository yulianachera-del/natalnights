"""Textos en español del aspecto más cerrado del Sol, la Luna y el Ascendente (texts_big3_pairs.PAIR_DEEP, 26.12.2026).

Mismas claves: (punto, otro punto) → {"conj" | "soft" | "hard": (párrafo, paso para «Qué ayuda»)}. Un párrafo que
empieza repitiendo el ángulo («Marte forma un ángulo tenso con tu Sol: …») pierde ese comienzo cuando el puente ya
lo dijo (es_big3.drop_repeat), así que esos comienzos deben ser de una sola oración breve y terminar en dos puntos.
Sin adjetivos con género sobre quien lee: «tienes constancia», no «eres constante/a».
"""

PAIR_DEEP = {
    ("Sun", "Moon"): {
        "conj": ("El Sol y la Luna están juntos, lo que significa que naciste en Luna nueva: tu voluntad y tus "
                 "sentimientos hablan con una sola voz. Hay en ti una pieza entera, sabes lo que quieres y rara vez "
                 "vives con una división interior. La otra cara es que a veces te cuesta verte desde afuera: lo que "
                 "sientes lo tomas por la verdad. Esta combinación muestra su fuerza cuando contrastas tu certeza "
                 "interior con la mirada de personas de confianza.",
                 "antes de una decisión importante, pide la opinión de alguien que vea la situación de otra manera."),
        "soft": ("Lo que quieres y lo que necesitas para estar en paz van de acuerdo. Rara vez entras en guerra "
                 "contigo, así que te resulta más fácil recuperarte después de los tiempos difíciles y confiar en "
                 "tus propias decisiones. Los demás también notan esta armonía interior: cerca de ti se respira "
                 "calma. Para que siga funcionando, en los días difíciles importa hacer lo que de verdad te llena y "
                 "no solo lo que «deberías».",
                 "en los tiempos difíciles, vuelve a las cosas sencillas que a la vez te inspiran y te calman: es tu "
                 "camino más corto de vuelta al equilibrio."),
        "hard": ("El Sol y la Luna forman un ángulo tenso: lo que persigues y lo que necesitas para estar en paz a "
                 "menudo tiran en direcciones distintas. Por ejemplo, el trabajo te llama hacia adelante mientras "
                 "tus sentimientos piden casa y silencio, o al revés. Eso puede traer una sensación de estar entre "
                 "dos fuegos, o el cansancio de tener que elegir todo el tiempo. Se vuelve una fuerza cuando dejas de "
                 "preferir una cosa sobre la otra y buscas una solución con lugar para ambas: entonces la tensión se "
                 "convierte en un motor que te mantiene en marcha.",
                 "cuando tomes una decisión, hazte dos preguntas («¿Qué quiero?» y «¿Qué necesito para estar en "
                 "paz?») y busca la opción que responda a las dos."),
    },
    ("Sun", "Mercury"): {
        "conj": ("Cuando dos puntos se funden, actúan como uno: quién eres y lo que piensas y dices casi no se "
                 "pueden separar. Por eso tu voz suena convincente: no hay distancia entre tus palabras y tus "
                 "convicciones. La otra cara es que una crítica a una idea puede sentirse fácilmente como una "
                 "crítica a ti, y tu propio punto de vista puede parecer el único posible. Esta combinación muestra "
                 "su fuerza cuando usas las palabras a conciencia: escribes, explicas y convences, pero dejas lugar "
                 "a otra opinión.",
                 "cuando critiquen una idea tuya, recuérdate que se discute la idea y no a ti; para ponerte a "
                 "prueba, conversa con alguien sobre el punto de vista contrario."),
    },
    ("Sun", "Venus"): {
        "conj": ("El Sol y Venus se funden: el amor, la belleza y el don de llevarse bien pasan a ser parte de quien "
                 "eres. Te resulta natural caer bien, tener buen gusto y hacer más lindo el mundo a tu alrededor, y "
                 "la gente lo percibe. La otra cara es que el deseo de agradar a veces pesa más que tu propia "
                 "opinión, y puedes querer suavizar un conflicto a cualquier precio. La fuerza de esta combinación "
                 "está en un encanto que nunca te exige traicionarte: te quieren más cuando hablas con "
                 "sinceridad.",
                 "en las situaciones en las que quieres agradar a todos, decide primero qué piensas tú y luego busca "
                 "una manera amable de decirlo."),
    },
    ("Sun", "Mars"): {
        "conj": ("El Sol y Marte están fundidos: tu voluntad se convierte directamente en acción. Tienes energía de "
                 "sobra, determinación y espíritu competitivo, y te cuesta quedarte sin hacer nada. La otra cara es "
                 "la prisa, la brusquedad y las ganas de discutir donde se podía llegar a un acuerdo. Esta "
                 "combinación muestra su fuerza cuando tu fuego tiene una meta digna: un proyecto, un deporte, un "
                 "desafío que puedes ganar, y no una pelea con cada persona que se cruza.",
                 "dale a tu energía una salida física cada día (deporte, una caminata rápida, trabajo manual) y te "
                 "quedará más paciencia para las conversaciones."),
        "soft": ("Marte refuerza tu Sol: los deseos se convierten fácilmente en pasos. Tomas la iniciativa, tienes "
                 "aguante y puedes ponerte a trabajar sin dudar mucho, y los demás a menudo siguen tu ejemplo. Es un "
                 "recurso confiable, sobre todo en los proyectos nuevos y dondequiera que haga falta valor. Funciona "
                 "mejor cuando te fijas metas a conciencia en lugar de solo reaccionar a las circunstancias.",
                 "fíjate metas concretas con fecha: tu energía rinde más cuando sabe hacia dónde correr."),
        "hard": ("Marte forma un ángulo tenso con tu Sol: hay energía de sobra, pero se desborda con facilidad en "
                 "discusiones, prisa o una pelea con las circunstancias. Quizás has notado que te alteras con "
                 "facilidad, y después de un arranque te quedan el cansancio o el arrepentimiento. La razón es que "
                 "tu voluntad y tu manera de actuar no siempre coinciden: quieres una cosa, y tus manos ya están "
                 "haciendo otra. Se vuelve una fuerza cuando apuntas este fuego a una meta y no a las personas: "
                 "entonces eres capaz de grandes cosas.",
                 "cuando sientas un chispazo de irritación, date diez minutos de movimiento o de silencio antes de "
                 "responder."),
    },
    ("Sun", "Jupiter"): {
        "conj": ("El Sol y Júpiter están fundidos: tienes un optimismo natural, generosidad y fe en que las cosas "
                 "saldrán bien. La gente percibe tu gran corazón y acude a ti en busca de apoyo o inspiración, y las "
                 "puertas a menudo se abren justamente porque crees que se abrirán. La otra cara es la tendencia a "
                 "prometer más de lo que puedes cumplir y a subestimar el esfuerzo necesario. Se vuelve una fuerza "
                 "cuando tu gran visión va acompañada de un plan realista.",
                 "antes de aceptar un proyecto nuevo, calcula cuánto tiempo te llevará de verdad."),
        "soft": ("Júpiter respalda tu Sol: tienes optimismo y un espíritu generoso, y la ayuda a menudo llega justo "
                 "cuando crees en ella. Sabes ver el panorama completo e inspirar a otros. Es uno de los recursos más "
                 "generosos que puede tener una carta: te ayuda a aprender, a viajar y a crecer. Funciona mejor "
                 "cuando no te limitas a esperar la suerte sino que das pasos para salir a su encuentro.",
                 "anota las oportunidades que se te presentan, y cada mes elige una que de verdad vayas a usar."),
        "hard": ("Júpiter forma un ángulo tenso con tu Sol: tiendes a asumir demasiado, a soñar en grande y a "
                 "prometer con generosidad. Eso puede traer desilusión cuando la realidad no alcanza a tus planes, o "
                 "la sensación de que «podrías haber hecho más». La razón es que tu fe en lo posible va por delante "
                 "de tu sentido de los propios límites. Su fuerza nace del sentido de la medida: cuando tu gran "
                 "visión se apoya en un plan real, se convierte en un éxito real.",
                 "divide los planes grandes en pasos del tamaño de una semana, y celebra cada paso terminado, no solo "
                 "el resultado final."),
    },
    ("Sun", "Saturn"): {
        "conj": ("El Sol y Saturno están fundidos: hay en ti seriedad, sentido de la responsabilidad y, quizás, "
                 "una madurez que llegó temprano. Te cuesta permitirte la ligereza, y tu crítico interior puede ser "
                 "más duro que cualquiera de afuera. También tienes una constancia poco común: construyes despacio "
                 "pero para mucho tiempo, y con los años te conviertes en alguien en quien otros se apoyan. Se "
                 "vuelve una fuerza cuando aprendes a valorarte no solo por lo que logras; entonces la edad trae la "
                 "ligereza que faltaba en la juventud.",
                 "cada semana, señala una cosa que hiciste bien, en voz alta o en papel."),
        "soft": ("Saturno respalda tu Sol: tienes constancia, disciplina y la capacidad de llevar las cosas hasta el "
                 "final. No buscas caminos fáciles, y justamente por eso logras resultados estables, mientras la "
                 "gente te confía tareas de responsabilidad. Este recurso se fortalece con los años. Funciona mejor "
                 "cuando te fijas metas a largo plazo y te das tiempo para alcanzarlas.",
                 "fíjate metas a un año y a cinco años: la distancia larga es tu punto fuerte."),
        "hard": ("Saturno forma un ángulo tenso con tu Sol: en el camino hacia expresarte te topas con obstáculos, "
                 "dudas o exigencias estrictas, de afuera o de tu propio crítico interior. Quizás te pareció que el "
                 "derecho a ser tú había que ganárselo. Eso puede traer cansancio y la sensación de que el éxito te "
                 "cuesta más que a otros. Y es justamente ahí donde nace la fuerza: cada obstáculo que superas suma "
                 "madurez, y con los años te conviertes en alguien con quien se puede contar.",
                 "cuando oigas una voz interior que dice «no alcanza», pregúntate «¿De quién es esta voz?» y fija tu "
                 "propia medida, realista."),
    },
    ("Sun", "Uranus"): {
        "conj": ("El Sol y Urano están fundidos: tienes originalidad, independencia y no puedes vivir según el guion "
                 "de otro. Necesitas libertad, y la rutina te quita energía enseguida; los demás te ven como alguien "
                 "con una mirada fresca que trae cambios. La otra cara son los giros bruscos, cuando quieres cambiar "
                 "todo de una vez. Se vuelve una fuerza cuando tu rebeldía tiene una dirección: no cambias todo lo "
                 "que está a la vista sino lo que de verdad ya cumplió su tiempo.",
                 "antes de un cambio brusco, date una semana para comprobar si es un deseo de libertad o una huida de "
                 "una dificultad."),
        "soft": ("Urano respalda tu Sol: te resulta fácil ser tú aunque eso sea poco común. Tienes apertura a lo "
                 "nuevo, te adaptas rápido a los cambios y a menudo encuentras soluciones fuera de lo habitual. Este "
                 "recurso hace interesante tu compañía y te da libertad sin conflictos innecesarios. Funciona mejor "
                 "donde hay lugar para experimentar.",
                 "una vez al mes, prueba algo nuevo en el trabajo o en casa: para ti es una manera de recargar "
                 "energía."),
        "hard": ("Urano forma un ángulo tenso con tu Sol: el impulso de libertad y la necesidad de un suelo estable "
                 "se enganchan una y otra vez. La vida puede traer cambios repentinos, o puedes ser tú quien da un "
                 "giro brusco a sus planes cuando las cosas empiezan a sentirse demasiado estrechas. Eso puede traer "
                 "una sensación de inestabilidad y el cansancio de tantas vueltas. Se vuelve una fuerza cuando dejas "
                 "a conciencia un lugar para la libertad en tu vida: entonces no necesitas escapar de un aprieto de "
                 "un solo tirón violento.",
                 "crea en tu vida una «zona de libertad»: un proyecto, un pasatiempo o un tiempo en el que haces todo "
                 "a tu manera."),
    },
    ("Sun", "Neptune"): {
        "conj": ("El Sol y Neptuno están fundidos: tienes una imaginación fina, sensibilidad y una naturaleza "
                 "creativa. Captas con facilidad el ánimo de los demás y ves el mundo un poco distinto, con más "
                 "poesía, con más profundidad. La otra cara son los límites difusos: a veces cuesta saber dónde "
                 "terminan tus deseos y empiezan los de otro, y mantener tu propio rumbo. Su fuerza se muestra en el "
                 "trabajo creativo, en la ayuda a las personas y en todo lo que pide intuición, sobre todo cuando "
                 "tienes al lado un plan claro.",
                 "escribe tus metas en papel y una vez al mes comprueba que avanzas hacia ellas y no hacia los "
                 "sueños de otra persona."),
        "soft": ("Neptuno respalda tu Sol: una imaginación rica, la compasión y la intuición te guían con suavidad "
                 "por la vida. Percibes lo que la gente necesita y sabes inspirarla. Este recurso es especialmente "
                 "fuerte en el trabajo creativo, el arte, la ayuda a otros y la búsqueda espiritual. Funciona mejor "
                 "cuando le das forma: escribir, dibujar, hacer cosas con las manos.",
                 "reserva un tiempo regular para crear sin una meta: ahí es donde tu intuición habla más fuerte."),
        "hard": ("Neptuno forma un ángulo tenso con tu Sol: los sueños y la realidad a veces se separan, y tu propia "
                 "meta un momento está clara y al siguiente se vuelve borrosa. Quizás has notado que idealizas con "
                 "facilidad a personas o situaciones y luego te desilusionas, o que pierdes confianza cuando hay "
                 "alguien más fuerte cerca. La razón es que los límites entre tú y el mundo son porosos. Se vuelve "
                 "una fuerza cuando combinas el soñar con el comprobar: entonces la imaginación se convierte en un "
                 "don creativo y no en una fuente de ilusiones.",
                 "antes de una decisión importante, revisa los hechos y pide la opinión de alguien que vea las cosas "
                 "con sobriedad."),
    },
    ("Sun", "Pluto"): {
        "conj": ("El Sol y Plutón están fundidos: tienes una voluntad fuerte, profundidad y la necesidad de llegar "
                 "al fondo de las cosas. La superficie no te basta, y la vida puede cambiar tu camino de raíz más de "
                 "una vez. La gente percibe tu fuerza incluso cuando no dices nada. La otra cara es el deseo de "
                 "tener el control y la dificultad para soltar. Se vuelve una fuerza cuando diriges tu poder a la "
                 "renovación, la tuya y la de otros, y no a una pelea.",
                 "fíjate en dónde te aferras al control por ansiedad, y prueba soltar al menos las cosas pequeñas."),
        "soft": ("Plutón respalda tu Sol: tienes una fuerza interior que te ayuda a atravesar crisis y volver a la "
                 "vida. Sabes concentrarte y llevar los cambios profundos hasta el final. Este recurso te da "
                 "resistencia y perspicacia: ves lo que está oculto. Funciona mejor cuando no te da miedo asumir algo "
                 "difícil.",
                 "asume un trabajo que pida profundidad y concentración: ahí es donde mejor se ve tu fuerza."),
        "hard": ("Plutón forma un ángulo tenso con tu Sol: tu deseo de ser tú choca de vez en cuando con presiones, "
                 "de las circunstancias, de personas con poder o de tu propio impulso de controlar. La vida puede "
                 "hacerte pasar por una crisis después de la cual ya no puedes seguir siendo quien eras. Eso puede "
                 "traer la sensación de luchar por el derecho a ser tú. Y la fuerza nace justamente de esta "
                 "experiencia: después de atravesar crisis, descubres en ti una voluntad que nada puede quebrar.",
                 "en un conflicto, pregúntate por qué luchas: por algo que te importa o por el control."),
    },
    ("Sun", "Ascendant"): {
        "conj": ("El Sol está cerca del Ascendente: quién eres se ve enseguida. No te escondes detrás de papeles, y la "
                 "gente entiende desde el primer encuentro quién eres; de ahí tu carisma natural y tu capacidad de "
                 "liderar. La otra cara es que pones todo tu ser en cada impresión, así que una crítica a tu aspecto "
                 "o a tus modales puede doler más hondo de lo que parece. Se vuelve una fuerza cuando te permites "
                 "estar a la vista y no te ajustas para encajar.",
                 "permítete tomar la iniciativa en los grupos nuevos: te sale natural."),
        "soft": ("El Sol respalda tu Ascendente: quién eres y cómo te perciben están en armonía. Causar una buena "
                 "impresión te resulta fácil porque no estás actuando un papel, y la gente percibe tu sinceridad y tu "
                 "seguridad. Este recurso ayuda al conocer gente, al trabajar con personas y al hablar en público.",
                 "en los encuentros importantes, no prepares una «imagen»: simplemente sé tú, es tu punto fuerte."),
        "hard": ("El Sol forma un ángulo tenso con tu Ascendente: quién eres por dentro y cómo te ve la gente no "
                 "siempre coinciden. Quizás te han dicho que «no eres lo que pareces». Eso puede traer la sensación "
                 "de que no te entienden, o de que tienes que demostrar algo. Se vuelve una fuerza cuando muestras a "
                 "conciencia al mundo más de quien eres de verdad: entonces la impresión y tu interior se acercan.",
                 "cuando hables de ti, habla de lo que de verdad te importa, no de lo que la gente espera oír."),
    },
    ("Sun", "Medium_Coeli"): {
        "conj": ("El Sol está cerca del MC, el punto más alto de la carta: tu vocación es hacerte visible en tu "
                 "campo. Buscas logros y reconocimiento, y tu carrera es una manera de mostrar quién eres. La otra "
                 "cara es que tu autoestima depende demasiado del éxito profesional. Se vuelve una fuerza cuando "
                 "eliges un trabajo que de verdad te llega al corazón, y no solo uno prestigioso.",
                 "una vez al año, comprueba si tu trabajo coincide con la persona que quieres ser."),
        "soft": ("El Sol respalda tu MC: tu energía fluye de forma natural hacia tu vocación, y el trabajo te da "
                 "sentido. Te resulta más fácil que a muchos encontrar un trabajo en el que puedas ser tú. Este "
                 "recurso te ayuda a construir una carrera sin una lucha constante, sobre todo cuando te fijas metas "
                 "profesionales a conciencia.",
                 "formula tus metas profesionales de modo que se apoyen en tus fortalezas y no en las expectativas "
                 "ajenas."),
        "hard": ("El Sol forma un ángulo tenso con tu MC: los deseos personales y las exigencias profesionales a "
                 "menudo tiran en direcciones distintas. Quizás has sentido que tu carrera te pide ser otra persona, "
                 "o que tu vida personal compite con el trabajo. Eso trae tensión interior y cansancio. Se vuelve una "
                 "fuerza cuando buscas un camino profesional en el que puedas seguir siendo tú, y repartes tu tiempo "
                 "a conciencia.",
                 "traza una línea clara entre el tiempo de trabajo y el personal, y protege lo que te importa fuera "
                 "de la carrera."),
    },
    ("Sun", "Mean_North_Lunar_Node"): {
        "conj": ("El Sol está junto al Nodo Norte: al desarrollarte también sigues tu propio camino, y expresar quién "
                 "eres se convierte en tu dirección de crecimiento. A veces se siente como un llamado que no te deja "
                 "en paz. Se vuelve una fuerza cuando no te dejas «para después».",
                 "no pospongas los planes que sientes tuyos: da el primer paso este mes."),
        "soft": ("El Sol respalda el Nodo Norte: tu camino de crecimiento se abre con más facilidad cuando "
                 "simplemente muestras quién eres. Las circunstancias a menudo se acomodan a tu favor cuando avanzas "
                 "hacia algo nuevo. Vale la pena usar este recurso a conciencia.",
                 "fíjate en qué pasos nuevos te salen con facilidad: es una pista de hacia dónde crecer."),
        "hard": ("El Sol forma un ángulo tenso con los nodos lunares: se acumula tensión entre tus maneras "
                 "conocidas de expresarte y una dirección nueva de crecimiento. Quizás has sentido que los caminos "
                 "viejos ya no te llenan, mientras los nuevos todavía dan miedo. Se vuelve una fuerza cuando te "
                 "atreves a dar pasos poco habituales, aunque sean pequeños.",
                 "cada mes, haz algo poco habitual en ti que vaya en la dirección que quieres."),
    },
    ("Sun", "Chiron"): {
        "conj": ("El Sol y Quirón están fundidos: tu vulnerabilidad es parte de quien eres. Quizás en la infancia te "
                 "faltó reconocimiento o la sensación de que te aceptaban tal como eras, y eso dejó una marca en tu "
                 "autoestima. Este dolor puede quedarse en silencio durante años, y es justamente lo que te permite "
                 "entender a fondo las luchas de otras personas. Se vuelve una fuerza cuando dejas de avergonzarte de "
                 "tu herida y usas tu experiencia para apoyar a otros.",
                 "comparte tu experiencia con quienes podría ayudar: así una herida se convierte en un recurso."),
        "soft": ("Quirón respalda tu Sol: sabes convertir tu propio dolor en comprensión. La gente percibe tu "
                 "compasión y a menudo te pide consejo en situaciones difíciles. Este recurso te da un talento "
                 "natural para acompañar y ayudar.",
                 "explora papeles que impliquen apoyar a personas: tienes un don natural para ello."),
        "hard": ("Quirón forma un ángulo tenso con tu Sol: tu deseo de mostrar quién eres toca una vieja herida. En "
                 "los momentos importantes puede aparecer una duda («¿tengo derecho?»), y la crítica duele más de lo "
                 "que esperas. La razón está en una experiencia antigua de incomprensión o de falta de aceptación. Se "
                 "vuelve una fuerza cuando reconoces esta vulnerabilidad y das el paso de todos modos: cada paso así "
                 "sana y te fortalece.",
                 "cuando una crítica duela, separa lo que sirve para la tarea de lo que toca el dolor viejo."),
    },
    ("Sun", "Mean_Lilith"): {
        "conj": ("El Sol y Lilith están fundidos: tienes una fuerza que a veces a la gente le parece «demasiado»: "
                 "demasiado directa, demasiado apasionada o demasiado incómoda. Quizás te enseñaron a contenerla. Se "
                 "vuelve una fuerza cuando aceptas esta parte de ti y la usas a conciencia.",
                 "fíjate en dónde bajas tu volumen para no incomodar a los demás, y en situaciones seguras "
                 "permítete un poco más de audacia."),
        "soft": ("Lilith respalda tu Sol: puedes reconocer con calma tus propios deseos y no te da miedo incomodar "
                 "cuando hace falta. Eso te da una libertad interior que atrae a la gente.",
                 "confía en tus deseos como pistas de lo que te importa."),
        "hard": ("Lilith forma un ángulo tenso con tu Sol: se acumula tensión entre quien quieres ser y tus deseos "
                 "ocultos. Quizás algunos de tus anhelos te dan vergüenza, o temes que arruinen la imagen que la "
                 "gente tiene de ti. Se vuelve una fuerza cuando nombras estos deseos con honestidad, aunque sea solo "
                 "para ti.",
                 "escribe los deseos que te dan vergüenza, y pregúntate qué necesidad importante lleva cada uno."),
    },
}

PAIR_DEEP.update({
    ("Moon", "Mercury"): {
        "conj": ("La Luna y Mercurio están fundidos: tus sentimientos y tus pensamientos están muy entrelazados. "
                 "Empiezas a sentir algo en cuanto hablas de ello, y hablas de lo que sientes, así que en una "
                 "conversación transmites sensibilidad y convicción a la vez. La otra cara es que tu ánimo tiñe con "
                 "facilidad tu manera de pensar: en un día ansioso, tus conclusiones también son ansiosas. Esta "
                 "combinación muestra su fuerza cuando pones palabras a tus sentimientos pero revisas las decisiones "
                 "importantes en un momento de calma.",
                 "deja las decisiones importantes para cuando tu ánimo se haya asentado, y escribe primero lo que "
                 "sientes."),
        "soft": ("Mercurio respalda tu Luna: te resulta fácil nombrar lo que sientes y explicárselo a otros. Puedes "
                 "hablar de sentimientos sin dramatismo y escuchar de una manera que invita a abrirse. Este recurso "
                 "ayuda tanto en los vínculos cercanos como en el trabajo con personas. Funciona mejor cuando no te "
                 "da vergüenza hablar de tus propias necesidades, y no solo de las ajenas.",
                 "cuando algo te inquiete, ponlo en palabras dentro del mismo día: te sale más fácil de lo que "
                 "crees."),
        "hard": ("Mercurio forma un ángulo tenso con tu Luna: tu cabeza y tus sentimientos a menudo dicen cosas "
                 "distintas. La mente dice «todo está bien» mientras por dentro hay inquietud, o los sentimientos te "
                 "invaden y no encuentras las palabras para ellos. Eso puede llevar a malentendidos, con otras "
                 "personas y contigo. Se vuelve una fuerza cuando aprendes a notar primero un sentimiento y luego a "
                 "buscarle palabras: entonces la mente y el corazón empiezan a trabajar juntos.",
                 "cuando tu mente y tus sentimientos discutan, escribe las dos voces en papel, en dos columnas."),
    },
    ("Moon", "Venus"): {
        "conj": ("La Luna y Venus están fundidas: tienes ternura, calidez y un sentido fino de la belleza. "
                 "Necesitas armonía, comodidad y amor, y los das con generosidad a otros, así que a la gente le gusta "
                 "estar a tu lado. La otra cara es que la grosería te hiere con facilidad, y puedes evitar un "
                 "conflicto incluso cuando vale la pena atravesarlo. Se vuelve una fuerza cuando tu suavidad va de la "
                 "mano con la capacidad de decir «no».",
                 "rodéate de belleza y comodidad: para ti no es un capricho sino una manera de recargar energía."),
        "soft": ("Venus respalda tu Luna: tus sentimientos y tu capacidad de amar están en armonía. Te resulta fácil "
                 "construir relaciones cálidas y dar y recibir cuidado, y la belleza (la música, la naturaleza, las "
                 "cosas lindas) te devuelve rápido la calma. Este recurso hace agradable tu compañía y ayuda en todo "
                 "lo que pide tacto.",
                 "cuando las cosas estén difíciles, acude a lo que te parece bello: es tu camino más sencillo de "
                 "vuelta al equilibrio."),
        "hard": ("Venus forma un ángulo tenso con tu Luna: lo que necesitas para sentir calma y lo que quieres en el "
                 "amor no siempre coinciden. Quizás te atraen personas o situaciones con las que cuesta sentir calma, "
                 "o das en las relaciones más de lo que recibes. Se vuelve una fuerza cuando buscas a conciencia "
                 "relaciones con lugar tanto para la ternura como para la seguridad.",
                 "en las relaciones, pregúntate no solo «¿esto me entusiasma?» sino también «¿me da paz?»."),
    },
    ("Moon", "Mars"): {
        "conj": ("La Luna y Marte están fundidos: tus sentimientos son intensos y rápidos, y tus reacciones, "
                 "instantáneas. Defiendes con fiereza a tus seres cercanos y no soportas la injusticia, así que la "
                 "gente se siente a salvo a tu lado. La otra cara es que el enojo se enciende antes de que alcances a "
                 "pensar. Se vuelve una fuerza cuando esta pasión tiene una salida sana: movimiento, una tarea, una "
                 "conversación honesta.",
                 "cuando tus emociones hiervan, déjalas salir primero por el cuerpo (una caminata rápida, deporte) y "
                 "habla después."),
        "soft": ("Marte respalda tu Luna: los sentimientos se convierten fácilmente en acción. Lo que vives no te "
                 "deja sin salida: haces algo para mejorar las cosas, y sabes defenderte y defender "
                 "a tus seres cercanos. Este recurso te da valor y fuerza emocional.",
                 "cuando algo te altere, da un paso concreto para cambiar la situación: la acción te calma."),
        "hard": ("Marte forma un ángulo tenso con tu Luna: la necesidad de calma y el impulso de actuar chocan. "
                 "Quizás has notado que te pones irritable cuando hay cansancio, o que las discusiones estallan justo "
                 "cuando querías calidez. La razón es que tus sentimientos y tu enojo viven muy cerca. Se vuelve una "
                 "fuerza cuando aprendes a reconocer el enojo temprano y a nombrar la necesidad que hay detrás antes "
                 "de que explote.",
                 "en cuanto sientas irritación, dite qué necesidad hay detrás: descanso, atención, espacio."),
    },
    ("Moon", "Jupiter"): {
        "conj": ("La Luna y Júpiter están fundidos: tienes un corazón generoso, optimismo y fe en que las cosas se "
                 "arreglarán. Animas a otros con facilidad, y la gente se acerca a tu calidez. La otra cara es la "
                 "tendencia a exagerar, tanto la alegría como la preocupación, y a dar demasiado. Se vuelve una "
                 "fuerza cuando tu generosidad va junto con el cuidado de ti.",
                 "da a otros todo lo que puedas sin que te cueste, y fíjate en cuándo ya es suficiente."),
        "soft": ("Júpiter respalda tu Luna: tienes un optimismo interior que te ayuda a atravesar los tiempos "
                 "difíciles. Te recuperas rápido de los tropiezos, y cerca de ti la gente se siente más ligera. Es un "
                 "recurso generoso, sobre todo en tiempos de cambio.",
                 "en los días difíciles, recuerda las veces en que todo salió bien: tu fe en lo bueno tiene "
                 "fundamento."),
        "hard": ("Júpiter forma un ángulo tenso con tu Luna: tus sentimientos crecen con facilidad fuera de "
                 "proporción. La alegría se vuelve exceso, la preocupación se vuelve grandes miedos y la generosidad, "
                 "promesas difíciles de cumplir. Se vuelve una fuerza cuando aprendes a notar la medida justa: "
                 "entonces tu amplitud emocional se convierte en un verdadero regalo para quienes te rodean.",
                 "antes de prometer algo en un momento de entusiasmo, consúltalo con la almohada."),
    },
    ("Moon", "Saturn"): {
        "conj": ("La Luna y Saturno están fundidos: te guardas tus sentimientos y tienes la costumbre de contar "
                 "contigo. Quizás en la infancia tuviste que madurar pronto, o faltó calidez, y tus sentimientos "
                 "aprendieron a esconderse detrás de la responsabilidad. Se puede contar contigo, aunque pedir apoyo "
                 "te cuesta. Se vuelve una fuerza cuando te permites no ser siempre quien aguanta: con los años, esta "
                 "misma contención se convierte en una profunda madurez emocional.",
                 "una vez por semana, permítete pedir ayuda al menos una vez, con algo pequeño, para practicar."),
        "soft": ("Saturno respalda tu Luna: tienes estabilidad emocional y sabes mantener la compostura en "
                 "situaciones difíciles. La gente confía en ti porque no lanzas palabras ni sentimientos a la ligera. "
                 "Este recurso te da aguante y una sensación de suelo firme, sobre todo cuando a tu alrededor las "
                 "cosas están revueltas.",
                 "en una crisis, asume el papel de quien mantiene la calma y sostiene a otros: te sale natural."),
        "hard": ("Saturno forma un ángulo tenso con tu Luna: la necesidad de calidez choca con un «tengo que» y un "
                 "«no debo» interiores. Quizás sientes culpa cuando descansas, o te avergüenzan tus sentimientos como "
                 "si fueran una debilidad. La razón suele estar en experiencias tempranas donde no había lugar para "
                 "los sentimientos. Se vuelve una fuerza cuando aprendes a cuidarte con la misma responsabilidad con "
                 "la que cumples tus obligaciones.",
                 "pon el cuidado de ti en tu agenda como una tarea innegociable: si no, siempre cederá ante todo lo "
                 "demás."),
    },
    ("Moon", "Uranus"): {
        "conj": ("La Luna y Urano están fundidos: tus sentimientos son cambiantes y sorprendentes, y tu necesidad de "
                 "libertad es muy fuerte. Te cuesta estar en relaciones que se sienten estrechas, y floreces donde "
                 "hay lugar para ser tú. La otra cara son los cambios bruscos de ánimo y el impulso de dejarlo todo "
                 "cuando empiezas a sentir que te ahogas. Se vuelve una fuerza cuando hablas con honestidad de tu "
                 "necesidad de espacio en lugar de huir.",
                 "acuerda con tus seres cercanos un tiempo y un espacio solo para ti: así no tendrás que escapar."),
        "soft": ("Urano respalda tu Luna: te adaptas con facilidad a los cambios y lo nuevo no te da miedo. Tus "
                 "sentimientos son vivos y abiertos, y la amistad a menudo te importa tanto como la familia. Este "
                 "recurso te da libertad emocional y originalidad.",
                 "cuando te estanques en un estado de ánimo, cambia algo de tu rutina: la novedad te devuelve la "
                 "ligereza."),
        "hard": ("Urano forma un ángulo tenso con tu Luna: la necesidad de calma y la necesidad de libertad chocan. "
                 "Tu ánimo puede cambiar de golpe, y las relaciones pueden oscilar entre la cercanía y la distancia. "
                 "La razón es que la cercanía a veces se siente como una amenaza a tu independencia. Se vuelve una "
                 "fuerza cuando construyes relaciones que tienen a la vez calidez y espacio.",
                 "cuando de pronto quieras cambiarlo todo, espera tres días y comprueba si el deseo sigue ahí."),
    },
    ("Moon", "Neptune"): {
        "conj": ("La Luna y Neptuno están fundidos: tienes una sensibilidad muy grande, absorbes el ánimo de quienes "
                 "te rodean y sientes más de lo que puedes explicar. Tienes una imaginación rica, compasión y un don "
                 "creativo. La otra cara es que resulta fácil disolverse en los sentimientos ajenos y perder los "
                 "propios límites. Su fuerza se muestra en el trabajo creativo, en la ayuda a otros y en el silencio, "
                 "cuando te cuidas.",
                 "después de encuentros intensos, date tiempo a solas para separar tus sentimientos de los ajenos."),
        "soft": ("Neptuno respalda tu Luna: tienes una intuición fina, compasión y una imaginación creativa. "
                 "Percibes a las personas y sabes apoyarlas sin palabras. Este recurso es especialmente fuerte en el "
                 "arte, la música y la ayuda a las personas.",
                 "confía en tu primera impresión de las personas y las situaciones: tu intuición rara vez se "
                 "equivoca."),
        "hard": ("Neptuno forma un ángulo tenso con tu Luna: tus sentimientos pueden ser difusos y tus límites, "
                 "porosos. Quizás cargas con las preocupaciones ajenas, idealizas a tus seres cercanos o huyes de las "
                 "emociones difíciles hacia las ensoñaciones. Se vuelve una fuerza cuando aprendes a distinguir lo "
                 "tuyo de lo ajeno: entonces tu sensibilidad se vuelve un don y no una carga.",
                 "cuando tu ánimo cambie de pronto, pregúntate si el sentimiento es tuyo o lo tomaste de otra persona, "
                 "y date una respuesta honesta."),
    },
    ("Moon", "Pluto"): {
        "conj": ("La Luna y Plutón están fundidos: tus sentimientos son profundos, fuertes y a menudo ocultos. Lo "
                 "sientes todo con intensidad y formas vínculos duraderos, y las pérdidas y traiciones que viviste "
                 "dejan una marca notable. La otra cara es el impulso de controlar a tus seres cercanos para que no "
                 "vuelvan a herirte. Se vuelve una fuerza cuando te permites soltar: la profundidad de tus "
                 "sentimientos puede sanarte a ti y a otros.",
                 "fíjate en dónde la ansiedad te empuja a controlar a tus seres cercanos, y prueba hablar del miedo "
                 "en su lugar."),
        "soft": ("Plutón respalda tu Luna: tienes una fuerza emocional profunda y la capacidad de recuperarte de "
                 "las experiencias más duras. Los sentimientos difíciles no te asustan, y puedes quedarte junto a las "
                 "personas en una crisis. Este recurso te convierte en un apoyo firme en los momentos más oscuros.",
                 "en las situaciones difíciles, no evites las conversaciones profundas: las manejas mejor que la "
                 "mayoría."),
        "hard": ("Plutón forma un ángulo tenso con tu Luna: tus sentimientos pueden ser muy intensos, y en las "
                 "relaciones pueden aparecer luchas de poder, celos o miedo a la pérdida. La razón suele estar en "
                 "experiencias tempranas en las que los sentimientos iban unidos a la presión o a la pérdida. Se "
                 "vuelve una fuerza cuando aprendes a vivir los sentimientos fuertes sin intentar dominarlos ni "
                 "esconderlos: entonces tu profundidad se vuelve una fuente de renovación.",
                 "cuando los sentimientos te invadan, nómbralos en papel y solo entonces decide qué hacer."),
    },
    ("Moon", "Ascendant"): {
        "conj": ("La Luna está cerca del Ascendente: tus sentimientos se ven enseguida, en tu cara y en tu manera "
                 "de actuar. Hay en ti cuidado y apertura, y la gente percibe rápido tu calidez. La otra cara es que "
                 "te cuesta ocultar tu ánimo, y el ambiente te afecta mucho. Se vuelve una fuerza cuando eliges "
                 "entornos en los que te sientes bien.",
                 "fíjate en los lugares y las personas después de los cuales todo se siente más ligero, y pasa más "
                 "tiempo con ellos."),
        "soft": ("La Luna respalda tu Ascendente: tus sentimientos y tu manera de presentarte están en armonía. La "
                 "gente percibe en ti calidez y sinceridad, y te resulta fácil conectar. Este recurso ayuda en el "
                 "trabajo con personas y al conocer a alguien nuevo.",
                 "cuando conozcas gente nueva, permítete mostrar un poco de calidez: es tu ventaja natural."),
        "hard": ("La Luna forma un ángulo tenso con tu Ascendente: lo que sientes y cómo te perciben a menudo no "
                 "coinciden. Quizás pareces en calma cuando por dentro hay tormenta, o al revés. Se vuelve una fuerza "
                 "cuando encuentras personas con las que no tienes que guardar las apariencias.",
                 "ten al menos a una persona con la que puedas estar sin «máscara», y cuéntale de vez en cuando lo "
                 "que sientes."),
    },
    ("Moon", "Medium_Coeli"): {
        "conj": ("La Luna está cerca del MC: tus sentimientos y tu vocación están muy unidos. Tu carrera a menudo "
                 "tiene que ver con las personas, el cuidado o la crianza, y la vida pública influye de forma "
                 "notable en tu ánimo. Se vuelve una fuerza cuando eliges un trabajo que te llena emocionalmente.",
                 "busca en el trabajo tareas en las que veas que tu cuidado ayuda a alguien."),
        "soft": ("La Luna respalda tu MC: hay una «puerta abierta» entre tus sentimientos y tu carrera. Tu ánimo "
                 "responde con sensibilidad al reconocimiento en el trabajo, y tu intuición a menudo te señala los "
                 "pasos profesionales correctos. Te resulta más fácil que a muchos combinar el trabajo y la vida "
                 "personal. Un ángulo armonioso ofrece una posibilidad, pero no actúa solo: se enciende cuando "
                 "escuchas a conciencia esta pista.",
                 "toma tu ánimo como una brújula profesional: el cansancio y la irritación en el trabajo son una "
                 "pista, no una debilidad; fíjate metas laborales que te llenen emocionalmente."),
        "hard": ("La Luna forma un ángulo tenso con tu MC: la casa y el trabajo compiten por tu tiempo y tu "
                 "energía. Quizás un momento sientes culpa ante tu familia y al siguiente ante tu trabajo. Se vuelve "
                 "una fuerza cuando construyes el equilibrio a conciencia en lugar de esperar que llegue solo.",
                 "separa con claridad el tiempo de trabajo y el de casa: al menos unas cuantas tardes a la semana "
                 "sin trabajo."),
    },
    ("Moon", "Mean_North_Lunar_Node"): {
        "conj": ("La Luna está junto al Nodo Norte: tu crecimiento está ligado a los sentimientos y al cuidado. "
                 "Creces cuando te permites sentir y cuidar de otros, y no solo actuar. Se vuelve una fuerza cuando "
                 "confías en tu instinto emocional.",
                 "confía en tus sentimientos como señales del camino: te llevan en la dirección correcta."),
        "soft": ("La Luna respalda el Nodo Norte: tus sentimientos te ayudan a avanzar en la dirección del "
                 "crecimiento. Percibes hacia dónde vale la pena crecer, y los cambios llegan con más facilidad "
                 "cuando te escuchas.",
                 "fíjate en qué cosas nuevas te dan una sensación cálida por dentro: es una señal de que vas por tu "
                 "camino."),
        "hard": ("La Luna forma un ángulo tenso con los nodos lunares: los hábitos emocionales conocidos te tiran "
                 "hacia atrás, mientras el crecimiento pide algo nuevo. Quizás los papeles conocidos te resultan más "
                 "cómodos, aunque ya no te llenen. Se vuelve una fuerza cuando sales de tu zona de confort poco a "
                 "poco.",
                 "cada mes, haz algo emocionalmente poco habitual en ti: di lo que normalmente callarías."),
    },
    ("Moon", "Chiron"): {
        "conj": ("La Luna y Quirón están fundidos: tus sentimientos llevan un dolor antiguo; quizás en la infancia "
                 "te faltó calidez, cuidado o seguridad. El rechazo te afecta mucho, y a veces te da miedo necesitar "
                 "a alguien. Al mismo tiempo, esta misma experiencia te permite percibir con finura el dolor ajeno y "
                 "saber cómo apoyar. Se vuelve una fuerza cuando te cuidas de la manera en que te gustaría que te "
                 "cuidaran.",
                 "cada día, haz algo pequeño para cuidarte, como lo harías por alguien querido."),
        "soft": ("Quirón respalda tu Luna: sabes acompañar y comprender el dolor ajeno porque lo conoces por "
                 "experiencia propia. La gente se siente a salvo contigo y acude a ti en busca de apoyo.",
                 "no temas ser quien apoya a otros, pero recuerda también tu propia necesidad de cuidado."),
        "hard": ("Quirón forma un ángulo tenso con tu Luna: un dolor antiguo toca tus sentimientos. Quizás los "
                 "momentos de cercanía traen ansiedad o miedo al rechazo, y pedir que te cuiden no te sale con "
                 "facilidad. Se vuelve una fuerza cuando reconoces este dolor y te permites recibir apoyo.",
                 "cuando aparezca el miedo al rechazo, recuérdate que es un sentimiento antiguo, y contrástalo con la "
                 "realidad de hoy."),
    },
    ("Moon", "Mean_Lilith"): {
        "conj": ("La Luna y Lilith están fundidas: hay en tus sentimientos una fuerza y una pasión que a veces "
                 "parecen «demasiado». Quizás te enseñaron a esconder las emociones o los deseos fuertes. Se vuelve "
                 "una fuerza cuando aceptas toda la gama de tus sentimientos.",
                 "permítete sentir emociones fuertes sin vergüenza, y busca maneras seguras de expresarlas."),
        "soft": ("Lilith respalda tu Luna: miras con honestidad tus sentimientos y tus deseos, y la profundidad no "
                 "te asusta. Eso te da una libertad interior.",
                 "confía en tus deseos reales: te muestran lo que necesitas."),
        "hard": ("Lilith forma un ángulo tenso con tu Luna: la necesidad de calma choca con deseos ocultos. Quizás "
                 "algunos de tus sentimientos te dan vergüenza. Se vuelve una fuerza cuando los reconoces con "
                 "honestidad, aunque sea solo para ti.",
                 "lleva un diario de los sentimientos que te da vergüenza mostrar: lo que tiene nombre pierde su "
                 "poder."),
    },
})

PAIR_DEEP.update({
    ("Mercury", "Ascendant"): {
        "conj": ("Mercurio está cerca de tu Ascendente: la gente te recuerda por lo que dices y por cómo piensas. "
                 "Hay en ti vivacidad y curiosidad, empiezas conversaciones con facilidad y a menudo das la impresión "
                 "de una mente rápida y aguda. La otra cara es el nerviosismo y la costumbre de hablar para llenar un "
                 "silencio. Se vuelve una fuerza cuando haces de tus palabras, a propósito, tu carta de "
                 "presentación.",
                 "cuando conozcas gente, haz preguntas y escucha las respuestas: es tu mejor manera de causar "
                 "impresión."),
        "soft": ("Mercurio respalda tu Ascendente: hablar con la gente y encontrar puntos en común te sale con "
                 "facilidad. Sabes convencer, te orientas rápido en una conversación y puedes explicar con sencillez "
                 "lo complicado.",
                 "aprovecha tu don para explicar: da charlas, enseña, escribe."),
        "hard": ("Mercurio forma un ángulo tenso con tu Ascendente: lo que piensas y cómo te ve la gente no siempre "
                 "coinciden. Quizás a veces tus palabras se entienden de otra manera de como las dijiste. Se vuelve "
                 "una fuerza cuando aprendes a comprobar cómo te escucharon.",
                 "en las conversaciones importantes, pregunta cómo te entendieron, y aclara si hace falta."),
    },
    ("Venus", "Ascendant"): {
        "conj": ("Venus está cerca de tu Ascendente: tienes encanto, buen gusto y un trato agradable. La gente se "
                 "acerca porque a tu lado todo se siente más lindo y más fácil. La otra cara es que el deseo de caer "
                 "bien puede tapar tu propia opinión. Se vuelve una fuerza cuando tu atractivo va de la mano con la "
                 "sinceridad.",
                 "en las situaciones en las que quieres caer bien, comprueba que dices lo que de verdad piensas."),
        "soft": ("Venus respalda tu Ascendente: causas con facilidad una impresión agradable y sabes llevarte bien "
                 "con la gente. Tienes un tacto y un gusto que abren puertas en las relaciones y en el trabajo.",
                 "usa tu diplomacia en las negociaciones: es tu punto fuerte."),
        "hard": ("Venus forma un ángulo tenso con tu Ascendente: se acumula tensión entre el deseo de caer bien y "
                 "el deseo de ser tú. Quizás te adaptas a los demás más de lo que quisieras. Se vuelve una fuerza "
                 "cuando te permites atraer a tu manera genuina.",
                 "fíjate en cuándo cambias tu manera de actuar para caer bien, y pregúntate si de verdad lo quieres."),
    },
    ("Mars", "Ascendant"): {
        "conj": ("Marte está cerca de tu Ascendente: transmites energía y decisión. Actuar te sale natural, y dudar "
                 "te cuesta. La otra cara es una brusquedad y una prisa que otros pueden leer como agresividad. Se "
                 "vuelve una fuerza cuando tu energía apunta a una meta.",
                 "antes de reaccionar en una situación tensa, inhala y exhala: eso ayuda a tu energía a dar en el "
                 "blanco."),
        "soft": ("Marte respalda tu Ascendente: transmites seguridad y actividad, y tomar la iniciativa no te da "
                 "miedo. La gente te ve como alguien que hace las cosas y con quien se puede contar.",
                 "toma la iniciativa en los proyectos nuevos: te sale natural."),
        "hard": ("Marte forma un ángulo tenso con tu Ascendente: tu energía y tu manera de presentarte chocan. "
                 "Quizás a otros les parece que hay en ti más brusquedad de la que hay, o te guardas el enojo hasta que estalla. Se "
                 "vuelve una fuerza cuando aprendes a expresar el desacuerdo con calma y a tiempo.",
                 "di cuando no estás de acuerdo, enseguida y con calma, sin esperar a que se acumule la irritación."),
    },
    ("Jupiter", "Ascendant"): {
        "conj": ("Júpiter está cerca de tu Ascendente: transmites apertura, optimismo y generosidad. A tu lado el "
                 "mundo parece más amplio, y la gente confía en ti con gusto. La otra cara es la tendencia a asumir "
                 "demasiado. Se vuelve una fuerza cuando tu optimismo tiene un suelo real en el que apoyarse.",
                 "antes de prometer algo, comprueba que de verdad tienes tiempo para ello."),
        "soft": ("Júpiter respalda tu Ascendente: la gente te toma cariño con facilidad, y las circunstancias a "
                 "menudo se acomodan a tu favor. Tu optimismo atrae oportunidades.",
                 "comparte tu optimismo con las personas con las que trabajas: las inspira."),
        "hard": ("Júpiter forma un ángulo tenso con tu Ascendente: tu gran visión y lo que de verdad es posible no "
                 "siempre coinciden. Quizás prometes más de lo que puedes cumplir o sobrestimas tus fuerzas. Su "
                 "fuerza nace del sentido de la medida.",
                 "divide los planes grandes en pasos pequeños y promete solo el primero."),
    },
    ("Saturn", "Ascendant"): {
        "conj": ("Saturno está cerca de tu Ascendente: transmites seriedad, reserva y confianza. Quizás tuviste que "
                 "asumir responsabilidades desde muy temprano. La otra cara es que la gente puede verte con más "
                 "frialdad de la que hay en ti. Su fuerza crece con los años: la madurez se vuelve tu carta de "
                 "presentación.",
                 "permítete sonreír más seguido: detrás de tu seriedad hay calidez, y a la gente le alegrará verla."),
        "soft": ("Saturno respalda tu Ascendente: transmites confiabilidad y madurez, se nota que se puede contar "
                 "contigo. Eso abre puertas en el trabajo y en todo lo que implica responsabilidad.",
                 "asume papeles de responsabilidad: hay una buena razón para que te los confíen."),
        "hard": ("Saturno forma un ángulo tenso con tu Ascendente: se acumula tensión entre el deseo de mostrarte y "
                 "tus límites interiores. Quizás dudas de ti cuando te toca estar en el centro de la atención. Se "
                 "vuelve una fuerza cuando reconoces esa duda y das el paso de todos modos.",
                 "cuando dudes de ti, recuerda una vez en que pudiste con algo, y actúa desde esa experiencia."),
    },
    ("Uranus", "Ascendant"): {
        "conj": ("Urano está cerca de tu Ascendente: transmites originalidad e independencia. Cuesta predecir lo que "
                 "harás, y justamente eso te vuelve interesante. La otra cara es que otros pueden no seguirle el paso "
                 "a tus cambios. Se vuelve una fuerza cuando tu diferencia se convierte en un regalo para otros.",
                 "no expliques en qué eres diferente, pero asegúrate de que tus seres cercanos entiendan tus "
                 "cambios."),
        "soft": ("Urano respalda tu Ascendente: te resulta fácil ser tú, incluso de maneras poco comunes. La gente "
                 "valora tu mirada fresca y tu disposición al cambio.",
                 "propón soluciones fuera de lo habitual: te sale natural."),
        "hard": ("Urano forma un ángulo tenso con tu Ascendente: la necesidad de libertad choca con tu manera de "
                 "presentarte. Quizás cambias de golpe tus planes o tu forma de actuar. Se vuelve una fuerza cuando "
                 "dejas a conciencia un lugar para la libertad.",
                 "planea tiempos en los que puedas actuar con independencia: así no tendrás que escapar de un solo "
                 "tirón violento."),
    },
    ("Neptune", "Ascendant"): {
        "conj": ("Neptuno está cerca de tu Ascendente: transmites suavidad, un aire soñador y algo de misterio. La "
                 "gente proyecta con facilidad sus sueños en ti. La otra cara es que a veces te cuesta hacerte "
                 "entender y sostener tus límites. Su fuerza se muestra en el trabajo creativo y en la compasión.",
                 "di con claridad lo que quieres: habrá menos malentendidos."),
        "soft": ("Neptuno respalda tu Ascendente: tienes sensibilidad, percibes a las personas con finura y sabes "
                 "crear un ambiente. Esto es especialmente valioso en el arte y en la ayuda a las personas.",
                 "usa tu intuición en el trato con la gente: la percibes mejor de lo que crees."),
        "hard": ("Neptuno forma un ángulo tenso con tu Ascendente: los límites entre tú y el mundo están "
                 "desdibujados. Quizás la gente te ve como alguien que no eres, o te pierdes con facilidad en las "
                 "expectativas ajenas. Se vuelve una fuerza cuando proteges tus límites.",
                 "antes de un encuentro importante, recuérdate qué quieres tú."),
    },
    ("Pluto", "Ascendant"): {
        "conj": ("Plutón está cerca de tu Ascendente: transmites fuerza y profundidad, con una mirada magnética. La "
                 "gente percibe tu fuerza antes de que digas una palabra. La otra cara es que pueden verte como "
                 "alguien cerrado o incluso intimidante. Se vuelve una fuerza cuando usas este poder para ayudar a "
                 "otros a cambiar.",
                 "cuando conozcas gente nueva, muestra un poco de calidez: es más fácil confiar en la fuerza cuando "
                 "viene con suavidad."),
        "soft": ("Plutón respalda tu Ascendente: das la impresión de saber lo que quieres y de ser capaz de un "
                 "cambio profundo. La gente confía en ti en una crisis.",
                 "asume papeles que pidan resistencia en situaciones difíciles."),
        "hard": ("Plutón forma un ángulo tenso con tu Ascendente: se acumula tensión entre tu manera de presentarte "
                 "y tu fuerza más profunda. Quizás luchas por el control en las relaciones, o sientes presión de "
                 "otros. Se vuelve una fuerza cuando aprendes a soltar el control.",
                 "en un conflicto, pregúntate si de verdad necesitas ganar o si basta con que te escuchen."),
    },
    ("Ascendant", "Medium_Coeli"): {
        "conj": ("El Ascendente y el MC están juntos: tu manera de presentarte y tu vocación son casi una sola cosa. "
                 "La gente te nota ante todo a través de tu trabajo, y tu personalidad pasa a formar parte de tu "
                 "imagen profesional: recuerdan a la persona, no el cargo. La otra cara es que el trabajo puede "
                 "llevarse demasiado de ti, y la línea entre «yo» y «mi papel» se borra. Se vuelve una fuerza cuando "
                 "construyes a conciencia tu carrera en torno a tu manera natural de ser, en lugar de ajustarte a las "
                 "expectativas ajenas.",
                 "trata tu personalidad como un recurso profesional, pero guarda tiempo y espacio para ti en los que "
                 "no actúes ningún papel."),
        "soft": ("Tu manera de tratar con la gente ayuda de forma natural a tu carrera. Tu estilo (tanto la primera "
                 "impresión que causas como tu forma de comunicarte) abre puertas profesionales: la gente te suma con "
                 "gusto a sus proyectos, te recomienda, te invita adonde hace falta justamente tu presencia. No hay "
                 "un abismo entre tu lado privado y el público, así que en el trabajo no tienes que interpretar a "
                 "otra persona. Este recurso funciona mejor cuando eliges a conciencia un trabajo en el que tu manera "
                 "natural de ser encaje y se valore.",
                 "al buscar trabajo o proyectos nuevos, apóyate en los contactos y en los encuentros cara a cara: en "
                 "persona es donde más convences."),
        "hard": ("Tu estilo personal y tu papel profesional no siempre coinciden. Quizás en el trabajo tienes que "
                 "mostrar más reserva, más audacia o más formalidad de lo que te sale natural, y en casa es como si "
                 "te quitaras un disfraz. Eso puede traer el cansancio de cambiar todo el tiempo y la sensación de "
                 "que la gente solo ve un lado de ti. Se vuelve una fuerza cuando buscas una profesión en la que "
                 "puedas seguir siendo tú, y poco a poco llenas tu papel con rasgos propios.",
                 "fíjate en dónde actúas un papel en el trabajo, y cada semana agrégale un rasgo que sea de verdad "
                 "tuyo."),
    },
    ("Ascendant", "Mean_North_Lunar_Node"): {
        "conj": ("El Nodo Norte está cerca de tu Ascendente: tu crecimiento está ligado a cómo te muestras. Creces "
                 "cuando te permites estar a la vista y actuar en tu propio nombre.",
                 "cada mes, asume una iniciativa en la que lleves tú las riendas."),
        "soft": ("El Nodo Norte está en armonía con tu Ascendente: el crecimiento llega con más facilidad cuando "
                 "simplemente muestras quién eres. Las oportunidades nuevas a menudo llegan a través de la gente que "
                 "conoces.",
                 "conoce gente nueva: tus oportunidades a menudo llegan a través de ella."),
        "hard": ("Los nodos lunares forman un ángulo tenso con tu Ascendente: tus maneras habituales de actuar y una "
                 "dirección nueva de crecimiento no se llevan bien. Se vuelve una fuerza cuando pruebas papeles "
                 "nuevos.",
                 "en los grupos nuevos, prueba actuar un poco distinto de lo habitual."),
    },
    ("Ascendant", "Chiron"): {
        "conj": ("Quirón está cerca de tu Ascendente: tu vulnerabilidad está en cómo te muestras. Quizás en la "
                 "infancia te criticaron por tu aspecto o tu manera de ser, y eso dejó una marca. Justamente por eso "
                 "percibes con tanta finura cuándo otros se sienten incómodos. Se vuelve una fuerza cuando la "
                 "honestidad sobre tus puntos débiles te acerca a la gente.",
                 "en un círculo seguro, permítete mostrar que a veces sientes incomodidad: eso acerca a las "
                 "personas."),
        "soft": ("Quirón respalda tu Ascendente: la gente percibe comprensión en ti y a menudo acude a ti en busca "
                 "de apoyo. Tu experiencia de vulnerabilidad hace que prestes atención a los demás.",
                 "no rechaces el papel de quien apoya a otros: tienes un don para ello."),
        "hard": ("Un ángulo tenso significa que esta vulnerabilidad y tu «puerta de entrada» se enganchan una y otra "
                 "vez. En cuanto una situación toca el tema sensible de Quirón, las defensas de tu manera de ser se "
                 "activan con más fuerza: te cierras, respondes con dureza o vigilas de más cómo te juzgan. A otros "
                 "puede parecerles fuerza o compostura, y por dentro es una manera de no dejar que nadie toque la "
                 "vieja herida. Justamente ahí está tu oportunidad. Cuando notas el momento en que se activan tus "
                 "defensas y te preguntas con honestidad «¿De verdad me están atacando, o solo tocaron algo "
                 "viejo?», la reacción se vuelve una elección. Y tu experiencia de este dolor, vivida a conciencia, "
                 "te permite apoyar con suavidad a otros justo donde les da vergüenza que los vean.",
                 "cuando sientas un impulso fuerte de cerrarte o devolver el golpe, haz una pausa y nombra para ti "
                 "qué sentimiento viejo se tocó."),
    },
    ("Ascendant", "Mean_Lilith"): {
        "conj": ("Lilith está cerca de tu Ascendente: transmites una fuerza especial, algo incómoda. La gente "
                 "percibe en ti independencia y pasión.",
                 "acepta tu fuerza como parte de quien eres, y no intentes resultar «fácil de llevar»."),
        "soft": ("Lilith está en armonía con tu Ascendente: sabes mostrar tu fuerza con naturalidad, sin conflicto.",
                 "confía en tus deseos a la hora de presentarte."),
        "hard": ("Lilith forma un ángulo tenso con tu Ascendente: se acumula tensión entre los deseos ocultos y tu "
                 "manera de actuar. Quizás temes que la gente te vea como «demasiado». Se vuelve una fuerza cuando "
                 "aceptas esta parte de ti.",
                 "en un círculo seguro, permítete mostrar más de tu fuerza."),
    },
})
