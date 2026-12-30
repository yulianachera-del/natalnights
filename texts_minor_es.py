"""«Quintiles y semisextiles» іспанською (етап 4 іспанської версії, частина 8, 27.12.2026).

Ключі й варіанти — як у texts_minor (український оригінал, погоджено 02.12.2026) і texts_minor_en; логіка — у
es_minor.py. Нейтральна латиноамериканська іспанська, «tú», без прикметників роду про читача («a solas», не
«solo/sola»). Висновок пари починається з «Por eso» (як «Тому» українською).
"""

TITLE = "Quintiles y semisextiles"
INTRO = ("Los quintiles y los semisextiles completan los aspectos mayores, así que conviene leerlos después de ellos. "
         "Los astrólogos no se ponen de acuerdo sobre su fuerza, por eso aquí solo aparecen los casi exactos. Un "
         "quintil puede señalar un don para combinar dos cualidades a tu manera. Un semisextil señala dos necesidades "
         "distintas que es más fácil conciliar con pasos pequeños.")
EMPTY = ("Tu carta no tiene quintiles ni semisextiles con un orbe de hasta {orb}° entre los diez planetas, el "
         "Ascendente y el MC. Eso no significa que te falten capacidades: otras partes de la lectura hablan de ellas.")
ORB_TINY = "menos de 0,1"
NAME = {"quintile": "quintil", "semi-sextile": "semisextil"}

# La primera oración de un punto (se alternan dentro de la subsección)
FACT = {
    "quintile": ["En tu carta, {a} forma un quintil con {b}.",
                 "{A} y {b} forman un quintil en tu carta.",
                 "Entre {a} y {b} hay un quintil, un ángulo de 72°."],
    "semi-sextile": ["{A} y {b} forman un semisextil en tu carta.",
                     "En tu carta, {a} forma un semisextil con {b}.",
                     "Entre {a} y {b} hay un semisextil, un ángulo de 30°."],
}
AGAIN = "{A} también forma un {aspect} con {b}."

# Qué muestra un punto (después de «{Punto} muestra …»)
ROLE = {
    "Sun": "dónde pones tu energía", "Moon": "qué te da paz", "Mercury": "cómo piensas y hablas",
    "Venus": "qué disfrutas", "Mars": "cómo actúas", "Jupiter": "en qué crees",
    "Saturn": "dónde necesitas límites y orden", "Uranus": "dónde buscas soluciones nuevas",
    "Neptune": "dónde te apoyas en la imaginación", "Pluto": "dónde buscas profundidad",
    "Ascendant": "cómo empiezas lo nuevo", "Medium_Coeli": "a qué apuntas en el trabajo",
}
ROLES = "{A} muestra {ra}, mientras que {B} muestra {rb}."
ROLE_ONE = "{A} muestra {ra}."
ROLE_ONE_HOW = {"quintile": "{A} muestra {ra}, y el quintil te ayuda a usarlo a tu manera.",
                "semi-sextile": "{A} muestra {ra}, y esta necesidad no siempre encaja con facilidad con la descrita "
                                "antes."}

HOW = {
    "quintile": ["Un quintil te ayuda a combinar estas cualidades a tu manera.",
                 "Un quintil se asocia con un don para combinarlas de una forma poco común.",
                 "Un ángulo así puede darte una forma de encontrar tu propia mezcla de las dos."],
    "semi-sextile": ["Un semisextil une dos necesidades distintas que no se acomodan solas.",
                     "Un ángulo así no provoca un conflicto abierto, aunque tampoco trae facilidad.",
                     "Un semisextil muestra dos necesidades que conviene poner de acuerdo de vez en cuando."],
}
NEIGHBOUR_SIGNS = ["Sus signos están uno al lado del otro, pero son muy distintos: {n1} y {n2}.",
                   "Sus signos, {n1} y {n2}, son vecinos y, aun así, de carácter muy distinto."]

