"""English interface of the app (stage 3 of the English version, 21.12.2026).

UI maps the Ukrainian text the app shows to its English version; i18n.py applies it at display time.
Keys are exact Ukrainian strings — taken from the source constants wherever they exist, so a key follows the
Ukrainian text when it changes — or templates with {name} (the values are filled in and translated too;
{n}, {day}, {year}… match numbers only). Short keys also replace the same phrase inside longer text and HTML,
whole words only. Voice: plain, warm, second person ("you"), the same as the English site.
What isn't translated yet is hidden in the English app (app.py, EN), not shown in Ukrainian.
"""
import brand
import cards
import chart_style
import interpret
import natal_core as nc
import notime
import site_menu
import sky_panel
import sky_today
import texts_access as TA
import texts_month as TMO
import texts_month_en as TMO_EN
import texts_year as TYR
import texts_year_en as TYE
import texts_progressions as TPR
import texts_progressions_en as TPR_EN
import texts_forecasts_en as TF_EN
import texts_transits_en as TT_EN
import texts_core as TC
import texts_forecasts as TF
import share_card
import texts_minor
import texts_notime as TN
import texts_library_en as L
import texts_search as TSE
import texts_synastry as TSY
import texts_retro as TRT
import texts_retro_en as TRT_EN
import why as W
import wheel_map

UI = {}


def add(pairs):
    for uk, en in pairs.items():
        UI[uk] = en


# --- names: planets, signs, phases, weekdays, months --------------------------------------------------------

SIGNS = {"Ari": "Aries", "Tau": "Taurus", "Gem": "Gemini", "Can": "Cancer", "Leo": "Leo", "Vir": "Virgo",
         "Lib": "Libra", "Sco": "Scorpio", "Sag": "Sagittarius", "Cap": "Capricorn", "Aqu": "Aquarius",
         "Pis": "Pisces"}
SIGN_UK = {"Ari": "Овен", "Tau": "Телець", "Gem": "Близнюки", "Can": "Рак", "Leo": "Лев", "Vir": "Діва",
           "Lib": "Терези", "Sco": "Скорпіон", "Sag": "Стрілець", "Cap": "Козеріг", "Aqu": "Водолій", "Pis": "Риби"}
PLANETS = {"sun": "Sun", "moon": "Moon", "mercury": "Mercury", "venus": "Venus", "mars": "Mars",
           "jupiter": "Jupiter", "saturn": "Saturn", "uranus": "Uranus", "neptune": "Neptune", "pluto": "Pluto",
           "mean_north_lunar_node": "North Node", "chiron": "Chiron", "mean_lilith": "Lilith"}
for _k, _uk in interpret._NAMES.items():
    UI[_uk] = PLANETS[_k]
for _k, _uk in SIGN_UK.items():
    UI[_uk] = SIGNS[_k]
for _k, _loc in interpret.SIGN_LOC.items():
    UI[_loc] = "in " + SIGNS[_k]
    UI[_loc[0].upper() + _loc[1:]] = "In " + SIGNS[_k]
add({"Асцендент": "Ascendant", "Десцендент": "Descendant", "Південний вузол": "South Node",
     "асцендент": "Ascendant", "ретроградний": "retrograde", "ретроградна": "retrograde"})

PHASES_EN = ["New Moon", "Waxing crescent", "First quarter", "Waxing gibbous", "Full Moon", "Waning gibbous",
             "Last quarter", "Waning crescent"]
PHASE_MOOD_EN = [
    "A time for quiet intentions: a good moment to plan something new without rushing to show it.",
    "What you planned starts to break through. It helps to take a first small step.",
    "A time for decisions and action: obstacles show what needs adjusting.",
    "Things are gaining strength. A good time to refine and finish.",
    "Everything is in plain view: results, feelings, relationships. A time to notice what has worked out.",
    "A time to share: experience, what you've made, gratitude.",
    "A time to review: what to keep and what to let go.",
    "A time to rest and take stock before a new cycle.",
]
for _uk, _en in zip(sky_today.PHASES, PHASES_EN):
    UI[_uk] = _en
for _uk, _en in zip(sky_today.PHASE_MOOD, PHASE_MOOD_EN):
    UI[_uk] = _en
MOON_MOOD_EN = {
    "Ari": "more fire and impatience; a good day to start things.",
    "Tau": "you want calm, good food and things you can rely on.",
    "Gem": "thoughts and conversations run faster; everything new is interesting.",
    "Can": "you're drawn home and to your own people; feelings are more delicate.",
    "Leo": "you want warmth, play and attention.",
    "Vir": "a good day to tidy up and take care of details.",
    "Lib": "harmony, beauty and agreements matter.",
    "Sco": "feelings run deeper; you're drawn to the truth and to time alone.",
    "Sag": "you want space, meaning and travel.",
    "Cap": "a good day to plan and do serious work.",
    "Aqu": "you're drawn to friends, ideas and the unusual.",
    "Pis": "more dreaminess and sensitivity; good for creative work and rest.",
}
for _k, _uk in sky_today.MOON_MOOD.items():
    UI[_uk] = MOON_MOOD_EN[_k]
for _uk, _en in zip(sky_panel.WEEKDAYS, ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday",
                                          "Sunday"]):
    UI[_uk] = _en
MONTHS_GEN = ["січня", "лютого", "березня", "квітня", "травня", "червня", "липня", "серпня", "вересня", "жовтня",
              "листопада", "грудня"]
MONTHS_EN = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October",
             "November", "December"]
for _uk, _en in zip(MONTHS_GEN, MONTHS_EN):
    UI["{day} " + _uk] = _en + " {day}"
    UI["{day} " + _uk + " {year}"] = _en + " {day}, {year}"
    UI["{day} " + _uk + " {year} р."] = _en + " {day}, {year}"

