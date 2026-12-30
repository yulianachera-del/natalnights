"""«Pronósticos» en español (28.12.2026, etapa 5, parte 10): las mismas claves que texts_forecasts.py y
texts_forecasts_en.py. El paso «Por dónde empezar» enumera los seis pronósticos con una línea sobre la pregunta que
responde cada uno; los nombres de los pasos son los de la ruta en español."""
import texts_month_es as TMS
import texts_year_es as TYS

TITLE = "Pronósticos"
OVERVIEW = "Por dónde empezar"
LEAD = ("Seis maneras de mirar hacia adelante. Todas calculan el cielo para tu carta, pero cada una responde a una "
        "pregunta distinta.")
START = (f"Si es tu primera visita, empieza por «{TMS.TITLE}»: los próximos 30 días, uno por uno. «{TYS.TITLE}» te da "
         "el panorama del año. Los demás pronósticos completan estos dos cuando quieras ir más a fondo.")
START_KIND = "month"
PICK_LABEL = "Pronóstico"
PICK_HINT = "Elige un pronóstico"
PICK_HELP = "Elige un pronóstico: se abrirá su primer paso, y sus partes aparecerán debajo."
OPEN = "Abrir"

TAGLINE = {
    "transits": "qué influencias largas de los planetas lentos actúan ahora, y cuándo son más fuertes",
    "month": "qué traen los próximos 30 días, uno por uno",
    "retro": "cuándo los planetas están retrógrados, y qué conviene revisar antes que empezar en esos días",
    "solar": "el tono del año, de un cumpleaños al siguiente",
    "year": "lo principal de cada mes del año, en breve y sin detalles de más",
    "progressions": "cómo cambian despacio tus sentimientos y necesidades a lo largo de los años",
}
LOCKED = "en el informe completo"
NO_TIME = "no disponible sin la hora de nacimiento"

FRAGMENT_TABLES = ("TITLE", "OVERVIEW", "PICK_LABEL", "PICK_HINT", "OPEN", "TAGLINE", "LOCKED", "NO_TIME")

TOC_LABEL = "En este paso"
ORDER = ["month", "transits", "retro", "solar", "year", "progressions"]     # como en la ruta en español