# La conclusión principal de un par: CORE[(punto, punto)] = (quintil, semisextil); None — el aspecto no puede darse
CORE = {
    ("Sun", "Moon"): (
        "Por eso puedes encontrar tu propia forma de unir aquello a lo que aspiras con lo que te da equilibrio.",
        "Por eso lo que quieres y lo que necesitas para estar en paz no siempre coinciden, y vale la pena buscar de "
        "vez en cuando un equilibrio entre ambos."),
    ("Sun", "Venus"): (
        None,
        "Por eso lo que te importa y la compañía agradable no siempre son fáciles de combinar."),
    ("Sun", "Mars"): (
        "Por eso puedes actuar con tu propio estilo y encontrar un camino inesperado hacia tu meta.",
        "Por eso el impulso de actuar de inmediato y tu meta más amplia a veces tiran en direcciones distintas."),
    ("Sun", "Jupiter"): (
        "Por eso puedes conectar con habilidad tus metas con un sentido más amplio e inspirar a otros con él.",
        "Por eso las ganas de ampliar horizontes a veces te distraen de lo que te importa ahora."),
    ("Sun", "Saturn"): (
        "Por eso puedes encontrar tu propia forma de poner orden y llevar a cabo un plan paso a paso.",
        "Por eso las ganas de mostrar lo que sabes hacer y la cautela no siempre están de acuerdo, y las decisiones "
        "pueden tomar tiempo."),
    ("Sun", "Uranus"): (
        "Por eso puedes encontrar caminos poco comunes hacia tu meta y mostrarte bajo una luz nueva.",
        "Por eso la necesidad de cambio a veces te desvía cuando ya vas hacia la meta que elegiste."),
    ("Sun", "Neptune"): (
        "Por eso puedes convertir una fantasía en un plan que otros entiendan y llevarlo a cabo a tu manera.",
        "Por eso los sueños y las metas concretas no siempre coinciden, y a veces cuesta saber qué quieres."),
    ("Sun", "Pluto"): (
        "Por eso puedes ver el fondo de una situación y encontrar una forma potente, aunque poco común, de "
        "cambiarla.",
        "Por eso el impulso de controlarlo todo puede impedirte, sin que lo notes, simplemente ser tú."),
    ("Sun", "Ascendant"): (
        "Por eso puedes presentarte de un modo que deja clara tu intención desde el principio.",
        "Por eso la primera impresión que das no siempre muestra lo que de verdad buscas."),
    ("Sun", "Medium_Coeli"): (
        "Por eso puedes unir tus metas personales con tu trabajo de una forma propia y reconocible.",
        "Por eso tus metas personales y las exigencias del trabajo no siempre coinciden y hay que conciliarlas."),
    ("Moon", "Mercury"): (
        "Por eso puedes encontrar las palabras justas para los sentimientos y explicarlos de forma que te entiendan.",
        "Por eso los sentimientos y las palabras no siempre van al mismo ritmo, y hablar de lo que viviste no "
        "siempre es fácil."),
    ("Moon", "Venus"): (
        "Por eso puedes crear a tu alrededor un ambiente acogedor que también disfrutan los demás.",
        "Por eso lo que te gusta no siempre te da paz, y lo agradable a veces puede agotarte."),
    ("Moon", "Mars"): (
        "Por eso puedes percibir rápido lo que hace falta y actuar con precisión en el momento justo.",
        "Por eso la irritación puede aparecer antes de que entiendas qué te molestó exactamente."),
    ("Moon", "Jupiter"): (
        "Por eso puedes apoyar a otros de una forma que los calma y los ayuda a creer en sí mismos.",
        "Por eso tu generosidad con los demás a veces pesa más que el cuidado de tu propia paz."),
    ("Moon", "Saturn"): (
        "Por eso puedes ordenar tus sentimientos con calma y encontrar un apoyo en un momento difícil.",
        "Por eso la necesidad de calidez y la costumbre de contenerte a veces se estorban."),
    ("Moon", "Uranus"): (
        "Por eso puedes adaptarte rápido a los cambios y encontrar una fuente inesperada de calma.",
        "Por eso la necesidad de paz y las ganas de cambio no siempre se llevan bien, y tu ánimo puede cambiar de "
        "repente."),
    ("Moon", "Neptune"): (
        "Por eso puedes percibir con finura el ánimo de la gente y expresarlo con creatividad o con cuidado.",
        "Por eso el ánimo de otras personas se te contagia con facilidad, y a veces cuesta distinguirlo del tuyo."),
    ("Moon", "Pluto"): (
        "Por eso puedes entender a fondo los sentimientos, tuyos y ajenos, y ayudar a otros a atravesar momentos "
        "difíciles.",
        "Por eso los sentimientos fuertes a veces se acumulan sin que lo notes y luego salen de golpe."),
    ("Moon", "Ascendant"): (
        "Por eso la gente puede notar enseguida tu sinceridad, y tú puedes notar su ánimo.",
        "Por eso tu forma de comportarte en público no siempre muestra lo que sientes por dentro."),
    ("Moon", "Medium_Coeli"): (
        "Por eso puedes llevar a tu trabajo el cuidado y la sensibilidad hacia la gente, y eso se nota.",
        "Por eso las exigencias del trabajo a veces chocan con tu necesidad de descanso y calma."),
    ("Mercury", "Venus"): (
        "Por eso puedes hablar de forma agradable y convincente y encontrar una forma elegante para una idea.",
        "Por eso las ganas de decir la verdad y las de cuidar la buena relación a veces no coinciden."),
    ("Mercury", "Mars"): (
        "Por eso puedes encontrar rápido una respuesta ingeniosa y defender tu opinión sin dureza innecesaria.",
        "Por eso las palabras pueden salir más rápido de lo que alcanzas a pensarlas."),
    ("Mercury", "Jupiter"): (
        "Por eso puedes explicar con sencillez lo complicado y ver el panorama amplio detrás de los detalles.",
        "Por eso las grandes ideas a veces se tragan los detalles, y los detalles, lo principal."),
    ("Mercury", "Saturn"): (
        "Por eso puedes pensar con claridad y coherencia y encontrar una solución que de verdad funcione.",
        "Por eso el miedo a equivocarte a veces frena tus ideas, y pospones una conversación o una decisión."),
    ("Mercury", "Uranus"): (
        "Por eso pueden llegarte ideas inesperadas que te ayudan a ver las cosas de otra manera.",
        "Por eso tus ideas a veces saltan de una a otra, y cuesta terminar lo que empezaste."),
    ("Mercury", "Neptune"): (
        "Por eso puedes hablar con imágenes y encontrar palabras para lo que otros solo sienten.",
        "Por eso los hechos y las impresiones a veces se mezclan, y es fácil pasar por alto detalles importantes."),
    ("Mercury", "Pluto"): (
        "Por eso puedes ver lo que hay detrás de las palabras y hacer preguntas que van al fondo del asunto.",
        "Por eso las ganas de llegar al fondo de las cosas a veces te impiden simplemente escuchar a alguien hasta "
        "el final."),
    ("Mercury", "Ascendant"): (
        "Por eso puedes despertar el interés de la gente con facilidad y encontrar rápido un tema de conversación.",
        "Por eso a veces dices algo que no querías decir, por las prisas de causar una impresión."),
    ("Mercury", "Medium_Coeli"): (
        "Por eso puedes explicar tu trabajo de forma convincente, y eso te ayuda a avanzar.",
        "Por eso a veces te cuesta describir tus logros de forma que se noten."),
    ("Venus", "Mars"): (
        "Por eso puedes unir suavidad y determinación y defenderte de una forma que atrae.",
        "Por eso las ganas de mantener la paz y las de actuar a tu manera no siempre coinciden."),
    ("Venus", "Jupiter"): (
        "Por eso puedes ver belleza donde otros no la ven, y compartirla.",
        "Por eso la generosidad y el gusto por lo agradable a veces llevan a gastos o promesas de más."),
    ("Venus", "Saturn"): (
        "Por eso puedes unir buen gusto y sentido práctico y crear cosas que duran.",
        "Por eso la necesidad de calidez y la cautela en las relaciones no siempre van juntas."),
    ("Venus", "Uranus"): (
        "Por eso tu gusto puede ser muy propio, y tus combinaciones poco comunes, reconocibles.",
        "Por eso la necesidad de cercanía y la necesidad de libertad a veces tiran en direcciones distintas."),
    ("Venus", "Neptune"): (
        "Por eso puedes sentir la belleza con finura y crear un ambiente que conmueve a otros.",
        "Por eso puedes ver a las personas mejores de lo que son y decepcionarte después."),
    ("Venus", "Pluto"): (
        "Por eso puedes sentir a las personas en profundidad y encontrar fuerza en lo que a otros les da miedo.",
        "Por eso los sentimientos fuertes a veces se mezclan con ganas de controlar, y la cercanía se vuelve tensa."),
    ("Venus", "Ascendant"): (
        "Por eso puedes causar con facilidad una primera impresión agradable, con un estilo propio.",
        "Por eso las ganas de gustar a veces pesan más que las ganas de ser tú."),
    ("Venus", "Medium_Coeli"): (
        "Por eso puedes hacer que un trabajo útil también resulte agradable para otros.",
        "Por eso tus gustos personales y las exigencias del trabajo no siempre son fáciles de combinar."),
    ("Mars", "Jupiter"): (
        "Por eso puedes emprender proyectos audaces y encontrar una forma inesperada de llevarlos a término.",
        "Por eso el entusiasmo a veces te empuja a asumir más de lo que te da el tiempo."),
    ("Mars", "Saturn"): (
        "Por eso puedes trabajar con aguante y encontrar el orden de acción más eficaz.",
        "Por eso el impulso de actuar y la cautela a veces se frenan entre sí."),
    ("Mars", "Uranus"): (
        "Por eso puedes actuar rápido y con ingenio cuando las circunstancias cambian de repente.",
        "Por eso el impulso de actuar de inmediato a veces lleva a pasos apresurados."),
    ("Mars", "Neptune"): (
        "Por eso puedes actuar desde la inspiración y hacerlo con habilidad.",
        "Por eso tu energía a veces se dispersa, y cuesta saber hacia dónde dirigirla."),
    ("Mars", "Pluto"): (
        "Por eso puedes concentrar tu fuerza en lo importante y actuar con decisión cuando otros dudan.",
        "Por eso el impulso de actuar y las ganas de controlarlo todo a veces crean una tensión innecesaria."),
    ("Mars", "Ascendant"): (
        "Por eso puedes encarar lo nuevo con audacia e ingenio, y eso se nota.",
        "Por eso a veces actúas con más brusquedad de la que querías, y la primera impresión se resiente."),
    ("Mars", "Medium_Coeli"): (
        "Por eso puedes tomar la iniciativa en el trabajo y hacer las cosas a tu manera.",
        "Por eso las ganas de hacer las cosas a tu manera y las exigencias del trabajo a veces chocan."),
    ("Jupiter", "Saturn"): (
        "Por eso puedes unir planes audaces con un enfoque sensato y hacerlos realidad.",
        "Por eso las ganas de crecer y la necesidad de estabilidad a veces se frenan entre sí."),
    ("Jupiter", "Uranus"): (
        "Por eso pueden presentarse oportunidades inesperadas, y las detectas rápido.",
        "Por eso las ganas de nuevas oportunidades a veces dificultan mantener el camino elegido."),
    ("Jupiter", "Neptune"): (
        "Por eso puedes inspirar a otros con ideas y sueños que tienen sentido.",
        "Por eso la fe en lo mejor a veces dificulta ver una situación tal como es."),
    ("Jupiter", "Pluto"): (
        "Por eso puedes ver grandes oportunidades de cambio y encontrar formas de aprovecharlas.",
        "Por eso el impulso de crecer a veces se convierte en ganas de hacerlo todo de una vez."),
    ("Jupiter", "Ascendant"): (
        "Por eso puedes mostrarte como una persona abierta con quien da gusto estar.",
        "Por eso a veces prometes más de lo que piensas hacer, para causar buena impresión."),
    ("Jupiter", "Medium_Coeli"): (
        "Por eso puedes ver cómo ampliar tu trabajo y encontrar formas poco comunes de hacerlo.",
        "Por eso las ganas de desarrollarte a veces no coinciden con lo que el trabajo necesita ahora."),
    ("Saturn", "Uranus"): (
        "Por eso puedes renovar lo conocido sin romper lo que ya funciona.",
        "Por eso puedes querer algo nuevo sin querer perder aquello en lo que te apoyas."),
    ("Saturn", "Neptune"): (
        "Por eso puedes dar a los sueños una forma clara y hacerlos realidad poco a poco.",
        "Por eso un plan y un sueño no siempre se unen enseguida, aunque entre ellos no haya un conflicto abierto."),
    ("Saturn", "Pluto"): (
        "Por eso puedes resistir la presión y encontrar la forma de cambiar lo que otros creen imposible de cambiar.",
        "Por eso las ganas de cambio y el miedo a perder la estabilidad a veces te mantienen donde estás."),
    ("Saturn", "Ascendant"): (
        "Por eso puedes mostrar serenidad y la capacidad de encontrar una salida.",
        "Por eso tu reserva en público a veces impide que otros vean tu calidez."),
    ("Saturn", "Medium_Coeli"): (
        "Por eso puedes avanzar con constancia en el trabajo y encontrar tu propia forma de alcanzar metas.",
        "Por eso tu exigencia contigo en el trabajo a veces te frena más de lo que te ayuda."),
    ("Uranus", "Ascendant"): (
        "Por eso, en una situación desconocida, puedes encontrar un enfoque en el que otros no habían pensado.",
        "Por eso puedes comportarte de forma inesperada, incluso para ti, cuando quieres mostrar tu independencia."),
    ("Uranus", "Medium_Coeli"): (
        "Por eso puedes encontrar soluciones poco convencionales en el trabajo, y son justo las que te distinguen.",
        "Por eso las ganas de libertad a veces chocan con las exigencias y las reglas del trabajo."),
    ("Neptune", "Ascendant"): (
        "Por eso puedes llegar a la gente con suavidad e imaginación y crear un ambiente especial a tu alrededor.",
        "Por eso la gente a veces ve en ti algo distinto de lo que eres, y cuesta explicarte."),
    ("Neptune", "Medium_Coeli"): (
        "Por eso puedes llevar imaginación y compasión a tu trabajo, y eso lo vuelve especial.",
        "Por eso los sueños de una vocación a veces no coinciden con lo que se puede hacer ahora en el trabajo."),
    ("Pluto", "Ascendant"): (
        "Por eso puedes causar una impresión fuerte y notar lo que la gente esconde.",
        "Por eso a veces te muestras con recelo, y a la gente le cuesta acercarse a ti."),
    ("Pluto", "Medium_Coeli"): (
        "Por eso puedes cambiar tu trabajo, o tu forma de hacerlo, a fondo y a tu manera.",
        "Por eso las ganas de tener influencia en el trabajo a veces llevan a una lucha que te desgasta."),
}

