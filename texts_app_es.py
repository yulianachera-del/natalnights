"""Інтерфейс застосунку іспанською (етап 3 іспанської версії, 26.12.2026).

UI — {український рядок, який показує застосунок: іспанською}; i18n.py перекладає на межі показу, як і
texts_app_en.UI. Ключі — з тих самих констант джерела, що й в англійському словнику (тож ключ іде за українським
текстом, коли той змінюється), або шаблони з {назва} ({n}, {day}, {year}… — лише числа). Тут лише те, що
застосунок показує іспанською на етапі 3: назви, шапка й меню, «Небо сьогодні», форма, налаштування, ліва панель,
кроки тлумачення з «Бібліотеки», коло й таблиці, довідка. Чого іспанською ще немає (прогнози, сумісність, PDF,
«Не знаю часу», пошук, словник), app.py ховає (ES).
Голос: нейтральна латиноамериканська іспанська, «tú», лапки «…»; про людину без родових прикметників.
"""
import brand
import cards
import chart_style
import interpret
import natal_core as nc
import site_menu
import sky_panel
import share_card
import sky_today
import texts_access as TA
import texts_core as TC
import texts_library_es as L
import texts_notime as TN
import texts_minor
import texts_search as TSE
import texts_forecasts as TF
import why as W
import wheel_map

UI = {}


def add(pairs):
    for uk, es in pairs.items():
        UI[uk] = es


# --- назви: планети, знаки, фази, дні тижня, місяці ----------------------------------------------------------

SIGN_UK = {"Ari": "Овен", "Tau": "Телець", "Gem": "Близнюки", "Can": "Рак", "Leo": "Лев", "Vir": "Діва",
           "Lib": "Терези", "Sco": "Скорпіон", "Sag": "Стрілець", "Cap": "Козеріг", "Aqu": "Водолій", "Pis": "Риби"}
PLANETS = {"sun": "Sol", "moon": "Luna", "mercury": "Mercurio", "venus": "Venus", "mars": "Marte",
           "jupiter": "Júpiter", "saturn": "Saturno", "uranus": "Urano", "neptune": "Neptuno", "pluto": "Plutón",
           "mean_north_lunar_node": "Nodo Norte", "chiron": "Quirón", "mean_lilith": "Lilith"}
for _k, _uk in interpret._NAMES.items():
    UI[_uk] = PLANETS[_k]
for _k, _uk in SIGN_UK.items():
    UI[_uk] = L.SIGN_NAME[_k]
for _k, _loc in interpret.SIGN_LOC.items():
    UI[_loc] = "en " + L.SIGN_NAME[_k]
    UI[_loc[0].upper() + _loc[1:]] = "En " + L.SIGN_NAME[_k]
add({"Асцендент": "Ascendente", "Десцендент": "Descendente", "Південний вузол": "Nodo Sur",
     "асцендент": "Ascendente", "ретроградний": "retrógrado", "ретроградна": "retrógrada"})

PHASES_ES = ["Luna nueva", "Luna creciente", "Cuarto creciente", "Gibosa creciente", "Luna llena",
             "Gibosa menguante", "Cuarto menguante", "Luna menguante"]
PHASE_MOOD_ES = [
    "Un tiempo para intenciones tranquilas: buen momento para planear algo nuevo sin prisa por mostrarlo.",
    "Lo que planeaste empieza a abrirse paso. Ayuda dar un primer paso pequeño.",
    "Un tiempo de decisiones y acción: los obstáculos muestran qué hay que ajustar.",
    "Las cosas ganan fuerza. Buen momento para pulir y terminar.",
    "Todo está a la vista: resultados, sentimientos, relaciones. Un tiempo para notar lo que salió bien.",
    "Un tiempo para compartir: experiencia, lo que hiciste, gratitud.",
    "Un tiempo para revisar: qué conservar y qué soltar.",
    "Un tiempo para descansar y hacer balance antes de un nuevo ciclo.",
]
for _uk, _es in zip(sky_today.PHASES, PHASES_ES):
    UI[_uk] = _es
for _uk, _es in zip(sky_today.PHASE_MOOD, PHASE_MOOD_ES):
    UI[_uk] = _es
MOON_MOOD_ES = {
    "Ari": "más fuego e impaciencia; buen día para empezar cosas.",
    "Tau": "apetece calma, buena comida y cosas en las que confiar.",
    "Gem": "los pensamientos y las conversaciones van más rápido; todo lo nuevo interesa.",
    "Can": "tira la casa y la gente propia; los sentimientos están más a flor de piel.",
    "Leo": "apetece calidez, juego y atención.",
    "Vir": "buen día para ordenar y ocuparse de los detalles.",
    "Lib": "importan la armonía, la belleza y los acuerdos.",
    "Sco": "los sentimientos van más hondo; atraen la verdad y el tiempo a solas.",
    "Sag": "apetece espacio, sentido y viajes.",
    "Cap": "buen día para planificar y hacer trabajo serio.",
    "Aqu": "atraen los amigos, las ideas y lo poco común.",
    "Pis": "más ensoñación y sensibilidad; bueno para crear y descansar.",
}
for _k, _uk in sky_today.MOON_MOOD.items():
    UI[_uk] = MOON_MOOD_ES[_k]
for _uk, _es in zip(sky_panel.WEEKDAYS, ["lunes", "martes", "miércoles", "jueves", "viernes", "sábado", "domingo"]):
    UI[_uk] = _es
MONTHS_GEN = ["січня", "лютого", "березня", "квітня", "травня", "червня", "липня", "серпня", "вересня", "жовтня",
              "листопада", "грудня"]
MONTHS_ES = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre",
             "noviembre", "diciembre"]
for _uk, _es in zip(MONTHS_GEN, MONTHS_ES):
    UI["{day} " + _uk] = "{day} de " + _es
    UI["{day} " + _uk + " {year}"] = "{day} de " + _es + " de {year}"
    UI["{day} " + _uk + " {year} р."] = "{day} de " + _es + " de {year}"

