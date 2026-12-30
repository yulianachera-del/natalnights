"""Versión en español de las páginas estáticas del sitio (seo_site.py las construye bajo /es/; 25.12.2026, етап 1
іспанської версії — рішення користувачки: нейтральна латиноамериканська іспанська, звертання на «tú», лапки «…»).

Той самий набір імен, що в texts_seo_en.py (тест test_70_site_es порівнює імена й ключі), плюс граматика іспанської:
SIGN_LOC «en Aries», SIGN_GEN «de Aries» (у «12° de Leo» — «de» вже в шаблоні, тож SIGN_GEN = SIGN_NOM),
day_text «5 de marzo de 2027», десяткова кома (span_words «1,5 meses»), MONTHS_SR — прихований підпис дня в календарі
(«de diciembre»). Писано іспанською з нуля в голосі навика, а не перекладено з англійської речення за реченням.
Про читача — без родових прикметників. Календарі — за UTC, «Luna hoy» і «Luna llena y luna nueva» — за часом
пристрою (як в англійській версії). «Бібліотеки» іспанською поки немає (етап 2): сайт не показує на неї посилань.
"""

import brand

LANG = "es"
HTML_LANG = "es"
OG_LOCALE = "es_LA"
HOME_SLUG = "es"
CURRENCY = "USD"
NUMBER_LOCALE = "es-419"

SITE_NAME = brand.BRAND_NAME
TAGLINE = "Tu carta natal explicada con claridad"

# ---------- Перемикач мов ----------
LANG_LABEL = "Idioma"
LANG_SOON = "próximamente"

# ---------- Список «Калькулятори й календарі» ----------
MENU_TITLE = "Calculadoras y calendarios"
MENU_SHORT = "Calculadoras"
MENU_ALL = "Todas las calculadoras y calendarios"
MENU_GROUP_CALCS = "Calculadoras"
MENU_GROUP_CALS = "Calendarios"


def calendar_year(day):
    """La misma regla que texts_seo.calendar_year: en diciembre el menú ya muestra los calendarios del año próximo."""
    return day.year + (1 if day.month == 12 else 0)


def menu_groups(year):
    calcs = [(c["slug"], c["nav"]) for c in CALCS.values()] + [(a["slug"], a["nav"]) for a in ANGLES]
    cals = [(TODAY["slug"], TODAY["nav"]), (SYZYGY["slug"], SYZYGY["nav"])] + [
        (d["slug"].format(year=year), d["nav"].format(year=year)) for d in (MOONCAL, RETRO_MERCURY, RETRO_ALL, ECLIPSES)]
    return [(MENU_GROUP_CALCS, calcs), (MENU_GROUP_CALS, cals)]


MENU_MARKS = {"calculadora-signo-zodiacal": "☉", "calculadora-signo-lunar": "☽", "calculadora-mercurio": "☿",
              "calculadora-venus": "♀", "calculadora-marte": "♂", "calculadora-jupiter": "♃",
              "calculadora-saturno": "♄", "calculadora-nodo-norte": "☊", "calculadora-quiron": "⚷",
              "calculadora-lilith": "⚸", "calculadora-ascendente": "AC", "calculadora-medio-cielo": "MC",
              "calculadora-descendente": "DC", "fase-lunar-hoy": "◐", "luna-llena-luna-nueva": "○",
              "calendario-lunar": "☾", "mercurio-retrogrado": "℞", "planetas-retrogrados": "℞", "eclipses": "●"}


def _stem(slug):
    return slug.split("/", 1)[-1].rstrip("0123456789").rstrip("-")


def menu_tile_html(slug, label, esc):
    """El mismo marcado de mosaico que texts_seo.menu_tile_html."""
    import glyphs
    key = _stem(slug)
    mark = MENU_MARKS[key]
    cal_keys = {_stem(TODAY["slug"]), _stem(SYZYGY["slug"])} | {
        _stem(d["slug"].split("-{")[0]) for d in (MOONCAL, RETRO_MERCURY, RETRO_ALL, ECLIPSES)}
    kind = "cal" if key in cal_keys else "calc"
    text = mark.isascii()
    mark_html = esc(mark) if text else esc(glyphs.g(mark))
    return (f'<span class="lib-mark{" lib-mark-text" if text else ""}" aria-hidden="true">{mark_html}</span>'
            f'<span class="lib-name">{esc(label)}</span>'), kind


# Застосунок іспанською — /karta/?lang=es (seo_site.app_url). Доки інтерфейс застосунку не перекладено (етап 3),
# server/i18n відкривають за цією адресою українську — картку й кнопку на сайті ввімкнено разом із застосунком.
APP_CTA = "Crea tu carta natal"
APP_SHORT = "Crear una carta"
APP_CTA_NOTE = "Gratis, con una interpretación de cada posición en un lenguaje claro."
CALC_PRIVACY = "Todo se calcula en tu navegador: tu fecha de nacimiento no sale de tu dispositivo."
SOURCE_NOTE = ("Las posiciones de los planetas se calculan de antemano con la biblioteca Kerykeion (Swiss Ephemeris) "
               "para cada cambio de signo entre {first} y {last}. El código del sitio es abierto.")
SOURCE_LINK = "Código en GitHub"
FOOTER_GROUPS = ["Calculadoras", "Calendarios", "Biblioteca"]
CRUMB_HOME = "Inicio"
CRUMB_LABEL = "Ruta de navegación"
THEME_GROUP = "Tema de color"
THEME_LABELS = {"light": "Tema claro", "dark": "Tema oscuro"}
FAQ_TITLE = "Preguntas frecuentes"

# ---------- Форма калькулятора ----------
FORM_DATE = "Fecha de nacimiento"
FORM_TIME = "Hora de nacimiento"
FORM_TIME_HINT = "opcional: déjala en blanco si no la sabes"
FORM_ZONE = "Dónde naciste (zona horaria)"
FORM_BUTTON = "Calcular"
ZONES = [("America/Mexico_City", "México — Centro (Ciudad de México, Guadalajara, Monterrey)"),
         ("America/Cancun", "México — Quintana Roo (Cancún)"), ("America/Tijuana", "México — Noroeste (Tijuana)"),
         ("America/Guatemala", "Guatemala"), ("America/El_Salvador", "El Salvador"),
         ("America/Tegucigalpa", "Honduras"), ("America/Managua", "Nicaragua"), ("America/Costa_Rica", "Costa Rica"),
         ("America/Panama", "Panamá"), ("America/Havana", "Cuba"), ("America/Santo_Domingo", "República Dominicana"),
         ("America/Puerto_Rico", "Puerto Rico"), ("America/Bogota", "Colombia"), ("America/Caracas", "Venezuela"),
         ("America/Guayaquil", "Ecuador"), ("America/Lima", "Perú"), ("America/La_Paz", "Bolivia"),
         ("America/Santiago", "Chile"), ("America/Asuncion", "Paraguay"), ("America/Montevideo", "Uruguay"),
         ("America/Argentina/Buenos_Aires", "Argentina"), ("America/Sao_Paulo", "Brasil (São Paulo, Río de Janeiro)"),
         ("Europe/Madrid", "España (península y Baleares)"), ("Atlantic/Canary", "España — Islas Canarias"),
         ("America/New_York", "EE. UU. — Este (Nueva York, Miami)"),
         ("America/Chicago", "EE. UU. — Centro (Chicago, Houston, Dallas)"),
         ("America/Denver", "EE. UU. — Montaña (Denver)"), ("America/Phoenix", "EE. UU. — Arizona (Phoenix)"),
         ("America/Los_Angeles", "EE. UU. — Pacífico (Los Ángeles, San Francisco)"),
         ("America/Toronto", "Canadá — Este (Toronto, Montreal)"), ("America/Vancouver", "Canadá — Pacífico (Vancouver)"),
         ("Europe/London", "Reino Unido"), ("Europe/Lisbon", "Portugal"), ("Europe/Paris", "Francia"),
         ("Europe/Berlin", "Alemania"), ("Europe/Rome", "Italia"), ("Europe/Kiev", "Ucrania"),
         ("Asia/Tokyo", "Japón"), ("Australia/Sydney", "Australia — Este (Sídney, Melbourne)")]