THOUGHTS_EN = [
    "A birth chart isn't a verdict but a map: it shows the terrain, and you choose the road.",
    "Every planet in your chart is part of you, and none is unnecessary: even the hardest one becomes a support in time.",
    "A tense aspect isn't a breakdown but an engine: that's where strength for growth gathers.",
    "Every month the Moon passes through all the signs — and moods have the same right to change.",
    "It helps to notice what fills you up and what drains you: that's the most accurate daily horoscope.",
    "A retrograde period isn't a time for fear but for returning to unfinished things.",
    "Saturn reminds you: what's built slowly stands for a long time.",
    "Jupiter reminds you: generosity toward yourself is also a form of wisdom.",
    "An empty house in the chart doesn't mean emptiness in life — it's just quieter there.",
    "The New Moon is good for quiet intentions, and the Full Moon for noticing what has already grown.",
    "The Ascendant is the door you walk into the world through; behind it are many more rooms.",
    "An element that's scarce in your chart isn't a flaw but a place worth visiting now and then.",
    "Venus is about what we value; notice where your attention and tenderness go.",
    "Mars isn't only anger but also an honest “I want.” It does well when it can move.",
    "Mercury reminds you: words carry weight, and the pause before them is a word too.",
    "Chiron shows a wound that can heal others when it's cared for.",
    "Neptune blurs boundaries — so keep something solid next to the dream.",
    "Uranus brings the unexpected to make room for what's alive.",
    "Pluto is about deep change: what you let go of frees up strength.",
    "The Sun doesn't compare itself with other stars — it simply shines.",
    "Transits are like the weather: you don't choose it, but you can dress for the season.",
    "The best reading is the one where you recognize yourself and feel supported.",
    "An opposition in the chart is two banks of one river; the bridge between them is built over years.",
    "A trine brings an ease that's worth noticing rather than taking for granted.",
    "Every phase of the Moon passes — and so does every hard day.",
    "There's one birth chart but countless readings of it: over the years you see something new in it.",
    "Thank your strengths as carefully as you work on your areas of growth.",
    "The sky is different every day, and your chart is a constant point of reference.",
    "Slow planets move over years: big changes don't have to happen in a single day.",
    "Astrology is a language of symbols, not a science; its value lies in what it helps you notice.",
    "Rest is part of the cycle too: even the Sun sets every evening.",
]
for _uk, _en in zip(sky_today.THOUGHTS, THOUGHTS_EN):
    UI[_uk] = _en

HOUSE_TOPIC_EN = {
    1: "you yourself, your body and how you come across", 2: "money, possessions and self-worth",
    3: "conversations, studies and the people close by", 4: "home, family and roots",
    5: "creativity, love and joy", 6: "work, everyday routine and health",
    7: "partnership and close relationships", 8: "shared resources, trust and deep change",
    9: "worldview, learning, travel and the search for meaning", 10: "calling, career and reputation",
    11: "friends, communities and plans for the future", 12: "rest, solitude and the inner world",
}
for _n, _uk in sky_today.HOUSE_TOPIC.items():
    UI[_uk] = HOUSE_TOPIC_EN[_n]


def nth(n):
    return f"{n}{'th' if 10 <= n % 100 <= 20 else {1: 'st', 2: 'nd', 3: 'rd'}.get(n % 10, 'th')}"


for _n in range(1, 13):
    UI[f"{_n}-й дім"] = f"{nth(_n)} house"
    UI[f"ваш {_n}-й дім"] = f"your {nth(_n)} house"

# --- brand, header, menu -----------------------------------------------------------------------------------

add({
    brand.BRAND_TAGLINE: "your birth chart, explained",
    f"{brand.BRAND_NAME} — {brand.BRAND_TAGLINE}": f"{brand.BRAND_NAME} — your birth chart, explained",
    brand.HERO_TITLE: "The sky at the moment you were born",
    brand.HOME_BUTTON: "Home",
    "На головну сторінку": "To the home page",
    "на головну сторінку": "to the home page",
    "Тема сайту": "Site theme",
    "Світла тема": "Light theme",
    "Темна тема": "Dark theme",
    "Світла": "Light",
    "Темна": "Dark",
    "Меню": "Menu",
    site_menu.BUTTON_HINT: "Site menu: settings and help",
    "Меню сайту": "Site menu",
    site_menu.CLOSE_HINT: "Close menu",
    site_menu.SECTION_PAGES: "Sections",
    site_menu.SEARCH_LABEL: "Search the reading",
    site_menu.SEARCH_OFF_HINT: "Search will appear once you've made your chart.",
    site_menu.GLOSSARY_LABEL: "Glossary",
    "Словник термінів: пояснення слів із тлумачення.": "Glossary: what the words in the reading mean.",
    site_menu.SETTINGS_LABEL: "Settings",
    "Система домів, колесо карти, читання, збережені карти.": "House system, chart wheel, reading, saved charts.",
    site_menu.ABOUT_LABEL: "About & help",
    "Що це за сайт, де що на сторінці, як читати тлумачення, де зберігаються дані.":
        "What this site is, where things are on the page, how to read it, where your data is kept.",
    site_menu.ABOUT_TITLE: f"About {brand.BRAND_NAME}",
    "Конфіденційність": "Privacy",
    "Які дані вводите, де вони зберігаються й як їх видалити.":
        "What you enter, where it's stored and how to delete it.",
    "Умови користування": "Terms of Use",
    "Що це за сайт, чого він не замінює, точність, відповідальність.":
        "What this site is, what it doesn't replace, accuracy, responsibility.",
    "Політика конфіденційності": "Privacy Policy",
    site_menu.THEME_NOTE: "The page will reload for a moment; your open chart and step stay put.",
    "Думка дня": "Thought of the day",
    "думка дня": "thought of the day",
    "Сховати": "Hide",
    "Показати панель «Карти»": "Show the Charts panel",
    "Сховати панель «Карти»": "Hide the Charts panel",
    "Карти": "Charts",
    "↩ Назад до кола": "↩ Back to the wheel",
    "Рік": "Year",
    "{year}-ті": "{year}s",
    "Enter — застосувати": "Press Enter to apply",
    'content: "дд"': 'content: "dd"',
    'content: "мм"': 'content: "mm"',
    'content: "рррр"': 'content: "yyyy"',
    'content: "гг"': 'content: "hh"',
    'content: "хх"': 'content: "mm"',
    "Калькулятори й календарі": "Calculators & calendars",
    site_menu.MOON_PAGE_LABEL: "Moon calendar for {year}, day by day",
})

# --- sky panel ---------------------------------------------------------------------------------------------