# Consejo para un par: STEP[(punto, punto)] = (quintil, semisextil)
STEP = {
    ("Sun", "Moon"): (
        "elige algo que te acerque a tu meta y a la vez te dé paz, y hazlo con regularidad.",
        "antes de una decisión importante, anota lo que quieres y lo que necesitas para estar en calma. Busca una "
        "opción que tenga las dos cosas."),
    ("Sun", "Venus"): (
        None,
        "cuando te inviten a algún lugar, revisa antes de responder si ese día te quedará una hora para descansar."),
    ("Sun", "Mars"): (
        "cuando emprendas algo difícil, piensa al menos una forma de hacerlo distinta de la habitual.",
        "antes de lanzarte a algo, escribe una frase sobre cómo te acerca a tu meta."),
    ("Sun", "Jupiter"): (
        "cuéntale a alguien tu meta de forma que se vea a quién más podría ayudar.",
        "cuando quieras emprender algo nuevo y grande, revisa primero que te quede tiempo para lo que ya empezaste."),
    ("Sun", "Saturn"): (
        "divide un plan grande en unas cuantas etapas y anota en tu calendario una fecha para la primera.",
        "cuando las dudas frenen una decisión, nombra una condición con la que te animas a empezar y revisa si ya "
        "se cumple."),
    ("Sun", "Uranus"): (
        "esta semana, prueba una forma nueva de hacer una tarea conocida y observa qué cambió.",
        "antes de cambiar algo de golpe, pregúntate si eso te acerca a la meta que ya elegiste."),
    ("Sun", "Neptune"): (
        "anota un sueño y, al lado, el primer paso pequeño que puedes dar esta semana.",
        "cuando no tengas claro qué quieres, describe cómo se vería el resultado dentro de un año y reléelo al día "
        "siguiente."),
    ("Sun", "Pluto"): (
        "cuando algo no funcione, anota tres posibles causas y empieza por la que sueles evitar.",
        "fíjate en una cosa que mantienes bajo control total y deja que alguien la haga a su manera."),
    ("Sun", "Ascendant"): (
        "antes de conocer a alguien, piensa una frase sobre lo que te entusiasma ahora.",
        "cuando alguien saque conclusiones apresuradas sobre ti, di brevemente qué es lo que de verdad te importa."),
    ("Sun", "Medium_Coeli"): (
        "añade a tu trabajo actual un detalle que muestre tu propio enfoque.",
        "anota qué parte de tu trabajo te importa de verdad y cuál es solo una obligación, y piensa cómo hacer más "
        "de la primera."),
    ("Moon", "Mercury"): (
        "por la noche, escribe unas frases sobre lo que sentiste durante el día, con tus propias palabras.",
        "cuando te cueste explicar cómo estás, empieza con un simple «Ahora mismo me siento…» y añade una palabra."),
    ("Moon", "Venus"): (
        "cambia una cosa pequeña en tu espacio para que resulte más agradable para ti y tus visitas.",
        "después de un encuentro agradable pero agotador, planea una hora de tranquilidad para ti."),
    ("Moon", "Mars"): (
        "cuando sientas que algo tiene que cambiar, da un primer paso pequeño ese mismo día.",
        "cuando sientas irritación, respira hondo unas cuantas veces o sal a caminar primero, y después responde."),
    ("Moon", "Jupiter"): (
        "dile a alguien que hoy tenga preocupaciones qué es exactamente lo que valoras de esa persona.",
        "antes de aceptar ayudar, revisa que te quede energía suficiente para ti."),
    ("Moon", "Saturn"): (
        "haz una lista corta de lo que te ayuda a calmarte y tenla a mano.",
        "una vez por semana, cuéntale a alguien cercano uno de tus sentimientos, aunque preferirías callarlo."),
    ("Moon", "Uranus"): (
        "cuando cambien los planes, piensa en una cosa nueva y pequeña que te ayude a sentirte bien.",
        "cuando tu ánimo cambie de repente, anota qué pasó justo antes, para descubrir un patrón más adelante."),
    ("Moon", "Neptune"): (
        "intenta expresar tu ánimo en un dibujo, en música o en unas palabras en una nota.",
        "después de una conversación que te agotó, pregúntate cuáles de esos sentimientos son tuyos y cuáles no."),
    ("Moon", "Pluto"): (
        "cuando alguien te cuente algo difícil, solo escucha y nombra el sentimiento que oíste.",
        "cada pocos días, anota lo que te afectó, para que los sentimientos no se acumulen."),
    ("Moon", "Ascendant"): (
        "en un lugar nuevo, empieza la conversación preguntando cómo se siente la otra persona.",
        "si delante de otros tienes que esconder el cansancio, permítete un breve descanso a solas."),
    ("Moon", "Medium_Coeli"): (
        "piensa cómo podrías cuidar a la gente en tu trabajo y da un paso así.",
        "reserva en tu agenda un tiempo sin asuntos de trabajo y protégelo como una reunión importante."),
    ("Mercury", "Venus"): (
        "reescribe un mensaje importante para que no solo sea preciso, sino también agradable de leer.",
        "antes de una conversación difícil, anota tu idea principal y una frase cálida para empezar."),
    ("Mercury", "Mars"): (
        "en una discusión, da un ejemplo inesperado en lugar de repetir tu argumento.",
        "antes de responder un mensaje desagradable, espera al menos diez minutos."),
    ("Mercury", "Jupiter"): (
        "explícale a alguien un tema complicado con una frase y un ejemplo.",
        "después de leer o conversar, anota la idea principal y un detalle que valga la pena recordar."),
    ("Mercury", "Saturn"): (
        "haz un plan de tres puntos para algo complicado y empieza por el primero.",
        "escribe un borrador de lo que te da miedo decir, y deja que sea imperfecto."),
    ("Mercury", "Uranus"): (
        "lleva una libreta o el teléfono a mano para anotar enseguida las ideas inesperadas.",
        "cuando aparezca una idea nueva, anótala, pero termina primero lo que ya empezaste."),
    ("Mercury", "Neptune"): (
        "intenta describir un estado de ánimo o un lugar conocido mediante una comparación.",
        "después de una conversación importante, anota qué acordaron exactamente y envía un resumen breve."),
    ("Mercury", "Pluto"): (
        "en tu próxima conversación, haz una pregunta que ayude a llegar a la verdadera razón.",
        "en una conversación, repite primero con tus palabras lo que oíste, y después pregunta."),
    ("Mercury", "Ascendant"): (
        "antes de una reunión, piensa una pregunta interesante para empezar.",
        "en un grupo nuevo, escucha primero unos minutos y después habla de ti."),
    ("Mercury", "Medium_Coeli"): (
        "prepara un relato de un minuto sobre lo que haces y por qué es útil.",
        "anota tres cosas que salieron bien en el trabajo el mes pasado y comparte al menos una."),
    ("Venus", "Mars"): (
        "cuando pidas algo, di directamente qué quieres y añade qué les dará a ambos.",
        "cuando quieras ceder para mantener la paz, di primero una frase sobre lo que quieres tú."),
    ("Venus", "Jupiter"): (
        "muéstrale a alguien un lugar, un libro o una música que te inspire, y di por qué.",
        "antes de una compra o una promesa no planeada, deja la decisión para el día siguiente."),
    ("Venus", "Saturn"): (
        "toma algo que usas a diario y hazlo más práctico y más bonito a la vez.",
        "dile a alguien a quien valoras qué es exactamente lo que le agradeces."),
    ("Venus", "Uranus"): (
        "prueba una combinación poco común en tu ropa, en un diseño o en un regalo, y observa la reacción.",
        "dile a alguien cercano cuánto tiempo a solas necesitas, para que no se tome como alejamiento."),
    ("Venus", "Neptune"): (
        "esta semana, busca tiempo para un arte que te conmueva y compártelo con alguien.",
        "cuando una persona nueva te fascine, anota lo que de verdad sabes de ella y lo que solo imaginas."),
    ("Venus", "Pluto"): (
        "anota qué te conmovió profundamente en un libro, una película o una conversación, y por qué.",
        "cuando sientas celos o ganas de controlar, pon tu preocupación en palabras, no en actos."),
    ("Venus", "Ascendant"): (
        "añade a tu imagen un detalle que de verdad te guste, aunque sea poco común.",
        "fíjate cuándo aceptas algo solo para caer bien, y al menos una vez di lo que piensas."),
    ("Venus", "Medium_Coeli"): (
        "prepara dos versiones de un mismo trabajo y pregúntale a alguien de confianza cuál es más práctica y por "
        "qué.",
        "encuentra algo que disfrutes en tu trabajo y dedícale más tiempo."),
    ("Mars", "Jupiter"): (
        "elige algo que te inspire y decide un primer paso que puedas dar hoy.",
        "antes de empezar algo nuevo, termina o deja a un lado una de las cosas que ya empezaste."),
    ("Mars", "Saturn"): (
        "reparte una tarea complicada en unos cuantos días y haz un punto cada día.",
        "cuando sientas que no avanzas, haz la acción más pequeña posible, algo que no lleve más de diez minutos."),
    ("Mars", "Uranus"): (
        "cuando las cosas no salgan según el plan, piensa dos formas nuevas de actuar y elige una.",
        "antes de tomar una decisión brusca, date al menos una hora para pensarla."),
    ("Mars", "Neptune"): (
        "elige algo en lo que creas y dedícale un poco de tiempo esta semana.",
        "cuando te falte energía, anota una acción concreta para hoy y no asumas nada más."),
    ("Mars", "Pluto"): (
        "decide qué es lo más importante ahora y dedícale el mejor momento de tu día.",
        "cuando quieras presionar para que las cosas salgan a tu manera, pregunta primero qué piensa la otra "
        "persona."),
    ("Mars", "Ascendant"): (
        "con algo nuevo, da hoy el primer paso sin esperar el momento perfecto.",
        "en una situación nueva, observa primero unos minutos y después actúa."),
    ("Mars", "Medium_Coeli"): (
        "propón en el trabajo una idea que puedas llevar a cabo tú.",
        "cuando las reglas del trabajo te molesten, anota qué parte de la tarea puedes hacer a tu manera."),
    ("Jupiter", "Saturn"): (
        "anota una meta grande y, al lado, tres pasos que te acerquen a ella en un mes.",
        "cuando dudes si emprender algo nuevo, calcula cuánto tiempo y energía te llevará cada semana."),
    ("Jupiter", "Uranus"): (
        "esta semana, di que sí a una propuesta nueva que te interese.",
        "antes de aprovechar una oportunidad nueva, compárala con lo que ya tienes."),
    ("Jupiter", "Neptune"): (
        "cuéntale tu sueño a alguien de confianza y pregúntale qué opina.",
        "antes de una decisión importante, escribe los hechos aparte de tus esperanzas."),
    ("Jupiter", "Pluto"): (
        "anota un cambio que de verdad mejoraría tu vida y da el primer paso.",
        "elige una meta grande para este año y deja las demás a un lado."),
    ("Jupiter", "Ascendant"): (
        "en un grupo nuevo, habla de lo que te inspira ahora.",
        "antes de prometer algo, revisa que tengas tiempo para ello."),
    ("Jupiter", "Medium_Coeli"): (
        "anota qué te gustaría aprender para tu trabajo y busca una primera fuente.",
        "elige una habilidad nueva que te ayude en tu trabajo actual y empieza por ella."),
    ("Saturn", "Uranus"): (
        "elige una forma de trabajar ya conocida y mejora un detalle de ella.",
        "elige un hábito diario y prueba otra versión durante una semana. Después decide cuál te sienta mejor."),
    ("Saturn", "Neptune"): (
        "elige un plan y decide cuánto tiempo puedes dedicarle cada semana.",
        "anota un sueño y, al lado, un primer paso que no lleve más de media hora."),
    ("Saturn", "Pluto"): (
        "elige un problema de hace tiempo y escribe un plan de tres pasos para resolverlo poco a poco.",
        "nombra una cosa que hace tiempo no funciona y decide qué harás con ella este mes."),
    ("Saturn", "Ascendant"): (
        "en una situación nueva, propón un plan de acción, aunque sea sencillo.",
        "en un lugar nuevo, di unas palabras sobre ti, aunque preferirías callar."),
    ("Saturn", "Medium_Coeli"): (
        "fija una meta profesional para el año y marca tres puntos de control en tu calendario.",
        "anota una tarea de trabajo que ya hiciste bien, aunque te parezca menor."),
    ("Uranus", "Ascendant"): (
        "antes de algo nuevo, anota tu forma habitual de empezar y otra muy distinta. Elige la que sea más fácil de "
        "probar.",
        "cuando notes que actúas en contra de lo que se espera, pregúntate si de verdad lo quieres."),
    ("Uranus", "Medium_Coeli"): (
        "propón una solución nueva en el trabajo y acuerda cómo ponerla a prueba.",
        "busca en el trabajo una tarea en la que puedas elegir tú cómo hacerla."),
    ("Neptune", "Ascendant"): (
        "en un grupo nuevo, comparte algo que te inspire: una música, una película o una idea.",
        "cuando sientas que no te entendieron, di con claridad qué querías decir."),
    ("Neptune", "Medium_Coeli"): (
        "busca en el trabajo un espacio para un enfoque creativo y pruébalo esta semana.",
        "anota cómo sería tu trabajo ideal y encuentra al menos un rasgo parecido en el actual."),
    ("Pluto", "Ascendant"): (
        "en una conversación importante, confía en tu primera impresión, pero compruébala con una pregunta.",
        "en un grupo nuevo, comparte algo sencillo sobre ti, para que a la gente le sea más fácil empezar a hablar."),
    ("Pluto", "Medium_Coeli"): (
        "decide una cosa del trabajo que valga la pena cambiar y propón cómo hacerlo.",
        "cuando en el trabajo empiece una lucha por la influencia, pregúntate si vale tu energía."),
}