ZONE_PICK_LOCAL = True        # zirnyk.js сам обирає пояс пристрою (або додає його першим рядком)

JS = {
    "result": "{planet} {loc}",
    "choice": "Si naciste antes de las {time}, es {from_nom}; si naciste después, es {to_nom}.",
    "your_time": "Naciste a las {birth}, así que el tuyo es {nom}.",
    "close": ("El cambio ocurrió a solo {minutes} min de tu hora de nacimiento. Si la hora registrada es aproximada, "
              "conviene comprobar el signo en una carta completa con tu lugar de nacimiento."),
    "no_time": "Agrega tu hora de nacimiento para elegir entre los dos.",
    "before": "Si fue antes de las {time}",
    "after": "Si fue después de las {time}",
    "range": "La calculadora funciona para fechas entre {first} y {last}.",
    "bad_date": "Escribe tu fecha de nacimiento.",
    "more": "Más sobre este signo",
    "more_planet": "Leer más",
    "your_zone": "Mi zona horaria actual ({zone})",
}
_CHANGE = ("{who} cambió de signo ese día a las {time}, en la zona horaria elegida: antes de ese minuto estaba "
           "{from_loc}; después, {to_loc}.")
CHANGE = {
    "Sun": _CHANGE.replace("{who}", "El Sol"),
    "Moon": _CHANGE.replace("{who}", "La Luna"),
    "Mercury": _CHANGE.replace("{who}", "Mercurio"),
    "Venus": _CHANGE.replace("{who}", "Venus"),
    "Mars": _CHANGE.replace("{who}", "Marte"),
    "Jupiter": _CHANGE.replace("{who}", "Júpiter"),
    "Saturn": _CHANGE.replace("{who}", "Saturno"),
    "Mean_North_Lunar_Node": _CHANGE.replace("{who}", "El Nodo Norte"),
    "Chiron": _CHANGE.replace("{who}", "Quirón"),
    "Mean_Lilith": _CHANGE.replace("{who}", "Lilith"),
}

