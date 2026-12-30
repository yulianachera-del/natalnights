"""«Calendario de retrógrados» en español (28.12.2026): los mismos nombres que texts_retro, la misma estructura y los
mismos hechos. Lo que el sitio público ya dice en español (ritmo, «Un buen momento para:» / «Cuidado con:», la
sombra, las filas de las estaciones) se toma de texts_seo_es, así el sitio y la aplicación dicen lo mismo con las
mismas palabras. Neutral en cuanto al género de quien lee; los planetas van sin concordancia de género, como en el
sitio («Venus retrógrado»).
"""
import texts_seo_es as S

TITLE = "Calendario de retrógrados"
LEAD = ("Cuando un planeta está retrógrado, desde la Tierra parece moverse hacia atrás. Aquí están todas las "
        "retrogradaciones de los 12 meses a partir de la fecha elegida, con la sombra antes y después de cada una. "
        "También ves qué casas de tu carta tocan.")
OVERVIEW_LABEL = "Calendario de 12 meses"
DAY_LABEL = "Desde la fecha"
DAY_HELP = "El calendario muestra 12 meses a partir de este día."

NAME = dict(S.RETRO_NAME)
GEN = dict(S.RETRO_NAME)
PRONOUN = {}
RETRO_ADJ = {}

FREQ = dict(S.RETRO_FREQ)

# Lo que más se nota cerca de una estación
THEMES = {"Mercury": "las conversaciones, los trámites y los planes",
          "Venus": "las relaciones, el dinero y los gustos",
          "Mars": "la energía, los deseos y las discusiones",
          "Jupiter": "los estudios, las creencias y los grandes planes",
          "Saturn": "las obligaciones, los límites y el trabajo a largo plazo",
          "Uranus": "las ganas de cambio y de libertad",
          "Neptune": "los sueños, la inspiración y las desilusiones",
          "Pluto": "el poder, el control y los cambios profundos"}

GOOD = dict(S.RETRO_GOOD)
CAREFUL = dict(S.RETRO_CAREFUL)
SAME_ADVICE = "Lo que sale bien y lo que conviene manejar con cuidado es igual que en la retrogradación del {date}."
GOOD_LABEL = S.RETRO_GOOD_LABEL
CAREFUL_LABEL = S.RETRO_CAREFUL_LABEL

# Una estación está cerca (dentro de STATION_SOON días, o hoy)
SR_TODAY = ("Hoy {name} se vuelve retrógrado. Cerca de una estación el planeta va más lento que nunca, por eso "
            "{themes} se sienten con más fuerza.")
SR_SOON = ("El {date}, {name} se vuelve retrógrado. Cerca de una estación el planeta va más lento que nunca, por eso "
           "{themes} se sienten con más fuerza.")
SD_TODAY = ("Hoy {name} retoma su marcha directa. Cerca de una estación, lo que estaba atascado puede empezar a "
            "moverse, aunque todavía es pronto para apurarse.")
SD_SOON = ("El {date}, {name} retoma su marcha directa. Cerca de una estación, lo que estaba atascado puede empezar "
           "a moverse, aunque todavía es pronto para apurarse.")

# Casas de la carta
HOUSE_ONE = "En tu carta es la casa {h}: {topic}."
HOUSE_MANY = "En tu carta son las casas {houses}: {topics}."

# Sombra
PRE = ("La sombra previa: {name} ya recorre los grados por los que después volverá hacia atrás. Lo que aparece en "
       "estas semanas probablemente regresará, así que conviene no apurar las decisiones definitivas.")
POST = ("La sombra posterior: {name} vuelve a avanzar, aunque todavía recorre el mismo tramo. Es momento de terminar "
        "y afianzar lo que revisaste.")

# Panel lateral
NOW_HEAD = "Retrógrados ahora"
UNTIL = "{name}: hasta el {date}."
NONE_NOW = "Ahora mismo ningún planeta de Mercurio a Saturno está retrógrado."
SIDEBAR_SUB = "de Mercurio a Saturno"
MORE = ("Los demás planetas, la sombra antes y después de una retrogradación y las fechas del año están en un paso "
        "aparte: «Calendario de retrógrados».")
MORE_NO_CHART = ("Los demás planetas, la sombra antes y después de una retrogradación y las fechas del año están en "
                 "un calendario aparte. Aparece en tu recorrido cuando calculas tu carta.")
MORE_LINK = "«Calendario de retrógrados»"
NOTE = ("Los días van según la hora de tu computadora, a partir del momento exacto de la estación que calcula la "
        "biblioteca. El movimiento retrógrado es aparente: desde la Tierra parece que el planeta va hacia atrás.")

# Página
TIMELINE_TITLE = "12 meses en una sola franja"
LEGEND = [("pre", "sombra previa"), ("retro", "movimiento retrógrado"), ("post", "sombra posterior")]
TODAY_MARK = "fecha elegida"
STATIONS = "estaciones"
CYCLES_TITLE = "Cada retrogradación en detalle"
NOW_TITLE = "En la fecha elegida"
GO_HINT = "Abrir la descripción de este ciclo."
NOW_NONE = "En la fecha elegida ningún planeta está retrógrado ni en su sombra."
STATE = {"pre": "en la sombra previa (hasta el {date})", "retro": "retrógrado (hasta el {date})",
         "post": "en la sombra posterior (hasta el {date})"}
STATE_FEM = {}
CYCLE_TITLE = "{name}: {sr} — {sd}"
ROW_PRE = S.RETRO_ROW_PRE + ": {date} · {pos}"
ROW_SR = S.RETRO_ROW_SR + ": {date}, {time} · {pos}"
ROW_SD = S.RETRO_ROW_SD + ": {date}, {time} · {pos}"
ROW_POST = S.RETRO_ROW_POST + ": {date} · {pos}"
SHADOW_ABOUT = S.RETRO_SHADOW_ABOUT
PAGE_NOTE = ("Las estaciones son el momento exacto que calcula la biblioteca, según la hora de tu computadora. Las "
             "fechas de la sombra salen de las posiciones de la biblioteca al mediodía UTC, día por medio, con "
             "precisión de un día.")
PAST = "pasado"
FRAGMENT_TABLES = ["NAME", "GEN", "PRONOUN", "RETRO_ADJ", "THEMES", "GOOD", "CAREFUL", "STATE", "STATE_FEM",
                   "LEGEND"]