add({
    "Небо сьогодні": "Sky today",
    "Місяць, Сонце й планети": "Moon, Sun and planets",
    "Календар Місяця": "Moon calendar",
    "Ваш день": "Your day",
    "головний транзит до вашої карти": "the main transit to your chart",
    "найближчі фази": "upcoming phases",
    "Місяць {loc}": "Moon {loc}",
    "Сонце {loc}": "Sun {loc}",
    "{phase}. Місяць {moon}, Сонце {sun}": "{phase}. Moon {moon}, Sun {sun}",
    "Місяць {loc}:": "Moon {loc}:",
    "Сонце {loc}.": "Sun {loc}.",
    "У вашій карті Місяць сьогодні проходить": "In your chart, today the Moon is passing through the",
    ": {topic}.": ": {topic}.",
    "Ретроградні:": "Retrograde:",
    "Їхні теми корисно переглядати й доводити до ладу, а не починати з нуля.":
        "Their themes are worth reviewing and finishing rather than starting from scratch.",
    "Ретроградних планет сьогодні немає.": "No planets are retrograde today.",
    "Молодик": "New Moon", "Перша чверть": "First quarter", "Повня": "Full Moon", "Остання чверть": "Last quarter",
    "{event} — {date}": "{event} — {date}",
    "— {date}, Місяць {loc}": "— {date}, Moon {loc}",
    "— {date}, Місяць {loc} · ваш {n}-й дім": "— {date}, Moon {loc} · your house {n}",
    sky_today.MOON_NOTE: "Dates are in Universal Time, accurate to the day.",
    "Не вдалося порахувати цей блок.": "This block couldn't be calculated.",
    "з’явиться, коли побудуєте карту": "appears once you've made your chart",
})

# --- start page and form -------------------------------------------------------------------------------------

add({
    cards.WELCOME_HTML: cards.WELCOME_HTML.replace(
        cards.WELCOME_HTML[cards.WELCOME_HTML.index('<p class="nc-lead">') + 19:cards.WELCOME_HTML.index("</p>")],
        "A birth chart is a map of the sky at the moment you were born. A careful, gentle reading helps you find "
        "what you can lean on and where you can grow, and shows the themes your new year brings."),
    "Ілюстрація колеса натальної карти": "Illustration of a birth chart wheel",
    "Ілюстрація. Ваше коло з’явиться, щойно ви побудуєте карту.":
        "Illustration. Your own wheel will appear once you make your chart.",
    "Нова карта": "New chart",
    "Ім'я": "Name",
    "Без імені": "No name",
    "День народження": "Date of birth",
    "Дата": "Date",
    "Час": "Time",
    "Місцевий час народження, як у документах.": "Local time of birth, as on your birth certificate.",
    "Місце народження": "Place of birth",
    "Малих сіл у базі немає. Для них введіть координати вручну або виберіть найближче велике місто.":
        "Small villages aren't in the database. For them, enter the coordinates or pick the nearest large town.",
    "Місто з бази": "City from the list",
    "Координати вручну": "Coordinates",
    "Місто": "City",
    "Українською або латиницею.": "In English, as on a map.",
    "Координати (широта, довгота)": "Coordinates (latitude, longitude)",
    "Назва місця (для підпису на карті)": "Place name (for the chart label)",
    "Щоб побудувати карту, заповніть: {missing}.": "To make your chart, fill in: {missing}.",
    "дату": "date", "час": "time", "місто": "city", "координати": "coordinates",
    "Побудувати карту": "Make my chart",
    cards.START_HINT: "Enter the time as on your birth certificate: we'll work out the time zone and daylight saving "
                      "ourselves. Small village not in the list? Choose “Coordinates.”",
    "Уточніть місто": "Pick your city",
    "Оберіть або почніть вводити": "Choose or start typing",
    "Раніше введені": "Entered before",
    "Дані, з якими ви вже будували карти на цьому пристрої. Зберігаються лише тут. Оберіть запис, щоб заповнити ним поля.":
        "Details you've already used on this device. They're stored only here. Pick one to fill in the form.",
    "— оберіть зі списку —": "— choose from the list —",
    "Місто не знайдено (шукаю міста з населенням понад 15 000). Спробуйте латиницею, сусіднє велике місто або оберіть «Координати вручну».":
        "City not found (the list has towns with more than 15,000 people). Try a nearby large town or choose "
        "“Coordinates.”",
    "🕰️ Часовий пояс і координати": "🕰️ Time zone and coordinates",
    "Часовий пояс": "Time zone",
    "Автоматика враховує історію часу в місті. Якщо ви точно знаєте, який час діяв, вкажіть його самі.":
        "The automatic setting takes the city's time history into account. If you know exactly which time was "
        "in use, set it yourself.",
    "Визначити автоматично": "Detect automatically",
    "Вибрати зону зі списку": "Choose a zone from the list",
    "Вказати зміщення від UTC вручну": "Enter the UTC offset",
    "Зона (почніть вводити назву, наприклад Warsaw)": "Zone (start typing, e.g. London)",
    "Напрям": "Direction",
    "на схід від Гринвіча (+)": "east of Greenwich (+)",
    "на захід від Гринвіча (−)": "west of Greenwich (−)",
    "Години": "Hours",
    "Хвилини": "Minutes",
    "Система домів: {system}. Змінити її, кольори й мову колеса можна в «Налаштування».":
        "House system: {system}. You can change it and the wheel colors in Settings.",
    "Зміщення від UTC на момент народження": "UTC offset at birth",
    "Координати": "Coordinates",
    "Рахую карту...": "Calculating your chart...",
    "лишилося ≈": "about",
    "&nbsp;с": "&nbsp;s left",
    "ще трохи…": "almost there…",
    "Відкриваю вашу карту…": "Opening your chart…",
    "🕰️ Часовий пояс задано вручну: {shown}. Він збережеться разом із цією картою. Якщо це дані іншої людини, перевірте пояс у «🕰️ Часовий пояс і координати».":
        "🕰️ Time zone set manually: {shown}. It will be saved with this chart. If these are someone else's "
        "details, check the zone under “Time zone and coordinates.”",
    "Цей місцевий час не існував: того дня годинник перевели вперед. Перевірте час народження, карту для такого часу побудувати не можна.":
        "This local time didn't exist: clocks went forward that day. Check the birth time — a chart can't be "
        "made for it.",
    "Дані про час у цей період приблизні (війна або зміна влади). Якщо знаєте точніше, оберіть часовий пояс вручну.":
        "Time records for this period are approximate (war or a change of government). If you know better, "
        "set the time zone manually.",
    "Цього дня годинник переводили назад, тому такий час був двічі. Який саме?":
        "Clocks went back that day, so this time happened twice. Which one?",
    "Перший раз, до переведення ({offset})": "The first time, before the change ({offset})",
    "Другий раз, після переведення ({offset})": "The second time, after the change ({offset})",
    "⚠️ Для дат до 1970 р. звіряйте місцевий час з архівними даними: історія часу в багатьох місцях складна. Помилка в годину зсуває асцендент приблизно на 15°.":
        "⚠️ For dates before 1970, check the local time against records: the history of time is complicated in "
        "many places. An error of one hour shifts the Ascendant by about 15°.",
    "Не вдалося порахувати карту для цих даних. Перевірте дату (від 1850 до 2100 року), час і місце народження.":
        "Couldn't calculate a chart for these details. Check the date (1850 to 2100), time and place of birth.",
    "Повернутися до попередньої карти": "Back to the previous chart",
    "Зберегти попередню карту": "Save the previous chart",
    "Побудувати нову карту, а попередню не зберігати": "Make the new chart without saving the previous one",
    "Попередня карта «{label}» збережена. Нова карта її не змінить.":
        "Your previous chart “{label}” is saved. The new chart won't change it.",
    "Попередньої карти «{label}» немає серед збережених. Поки ви не збережете її, вона є лише на цій відкритій сторінці: після оновлення сторінки чи зміни теми вона зникне.":
        "Your previous chart “{label}” isn't saved. Until you save it, it exists only on this open page: it "
        "will disappear if you reload the page or change the theme.",
    "Можна зберегти до {n} карт. Коли ви {when}, зі списку зникне найдавніша: {items}.":
        "You can save up to {n} charts. When you {when}, the oldest will drop off the list: {items}.",
    "побудуєте нову карту": "make a new chart",
    "збережете попередню карту": "save the previous chart",
    "Карта «{label}» уже є серед збережених, але {differs}. Щоб зберегти обидві, змініть ім'я нової карти, наприклад додайте прізвище. Щоб виправити збережену карту, відкрийте її й натисніть рядок з ✏️ у панелі карти.":
        "A chart called “{label}” is already saved, but {differs}. To keep both, change the new chart's name — "
        "add a surname, for example. To correct the saved chart, open it and click the ✏️ line in the chart "
        "panel.",
    "для іншого місця": "for a different place",
    "з іншим часовим поясом": "with a different time zone",
    "📍 Місце за координатами {lat}, {lng}. Найближче місто з бази: {near}. Часовий пояс визначено за самими координатами, а історичні правила часу взято за цим містом.":
        "📍 Place by coordinates {lat}, {lng}. Nearest city in the list: {near}. The time zone comes from the "
        "coordinates themselves, and the historical time rules from that city.",
    "До найближчого міста з бази понад 100 км, тому історичні правила часу не застосовуються. Перевірте координати і, за потреби, вкажіть часовий пояс вручну.":
        "The nearest city in the list is more than 100 km away, so historical time rules don't apply. Check the "
        "coordinates and, if needed, set the time zone manually.",
    "Введіть координати місця народження. {help}": "Enter the coordinates of your place of birth. {help}",
    "Місто за полярним колом: система домів «{system}» там математично не існує, тому куспіди домів пораховано за системою Порфирія. Асцендент і MC правильні. Можна обрати «Рівнодомну» або «Цілі знаки» в налаштуваннях.":
        "This place is beyond the polar circle: the {system} house system doesn't exist there mathematically, "
        "so the house cusps are calculated with Porphyry. The Ascendant and MC are correct. You can choose "
        "Equal or Whole Sign in Settings.",
})