# ---------- Калькулятори знаків ----------
CALCS = {
    "Sun": {
        "slug": "es/calculadora-signo-zodiacal",
        "title": "¿Cuál es mi signo zodiacal? Calculadora exacta del signo solar",
        "h1": "Signo zodiacal por fecha de nacimiento",
        "description": ("Descubre tu signo zodiacal por tu fecha de nacimiento. Usa el momento exacto en que el Sol "
                        "cambió de signo en tu año, de {first} a {last}, aunque hayas nacido en una cúspide."),
        "nav": "Signo zodiacal",
        "planet": "Sol",
        "planet_short": "Sol",
        "lead": ("Tu signo zodiacal es el signo en el que estaba el Sol en el momento de tu nacimiento. Los límites "
                 "se mueven un poco de un año a otro: el Sol no pasa al signo siguiente a medianoche de una fecha "
                 "fija, sino a una hora concreta que cambia cada año. Por eso, si tu cumpleaños cae entre el 18 y el "
                 "24, tu signo depende del año y, a veces, de la hora en que naciste. Esta calculadora usa el momento "
                 "exacto de tu año."),
        "list_title": "El Sol en cada signo: qué significa tu signo",
        "dates_title": "Fechas de los signos zodiacales en {year}",
        "dates_note": "Las horas están en UTC. En otros años, un cambio de signo puede caer un día antes o después.",
        "dates_head": ("Signo", "El Sol entra", "El Sol sale"),
        "faq": [
            ("¿Por qué distintas fuentes dan fechas distintas para los signos?",
             "Porque el Sol entra en cada signo en un momento un poco diferente cada año: la diferencia puede llegar "
             "a un día. Los horóscopos publican fechas promedio. Esta calculadora usa el momento exacto de tu año y "
             "tu zona horaria."),
            ("Nací en una cúspide. ¿De qué signo soy?",
             "Tu signo es uno solo: aquel en el que estaba el Sol en el momento de tu nacimiento. Escribe tu fecha y, "
             "si el Sol cambió de signo justo ese día, también tu hora de nacimiento: la calculadora te lo dirá con "
             "exactitud."),
            ("¿Mi signo solar lo dice todo?",
             "Tu signo solar describe tu vitalidad y lo que te llena de energía. Sin embargo, una carta natal tiene además "
             "nueve planetas, un ascendente y doce casas. La carta completa muestra cómo se combina todo eso en ti."),
        ],
    },
    "Moon": {
        "slug": "es/calculadora-signo-lunar",
        "title": "Calculadora del signo lunar por fecha de nacimiento",
        "h1": "Signo lunar por fecha de nacimiento",
        "description": ("Calculadora del signo lunar: en qué signo estaba la Luna cuando naciste. Usa la hora exacta "
                        "en que la Luna cambió de signo, para fechas de {first} a {last}."),
        "nav": "Signo lunar",
        "planet": "Luna",
        "planet_short": "Luna",
        "lead": ("La Luna en tu carta describe tu vida emocional: qué te calma, qué necesitas para sentirte a "
                 "salvo, cómo reaccionas cuando algo te toca por dentro. La Luna cambia de signo más rápido que "
                 "cualquier planeta, cada {min}–{max} días, así que tu signo lunar a menudo depende de la hora en que "
                 "naciste y no solo de la fecha. Si la Luna cambió de signo el día de tu nacimiento, la calculadora "
                 "muestra las dos opciones y la hora exacta del cambio."),
        "list_title": "La Luna en cada signo: qué significa",
        "faq": [
            ("¿En qué se diferencia mi signo lunar de mi signo zodiacal?",
             "Tu signo zodiacal es tu signo solar: tu vitalidad y hacia dónde va tu energía. Tu signo lunar describe "
             "tus sentimientos y tus hábitos: cómo descansas, qué te tranquiliza, cómo manejas la preocupación. A "
             "menudo es la Luna la que explica por qué la descripción de «tu» signo no termina de encajar."),
            ("No sé mi hora de nacimiento. ¿Puedo saber mi signo lunar?",
             "Casi siempre, sí: la Luna no cambia de signo todos los días. Si cambió justo el día de tu nacimiento, "
             "la calculadora muestra las dos opciones y la hora del cambio. A veces la familia recuerda al menos si "
             "fue «de mañana» o «de noche», y eso puede bastar."),
            ("¿Por qué pide la zona horaria del lugar donde nací?",
             "La Luna cambia de signo en un mismo instante para todo el mundo, pero los relojes de cada lugar marcan "
             "horas distintas. La calculadora convierte tu hora de nacimiento a ese instante, incluido el horario "
             "de verano del año en que naciste."),
        ],
    },
    "Mercury": {
        "slug": "es/calculadora-mercurio",
        "title": "Calculadora de Mercurio: ¿en qué signo está tu Mercurio?",
        "h1": "Mercurio por fecha de nacimiento",
        "description": ("Descubre en qué signo estaba Mercurio cuando naciste: cómo piensas, hablas y aprendes. "
                        "Funciona para fechas de {first} a {last}."),
        "nav": "Mercurio",
        "planet": "Mercurio",
        "planet_short": "Mercurio",
        "lead": ("Mercurio muestra cómo piensas, aprendes y te comunicas: rápido o a fondo, con palabras o con "
                 "imágenes. Mercurio nunca se aleja mucho del Sol, así que suele estar en tu signo solar o en uno "
                 "vecino. Pasa en un signo entre {min} y {max}: más tiempo cuando se vuelve retrógrado."),
        "list_title": "Mercurio en cada signo: qué significa",
        "faq": [
            ("¿Qué significa Mercurio retrógrado en la carta natal?",
             "Significa que en el momento de tu nacimiento Mercurio parecía moverse hacia atrás visto desde la "
             "Tierra. En una carta natal esto no es un defecto: quienes lo tienen suelen pensar las cosas más a "
             "fondo, volver sobre lo dicho y encontrar mejores palabras después de una pausa."),
            ("¿Por qué Mercurio casi siempre está en mi signo solar o al lado?",
             "Mercurio gira cerca del Sol, y desde la Tierra nunca lo vemos a más de 28° de él. Por eso solo puede "
             "estar en tu signo solar o en uno de los dos signos vecinos."),
        ],
    },
    "Venus": {
        "slug": "es/calculadora-venus",
        "title": "Calculadora de Venus: ¿cuál es tu signo de Venus?",
        "h1": "Venus por fecha de nacimiento",
        "description": ("Calculadora de Venus: en qué signo estaba Venus cuando naciste y qué dice del amor, del "
                        "gusto y de lo que valoras. Fechas de {first} a {last}."),
        "nav": "Venus",
        "planet": "Venus",
        "planet_short": "Venus",
        "lead": ("Venus muestra cómo amas y qué te da placer: quién te atrae, cómo demuestras cariño, en qué gastas "
                 "dinero con gusto. Pasa en un signo entre {min} y {max}: más tiempo cuando se vuelve retrógrada."),
        "list_title": "Venus en cada signo: qué significa",
        "faq": [
            ("¿Qué dice Venus sobre las relaciones?",
             "Venus describe cómo amas y qué necesitas para sentir que te aman. Dos personas con Venus en "
             "elementos distintos pueden quererse profundamente y aun así demostrarlo diferente: una necesita "
             "palabras; la otra, una caricia o un gesto amable."),
            ("¿Por qué mi Venus suele estar en un signo distinto al de mi Sol?",
             "Como Mercurio, Venus se mantiene cerca del Sol: desde la Tierra nunca la vemos a más de 48° de él. Por "
             "eso puede estar en tu signo solar o en uno de los dos signos a cada lado."),
        ],
    },
    "Mars": {
        "slug": "es/calculadora-marte",
        "title": "Calculadora de Marte: ¿cuál es tu signo de Marte?",
        "h1": "Marte por fecha de nacimiento",
        "description": ("Calculadora de Marte: en qué signo estaba Marte cuando naciste. Cómo actúas, discutes y vas "
                        "por lo que quieres. Fechas de {first} a {last}."),
        "nav": "Marte",
        "planet": "Marte",
        "planet_short": "Marte",
        "lead": ("Marte muestra cómo actúas: qué te enciende, cómo vas por lo que quieres, cómo discutes y cómo "
                 "recuperas fuerzas. Pasa en un signo entre {min} y {max}: más tiempo cuando se vuelve retrógrado."),
        "list_title": "Marte en cada signo: qué significa",
        "faq": [
            ("¿En qué se diferencia Marte de mi signo zodiacal?",
             "Tu signo zodiacal (el Sol) es lo que te llena. Marte es cómo actúas para conseguirlo: con audacia o con "
             "paciencia, con palabras o con hechos. Por eso dos personas del mismo signo pueden discutir de maneras "
             "completamente distintas."),
        ],
    },
    "Jupiter": {
        "slug": "es/calculadora-jupiter",
        "title": "Calculadora de Júpiter: ¿cuál es tu signo de Júpiter?",
        "h1": "Júpiter por fecha de nacimiento",
        "description": ("Calculadora de Júpiter: en qué signo estaba Júpiter cuando naciste. Dónde creces, dónde te "
                        "encuentra la suerte y qué amplía tu mundo. Fechas de {first} a {last}."),
        "nav": "Júpiter",
        "planet": "Júpiter",
        "planet_short": "Júpiter",
        "lead": ("Júpiter muestra cómo creces: qué amplía tus opciones, fortalece la fe en ti y abre puertas nuevas. "
                 "Pasa en un signo entre {min} y {max} y tarda unos {cycle} en recorrer todo el zodiaco. Por eso "
                 "todas las personas nacidas alrededor del mismo año comparten el signo de Júpiter; lo que lo vuelve "
                 "personal es la casa en la que cae y sus vínculos con otros planetas en tu carta completa."),
        "list_title": "Júpiter en cada signo: qué significa",
        "faq": [
            ("¿Por qué mis amistades de mi edad tienen el mismo Júpiter?",
             "Júpiter se queda mucho tiempo en un signo, así que todas las personas nacidas en esa época comparten "
             "el mismo. La diferencia está en la casa que ocupa y en los aspectos que forma con otros planetas, y "
             "eso solo se ve en una carta completa con tu hora y lugar de nacimiento."),
            ("¿Qué es el retorno de Júpiter?",
             "Júpiter vuelve al mismo signo más o menos cada {cycle}. La astrología relaciona esos años con nuevas "
             "oportunidades y una mirada más amplia de la vida. Los tránsitos de tu propia carta muestran cuándo "
             "ocurre exactamente para ti."),
        ],
    },
    "Saturn": {
        "slug": "es/calculadora-saturno",
        "title": "Calculadora de Saturno: ¿cuál es tu signo de Saturno?",
        "h1": "Saturno por fecha de nacimiento",
        "description": ("Calculadora de Saturno: en qué signo estaba Saturno cuando naciste. Tu camino hacia la "
                        "madurez y lo que con los años se vuelve tierra firme. Fechas de {first} a {last}."),
        "nav": "Saturno",
        "planet": "Saturno",
        "planet_short": "Saturno",
        "lead": ("Saturno muestra tu camino hacia la madurez: dónde necesitas paciencia y responsabilidad, y qué se "
                 "va convirtiendo poco a poco en una base sólida. Pasa en un signo entre {min} y {max} y tarda unos "
                 "{cycle} en recorrer todo el zodiaco. Por eso quienes nacieron con pocos años de diferencia "
                 "comparten el signo de Saturno; lo que lo vuelve personal es la casa en la que cae y sus vínculos "
                 "con otros planetas en tu carta completa."),
        "list_title": "Saturno en cada signo: qué significa",
        "faq": [
            ("¿Qué es el retorno de Saturno?",
             "Más o menos cada {cycle}, Saturno vuelve a donde estaba cuando naciste. El primer retorno llega "
             "alrededor de los {age} años. La astrología lo ve como un momento para repensar tus metas y asumir más "
             "responsabilidad. Los tránsitos de tu propia carta dan las fechas exactas."),
            ("¿Saturno es un planeta «malo»?",
             "No. Saturno muestra dónde te toca aprender más despacio y trabajar más que otras personas. Sin embargo, ahí "
             "mismo, con los años, construyes una habilidad y una seguridad que ni la suerte ni los logros rápidos "
             "pueden dar."),
        ],
    },
    "Mean_North_Lunar_Node": {
        "slug": "es/calculadora-nodo-norte",
        "title": "Calculadora del Nodo Norte: tus signos del Nodo Norte y Nodo Sur",
        "h1": "Nodo Norte y Nodo Sur por fecha de nacimiento",
        "description": ("Calculadora de los nodos lunares: el signo de tu Nodo Norte y el Nodo Sur opuesto. Tu "
                        "dirección de crecimiento y el terreno conocido que toca soltar. Fechas {first}–{last}."),
        "nav": "Nodos lunares",
        "planet": "Nodo Norte",
        "planet_short": "nodo",
        "lead": ("Los nodos lunares no son planetas, sino dos puntos donde la órbita de la Luna cruza el camino del "
                 "Sol en el cielo. El Nodo Norte señala hacia dónde creces: cualidades que vale la pena desarrollar, "
                 "aunque te resulten poco familiares. El Nodo Sur está justo enfrente, en el signo opuesto, y "
                 "describe lo que te sale natural: fácil para apoyarte, pero igual de fácil para estancarte. Los nodos "
                 "retroceden por el zodiaco y cambian de signo más o menos cada {max}."),
        "list_title": "El Nodo Norte en cada signo: tu dirección de crecimiento",
        "south": "Nodo Sur {loc}.",
        "faq": [
            ("¿Qué significa el Nodo Sur?",
             "El Nodo Sur siempre está en el signo opuesto al Nodo Norte. Describe habilidades que te salen con "
             "facilidad porque ya te son conocidas. Puedes apoyarte en ellas, pero si te quedas solo ahí, el "
             "crecimiento se frena. Por eso el Nodo Sur siempre se lee junto con el Nodo Norte."),
            ("¿Nodo medio o nodo verdadero?",
             "El nodo verdadero oscila un poco hacia adelante y hacia atrás, mientras que el nodo medio se mueve de "
             "forma pareja. Esta calculadora usa el nodo medio. Los dos solo caen en signos distintos cuando el nodo "
             "está cerca del límite entre signos."),
        ],
    },
    "Chiron": {
        "slug": "es/calculadora-quiron",
        "title": "Calculadora de Quirón: ¿cuál es tu signo de Quirón?",
        "h1": "Quirón por fecha de nacimiento",
        "description": ("Calculadora de Quirón: en qué signo estaba Quirón cuando naciste. Tu punto más sensible y "
                        "cómo, al atravesarlo, se vuelve una fortaleza. Fechas de {first} a {last}."),
        "nav": "Quirón",
        "planet": "Quirón",
        "planet_short": "Quirón",
        "lead": ("Quirón es un cuerpo pequeño que gira entre Saturno y Urano. En astrología marca un punto sensible: "
                 "una herida que, con el tiempo, puede volverse fuente de sabiduría y de compasión por otros. Quirón "
                 "pasa en un signo entre {min} y {max} y tarda unos {cycle} en recorrer todo el zodiaco. Por eso toda "
                 "una generación comparte el signo de Quirón; lo que lo vuelve personal es la casa en la que cae y sus "
                 "vínculos con otros planetas en tu carta completa."),
        "list_title": "Quirón en cada signo: la pregunta más sensible",
        "faq": [
            ("¿Por qué Quirón se queda tanto tiempo en un signo?",
             "La órbita de Quirón es muy alargada: una parte del camino pasa cerca de Saturno y otra más allá de "
             "Urano. Por eso cruza algunos signos rápido y en otros se queda años: entre {first} y {last}, de {min} "
             "a {max}."),
            ("¿Quirón es una condena?",
             "No. Quirón muestra dónde tienes una vulnerabilidad especial, pero ahí mismo crecen con el tiempo la "
             "comprensión y la capacidad de apoyar a otros. Un punto sensible no necesita «arreglarse» de una vez "
             "por todas: necesita que lo trates con cuidado."),
        ],
    },
    "Mean_Lilith": {
        "slug": "es/calculadora-lilith",
        "title": "Calculadora de Lilith (Luna Negra): ¿cuál es tu signo de Lilith?",
        "h1": "Lilith, la Luna Negra, por fecha de nacimiento",
        "description": ("Calculadora de Lilith: en qué signo estaba la Luna Negra cuando naciste. Los deseos y los "
                        "lados de ti que sueles mantener ocultos. Fechas de {first} a {last}."),
        "nav": "Lilith",
        "planet": "Lilith",
        "planet_short": "Lilith",
        "lead": ("Lilith, o la Luna Negra, no es un planeta sino un punto: el lugar de la órbita lunar más alejado de "
                 "la Tierra. En astrología muestra los deseos y los lados de ti que quizá aprendiste a esconder o a "
                 "considerar «incorrectos». Esta calculadora usa la Lilith media, que pasa unos {max} en cada signo y "
                 "recorre todo el zodiaco en {cycle}."),
        "list_title": "Lilith en cada signo: lo que tiendes a esconder",
        "faq": [
            ("¿Lilith media o Lilith verdadera?",
             "La Lilith media se mueve de forma pareja, mientras que la verdadera (osculadora) oscila hacia adelante "
             "y hacia atrás, y la diferencia entre ellas puede ser grande: a veces un signo entero. Esta calculadora "
             "usa la Lilith media. Si otro sitio muestra un signo distinto, lo más probable es que use la verdadera."),
            ("¿Lilith es algo malo?",
             "No. Lilith describe algo que quizá alguna vez aprendiste a contener. Cuando aceptas esa cualidad y le "
             "das una salida tranquila, se vuelve una fortaleza y no un motivo de vergüenza."),
        ],
    },
}
SIGN_TEXT_KEY = {"Sun": "SUN_IN", "Moon": "MOON_IN", "Mercury": "MERCURY_IN", "Venus": "VENUS_IN",
                 "Mars": "MARS_IN", "Jupiter": "JUPITER_IN", "Saturn": "SATURN_IN",
                 "Mean_North_Lunar_Node": "NODE_IN", "Chiron": "CHIRON_IN", "Mean_Lilith": "LILITH_IN"}