# Dónde se ve en la vida: la casa del planeta. SCENE — quintil (después de «así que …»), NEED — semisextil
SCENE = {
    "Sun": {
        1: "tu estilo propio se nota en cuanto empiezas algo nuevo",
        2: "puedes encontrar tu propia forma de ganar o administrar el dinero",
        3: "tu enfoque se nota en cómo explicas las cosas y aprendes",
        4: "puedes organizar tu casa a tu manera, para que te llene de energía",
        5: "esta capacidad se ve sobre todo en la creatividad, los pasatiempos y el juego",
        6: "puedes encontrar una forma más práctica de hacer las tareas diarias",
        7: "esta capacidad se ve sobre todo en los proyectos compartidos y los acuerdos",
        8: "puedes encontrar una salida en situaciones difíciles cuando otros se pierden",
        9: "puedes unir conocimientos de distintos campos en una visión propia",
        10: "tu estilo puede convertirse en tu carta de presentación en el trabajo",
        11: "puedes ofrecer ideas poco comunes a tus amistades o a un equipo",
        12: "tus mejores ideas pueden llegarte cuando estás a solas",
    },
    "Moon": {
        1: "la gente puede notar enseguida tu sinceridad",
        2: "puedes intuir en qué vale la pena gastar y en qué no",
        3: "puedes poner los sentimientos en las palabras justas",
        4: "puedes crear en casa un ambiente acogedor especial",
        5: "los sentimientos fluyen con facilidad hacia tu creatividad o tu juego",
        6: "puedes intuir qué ritmo diario te sienta bien",
        7: "puedes percibir con finura lo que necesita otra persona",
        8: "puedes apoyar a alguien en una crisis de forma que se le haga más llevadera",
        9: "puedes intuir qué conocimientos necesitas de verdad",
        10: "puedes llevar el cuidado a tu trabajo, y eso se nota",
        11: "puedes percibir el ánimo de un grupo y sostenerlo",
        12: "puedes entender tus sentimientos cuando pasas tiempo a solas",
    },
    "Mercury": {
        1: "puedes despertar enseguida el interés de la gente con tu forma de pensar",
        2: "puedes encontrar soluciones prácticas en asuntos de dinero",
        3: "en conversaciones y estudios puedes encontrar la palabra justa",
        4: "puedes encontrar la forma de llegar a acuerdos en casa",
        5: "puedes jugar con las palabras, bromear e inventar historias",
        6: "puedes organizar las tareas diarias para que lleven menos tiempo",
        7: "puedes encontrar palabras que te ayudan a llegar a acuerdos con otros",
        8: "puedes hablar de temas difíciles con calma y claridad",
        9: "puedes explicar ideas complejas con palabras sencillas",
        10: "puedes presentar tu trabajo de forma convincente",
        11: "puedes reunir a la gente en torno a una idea común",
        12: "tus ideas pueden ordenarse mejor cuando escribes para ti",
    },
    "Venus": {
        1: "tu gusto se nota en tu aspecto y en tu forma de estar",
        2: "puedes encontrar cosas bonitas a un precio razonable",
        3: "puedes hablar de forma agradable y encontrar puntos en común",
        4: "puedes hacer tu casa bonita y acogedora",
        5: "esta capacidad se ve en la creatividad, los pasatiempos y las citas",
        6: "puedes hacer más agradables las tareas diarias",
        7: "en el trabajo compartido puedes ver una solución que conviene a ambas partes",
        8: "puedes intuir cómo acercarte a alguien sin prisas",
        9: "puedes encontrar belleza en otras culturas e ideas",
        10: "tu gusto puede convertirse en una parte visible de tu trabajo",
        11: "puedes encontrar con facilidad amistades con intereses comunes",
        12: "puedes encontrar alegría en cosas tranquilas que otros no notan",
    },
    "Mars": {
        1: "puedes empezar lo nuevo con decisión e ingenio",
        2: "puedes encontrar formas enérgicas de ganar dinero",
        3: "puedes encontrar rápido una respuesta en una discusión",
        4: "puedes encargarte de las tareas de la casa y hacerlas a tu manera",
        5: "esta capacidad se ve en el deporte, la creatividad o los juegos",
        6: "puedes descubrir rápido cómo manejar tu carga de trabajo",
        7: "en los asuntos compartidos puedes defenderte con honestidad e ingenio",
        8: "puedes actuar con decisión cuando las cosas se ponen difíciles",
        9: "puedes defender tus convicciones con pasión",
        10: "puedes mostrar iniciativa en el trabajo y abrir camino",
        11: "puedes entusiasmar a tus amistades o a un equipo con una causa común",
        12: "puedes hacer tu mejor trabajo cuando nadie te apura",
    },
    "Jupiter": {
        1: "puedes inspirar a la gente desde la primera impresión",
        2: "puedes ver cómo hacer crecer tus recursos",
        3: "puedes explicar las cosas de forma atractiva y enseñar a otros",
        4: "puedes hacer de tu casa un lugar al que la gente va con gusto",
        5: "esta capacidad se ve en la creatividad y los pasatiempos",
        6: "puedes ver un sentido más amplio en el trabajo diario",
        7: "puedes encontrar acuerdos que benefician a ambas partes",
        8: "puedes ver oportunidades incluso en una crisis",
        9: "puedes reunir conocimientos de distintos campos en un solo cuadro",
        10: "puedes ver cómo ampliar tu trabajo",
        11: "puedes reunir a tu alrededor a personas afines",
        12: "puedes encontrar sentido en la quietud y la reflexión",
    },
    "Saturn": {
        1: "puedes mostrarte como alguien en quien se puede confiar",
        2: "puedes armar un plan financiero que de verdad funcione",
        3: "puedes explicar lo complejo con claridad y orden",
        4: "puedes poner en casa un orden que les sirva a todos",
        5: "puedes seguir perfeccionando durante años una actividad que te gusta",
        6: "puedes organizar el trabajo diario para que marche sin tropiezos",
        7: "puedes llegar a acuerdos de forma confiable y honesta",
        8: "puedes mantener la cabeza fría en una crisis",
        9: "puedes dominar lo nuevo en profundidad y con método",
        10: "puedes construir una carrera paso a paso",
        11: "puedes encargarte de organizar un proyecto común",
        12: "puedes trabajar con concentración por tu cuenta",
    },
    "Uranus": {
        1: "puedes aparecer de formas inesperadas y quedar en la memoria",
        2: "puedes encontrar formas poco comunes de ganar dinero",
        3: "en una conversación puedes hacer una pregunta que muestra un tema conocido desde otro lado",
        4: "puedes organizar tu casa de una forma poco común pero práctica",
        5: "puedes inventar ideas originales para la creatividad o el juego",
        6: "puedes encontrar formas nuevas de hacer las cosas de cada día",
        7: "puedes ofrecer soluciones poco convencionales en los asuntos compartidos",
        8: "puedes encontrar una salida inesperada de una crisis",
        9: "puedes ver las cosas desde un ángulo poco común",
        10: "puedes innovar en tu trabajo",
        11: "puedes llevar ideas frescas a tus amistades o a un equipo",
        12: "pueden llegarte ideas inesperadas cuando estás a solas",
    },
    "Neptune": {
        1: "la gente puede percibir en ti una suavidad y una imaginación especiales",
        2: "puedes intuir qué trabajo te daría a la vez dinero e inspiración",
        3: "puedes hablar con imágenes e inspirar con las palabras",
        4: "puedes crear en casa un ambiente de calma",
        5: "esta capacidad se ve en la música, el dibujo u otra forma de creatividad",
        6: "puedes llevar la creatividad al trabajo diario",
        7: "puedes percibir a otra persona sin muchas palabras",
        8: "puedes acompañar a la gente en sus momentos más difíciles",
        9: "puedes percibir sentido donde otros solo ven hechos",
        10: "puedes llevar imaginación y compasión a tu trabajo",
        11: "puedes inspirar a tus amistades con un sueño común",
        12: "tu imaginación funciona mejor en la quietud",
    },
    "Pluto": {
        1: "puedes causar una impresión fuerte sin muchas palabras",
        2: "puedes ver cómo hacer rendir más tus recursos",
        3: "puedes hacer preguntas que van al fondo del asunto",
        4: "puedes cambiar la forma de hacer las cosas en casa cuando ya no sirve",
        5: "esta capacidad se ve en una creatividad profunda e intensa",
        6: "puedes encontrar y eliminar la causa de los problemas cotidianos",
        7: "puedes entender lo que de verdad pasa en las relaciones",
        8: "puedes atravesar las crisis y encontrar en ellas una fuerza nueva",
        9: "puedes estudiar a fondo lo que te interesa",
        10: "puedes cambiar tu trabajo a fondo y a tu manera",
        11: "puedes influir en un grupo cuando necesita cambiar",
        12: "puedes entender tus motivos más profundos cuando estás a solas",
    },
}
NEED = {
    "Sun": {
        1: "necesitas mostrarte tal como eres",
        2: "necesitas ganar tu propio dinero y decidir en qué gastarlo",
        3: "necesitas que tu opinión se escuche",
        4: "en casa necesitas un espacio propio",
        5: "necesitas actividades por gusto en las que puedas mostrar quién eres",
        6: "en el trabajo diario necesitas ver tu propio aporte",
        7: "en las relaciones necesitas seguir siendo tú",
        8: "en situaciones difíciles necesitas conservar tu propia elección",
        9: "necesitas tu propia visión del mundo",
        10: "en el trabajo necesitas alcanzar tu propia meta",
        11: "entre tus amistades necesitas un papel propio",
        12: "puede que necesites soledad para recuperar energía",
    },
    "Moon": {
        1: "necesitas que la gente vea cómo te sientes",
        2: "la seguridad en el dinero y las cosas te da paz",
        3: "hablar de lo que viviste te da paz",
        4: "en casa necesitas calidez y previsibilidad",
        5: "necesitas placeres sencillos que te levanten el ánimo",
        6: "un ritmo diario cómodo te da paz",
        7: "necesitas a alguien cercano con quien compartir",
        8: "sueles guardarte los sentimientos hasta que confías en alguien",
        9: "la sensación de sentido y de espacio te da paz",
        10: "necesitas que te valoren en el trabajo",
        11: "necesitas amistades con quienes estés a gusto",
        12: "necesitas tiempo a solas para ordenar tus sentimientos",
    },
    "Mercury": {
        1: "sueles decir lo que piensas enseguida",
        2: "piensas de forma práctica y sopesas las consecuencias",
        3: "en una conversación pasas rápido de un tema a otro",
        4: "en casa a menudo conversas sobre planes y novedades",
        5: "te encanta jugar con las palabras y las ideas",
        6: "en el trabajo te fijas en los detalles y el orden",
        7: "necesitas conversar las decisiones con otros",
        8: "sueles pensar largo y a fondo en las cosas difíciles",
        9: "te interesan las grandes ideas y otros puntos de vista",
        10: "en el trabajo explicas y negocias mucho",
        11: "te encanta intercambiar ideas con tus amistades",
        12: "a menudo te guardas tus pensamientos",
    },
    "Venus": {
        1: "necesitas verte bien y caer bien",
        2: "disfrutas gastar en cosas bonitas y de buena calidad",
        3: "disfrutas las conversaciones ligeras y conocer gente nueva",
        4: "en casa te importan la belleza y la comodidad",
        5: "la creatividad, la diversión y las citas te dan alegría",
        6: "te gusta que el trabajo diario transcurra en un ambiente agradable",
        7: "en las relaciones te importan la armonía y la igualdad",
        8: "para ti, la cercanía significa una confianza profunda",
        9: "te gusta descubrir culturas y lugares nuevos",
        10: "en el trabajo necesitas que te valoren y te aprecien",
        11: "a menudo encuentras momentos agradables entre tus amistades",
        12: "las cosas tranquilas y privadas te dan alegría",
    },
    "Mars": {
        1: "sueles actuar rápido e ir por delante",
        2: "buscas ganar dinero con energía",
        3: "en una conversación defiendes rápido tu opinión",
        4: "en casa tomas las cosas en tus manos",
        5: "necesitas movimiento, emoción y competencia",
        6: "en el trabajo diario sueles hacerlo todo rápido",
        7: "en las relaciones dices directamente lo que quieres",
        8: "en una crisis sueles actuar con decisión",
        9: "defiendes tus convicciones con pasión",
        10: "en el trabajo buscas actuar con independencia",
        11: "en un equipo tomas la iniciativa",
        12: "a menudo te guardas la irritación",
    },
    "Jupiter": {
        1: "necesitas mantener la apertura a lo nuevo",
        2: "sueles gastar con generosidad",
        3: "te gusta aprender y compartir lo que sabes",
        4: "en casa necesitas espacio y hospitalidad",
        5: "necesitas actividades que amplíen tus horizontes",
        6: "en el trabajo necesitas ver el sentido",
        7: "en las relaciones valoras la generosidad y la confianza",
        8: "crees que incluso una crisis puede llevar a algo mejor",
        9: "te importan los viajes, el estudio y la búsqueda de sentido",
        10: "en el trabajo buscas crecer y encontrar más oportunidades",
        11: "necesitas un círculo amplio de personas afines",
        12: "la quietud y la reflexión te devuelven la fuerza",
    },
    "Saturn": {
        1: "en público te muestras con reserva y cuidado",
        2: "con el dinero necesitas un plan y una reserva",
        3: "eliges tus palabras con mucho cuidado",
        4: "en casa puede que necesites reglas claras",
        5: "eres exigente contigo en el trabajo creativo",
        6: "en el trabajo diario necesitas orden y un horario",
        7: "en las relaciones necesitas acuerdos claros",
        8: "te cuesta confiar en otros hasta que lo compruebas",
        9: "en el estudio buscas método y profundidad",
        10: "en el trabajo eres exigente contigo y actúas con cuidado",
        11: "entre tus amistades te quedas con un círculo pequeño de gente de confianza",
        12: "a menudo te guardas tus preocupaciones",
    },
    "Uranus": {
        1: "necesitas actuar con independencia",
        2: "tus ingresos pueden ser irregulares",
        3: "en una conversación a menudo saltas a ideas nuevas",
        4: "en casa necesitas libertad más que una rutina rígida",
        5: "necesitas pasatiempos poco comunes",
        6: "en el trabajo te cuesta mantener mucho tiempo un mismo horario",
        7: "en las relaciones necesitas libertad",
        8: "en una crisis sueles cambiarlo todo de una vez",
        9: "te atraen las ideas poco comunes",
        10: "en el trabajo necesitas libertad para decidir",
        11: "te atraen las personas y las comunidades poco comunes",
        12: "las ideas nuevas te llegan de repente cuando estás a solas",
    },
    "Neptune": {
        1: "la gente a menudo ve en ti lo que quiere ver",
        2: "con el dinero tiendes a la despreocupación o a soñar",
        3: "en una conversación a veces adivinas más de lo que preguntas",
        4: "en casa necesitas quietud y un ambiente de ensueño",
        5: "necesitas un trabajo creativo donde tu imaginación pueda volar",
        6: "en el trabajo diario te cuesta seguir un horario claro",
        7: "en las relaciones tiendes a idealizar a la otra persona",
        8: "absorbes con facilidad los sentimientos de otras personas",
        9: "te atraen la búsqueda espiritual y los sueños lejanos",
        10: "en el trabajo buscas una vocación, no solo un sueldo",
        11: "entre tus amistades puedes dar más de lo que recibes",
        12: "necesitas tiempo a solas para recuperarte",
    },
    "Pluto": {
        1: "te mantienes en guardia hasta que confías",
        2: "con el dinero necesitas controlarlo todo",
        3: "en una conversación buscas el sentido oculto",
        4: "en casa necesitas tener voz en lo que pasa",
        5: "te entregas a las cosas en profundidad y por completo",
        6: "en el trabajo sueles controlarlo todo",
        7: "en las relaciones necesitas profundidad y confianza total",
        8: "las crisis te transforman profundamente",
        9: "buscas la verdad y no te conformas con respuestas fáciles",
        10: "en el trabajo necesitas tener influencia",
        11: "en un grupo notas la lucha oculta por la influencia",
        12: "te guardas las vivencias profundas",
    },
}