THOUGHTS_ES = [
    "Una carta natal no es una sentencia, sino un mapa: muestra el terreno, y el camino lo eliges tú.",
    "Cada planeta de tu carta es parte de ti, y ninguno sobra: hasta el más difícil se vuelve un apoyo con el tiempo.",
    "Un aspecto tenso no es una avería, sino un motor: ahí se junta la fuerza para crecer.",
    "Cada mes la Luna recorre todos los signos, y los estados de ánimo tienen el mismo derecho a cambiar.",
    "Ayuda notar qué te llena y qué te agota: ese es el horóscopo diario más preciso.",
    "Un periodo retrógrado no es un tiempo para el miedo, sino para volver a lo que quedó pendiente.",
    "Saturno recuerda: lo que se construye despacio dura mucho tiempo.",
    "Júpiter recuerda: la generosidad contigo también es una forma de sabiduría.",
    "Una casa vacía en la carta no significa vacío en la vida: allí simplemente hay más calma.",
    "La Luna nueva es buena para intenciones tranquilas, y la Luna llena, para notar lo que ya creció.",
    "El Ascendente es la puerta por la que sales al mundo; detrás hay muchas más habitaciones.",
    "Un elemento escaso en tu carta no es un defecto, sino un lugar que vale la pena visitar de vez en cuando.",
    "Venus habla de lo que valoramos; nota hacia dónde van tu atención y tu ternura.",
    "Marte no es solo enojo, también un «quiero» honesto. Le va bien cuando puede moverse.",
    "Mercurio recuerda: las palabras pesan, y la pausa antes de ellas también es una palabra.",
    "Quirón muestra una herida que puede sanar a otros cuando se la cuida.",
    "Neptuno desdibuja los límites, así que conviene tener algo sólido junto al sueño.",
    "Urano trae lo inesperado para hacer sitio a lo que está vivo.",
    "Plutón habla de cambios profundos: lo que sueltas libera fuerza.",
    "El Sol no se compara con otras estrellas: simplemente brilla.",
    "Los tránsitos son como el clima: no lo eliges, pero puedes vestirte según la estación.",
    "La mejor lectura es aquella en la que te reconoces y sientes apoyo.",
    "Una oposición en la carta son dos orillas de un mismo río; el puente entre ellas se construye con los años.",
    "Un trígono trae una facilidad que vale la pena notar en vez de darla por sentada.",
    "Cada fase de la Luna pasa, y también pasa cada día difícil.",
    "La carta natal es una, pero sus lecturas son incontables: con los años ves en ella algo nuevo.",
    "Agradece tus fortalezas con el mismo cuidado con el que trabajas tus áreas de crecimiento.",
    "El cielo es distinto cada día, y tu carta es un punto de referencia constante.",
    "Los planetas lentos se mueven durante años: los grandes cambios no tienen que ocurrir en un solo día.",
    "La astrología es un lenguaje de símbolos, no una ciencia; su valor está en lo que te ayuda a notar.",
    "El descanso también es parte del ciclo: hasta el Sol se pone cada tarde.",
]
for _uk, _es in zip(sky_today.THOUGHTS, THOUGHTS_ES):
    UI[_uk] = _es

HOUSE_TOPIC_ES = {
    1: "tú, tu cuerpo y la impresión que causas", 2: "el dinero, los bienes y la valía personal",
    3: "las conversaciones, los estudios y la gente cercana", 4: "el hogar, la familia y las raíces",
    5: "la creatividad, el amor y la alegría", 6: "el trabajo, la rutina diaria y la salud",
    7: "la pareja y las relaciones cercanas", 8: "los recursos compartidos, la confianza y los cambios profundos",
    9: "la visión del mundo, el estudio, los viajes y la búsqueda de sentido", 10: "la vocación, la carrera y la reputación",
    11: "los amigos, las comunidades y los planes de futuro", 12: "el descanso, la soledad y el mundo interior",
}
for _n, _uk in sky_today.HOUSE_TOPIC.items():
    UI[_uk] = HOUSE_TOPIC_ES[_n]

for _n in range(1, 13):
    UI[f"{_n}-й дім"] = f"casa {_n}"
    UI[f"ваш {_n}-й дім"] = f"tu casa {_n}"

# --- назва, шапка, меню ---------------------------------------------------------------------------------------

add({
    brand.BRAND_TAGLINE: "tu carta natal, explicada",
    f"{brand.BRAND_NAME} — {brand.BRAND_TAGLINE}": f"{brand.BRAND_NAME} — tu carta natal, explicada",
    brand.HERO_TITLE: "El cielo en el momento en que naciste",
    brand.HOME_BUTTON: "Inicio",
    "На головну сторінку": "A la página de inicio",
    "на головну сторінку": "a la página de inicio",
    "Тема сайту": "Tema del sitio",
    "Світла тема": "Tema claro",
    "Темна тема": "Tema oscuro",
    "Світла": "Claro",
    "Темна": "Oscuro",
    "Меню": "Menú",
    site_menu.BUTTON_HINT: "Menú del sitio: ajustes y ayuda",
    "Меню сайту": "Menú del sitio",
    site_menu.CLOSE_HINT: "Cerrar el menú",
    site_menu.SECTION_PAGES: "Secciones",
    site_menu.SEARCH_LABEL: "Buscar en la lectura",
    site_menu.SEARCH_OFF_HINT: "La búsqueda aparecerá cuando hayas creado tu carta.",
    site_menu.GLOSSARY_LABEL: "Glosario",
    "Словник термінів: пояснення слів із тлумачення.": "Glosario: qué significan las palabras de la lectura.",
    site_menu.SETTINGS_LABEL: "Ajustes",
    "Система домів, колесо карти, читання, збережені карти.": "Sistema de casas, rueda de la carta, lectura, "
                                                             "cartas guardadas.",
    site_menu.ABOUT_LABEL: "Acerca del sitio y ayuda",
    "Що це за сайт, де що на сторінці, як читати тлумачення, де зберігаються дані.":
        "Qué es este sitio, dónde está cada cosa en la página, cómo leer la interpretación y dónde se guardan "
        "tus datos.",
    site_menu.ABOUT_TITLE: f"Acerca de {brand.BRAND_NAME}",
    "Конфіденційність": "Privacidad",
    "Які дані вводите, де вони зберігаються й як їх видалити.":
        "Qué datos introduces, dónde se guardan y cómo borrarlos.",
    "Умови користування": "Términos de uso",
    "Що це за сайт, чого він не замінює, точність, відповідальність.":
        "Qué es este sitio, qué no reemplaza, precisión y responsabilidad.",
    "Політика конфіденційності": "Política de privacidad",
    site_menu.THEME_NOTE: "La página se recargará un momento; tu carta y el paso abierto se mantienen.",
    "Думка дня": "Idea del día",
    "думка дня": "idea del día",
    "Сховати": "Ocultar",
    "Показати панель «Карти»": "Mostrar el panel «Cartas»",
    "Сховати панель «Карти»": "Ocultar el panel «Cartas»",
    "Карти": "Cartas",
    "↩ Назад до кола": "↩ Volver a la rueda",
    "Рік": "Año",
    "{year}-ті": "años {year}",
    "Enter — застосувати": "Pulsa Enter para aplicar",
    'content: "дд"': 'content: "dd"',
    'content: "мм"': 'content: "mm"',
    'content: "рррр"': 'content: "aaaa"',
    'content: "гг"': 'content: "hh"',
    'content: "хх"': 'content: "mm"',
    "Калькулятори й календарі": "Calculadoras y calendarios",
    site_menu.MOON_PAGE_LABEL: "Calendario lunar {year}, día por día",
})

# --- «Небо сьогодні» --------------------------------------------------------------------------------------------

add({
    "Небо сьогодні": "El cielo hoy",
    "Місяць, Сонце й планети": "La Luna, el Sol y los planetas",
    "Календар Місяця": "Calendario lunar",
    "Ваш день": "Tu día",                                   # з 28.12.2026 (етап 6)
    "головний транзит до вашої карти": "el tránsito principal a tu carta",
    "з’явиться, коли побудуєте карту": "aparecerá cuando crees tu carta",
    "найближчі фази": "próximas fases",
    "Місяць {loc}": "Luna {loc}",
    "Сонце {loc}": "Sol {loc}",
    "{phase}. Місяць {moon}, Сонце {sun}": "{phase}. Luna {moon}, Sol {sun}",
    "Місяць {loc}:": "Luna {loc}:",
    "Сонце {loc}.": "Sol {loc}.",
    "У вашій карті Місяць сьогодні проходить": "En tu carta, hoy la Luna pasa por",
    ": {topic}.": ": {topic}.",
    "Ретроградні:": "Retrógrados:",
    "Їхні теми корисно переглядати й доводити до ладу, а не починати з нуля.":
        "Conviene revisar sus temas y terminarlos, en vez de empezar desde cero.",
    "Ретроградних планет сьогодні немає.": "Hoy no hay planetas retrógrados.",
    "{event} — {date}": "{event}: {date}",
    "— {date}, Місяць {loc}": ": {date}, Luna {loc}",
    "— {date}, Місяць {loc} · ваш {n}-й дім": ": {date}, Luna {loc} · tu casa {n}",
    sky_today.MOON_NOTE: "Las fechas están en tiempo universal, con precisión de un día.",
    "Не вдалося порахувати цей блок.": "No se pudo calcular este bloque.",
})