SIGN_ITEM = "{planet} {loc}"

# ---------- Асцендент, MC, десцендент ----------
_HOW = ("La calculadora convierte tu hora de nacimiento a tiempo universal con la zona horaria de tu ciudad, "
        "incluidos el horario de verano y los cambios de zona horaria vigentes ese año. ")
ASC = {
    "slug": "es/calculadora-ascendente",
    "key": "Asc",
    "point": "Ascendente",
    "title": "Calculadora del ascendente: descubre tu signo ascendente",
    "h1": "Calculadora del ascendente",
    "description": ("Descubre tu ascendente con tu fecha, hora y ciudad de nacimiento, horario de verano incluido. "
                    "Qué es el ascendente y qué significa en cada uno de los 12 signos."),
    "nav": "Ascendente",
    "lead": ("Tu ascendente es el signo que se elevaba por el horizonte este en el momento de tu nacimiento. "
             "Describe cómo entras en situaciones nuevas y la primera impresión que causas. El ascendente cambia de "
             "signo en promedio cada dos horas, más rápido o más lento según el signo y tu latitud. Por eso necesita "
             "una hora y una ciudad de nacimiento exactas: no se puede calcular solo con la fecha."),
    "how_title": "Cómo calcula tu ascendente",
    "how": (_HOW + "Después, con el tiempo sidéreo local y la latitud de tu ciudad, encuentra el punto de la "
            "eclíptica que está en el horizonte este. Una carta natal completa muestra qué significa tu ascendente "
            "junto con los planetas y las casas."),
    "list_title": "El ascendente en cada signo: qué significa",
    "item": "Ascendente {loc}",
    "card": "Tu ascendente según la hora y la ciudad de nacimiento.",
    "more": "Más sobre el ascendente",
    "faq": [
        ("¿En qué se diferencia el ascendente de mi signo zodiacal?",
         "Tu signo zodiacal es donde estaba el Sol, y es el mismo para todas las personas nacidas ese día. El "
         "ascendente depende de la hora y del lugar: dos personas nacidas el mismo día con pocas horas de "
         "diferencia tienen ascendentes distintos."),
        ("¿Y si solo sé mi hora de nacimiento de forma aproximada?",
         "Si el error es de unos minutos, el ascendente casi siempre es el mismo, y la calculadora te avisa cuando "
         "el límite de un signo está muy cerca. Si no sabes la hora en absoluto, el ascendente y las casas no se "
         "pueden calcular; los signos del Sol, la Luna y los planetas, sí."),
        ("Mi ciudad no aparece en la lista. ¿Qué elijo?",
         "Elige la ciudad más cercana. Unas decenas de kilómetros mueven el ascendente apenas una fracción de grado, "
         "así que el signo casi siempre es el mismo."),
    ],
}
MC = {
    "slug": "es/calculadora-medio-cielo",
    "key": "MC",
    "point": "Medio Cielo",
    "title": "Calculadora del Medio Cielo (MC) y el IC: descubre tu signo del MC",
    "h1": "Calculadora del Medio Cielo (MC) y el IC",
    "description": ("Descubre tu Medio Cielo (MC) y tu IC con tu fecha, hora y ciudad de nacimiento. La cima y la "
                    "raíz de tu carta en cada uno de los 12 signos."),
    "nav": "Medio Cielo (MC)",
    "lead": ("El Medio Cielo, o MC (Medium Coeli), es el punto más alto de la eclíptica sobre tu lugar de "
             "nacimiento en el momento en que naciste. En tu carta está arriba y abre la casa 10: describe a qué "
             "aspiras en tu trabajo, cómo te ve el mundo y qué sientes como tu vocación. Igual que el ascendente, el "
             "MC cambia de signo más o menos cada dos horas, así que necesita una hora y una ciudad de nacimiento "
             "exactas."),
    "how_title": "Cómo calcula tu Medio Cielo",
    "how": (_HOW + "Después, con el tiempo sidéreo local, encuentra el punto de la eclíptica que está en el "
            "meridiano sobre tu ciudad. Una carta natal completa muestra qué planetas se relacionan con tu MC y "
            "dónde está su regente."),
    "list_title": "El Medio Cielo en cada signo: qué significa",
    "item": "Medio Cielo {loc}",
    "card": "La cima de tu carta: vocación y lugar en el mundo.",
    "more": "Más sobre el Medio Cielo (MC)",
    "ic": {
        "title": "El IC (Imum Coeli): el punto opuesto",
        "lead": ("El IC, o Imum Coeli, es el punto que estaba más abajo, bajo el horizonte, en el momento de tu "
                 "nacimiento: justo enfrente del MC. Abre la casa 4 y describe tus raíces: el hogar, la familia y "
                 "aquello en lo que te apoyas por dentro. Por eso el IC siempre está en el signo opuesto a tu MC, en "
                 "el mismo grado."),
        "result": "IC {loc}",
        "list_title": "El IC en cada signo: qué significa",
        "more": "El IC en cada signo",
    },
    "faq": [
        ("¿En qué se diferencia el Medio Cielo del ascendente?",
         "El ascendente es el punto del horizonte este: habla de cómo empiezas lo nuevo y de la primera impresión "
         "que causas. El MC es el punto más alto de la carta: habla de tus metas, tu trabajo y cómo te ven en "
         "público. Los dos dependen de tu hora y lugar de nacimiento."),
        ("¿El MC siempre está en la casa 10?",
         "En la mayoría de los sistemas de casas (Placidus, Koch, Regiomontano, Campanus) el MC es el comienzo de la "
         "casa 10. En los sistemas de casas iguales y de signos enteros la casa 10 se cuenta de otra manera, y el MC "
         "puede caer en una casa vecina, pero el punto en sí no cambia."),
        ("Mi ciudad no aparece en la lista. ¿Qué elijo?",
         "Elige la ciudad más cercana. El MC depende sobre todo de la longitud: unas decenas de kilómetros lo mueven "
         "apenas una fracción de grado."),
    ],
}
DSC = {
    "slug": "es/calculadora-descendente",
    "key": "Dsc",
    "point": "Descendente",
    "title": "Calculadora del descendente: descubre tu signo descendente",
    "h1": "Calculadora del descendente",
    "description": ("Descubre tu descendente con tu fecha, hora y ciudad de nacimiento. Qué muestra el punto "
                    "opuesto a tu ascendente y qué significa en cada uno de los 12 signos."),
    "nav": "Descendente",
    "lead": ("El descendente es el signo que se ponía por el horizonte oeste en el momento de tu nacimiento. "
             "Siempre está justo enfrente de tu ascendente y abre la casa 7. Describe a las personas que te atraen "
             "en las relaciones cercanas y en las alianzas, y lo que aprendes junto a otros. Cambia de signo junto "
             "con el ascendente, así que también necesita una hora y una ciudad de nacimiento exactas."),
    "how_title": "Cómo calcula tu descendente",
    "how": (_HOW + "Después encuentra tu ascendente y toma el punto de la eclíptica justo enfrente, a 180°. Una "
            "carta natal completa muestra qué planetas están en tu casa 7 y dónde está su regente."),
    "list_title": "El descendente en cada signo: qué significa",
    "item": "Descendente {loc}",
    "card": "El punto opuesto a tu ascendente: a quién eliges tener cerca.",
    "more": "Más sobre el descendente",
    "faq": [
        ("¿Cómo se relacionan el ascendente y el descendente?",
         "Son los dos extremos de la línea del horizonte: el ascendente al este, el descendente al oeste, justo "
         "enfrente. Por eso tu descendente siempre está en el signo opuesto a tu ascendente: Aries frente a Libra, "
         "Tauro frente a Escorpio, y así sucesivamente."),
        ("¿El descendente me dice con quién voy a terminar?",
         "No, no predice a una persona concreta. Describe las cualidades que te atraen en otros y que a menudo "
         "descubres en ti a través de tu pareja, tus amistades cercanas y tus aliados de trabajo."),
        ("Mi ciudad no aparece en la lista. ¿Qué elijo?",
         "Elige la ciudad más cercana. Unas decenas de kilómetros mueven el descendente apenas una fracción de "
         "grado, así que el signo casi siempre es el mismo."),
    ],
}
ANGLES = [ASC, MC, DSC]

