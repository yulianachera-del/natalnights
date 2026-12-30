"""Versión en español de la «Бібліотека» (biblioteca de astrología): seo_library.py la construye bajo /es/biblioteca/
(26.12.2026, етап 2 іспанської версії; рішення користувачки — нейтральна латиноамериканська іспанська, «tú», лапки «…»).

Тексти авторські іспанською за змістом texts_library.py / texts_library_en.py: довідка в третій особі («las personas
con el Sol en Aries…»), пізнавально, коротко, без води; факти міфів і історії — ті самі, що звірені для української й
англійської (нових не додано). Імена таблиць ті самі; дані, які не є текстом (управителі, радості планет, стихії й
хрести знаків), беруться з texts_library. Про людину — без родових прикметників. Користувачка ще не читала.
"""
import texts_library as _UK

FRAGMENT_TABLES = list(_UK.FRAGMENT_TABLES)
FRAGMENT_KEYS = list(_UK.FRAGMENT_KEYS)

# ---------- General ----------
TITLE = "Biblioteca de astrología"
MENU_TITLE = "Biblioteca"
MENU_ALL = "Toda la biblioteca"
H1 = "Biblioteca de astrología"
DESCRIPTION = ("Guía de astrología en lenguaje claro: los signos, las 12 casas, los planetas en signos y casas, los "
               "aspectos y los retrógrados. Breve, interesante y sin relleno.")
LEAD = ("Una guía breve de lo que forma una carta natal: doce signos del zodiaco, doce casas, diez planetas, los "
        "aspectos entre ellos y los planetas retrógrados. De cada uno encontrarás la esencia en pocas palabras, datos "
        "curiosos y cómo se combinan entre sí.")
GROUP_SIGNS = "Signos del zodiaco"
GROUP_PLANETS = "Planetas"
GROUP_HOUSES = "Casas"
GROUP_SIGNS_LEAD = "Doce porciones del cielo de 30°. El signo describe el estilo: cómo se manifiesta todo lo que está en él."
GROUP_PLANETS_LEAD = ("El Sol, la Luna y ocho planetas. El planeta muestra qué está en juego: la mente, los "
                      "sentimientos, la voluntad, el crecimiento.")
GROUP_HOUSES_LEAD = "Doce áreas de la vida. La casa muestra dónde ocurre todo: en el dinero, el trabajo, las relaciones."
NAV_BACK = "Biblioteca"
PREV = "Anterior"
NEXT = "Siguiente"

SLUG = "es/biblioteca"
ANCHOR_SIGNS, ANCHOR_PLANETS, ANCHOR_HOUSES = "signos", "planetas", "casas"
SIGN_SLUG, PLANET_SLUG, HOUSE_DIR = "signos", "planetas", "casas"
# Títulos de página y descripciones para buscadores
SIGN_TITLE = "{name}, signo del zodiaco: rasgos, mitos y planetas"
SIGN_H1 = "{name}, signo del zodiaco"
SIGN_DESC = "{name} ({dates}): {keywords}. El signo en breve, mitos, constelación, planetas y casas en {name}."
PLANET_TITLE = "{name} en astrología: significado en los signos y las casas"
PLANET_H1 = "{name} en astrología"
PLANET_DESC = "{name} en la carta natal: {influence}. Cómo actúa en cada signo y cada casa."
HOUSE_TITLE = "La casa {nth} en astrología: {nick}"
HOUSE_H1 = "La {name}: {nick}"
HOUSE_DESC = "La {name} de la carta natal: {spheres}. Cómo funciona la casa en cada signo del zodiaco."
HOUSE_FOOT = "Casas"
GROUP_ALL = "Toda la biblioteca"

# Etiquetas en las páginas
SIGN_FACTS = "El signo de un vistazo"
DATES = "Sol en el signo"
DATES_NOTE = "aproximado: el límite exacto se mueve un poco de un año a otro"
DATES_LINK = "calculadora exacta"
DATES_CALC = "es/calculadora-signo-zodiacal"
ELEMENT = "Elemento"
CROSS = "Modalidad"
RULER = "Regente"
RULER_TRAD = "regente tradicional: {planet}"
RULER_TRAD_SHORT = "tradicional:"
OPPOSITE = "Signo opuesto"
ESSENCE = "Palabras clave"
MYTH_TITLE = "Mitos e historia"
PLANETS_IN_SIGN = "Planetas {loc}"
HOUSES_IN_SIGN = "Casas {loc}"
PLANET_ABOUT = "Qué representa"
PLANET_INFLUENCE = "Qué rige"
PLANET_RULES = "Rige"
PLANET_DIGNITY = "Dónde es más fuerte y dónde más débil"
PLANET_FACTS = "Bueno saber"
PLANET_SIGNS = "{planet} en los signos del zodiaco"
PLANET_HOUSES = "{planet} en las casas"
HOUSE_SPHERES = "Áreas de la vida"
HOUSE_TYPE = "Tipo de casa"
HOUSE_NATURAL = "Signo y regente naturales"
HOUSE_SIGNS = "La {house} en los signos del zodiaco"
POSITION = "Posición"
STRONG = "Fortalezas"
WEAK = "Debilidades"
TRADITIONALLY = "tradicional"
# Años de los planetas lentos en los signos (los años los calcula seo_library.slow_spans)
YEARS = "Años"
YEARS_NOW = "ahora, de {a} a {b}"
YEARS_NEXT = "la próxima vez: {a}–{b}"
YEARS_LAST = "la última vez: {a}–{b}"
YEARS_NOTE = ("Los años salen de tablas astronómicas: para cada signo, la estancia del planeta que está más cerca de "
              "hoy. El periodo va desde la primera entrada hasta la salida definitiva; al principio y al final, el "
              "movimiento retrógrado puede llevar al planeta por un tiempo de vuelta al signo vecino.")
FEATURE = "En particular"
HOUSE_RULER_LINE = "El regente de la casa es {planet}."
HOUSE_RULER_NOTE = ("El signo en la cúspide describe el estilo de una casa, y el planeta que rige ese signo se "
                    "convierte en regente de la casa. La casa donde está el regente muestra hacia dónde fluye la "
                    "energía de esta casa.")
SOON = "Los textos sobre {what} están en camino."
SOON_PLANETS = "los demás planetas"
SOON_HOUSES = "las demás casas"
SOON_IN_SIGNS = "{name} en los signos"
SOON_IN_HOUSES = "{name} en las casas"
IN_HOUSE_LINE = "en la casa {nth}"
HOUSE_LOC_LINK = "casa {nth}"
CHART_NOTE = ("En una carta real todo esto funciona junto: el signo, la casa y los vínculos con otros planetas. "
              "Construye tu propia carta para leer sobre tu posición, y no solo una descripción general.")

DIGNITY_NAME = {
    "обитель": "domicilio: su propio signo, donde el planeta actúa con libertad y naturalidad",
    "екзальтація": "exaltación: aquí el planeta es honrado y sus mejores cualidades se amplifican",
    "вигнання": "exilio: el signo opuesto al suyo, donde el planeta no está a gusto y tiene que esforzarse",
    "падіння": "caída: el signo opuesto a su exaltación, donde las fortalezas del planeta salen con más dificultad",
}
DIGNITY_LABEL = {"обитель": "Domicilio", "екзальтація": "Exaltación", "вигнання": "Exilio", "падіння": "Caída"}
HOUSE_KIND = {
    "angular": "angular: aquí los planetas son más fuertes y más visibles",
    "succedent": "sucedente: consolida y desarrolla lo que empezó la casa angular",
    "cadent": "cadente: prepara el cambio y trabaja a través del aprendizaje, el intercambio y la reflexión",
}
JOY_LINE = "el gozo del planeta: según la tradición, aquí se siente más a gusto"
NATURAL_LINE = "la casa natural del planeta: en el zodiaco corresponde a su signo, {sign}"