# --- house systems, settings ---------------------------------------------------------------------------------

HOUSE_SYSTEMS_EN = {"Плацидус": "Placidus", "Кох": "Koch", "Рівнодомна (Equal)": "Equal",
                    "Цілі знаки (Whole Sign)": "Whole Sign", "Регіомонтан": "Regiomontanus", "Кампанус": "Campanus",
                    "Порфирій": "Porphyry"}
add(HOUSE_SYSTEMS_EN)
add({"Порфирія": "Porphyry", "Рівнодомну": "Equal", "Цілі знаки": "Whole Sign"})
add({
    "Налаштування": "Settings",
    "Зберігаються самі · діють для всіх ваших карт": "Saved automatically · apply to all your charts",
    "Розрахунок": "Calculation",
    "Система домів": "House system",
    "Найпоширеніша. Радимо, якщо не знаєте, що обрати.": "The most widely used. Choose it if you're not sure.",
    "Близька до Плацидуса, інакше ділить проміжні доми.": "Close to Placidus, but divides the in-between houses "
                                                         "differently.",
    "Доми по 30° від асцендента. Працює на будь-якій широті.": "Houses of 30° each from the Ascendant. Works at "
                                                              "any latitude.",
    "Один знак — один дім. Найдавніша система, працює на будь-якій широті.":
        "One sign, one house. The oldest system; works at any latitude.",
    "Середньовічна система, її часто беруть у хорарній астрології.":
        "A medieval system, often used in horary astrology.",
    "Ділить на рівні частини перший вертикал (коло через схід, зеніт і захід).":
        "Divides the prime vertical (the circle through east, zenith and west) into equal parts.",
    "Аспекти: з'єднання, секстиль, квадрат, тригон і опозиція — п'ять основних. Окремо показано мінорні: квінтиль і напівсекстиль з орбісом до 1,5°. Усі аспекти рахує бібліотека розрахунку.":
        "Aspects: conjunction, sextile, square, trine and opposition — the five major ones. The minor quintile "
        "and semi-sextile are shown separately, with an orb of up to 1.5°. All aspects are calculated by the "
        "astronomy library.",
    "Колесо карти": "Chart wheel",
    "Кольори колеса": "Wheel colors",
    "Читання": "Reading",
    "Відкривати коротку версію тлумачення": "Open the short version of the reading",
    "Збережені карти": "Saved charts",
    "Зберігаються лише на цьому пристрої. Видалену карту повернути можна, лише ввівши дані знову.":
        "Stored only on this device. A deleted chart can only be restored by entering the details again.",
    "Поки немає жодної збереженої карти: карта зберігається, щойно ви її побудуєте.":
        "No saved charts yet: a chart is saved as soon as you make it.",
    "Видалити": "Delete",
    "Карта зникне зі списків «Ваші карти», «Раніше введені» й «Сумісність з».":
        "The chart will disappear from “Your charts” and “Entered before.”",
    "Так, видалити цю карту": "Yes, delete this chart",
    "Видалити всі збережені карти": "Delete all saved charts",
    "Так, видалити всі": "Yes, delete all",
    "Усього збережено карт: {n}.": "Charts saved: {n}.",
    "Збережені розрахунки": "Saved calculations",
    "Транзити, рік по місяцях і сумісність, які ви рахували. Відкрити знову — на сторінці «Транзити», «Рік по місяцях» чи «Сумісність» («Раніше пораховані»).":
        "Transits, year-by-month and compatibility calculations you've made. To open one again, go to the "
        "“Transits”, “Year by month” or “Compatibility” page (“Calculated before”).",
    "Поки немає жодного: розрахунок зберігається, щойно ви його зробите.": "None yet: a calculation is saved as soon as you make it.",
    "Так, видалити цей розрахунок": "Yes, delete this calculation",
    "Видалити всі збережені розрахунки": "Delete all saved calculations",
    "Так, видалити всі розрахунки": "Yes, delete all calculations",
    "Попередній перегляд": "Preview",
    "Як сторінку побачить відвідувач без оплати (поки оплати немає).": "How a visitor without a subscription sees "
                                                                       "the page.",
    TA.MODE_LABEL: "Free version",
    TA.MODE_HELP: ("Shows the page as a visitor without a subscription sees it: the chart and the whole reading are open; "
                   "transits show the graphs, dates and one sample reading; the solar return and compatibility are "
                   "locked. Your calculations don't change."),
    "Розрахунок положень: Swiss Ephemeris (через Kerykeion). Міста й часові пояси — офлайн, без інтернету. Часовий пояс конкретної карти змінюється в даних народження, а не тут.":
        "Positions are calculated with the Swiss Ephemeris (via Kerykeion). Cities and time zones work offline. "
        "A chart's own time zone is changed in its birth details, not here.",
    "← До даних народження": "← Back to birth details",
    "Ваш браузер зараз не дозволяє сайту зберігати дані (наприклад, у приватному режимі). Карти й налаштування діятимуть, доки відкрита ця вкладка, а потім зникнуть.":
        "Your browser isn't letting the site store data right now (in private mode, for example). Charts and "
        "settings will work while this tab is open and then disappear.",
})
for _k, _uk in chart_style.THEMES.items():
    UI[_uk] = {"Кольори сайту": "Site colors", "Класична": "Classic", "Темна": "Dark",
               "Чорно-біла": "Black & white"}[_uk]