ANGLE_FORM_TIME = "Hora de nacimiento"
ANGLE_FORM_TIME_HINT = "lo más exacta posible"
ANGLE_FORM_CITY = "Ciudad de nacimiento"
ANGLE_FORM_CITY_HINT = "empieza a escribir el nombre"
ANGLE_JS = {
    "result": "{point} {loc}",
    "where": "{deg} · {place} · {time}, hora local ({utc})",
    "change": ("Tu {point} cambió de signo a las {time}: antes de ese minuto estaba {from_loc}; después, {to_loc}. "
               "Naciste a las {birth}, así que el tuyo es {nom}."),
    "close": ("El límite del signo está a solo {minutes} min de tu hora de nacimiento. Si la hora registrada es "
              "aproximada, también es posible el signo vecino, {other}."),
    "others": "Los otros ángulos de tu carta:",
    "need_time": "Escribe tu hora de nacimiento: este ángulo no se puede calcular sin ella.",
    "need_city": "Elige una ciudad de las sugerencias.",
    "no_city": ("Esa ciudad no está en nuestra lista. Prueba otra forma de escribirla o elige la ciudad grande más "
                "cercana."),
    "bad_date": "Escribe tu fecha de nacimiento.",
    "range": "La calculadora funciona para fechas entre {first} y {last}.",
    "more": "Más sobre este signo",
    "more_point": "Leer más",
    "lat": ["N", "S"],
    "lng": ["E", "O"],
}
ANGLE_PRIVACY = ("Todo se calcula en tu navegador: tu fecha, hora y ciudad de nacimiento no salen de tu "
                 "dispositivo.")