ANGLE = {
    "Ascendant": {"Ari": "audacia y franqueza", "Tau": "calma y un ritmo sin prisas",
                  "Gem": "curiosidad y ligereza", "Can": "sensibilidad y cautela",
                  "Leo": "generosidad y confianza", "Vir": "atención al detalle", "Lib": "cortesía y tacto",
                  "Sco": "ojo para lo esencial", "Sag": "apertura y optimismo",
                  "Cap": "reserva y serenidad", "Aqu": "independencia y cordialidad",
                  "Pis": "suavidad y sensibilidad"},
    "Medium_Coeli": {"Ari": "ganas de dirigir las cosas por tu cuenta", "Tau": "afán de resultados duraderos",
                     "Gem": "un don para explicar", "Can": "cuidado por la gente", "Leo": "ganas de que te noten",
                     "Vir": "amor por la precisión", "Lib": "un don para llegar a acuerdos",
                     "Sco": "afán de llegar al fondo de las cosas", "Sag": "afán de horizontes más amplios",
                     "Cap": "constancia y responsabilidad", "Aqu": "ganas de cambiar lo de siempre",
                     "Pis": "sensibilidad e imaginación"},
}
ANGLE_LINE = "{A} {loc} añade {x}."
SCENE_FIRST = "{A} está en la casa {nth}, así que {scene}."
SCENE_SECOND = "{A} está en la casa {nth}, lo que significa que {scene}."
SCENE_SAME = "{A} también está en la casa {nth}, lo que significa que {scene}."
NEED_HOUSES = "{A} está en la casa {n1}, y {b}, en la {n2}."
NEED_SAME = "{A} y {b} están en la casa {nth}."
NEED_ONE = "{A} está en la casa {nth}, así que {need}."
NEED_JOIN = "{x}, mientras que {y}."
NEED_ALSO = "{x}. Al mismo tiempo, {y}."