# --- стартова сторінка й форма -----------------------------------------------------------------------------------

add({
    cards.WELCOME_HTML: cards.WELCOME_HTML.replace(
        cards.WELCOME_HTML[cards.WELCOME_HTML.index('<p class="nc-lead">') + 19:cards.WELCOME_HTML.index("</p>")],
        "Una carta natal es un mapa del cielo en el momento en que naciste. Una lectura cuidadosa y amable te ayuda "
        "a encontrar en qué apoyarte y dónde puedes crecer."),
    "Ілюстрація колеса натальної карти": "Ilustración de la rueda de una carta natal",
    "Ілюстрація. Ваше коло з’явиться, щойно ви побудуєте карту.":
        "Ilustración. Tu propia rueda aparecerá en cuanto crees tu carta.",
    "Нова карта": "Nueva carta",
    "Ім'я": "Nombre",
    "Без імені": "Sin nombre",
    "День народження": "Fecha de nacimiento",
    "Дата": "Fecha",
    "Час": "Hora",
    "Місцевий час народження, як у документах.": "Hora local de nacimiento, como en tu acta de nacimiento.",
    "Місце народження": "Lugar de nacimiento",
    "Малих сіл у базі немає. Для них введіть координати вручну або виберіть найближче велике місто.":
        "Los pueblos pequeños no están en la base. Para ellos, introduce las coordenadas o elige la ciudad grande "
        "más cercana.",
    "Місто з бази": "Ciudad de la lista",
    "Координати вручну": "Coordenadas",
    "Місто": "Ciudad",
    "Українською або латиницею.": "Como aparece en un mapa, por ejemplo Bogota o Mexico City.",
    "Координати (широта, довгота)": "Coordenadas (latitud, longitud)",
    "Назва місця (для підпису на карті)": "Nombre del lugar (para el rótulo de la carta)",
    "Щоб побудувати карту, заповніть: {missing}.": "Para crear tu carta, completa: {missing}.",
    "дату": "la fecha", "час": "la hora", "місто": "la ciudad", "координати": "las coordenadas",
    "Побудувати карту": "Crear mi carta",
    cards.START_HINT: "Escribe la hora como en tu acta de nacimiento: la zona horaria y el horario de verano los "
                      "calculamos nosotros. ¿Tu pueblo no está en la lista? Elige «Coordenadas».",
    "Уточніть місто": "Elige tu ciudad",
    "Оберіть або почніть вводити": "Elige o empieza a escribir",
    "Раніше введені": "Datos anteriores",
    "Дані, з якими ви вже будували карти на цьому пристрої. Зберігаються лише тут. Оберіть запис, щоб заповнити ним поля.":
        "Datos con los que ya creaste cartas en este dispositivo. Se guardan solo aquí. Elige uno para llenar "
        "el formulario.",
    "— оберіть зі списку —": "— elige de la lista —",
    "Місто не знайдено (шукаю міста з населенням понад 15 000). Спробуйте латиницею, сусіднє велике місто або оберіть «Координати вручну».":
        "No se encontró la ciudad (la lista incluye ciudades de más de 15 000 habitantes). Prueba con una ciudad "
        "grande cercana o elige «Coordenadas».",
    "🕰️ Часовий пояс і координати": "🕰️ Zona horaria y coordenadas",
    "Часовий пояс": "Zona horaria",
    "Автоматика враховує історію часу в місті. Якщо ви точно знаєте, який час діяв, вкажіть його самі.":
        "El ajuste automático tiene en cuenta la historia horaria de la ciudad. Si sabes con certeza qué hora "
        "regía, indícala tú.",
    "Визначити автоматично": "Detectar automáticamente",
    "Вибрати зону зі списку": "Elegir una zona de la lista",
    "Вказати зміщення від UTC вручну": "Indicar la diferencia con UTC",
    "Зона (почніть вводити назву, наприклад Warsaw)": "Zona (empieza a escribir, por ejemplo Bogota)",
    "Напрям": "Dirección",
    "на схід від Гринвіча (+)": "al este de Greenwich (+)",
    "на захід від Гринвіча (−)": "al oeste de Greenwich (−)",
    "Години": "Horas",
    "Хвилини": "Minutos",
    "Система домів: {system}. Змінити її, кольори й мову колеса можна в «Налаштування».":
        "Sistema de casas: {system}. Puedes cambiarlo, junto con los colores de la rueda, en «Ajustes».",
    "Зміщення від UTC на момент народження": "Diferencia con UTC al nacer",
    "Координати": "Coordenadas",
    "Рахую карту...": "Calculando tu carta...",
    "лишилося ≈": "faltan ≈",
    "&nbsp;с": "&nbsp;s",
    "ще трохи…": "ya casi…",
    "Відкриваю вашу карту…": "Abriendo tu carta…",
    "🕰️ Часовий пояс задано вручну: {shown}. Він збережеться разом із цією картою. Якщо це дані іншої людини, перевірте пояс у «🕰️ Часовий пояс і координати».":
        "🕰️ Zona horaria indicada a mano: {shown}. Se guardará con esta carta. Si son los datos de otra persona, "
        "revisa la zona en «Zona horaria y coordenadas».",
    "Цей місцевий час не існував: того дня годинник перевели вперед. Перевірте час народження, карту для такого часу побудувати не можна.":
        "Esta hora local no existió: ese día los relojes se adelantaron. Revisa la hora de nacimiento: no se "
        "puede crear una carta para ella.",
    "Дані про час у цей період приблизні (війна або зміна влади). Якщо знаєте точніше, оберіть часовий пояс вручну.":
        "Los registros horarios de este periodo son aproximados (guerra o cambio de gobierno). Si sabes algo más "
        "preciso, elige la zona horaria a mano.",
    "Цього дня годинник переводили назад, тому такий час був двічі. Який саме?":
        "Ese día los relojes se atrasaron, así que esta hora ocurrió dos veces. ¿Cuál de las dos?",
    "Перший раз, до переведення ({offset})": "La primera vez, antes del cambio ({offset})",
    "Другий раз, після переведення ({offset})": "La segunda vez, después del cambio ({offset})",
    "⚠️ Для дат до 1970 р. звіряйте місцевий час з архівними даними: історія часу в багатьох місцях складна. Помилка в годину зсуває асцендент приблизно на 15°.":
        "⚠️ Para fechas anteriores a 1970, compara la hora local con los registros: la historia horaria es "
        "complicada en muchos lugares. Un error de una hora mueve el Ascendente unos 15°.",
    "Не вдалося порахувати карту для цих даних. Перевірте дату (від 1850 до 2100 року), час і місце народження.":
        "No se pudo calcular una carta con estos datos. Revisa la fecha (de 1850 a 2100), la hora y el lugar de "
        "nacimiento.",
    "Повернутися до попередньої карти": "Volver a la carta anterior",
    "Зберегти попередню карту": "Guardar la carta anterior",
    "Побудувати нову карту, а попередню не зберігати": "Crear la nueva carta sin guardar la anterior",
    "Попередня карта «{label}» збережена. Нова карта її не змінить.":
        "Tu carta anterior «{label}» está guardada. La nueva carta no la cambiará.",
    "Попередньої карти «{label}» немає серед збережених. Поки ви не збережете її, вона є лише на цій відкритій сторінці: після оновлення сторінки чи зміни теми вона зникне.":
        "Tu carta anterior «{label}» no está guardada. Mientras no la guardes, existe solo en esta página "
        "abierta: desaparecerá si recargas la página o cambias el tema.",
    "Можна зберегти до {n} карт. Коли ви {when}, зі списку зникне найдавніша: {items}.":
        "Puedes guardar hasta {n} cartas. Cuando {when}, desaparecerá de la lista la más antigua: {items}.",
    "побудуєте нову карту": "crees una nueva carta",
    "збережете попередню карту": "guardes la carta anterior",
    "Карта «{label}» уже є серед збережених, але {differs}. Щоб зберегти обидві, змініть ім'я нової карти, наприклад додайте прізвище. Щоб виправити збережену карту, відкрийте її й натисніть рядок з ✏️ у панелі карти.":
        "Ya hay una carta guardada con el nombre «{label}», pero {differs}. Para conservar las dos, cambia el "
        "nombre de la nueva, por ejemplo agregando un apellido. Para corregir la carta guardada, ábrela y pulsa "
        "la línea con ✏️ en el panel de la carta.",
    "для іншого місця": "es de otro lugar",
    "з іншим часовим поясом": "tiene otra zona horaria",
    "📍 Місце за координатами {lat}, {lng}. Найближче місто з бази: {near}. Часовий пояс визначено за самими координатами, а історичні правила часу взято за цим містом.":
        "📍 Lugar por coordenadas {lat}, {lng}. Ciudad más cercana de la lista: {near}. La zona horaria se toma de "
        "las propias coordenadas, y las reglas horarias históricas, de esa ciudad.",
    "До найближчого міста з бази понад 100 км, тому історичні правила часу не застосовуються. Перевірте координати і, за потреби, вкажіть часовий пояс вручну.":
        "La ciudad más cercana de la lista está a más de 100 km, así que no se aplican reglas horarias "
        "históricas. Revisa las coordenadas y, si hace falta, indica la zona horaria a mano.",
    "Введіть координати місця народження. {help}": "Introduce las coordenadas de tu lugar de nacimiento. {help}",
    "Місто за полярним колом: система домів «{system}» там математично не існує, тому куспіди домів пораховано за системою Порфирія. Асцендент і MC правильні. Можна обрати «Рівнодомну» або «Цілі знаки» в налаштуваннях.":
        "Este lugar está más allá del círculo polar: allí el sistema de casas {system} no existe "
        "matemáticamente, así que las cúspides se calcularon con Porfirio. El Ascendente y el MC son correctos. "
        "Puedes elegir Casas iguales o Signos enteros en «Ajustes».",
})