# ---------- Місяць сьогодні (браузер показує час пристрою відвідувача) ----------
TODAY = {
    "slug": "es/fase-lunar-hoy",
    "title": "Fase lunar de hoy: signo de la Luna y próxima luna llena",
    "h1": "La Luna hoy",
    "description": ("La fase lunar de hoy, en qué signo está la Luna y hasta cuándo, y las fechas de la próxima "
                    "luna nueva y luna llena, en tu propia zona horaria y actualizado cada minuto."),
    "nav": "La Luna hoy",
    "lead": ("La fase y el signo de la Luna ahora mismo. La Luna cambia de signo cada dos o tres días y tarda unos "
             "29,5 días en ir de una luna nueva a la siguiente."),
    "now": "Ahora",
    "phase": "Fase",
    "sign": "Signo de la Luna",
    "until": "hasta el {date}, {time}",
    "next_title": "Próximas fases",
    "orbit_aria": "Diagrama: la Luna en su órbita alrededor de la Tierra en las fechas de las próximas fases",
    "orbit_earth": "Tierra",
    "orbit_sun": "luz del Sol",
    "orbit_now": "ahora",
    "orbit_today": "Hoy",
    "orbit_note": ("Visto desde arriba del polo norte: la Luna gira alrededor de la Tierra en sentido contrario a "
                   "las agujas del reloj. Los discos pequeños en la órbita y en la línea de tiempo muestran cómo se "
                   "ve la Luna desde la Tierra en cada fase. La posición de «ahora» es aproximada, entre las dos "
                   "fases más cercanas."),
    "mood_label": "El tono del día",
    "zone_note": "Las horas se muestran en la zona horaria de tu dispositivo.",
    "noscript": "Para ver la Luna de hoy, activa JavaScript o abre el calendario lunar.",
    "faq": [
        ("¿Por qué los calendarios no coinciden en el día de la luna llena?",
         "La luna llena es un solo instante para toda la Tierra, pero los relojes de cada país marcan horas "
         "distintas. Si ocurre de noche en Madrid, en Ciudad de México todavía es el mismo día por la tarde, y en "
         "Tokio ya es el día siguiente. Esta página muestra la hora de tu propia zona horaria."),
        ("¿Qué significa «la Luna en un signo»?",
         "La Luna recorre un signo del zodiaco en dos o tres días. En astrología, el signo de la Luna marca el tono "
         "de esos días: qué te atrae, qué sale con más facilidad. Es un fondo común para todas las personas; cómo "
         "toca la Luna tu propia carta se ve en los tránsitos personales."),
    ],
}
SYZYGY = {
    "slug": "es/luna-llena-luna-nueva",
    "title": "Próxima luna llena y luna nueva: fechas, signos y significado",
    "h1": "Luna llena y luna nueva",
    "description": ("Cuándo son la próxima luna nueva y la próxima luna llena, en qué signo caen, qué conviene "
                    "empezar y qué sale a la luz. En tu zona horaria, con los eclipses marcados."),
    "nav": "Luna llena y luna nueva",
    "lead": ("La luna nueva es el momento en que el Sol y la Luna están juntos en el mismo signo: en astrología abre "
             "un nuevo ciclo lunar y es un buen momento para empezar. La luna llena es cuando la Luna está frente al "
             "Sol: se ve qué resultó de lo que empezaste, y lo que se venía acumulando sale a la superficie. De una "
             "luna nueva a la siguiente pasan unos 29,5 días."),
    "next_new": "Próxima luna nueva",
    "next_full": "Próxima luna llena",
    "today_new": "Hoy hay luna nueva",
    "today_full": "Hoy hay luna llena",
    "new_item": "Luna nueva {loc}",
    "full_item": "Luna llena {loc}",
    "line": "{date}, {time} · {deg}° de {gen}",
    "eclipse": "Además, es un {name}.",
    "eclipse_link": "Todos los eclipses del año",
    "step": "Algo para probar:",
    "list_title": "Próximas lunas nuevas y llenas",
    "list_new": "Luna nueva",
    "list_full": "Luna llena",
    "zone_note": ("Las horas se muestran en la zona horaria de tu dispositivo. Las fechas, los grados y los eclipses "
                  "se calculan de antemano con una biblioteca astronómica."),
    "noscript": "Para ver la próxima luna nueva y luna llena, activa JavaScript o abre el calendario lunar.",
    "new_title": "La luna nueva en cada signo: qué conviene empezar",
    "full_title": "La luna llena en cada signo: qué sale a la superficie",
    "faq": [
        ("¿Cuál es la diferencia entre la luna nueva y la luna llena?",
         "En la luna nueva el Sol y la Luna están en el mismo signo y la Luna casi no se ve. En la luna llena está "
         "frente al Sol y se ve completamente iluminada. En astrología, la luna nueva se asocia con los comienzos, y "
         "la luna llena con los resultados y con sentimientos que ya cuesta ignorar."),
        ("¿Por qué la luna llena está en un signo y el Sol en otro?",
         "La luna llena ocurre cuando la Luna está justo enfrente del Sol, así que sus signos siempre son opuestos: "
         "Luna en Cáncer, Sol en Capricornio. Por eso las lecturas de la luna llena hablan de equilibrar esos dos "
         "signos."),
        ("¿Cómo afecta una luna nueva o llena a mi propia carta?",
         "Esta página describe el tono general para todas las personas. Qué parte de tu vida toca depende de la "
         "casa en la que cae en tu carta natal."),
    ],
}
PHASE_EVENT = {"new": "Luna nueva", "first_quarter": "Cuarto creciente", "full": "Luna llena",
               "last_quarter": "Cuarto menguante"}
PHASE_EVENT_ICON = {"new": "🌑", "first_quarter": "🌓", "full": "🌕", "last_quarter": "🌗"}

# ---------- Місячний календар (UTC) ----------
MOONCAL = {
    "slug": "es/calendario-lunar-{year}",
    "title": "Calendario lunar {year}: fases de la Luna y signos lunares",
    "h1": "Calendario lunar {year}",
    "description": ("Calendario lunar {year}: fechas y horas de cada luna nueva, luna llena y cuarto, y el signo "
                    "de la Luna para cada día. Los 12 meses, horas en UTC."),
    "nav": "Calendario lunar {year}",
    "lead": ("Fases y signos de la Luna para cada día de {year}. Todas las horas están en UTC (hora del meridiano de "
             "Greenwich). Cuando la Luna cambia de signo a mitad del día, se indica la hora del cambio."),
    "lead_dec": "Empieza con lo que queda de diciembre de {prev}, que ya está en curso.",
    "summary_title": "Lunas nuevas y llenas en {year}",
    "summary_title_dec": "Lunas nuevas y llenas: diciembre de {prev} y {year}",
    "legend": ("El disco muestra cómo se ve la Luna ese día al mediodía. Los días con luna nueva, luna llena o "
               "cuarto están resaltados, con la hora exacta. Al lado está el signo de la Luna; «desde las 14:20» es "
               "la hora en que la Luna pasa al signo siguiente."),
    "from_time": "desde las {time} ",
    "growing": "creciente",
    "waning": "menguante",
    "faq": [
        ("¿Cuántas lunas llenas hay en {year}?",
         "En {year} hay {full_count} lunas llenas y {new_count} lunas nuevas (contadas en UTC)."),
        ("¿Cómo leo «desde las 14:20 ♌ Leo»?",
         "Hasta esa hora la Luna todavía está en el signo anterior; desde entonces, en el nuevo. El tono del día "
         "cambia poco a poco, así que el límite es una guía, no un interruptor."),
    ],
}
WEEKDAYS = ["lun", "mar", "mié", "jue", "vie", "sáb", "dom"]
MONTHS_NOM = ["Enero", "Febrero", "Marzo", "Abril", "Mayo", "Junio", "Julio", "Agosto", "Septiembre", "Octubre",
              "Noviembre", "Diciembre"]
MONTHS_LOW = [m.lower() for m in MONTHS_NOM]
MONTHS_SR = [f"de {m}" for m in MONTHS_LOW]     # прихований підпис дня в календарі: «1 de diciembre, lun»

# ---------- Ретроградність (UTC) ----------
RETRO_MERCURY = {
    "slug": "es/mercurio-retrogrado-{year}",
    "title": "Mercurio retrógrado {year}: fechas exactas y sombra",
    "h1": "Mercurio retrógrado en {year}",
    "description": ("Cuándo está Mercurio retrógrado en {year}: fechas exactas de las estaciones, la sombra y los "
                    "signos. Qué sale bien esas semanas y qué conviene manejar con cuidado."),
    "nav": "Mercurio retrógrado {year}",
    "lead": ("Mercurio retrógrado son las semanas en que, visto desde la Tierra, Mercurio parece moverse hacia "
             "atrás. En {year} ocurre {count_word}. Tradicionalmente esas semanas traen más retrasos en mensajes, "
             "trámites y viajes, pero son buenas para terminar pendientes y retomar lo que dejaste de lado. Las "
             "horas están en UTC."),
    "faq": [
        ("¿Cuántas veces está Mercurio retrógrado en {year}?",
         "{count_cap}: mira las fechas y los signos más arriba. La sombra antes y después de cada periodo dura "
         "algunas semanas más."),
        ("¿Mercurio de verdad se mueve hacia atrás?",
         "No, es un movimiento aparente. La Tierra y Mercurio giran alrededor del Sol a velocidades distintas, y "
         "en ciertos momentos, visto desde la Tierra, Mercurio parece retroceder frente a las estrellas."),
    ],
}
RETRO_JUMP = "Ir a un planeta"
RETRO_ALL = {
    "slug": "es/planetas-retrogrados-{year}",
    "title": "Planetas retrógrados {year}: calendario de retrogradaciones",
    "h1": "Planetas retrógrados en {year}",
    "description": ("Calendario de retrogradaciones {year}: Mercurio, Venus, Marte, Júpiter, Saturno, Urano, "
                    "Neptuno y Plutón. Fechas exactas de las estaciones, periodos de sombra y consejos."),
    "nav": "Planetas retrógrados {year}",
    "lead": ("Todos los periodos retrógrados que tocan {year}, de Mercurio a Plutón. Las horas de las estaciones "
             "están en UTC; las fechas de la sombra son exactas al día."),
    "faq": [
        ("¿Qué retrogradaciones se notan más?",
         "Las de Mercurio, Venus y Marte: ocurren con menos frecuencia o duran menos, así que se sienten como un "
         "acontecimiento. Júpiter, Saturno, Urano, Neptuno y Plutón están retrógrados varios meses cada año: son "
         "más bien un fondo."),
        ("¿Qué es la sombra de una retrogradación?",
         "Son las semanas antes de que un planeta se vuelva retrógrado y después de que retome su marcha directa, "
         "cuando recorre el mismo tramo del zodiaco. Los temas de la retrogradación ya están, o todavía siguen, en "
         "el aire."),
    ],
}
RETRO_ROW_PRE = "Empieza la sombra"
RETRO_ROW_SR = "Estación retrógrada"
RETRO_ROW_SD = "Estación directa"
RETRO_ROW_POST = "Termina la sombra"
RETRO_PLANET_TITLE = "{name} retrógrado: {count}"
RETRO_PLANET_TITLE_FEM = "{name} retrógrado: {count}"
RETRO_PERIOD = "{sr} – {sd}"
RETRO_THIS_TIME = "esta vez dura"
RETRO_EACH_TIME = "cada vez dura"
RETRO_OR = " o "
RETRO_COUNT = {1: "una vez", 2: "dos veces", 3: "tres veces", 4: "cuatro veces", 5: "cinco veces"}