# --- left panel, route, steps -------------------------------------------------------------------------------

add({
    "Ваші карти": "Your charts",
    "Ваші карти · {n}": "Your charts · {n}",
    "Карти, які ви вже будували на цьому пристрої. Клік — і відкривається інша карта.":
        "Charts you've made on this device. Click one to open it.",
    "Побудувати нову карту": "Make a new chart",
    "✏️ Змінити дані": "✏️ Edit details",
    TSE.FAV_TITLE: "Favorites",
    TSE.FAV_EMPTY: "Items you mark with a star ☆ will appear here. The star is in the top-right corner of each "
                   "item in the reading.",
    TSE.FAV_UNSAVED: "Stars appear once the chart is saved in “Your charts”.",
    "Додати до обраного": "Add to favorites",
    "Прибрати з обраного": "Remove from favorites",
    "Крок маршруту": "Step",
    "Оберіть крок": "Choose a step",
    "Крок {num} з {total} · {title}": "Step {num} of {total} · {title}",
    "Крок {num} / {total} · ≈ {minutes} хв читання": "Step {num} / {total} · ≈ {minutes} min read",
    "{group} · {label}": "{group} · {label}",
    "Тлумачення": "Reading",
    "▾ Тлумачення": "▾ Reading",
    "▸ Тлумачення": "▸ Reading",
    "Коло й таблиці": "Wheel and tables",
    "Портрет карти": "Chart portrait",
    "Коло й таблиці: де стоять планети →": "Wheel and tables: where the planets are →",
    "Відкрити": "Open",
    "Відкрити розділ; ще клік — згорнути": "Open the section; click again to collapse",
    "Відкрити розділ; ще клік — згорнути (тут відкритий крок)": "Open the section; click again to collapse "
                                                                "(the open step is here)",
    "Відкрити (тут відкритий крок)": "Open (the open step is here)",
    "Обсяг тексту": "Text length",
    "Коротко": "Short",
    "Повністю": "Full",
    "Коротке читання: у кожному пункті лишаються перше речення, головна думка (жирним) і практичний крок. «Повністю» — увесь текст. PDF завжди повний.":
        "Short reading: each item keeps its first sentence, the main idea (in bold) and a practical step. "
        "“Full” shows all the text.",
    TF.TOC_LABEL: "In this step",
    "У цьому кроці · {n}": "In this step · {n}",
    "Далі: {label} →": "Next: {label} →",
    "← {label}": "← {label}",
    "Назвіть цю карту — так її легше знайти серед «Ваших карт».":
        "Give this chart a name — it'll be easier to find among “Your charts.”",
    "Ім'я для цієї карти": "Name for this chart",
    "Наприклад, Олена": "For example, Emma",
    "Зберегти ім'я": "Save name",
    "Збережено: {name}": "Saved: {name}",
    "Колесо карти і таблиці: де стоять планети, куспіди домів і аспекти між планетами.":
        "The chart wheel and tables: where the planets are, the house cusps and the aspects between planets.",
    "Планети": "Planets",
    "Куспіди домів": "House cusps",
    "Аспекти": "Aspects",
    "⬇️ Повна карта (SVG)": "⬇️ Full chart (SVG)",
    "На сторінці показано чисте коло. У файлі SVG — повна карта: коло, списки планет і домів та сітка аспектів.":
        "The page shows a clean wheel. The SVG file has the full chart: the wheel, lists of planets and houses, "
        "and the aspect grid.",
    texts_minor.TABLE_TITLE: "Minor aspects (quintile, semi-sextile)",
    texts_minor.TABLE_EMPTY: "No quintiles or semi-sextiles within 1.5° in this chart.",
    wheel_map.HINT: "Click a planet, a house number or an aspect line to open its text.",
    W.TITLE: "Why this?",
    W.PDF_TITLE: "Why this:",
    "Правило:": "Rule:",
    W.NOTE: "Positions, houses and aspects are calculated with the Swiss Ephemeris library; the rule is the one "
            "used in the text above.",
    cards.STEPS_TITLE: "What helps:",
    # картинка карти на «Портреті» (21.12.2026)
    share_card.UI_SHARE: "Share",
    share_card.UI_SHARE_HINT: "Send the picture to another app: a messenger, email, notes",
    share_card.UI_SHARE_TEXT: "My birth chart",
    share_card.UI_WAIT: "Drawing your chart picture…",
    share_card.UI_SAVE: "Download",
    share_card.UI_SAVE_HINT: "Save the picture to your device (PNG)",
    share_card.UI_ZOOM_HINT: "Click to open it larger",
    share_card.UI_ZOOM_CLOSE: "Close",
    "Не знайдено Microsoft Edge чи Google Chrome: вони потрібні, щоб зробити картинку.":
        "Microsoft Edge or Google Chrome wasn't found: one of them is needed to make the picture.",
    "Браузер не створив картинку. Подробиці: ": "The browser didn't create the picture. Details: ",
    "Показати всі пункти (ще {n})": "Show all items ({n} more)",
    "Згорнути": "Collapse",
})

