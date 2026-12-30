"""Biblioteca: «El simbolismo en la astrología» (26.12.2026). Українською — texts_library_symbols.py; будова та сама
(тест паритету сайту порівнює сторінки). Факти — лише ті, що звірено для української й англійської за статтями
англійської Вікіпедії з SOURCES; іспанські назви днів тижня — з «Names of the days of the week» (романські мови
зберегли латинські назви; прочитано 26.12.2026). Нових фактів не додано.
"""

FRAGMENT_TABLES = []

DIR = "simbolismo"
GROUP = "Sobre la astrología"
GROUP_LEAD = "De dónde salieron los símbolos de la astrología y cómo los vio la gente en distintas épocas."
ANCHOR = "sobre-la-astrologia"
NAME = "El simbolismo en la astrología"
MARK = "✦"
NICK = "de dónde salieron los glifos y las imágenes"
TITLE = "El simbolismo en la astrología: los glifos de Babilonia a hoy"
DESC = ("De dónde salieron los glifos de los planetas y de los signos, cómo se vieron en cada época y qué cambiaron "
        "en los calendarios, la medicina y el idioma.")
TOC = "Contenido"
SOURCES_TITLE = "Fuentes"
SOURCES_NOTE = "Los datos vienen de estos artículos de la Wikipedia en inglés (leídos el 25.12.2026):"
# Джерела фактів (на сторінці не показуються — рішення користувачки 25.12.2026: «загальновідомі»)
SOURCES = [
    ("Astrological symbols", "https://en.wikipedia.org/wiki/Astrological_symbols"),
    ("Planetary symbols", "https://en.wikipedia.org/wiki/Planetary_symbols"),
    ("History of astrology", "https://en.wikipedia.org/wiki/History_of_astrology"),
    ("Babylonian astrology", "https://en.wikipedia.org/wiki/Babylonian_astrology"),
    ("Zodiac", "https://en.wikipedia.org/wiki/Zodiac"),
    ("Week", "https://en.wikipedia.org/wiki/Week"),
    ("Names of the days of the week", "https://en.wikipedia.org/wiki/Names_of_the_days_of_the_week"),
    ("Zodiac Man", "https://en.wikipedia.org/wiki/Zodiac_Man"),
    ("Psychological astrology", "https://en.wikipedia.org/wiki/Psychological_astrology"),
    ("Catasterismi", "https://en.wikipedia.org/wiki/Catasterismi"),
    ("Dendera zodiac", "https://en.wikipedia.org/wiki/Dendera_zodiac"),
    ("Abu Ma'shar al-Balkhi", "https://en.wikipedia.org/wiki/Abu_Ma%27shar_al-Balkhi"),
    ("Johannes Kepler", "https://en.wikipedia.org/wiki/Johannes_Kepler"),
    ("Astrology and science", "https://en.wikipedia.org/wiki/Astrology_and_science"),
    ("Shawn Carlson", "https://en.wikipedia.org/wiki/Shawn_Carlson"),
]

LEAD = ("La astrología habla con símbolos. El glifo ♄ es a la vez el planeta Saturno, un dios romano, el plomo en la "
        "alquimia y el día de Saturno de la antigua semana planetaria, y el círculo de doce signos nació de un calendario babilónico. Este artículo cuenta de "
        "dónde salieron los símbolos astrológicos, cómo los vio la gente en distintas épocas y qué cambiaron en la "
        "vida cotidiana.")