# ---------- Затемнення (UTC) ----------
ECLIPSES = {
    "slug": "es/eclipses-{year}",
    "title": "Eclipses {year}: fechas de los eclipses de Sol y de Luna",
    "h1": "Eclipses de {year}",
    "description": ("Todos los eclipses de Sol y de Luna de {year}: fecha y hora del máximo en UTC, tipo de "
                    "eclipse, signo y grado."),
    "nav": "Eclipses {year}",
    "lead": ("Los eclipses ocurren cerca de una luna nueva (de Sol) o de una luna llena (de Luna), cuando el Sol, la "
             "Luna y la Tierra se alinean casi exactamente. En astrología marcan puntos de giro notables, sobre todo "
             "cuando un eclipse cae cerca de un punto importante de tu carta. Las horas del máximo están en UTC."),
    "near_note": ("Para saber si un eclipse toca tu propia carta, hace falta compararlo con las posiciones de tu "
                  "carta natal: el grado del eclipse frente a tus planetas y ángulos."),
    "faq": [
        ("¿Cuántos eclipses hay en {year}?",
         "{solar} de Sol y {lunar} de Luna, {total} en total."),
        ("¿Podré ver el eclipse?",
         "Esta página reúne todos los eclipses en la Tierra. Un eclipse de Luna se ve desde cualquier lugar donde "
         "la Luna esté sobre el horizonte en ese momento. Un eclipse de Sol solo se ve desde la franja por donde "
         "pasa la sombra de la Luna, así que quizá no se vea donde vives."),
    ],
}
ECLIPSE_TYPE = {
    ("solar", "total"): "eclipse total de Sol", ("solar", "annular"): "eclipse anular de Sol",
    ("solar", "partial"): "eclipse parcial de Sol",
    ("solar", "annular-total"): "eclipse híbrido de Sol",
    ("lunar", "total"): "eclipse total de Luna", ("lunar", "partial"): "eclipse parcial de Luna",
    ("lunar", "penumbral"): "eclipse penumbral de Luna",
}
ECLIPSE_LINE = "{date}, {time} UTC · {deg}° de {sign}"
ECLIPSE_SUN = "Sol"
ECLIPSE_MOON = "Luna"
ECLIPSE_EARTH = "Tierra"
ECLIPSE_FIG = {
    "solar": "Diagrama, sin escala: la Luna está entre el Sol y la Tierra, y su sombra cae sobre la Tierra.",
    "lunar": ("Diagrama, sin escala: la Tierra está entre el Sol y la Luna, y la Luna entra en la sombra de la "
              "Tierra."),
}
ECLIPSE_FIG_KIND = {
    ("solar", "total"): "La sombra completa de la Luna llega a la Tierra.",
    ("solar", "annular"): ("La sombra completa de la Luna no alcanza la Tierra y queda un anillo de Sol alrededor de "
                           "la Luna."),
    ("solar", "annular-total"): ("La sombra completa de la Luna apenas alcanza la Tierra: en algunos lugares es "
                                 "total y en otros, anular."),
    ("solar", "partial"): "La sombra completa de la Luna no toca la Tierra; solo cae sobre ella la sombra parcial.",
    ("lunar", "total"): "La Luna está por completo dentro de la sombra completa de la Tierra.",
    ("lunar", "partial"): "La Luna está en parte dentro de la sombra completa de la Tierra.",
    ("lunar", "penumbral"): "La Luna pasa solo por la sombra parcial de la Tierra.",
}

# ---------- Головна ----------
# Доки застосунку іспанською немає (етап 3), головна — про калькулятори й календарі, без обіцянки тлумачення карти.
INDEX = {
    "title": f"Calculadoras astrológicas gratis y calendario lunar — {SITE_NAME}",
    "h1": "Tu cielo, explicado con claridad",
    "description": ("Calculadoras gratis de signo zodiacal, signo lunar, ascendente, Venus y Marte, y calendarios: "
                    "fase lunar de hoy, luna llena, Mercurio retrógrado y eclipses."),
    "lead": ("El cielo en el momento de tu nacimiento tenía un dibujo propio. "
             f"Con las calculadoras de {SITE_NAME} puedes descubrir dónde estaban el Sol, la Luna y los planetas "
             "cuando naciste, y qué dice cada posición sobre tus fortalezas y sobre cómo apoyarte en ellas."),
    "calcs_title": "Calculadoras gratis",
    "cals_title": "Calendarios",
    "card_more": "Abrir",
}
CARD_BLURB = {
    "es/calculadora-signo-zodiacal": "Tu signo exacto, aunque hayas nacido en una cúspide.",
    "es/calculadora-signo-lunar": ("El signo de tus emociones. Muestra las dos opciones si la Luna cambió de signo "
                                   "ese día."),
    "es/calculadora-mercurio": "Cómo piensas, hablas y aprendes.",
    "es/calculadora-venus": "Cómo amas y qué te da placer.",
    "es/calculadora-marte": "Cómo actúas y vas por lo que quieres.",
    "es/calculadora-jupiter": "Dónde creces y dónde te encuentra la suerte.",
    "es/calculadora-saturno": "Tu camino hacia la madurez y una base sólida.",
    "es/calculadora-nodo-norte": "Nodo Norte y Nodo Sur: tu dirección de crecimiento.",
    "es/calculadora-quiron": "Tu punto sensible y la fuerza que crece de él.",
    "es/calculadora-lilith": "La Luna Negra: lo que tiendes a mantener oculto.",
    "es/calculadora-ascendente": ASC["card"],
    "es/calculadora-medio-cielo": MC["card"],
    "es/calculadora-descendente": DSC["card"],
    "es/fase-lunar-hoy": "La fase y el signo de la Luna ahora mismo.",
    "es/luna-llena-luna-nueva": "Las próximas fechas, sus signos y qué significan.",
    "es/calendario-lunar": "Fases y signos de la Luna para cada día del año.",
    "es/mercurio-retrogrado": "Fechas exactas y la sombra.",
    "es/planetas-retrogrados": "Todos los planetas, de Mercurio a Plutón.",
    "es/eclipses": "Los eclipses de Sol y de Luna del año.",
}
NOT_FOUND = {"title": "Página no encontrada", "text": "Esta página no existe. Empieza desde el inicio:"}

# ======================================================================================
# Те, що українська версія бере з інших модулів (glyphs, interpret, texts_transits, retro, sky_today, texts_points)
# ======================================================================================
SIGN_NOM = {"Ari": "Aries", "Tau": "Tauro", "Gem": "Géminis", "Can": "Cáncer", "Leo": "Leo", "Vir": "Virgo",
            "Lib": "Libra", "Sco": "Escorpio", "Sag": "Sagitario", "Cap": "Capricornio", "Aqu": "Acuario",
            "Pis": "Piscis"}