# --- системи домів, налаштування -------------------------------------------------------------------------------

add({"Плацидус": "Plácidus", "Кох": "Koch", "Рівнодомна (Equal)": "Casas iguales",
     "Цілі знаки (Whole Sign)": "Signos enteros", "Регіомонтан": "Regiomontano", "Кампанус": "Campanus",
     "Порфирій": "Porfirio", "Порфирія": "Porfirio", "Рівнодомну": "Casas iguales", "Цілі знаки": "Signos enteros"})
add({
    "Налаштування": "Ajustes",
    "Зберігаються самі · діють для всіх ваших карт": "Se guardan solos · valen para todas tus cartas",
    "Розрахунок": "Cálculo",
    "Система домів": "Sistema de casas",
    "Найпоширеніша. Радимо, якщо не знаєте, що обрати.": "El más usado. Elígelo si no sabes cuál escoger.",
    "Близька до Плацидуса, інакше ділить проміжні доми.": "Parecido a Plácidus, pero divide de otra forma las casas "
                                                         "intermedias.",
    "Доми по 30° від асцендента. Працює на будь-якій широті.": "Casas de 30° desde el Ascendente. Funciona en "
                                                              "cualquier latitud.",
    "Один знак — один дім. Найдавніша система, працює на будь-якій широті.":
        "Un signo, una casa. El sistema más antiguo; funciona en cualquier latitud.",
    "Середньовічна система, її часто беруть у хорарній астрології.":
        "Un sistema medieval, muy usado en la astrología horaria.",
    "Ділить на рівні частини перший вертикал (коло через схід, зеніт і захід).":
        "Divide en partes iguales el primer vertical (el círculo que pasa por el este, el cenit y el oeste).",
    "Аспекти: з'єднання, секстиль, квадрат, тригон і опозиція — п'ять основних. Окремо показано мінорні: квінтиль і напівсекстиль з орбісом до 1,5°. Усі аспекти рахує бібліотека розрахунку.":
        "Aspectos: conjunción, sextil, cuadratura, trígono y oposición, los cinco mayores. Aparte se muestran los "
        "menores, el quintil y el semisextil, con un orbe de hasta 1,5°. Todos los aspectos los calcula la "
        "biblioteca astronómica.",
    "Колесо карти": "Rueda de la carta",
    "Кольори колеса": "Colores de la rueda",
    "Читання": "Lectura",
    "Відкривати коротку версію тлумачення": "Abrir la versión breve de la lectura",
    "Збережені карти": "Cartas guardadas",
    "Зберігаються лише на цьому пристрої. Видалену карту повернути можна, лише ввівши дані знову.":
        "Se guardan solo en este dispositivo. Una carta borrada solo se recupera introduciendo los datos de nuevo.",
    "Поки немає жодної збереженої карти: карта зберігається, щойно ви її побудуєте.":
        "Todavía no hay cartas guardadas: una carta se guarda en cuanto la creas.",
    "Видалити": "Borrar",
    "Карта зникне зі списків «Ваші карти», «Раніше введені» й «Сумісність з».":
        "La carta desaparecerá de «Tus cartas» y de «Datos anteriores».",
    "Так, видалити цю карту": "Sí, borrar esta carta",
    "Видалити всі збережені карти": "Borrar todas las cartas guardadas",
    "Так, видалити всі": "Sí, borrar todas",
    "Усього збережено карт: {n}.": "Cartas guardadas: {n}.",
    "Збережені розрахунки": "Cálculos guardados",
    "Транзити, рік по місяцях і сумісність, які ви рахували. Відкрити знову — на сторінці «Транзити», «Рік по місяцях» чи «Сумісність» («Раніше пораховані»).":
        "Cálculos de tránsitos, del año mes a mes y de compatibilidad que hiciste.",
    "Поки немає жодного: розрахунок зберігається, щойно ви його зробите.":
        "Todavía no hay ninguno: un cálculo se guarda en cuanto lo haces.",
    "Так, видалити цей розрахунок": "Sí, borrar este cálculo",
    "Видалити всі збережені розрахунки": "Borrar todos los cálculos guardados",
    "Так, видалити всі розрахунки": "Sí, borrar todos los cálculos",
    "Розрахунок положень: Swiss Ephemeris (через Kerykeion). Міста й часові пояси — офлайн, без інтернету. Часовий пояс конкретної карти змінюється в даних народження, а не тут.":
        "Las posiciones se calculan con Swiss Ephemeris (a través de Kerykeion). Las ciudades y las zonas "
        "horarias funcionan sin conexión. La zona horaria de una carta se cambia en sus datos de nacimiento, "
        "no aquí.",
    "Попередній перегляд": "Vista previa",
    "Як сторінку побачить відвідувач без оплати (поки оплати немає).": "Cómo ve la página un visitante sin "
                                                                       "suscripción.",
    TA.MODE_LABEL: "Versión gratuita",
    TA.MODE_HELP: ("Muestra la página como la ve un visitante sin suscripción: la carta y toda la lectura están "
                   "abiertas; los tránsitos muestran gráficos, fechas y una lectura de ejemplo; la revolución solar "
                   "y la compatibilidad están cerradas. Tus cálculos no cambian."),
    "← До даних народження": "← Volver a los datos de nacimiento",
    "Ваш браузер зараз не дозволяє сайту зберігати дані (наприклад, у приватному режимі). Карти й налаштування діятимуть, доки відкрита ця вкладка, а потім зникнуть.":
        "Tu navegador no permite ahora que el sitio guarde datos (por ejemplo, en modo privado). Las cartas y "
        "los ajustes funcionarán mientras esta pestaña esté abierta y luego desaparecerán.",
})
for _k, _uk in chart_style.THEMES.items():
    UI[_uk] = {"Кольори сайту": "Colores del sitio", "Класична": "Clásico", "Темна": "Oscuro",
               "Чорно-біла": "Blanco y negro"}[_uk]