# Circunstancias adicionales (solo «Completo» y PDF)
MORE_LEAD = ["Otros aspectos también influyen en este vínculo.", "Aquí también cuentan otros aspectos de tu carta.",
             "Otros aspectos se suman a este vínculo."]
MORE_LEAD_ONE = ["Aquí cuenta un aspecto más.", "Un aspecto más se suma a este vínculo.",
                 "Un aspecto más influye en este vínculo."]
MORE_LINE = "{other} {rel} {target}, así que {text}."
REL = {"soft": "está en armonía con", "conj": "está junto a", "hard": "está en tensión con"}
OTHER = {
    "Sun": {"soft": "te resulta más fácil apoyarte en tus propias metas",
            "conj": "mucho depende de lo que tú quieras",
            "hard": "a veces tienes que elegir entre tu propia meta y otras necesidades"},
    "Moon": {"soft": "puede resultarte más fácil decir con calma lo que te importa",
             "conj": "mucho depende de tu estado de ánimo",
             "hard": "tu estado de ánimo a veces te impide hacer lo que decidiste"},
    "Mercury": {"soft": "te resulta más fácil poner tu idea en palabras",
                "conj": "mucho depende de cómo lo piensas y lo dices",
                "hard": "las palabras a veces se adelantan al pensamiento"},
    "Venus": {"soft": "te resulta más fácil llegar a acuerdos con suavidad",
              "conj": "importa que la tarea te dé gusto",
              "hard": "las ganas de agradar a veces estorban"},
    "Mars": {"soft": "puede resultarte más fácil actuar con constancia una vez que eliges un primer paso",
             "conj": "hacen falta mucha energía y movimiento",
             "hard": "a veces quieres actuar antes de haberlo pensado"},
    "Jupiter": {"soft": "puede resultarte más fácil compartir tu idea abiertamente",
                "conj": "hay más fe y más alcance",
                "hard": "a veces quieres asumir más de lo que puedes hacer de forma realista"},
    "Saturn": {"soft": "te resulta más fácil terminar lo que empiezas",
               "conj": "hacen falta paciencia y un plan",
               "hard": "las dudas y la cautela a veces te frenan"},
    "Uranus": {"soft": "te resulta más fácil probar cosas nuevas",
               "conj": "puede importarte decidir por tu cuenta cómo actuar",
               "hard": "los cambios repentinos a veces te sacan de tu ritmo"},
    "Neptune": {"soft": "la imaginación y la intuición te ayudan",
                "conj": "la línea entre el sueño y la realidad se vuelve fina",
                "hard": "a veces quieres actuar por una corazonada"},
    "Pluto": {"soft": "tienes fuerza para un cambio profundo",
              "conj": "hay mucha fuerza que vale la pena dirigir de forma consciente",
              "hard": "las ganas de controlarlo todo a veces estorban"},
    "Ascendant": {"soft": "la gente nota con facilidad tu fuerza",
                  "conj": "tu estilo se ve desde la primera impresión",
                  "hard": "a veces cuesta mostrar a la gente lo que te importa"},
    "Medium_Coeli": {"soft": "el trabajo a menudo te da la oportunidad de usarlo",
                     "conj": "el trabajo se vuelve especialmente importante para esto",
                     "hard": "las exigencias del trabajo a veces tiran en otra dirección"},
}
SHARED = ("Las personas nacidas pocos días o meses antes o después que tú pueden tener este ángulo también. Sus casas, "
          "en cambio, dependen de la hora y el lugar de nacimiento, así que este aspecto se manifiesta distinto en "
          "cada vida.")