SIGN_GEN = SIGN_NOM                  # «12° de Leo»: «de» стоїть у шаблонах (SYZYGY["line"], ECLIPSE_LINE)
SIGN_LOC = {k: f"en {v}" for k, v in SIGN_NOM.items()}


def day_text(d, base_year=None):
    """«5 de marzo» (el mismo año que el título de la página) o «5 de marzo de 2027»."""
    text = f"{d.day} de {MONTHS_LOW[d.month - 1]}"
    return text if base_year == d.year else f"{text} de {d.year}"


def number(x):
    return str(x).replace(".", ",")


def _num(x):
    return f"{x:g}".replace(".", ",")


def span_words(days):
    """Duración para «entre {min} y {max}»: «2 semanas», «1,5 meses», «7 meses», «2,5 años», «8 años»."""
    if days >= 730:
        years = round(days / 365.25 * 2) / 2
        return f"{_num(years)} años"
    if days < 56:
        weeks = max(1, round(days / 7))
        return f"{weeks} semana" + ("" if weeks == 1 else "s")
    months = round(days / 30.44 * 2) / 2
    return f"{_num(months)} mes" + ("" if months == 1 else "es")


def years_words(years):
    value = round(years, 1)
    return f"{_num(value)} año" + ("" if value == 1 else "s")


def duration(days):
    """Duración de la retrogradación: «3 semanas», «2,5 meses», «5 meses» (como retro.duration)."""
    if days < 45:
        n = max(1, round(days / 7))
        return f"{n} semana" + ("" if n == 1 else "s")
    half = round(days / 30.44 * 2) / 2
    return f"{_num(half)} mes" + ("" if half == 1 else "es")


def periods_text(n):
    return f"{n} periodo" + ("" if n == 1 else "s")


# Фази Місяця (порядок — як sky_today.PHASES: кожні 45° від молодика)
PHASES = ["Luna nueva", "Luna creciente", "Cuarto creciente", "Gibosa creciente", "Luna llena", "Gibosa menguante",
          "Cuarto menguante", "Luna menguante"]
PHASE_MOOD = [
    "Un tiempo para intenciones tranquilas: bueno para planear algo nuevo sin apuro por mostrarlo.",
    "Lo que planeaste empieza a asomar. Un buen momento para un primer paso pequeño.",
    "Un tiempo de decisiones y acción: los obstáculos muestran qué hay que ajustar.",
    "Las cosas toman fuerza. Bueno para pulir y cuidar los detalles.",
    "Todo está a la vista: resultados, sentimientos, relaciones. Momento de notar qué salió bien.",
    "Un tiempo para compartir: experiencia, lo que hiciste, gratitud.",
    "Un tiempo para revisar: qué conservar y qué soltar.",
    "Un tiempo para descansar y hacer balance antes de que empiece un nuevo ciclo.",
]
MOON_MOOD = {
    "Ari": "más impulso e impaciencia; bueno para empezar cosas.",
    "Tau": "ganas de calma, de buena comida y de lo que da seguridad.",
    "Gem": "los pensamientos y las conversaciones van más rápido; todo lo nuevo interesa.",
    "Can": "atraen el hogar y la gente querida; los sentimientos se vuelven más finos.",
    "Leo": "ganas de calidez, de juego y de atención.",
    "Vir": "bueno para ordenar y ocuparse de los detalles.",
    "Lib": "importan más la armonía, la belleza y los acuerdos.",
    "Sco": "los sentimientos van más hondo; atraen la verdad y los ratos a solas.",
    "Sag": "ganas de espacio, de sentido y de viajes.",
    "Cap": "bueno para planear y hacer trabajo serio.",
    "Aqu": "atraen las amistades, las ideas y lo poco común.",
    "Pis": "más ensoñación y sensibilidad; bueno para crear y descansar.",
}

# Ретроградність (як texts_retro, лише те, що показує сайт)
RETRO_NAME = {"Mercury": "Mercurio", "Venus": "Venus", "Mars": "Marte", "Jupiter": "Júpiter", "Saturn": "Saturno",
              "Uranus": "Urano", "Neptune": "Neptuno", "Pluto": "Plutón"}
RETRO_ADJ = {}                      # «Venus retrógrado» — як прийнято в іспаномовній астрології, без роду
RETRO_FREQ = {
    "Mercury": "Ocurre tres o cuatro veces al año; esta vez dura {dur}.",
    "Venus": "Ocurre más o menos cada año y medio; esta vez dura {dur}.",
    "Mars": ("Ocurre más o menos cada dos años; esta vez dura {dur}. Por eso se siente más como un acontecimiento "
             "que las retrogradaciones anuales de Júpiter y Saturno."),
    "Jupiter": "Se vuelve retrógrado cada año; esta vez dura {dur}, así que es más un fondo que un acontecimiento.",
    "Saturn": "Se vuelve retrógrado cada año; esta vez dura {dur}, así que es más un fondo que un acontecimiento.",
    "Uranus": ("Se vuelve retrógrado cada año; esta vez dura {dur}. Es un fondo largo que rara vez se nota en el día "
               "a día."),
    "Neptune": ("Se vuelve retrógrado cada año; esta vez dura {dur}. Es un fondo tranquilo, que se siente más en el "
                "ánimo que en los hechos."),
    "Pluto": ("Se vuelve retrógrado cada año; esta vez dura {dur}. Los cambios de este fondo se notan a lo largo de "
              "meses, no de días."),
}
RETRO_GOOD = {
    "Mercury": ("releer y corregir lo que escribiste, retomar conversaciones aplazadas, reencontrarte con viejos "
                "conocidos."),
    "Venus": "repensar lo que de verdad valoras en las relaciones y en tus gastos, volver a viejas pasiones.",
    "Mars": "terminar lo que empezaste, recuperar fuerzas y mirar a dónde se va realmente tu energía.",
    "Jupiter": "completar los estudios o planes que ya tienes y comprobar que la meta sigue siendo tuya.",
    "Saturn": "ponerte al día con obligaciones aplazadas, revisar tu horario y tus límites.",
    "Uranus": "volver a una vieja idea de cambio y pulirla con calma.",
    "Neptune": "descansar, crear y mirar con honestidad lo que no querías ver.",
    "Pluto": "soltar lo que ya cumplió su ciclo y trabajar con viejos miedos.",
}
RETRO_CAREFUL = {
    "Mercury": "firmar algo importante sin revisarlo dos veces. Deja tiempo extra para viajes y mensajes.",
    "Venus": ("los cambios drásticos de imagen y las grandes compras de belleza. Las decisiones sobre relaciones se "
              "verán más claras cuando el planeta retome su marcha directa."),
    "Mars": ("lanzar grandes proyectos nuevos y resolver discusiones a la fuerza: es mejor hablar con calma de lo que "
             "te irrita."),
    "Jupiter": "cargar con más de lo que puedes sostener.",
    "Saturn": "tomar atajos: un paso saltado volverá a recordártelo.",
    "Uranus": "romper con todo de golpe en nombre de la libertad.",
    "Neptune": "las promesas que suenan demasiado bien para ser verdad: comprueba los hechos.",
    "Pluto": "presionar y controlar a otras personas.",
}
RETRO_SHADOW_ABOUT = ("La sombra son las semanas antes y después de una retrogradación, cuando el planeta recorre el "
                      "mismo tramo del zodiaco. Antes, los temas apenas aparecen; después, es momento de llevarlos "
                      "hasta el final.")
RETRO_GOOD_LABEL = "Un buen momento para:"
RETRO_CAREFUL_LABEL = "Cuidado con:"

# ---------- Картинки прев'ю (og_image) ----------
OG_ALT_SITE = "calculadoras astrológicas con explicaciones claras"
OG_SITE_LINE = "Calculadoras y calendarios gratis, sin registro"
OG_CALC_KICKER = "Calculadora"
OG_CALC_LINE = "Descúbrelo en un minuto"
OG_BUTTON = "Calcular →"
OG_TAGLINE = "carta natal explicada"
ADS_LABEL = "Publicidad"