# --- about, disclaimer ----------------------------------------------------------------------------------------

ABOUT_EN = f"""**{brand.BRAND_NAME}** — your birth chart, explained. From your date, time and place of birth, the
site draws a map of the sky and explains it in plain words: what you can lean on, what comes easily and where
you can grow.

#### What's here in English

- **Reading** — each planet in its sign and house, and each house of your chart.
- **Wheel and tables** — planet positions, house cusps and aspects.
- **Calculators & calendars** and the **Library** — separate pages of the site.

The full interpretation is being translated and will appear step by step.

#### Where things are

| Where | What's there |
|---|---|
| Left panel | “Make a new chart,” “Your charts” and the steps of the reading. On a phone, above the text |
| » at the top left | “Sky today”: today's Moon and planets, and the Moon calendar |
| Site name | The home page. Your open chart isn't lost — you can go back to it |
| “Calculators & calendars,” “Library” | Separate pages of the site. They open in place of the step |
| ☀️ / 🌙 | Site theme: light or dark |
| ☰ | Menu: settings, this help page, privacy, terms |
| ✦ | Thought of the day |

#### How to read

1. Follow the steps from the general to the details. You don't have to read everything at once.
2. “Short / Full” above a step keeps the main points or shows all the text.
3. The “In this step” list at the top of a long step jumps straight to the item you need.
4. “Why this?” under an item shows which positions in your chart it's based on.

#### Your data

Charts and settings are stored only on this device. Your birth details are sent to the server only to do the
calculation and aren't kept there. You can delete what's saved in Settings. More in the menu, under “Privacy.”

#### How we calculate

Planet positions, houses and aspects come from the Kerykeion library (Swiss Ephemeris). The texts are written
by the author and follow clear rules based on your chart's data.

#### Open source

The site's code is open under the GNU AGPL-3.0 license: [{site_menu.SOURCE_URL}]({site_menu.SOURCE_URL}).
"""
add({
    site_menu.ABOUT_MD: ABOUT_EN,
    "#### Контакти\n\n{rest}": "#### Contact\n\n{rest}",
    TC.DISCLAIMER: "This reading is based on the traditional meanings of planets, signs, houses and aspects, in the "
                   "spirit of psychological astrology. Astrology isn't a science, so take these texts as an "
                   "invitation to look at yourself, not as a verdict or a forecast: keep what resonates and let go "
                   "of the rest. If a theme touches something painful, it's worth talking it over with someone "
                   "close to you or with a therapist.",
    "📚 Словник термінів": "📚 Glossary",
})

# --- no birth time (the checkbox under the form) -------------------------------------------------------------

add({
    TN.CHECKBOX: "I don't know my birth time",
    TN.CHECKBOX_HELP: "Without a time, the Ascendant, MC and houses can't be found, so they won't be in the "
                      "reading. Everything else is shown only if it's the same at any hour of that day or of the "
                      "time range you choose below.",
})

# --- no birth time: the time range, «before / after», the chart's label and the wheel (21.12.2026) --------------

add({
    TN.RANGE_LABEL: "Approximate birth time",
    TN.RANGE_HELP: "If you know even roughly when you were born, choose a range. The narrower it is, the more of the "
                   "Moon's aspects you'll see and the more often its sign is known. The Ascendant and houses stay "
                   "unknown all the same: the Ascendant changes sign every hour or two.",
    TN.RANGE_PRESET["night"]: "At night (00:00–05:59)",
    TN.RANGE_PRESET["morning"]: "In the morning (06:00–11:59)",
    TN.RANGE_PRESET["afternoon"]: "In the daytime (12:00–17:59)",
    TN.RANGE_PRESET["evening"]: "In the evening (18:00–23:59)",
    TN.RANGE_DAY: "I have no idea (the whole day)",
    TN.RANGE_CUSTOM: "Another range",
    TN.RANGE_BAD: "The end of the range must be later than the start. The range stays within one day: if you were born "
                  "around midnight, choose a range up to 23:59 or from 00:00.",
    TN.RANGE_VALUE: "between {start} and {end}",
    TN.HALF_UNKNOWN: "I don't know",
    TN.HALF_HELP: "Even a rough answer (“in the morning”, “in the evening”) helps: then only one description is left.",
    TN.UNKNOWN: "time unknown",
    TN.BEFORE: "before {time}",
    TN.AFTER: "after {time}",
    TN.CHART_LEAD: "The chart wheel and tables: where the planets are and the aspects between them. Without a birth "
                   "time there are no houses.",
    TN.WHEEL_HINT: "Click a planet or an aspect line to open its text.",
    TN.WHEEL_NOTE: "The wheel is drawn for {mid}: without houses, the Ascendant or MC. The Moon's place on it is "
                   "approximate: over this range it travels {moon}.",
    TN.MID_NOON: "noon",
})
for _body, _gen, _name in (("Місяць", "Місяця", "Moon"), ("Сонце", "Сонця", "Sun")):
    UI[TN.HALF_LABEL.replace("{gen}", _gen)] = ("At {time} that day the " + _name +
                                                 " moved into another sign. When were you born?")
    for _sign, _loc in interpret.SIGN_LOC.items():
        UI[TN.HALF_BEFORE.replace("{body}", _body).replace("{loc}", _loc)] = (
            "Before {time} (" + _name + " " + L.SIGN_LOC[_sign] + ")")
        UI[TN.HALF_AFTER.replace("{body}", _body).replace("{loc}", _loc)] = (
            "After {time} (" + _name + " " + L.SIGN_LOC[_sign] + ")")

# --- wheel and tables -----------------------------------------------------------------------------------------