# --- ліва панель, маршрут, кроки --------------------------------------------------------------------------------

add({
    "Ваші карти": "Tus cartas",
    "Ваші карти · {n}": "Tus cartas · {n}",
    "Карти, які ви вже будували на цьому пристрої. Клік — і відкривається інша карта.":
        "Cartas que creaste en este dispositivo. Haz clic en una para abrirla.",
    "Побудувати нову карту": "Crear una nueva carta",
    "✏️ Змінити дані": "✏️ Editar los datos",
    TSE.FAV_TITLE: "Favoritos",
    TSE.FAV_EMPTY: "Aquí aparecerán los puntos que marques con una estrella ☆. La estrella está en la esquina "
                   "superior derecha de cada punto de la lectura.",
    TSE.FAV_UNSAVED: "Las estrellas aparecen cuando la carta está guardada en «Tus cartas».",
    "Додати до обраного": "Agregar a favoritos",
    "Прибрати з обраного": "Quitar de favoritos",
    "Крок маршруту": "Paso",
    "Оберіть крок": "Elige un paso",
    "Крок {num} з {total} · {title}": "Paso {num} de {total} · {title}",
    "Крок {num} / {total} · ≈ {minutes} хв читання": "Paso {num} / {total} · ≈ {minutes} min de lectura",
    "{group} · {label}": "{group} · {label}",
    "Тлумачення": "Lectura",
    "▾ Тлумачення": "▾ Lectura",
    "▸ Тлумачення": "▸ Lectura",
    "Коло й таблиці": "Rueda y tablas",
    "Портрет карти": "Retrato de la carta",
    "Коло й таблиці: де стоять планети →": "Rueda y tablas: dónde están los planetas →",
    "Відкрити": "Abrir",
    "Відкрити розділ; ще клік — згорнути": "Abrir la sección; otro clic la cierra",
    "Відкрити розділ; ще клік — згорнути (тут відкритий крок)": "Abrir la sección; otro clic la cierra "
                                                                "(aquí está el paso abierto)",
    "Відкрити (тут відкритий крок)": "Abrir (aquí está el paso abierto)",
    "Обсяг тексту": "Extensión del texto",
    "Коротко": "Breve",
    "Повністю": "Completo",
    "Коротке читання: у кожному пункті лишаються перше речення, головна думка (жирним) і практичний крок. «Повністю» — увесь текст. PDF завжди повний.":
        "Lectura breve: cada punto conserva su primera oración, la idea principal (en negrita) y un paso "
        "práctico. «Completo» muestra todo el texto.",
    TF.TOC_LABEL: "En este paso",
    "У цьому кроці · {n}": "En este paso · {n}",
    "Далі: {label} →": "Siguiente: {label} →",
    "← {label}": "← {label}",
    "Назвіть цю карту — так її легше знайти серед «Ваших карт».":
        "Ponle un nombre a esta carta: así será más fácil encontrarla en «Tus cartas».",
    "Ім'я для цієї карти": "Nombre de esta carta",
    "Наприклад, Олена": "Por ejemplo, Lucía",
    "Зберегти ім'я": "Guardar el nombre",
    "Збережено: {name}": "Guardado: {name}",
    "Колесо карти і таблиці: де стоять планети, куспіди домів і аспекти між планетами.":
        "La rueda de la carta y las tablas: dónde están los planetas, las cúspides de las casas y los aspectos "
        "entre planetas.",
    "Планети": "Planetas",
    "Куспіди домів": "Cúspides de las casas",
    "Аспекти": "Aspectos",
    "⬇️ Повна карта (SVG)": "⬇️ Carta completa (SVG)",
    "На сторінці показано чисте коло. У файлі SVG — повна карта: коло, списки планет і домів та сітка аспектів.":
        "En la página se ve la rueda sola. El archivo SVG tiene la carta completa: la rueda, las listas de "
        "planetas y casas y la cuadrícula de aspectos.",
    texts_minor.TABLE_TITLE: "Aspectos menores (quintil, semisextil)",
    texts_minor.TABLE_EMPTY: "En esta carta no hay quintiles ni semisextiles dentro de 1,5°.",
    wheel_map.HINT: "Haz clic en un planeta, en el número de una casa o en la línea de un aspecto para abrir su texto.",
    W.TITLE: "¿Por qué?",
    W.PDF_TITLE: "Por qué:",
    "Правило:": "Regla:",
    # la imagen de la carta en «Retrato de la carta» (27.12.2026)
    share_card.UI_SHARE: "Compartir",
    share_card.UI_SHARE_HINT: "Envía la imagen a otra app: mensajería, correo, notas",
    share_card.UI_SHARE_TEXT: "Mi carta natal",
    share_card.UI_WAIT: "Dibujando la imagen de tu carta…",
    share_card.UI_SAVE: "Descargar",
    share_card.UI_SAVE_HINT: "Guarda la imagen en tu dispositivo (PNG)",
    share_card.UI_ZOOM_HINT: "Haz clic para verla más grande",
    share_card.UI_ZOOM_CLOSE: "Cerrar",
    "Не знайдено Microsoft Edge чи Google Chrome: вони потрібні, щоб зробити картинку.":
        "No se encontró Microsoft Edge ni Google Chrome: se necesita uno de ellos para crear la imagen.",
    "Браузер не створив картинку. Подробиці: ": "El navegador no creó la imagen. Detalles: ",
    W.NOTE: "Las posiciones, las casas y los aspectos se calculan con la biblioteca Swiss Ephemeris; la regla es la "
            "que usa el texto de arriba.",
    cards.STEPS_TITLE: "Qué ayuda:",
    "Показати всі пункти (ще {n})": "Mostrar todos los puntos ({n} más)",
    "Згорнути": "Contraer",
})

# --- довідка, застереження ----------------------------------------------------------------------------------------