ELEMENTS = {"fire": "fuego", "earth": "tierra", "air": "aire", "water": "agua"}
CROSSES = {"cardinal": "cardinal: empezar", "fixed": "fija: sostener", "mutable": "mutable: adaptarse"}


def _sign(key, slug, dates, keywords, essence, myth):
    uk = _UK.SIGNS[key]
    return {"slug": slug, "dates": dates, "element": uk["element"], "cross": uk["cross"], "keywords": keywords,
            "essence": essence, "myth": myth}


# ---------- Signos ----------
SIGNS = {
    "Ari": _sign("Ari", "aries", "21 de marzo – 20 de abril", "comienzos, valentía, acción, «yo primero»",
                 "El primer signo del zodiaco, la chispa que lo pone todo en marcha. Aries actúa de forma directa y "
                 "rápida, disfruta de los retos y no teme ir por delante. Su punto débil es la impaciencia: empezar "
                 "le resulta fácil; terminar, no tanto.",
                 ["Aries es el carnero del vellocino de oro que llevó a Frixo y Hele, hijos del rey beocio Atamante, "
                  "lejos de su cruel madrastra. Hele cayó de su lomo al mar, y el estrecho recibió el nombre de "
                  "Helesponto: los actuales Dardanelos.",
                  "El vellocino de oro del carnero se colgó en la Cólquide, y fue ese vellocino el que salieron a "
                  "buscar Jasón y los argonautas.",
                  "Cuando los antiguos griegos trazaron el zodiaco, el punto del equinoccio de primavera estaba en la "
                  "constelación de Aries. Por eso el zodiaco sigue empezando por Aries, aunque la precesión ya movió "
                  "ese punto a Piscis."]),
    "Tau": _sign("Tau", "tauro", "21 de abril – 20 de mayo", "estabilidad, el cuerpo, el gusto, la confianza",
                 "La tierra en su forma más generosa: Tauro valora lo que se puede sentir, como la comida, el tacto, "
                 "la belleza y la abundancia. Es lento, pero resistente y leal. Su punto débil es la terquedad y el "
                 "miedo al cambio.",
                 ["Zeus se transformó en un toro blanco para llevarse a Creta a la princesa fenicia Europa. El "
                  "continente lleva su nombre.",
                  "La constelación de Tauro contiene dos cúmulos de estrellas, las Pléyades y las Híades, y la "
                  "estrella roja Aldebarán es conocida como «el ojo del toro».",
                  "También está allí la nebulosa del Cangrejo, los restos de una supernova que astrónomos chinos "
                  "registraron en 1054."]),
    "Gem": _sign("Gem", "geminis", "21 de mayo – 21 de junio", "curiosidad, palabras, flexibilidad, conexiones",
                 "La mente en movimiento: Géminis reúne noticias, ideas y conocidos y pasa con facilidad de uno a "
                 "otro. Ingenioso, rápido y joven de espíritu. Su punto débil es la atención dispersa.",
                 ["Los Gemelos son Cástor y Pólux, hijos de Leda. Pólux era el hijo inmortal de Zeus, y cuando Cástor "
                  "murió, compartió con su hermano la inmortalidad: desde entonces viven por turnos en el Olimpo y en "
                  "el inframundo.",
                  "Los Dioscuros eran vistos como protectores de los marineros; el fuego de San Telmo en el mástil de "
                  "un barco se tomaba como su señal.",
                  "Las dos estrellas más brillantes de la constelación todavía se llaman Cástor y Pólux. En 1930 se "
                  "descubrió Plutón en Géminis."]),
    "Can": _sign("Can", "cancer", "22 de junio – 22 de julio", "hogar, cuidado, memoria, protección",
                 "El signo del hogar y las raíces: Cáncer esconde un alma sensible bajo su caparazón y cuida de "
                 "quienes considera suyos. Recuerda bien y siente con hondura. Su punto débil es la susceptibilidad y "
                 "el encierro en sí mismo.",
                 ["Cuando Heracles luchaba contra la Hidra de Lerna, Hera envió un cangrejo gigante para que le "
                  "mordiera el pie. Heracles lo aplastó, y Hera, en agradecimiento, colocó al cangrejo en el cielo.",
                  "Cáncer es la constelación más tenue del zodiaco, pero guarda un hermoso cúmulo abierto: el Pesebre "
                  "(Praesepe).",
                  "El trópico de Cáncer recibió su nombre porque en tiempos de la antigua Grecia el Sol estaba en "
                  "Cáncer el día del solsticio de verano."]),
    "Leo": _sign("Leo", "leo", "23 de julio – 22 de agosto", "corazón, creatividad, generosidad, dignidad",
                 "El signo del Sol: Leo brilla, da calor y quiere que esa luz se note. Generoso, creativo y leal a "
                 "los suyos. Su punto débil es el orgullo y una reacción dolorosa ante la crítica.",
                 ["Ningún arma podía atravesar la piel del león de Nemea, así que Heracles lo estranguló con sus "
                  "propias manos: el primero de sus doce trabajos. Desde entonces usó su piel como armadura.",
                  "La estrella más brillante de la constelación es Régulo, «pequeño rey» en latín. Está casi sobre la "
                  "eclíptica, por eso la Luna pasa a menudo por delante de ella.",
                  "Cada noviembre, la lluvia de meteoros Leónidas parece salir de la constelación de Leo."]),
    "Vir": _sign("Vir", "virgo", "23 de agosto – 22 de septiembre", "orden, utilidad, precisión, cuidado",
                 "El signo del oficio: Virgo nota los detalles, mejora las cosas y ayuda de forma práctica. Atento, "
                 "modesto y trabajador. Su punto débil es la crítica excesiva, sobre todo hacia sí mismo.",
                 ["Virgo se relaciona con Astrea, diosa de la justicia y la última divinidad en abandonar la tierra "
                  "cuando la gente se volvió malvada, o con Deméter y Perséfone, diosas de la cosecha.",
                  "Su estrella más brillante es Espiga (Spica), «espiga de trigo» en latín. Comparando su posición con "
                  "registros más antiguos, Hiparco descubrió la precesión hacia el año 130 a. C.",
                  "Virgo es la constelación más grande del zodiaco y la segunda más grande de todo el cielo."]),
    "Lib": _sign("Lib", "libra", "23 de septiembre – 22 de octubre", "equilibrio, pareja, belleza, justicia",
                 "El signo de la pareja y la armonía: Libra busca equilibrio, belleza y justicia en las relaciones. "
                 "Diplomático, amable y con buen gusto. Su punto débil es la indecisión y el deseo de agradar a todo "
                 "el mundo.",
                 ["Libra es el único signo del zodiaco que representa un objeto y no un ser vivo.",
                  "Los griegos veían aquí las pinzas del Escorpión; los romanos recuperaron la imagen de la balanza, "
                  "que ya conocían los babilonios. Los nombres de las estrellas todavía «recuerdan» las pinzas: "
                  "Zubenelgenubi significa «la pinza del sur».",
                  "En tiempos de la antigua Grecia el Sol estaba aquí en el equinoccio de otoño, cuando el día y la "
                  "noche duran lo mismo: de ahí la imagen de una balanza en equilibrio."]),
    "Sco": _sign("Sco", "escorpio", "23 de octubre – 21 de noviembre", "profundidad, pasión, poder, renacimiento",
                 "El más profundo de los signos de agua: Escorpio busca el fondo de las cosas, la intimidad verdadera "
                 "y esa fuerza que ha pasado por una crisis. Atento y entregado. Su punto débil son los celos, la "
                 "desconfianza y los extremos.",
                 ["El cazador Orión presumía de que mataría a todos los animales de la tierra, así que Gea, diosa de "
                  "la tierra, envió un escorpión que lo picó. Ambos fueron colocados en lados opuestos del cielo: "
                  "cuando sale Escorpio, Orión se pone.",
                  "La estrella roja Antares debe su nombre, «rival de Ares», es decir, de Marte, a su color. Es una "
                  "supergigante cientos de veces más grande que el Sol.",
                  "En la tradición medieval, el símbolo superior de Escorpio es el águila. Pertenece a los cuatro "
                  "signos fijos junto con el león, el toro y el hombre (Acuario)."]),
    "Sag": _sign("Sag", "sagitario", "22 de noviembre – 21 de diciembre", "libertad, sentido, viajes, fe",
                 "El signo del viajero y del filósofo: Sagitario apunta más allá del horizonte, hacia países nuevos, "
                 "el conocimiento y el sentido. Optimista, franco y generoso. Su punto débil es el exceso de confianza "
                 "y la impaciencia ante los límites.",
                 ["Sagitario es un centauro con un arco. Suele relacionarse con el sabio Quirón, maestro de Aquiles y "
                  "de Asclepio, y en otra versión con Croto, hijo de Pan, a quien se atribuye la invención del tiro "
                  "con arco.",
                  "El centro de nuestra galaxia, con su agujero negro supermasivo, está en dirección a Sagitario.",
                  "Las estrellas más brillantes de Sagitario forman una figura conocida en inglés como «la Tetera»."]),
    "Cap": _sign("Cap", "capricornio", "22 de diciembre – 19 de enero", "metas, responsabilidad, resistencia, experiencia",
                 "El signo de la cima: Capricornio construye a largo plazo, paso a paso, y valora los resultados que "
                 "resisten la prueba del tiempo. Serio, disciplinado y confiable. Su punto débil es la frialdad y la "
                 "exigencia excesiva consigo mismo.",
                 ["Capricornio es la cabra marina: cabeza y patas delanteras de cabra con cola de pez. En el mito "
                  "griego, el dios Pan saltó al Nilo para huir del monstruo Tifón y se transformó a medias en pez.",
                  "Otra versión lo relaciona con la cabra Amaltea, que amamantó a Zeus cuando era niño; su cuerno se "
                  "convirtió en el cuerno de la abundancia.",
                  "El trópico de Capricornio recibió su nombre porque en tiempos de la antigua Grecia el Sol estaba "
                  "en esta constelación en el solsticio de invierno. La cabra-pez es aún más antigua: ya se conocía "
                  "en Babilonia."]),
    "Aqu": _sign("Aqu", "acuario", "20 de enero – 18 de febrero", "libertad, ideas, amistad, futuro",
                 "El signo del reformador: Acuario piensa más allá de las reglas y se preocupa por la causa común. "
                 "Independiente, amistoso y original. Su punto débil es la distancia emocional y la terquedad en sus "
                 "convicciones.",
                 ["Acuario es Ganimedes, el joven más hermoso de Troya. El águila de Zeus se lo llevó al Olimpo, "
                  "donde se convirtió en el copero de los dioses.",
                  "La constelación está en la parte «acuática» del cielo, junto a Piscis, la Ballena (Cetus) y el Pez "
                  "Austral; en Babilonia esta región se relacionaba con las lluvias y las inundaciones.",
                  "La «era de Acuario» es el momento en que la precesión llevará el punto del equinoccio de primavera "
                  "de Piscis a Acuario. Astrónomos y astrólogos no se ponen de acuerdo sobre cuándo exactamente."]),
    "Pis": _sign("Pis", "piscis", "19 de febrero – 20 de marzo", "compasión, imaginación, intuición, unidad",
                 "El último signo del círculo: Piscis lo siente todo y a todos, y vive a través de la imaginación y "
                 "los sueños. Sensible, creativo y de gran corazón. Su punto débil son los límites difusos y la huida "
                 "de la realidad.",
                 ["Huyendo de Tifón, Afrodita y su hijo Eros se transformaron en peces y se ataron con un cordón para "
                  "no perderse. La estrella en el nudo de ese cordón se llama Alrescha, «el cordón».",
                  "El punto del equinoccio de primavera, inicio del zodiaco tropical (0° de Aries), está hoy en la "
                  "constelación de Piscis.",
                  "El pez fue uno de los primeros símbolos cristianos, y los últimos dos mil años suelen llamarse la "
                  "«era de Piscis»."]),
}