add({
    "{name} — відкрити текст": "{name} — open the text",
    "{name} — відкрити опис": "{name} — open the description",
    "Куспід {n}-го дому: {pos}": "House {n} cusp: {pos}",
    "доми: {system}": "houses: {system}",
    "Об'єкт": "Point", "Позиція": "Position", "Дім": "House", "Куспід": "Cusp",
    "Планета 1": "Planet 1", "Планета 2": "Planet 2", "Аспект": "Aspect", "Орб": "Orb",
    "Північний вузол (серед.)": "North Node (mean)", "Ліліт (серед.)": "Lilith (mean)",
    "MC (середина неба)": "MC (Midheaven)",
    "Пошук по всьому тлумаченню цієї карти: слово або тема, наприклад «гроші».":
        "Search the whole reading of this chart: a word or a topic, for example “money.”",
    "'-ті'": "'s'",
})
for _k, _uk in nc.ASPECTS_UK.items():
    UI[_uk] = {"semi-sextile": "semi-sextile", "semi-square": "semi-square", "sesquiquadrate": "sesquiquadrate",
               "biquintile": "biquintile", "quincunx": "quincunx"}.get(_k, _k)

# --- local mean time before time zones (any city, e.g. London before 1847; also the PDF's first page) -----------

add({
    "місцевий сонячний час": "local mean time",
    "У той час поясного часу тут ще не було: кожне місто жило за власним сонячним часом. "
    "Тому взято місцевий середній час за довготою міста ({offset}).":
        "There were no time zones here yet: every town kept its own solar time. "
        "So the local mean time for the town's longitude is used ({offset}).",
})

# --- PDF (22.12.2026): the English PDF has the chart and the reading ---------------------------------------------

add({
    "Підготувати PDF": "Prepare PDF",
    "У PDF потрапляють карта, тлумачення, а також транзити, сумісність, «Ваш місяць» і календар ретроградності, якщо їх пораховано чи відкривали.":
        "The PDF contains your chart, its tables and the full reading, plus transits, compatibility, “Your month” "
        "and the retrograde calendar if you've calculated or opened them.",
    "Формую PDF...": "Making the PDF...",
    "Немає даних.": "None in this chart.",          # порожня таблиця в PDF (report._table)
    TN.NO_HOUSES_TABLE: "Without a birth time there are no house cusps.",
    "⬇️ Завантажити PDF": "⬇️ Download PDF",
})
add({
    "Не знайдено Microsoft Edge чи Google Chrome: вони потрібні, щоб сформувати PDF. "
    "Завантажте карту як SVG або встановіть один із цих браузерів.":
        "Microsoft Edge or Google Chrome wasn't found: one of them is needed to make the PDF. "
        "Download the chart as SVG, or install one of these browsers.",
    "Браузер не створив PDF. Подробиці: {details}": "The browser didn't make the PDF. Details: {details}",
})


# --- «Compatibility» step (22.12.2026; texts of the reading — texts_synastry_en via en_synastry) ----------------

add({
    "Сумісність": "Compatibility",
    "Вибір пари й підсумок": "Choose a person and summary",
    "Ваша карта поруч із картою іншої людини.": "Your chart side by side with another person's.",
    TSY.PICK_LABEL: "Compatibility with",
    TSY.PICK_BUTTON: "Calculate compatibility",
    TSY.PICK_HINT: "Choose a person from your saved charts and click “Calculate compatibility.” If they're not on "
                   "the list, add their details under “Add a person” above.",
    TSY.PICK_EMPTY: "There are no other saved charts yet. Add the other person's details below — your own chart "
                    "stays open.",
    TSY.ADD_TITLE: "Add a person",
    TSY.ADD_HINT: "The details will be saved among your charts, and your own chart stays open. If the town isn't in "
                  "the database, build the person's chart with “Make a new chart” — you can enter coordinates there.",
    TSY.ADD_MISSING: "To add a person, fill in: {missing}.",
    TSY.ADD_NO_CITY: "Town not found (I search towns with more than 15,000 people). Try the English name or a "
                     "nearby larger town.",
    TSY.ADD_FAILED: "Couldn't calculate a chart for these details. Check the date (from 1850 to 2100), the time "
                    "and the town.",
    TSY.NAME_EDIT_NAME_HELP: "This is what the chart is called in lists and headings. It's saved as soon as you "
                             "change the field.",
    TSY.NAME_EDIT_SAVED: "Saved.",
    TSY.NONAME_HINT: "This chart has no name, so headings show its date and town. Give it a name in the “Name” "
                     "field — that makes it easier to find among your saved charts.",
    "Зберегти й порахувати сумісність": "Save and calculate compatibility",
    "Місцевий час народження.": "Local time of birth.",
    "дату": "date", "час": "time", "місто": "town",
    "Карти, які ви вже будували на цьому пристрої.": "Charts you've already built on this device.",
    "Рахую сумісність...": "Calculating compatibility...",
    "Раніше пораховані": "Calculated before",
    "Розрахунки, які ви вже робили для цієї карти. Клік — і розрахунок відкривається знову. "
    "Видалити — у «Налаштуваннях».":
        "Calculations you've already made for this chart. Click one to open it again. You can delete them in "
        "Settings.",
    "{a} і {b} — сумісність": "{a} and {b} — compatibility",
    "Подвійне коло": "Double wheel",
    "Коло композиту": "Composite wheel",
    "Внутрішнє коло — ваша карта, зовнішнє — карта: {name}.": "The inner wheel is your chart; the outer one is "
                                                             "{name}'s.",
    "Не вдалося побудувати карту цієї людини: {error}": "Couldn't build this person's chart: {error}",
    "Не вдалося порахувати сумісність для цієї пари. Перевірте дані народження другої людини через «Змінити дані» "
    "або спробуйте іншу систему домів.":
        "Couldn't calculate compatibility for this pair. Check the other person's birth details or try another "
        "house system.",
})


# --- «Forecasts» → «Retrograde calendar» (22.12.2026; the page itself is built in English by retro.page(..., en=True))

add({
    "Прогнози": "Forecasts",
    TRT.TITLE: TRT_EN.TITLE,
    TRT.OVERVIEW_LABEL: TRT_EN.OVERVIEW_LABEL,
    TRT.DAY_LABEL: TRT_EN.DAY_LABEL,
    TRT.SIDEBAR_SUB: TRT_EN.SIDEBAR_SUB,
    "Рахую ретроградності...": "Calculating retrogrades...",
    "{name} — календар ретроградності на {day}": "{name} — retrograde calendar from {day}",
})


