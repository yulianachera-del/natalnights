"""Política de privacidad y términos de uso en español para las páginas /es/ (25.12.2026, етап 1 іспанської версії).
Зміст той самий, що в legal.py і legal_en.py (там же — що саме перевірено в коді); якщо змінюєте legal.py, змініть і
цей файл. Розділ про рекламу з'являється так само лише тоді, коли реклама справді ввімкнена (ads.enabled()).
"""
import ads
import brand
import legal
import stats

PLACEHOLDER = "⟨por completar antes del lanzamiento⟩"
OPERATOR = f"Responsable de {brand.BRAND_NAME}: {PLACEHOLDER}"
CONTACT_EMAIL = legal.CONTACT_EMAIL
HOSTING = "el proveedor de alojamiento donde funciona el sitio"
UPDATED = "25 de diciembre de 2026"
PRIVACY_UPDATED = "25 de diciembre de 2026"
ADS_UPDATED = "25 de diciembre de 2026"
MIN_AGE = legal.MIN_AGE

PRIVACY_TITLE = "Política de privacidad"
TERMS_TITLE = "Términos de uso"
PRIVACY_SLUG = "es/privacidad"
TERMS_SLUG = "es/terminos"
DESCRIPTIONS = {
    PRIVACY_TITLE: "Qué datos hacen falta para calcular una carta natal, qué se queda solo en tu navegador, cómo "
                   "borrarlo todo y quién está detrás del sitio.",
    TERMS_TITLE: "Las condiciones del sitio: cómo tomar las interpretaciones, qué tan exactos son los cálculos, los "
                 "datos de otras personas, el costo y el código abierto.",
}


def page_description(title):
    return DESCRIPTIONS[title]


def placeholders():
    return ["OPERATOR (legal_es.py)"] if PLACEHOLDER in OPERATOR else []


def contact_md():
    return f"**Contacto.** {OPERATOR}. Correo: {CONTACT_EMAIL}."


def ads_md():
    return """**Publicidad**

El sitio es gratuito y se financia con anuncios de Google AdSense. Aparecen solo en las páginas de calculadoras,
calendarios y biblioteca. No hay anuncios donde construyes y lees tu propia carta.

- En las páginas con anuncios, Google y sus socios usan cookies y tecnologías similares para mostrar anuncios
  (incluidos anuncios basados en tus visitas a este y a otros sitios), contar impresiones y prevenir fraudes. Para
  eso reciben tu dirección IP, datos de tu navegador y la dirección de la página.
- Las fechas, horas y ciudades que escribes en las calculadoras las procesa tu navegador. No se envían a ningún
  lado: ni a nosotros ni a los servicios de publicidad.
- Si nos visitas desde la Unión Europea, el Reino Unido o Suiza, el sitio primero te pide permiso para estas
  cookies. Puedes cambiar tu elección en cualquier momento en la configuración de privacidad que muestra el sitio.
- Puedes desactivar los anuncios personalizados en la [configuración de anuncios de Google](https://adssettings.google.com).
  Cómo usa Google los datos de los sitios que muestran sus anuncios se explica [aquí](https://policies.google.com/technologies/partner-sites)."""


def stats_md():
    """La sección «Estadísticas de visitas»: solo cuando están activadas (stats.enabled())."""
    return f"""**Estadísticas de visitas**

Para saber qué páginas del sitio se leen más, usamos {stats.NAME}, una herramienta de estadísticas que no rastrea a
las personas. No instala cookies, no guarda direcciones IP y no crea perfiles de visitantes. Solo registra que se
abrió una página: su dirección, el número de visitas, el país aproximado, el tipo de dispositivo y de navegador, y el
sitio desde el que llegaste. Las cifras generales solo las vemos nosotros. Las estadísticas cubren las páginas del
sitio, no la aplicación de la carta: los datos que escribes ahí nunca se le envían."""