# ---------- Planetas ----------
PLANETS = {
    "Sun": {
        "slug": "sol",
        "about": ("El centro de la carta: la vitalidad, la voluntad y el yo consciente; quién quiere llegar a ser una "
                  "persona y cómo brilla para los demás."),
        "influence": "autoestima, creatividad, liderazgo, el padre y las figuras de autoridad, vitalidad",
        "facts": [
            "En un año el Sol recorre todo el zodiaco y pasa alrededor de un mes en cada signo. Por eso al signo "
            "solar se le llama simplemente «tu signo zodiacal».",
            "En el mito es Helios, que cada día conduce su carro de fuego por el cielo, y Apolo, dios de la luz y "
            "de las artes.",
            "En astrología, al Sol y a la Luna se les llama luminarias y no planetas, pero en la carta funcionan "
            "junto con todos los demás.",
        ],
    },
    "Moon": {
        "slug": "luna",
        "about": ("Los sentimientos, las necesidades y los hábitos: las reacciones instintivas y todo lo que hace que "
                  "una persona se sienta a salvo y en casa."),
        "influence": "emociones y estado de ánimo, hogar y cuidado, la madre, bienestar, memoria y hábitos",
        "facts": [
            "El cuerpo más rápido de la carta: la Luna da la vuelta al zodiaco en 27,3 días, unos dos días y medio "
            "en cada signo. Por eso la hora de nacimiento importa para el signo lunar.",
            "De una luna nueva a la siguiente pasan en promedio 29,5 días: desde la Antigüedad se han construido "
            "calendarios sobre este ritmo.",
            "En el mito es Selene y Artemisa. En muchas culturas la Luna se relaciona con la maternidad y con el "
            "paso del tiempo.",
        ],
    },
    "Mercury": {
        "slug": "mercurio",
        "about": ("La mente y el lenguaje: cómo una persona piensa, habla, aprende, negocia e intercambia "
                  "información."),
        "influence": "pensamiento, habla y escritura, aprendizaje, comercio, viajes cortos, hermanos y hermanas",
        "facts": [
            "En el cielo Mercurio nunca se aleja más de 28° del Sol, así que siempre está en el mismo signo que el "
            "Sol o en uno vecino.",
            "Unas tres veces al año Mercurio se vuelve retrógrado: visto desde la Tierra, parece moverse hacia "
            "atrás.",
            "Lleva el nombre de Mercurio, el Hermes griego: mensajero de los dioses y protector del comercio, de "
            "los viajeros y de la palabra.",
        ],
    },
    "Venus": {
        "slug": "venus",
        "about": ("El amor, la belleza y los valores: qué disfruta una persona, a quién y qué elige, y cómo vive el "
                  "placer."),
        "influence": "amor y atracción, gusto y arte, dinero y comodidad, amistad, armonía en las relaciones",
        "facts": [
            "El planeta más brillante del cielo, el «lucero del alba» o «lucero de la tarde». Nunca se aleja más de "
            "47° del Sol.",
            "En ocho años, los puntos donde Venus alcanza al Sol dibujan en el cielo una estrella de cinco puntas "
            "casi perfecta.",
            "Lleva el nombre de la diosa romana del amor, la Afrodita griega.",
        ],
    },
    "Mars": {
        "slug": "marte",
        "about": ("La energía de la acción: cómo una persona desea, lucha, se defiende y consigue lo que busca."),
        "influence": "voluntad e impulso, pasión, deporte y fuerza física, conflicto, valentía, enojo",
        "facts": [
            "Marte debe su color rojo al óxido de hierro de su superficie. Da la vuelta al zodiaco en unos dos años.",
            "Sus lunas son Fobos y Deimos, «Miedo» y «Terror», como los hijos del dios de la guerra.",
            "Lleva el nombre del dios romano de la guerra, el Ares griego.",
        ],
    },
    "Jupiter": {
        "slug": "jupiter",
        "about": "El crecimiento y el sentido: dónde una persona se expande, cree, aprende y tiene suerte.",
        "influence": "oportunidades y suerte, educación, viajes, visión del mundo y fe, generosidad, la ley",
        "facts": [
            "El planeta más grande del sistema solar. Da la vuelta al zodiaco en unos 12 años: un signo por año.",
            "Los antiguos astrónomos chinos llamaban a Júpiter la «Estrella del Año» y contaban los años con él.",
            "Lleva el nombre de Júpiter, el Zeus griego, rey de los dioses.",
        ],
    },
    "Saturn": {
        "slug": "saturno",
        "about": ("La estructura y el tiempo: los límites, los deberes, la disciplina y lo que una persona construye "
                  "para que dure."),
        "influence": "responsabilidad, miedos y límites, una carrera larga, autoridad, madurez",
        "facts": [
            "El planeta más lejano visible a simple vista; hasta 1781 se pensaba que marcaba el límite del sistema "
            "solar.",
            "Saturno tarda unos 29,5 años en dar la vuelta al zodiaco. Los astrólogos ven su regreso a la posición "
            "de nacimiento, hacia los 29 y los 58 años, como etapas de maduración.",
            "Lleva el nombre del Saturno romano, el Crono griego; los romanos celebraban en su honor las "
            "Saturnales.",
        ],
    },
    "Uranus": {
        "slug": "urano",
        "about": ("La libertad y las sorpresas: dónde una persona quiere ser diferente, rompe lo conocido e inventa "
                  "lo nuevo."),
        "influence": "independencia, cambios repentinos, tecnología, ideas nuevas, rebeldía, comunidades",
        "facts": [
            "El primer planeta descubierto con telescopio: William Herschel lo vio en 1781.",
            "Da la vuelta al zodiaco en 84 años, unos siete años en cada signo, así que su signo describe más a una "
            "generación que a una persona.",
            "Gira como si estuviera acostado: su eje está inclinado casi 98°.",
        ],
    },
    "Neptune": {
        "slug": "neptuno",
        "about": ("Los sueños y la disolución: la imaginación, la compasión, la fe, y también la niebla en la que es "
                  "fácil perderse."),
        "influence": "intuición, arte y música, espiritualidad, ideales, ilusiones y adicciones",
        "facts": [
            "Descubierto «con la punta de la pluma»: en 1846 Urbain Le Verrier calculó dónde tenía que estar el "
            "planeta, y Johann Galle lo encontró casi exactamente allí.",
            "Neptuno pasa unos 14 años en un signo y tarda 165 años en recorrer todo el zodiaco.",
            "Lleva el nombre del dios romano del mar, el Poseidón griego.",
        ],
    },
    "Pluto": {
        "slug": "pluton",
        "about": ("El poder y el cambio profundo: qué muere y renace en una persona, y dónde se enfrenta con el "
                  "poder."),
        "influence": "crisis y renacimiento, poder y control, lo oculto, la psicología, los recursos compartidos",
        "facts": [
            "Lo descubrió Clyde Tombaugh en 1930. En 2006 los astrónomos lo reclasificaron como planeta enano, pero "
            "en astrología sigue siendo un punto completo de la carta.",
            "Su órbita es alargada, así que Plutón pasa en un signo entre 11 y más de 30 años; el círculo completo "
            "le lleva unos 248 años.",
            "El nombre lo propuso Venetia Burney, una niña de once años de Oxford, por el dios del inframundo.",
        ],
    },
}
PLANET_ORDER = list(PLANETS)
RULERS = _UK.RULERS
RULERS_TRAD = _UK.RULERS_TRAD
JOY = _UK.JOY

