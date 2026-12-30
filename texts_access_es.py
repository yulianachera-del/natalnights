"""Textos en español de la versión gratuita (28.12.2026, etapa 5, parte 7): las tarjetas de candado y lo que añade el
informe completo. La app sigue escribiendo texts_access (en ucraniano); i18n traduce estas frases al mostrarlas y en el
PDF en español, como hace con texts_app_es.UI. Claves — las propias frases ucranianas; {n} — el número de lecturas
ocultas (el texto en español no lo repite, como en inglés: el plural ucraniano no sirve para el español).
"""
import texts_access as T

_PERIODS = ("El informe completo explica qué significa para ti cada uno de estos periodos y qué hacer con él, con "
            "pasos prácticos.")
_ASPECTS = "El informe completo explica qué significa para ti cada uno de estos aspectos y qué hacer con él, con consejos."

UI = {
    T.TRANSITS_TEASER: ("Puedes ver qué planetas tocan tu carta y cuándo: los gráficos del año, las fechas y los días "
                        "exactos. Qué significa cada periodo, con consejos para aprovecharlo, está en el informe "
                        "completo. El primer aspecto de «El cielo en la fecha elegida» está abierto entero como "
                        "ejemplo."),
    T.LOCK_TAB["transits"][0]: "Tránsitos: la lectura completa",
    T.LOCK_TAB["transits"][1]: ("Lo que el cielo trae a tu carta en la fecha elegida y en los próximos 12 meses: qué "
                                "significa cada periodo, qué casa toca, el ritmo de los pasos y pasos prácticos."),
    T.LOCK_TAB["solar"][0]: "Revolución solar: en el informe completo",
    T.LOCK_TAB["solar"][1]: ("La carta de tu año, de un cumpleaños al siguiente: el tono del año, las áreas "
                             "principales, el foco emocional y cómo se vincula el año con tu carta natal."),
    T.LOCK_TAB["synastry"][0]: "Compatibilidad: en el informe completo",
    T.LOCK_TAB["synastry"][1]: ("Dos cartas lado a lado: la fuerza del vínculo, cómo se complementan, los vínculos "
                                "entre los planetas, las casas de cada carta en la otra y el compuesto, la carta de la "
                                "pareja como un todo."),
    T.MINOR_TEASER: "Puedes ver qué quintiles y semisextiles hay en tu carta.",
    T.FREE_PDF_TITLE: "Qué añade el informe completo",
    T.FREE_PDF_TEXT: ("La lectura de tu carta en este informe está casi completa. El informe completo añade qué "
                      "significan tus quintiles y semisextiles, los tránsitos, la revolución solar y la "
                      "compatibilidad con otra persona."),
}
for _word in ("тлумачення", "тлумачень"):
    UI[T.LOCK_TRANSITS_MORE.replace("{n}", "{n} " + _word)] = _PERIODS
    UI[T.LOCK_MINOR.replace("{n}", "{n} " + _word)] = _ASPECTS