SECTIONS = [
    ("que-es-un-simbolo", "Qué es un símbolo en la astrología", [
        "En la astrología, un símbolo es un signo que lleva todo un conjunto de significados. Cuando un astrólogo ve "
        "♂ en una carta, no lee solo «Marte». Detrás del glifo están el dios romano de la guerra, el hierro en la "
        "alquimia y el martes en la antigua semana planetaria. Un solo glifo recuerda todas esas capas a la vez.",
        "La astrología usa varios tipos de símbolos:",
        ["**glifos de los planetas**: ☉ ☽ ☿ ♀ ♂ ♃ ♄ y los más nuevos ♅ ♆ ♇;",
         "**glifos de los signos del zodiaco**: de ♈ a ♓;",
         "**glifos de los puntos de la carta**: los nodos ☊, Quirón ⚷, Lilith ⚸, y la marca ℞ del movimiento "
         "retrógrado;",
         "**las imágenes de los propios signos**: los animales, las personas y los objetos que la gente colocó en el "
         "cielo: el Carnero, los Gemelos, la Balanza."],
        "Lo que significa cada signo y cada planeta en una carta se cuenta en artículos aparte de la "
        "[Biblioteca](library). Este cuenta la historia de los símbolos en sí.",
    ]),
    ("mesopotamia", "Los primeros registros: el cielo como mensaje de los dioses", [
        "Los historiadores de la astrología creen que la gente ya anotaba los ciclos de la Luna hace 25 000 años. Sin "
        "embargo, el sistema astrológico organizado más antiguo que se conoce es el babilónico. Tomó forma en el II "
        "milenio a. C.",
        "Los babilonios tomaban los sucesos del cielo como mensajes de los dioses. Hacia el siglo XVI a. C., la "
        "colección de presagios Enūma Anu Enlil («Cuando Anu y Enlil…») ocupaba 70 tablillas de arcilla y unos 7000 "
        "presagios celestes.",
        "Esta astrología trataba casi por completo del Estado y del rey: los mensajes de los dioses iban dirigidos al "
        "gobernante. Los reyes recibían informes regulares sobre el cielo; por ejemplo, se conservan informes sobre "
        "eclipses de Luna para el rey asirio Asarhaddón (siglo VII a. C.). Todavía nadie hacía horóscopos para "
        "personas concretas.",
        "El calendario y la astrología estaban muy unidos. La costumbre de evitar los días cercanos a los eclipses y "
        "a las lunas nuevas pasó a la organización de cada mes.",
        "Los babilonios registraban las estrellas en catálogos. El catálogo MUL.APIN se compiló hacia el año 1000 "
        "a. C., y más tarde el zodiaco nació de listas como esa. Algunos nombres de constelaciones son muy antiguos: "
        "los sumerios llamaban a Géminis «los Grandes Gemelos» y a Cáncer «el Cangrejo de río».",
    ]),
    ("zodiaco", "Cómo nacieron los doce signos", [
        "Dividir el camino del Sol en 12 signos iguales fue un invento babilónico. Se introdujo a finales del siglo V "
        "a. C., muy probablemente hacia el año 401 a. C., cuando Babilonia estaba bajo dominio persa.",
        "Los signos se hicieron iguales por analogía con el calendario: 12 meses esquemáticos de 30 días cada uno. "
        "Por eso cada signo abarca exactamente 30°.",
        "El nombre «zodiaco» es griego: zōdiakos significa «relativo a los animalitos». El círculo recibió ese nombre "
        "porque en los signos predominan los animales y los seres míticos.",
        "Los catálogos de estrellas babilónicos llegaron a los astrónomos griegos en el siglo IV a. C. a través de "
        "Eudoxo de Cnido. Egipto tenía su propia división del cielo, 36 decanos de 10° cada uno; una lista completa "
        "ya aparece en la tumba del faraón Seti I (siglo XIV a. C.). En la Alejandría ptolemaica, la astrología "
        "babilónica se fundió con la egipcia y nació la astrología horoscópica, la raíz de la tradición occidental.",
        "El zodiaco más antiguo encontrado en Egipto es el de Dendera, de hacia el año 50 a. C.; su curioso destino "
        "se cuenta más abajo, en «Historias curiosas». Sobre la palabra griega «horóscopo» y su relación con el "
        "horizonte que sale, mira el artículo [«El ascendente»](point:Ascendant).",
    ]),
    ("glifos-de-los-planetas", "De dónde salieron los glifos de los planetas", [
        "Los glifos de los planetas no se inventaron de una vez: tomaron forma a lo largo de más de mil años. Sus "
        "antepasados son los atributos de los dioses. En el «planisferio Bianchini» romano del siglo II, que hoy está "
        "en el Louvre, los dioses planetarios sostienen sus emblemas:",
        ["Mercurio, el caduceo, la vara del heraldo;",
         "Venus, un collar con un cordón;",
         "Marte, una lanza;",
         "Júpiter, un bastón;",
         "Saturno, una guadaña;",
         "el Sol lleva una corona de rayos, y la Luna, una media luna sobre la cabeza."],
        "En los papiros griegos con horóscopos de la Antigüedad tardía, el Sol se dibujaba como un círculo con un "
        "rayo, y la Luna, como una media luna. Los glifos de Júpiter y Saturno son monogramas: las primeras letras "
        "de los nombres griegos de los dioses, fundidas. El glifo de Mercurio es un caduceo estilizado.",
        "En el compendio astrológico del erudito bizantino Juan Camatero (siglo XII), Júpiter es la letra griega "
        "zeta, la primera de Zeus, y Marte es un escudo redondo atravesado por una lanza.",
        "Las cruces de los glifos de los planetas aparecieron apenas a finales del siglo XV o principios del XVI. La "
        "investigadora Annie Maunder vio en ellas un intento de dar a los símbolos un sabor cristiano. Los glifos ya "
        "se ven familiares, por ejemplo, en un grabado de la traducción latina de «Sobre las grandes conjunciones» de "
        "Abu Ma'shar, impresa en Venecia en 1506. Su forma definitiva es un producto del Renacimiento europeo.",
        "Lo que significa cada planeta en una carta se cuenta en los artículos sobre el [Sol](planet:Sun), la "
        "[Luna](planet:Moon), [Mercurio](planet:Mercury), [Venus](planet:Venus), [Marte](planet:Mars), "
        "[Júpiter](planet:Jupiter) y [Saturno](planet:Saturn).",
    ]),
    ("glifos-de-los-signos", "Los glifos de los signos del zodiaco", [
        "Como los de los planetas, los glifos de los signos se conocen por manuscritos bizantinos medievales. Sus "
        "formas conocidas tomaron cuerpo en el Renacimiento como dibujos simplificados de los mismos animales y "
        "objetos.",
        "El glifo de Libra tiene una doble historia: los babilonios veían una balanza en esta parte del cielo, "
        "mientras que los griegos veían las pinzas del Escorpión. Una teoría relaciona el glifo de Cáncer con un "
        "escarabajo egipcio en escritura demótica.",
        "Los mitos y significados de cada signo están en los artículos de la biblioteca, por ejemplo, sobre "
        "[Libra](sign:Lib), [Escorpio](sign:Sco) y [Cáncer](sign:Can).",
    ]),
    ("nuevos-simbolos", "Planetas nuevos, símbolos nuevos", [
        "Cada vez que se encontraba un cuerpo nuevo en el cielo, alguien tenía que inventarle un glifo:",
        ["**Urano.** J. G. Köhler propuso un glifo que debía representar el platino, y el signo del platino combina "
         "los signos alquímicos del hierro (♂) y del oro (☉). En 1784 Lalande sugirió otro: un globo coronado por la "
         "inicial del apellido del descubridor.",
         "**Neptuno.** La Oficina de Longitudes francesa propuso tanto el nombre de Neptuno como el conocido tridente.",
         "**Plutón.** Los descubridores anunciaron el monograma PL junto con el nombre el 1 de mayo de 1930. Los "
         "astrólogos usan más a menudo otro glifo, un bidente; lo popularizó la revista estadounidense de Paul "
         "Clancy «American Astrology».",
         "**Quirón.** El glifo en forma de llave, que también es un monograma de las letras O y K, lo propuso el "
         "astrólogo Al Morrison. Sobre el punto en sí, mira el artículo [«Quirón»](point:Chiron).",
         "**Los primeros asteroides** también recibieron glifos justo después de su descubrimiento: Ceres, una hoz; "
         "Palas, una lanza; Juno, un cetro con una estrella; Vesta, un altar con fuego.",
         "**℞.** La marca del movimiento retrógrado viene de la abreviatura de los escribas de la palabra latina "
         "recipe. Qué es el movimiento retrógrado, en el artículo aparte [«Planetas retrógrados»](retro)."],
    ]),
    ("siete", "Siete planetas, siete metales, siete días", [
        "Los siete planetas visibles a simple vista, el Sol, la Luna, Mercurio, Venus, Marte, Júpiter y Saturno, se "
        "convirtieron en la base de varios sistemas que vivieron mucho más allá de la astrología.",
        "**Los metales.** Los alquimistas usaban los glifos de los planetas para los siete metales conocidos en la "
        "Antigüedad:",
        ["el Sol, el oro; la Luna, la plata;",
         "Mercurio, el azogue; Venus, el cobre;",
         "Marte, el hierro; Júpiter, el estaño; Saturno, el plomo."],
        "**La semana.** La semana empezó siendo «planetaria»: cada día llevaba el nombre de un planeta y del dios "
        "relacionado con él. De dónde viene este ciclo todavía se discute. En el año 321 d. C., el emperador "
        "Constantino el Grande decretó una semana de siete días en el Imperio romano. En español los planetas siguen "
        "en los nombres de cinco días, heredados del latín: el lunes es el día de la Luna, el martes el de Marte, el "
        "miércoles el de Mercurio, el jueves el de Júpiter y el viernes el de Venus. El sábado lleva el nombre del "
        "sabbat judío, y el domingo es «el día del Señor».",
        "**La biología.** Los glifos de Venus y Marte, ♀ y ♂, señalan lo femenino y lo masculino. La convención la "
        "introdujo Carl Linneo en la década de 1750.",
        "**La era digital.** Los glifos de los signos y de los planetas forman parte del estándar internacional "
        "Unicode, así que se pueden escribir en cualquier dispositivo: ♈ es U+2648, ♓ es U+2653. La Unión "
        "Astronómica Internacional, en cambio, aconseja usar abreviaturas con letras y no glifos en los trabajos "
        "científicos.",
    ]),
    ("hombre-zodiacal", "El cuerpo bajo los signos", [
        "En la época helenística surgió la idea de que cada signo rige una parte del cuerpo. Manilio dio la "
        "descripción más antigua en su Astronomica. La lista va de arriba abajo: Aries es la cabeza, Tauro el "
        "cuello, Géminis los hombros, y así hasta Piscis, al que le tocaron los pies.",
        "El dibujo del «Hombre de los signos» (en latín Homo signorum) aparecía a menudo en los calendarios "
        "medievales, los libros de horas y los tratados de medicina. Los médicos lo usaban para elegir el momento de "
        "una operación, de un remedio o de una sangría. Una regla atribuida a Ptolomeo aconsejaba no tocar con hierro "
        "una parte del cuerpo mientras la Luna estuviera en el signo que la rige.",
        "Esos dibujos todavía se imprimían a principios del siglo XVIII, por ejemplo, en un almanaque de 1702. Solo "
        "con el auge del enfoque científico en el siglo XVII los médicos dejaron poco a poco de buscar guía en el "
        "cielo.",
    ]),
    ("historias", "Historias curiosas", [
        ["**Mitos en el cielo.** Los griegos explicaban las constelaciones con mitos: se decía que los dioses habían "
         "colocado entre las estrellas a héroes y criaturas de las leyendas. Eratóstenes de Cirene reunió estas "
         "historias en un libro llamado Catasterismos, «Colocaciones entre las estrellas». El libro se perdió; solo "
         "se conserva un resumen breve, hecho en el siglo I a. C. o d. C. Abarca 43 de las 48 constelaciones "
         "clásicas, y Libra está entre las cinco que faltan. La primera edición ilustrada la imprimió Erhard Ratdolt "
         "en Venecia en 1482. Los mitos de cada signo están en sus artículos, por ejemplo, sobre [Leo](sign:Leo) o "
         "[Géminis](sign:Gem).",
         "**Un zodiaco recortado con pólvora.** El zodiaco de Dendera es un relieve de piedra del techo de una "
         "capilla de Osiris en el templo de Hathor, en Dendera. Durante la campaña de Napoleón en Egipto, Vivant "
         "Denon lo dibujó. Tras publicarse sus grabados en 1802, estalló una disputa sobre su edad, que iba de "
         "decenas de miles de años a unos pocos cientos: Joseph Fourier lo situaba en el 2500 a. C.; Champollion, en "
         "el siglo IV d. C. En 1821, por encargo del comerciante de antigüedades Sébastien Louis Saulnier, Claude "
         "Lelorrain recortó el relieve del techo con sierras, gatos y pólvora y lo llevó a París. Está en el Louvre "
         "desde 1922. Su fecha moderna, hacia el año 50 a. C., se estableció por las posiciones de los planetas y de "
         "dos eclipses, de los años 51 y 52 a. C. El investigador John H. Rogers lo llamó el único mapa completo que "
         "tenemos de un cielo antiguo. En 2022 el egiptólogo Zahi Hawass inició una petición para devolverlo a "
         "Egipto.",
         "**Castigado por un pronóstico acertado.** Se dice que Abu Ma'shar, cuyo libro «Sobre las grandes "
         "conjunciones» se imprimió en Venecia en 1506, se dedicó a la astrología apenas a los 47 años (en "
         "832/833); antes estudiaba los hadices. Bajo el califa al-Musta'in lo azotaron por una predicción que se "
         "cumplió. «Di en el blanco y fui castigado con severidad», recordaba. Su manual se tradujo al latín por "
         "primera vez en 1133, y a través de las traducciones Abu Ma'shar influyó profundamente en Europa occidental "
         "y en Bizancio.",
         "**Kepler, astrólogo.** De estudiante en Tubinga, Johannes Kepler hacía horóscopos para sus compañeros y se "
         "ganó fama de astrólogo hábil. En Graz publicaba calendarios oficiales con pronósticos, y en Praga, como "
         "matemático imperial, su primera tarea era dar consejos astrológicos al emperador Rodolfo II. Sin embargo, "
         "veía con malos ojos a los astrólogos que intentaban predecir sucesos con precisión. Cuando en 1604 se "
         "encendió una estrella nueva, los astrólogos esperaban grandes acontecimientos porque a finales de 1603 "
         "había empezado un «trígono de fuego». En su libro «Sobre la estrella nueva», Kepler trató esas lecturas "
         "con escepticismo."],
    ]),
    ("a-traves-de-las-epocas", "Cómo se vieron los símbolos a lo largo de las épocas", [
        ["**Babilonia.** El cielo era un mensaje de los dioses al rey; los presagios servían al Estado.",
         "**Grecia y Roma.** Hacia el año 280 a. C., el sacerdote babilonio Beroso se trasladó a la isla de Cos para "
         "enseñar astrología a los griegos. Ptolomeo, que vivió en Alejandría en tiempos romanos, escribió el "
         "Tetrabiblos, el libro que sentó las bases de la tradición astrológica occidental. Se decía que durante mil "
         "años tuvo entre los astrólogos casi la autoridad de una Biblia.",
         "**La Edad Media.** Desde el siglo XII, los libros astrológicos árabes se tradujeron al latín. Platón de "
         "Tívoli tradujo el Tetrabiblos del árabe en España en 1138. La astrología pasó a formar parte de la "
         "medicina cotidiana.",
         "**La Edad Moderna temprana.** A finales del siglo XVII, las nuevas ideas de la astronomía, entre ellas el "
         "heliocentrismo, habían socavado la base teórica de la astrología, y se empezó a considerarla una "
         "pseudociencia.",
         "**El siglo XX.** La astrología volvió a la cultura de masas con las columnas de horóscopos en periódicos y "
         "revistas. Al mismo tiempo apareció la astrología psicológica: el psiquiatra suizo Carl Jung relacionó los "
         "arquetipos, imágenes míticas recurrentes que notaba en los sueños y las pinturas de sus pacientes, con los "
         "dioses de los planetas y los signos. Suya es la frase de que la astrología es «la suma de todo el "
         "conocimiento psicológico de la Antigüedad». En 1936 Dane Rudhyar publicó «La astrología de la "
         "personalidad» y llamó a su enfoque astrología humanista. En 1983 Liz Greene y Howard Sasportas fundaron en "
         "Londres el Centro de Astrología Psicológica.",
         "**La mirada de la ciencia.** La comunidad científica rechaza la astrología. En 1985 la revista Nature "
         "publicó la prueba de doble ciego de Shawn Carlson: 28 astrólogos tenían que emparejar más de 100 cartas "
         "natales con los perfiles psicológicos de las personas, y no acertaron más que el azar."],
    ]),
    ("para-una-persona", "Qué le dan los símbolos a una persona", [
        "Un símbolo comprime una larga historia en un solo signo. Detrás de ♀ están una diosa, el cobre y el viernes; "
        "detrás de ♈ está un círculo que los babilonios dividieron en partes iguales para contar más fácil. Por eso "
        "los glifos se recuerdan y se leen con facilidad: una sola mirada a la rueda de una carta muestra dónde está "
        "cada planeta.",
        "La astrología psicológica lee estos símbolos como arquetipos, imágenes conocidas por los mitos, o como un "
        "lenguaje de las necesidades y los motivos de una persona. Un símbolo no decide nada por nadie: solo ofrece "
        "palabras para pensar en uno mismo. Así propone este sitio leer una carta: como una invitación a reflexionar, "
        "no como un veredicto.",
        "Los mismos glifos aparecen en la rueda de tu carta natal: cada uno muestra dónde estaban un planeta, un punto "
        "o el límite de un signo en el momento de tu nacimiento.",
    ]),
]