def privacy_md():
    with_ads = ads.enabled()
    with_stats = stats.enabled()
    updated = PRIVACY_UPDATED
    no_stats = "" if with_stats else " El sitio no lleva estadísticas de visitas."
    if with_ads:
        no_third = ("No vendemos tus datos ni los compartimos con nadie." + no_stats + " Aquí no hay inteligencia "
                    "artificial, y las fuentes tipográficas se cargan desde el propio sitio. Sobre los anuncios en las "
                    "páginas de calculadoras y biblioteca, mira «Publicidad» más abajo.")
        only_this = ("El sitio no guarda nada más ahí. Las cookies de anuncios en las páginas de calculadoras y "
                     "biblioteca las instala Google: mira «Publicidad».")
    else:
        no_third = ("No vendemos tus datos ni los compartimos con nadie." + no_stats + " Aquí no hay anuncios, ni "
                    "cookies de rastreo, ni inteligencia artificial, y las fuentes tipográficas se cargan desde el "
                    "propio sitio y no desde servicios de terceros.")
        only_this = "El sitio no guarda nada más ahí."
    stats_part = f"\n\n{stats_md()}" if with_stats else ""
    ads_part = f"\n\n{ads_md()}" if with_ads else ""
    calc_part = "" if with_ads else ("- Las calculadoras de estas páginas funcionan por completo en tu navegador: las "
                                     "fechas, horas y ciudades que escribes ahí no se envían a ningún lado.\n")
    return f"""Última actualización: {updated}.

En resumen: tus datos de nacimiento solo se necesitan para calcular tu carta. El servidor no los guarda en disco,
tus cartas viven en tu navegador, y solo tú decides cuándo borrarlas.

**Quién está detrás del sitio**

{OPERATOR}. Si tienes preguntas sobre tus datos, escribe a {CONTACT_EMAIL}.

**Qué escribes**

- Tu fecha, hora y lugar de nacimiento (o coordenadas). El nombre es opcional: puedes dejarlo como «Sin nombre».
- Para la compatibilidad, los mismos datos de otra persona.
- Tu configuración del sitio y tus «Favoritos».

El sitio nunca pide una cuenta, una contraseña, un correo electrónico ni un número de teléfono.

**Qué pasa con estos datos**

- Para calcular una carta, los tránsitos o una revolución solar, tus datos llegan al servidor por un momento. Hace
  todo el trabajo en memoria y no escribe nada en disco. Cuando cierras la pestaña, el servidor los recuerda unos
  minutos más (por si la conexión se cortó por accidente) y después lo borra todo.
- Para que el sitio funcione rápido, el servidor guarda en memoria los últimos cálculos de tránsitos, revolución
  solar y año, sin nombres: solo el momento y el lugar de nacimiento. Los cálculos nuevos desplazan a los viejos, y
  un reinicio del servidor borra la memoria por completo.
- Un PDF o una imagen de la carta se crea en el servidor como archivo temporal y se borra en cuanto te llega.
- Tus cartas, cálculos, «Favoritos» y configuración se guardan en tu navegador (localStorage) en este dispositivo.
  No se ven en otros dispositivos ni en otros navegadores.
{calc_part}- {no_third}

**Registros técnicos**

{HOSTING[0].upper() + HOSTING[1:]} puede registrar automáticamente datos técnicos de las solicitudes (dirección IP,
hora, tipo de navegador) para proteger el sitio de ataques y encontrar las causas de los errores. Tus datos de
nacimiento no están en esos registros.

**Qué recuerda el sitio en tu navegador**

Cuando construyes una carta, haces un cálculo, cambias una configuración o agregas algo a «Favoritos», tu navegador lo
recuerda, para que todo siga ahí la próxima vez. {only_this} El sitio también funciona en modo de navegación privada:
simplemente lo olvida todo al cerrar la pestaña.

**Cómo borrar tus datos**

- Una carta o todas a la vez: en Configuración («Cartas guardadas», «Cálculos guardados»).
- Absolutamente todo: borra los datos de este sitio en la configuración de tu navegador.

En el servidor no hay nada que borrar: tus datos no están ahí.{stats_part}{ads_part}

**Tus datos están en tus manos**

Todo lo que escribes se guarda solo en tu navegador, así que puedes ver, cambiar o borrar tus cartas directamente en
el sitio. No tienes que dar un nombre, o puedes inventar uno: no cambia el cálculo. Si algo no queda claro o quieres
preguntar algo, escribe a {CONTACT_EMAIL}.

**Edad**

El sitio está pensado para personas de {MIN_AGE} años en adelante.

**Si algo cambia**

Si alguna vez el sitio empieza a manejar los datos de otra manera (por ejemplo, si aparecen pagos o cuentas),
actualizaremos esta página y la fecha de arriba antes de que los cambios entren en vigor.
"""


def terms_md():
    paid = (" Sus costos se cubren con anuncios en las páginas de calculadoras, calendarios y biblioteca."
            if ads.enabled() else "")
    return f"""Última actualización: {UPDATED}.

**Qué es este sitio**

{brand.BRAND_NAME} calcula posiciones astrológicas a partir de una fecha, hora y lugar de nacimiento y las describe
con textos propios en el espíritu de la astrología psicológica. Es un lugar para mirarte con más atención y
reflexionar un poco.

**Cómo tomarlo**

La astrología no es una ciencia, y estas interpretaciones no son un pronóstico de tu destino: son una invitación a
hacer una pausa y mirarte con más atención. Toma lo que resuene contigo y deja tranquilamente de lado el resto. Las
decisiones sobre tu salud, tu dinero, tu trabajo o tus relaciones siguen siendo tuyas, y para las preguntas difíciles
es mejor apoyarte en un profesional. Y si ahora las cosas están difíciles, no lo enfrentes a solas: habla con alguien
cercano o con un terapeuta.

**Exactitud**

Las posiciones de los planetas y las casas las calcula la biblioteca Kerykeion, basada en Swiss Ephemeris, la misma
que usan astrólogos de todo el mundo. El resultado depende sobre todo de la hora de nacimiento: unos minutos pueden
cambiar el ascendente y las casas, así que, si tu hora es aproximada, toma esas partes con más ligereza. Revisamos
con cuidado los cálculos de la biblioteca, pero aun así pueden aparecer imprecisiones ocasionales: si algo te parece
raro, avísanos.

**Datos de otras personas**

Puedes consultar la carta de alguien cercano, por compatibilidad o por curiosidad. Lo mejor es que esa persona esté
de acuerdo; si tienes dudas, puedes inventar un nombre o no ponerlo: el cálculo solo necesita fecha, hora y lugar
de nacimiento. Estos datos se quedan solo en tu navegador en cualquier caso.

**Costo**

El sitio es gratuito: todas las secciones están abiertas para todas las personas.{paid} Si alguna vez aparecen
secciones de pago, diremos qué contienen y cuánto cuestan.

**Código abierto**

El código y los textos del sitio están abiertos para todos bajo la licencia GNU AGPL-3.0: puedes estudiarlos, usarlos
y modificarlos en los términos de esa licencia.

**Hablemos con honestidad de los límites**

El sitio se ofrece «tal cual». Lo hacemos con cariño y trabajamos para que funcione bien, pero a veces algo puede
fallar o el sitio puede no estar disponible por un rato. Las interpretaciones son solo material para pensar, así que
las decisiones que tomes siguen siendo tuyas, y no podemos hacernos responsables de ellas (en la medida en que la ley
lo permita).

**Ley aplicable**

El sitio se gestiona desde Ucrania, así que estos términos se rigen por las leyes de Ucrania.

{contact_md()}
"""