# ---------- Casas ----------
HOUSES = {
    1: {"nick": "el yo y los comienzos",
        "spheres": "personalidad, cuerpo y apariencia, temperamento, primera impresión, proyectos nuevos",
        "text": ("La casa que empieza en el ascendente. Muestra cómo una persona entra en el mundo: su manera de ser, "
                 "su energía física y lo que los demás notan primero.")},
    2: {"nick": "el tesoro",
        "spheres": "dinero e ingresos, posesiones, talentos, valor propio",
        "text": ("La casa de los recursos personales: lo que una persona tiene, sabe hacer y valora. Describe su "
                 "relación con el dinero y la sensación de su propio valor.")},
    3: {"nick": "el mensajero",
        "spheres": "comunicación, aprendizaje, hermanos y hermanas, vecinos, viajes cortos",
        "text": ("La casa del mundo cercano: conversaciones, mensajes, la escuela y los trayectos de todos los días. "
                 "Muestra cómo una persona piensa en voz alta e intercambia información.")},
    4: {"nick": "las raíces",
        "spheres": "hogar y familia, padres, origen, bienes inmuebles, base interior",
        "text": ("El punto más bajo de la carta, que empieza en el IC. Es la historia familiar, la casa donde creció "
                 "una persona y el lugar donde se siente a salvo.")},
    5: {"nick": "el escenario",
        "spheres": "creatividad, romance, hijos, aficiones, juego y riesgo",
        "text": ("La casa de la alegría y la expresión personal: todo lo que se hace por placer, desde el romance "
                 "hasta los proyectos creativos.")},
    6: {"nick": "el taller",
        "spheres": "trabajo diario, obligaciones, rutina, salud, mascotas",
        "text": ("La casa de la vida cotidiana: cómo se organiza un día común, cómo trabaja una persona, cómo cuida "
                 "su cuerpo y mantiene el orden.")},
    7: {"nick": "el espejo",
        "spheres": "matrimonio y pareja, alianzas de negocios, contratos, rivales declarados",
        "text": ("La casa que empieza en el descendente: la casa del «tú». Muestra a quién elige una persona para "
                 "tener a su lado y qué aprende en las relaciones de a dos.")},
    8: {"nick": "las profundidades",
        "spheres": "dinero compartido, préstamos y herencias, intimidad, crisis, cambio profundo",
        "text": ("La casa de lo que una persona comparte con otros y de lo que la transforma por dentro: la "
                 "confianza, el riesgo, la pérdida y la renovación.")},
    9: {"nick": "el horizonte",
        "spheres": "viajes, estudios superiores, visión del mundo, fe, países extranjeros, libros y maestros",
        "text": ("La casa de la expansión: todo lo que lleva a una persona más allá de lo conocido, como los viajes "
                 "largos, las grandes ideas y la búsqueda de sentido.")},
    10: {"nick": "la cima",
         "spheres": "carrera, vocación, estatus, reputación, jefes",
         "text": ("La casa que empieza en el MC, el punto más alto de la carta. Muestra las metas de una persona, su "
                  "papel público y cómo la ve el mundo.")},
    11: {"nick": "el círculo",
         "spheres": "amistades, personas afines, comunidades, esperanzas y planes para el futuro",
         "text": "La casa del «nosotros»: las amistades, los equipos y las metas que van más allá de la propia vida."},
    12: {"nick": "tras bambalinas",
         "spheres": "el inconsciente, la soledad, lo oculto, el servicio, el retiro del mundo",
         "text": ("La última casa del círculo: los finales y el silencio. Guarda lo que actúa sin verse: miedos, "
                  "sueños, intuición y la necesidad de estar a solas.")},
}
ORDINAL = {n: str(n) for n in range(1, 13)}
HOUSE_NAME = "casa {nth}"
HOUSE_SLUG = "casa-{n}"