SLOW = ("{A} y {b} se mueven despacio, así que muchas personas nacidas en años cercanos tienen este aspecto. Por sí "
        "solo dice poco de tu carácter personal. Los aspectos al Sol, la Luna, Mercurio, Venus, Marte y el Ascendente "
        "dicen más de ti.")

RULE = ("el quintil es de 72°, el semisextil de 30°, con un orbe de hasta {orb}° (lo calcula la biblioteca); las "
        "circunstancias son aspectos mayores de hasta 4°")

STEP_PAIR = "{A} y {b}"
STEP_HOUSE = "{A} en la casa {nth}"
HOUSE_STEP = {
    "quintile": {
        1: "empieza una cosa nueva a tu manera y observa cómo reaccionan los demás.",
        2: "anota una habilidad tuya que podría ayudarte a ganar o ahorrar, y prueba usarla.",
        3: "cuando aprendas algo nuevo, explica la idea principal de dos maneras, por ejemplo con palabras y con un "
           "dibujo.",
        4: "cambia un detalle en casa para que el espacio te siente mejor.",
        5: "dedica esta semana una hora a un pasatiempo en el que puedas experimentar.",
        6: "busca una tarea diaria que podría ser más sencilla y prueba una forma nueva.",
        7: "propón una nueva forma de repartir el trabajo a la persona con quien haces algo en común.",
        8: "cuando surja una situación difícil, anota tres posibles salidas antes de elegir.",
        9: "elige un tema que te interese y busca una opinión contraria a la tuya.",
        10: "muestra en el trabajo algo que hiciste a tu manera y pide una opinión.",
        11: "propón a tus amistades o a un equipo una idea de algo que hacer en común.",
        12: "reserva media hora de quietud y anota los pensamientos que lleguen.",
    },
    "semi-sextile": {
        1: "antes de algo nuevo, pregúntate qué quieres tú, no qué se espera de ti.",
        2: "una vez por semana, revisa tus gastos y marca lo que de verdad te alegra.",
        3: "en una conversación, comprueba que te entendieron en lugar de suponerlo.",
        4: "nombra una regla de la casa que das por obvia y conversa sobre ella con quienes vives. Si vives en "
           "soledad, revisa si todavía la necesitas.",
        5: "planea una cosa solo por gusto y no la conviertas en una obligación.",
        6: "planea tu día con un poco de margen para lo inesperado.",
        7: "dile a alguien cercano una de tus necesidades directamente, sin indirectas.",
        8: "antes de una decisión importante sobre dinero compartido o confianza, date un día para pensarla.",
        9: "pon a prueba una de tus creencias en una conversación con alguien que piensa distinto.",
        10: "anota qué te importa a ti de tu trabajo y qué les importa a otros, y compáralo.",
        11: "antes de aceptar un proyecto en común, revisa que de verdad tengas tiempo.",
        12: "planea esta semana una tarde tranquila para ti y no la llenes con otras cosas.",
    },
}