ABOUT_ES = f"""**{brand.BRAND_NAME}** — tu carta natal, explicada. Con tu fecha, hora y lugar de nacimiento, el
sitio dibuja un mapa del cielo y lo explica con palabras sencillas: en qué puedes apoyarte, qué te resulta fácil
y dónde puedes crecer.

#### Qué hay en español

- **Lectura**: cada planeta en su signo y su casa, y cada casa de tu carta.
- **Rueda y tablas**: las posiciones de los planetas, las cúspides de las casas y los aspectos.
- **Calculadoras y calendarios** y la **Biblioteca**: páginas aparte del sitio.

La interpretación completa se está traduciendo y aparecerá paso a paso.

#### Dónde está cada cosa

| Dónde | Qué hay |
|---|---|
| Panel izquierdo | «Crear una nueva carta», «Tus cartas» y los pasos de la lectura. En el teléfono, arriba del texto |
| » arriba a la izquierda | «El cielo hoy»: la Luna y los planetas de hoy, y el calendario lunar |
| Nombre del sitio | La página de inicio. Tu carta abierta no se pierde: puedes volver a ella |
| «Calculadoras y calendarios», «Biblioteca» | Páginas aparte del sitio. Se abren en lugar del paso |
| ☀️ / 🌙 | Tema del sitio: claro u oscuro |
| ☰ | Menú: ajustes, esta ayuda, privacidad, términos |
| ✦ | Idea del día |

#### Cómo leer

1. Sigue los pasos de lo general a los detalles. No hace falta leerlo todo de una vez.
2. «Breve / Completo», arriba de cada paso, deja lo principal o muestra todo el texto.
3. La lista «En este paso», arriba de un paso largo, te lleva directo al punto que buscas.
4. «¿Por qué?», debajo de cada punto, muestra en qué posiciones de tu carta se basa.

#### Tus datos

Las cartas y los ajustes se guardan solo en este dispositivo. Tus datos de nacimiento se envían al servidor
solo para hacer el cálculo y no se guardan allí. Puedes borrar lo guardado en «Ajustes». Más información en el
menú, en «Privacidad».

#### Cómo calculamos

Las posiciones de los planetas, las casas y los aspectos vienen de la biblioteca Kerykeion (Swiss Ephemeris).
Los textos son de la autora del sitio y siguen reglas claras a partir de los datos de tu carta.

#### Código abierto

El código del sitio es abierto, con licencia GNU AGPL-3.0: [{site_menu.SOURCE_URL}]({site_menu.SOURCE_URL}).
"""
add({
    site_menu.ABOUT_MD: ABOUT_ES,
    "#### Контакти\n\n{rest}": "#### Contacto\n\n{rest}",
    TC.DISCLAIMER: "Esta lectura se basa en los significados tradicionales de los planetas, los signos, las casas y "
                   "los aspectos, en el espíritu de la astrología psicológica. La astrología no es una ciencia, así "
                   "que toma estos textos como una invitación a mirarte, no como un veredicto ni un pronóstico: "
                   "quédate con lo que resuene y deja el resto. Si un tema toca algo doloroso, vale la pena hablarlo "
                   "con alguien cercano o con un terapeuta.",
})

# --- коло й таблиці ------------------------------------------------------------------------------------------------

add({
    "{name} — відкрити текст": "{name}: abrir el texto",
    "{name} — відкрити опис": "{name}: abrir la descripción",
    "Куспід {n}-го дому: {pos}": "Cúspide de la casa {n}: {pos}",
    "доми: {system}": "casas: {system}",
    "Об'єкт": "Punto", "Позиція": "Posición", "Дім": "Casa", "Куспід": "Cúspide",
    "Планета 1": "Planeta 1", "Планета 2": "Planeta 2", "Аспект": "Aspecto", "Орб": "Orbe",
    "Північний вузол (серед.)": "Nodo Norte (medio)", "Ліліт (серед.)": "Lilith (media)",
    "MC (середина неба)": "MC (Medio Cielo)",
    "'-ті'": "''",
    "Пошук по всьому тлумаченню цієї карти: слово або тема, наприклад «гроші».":
        "Busca en toda la lectura de esta carta: una palabra o un tema, por ejemplo «dinero».",
})
_ASPECTS_ES = {"conjunction": "conjunción", "sextile": "sextil", "square": "cuadratura", "trine": "trígono",
               "opposition": "oposición", "semi-sextile": "semisextil", "semi-square": "semicuadratura",
               "sesquiquadrate": "sesquicuadratura", "quintile": "quintil", "biquintile": "biquintil",
               "quincunx": "quincuncio"}
for _k, _uk in nc.ASPECTS_UK.items():
    UI[_uk] = _ASPECTS_ES.get(_k, _k)

# --- місцевий сонячний час до поясного ----------------------------------------------------------------------------

add({
    "місцевий сонячний час": "hora solar local",
    "У той час поясного часу тут ще не було: кожне місто жило за власним сонячним часом. "
    "Тому взято місцевий середній час за довготою міста ({offset}).":
        "En esa época todavía no había husos horarios aquí: cada ciudad vivía con su propia hora solar. "
        "Por eso se usa la hora media local según la longitud de la ciudad ({offset}).",
})

# --- sin hora de nacimiento: la casilla bajo el formulario, el rango, «antes / después», la rueda (27.12.2026) ----

add({
    TN.CHECKBOX: "No sé mi hora de nacimiento",
    TN.CHECKBOX_HELP: "Sin la hora no se pueden calcular el Ascendente, el MC ni las casas, así que no estarán en la "
                      "lectura. Todo lo demás se muestra solo si es igual a cualquier hora de ese día o del rango que "
                      "elijas abajo.",
    TN.RANGE_LABEL: "Hora aproximada de nacimiento",
    TN.RANGE_HELP: "Si sabes aunque sea más o menos cuándo naciste, elige un rango. Cuanto más estrecho, más aspectos "
                   "de la Luna verás y más a menudo se sabrá su signo. El Ascendente y las casas seguirán sin "
                   "conocerse: el Ascendente cambia de signo cada una o dos horas.",
    TN.RANGE_PRESET["night"]: "De noche (00:00–05:59)",
    TN.RANGE_PRESET["morning"]: "Por la mañana (06:00–11:59)",
    TN.RANGE_PRESET["afternoon"]: "Por la tarde (12:00–17:59)",
    TN.RANGE_PRESET["evening"]: "Al anochecer (18:00–23:59)",
    TN.RANGE_DAY: "No tengo idea (todo el día)",
    TN.RANGE_CUSTOM: "Otro rango",
    TN.RANGE_FROM: "Desde",
    TN.RANGE_TO: "Hasta (incluida)",
    TN.RANGE_BAD: "El final del rango debe ser posterior al comienzo. El rango queda dentro de un mismo día: si naciste "
                  "cerca de la medianoche, elige un rango hasta las 23:59 o desde las 00:00.",
    TN.RANGE_VALUE: "entre {start} y {end}",
    TN.HALF_UNKNOWN: "No lo sé",
    TN.HALF_HELP: "Incluso una respuesta aproximada («por la mañana», «por la noche») ayuda: así queda una sola "
                  "descripción.",
    TN.UNKNOWN: "hora desconocida",
    TN.BEFORE: "antes de {time}",
    TN.AFTER: "después de {time}",
    TN.CHART_LEAD: "La rueda de la carta y las tablas: dónde están los planetas y los aspectos entre ellos. Sin hora "
                   "de nacimiento no hay casas.",
    TN.WHEEL_HINT: "Haz clic en un planeta o en una línea de aspecto para abrir su texto.",
    TN.WHEEL_NOTE: "La rueda está dibujada para {mid}: sin casas, Ascendente ni MC. La posición de la Luna en ella es "
                   "aproximada: en este rango avanza {moon}.",
    TN.MID_NOON: "el mediodía",
    TN.NO_HOUSES_TABLE: "Sin hora de nacimiento no hay cúspides de las casas.",
})
for _body, _gen, _name in (("Місяць", "Місяця", "la Luna"), ("Сонце", "Сонця", "el Sol")):
    UI[TN.HALF_LABEL.replace("{gen}", _gen)] = ("Ese día, a las {time}, " + _name +
                                                 " pasó a otro signo. ¿Cuándo naciste?")
    for _sign, _loc in interpret.SIGN_LOC.items():
        UI[TN.HALF_BEFORE.replace("{body}", _body).replace("{loc}", _loc)] = (
            "Antes de las {time} (" + _name + " " + L.SIGN_LOC[_sign] + ")")
        UI[TN.HALF_AFTER.replace("{body}", _body).replace("{loc}", _loc)] = (
            "Después de las {time} (" + _name + " " + L.SIGN_LOC[_sign] + ")")