# ---------- Nombres (los ucranianos vienen de natal_core, glyphs e interpret) ----------
PLANET_NAME = {"Sun": "Sol", "Moon": "Luna", "Mercury": "Mercurio", "Venus": "Venus", "Mars": "Marte",
               "Jupiter": "Júpiter", "Saturn": "Saturno", "Uranus": "Urano", "Neptune": "Neptuno", "Pluto": "Plutón"}
# «El Sol», «La Luna» en títulos de página de los planetas (seo_library: PLANET_TITLE_NAME)
PLANET_TITLE_NAME = {"Sun": "El Sol", "Moon": "La Luna"}
# «el Sol», «la Luna» dentro de una oración; los demás planetas van sin artículo
PLANET_THE = {"Sun": "el Sol", "Moon": "la Luna"}
SIGN_NAME = {"Ari": "Aries", "Tau": "Tauro", "Gem": "Géminis", "Can": "Cáncer", "Leo": "Leo", "Vir": "Virgo",
             "Lib": "Libra", "Sco": "Escorpio", "Sag": "Sagitario", "Cap": "Capricornio", "Aqu": "Acuario",
             "Pis": "Piscis"}
SIGN_LOC = {k: "en " + v for k, v in SIGN_NAME.items()}
ASPECT_NAME = {"conjunction": "conjunción", "sextile": "sextil", "square": "cuadratura", "trine": "trígono",
               "opposition": "oposición", "semi-sextile": "semisextil", "quintile": "quintil",
               "quincunx": "quincuncio"}
DECIMAL = ","

# ---------- Planetas en signos, planetas en casas, casas en signos ----------
# Se escriben en texts_library_es_combos.py (la misma forma que en texts_library); lo que aún no existe no se muestra.
try:
    from texts_library_es_combos import PLANET_IN_SIGN, PLANET_IN_HOUSE, HOUSE_IN_SIGN  # noqa: E402
except ModuleNotFoundError as _e:          # частина 2 етапу 2 — ще не написано
    if _e.name != "texts_library_es_combos":
        raise
    PLANET_IN_SIGN, PLANET_IN_HOUSE, HOUSE_IN_SIGN = {}, {}, {}

# ---------- Aspectos ----------
GROUP_ASPECTS = "Aspectos"
GROUP_ASPECTS_LEAD = ("Ángulos entre planetas. El aspecto muestra cómo trabajan juntos dos planetas: si se refuerzan, "
                      "se apoyan o discuten entre sí.")
ANCHOR_ASPECTS = "aspectos"
ASPECT_DIR = "aspectos"
ASPECT_TITLE = "{name} en astrología: aspecto de {angle}, significado y orbe"
ASPECT_H1 = "{name} en astrología"
ASPECT_DESC = ("{name} ({angle}) en la carta natal: {nick}. Qué significa el aspecto, qué signos une, orbe y datos "
               "curiosos.")
ASPECT_FACTS = "El aspecto de un vistazo"
ASPECT_ANGLE = "Ángulo"
ASPECT_CIRCLE = "Parte del círculo"
ASPECT_SIGNS = "Signos"
ASPECT_EXAMPLE = "Ejemplo"
ASPECT_ORB = "Orbe en este sitio"
ASPECT_KIND = "Tipo"
ASPECT_HOW = "Cómo se manifiesta"
ASPECT_SIGNS_NOTE = ("Los aspectos se miden en grados, no por signos. Por eso, cerca del borde de un signo, un aspecto "
                     "a veces une elementos distintos de los habituales.")
ASPECT_ORB_NOTE = ("El orbe es cuánto puede alejarse un aspecto del ángulo exacto. Cada astrólogo usa orbes "
                   "distintos; este es el que usa este sitio.")
CIRCLE_ZERO = "los planetas están uno junto al otro, el ángulo es casi cero"
CIRCLE_PART = "{part} del círculo"
ASPECT_REL = {
    "same": "el mismo signo: el mismo elemento y la misma modalidad",
    "next": "signos vecinos: elementos distintos y modalidades distintas",
    "friendly": "signos a dos de distancia: elementos que se llevan bien, {pairs}",
    "cross": "signos de la misma modalidad, pero de elementos distintos",
    "element": "signos del mismo elemento",
    "opposite": "signos opuestos: la misma modalidad y elementos que se complementan, {pairs}",
    "far": "signos sin elemento ni modalidad en común",
    "none": "el ángulo no coincide con los límites de los signos: son {signs} más {deg}°, así que pueden encontrarse "
            "cualesquiera elementos",
}
ASPECT_PAIRS = "{a} y {b}"
SIGNS_COUNT = {1: "un signo", 2: "dos signos", 3: "tres signos", 4: "cuatro signos", 5: "cinco signos"}
ASPECT_EXAMPLE_TEXT = "{deg_a}° de {sign_a} — {deg_b}° de {sign_b}"
ORB_MAJOR = "hasta {natal}° en la carta natal, hasta {transit}° en los tránsitos"
ORB_MINOR = "hasta {orb}° en la carta natal, en una lista aparte de aspectos menores"
ORB_YOD = "hasta {orb}°, solo dentro de un yod"
ASPECT_KINDS = {"major": "aspecto mayor (clásico)", "minor": "aspecto menor"}