# --- «Forecasts» → «Your month» (22.12.2026; the calendar itself is built in English by en_month)

add({
    TMO.TITLE: TMO_EN.TITLE,
    "Календар на 30 днів": "30-day calendar",
    "Рахую ваш місяць...": "Calculating your month...",
    "{name} — ваш місяць від {day}": "{name} — your month from {day}",
})


# --- «Forecasts» → «Your year · transits» (22.12.2026; the reading itself is built in English by en_transits)

add({
    "Ваш рік · транзити": TT_EN.STEP_TITLE,
    "Транзити": "Transits",
    "Дата й підсумок": "Date and summary",
    "Карта": "Chart",
    "Графік року": TT_EN.YEAR_GRAPH,
    "Найближчі 12 місяців": TT_EN.NEXT_YEAR_TAB,
    "Небо на обрану дату відносно вашої карти і графік транзитів на 12 місяців уперед.":
        "The sky on the chosen date against your chart, and a chart of transits for the next 12 months.",
    "Транзити на дату": "Transits on",
    "Небо на цю дату відносно вашої карти і таймлайн на 12 місяців уперед.":
        "The sky on this date against your chart, and a timeline for the next 12 months.",
    "Розрахувати транзити": "Calculate transits",
    "Рахую транзити на рік уперед...": "Calculating transits for the year ahead...",
    "Оберіть дату й натисніть «Розрахувати транзити». Буде небо на цю дату відносно вашої карти і таймлайн "
    "транзитів на 12 місяців уперед. Підрозділи з'являться в лівій панелі.":
        "Choose a date and press “Calculate transits”. You'll see the sky on this date against your chart and a "
        "timeline of transits for the next 12 months. The parts will appear in the left panel.",
    "{name} — транзити на {day}": "{name} — transits on {day}",
})


# --- «Forecasts» → «Solar return» (22.12.2026; the reading itself is built in English by en_solar)

add({
    "Соляр": "Solar return",
    "Рік і підсумок": "Year and summary",
    "Рік від одного дня народження до наступного.": "The year from one birthday to the next.",
    "Соляр на рік, що містить дату": "Solar return for the year that includes",
    "Соляр діє від одного дня народження до наступного.": "A solar return runs from one birthday to the next.",
    "Де ви зустрічали цей день народження": "Where you spent this birthday",
    "Там, де народилися": "Where I was born",
    "В іншому місті": "In another city",
    "Доми соляра залежать від місця, де ви зустрічаєте день народження.":
        "The houses of a solar return depend on where you spend your birthday.",
    "Місто для соляра": "City for the solar return",
    "Уточніть місто соляра": "Choose the city",
    "Введіть назву міста. Поки місто не вибрано, соляр рахується для місця народження.":
        "Type the name of the city. Until a city is chosen, the solar return is calculated for your place of birth.",
    "Розрахувати соляр": "Calculate solar return",
    "Рахую соляр...": "Calculating the solar return...",
    "Оберіть дату й місто та натисніть «Розрахувати соляр». Соляр описує рік від одного дня народження до "
    "наступного. Підрозділи з'являться в лівій панелі.":
        "Choose a date and a city and press “Calculate solar return”. A solar return describes the year from one "
        "birthday to the next. The parts will appear in the left panel.",
    TN.SOLAR_LOCKED:
        "A solar return can't be calculated without an exact time of birth. The moment the Sun returns to its degree "
        "depends on the Sun's exact position at birth. Without the time, that moment shifts by as many hours as you "
        "don't know, and the Ascendant and houses of the year shift with it. Once you know the time, enter it under "
        "“✏️” and the solar return will become available.",
})


# --- «Forecasts» → «Year by month» (22.12.2026; the reading itself is built in English by en_year)

add({
    TYR.TITLE: TYE.TITLE,
    TYR.OVERVIEW_LABEL: TYE.OVERVIEW_LABEL,
    TYR.LEAD: TYE.LEAD,
    TYR.DAY_LABEL: TYE.DAY_LABEL,
    TYR.DAY_HELP: TYE.DAY_HELP,
    TYR.CITY_LABEL: TYE.CITY_LABEL,
    TYR.BUTTON: TYE.BUTTON,
    TYR.SPINNER: TYE.SPINNER,
    "Введіть назву міста. Поки місто не вибрано, огляд рахується для місця народження.":
        "Type the name of the city. Until a city is chosen, the overview is calculated for your place of birth.",
    f"Оберіть дату й натисніть «{TYR.BUTTON}». Огляд охоплює рік від дня народження до наступного "
    "й рахує соляр і транзити сам — окремо їх рахувати не потрібно.": TYE.EMPTY,
    "{name} — рік по місяцях {years}, {place}": "{name} — year by month {years}, {place}",
    "{name} — рік по місяцях {years}": "{name} — year by month {years}",
})


# --- «Forecasts» → «Progressions» (22.12.2026; the reading itself is built in English by en_progressions)

add({
    TPR.TITLE: TPR_EN.TITLE,
    TPR.OVERVIEW_LABEL: TPR_EN.OVERVIEW_LABEL,
    TPR.LEAD: TPR_EN.LEAD,
    TPR.DAY_LABEL: TPR_EN.DAY_LABEL,
    TPR.DAY_HELP: TPR_EN.DAY_HELP,
    TPR.BUTTON: TPR_EN.BUTTON,
    TPR.SPINNER: TPR_EN.SPINNER,
    TPR.EMPTY: TPR_EN.EMPTY,
    TPR.WHEEL_TAB: TPR_EN.WHEEL_TAB,
})


# --- «Forecasts» → «Where to start» (22.12.2026; the page lists the six forecasts)

add({
    TF.OVERVIEW: TF_EN.OVERVIEW,
    TF.LEAD: TF_EN.LEAD,
    TF.START: TF_EN.START,
    TF.OPEN: TF_EN.OPEN,
    TF.PICK_LABEL: TF_EN.PICK_LABEL,
    TF.PICK_HINT: TF_EN.PICK_HINT,
    TF.PICK_HELP: TF_EN.PICK_HELP,
    **{_uk[:1].upper() + _uk[1:]: TF_EN.TAGLINE[_k][:1].upper() + TF_EN.TAGLINE[_k][1:] for _k, _uk in TF.TAGLINE.items()},
    f"({TF.LOCKED})": f"({TF_EN.LOCKED})",
    f"({TF.NO_TIME})": f"({TF_EN.NO_TIME})",
})