# --- PDF (28.12.2026, etapa 5, parte 1): la carta, sus tablas y la lectura ---------------------------------------

add({
    "Підготувати PDF": "Preparar PDF",
    "У PDF потрапляють карта, її таблиці й усе тлумачення.": "El PDF incluye tu carta, sus tablas y la lectura completa.",  # clave anterior
    "Формую PDF...": "Preparando el PDF...",
    "Немає даних.": "No hay en esta carta.",          # tabla vacía en el PDF (report._table)
    "⬇️ Завантажити PDF": "⬇️ Descargar PDF",
    "Не знайдено Microsoft Edge чи Google Chrome: вони потрібні, щоб сформувати PDF. "
    "Завантажте карту як SVG або встановіть один із цих браузерів.":
        "No se encontró Microsoft Edge ni Google Chrome: se necesita uno de ellos para crear el PDF. "
        "Descarga la carta como SVG o instala uno de estos navegadores.",
    "Браузер не створив PDF. Подробиці: ": "El navegador no creó el PDF. Detalles: ",
})


# --- «Compatibilidad» (28.12.2026, etapa 5, parte 2; los textos de la lectura — texts_synastry_es vía es_synastry) --

import texts_synastry as TSY  # noqa: E402

add({
    "У PDF потрапляють карта, її таблиці, усе тлумачення, а також транзити, соляр, сумісність, «Ваш місяць», календар ретроградності, «Рік по місяцях» і прогресії, якщо їх пораховано чи відкривали.":
        "El PDF incluye tu carta, sus tablas y la lectura completa, además de los tránsitos, la revolución solar, la compatibilidad, "
        "«Tu mes», el calendario de retrógrados, «Año por meses» y las progresiones si los calculaste o abriste.",
    "Сумісність": "Compatibilidad",
    "Вибір пари й підсумок": "Elección de la persona y resumen",
    "Ваша карта поруч із картою іншої людини.": "Tu carta junto a la de otra persona.",
    TSY.PICK_LABEL: "Compatibilidad con",
    TSY.PICK_BUTTON: "Calcular la compatibilidad",
    TSY.PICK_HINT: "Elige a una persona entre tus cartas guardadas y haz clic en «Calcular la compatibilidad». Si no "
                   "aparece en la lista, agrega sus datos en «Agregar una persona», más arriba.",
    TSY.PICK_EMPTY: "Todavía no hay otras cartas guardadas. Agrega abajo los datos de la otra persona: tu propia "
                    "carta sigue abierta.",
    TSY.ADD_TITLE: "Agregar una persona",
    TSY.ADD_HINT: "Los datos se guardarán entre tus cartas, y tu propia carta sigue abierta. Si la ciudad no está en "
                  "la base, crea la carta de esa persona con «Crear una nueva carta»: ahí puedes ingresar "
                  "coordenadas.",
    TSY.ADD_MISSING: "Para agregar a la persona, completa: {missing}.",
    TSY.ADD_NO_CITY: "No se encontró la ciudad (la lista incluye ciudades de más de 15 000 habitantes). Prueba con el "
                     "nombre en inglés o con una ciudad grande cercana.",
    TSY.ADD_FAILED: "No se pudo calcular una carta con estos datos. Revisa la fecha (de 1850 a 2100), la hora y la "
                    "ciudad.",
    TSY.NAME_EDIT_NAME_HELP: "Así se llama la carta en las listas y en los títulos. Se guarda en cuanto cambias el "
                             "campo.",
    TSY.NAME_EDIT_SAVED: "Guardado.",
    TSY.NONAME_HINT: "Esta carta no tiene nombre, así que los títulos muestran su fecha y su ciudad. Ponle un nombre "
                     "en el campo «Nombre»: así será más fácil encontrarla entre tus cartas guardadas.",
    "Зберегти й порахувати сумісність": "Guardar y calcular la compatibilidad",
    "Місцевий час народження.": "Hora local de nacimiento.",
    "Карти, які ви вже будували на цьому пристрої.": "Cartas que ya creaste en este dispositivo.",
    "Рахую сумісність...": "Calculando la compatibilidad...",
    "Раніше пораховані": "Cálculos anteriores",
    "Розрахунки, які ви вже робили для цієї карти. Клік — і розрахунок відкривається знову. "
    "Видалити — у «Налаштуваннях».":
        "Cálculos que ya hiciste para esta carta. Haz clic en uno para abrirlo de nuevo. Puedes borrarlos en "
        "«Ajustes».",
    "{a} і {b} — сумісність": "{a} y {b}: compatibilidad",
    "Подвійне коло": "Rueda doble",
    "Коло композиту": "Rueda de la carta compuesta",
    "Внутрішнє коло — ваша карта, зовнішнє — карта: {name}.": "El círculo interior es tu carta; el exterior, la "
                                                             "carta de {name}.",
    "Не вдалося побудувати карту цієї людини: {error}": "No se pudo crear la carta de esta persona: {error}",
    "Не вдалося порахувати сумісність для цієї пари. Перевірте дані народження другої людини через «Змінити дані» "
    "або спробуйте іншу систему домів.":
        "No se pudo calcular la compatibilidad de esta pareja. Revisa los datos de nacimiento de la otra persona o "
        "prueba con otro sistema de casas.",
})


# --- «Pronósticos» → «Calendario de retrógrados» (28.12.2026; la página la arma en español retro.page(..., en="es"))
import texts_retro as TRT  # noqa: E402
import texts_retro_es as TRT_ES  # noqa: E402

add({
    TF.TITLE: "Pronósticos",
    TRT.TITLE: TRT_ES.TITLE,
    TRT.OVERVIEW_LABEL: TRT_ES.OVERVIEW_LABEL,
    TRT.DAY_LABEL: TRT_ES.DAY_LABEL,
    TRT.SIDEBAR_SUB: TRT_ES.SIDEBAR_SUB,
    "Рахую ретроградності...": "Calculando los retrógrados...",
    "{name} — календар ретроградності на {day}": "{name}: calendario de retrógrados desde el {day}",
})


# --- «Pronósticos» → «Tu mes» (28.12.2026; el calendario lo arma en español es_month)
import texts_month as TMO  # noqa: E402
import texts_month_es as TMO_ES  # noqa: E402