ASPECTS = {
    "conjunction": {
        "slug": "conjuncion", "kind": "major", "nick": "dos planetas uno junto al otro",
        "keywords": "fusión, refuerzo, enfoque, una cualidad nueva",
        "essence": ("Dos planetas están uno junto al otro y actúan como uno solo. Sus temas se funden y se refuerzan, "
                    "por eso una conjunción destaca en la carta enseguida."),
        "how": ("Cómo se vive una conjunción depende de los planetas. Venus con Júpiter suma calidez y soltura, "
                "mientras que Marte con Saturno suma tensión entre el impulso y el freno. Rara vez una persona siente "
                "estos planetas por separado: para ella es un solo rasgo."),
        "plus": "un enfoque fuerte, integridad, la energía de dos planetas en la misma dirección",
        "minus": "cuesta distinguir un planeta del otro; extremos cuando se juntan fuerzas en conflicto",
        "facts": [
            "Uno de los cinco aspectos que ya usaba el astrónomo alejandrino Claudio Ptolomeo.",
            "Casi todos los astrólogos dan a la conjunción el orbe más amplio: dos planetas juntos se notan incluso a "
            "varios grados de distancia.",
            "Los encuentros de Júpiter y Saturno se llaman desde hace mucho «grandes conjunciones». En su libro "
            "«Sobre la estrella nueva» (1606), Kepler mostró cómo estos encuentros pasan de un elemento al siguiente.",
        ],
    },
    "sextile": {
        "slug": "sextil", "kind": "major", "nick": "una oportunidad que espera un paso",
        "keywords": "oportunidad, intercambio, cooperación, habilidad",
        "essence": ("El sextil une planetas a los que les resulta fácil ponerse de acuerdo. Sin embargo, por sí solo "
                    "no hace nada: el beneficio aparece cuando la persona actúa."),
        "how": ("El sextil da a dos planetas un idioma común: uno propone, el otro lo toma. Se nota sobre todo en la "
                "conversación, el aprendizaje y el trabajo en equipo. Es más concreto que el trígono y está más "
                "orientado a la gente de alrededor."),
        "plus": "soltura al comunicarse, facilidad para combinar habilidades distintas, disposición a aprovechar una ocasión",
        "minus": "una oportunidad puede pasar sin que nadie la note si nadie responde a ella",
        "facts": [
            "Uno de los cinco aspectos clásicos de Ptolomeo. Junto con el trígono, se considera un aspecto «fácil».",
            "Al sextil se le suele llamar el aspecto de la comunicación: trata de intercambiar ideas, conocer gente "
            "y llegar a acuerdos.",
            "Su orbe suele ser un poco más estrecho que el de la conjunción, la cuadratura, el trígono y la oposición.",
        ],
    },
    "square": {
        "slug": "cuadratura", "kind": "major", "nick": "una tensión que empuja a actuar",
        "keywords": "fricción, desafío, acción, crecimiento",
        "essence": ("Los planetas en cuadratura tiran en direcciones distintas. La fricción no deja que la persona se "
                    "quede quieta y la obliga a buscar una salida."),
        "how": ("La cuadratura se siente como dos necesidades que discuten: quieres las dos a la vez. Una persona "
                "puede oscilar entre ellas mucho tiempo. Aun así, es la cuadratura la que da fuerza y constancia "
                "cuando se aprende a actuar en lugar de esquivar la tensión."),
        "plus": "energía, valentía, capacidad de superar obstáculos, experiencia ganada con el propio esfuerzo",
        "minus": "tensión interna, decisiones apresuradas, conflictos que vuelven una y otra vez",
        "facts": [
            "Uno de los cinco aspectos de Ptolomeo. Junto con la oposición, se considera un aspecto «difícil».",
            "Algunos astrólogos llaman a la cuadratura el aspecto más interesante: da fuerza a quien tiene "
            "suficiente valor y aguante.",
            "Aquí «cuadratura» no es una figura, sino un ángulo recto entre dos planetas en la rueda de la carta.",
        ],
    },
    "trine": {
        "slug": "trigono", "kind": "major", "nick": "soltura natural y un don",
        "keywords": "armonía, don, facilidad, buena suerte",
        "essence": ("El trígono suele unir signos del mismo elemento, así que los planetas se entienden sin esfuerzo. "
                    "Es el más armonioso de los aspectos mayores."),
        "how": ("El trígono es lo que sale de forma natural: un talento, un apoyo, una coincidencia afortunada. Muchas "
                "veces no se nota, porque a la persona le parece normal. Su riesgo es la pasividad: un don que no se "
                "desarrolla se queda sin usar."),
        "plus": "talento natural, calma interior, capacidad de recibir apoyo",
        "minus": "pereza, acostumbrarse a la comodidad, subestimar el propio don",
        "facts": [
            "Uno de los cinco aspectos de Ptolomeo. Junto con el sextil, se considera un aspecto «fácil».",
            "El nombre viene del griego y significa «triángulo». Los tres signos de un elemento forman en el círculo "
            "un triángulo equilátero; por eso a los elementos también se les llama triplicidades o trígonos.",
        ],
    },
    "opposition": {
        "slug": "oposicion", "kind": "major", "nick": "dos polos que buscan equilibrio",
        "keywords": "polaridad, equilibrio, los demás, conciencia",
        "essence": ("Los planetas se miran desde signos opuestos. Tiran en direcciones contrarias, y la tarea "
                    "principal de una oposición es encontrar el equilibrio."),
        "how": ("La oposición es como un subibaja: una persona se entrega a un planeta y luego corre hacia el otro. "
                "A menudo ve uno de los dos en otras personas: parejas, rivales, seres queridos. Cuando logra "
                "sostener ambos polos, la oposición da una mirada amplia y talento para negociar."),
        "plus": "una mirada amplia, ver los dos lados, un don para la colaboración",
        "minus": "oscilar entre extremos, la costumbre de culpar a otros de las dificultades",
        "facts": [
            "Uno de los cinco aspectos de Ptolomeo. Tradicionalmente la oposición se consideraba desfavorable; la "
            "astrología moderna también ve en ella un camino hacia la madurez.",
            "La oposición más conocida es la luna llena: el Sol y la Luna están uno frente al otro.",
        ],
    },
    "semi-sextile": {
        "slug": "semisextil", "kind": "minor", "nick": "vecinos que hablan idiomas distintos",
        "keywords": "vecindad, fricción sutil, ajuste",
        "essence": ("El semisextil suele unir signos vecinos que no tienen nada en común. La tensión entre los "
                    "planetas es discreta, pero constante."),
        "how": ("Los dos planetas están cerca, pero no se entienden bien. La persona lo vive más como una pequeña "
                "incomodidad que como un conflicto. Poco a poco aprende a combinar dos necesidades distintas, y eso "
                "se vuelve una habilidad útil."),
        "plus": "flexibilidad, capacidad de adaptarse, una mezcla práctica de cualidades distintas",
        "minus": "una inquietud leve pero constante que cuesta explicar",
        "facts": [
            "Un aspecto menor. Algunas fuentes lo describen como levemente armonioso; otras, como un aspecto de "
            "fricción sutil.",
            "Su orbe es estrecho: normalmente de alrededor de 1°.",
        ],
    },
    "quintile": {
        "slug": "quintil", "kind": "minor", "nick": "chispa creativa y un estilo propio",
        "keywords": "talento, creatividad, oficio, originalidad",
        "essence": ("El quintil se relaciona con la capacidad creativa y la facilidad para ver patrones. No presiona "
                    "como una cuadratura ni llega gratis como un trígono."),
        "how": ("El quintil se manifiesta como una chispa especial que se despliega con la práctica y un estilo "
                "propio. Los planetas en quintil insinúan qué podría dominar exactamente la persona. Sin trabajarla, "
                "esa chispa pasa fácilmente desapercibida."),
        "plus": "originalidad, un enfoque creativo, buena mano para el oficio y para resolver problemas",
        "minus": "es fácil no ver esta capacidad y no desarrollarla nunca",
        "facts": [
            "El quintil está entre los aspectos que Johannes Kepler describió en «La armonía del mundo» (1619). "
            "Ptolomeo no lo usaba.",
            "Su orbe es muy estrecho: normalmente de medio grado a dos.",
        ],
    },
    "quincunx": {
        "slug": "quincuncio", "kind": "minor", "nick": "dos temas que piden ajuste constante",
        "keywords": "ajuste, corrección, incomodidad, búsqueda de equilibrio",
        "essence": ("El quincuncio une signos sin elemento ni modalidad en común, así que los planetas no se entienden "
                    "bien. La tensión no estalla como en una cuadratura: se acumula."),
        "how": ("La persona siempre está ajustando algo, y cada vez solo por un tiempo: parece que un área de la "
                "vida estorba a otra. Aquí rara vez funciona una solución rápida y definitiva. Cuando acepta el "
                "ajuste constante como algo normal, estos planetas empiezan a trabajar juntos."),
        "plus": "flexibilidad, atención al detalle, capacidad de cambiar de enfoque",
        "minus": "sensación de incomodidad, cansancio de corregir sin parar",
        "facts": [
            "Su otro nombre es inconjunción, es decir, «no unido».",
            "Dos planetas en sextil que forman un quincuncio con un tercero crean la figura llamada yod. También se "
            "la conoce como el «Dedo de Dios».",
        ],
    },
}
ASPECT_ORDER = list(ASPECTS)

# ---------- Planetas retrógrados en la carta ----------
GROUP_RETRO = "Planetas retrógrados"
GROUP_RETRO_LEAD = ("Planetas que, en el momento del nacimiento, parecían moverse hacia atrás vistos desde la Tierra. "
                    "Qué significa esto en la carta natal, con qué frecuencia ocurre y en qué se diferencia de un "
                    "retrógrado en el cielo.")
ANCHOR_RETRO = "retrogrados"
RETRO_SLUG = "retrogrados"
RETRO_MENU_ALL = "Qué significa retrógrado"
RETRO_TITLE = "Planetas retrógrados en la carta natal: qué significan"
RETRO_H1 = "Planetas retrógrados en la carta natal"
RETRO_DESC = ("Qué significa un planeta retrógrado en la carta natal: Mercurio, Venus, Marte y los lentos, qué tan "
              "común es y en qué se diferencia del retrógrado en el cielo.")
RETRO_LEAD = ("Un planeta retrógrado en la carta es el que, en el momento del nacimiento, parecía moverse hacia atrás "
              "visto desde la Tierra. En la tabla de planetas se marca con la letra R o Rx.")
RETRO_SECTIONS = [
    ("Por qué un planeta «va hacia atrás»",
     "Ningún planeta da la vuelta de verdad. La Tierra también se mueve por su órbita, y cuando adelanta a un planeta "
     "más lejano, ese planeta parece detenerse en el cielo, retroceder y luego volver a avanzar. Del mismo modo, un "
     "auto al que adelantas en la carretera parece por un momento ir hacia atrás. Mercurio y Venus «retroceden» "
     "cuando pasan entre el Sol y la Tierra."),
    ("El Sol y la Luna nunca son retrógrados",
     "Vistos desde la Tierra, el Sol y la Luna siempre avanzan por el zodiaco. Por eso en la carta solo pueden ser "
     "retrógrados los planetas, de Mercurio a Plutón."),
    ("Qué significa un planeta retrógrado en la carta",
     "La energía de ese planeta se dirige hacia dentro: la persona primero vive y piensa su tema, y solo después lo "
     "muestra hacia fuera. El tema puede desplegarse más tarde, por un camino poco habitual o volviendo a algo ya "
     "recorrido. Un planeta retrógrado no es más débil que los demás; funciona de otra manera."),
    ("Planetas personales y planetas lentos",
     "Los retrógrados importan más en Mercurio, Venus y Marte: describen cómo piensa, siente y actúa una persona. "
     "Júpiter, Saturno, Urano, Neptuno y Plutón son retrógrados durante meses cada año, así que en una carta es algo "
     "común. Su retrogradación se lee como un matiz, junto con el signo, la casa y los aspectos."),
    ("Un matiz, no un veredicto",
     "El signo, la casa y los aspectos de un planeta pesan más que su movimiento. Por eso muchos astrólogos no "
     "mencionan los retrógrados al mirar una carta por primera vez. La astrología tradicional veía en ellos retrasos "
     "y obstáculos; la moderna ve una forma distinta, más interior, de expresarse."),
]
RETRO_HISTORY_TITLE = "Un poco de historia"
RETRO_HISTORY = [
    "La palabra «retrógrado» viene del latín y significa «que camina hacia atrás».",
    "La palabra «planeta» significa «errante» en griego. A los astrónomos antiguos les intrigaba que estas luces a "
    "veces avanzaran y a veces retrocedieran.",
    "Para explicar los retrocesos, ya en el siglo III a. C. Apolonio propuso los epiciclos: círculos pequeños que un "
    "planeta recorre mientras gira alrededor de la Tierra.",
    "Ptolomeo usó las palabras «retrógrado» y «directo» para el movimiento de los planetas entre las estrellas. Que "
    "se trata solo de una ilusión causada por el movimiento de la propia Tierra se entendió en tiempos de Copérnico.",
]
RETRO_TABLE_TITLE = "Con qué frecuencia son retrógrados los planetas"
RETRO_COL_PLANET = "Planeta"
RETRO_COL_EVERY = "Cada cuánto se vuelve retrógrado"
RETRO_COL_LONG = "Duración de la retrogradación"
RETRO_COL_SHARE = "Personas nacidas con el planeta retrógrado"
RETRO_TABLE_NOTE = ("Calculado con tablas astronómicas para {a}–{b}. La parte de personas es la parte del tiempo en "
                    "que el planeta está retrógrado: es lo que resulta si los nacimientos se reparten por igual a lo "
                    "largo del año.")
RETRO_CALENDAR = "Cuándo están retrógrados los planetas este año y el próximo: mira el {link}."
RETRO_CALENDAR_LINK = "calendario de planetas retrógrados"
RETRO_ARTICLES = "Cada planeta en detalle"
RETRO_PLANET_TITLE = "{name} {adj} en la carta natal: significado"
RETRO_PLANET_H1 = "{name} {adj} en la carta natal"
RETRO_PLANET_DESC = ("{name} {adj} en la carta natal: {nick}. Qué significa, fortalezas y debilidades, qué tan común "
                     "es.")
RETRO_ADJ = {"m": "retrógrado", "f": "retrógrada"}
RETRO_NAME = "{name} {adj}"   # «Mercurio retrógrado»: прикметник після назви
RETRO_FACTS = "La retrogradación de un vistazo"
RETRO_HOW = "Cómo se manifiesta"
RETRO_MORE = "Retrógrado"
RETRO_PLANET_LINK = "{name} {adj} en la carta natal"
RETRO_ABOUT_PLANET = "Sobre el planeta en sí"
RETRO_BACK = "Planetas retrógrados"
RETRO_EVERY_DAYS = "cada {days} días"
RETRO_EVERY_YEAR = "más o menos una vez al año, cada {days} días"
RETRO_EVERY_YEARS = "una vez cada {years} años"
RETRO_LONG_TEXT = "de {a} a {b} días"
RETRO_SHARE_TEXT = "alrededor del {p} %"