add({
    TMO.TITLE: TMO_ES.TITLE,
    "Календар на 30 днів": "Calendario de 30 días",
    "Рахую ваш місяць...": "Calculando tu mes...",
    "{name} — ваш місяць від {day}": "{name}: tu mes desde el {day}",
})


# --- «Pronósticos» → «Tu año · tránsitos» (28.12.2026, etapa 5, parte 5; la lectura la arma es_transits) ----------
import texts_transits_es as TT_ES  # noqa: E402

add({
    "Ваш рік · транзити": TT_ES.STEP_TITLE,
    "Транзити": "Tránsitos",
    "Дата й підсумок": "Fecha y resumen",
    "Карта": TT_ES.CHART_TAB,
    "Графік року": TT_ES.YEAR_GRAPH,
    "Найближчі 12 місяців": TT_ES.NEXT_YEAR_TAB,
    "Небо на обрану дату відносно вашої карти і графік транзитів на 12 місяців уперед.":
        "El cielo en la fecha elegida comparado con tu carta, y un gráfico de tránsitos para los próximos 12 meses.",
    "Транзити на дату": "Tránsitos en la fecha",
    "Небо на цю дату відносно вашої карти і таймлайн на 12 місяців уперед.":
        "El cielo en esta fecha comparado con tu carta, y una línea de tiempo para los próximos 12 meses.",
    "Розрахувати транзити": "Calcular tránsitos",
    "Рахую транзити на рік уперед...": "Calculando los tránsitos del año que viene...",
    "Оберіть дату й натисніть «Розрахувати транзити». Буде небо на цю дату відносно вашої карти і таймлайн "
    "транзитів на 12 місяців уперед. Підрозділи з'являться в лівій панелі.":
        "Elige una fecha y pulsa «Calcular tránsitos». Verás el cielo en esa fecha comparado con tu carta y una línea "
        "de tiempo de tránsitos para los próximos 12 meses. Las partes aparecerán en el panel de la izquierda.",
    "{name} — транзити на {day}": "{name}: tránsitos del {day}",
})


# --- «Pronósticos» → «Revolución solar» (28.12.2026, etapa 5, parte 6; la lectura la arma es_solar) --------------
add({
    "Соляр": "Revolución solar",
    "Рік і підсумок": "Año y resumen",
    "Рік від одного дня народження до наступного.": "El año que va de un cumpleaños al siguiente.",
    "Соляр на рік, що містить дату": "Revolución solar del año que incluye la fecha",
    "Соляр діє від одного дня народження до наступного.":
        "Una revolución solar abarca desde un cumpleaños hasta el siguiente.",
    "Де ви зустрічали цей день народження": "Dónde pasaste este cumpleaños",
    "Там, де народилися": "Donde naciste",
    "В іншому місті": "En otra ciudad",
    "Доми соляра залежать від місця, де ви зустрічаєте день народження.":
        "Las casas de la revolución solar dependen del lugar donde pasas tu cumpleaños.",
    "Місто для соляра": "Ciudad de la revolución solar",
    "Уточніть місто соляра": "Elige la ciudad",
    "Введіть назву міста. Поки місто не вибрано, соляр рахується для місця народження.":
        "Escribe el nombre de la ciudad. Mientras no elijas una, la revolución solar se calcula para tu lugar de "
        "nacimiento.",
    "Розрахувати соляр": "Calcular revolución solar",
    "Рахую соляр...": "Calculando la revolución solar...",
    "Оберіть дату й місто та натисніть «Розрахувати соляр». Соляр описує рік від одного дня народження до "
    "наступного. Підрозділи з'являться в лівій панелі.":
        "Elige una fecha y una ciudad y pulsa «Calcular revolución solar». La revolución solar describe el año que va "
        "de un cumpleaños al siguiente. Las partes aparecerán en el panel de la izquierda.",
    TN.SOLAR_LOCKED:
        "Sin la hora exacta de nacimiento no se puede calcular la revolución solar. El momento en que el Sol vuelve a "
        "su grado depende de la posición exacta del Sol al nacer. Sin la hora, ese momento se desplaza tantas horas "
        "como las que no conoces, y con él se desplazan el Ascendente y las casas del año. Cuando conozcas la hora, "
        "escríbela en «✏️» y la revolución solar estará disponible.",
})


# --- «Pronósticos» → «Año por meses» (28.12.2026, etapa 5, parte 8; la lectura la arma es_year en español)
import texts_year as TYR  # noqa: E402
import texts_year_es as TYS  # noqa: E402

add({
    TYR.TITLE: TYS.TITLE,
    TYR.OVERVIEW_LABEL: TYS.OVERVIEW_LABEL,
    TYR.LEAD: TYS.LEAD,
    TYR.DAY_LABEL: TYS.DAY_LABEL,
    TYR.DAY_HELP: TYS.DAY_HELP,
    TYR.CITY_LABEL: TYS.CITY_LABEL,
    TYR.BUTTON: TYS.BUTTON,
    TYR.SPINNER: TYS.SPINNER,
    "Введіть назву міста. Поки місто не вибрано, огляд рахується для місця народження.": TYS.CITY_NOT_CHOSEN,
    f"Оберіть дату й натисніть «{TYR.BUTTON}». Огляд охоплює рік від дня народження до наступного "
    "й рахує соляр і транзити сам — окремо їх рахувати не потрібно.": TYS.EMPTY,
    "{name} — рік по місяцях {years}, {place}": "{name}: año por meses {years}, {place}",
    "{name} — рік по місяцях {years}": "{name}: año por meses {years}",
})


# --- «Pronósticos» → «Progresiones» (28.12.2026, etapa 5, parte 9; la lectura la arma es_progressions en español)
import texts_progressions as TPR  # noqa: E402
import texts_progressions_es as TPR_ES  # noqa: E402

add({
    TPR.TITLE: TPR_ES.TITLE,
    TPR.OVERVIEW_LABEL: TPR_ES.OVERVIEW_LABEL,
    TPR.LEAD: TPR_ES.LEAD,
    TPR.DAY_LABEL: TPR_ES.DAY_LABEL,
    TPR.DAY_HELP: TPR_ES.DAY_HELP,
    TPR.BUTTON: TPR_ES.BUTTON,
    TPR.SPINNER: TPR_ES.SPINNER,
    TPR.EMPTY: TPR_ES.EMPTY,
    TPR.WHEEL_TAB: TPR_ES.WHEEL_TAB,
})


# --- «Pronósticos» → «Por dónde empezar» (28.12.2026, etapa 5, parte 10; la página enumera los seis pronósticos)
import texts_forecasts_es as TF_ES  # noqa: E402

add({
    TF.OVERVIEW: TF_ES.OVERVIEW,
    TF.LEAD: TF_ES.LEAD,
    TF.START: TF_ES.START,
    TF.OPEN: TF_ES.OPEN,
    TF.PICK_LABEL: TF_ES.PICK_LABEL,
    TF.PICK_HINT: TF_ES.PICK_HINT,
    TF.PICK_HELP: TF_ES.PICK_HELP,
    **{_uk[:1].upper() + _uk[1:]: TF_ES.TAGLINE[_k][:1].upper() + TF_ES.TAGLINE[_k][1:] for _k, _uk in TF.TAGLINE.items()},
    f"({TF.LOCKED})": f"({TF_ES.LOCKED})",
    f"({TF.NO_TIME})": f"({TF_ES.NO_TIME})",
})