RETRO_PLANETS = {
    "Mercury": {
        "slug": "mercurio", "nick": "una mente que vuelve a revisar",
        "keywords": "reflexión, profundidad, doble revisión, un hilo de pensamiento propio",
        "essence": ("Con Mercurio retrógrado, la mente trabaja hacia dentro: primero piensa y después habla. Una "
                    "persona así asimila la información más despacio, pero con más profundidad."),
        "how": ("A menudo vuelve a preguntar, relee y regresa a lo que se dijo. Le cuesta más responder en el momento "
                "que dar una respuesta pensada. Sus ideas siguen caminos poco habituales, así que nota lo que otros "
                "pasan por alto."),
        "plus": "profundidad de pensamiento, atención al detalle, un ángulo original, humor con lógica propia",
        "minus": "dudar de sus propias palabras, reacciones lentas en la conversación, revisar todo muchas veces",
        "facts": [
            "Mercurio retrógrado en la carta natal no es lo mismo que Mercurio retrógrado en el cielo ahora. El "
            "cielo cambia en semanas, mientras que la carta natal describe un rasgo duradero.",
            "Mercurio se vuelve retrógrado más a menudo que cualquier otro planeta, varias veces al año. Por eso un "
            "Mercurio retrógrado en la carta natal es bastante común.",
        ],
    },
    "Venus": {
        "slug": "venus", "nick": "el amor y el gusto moldeados por la propia experiencia",
        "keywords": "valores propios, sentimientos profundos, reserva, gusto independiente",
        "essence": ("Con Venus retrógrada, los sentimientos son profundos, pero no siempre se ven. Una persona así "
                    "forma sus propios valores y su propio gusto en lugar de seguir la moda."),
        "how": ("En las relaciones necesita tiempo para entender qué siente de verdad. Una charla ligera puede "
                "costarle más que una conversación seria. A veces la reserva esconde dudas sobre el propio valor, y "
                "entonces importa aprender a valorarse sin la aprobación de los demás."),
        "plus": "sentimientos profundos, fidelidad a sus valores, gusto independiente, tomarse en serio la cercanía",
        "minus": "timidez, dudas sobre el propio valor, la costumbre de esconder los sentimientos",
        "facts": [
            "Venus retrógrada es la retrogradación más rara en las cartas natales: la tiene menos gente que "
            "cualquier otro planeta retrógrado.",
            "Venus retrocede alrededor de su conjunción inferior con el Sol, cuando pasa entre el Sol y la Tierra.",
        ],
    },
    "Mars": {
        "slug": "marte", "nick": "una fuerza que primero se reúne por dentro",
        "keywords": "acción pensada, energía interior, ritmo propio, convicción",
        "essence": ("Con Marte retrógrado, la energía primero se acumula por dentro. Una persona así sopesa mucho "
                    "antes de actuar, pero luego actúa con una convicción profunda."),
        "how": ("La competencia directa y la presión pueden desestabilizarla, y el enojo a veces estalla de golpe "
                "tras mucho tiempo contenido. Más a menudo llega a sus metas por caminos indirectos. Trabaja mejor a "
                "su propio ritmo, sin prisas."),
        "plus": "aguante, reflexión, fuerza interior, capacidad de actuar a su manera",
        "minus": "dificultad para defenderse, enojo contenido que de pronto se desborda, dudar de la propia fuerza",
        "facts": [
            "Marte se vuelve retrógrado con menos frecuencia que cualquier otro planeta, así que un Marte "
            "retrógrado en la carta es poco común.",
            "La mitad de la retrogradación de Marte coincide con su oposición, cuando la Tierra pasa entre el Sol y "
            "Marte.",
        ],
    },
    "Jupiter": {
        "slug": "jupiter", "nick": "fe y crecimiento encontrados en el propio camino",
        "keywords": "convicciones propias, crecimiento interior, experiencia de primera mano",
        "essence": ("Con Júpiter retrógrado, una persona busca el sentido y la fe por su cuenta. Las respuestas "
                    "hechas y la autoridad ajena la convencen menos que su propia experiencia."),
        "how": ("Sus ideas pueden ser poco comunes, y su crecimiento va hacia dentro: primero la comprensión, después "
                "el éxito visible. Le cuesta confiar en la suerte, así que planifica con cuidado. A veces necesita "
                "permitirse lo que otros dan por hecho sin dudar."),
        "plus": "ideas independientes, sabiduría sacada de la experiencia, prudencia",
        "minus": "desconfianza ante la buena suerte, preocuparse de más por el futuro, dudar de merecer lo bueno",
        "facts": [
            "Júpiter está retrógrado varios meses cada año, así que un Júpiter retrógrado en la carta es algo común, "
            "no raro.",
            "Como en los demás planetas lentos, la retrogradación de Júpiter es un matiz y no un rasgo principal: su "
            "signo y su casa pesan más.",
        ],
    },
    "Saturn": {
        "slug": "saturno", "nick": "disciplina interior y reglas propias",
        "keywords": "responsabilidad, autocontrol, reglas interiores",
        "essence": ("Saturno retrógrado lleva los límites y los deberes hacia dentro. Una persona así es su propio "
                    "juez severo y aprende sus reglas a través de la experiencia personal."),
        "how": ("Por fuera puede parecer segura, mientras que por dentro duda de sí y teme defraudar a alguien. Las "
                "reglas formales y el protocolo a veces la ponen tensa. Con los años desarrolla una disciplina propia "
                "que se sostiene mejor que cualquier exigencia externa."),
        "plus": "autodisciplina, responsabilidad, una madurez ganada con el propio trabajo",
        "minus": "culpa, exigencia excesiva consigo, un miedo oculto al fracaso",
        "facts": [
            "Saturno está retrógrado varios meses cada año, así que esta posición es común en las cartas natales.",
            "Saturno se vuelve retrógrado más o menos una vez al año, cada vez que la Tierra lo alcanza en su órbita.",
        ],
    },
    "Uranus": {
        "slug": "urano", "nick": "una libertad que crece desde dentro",
        "keywords": "independencia interior, cambio silencioso, originalidad",
        "essence": ("Urano retrógrado hace que la necesidad de libertad sea interior. Una persona así cambia en "
                    "silencio, y desde afuera no siempre se ve cuán diferente es."),
        "how": ("Puede esconder sus rarezas y desconfiar de los cambios bruscos. La tensión de contenerse a veces "
                "estalla en una rebeldía repentina, después de la cual la vida vuelve a su curso. Le va mejor cuando "
                "su independencia tiene una salida tranquila en el día a día."),
        "plus": "pensamiento original, libertad interior, capacidad de cambiar poco a poco",
        "minus": "miedo al cambio, descontento oculto, estallidos repentinos tras mucha paciencia",
        "facts": [
            "Urano está retrógrado unos cinco meses cada año, así que muchísimas personas lo tienen retrógrado, y en "
            "parte describe a una generación.",
            "Urano fue el primer planeta descubierto con telescopio: William Herschel lo encontró en 1781.",
        ],
    },
    "Neptune": {
        "slug": "neptuno", "nick": "sueños y fe guardados lejos de la vista",
        "keywords": "mundo interior, sueños, compasión, intuición",
        "essence": ("Neptuno retrógrado lleva los sueños, la fe y la compasión hacia dentro. Una persona así rara vez "
                    "muestra su vulnerabilidad y su búsqueda espiritual."),
        "how": ("Protege su mundo interior y solo lo comparte con la gente cercana. A veces le da miedo soñar en "
                "grande, o espera lo peor para no decepcionarse. El trabajo creativo y las prácticas espirituales "
                "tranquilas le ayudan a abrir lo que ha guardado por mucho tiempo."),
        "plus": "intuición profunda, imaginación rica, una mirada sobria ante las ilusiones",
        "minus": "desconfianza, miedo a soñar, vulnerabilidad escondida",
        "facts": [
            "Las personas nacidas más o menos en los mismos meses de cada año tienen a Neptuno retrógrado, así que "
            "se lee junto con el signo, la casa y los aspectos.",
            "Galileo vio Neptuno en 1612–1613, pero lo tomó por una estrella. El día en que lo notó por primera vez, "
            "Neptuno acababa de volverse retrógrado.",
        ],
    },
    "Pluto": {
        "slug": "pluton", "nick": "fuerza interior y cambio profundo",
        "keywords": "fuerza interior, profundidad, control, renovación",
        "essence": ("Plutón retrógrado lleva hacia dentro los temas del poder, el control y el cambio profundo. Una "
                    "persona así los atraviesa en privado y rara vez habla de ellos."),
        "how": ("Puede temer que la controlen o la traicionen, y guardarse esos miedos. No siempre es consciente de "
                "su propio deseo de influir. Los cambios profundos en su vida suelen empezar por dentro, con una "
                "reflexión, y solo después se hacen visibles."),
        "plus": "fuerza interior, capacidad de renovarse a fondo, perspicacia",
        "minus": "desconfianza oculta, miedo a perder el control, la costumbre de atravesarlo todo a solas",
        "facts": [
            "Plutón está retrógrado más de cinco meses cada año, así que muchísimas personas lo tienen retrógrado.",
            "El movimiento retrógrado también se observa en los planetas enanos del cinturón de Kuiper, el grupo al "
            "que pertenece Plutón.",
        ],
    },
}
RETRO_ORDER = list(RETRO_PLANETS)
