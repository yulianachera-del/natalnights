"""English version of the static site pages (seo_site.py builds them under /en/; 19.12.2026, етап 1 англійської
версії — прохання користувачки: «не автоматичний переклад… так само природно для носія англійської»).

Той самий набір імен, що в texts_seo.py (seo_site.py бере T.<ім'я> з модуля обраної мови), плюс те, що в українській
версії живе в інших модулях: форми знаків, місяці, тлумачення знаків (texts_signs_en.py), фази, ретроградність.
Числа ({min}, {max}, {count} …) підставляє seo_site.py з даних бібліотеки, як і в українській версії.

Чим англійська версія відрізняється, крім мови (рішення 19.12.2026, «ховати EN, де нема»):
- немає посилань на застосунок (/karta/) і на «Бібліотеку» — вони поки лише українською;
- календарі (місячний, ретроградність, затемнення) — за UTC, а не за київським часом; «Місяць сьогодні» й
  «Повня й молодик» — за часом пристрою відвідувача (рахує браузер);
- список часових поясів у калькуляторах — світовий, браузер сам обирає пояс відвідувача.
"""

import brand

LANG = "en"
HTML_LANG = "en"
OG_LOCALE = "en_US"
HOME_SLUG = "en"
CURRENCY = "USD"
NUMBER_LOCALE = "en-US"

SITE_NAME = brand.BRAND_NAME
TAGLINE = "Birth chart readings in plain English"

# ---------- Перемикач мов ----------
LANG_LABEL = "Language"
LANG_SOON = "coming soon"

# ---------- Список «Калькулятори й календарі» ----------
MENU_TITLE = "Calculators & calendars"
MENU_SHORT = "Calculators"
MENU_ALL = "All calculators & calendars"
MENU_GROUP_CALCS = "Calculators"
MENU_GROUP_CALS = "Calendars"


def calendar_year(day):
    """Same rule as texts_seo.calendar_year: in December the menu already shows next year's calendars."""
    return day.year + (1 if day.month == 12 else 0)


def menu_groups(year):
    calcs = [(c["slug"], c["nav"]) for c in CALCS.values()] + [(a["slug"], a["nav"]) for a in ANGLES]
    cals = [(TODAY["slug"], TODAY["nav"]), (SYZYGY["slug"], SYZYGY["nav"])] + [
        (d["slug"].format(year=year), d["nav"].format(year=year)) for d in (MOONCAL, RETRO_MERCURY, RETRO_ALL, ECLIPSES)]
    return [(MENU_GROUP_CALCS, calcs), (MENU_GROUP_CALS, cals)]


MENU_MARKS = {"zodiac-sign-calculator": "☉", "moon-sign-calculator": "☽", "mercury-sign-calculator": "☿",
              "venus-sign-calculator": "♀", "mars-sign-calculator": "♂", "jupiter-sign-calculator": "♃",
              "saturn-sign-calculator": "♄", "north-node-calculator": "☊", "chiron-sign-calculator": "⚷",
              "lilith-sign-calculator": "⚸", "rising-sign-calculator": "AC", "midheaven-calculator": "MC",
              "descendant-calculator": "DC", "moon-phase-today": "◐", "full-moon-new-moon": "○",
              "moon-calendar": "☾", "mercury-retrograde": "℞", "retrograde-planets": "℞", "eclipses": "●"}


def _stem(slug):
    return slug.split("/", 1)[-1].rstrip("0123456789").rstrip("-")


def menu_tile_html(slug, label, esc):
    """The same tile markup as texts_seo.menu_tile_html (and the Library tiles)."""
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


# Застосунок англійською — /karta/?lang=en (seo_site.app_url); з 22.12.2026 картка й кнопка, як в українській.
APP_CTA = "Build your birth chart"
APP_SHORT = "Build a chart"            # header button
APP_CTA_NOTE = "Free, with an interpretation of every placement in plain English."
CALC_PRIVACY = "Everything is calculated in your browser: your birth date never leaves your device."
SOURCE_NOTE = ("Planet positions are calculated in advance with the Kerykeion library (Swiss Ephemeris) for every "
               "sign change from {first} to {last}. The site's code is open source.")
SOURCE_LINK = "Code on GitHub"
FOOTER_GROUPS = ["Calculators", "Calendars", "Library"]
CRUMB_HOME = "Home"
CRUMB_LABEL = "Breadcrumb"
THEME_GROUP = "Color theme"
THEME_LABELS = {"light": "Light theme", "dark": "Dark theme"}
FAQ_TITLE = "Frequently asked questions"

# ---------- Форма калькулятора ----------
FORM_DATE = "Date of birth"
FORM_TIME = "Time of birth"
FORM_TIME_HINT = "optional — leave blank if you don't know it"
FORM_ZONE = "Where you were born (time zone)"
FORM_BUTTON = "Find out"
ZONES = [("America/New_York", "US — Eastern (New York, Miami, Atlanta)"),
         ("America/Chicago", "US — Central (Chicago, Houston, Dallas)"),
         ("America/Denver", "US — Mountain (Denver, Salt Lake City)"),
         ("America/Phoenix", "US — Arizona (Phoenix)"),
         ("America/Los_Angeles", "US — Pacific (Los Angeles, Seattle)"),
         ("America/Anchorage", "US — Alaska"), ("Pacific/Honolulu", "US — Hawaii"),
         ("America/Halifax", "Canada — Atlantic (Halifax)"), ("America/Toronto", "Canada — Eastern (Toronto, Montreal)"),
         ("America/Winnipeg", "Canada — Central (Winnipeg)"), ("America/Edmonton", "Canada — Mountain (Calgary, Edmonton)"),
         ("America/Vancouver", "Canada — Pacific (Vancouver)"), ("America/Mexico_City", "Mexico (Mexico City)"),
         ("America/Sao_Paulo", "Brazil (São Paulo, Rio de Janeiro)"), ("America/Argentina/Buenos_Aires", "Argentina"),
         ("Europe/London", "United Kingdom"), ("Europe/Dublin", "Ireland"), ("Europe/Lisbon", "Portugal"),
         ("Europe/Madrid", "Spain"), ("Europe/Paris", "France"), ("Europe/Amsterdam", "Netherlands"),
         ("Europe/Berlin", "Germany"), ("Europe/Rome", "Italy"), ("Europe/Stockholm", "Sweden"),
         ("Europe/Warsaw", "Poland"), ("Europe/Athens", "Greece"), ("Europe/Kiev", "Ukraine"),
         ("Europe/Istanbul", "Turkey"), ("Africa/Cairo", "Egypt"), ("Africa/Lagos", "Nigeria"),
         ("Africa/Johannesburg", "South Africa"), ("Asia/Dubai", "United Arab Emirates"),
         ("Asia/Kolkata", "India"), ("Asia/Manila", "Philippines"), ("Asia/Singapore", "Singapore"),
         ("Asia/Shanghai", "China"), ("Asia/Tokyo", "Japan"), ("Australia/Perth", "Australia — Western (Perth)"),
         ("Australia/Adelaide", "Australia — Central (Adelaide)"), ("Australia/Brisbane", "Australia — Queensland (Brisbane)"),
         ("Australia/Sydney", "Australia — Eastern (Sydney, Melbourne)"), ("Pacific/Auckland", "New Zealand")]
ZONE_PICK_LOCAL = True        # zirnyk.js сам обирає пояс пристрою (або додає його першим рядком)

JS = {
    "result": "{planet} {loc}",
    "choice": "If you were born before {time}, it's {from_nom}; if after, it's {to_nom}.",
    "your_time": "You were born at {birth}, so yours is {nom}.",
    "close": ("The change happened just {minutes} min from your birth time. If the time on record is approximate, "
              "it's worth checking the sign in a full chart that uses your place of birth."),
    "no_time": "Add your time of birth to pick one of the two.",
    "before": "If before {time}",
    "after": "If after {time}",
    "range": "The calculator works for dates from {first} to {last}.",
    "bad_date": "Please enter your date of birth.",
    "more": "Read more about this sign",
    "more_planet": "Read more",
    "your_zone": "My current time zone ({zone})",
}
CHANGE = {
    "Sun": "The Sun changed signs that day at {time} in the chosen time zone: before that minute it was {from_loc}, "
           "after it, {to_loc}.",
    "Moon": "The Moon changed signs that day at {time} in the chosen time zone: before that minute it was {from_loc}, "
            "after it, {to_loc}.",
    "Mercury": "Mercury changed signs that day at {time} in the chosen time zone: before that minute it was "
               "{from_loc}, after it, {to_loc}.",
    "Venus": "Venus changed signs that day at {time} in the chosen time zone: before that minute it was {from_loc}, "
             "after it, {to_loc}.",
    "Mars": "Mars changed signs that day at {time} in the chosen time zone: before that minute it was {from_loc}, "
            "after it, {to_loc}.",
    "Jupiter": "Jupiter changed signs that day at {time} in the chosen time zone: before that minute it was "
               "{from_loc}, after it, {to_loc}.",
    "Saturn": "Saturn changed signs that day at {time} in the chosen time zone: before that minute it was "
              "{from_loc}, after it, {to_loc}.",
    "Mean_North_Lunar_Node": "The North Node changed signs that day at {time} in the chosen time zone: before that "
                             "minute it was {from_loc}, after it, {to_loc}.",
    "Chiron": "Chiron changed signs that day at {time} in the chosen time zone: before that minute it was "
              "{from_loc}, after it, {to_loc}.",
    "Mean_Lilith": "Lilith changed signs that day at {time} in the chosen time zone: before that minute it was "
                   "{from_loc}, after it, {to_loc}.",
}

# ---------- Калькулятори знаків ----------
CALCS = {
    "Sun": {
        "slug": "en/zodiac-sign-calculator",
        "title": "What's My Zodiac Sign? Exact Sun Sign Calculator",
        "h1": "Zodiac sign by date of birth",
        "description": ("Find your zodiac sign by date of birth. Uses the exact moment the Sun changed signs in your "
                        "year, from {first} to {last} — even if you were born on the cusp."),
        "nav": "Zodiac sign",
        "planet": "Sun",
        "planet_short": "Sun",
        "lead": ("Your zodiac sign is the sign the Sun was in at the moment you were born. The dividing lines shift a "
                 "little from year to year: the Sun doesn't move into the next sign at midnight on a fixed date, but at "
                 "a specific hour that changes every year. So if your birthday falls between the 18th and the 24th, "
                 "your sign depends on the year, and sometimes on the time you were born. This calculator uses the "
                 "exact moment for your year."),
        "list_title": "The Sun in each sign: what your sign means",
        "dates_title": "Zodiac sign dates for {year}",
        "dates_note": "Times are in UTC. In other years a sign change can fall a day earlier or later.",
        "dates_head": ("Sign", "Sun enters", "Sun leaves"),
        "faq": [
            ("Why do different sources give different zodiac dates?",
             "Because the Sun enters each sign at a slightly different time every year — the difference can be as "
             "much as a day. Horoscope columns print average dates. This calculator uses the exact moment for your "
             "year and time zone."),
            ("I was born on the cusp. Which sign am I?",
             "You belong to one sign: the one the Sun was in at the moment you were born. Enter your date, and if the "
             "Sun changed signs that very day, your time of birth too — the calculator will tell you exactly."),
            ("Is my Sun sign the whole story?",
             "Your Sun sign describes your vitality and what fills you with energy. But a birth chart also has nine "
             "planets, a rising sign and twelve houses. The full chart shows how all of it comes together in you."),
        ],
    },
    "Moon": {
        "slug": "en/moon-sign-calculator",
        "title": "Moon Sign Calculator by Date of Birth",
        "h1": "Moon sign by date of birth",
        "description": ("Moon sign calculator: which sign the Moon was in when you were born. Uses the exact time the "
                        "Moon changed signs, for dates from {first} to {last}."),
        "nav": "Moon sign",
        "planet": "Moon",
        "planet_short": "Moon",
        "lead": ("The Moon in your chart describes your emotional life: what soothes you, what you need to feel safe, "
                 "how you react when something gets under your skin. The Moon changes signs faster than any planet — "
                 "every {min}–{max} days — so your Moon sign often depends on the hour you were born, not just the "
                 "date. If the Moon changed signs on your birthday, the calculator shows both options and the exact "
                 "time of the change."),
        "list_title": "The Moon in each sign: what it means",
        "faq": [
            ("How is my Moon sign different from my zodiac sign?",
             "Your zodiac sign is your Sun sign: your vitality and where you put your energy. Your Moon sign "
             "describes your feelings and habits: how you rest, what calms you, how you handle worry. Often it's the "
             "Moon that explains why the description of \"your\" sign doesn't quite fit."),
            ("I don't know my time of birth. Can I still find my Moon sign?",
             "Usually, yes: the Moon doesn't change signs every day. If it did change signs on your birthday, the "
             "calculator shows both options and the hour of the change. Sometimes relatives remember at least "
             "\"morning\" or \"evening\" — and that can be enough."),
            ("Why does it ask for the time zone of my birthplace?",
             "The Moon changes signs at one instant for the whole world, but clocks in different places show "
             "different times. The calculator converts your birth time to that instant, including daylight saving "
             "time in the year you were born."),
        ],
    },
    "Mercury": {
        "slug": "en/mercury-sign-calculator",
        "title": "Mercury Sign Calculator: Where Is Your Mercury?",
        "h1": "Mercury sign by date of birth",
        "description": ("Find out which sign Mercury was in when you were born: how you think, talk and learn. "
                        "Works for dates from {first} to {last}."),
        "nav": "Mercury",
        "planet": "Mercury",
        "planet_short": "Mercury",
        "lead": ("Mercury shows how you think, learn and communicate: quickly or thoroughly, in words or in "
                 "pictures. Mercury never strays far from the Sun, so it's usually in your Sun sign or the one next "
                 "to it. It spends anywhere from {min} to {max} in a sign — longest when it turns retrograde."),
        "list_title": "Mercury in each sign: what it means",
        "faq": [
            ("What does retrograde Mercury mean in a birth chart?",
             "It means that at the moment you were born, Mercury appeared to move backward as seen from Earth. In a "
             "birth chart this isn't a flaw: people with it often think things through more deeply, come back to "
             "what was said and find better words after a pause."),
            ("Why is Mercury almost always in my Sun sign or next to it?",
             "Mercury orbits close to the Sun, and from Earth we never see it more than 28° away from the Sun. So it "
             "can only be in your Sun sign or one of the two neighboring signs."),
        ],
    },
    "Venus": {
        "slug": "en/venus-sign-calculator",
        "title": "Venus Sign Calculator: What Is Your Venus Sign?",
        "h1": "Venus sign by date of birth",
        "description": ("Venus sign calculator: which sign Venus was in when you were born, and what it says about "
                        "love, taste and what you value. Dates from {first} to {last}."),
        "nav": "Venus",
        "planet": "Venus",
        "planet_short": "Venus",
        "lead": ("Venus shows how you love and what gives you pleasure: who you're drawn to, how you show "
                 "affection, what you happily spend money on. It spends anywhere from {min} to {max} in a sign — "
                 "longest when it turns retrograde."),
        "list_title": "Venus in each sign: what it means",
        "faq": [
            ("What does Venus say about relationships?",
             "Venus describes how you love and what you need in order to feel loved. Two people with Venus in "
             "different elements can love each other deeply and still show it differently: one needs words, the "
             "other a touch or a kind gesture."),
            ("Why is my Venus often in a different sign from my Sun?",
             "Like Mercury, Venus stays close to the Sun: from Earth we never see it more than 48° away. So it can be "
             "in your Sun sign or in one of the two signs on either side."),
        ],
    },
    "Mars": {
        "slug": "en/mars-sign-calculator",
        "title": "Mars Sign Calculator: What Is Your Mars Sign?",
        "h1": "Mars sign by date of birth",
        "description": ("Mars sign calculator: which sign Mars was in when you were born. How you act, argue and go "
                        "after what you want. Dates from {first} to {last}."),
        "nav": "Mars",
        "planet": "Mars",
        "planet_short": "Mars",
        "lead": ("Mars shows how you act: what fires you up, how you go after what you want, how you argue and how "
                 "you recharge. It spends anywhere from {min} to {max} in a sign — longest when it turns retrograde."),
        "list_title": "Mars in each sign: what it means",
        "faq": [
            ("How is Mars different from my zodiac sign?",
             "Your zodiac sign (the Sun) is what fills you up. Mars is how you act to get it: boldly or patiently, "
             "with words or with deeds. That's why two people with the same Sun sign can argue in completely "
             "different ways."),
        ],
    },
    "Jupiter": {
        "slug": "en/jupiter-sign-calculator",
        "title": "Jupiter Sign Calculator: What Is Your Jupiter Sign?",
        "h1": "Jupiter sign by date of birth",
        "description": ("Jupiter sign calculator: which sign Jupiter was in when you were born. Where you grow, where "
                        "luck finds you and what widens your world. Dates from {first} to {last}."),
        "nav": "Jupiter",
        "planet": "Jupiter",
        "planet_short": "Jupiter",
        "lead": ("Jupiter shows how you grow: what widens your options, builds your faith in yourself and opens new "
                 "doors. It spends {min} to {max} in a sign and takes about {cycle} to go around the whole zodiac. So "
                 "everyone born around the same year shares a Jupiter sign; what makes it personal is the house it "
                 "falls in and its links to other planets in your full chart."),
        "list_title": "Jupiter in each sign: what it means",
        "faq": [
            ("Why do my friends my age have the same Jupiter?",
             "Jupiter stays in one sign for a long time, so everyone born around then shares the same sign. The "
             "difference lies in the house it occupies and the aspects it makes to other planets — and you can only "
             "see those in a full chart with your time and place of birth."),
            ("What is a Jupiter return?",
             "Jupiter comes back to the same sign roughly every {cycle}. Astrologers link these years with new "
             "opportunities and a broader outlook on life. Transits in your own chart show exactly when it happens "
             "for you."),
        ],
    },
    "Saturn": {
        "slug": "en/saturn-sign-calculator",
        "title": "Saturn Sign Calculator: What Is Your Saturn Sign?",
        "h1": "Saturn sign by date of birth",
        "description": ("Saturn sign calculator: which sign Saturn was in when you were born. Your path to maturity "
                        "and what becomes solid ground over the years. Dates from {first} to {last}."),
        "nav": "Saturn",
        "planet": "Saturn",
        "planet_short": "Saturn",
        "lead": ("Saturn shows your path to maturity: where you need patience and responsibility, and what slowly "
                 "turns into a solid foundation. It spends {min} to {max} in a sign and takes about {cycle} to go "
                 "around the whole zodiac. So people born within a few years of each other share a Saturn sign; what "
                 "makes it personal is the house it falls in and its links to other planets in your full chart."),
        "list_title": "Saturn in each sign: what it means",
        "faq": [
            ("What is a Saturn return?",
             "About every {cycle}, Saturn comes back to where it was when you were born. The first return arrives "
             "around age {age}. Astrologers see it as a time to rethink your goals and take on more responsibility. "
             "Transits in your own chart give the exact dates."),
            ("Is Saturn a \"bad\" planet?",
             "No. Saturn shows where you have to learn more slowly and work harder than others. But that's also "
             "where, over the years, you build a skill and a confidence that neither luck nor quick wins can give."),
        ],
    },
    "Mean_North_Lunar_Node": {
        "slug": "en/north-node-calculator",
        "title": "North Node Calculator: Your North and South Node Signs",
        "h1": "North and South Node by date of birth",
        "description": ("Lunar node calculator: your North Node sign and the South Node opposite it. Your direction "
                        "of growth and the familiar ground to move on from. Dates {first}–{last}."),
        "nav": "Lunar nodes",
        "planet": "North Node",
        "planet_short": "node",
        "lead": ("The lunar nodes aren't planets but two points where the Moon's orbit crosses the Sun's path across "
                 "the sky. The North Node points the way you grow: qualities worth developing, even when they feel "
                 "unfamiliar. The South Node sits exactly opposite, in the opposite sign, and describes what comes "
                 "naturally: easy to lean on, but just as easy to get stuck in. The nodes move backward through the "
                 "zodiac and change signs roughly every {max}."),
        "list_title": "The North Node in each sign: your direction of growth",
        "south": "South Node {loc}.",
        "faq": [
            ("What does the South Node mean?",
             "The South Node is always in the sign opposite the North Node. It describes skills that come easily "
             "because they're already familiar. You can rely on them, but if you stay only there, growth slows "
             "down. That's why the South Node is always read together with the North Node."),
            ("Mean node or true node?",
             "The true node wobbles back and forth a little, while the mean node moves smoothly. This calculator "
             "uses the mean node. The two only land in different signs when the node is close to a sign boundary."),
        ],
    },
    "Chiron": {
        "slug": "en/chiron-sign-calculator",
        "title": "Chiron Sign Calculator: What Is Your Chiron Sign?",
        "h1": "Chiron sign by date of birth",
        "description": ("Chiron sign calculator: which sign Chiron was in when you were born. Your most sensitive spot "
                        "and how living through it becomes a strength. Dates from {first} to {last}."),
        "nav": "Chiron",
        "planet": "Chiron",
        "planet_short": "Chiron",
        "lead": ("Chiron is a small body orbiting between Saturn and Uranus. In astrology it marks a sensitive spot: "
                 "a hurt that, in time, can become a source of wisdom and compassion for others. Chiron spends "
                 "anywhere from {min} to {max} in a sign and takes about {cycle} to go around the whole zodiac. So a "
                 "whole generation shares a Chiron sign; what makes it personal is the house it falls in and its "
                 "links to other planets in your full chart."),
        "list_title": "Chiron in each sign: the most sensitive question",
        "faq": [
            ("Why does Chiron stay in one sign for so long?",
             "Chiron's orbit is very elongated: part of the way it travels near Saturn, part of the way beyond "
             "Uranus. So it passes through some signs quickly and lingers in others for years: between {first} and "
             "{last}, anywhere from {min} to {max}."),
            ("Is Chiron a life sentence?",
             "No. Chiron shows where you're especially vulnerable, but that's also where understanding and the "
             "ability to support others grow over time. A sensitive spot doesn't need to be \"fixed\" once and for "
             "all — it needs to be treated with care."),
        ],
    },
    "Mean_Lilith": {
        "slug": "en/lilith-sign-calculator",
        "title": "Black Moon Lilith Calculator: What Is Your Lilith Sign?",
        "h1": "Black Moon Lilith by date of birth",
        "description": ("Lilith calculator: which sign the Black Moon was in when you were born. The desires and "
                        "sides of yourself you tend to keep hidden. Dates from {first} to {last}."),
        "nav": "Lilith",
        "planet": "Lilith",
        "planet_short": "Lilith",
        "lead": ("Lilith, or the Black Moon, isn't a planet but a point: the spot in the Moon's orbit farthest from "
                 "Earth. In astrology it shows the desires and sides of yourself you may have learned to hide or to "
                 "think of as \"wrong\". This calculator uses mean Lilith, which spends about {max} in a sign and "
                 "goes around the whole zodiac in {cycle}."),
        "list_title": "Lilith in each sign: what you tend to hide",
        "faq": [
            ("Mean Lilith or true Lilith?",
             "Mean Lilith moves smoothly, while true (osculating) Lilith swings back and forth, and the gap between "
             "them can be large — sometimes a whole sign. This calculator uses mean Lilith. If another site shows a "
             "different sign, it's most likely using true Lilith."),
            ("Is Lilith something bad?",
             "No. Lilith describes something you may have once learned to hold back. When you accept that quality "
             "and give it a calm outlet, it becomes a strength rather than a source of shame."),
        ],
    },
}
SIGN_TEXT_KEY = {"Sun": "SUN_IN", "Moon": "MOON_IN", "Mercury": "MERCURY_IN", "Venus": "VENUS_IN",
                 "Mars": "MARS_IN", "Jupiter": "JUPITER_IN", "Saturn": "SATURN_IN",
                 "Mean_North_Lunar_Node": "NODE_IN", "Chiron": "CHIRON_IN", "Mean_Lilith": "LILITH_IN"}
SIGN_ITEM = "{planet} {loc}"

# ---------- Асцендент, MC, десцендент ----------
_HOW = ("The calculator converts your time of birth to Universal Time using your birth city's time zone — including "
        "daylight saving time and any time-zone changes in force that year. ")
ASC = {
    "slug": "en/rising-sign-calculator",
    "key": "Asc",
    "point": "Ascendant",
    "title": "Rising Sign Calculator: Find Your Ascendant",
    "h1": "Rising sign (Ascendant) calculator",
    "description": ("Find your rising sign from your date, time and city of birth, daylight saving time included. "
                    "What the Ascendant is and what it means in each of the 12 signs."),
    "nav": "Rising sign",
    "lead": ("Your Ascendant, or rising sign, is the sign that was rising on the eastern horizon at the moment you "
             "were born. It describes how you step into new situations and the first impression you make. The "
             "Ascendant changes sign about every two hours on average — faster or slower depending on the sign and "
             "your latitude. That's why it needs an exact time and city of birth: you can't work it out from the "
             "date alone."),
    "how_title": "How the calculator finds your Ascendant",
    "how": (_HOW + "Then, from the local sidereal time and your city's latitude, it finds the point of the ecliptic "
            "on the eastern horizon. A full birth chart shows what your Ascendant means alongside the planets and "
            "houses."),
    "list_title": "The Ascendant in each sign: what it means",
    "item": "Ascendant {loc}",
    "card": "Your rising sign from the time and city of birth.",
    "more": "More about the Ascendant",
    "faq": [
        ("How is the rising sign different from my zodiac sign?",
         "Your zodiac sign is where the Sun was, and it's the same for everyone born on that day. Your rising sign "
         "depends on the time and place: two people born on the same day just a few hours apart have different "
         "Ascendants."),
        ("What if I only know my birth time roughly?",
         "If you're off by a few minutes, the rising sign is almost always the same — and the calculator warns you "
         "when a sign boundary is very close. If you don't know the hour at all, the Ascendant and the houses can't "
         "be worked out; your Sun, Moon and planet signs still can."),
        ("My town isn't on the list. What should I pick?",
         "Pick the nearest city. A few dozen miles shift the Ascendant by only a fraction of a degree, so the sign "
         "almost always stays the same."),
    ],
}
MC = {
    "slug": "en/midheaven-calculator",
    "key": "MC",
    "point": "Midheaven",
    "title": "Midheaven (MC) and IC Calculator: Find Your Midheaven Sign",
    "h1": "Midheaven (MC) and IC calculator",
    "description": ("Find your Midheaven (MC) and IC from your date, time and city of birth. The top and the root of "
                    "your chart in each of the 12 signs."),
    "nav": "Midheaven (MC)",
    "lead": ("The Midheaven, or MC (Medium Coeli), is the highest point of the ecliptic above your birthplace at the "
             "moment you were born. In your chart it sits at the top and opens the 10th house: it describes what you "
             "aim for in your work, how the world sees you and what feels like your calling. Like the Ascendant, the "
             "MC changes sign about every two hours, so it needs an exact time and city of birth."),
    "how_title": "How the calculator finds your Midheaven",
    "how": (_HOW + "Then, from the local sidereal time, it finds the point of the ecliptic sitting on the meridian "
            "above your city. A full birth chart shows which planets connect to your MC and where its ruler sits."),
    "list_title": "The Midheaven in each sign: what it means",
    "item": "Midheaven {loc}",
    "card": "The top of your chart: calling and place in the world.",
    "more": "More about the Midheaven (MC)",
    "ic": {
        "title": "The IC (Imum Coeli): the opposite point",
        "lead": ("The IC, or Imum Coeli, is the point that was lowest, below the horizon, at the moment you were "
                 "born — exactly opposite the MC. It opens the 4th house and describes your roots: home, family and "
                 "what you rely on inside. That's why the IC is always in the sign opposite your MC, at the same "
                 "degree."),
        "result": "IC {loc}",
        "list_title": "The IC in each sign: what it means",
        "more": "The IC in every sign",
    },
    "faq": [
        ("How is the Midheaven different from the Ascendant?",
         "The Ascendant is the point on the eastern horizon: it's about how you step into new things and the first "
         "impression you make. The MC is the highest point of the chart: it's about your goals, your work and how "
         "you're seen in public. Both depend on your time and place of birth."),
        ("Is the MC always in the 10th house?",
         "In most house systems (Placidus, Koch, Regiomontanus, Campanus) the MC is the start of the 10th house. In "
         "the Equal and Whole Sign systems the 10th house is counted differently, and the MC can land in a "
         "neighboring house — but the point itself doesn't change."),
        ("My town isn't on the list. What should I pick?",
         "Pick the nearest city. The MC depends mostly on longitude: a few dozen miles shift it by only a fraction "
         "of a degree."),
    ],
}
DSC = {
    "slug": "en/descendant-calculator",
    "key": "Dsc",
    "point": "Descendant",
    "title": "Descendant Calculator: Find Your Descendant Sign",
    "h1": "Descendant sign calculator",
    "description": ("Find your Descendant from your date, time and city of birth. What the point opposite your "
                    "Ascendant shows, and what it means in each of the 12 signs."),
    "nav": "Descendant",
    "lead": ("The Descendant is the sign that was setting on the western horizon at the moment you were born. It "
             "always sits exactly opposite your Ascendant and opens the 7th house. The Descendant describes the "
             "people you're drawn to in close relationships and partnerships, and what you learn alongside others. "
             "It changes sign together with the Ascendant, so it also needs an exact time and city of birth."),
    "how_title": "How the calculator finds your Descendant",
    "how": (_HOW + "Then it finds your Ascendant and takes the point of the ecliptic directly opposite, 180° "
            "away. A full birth chart shows which planets sit in your 7th house and where its ruler is."),
    "list_title": "The Descendant in each sign: what it means",
    "item": "Descendant {loc}",
    "card": "The point opposite your Ascendant: who you choose to have close.",
    "more": "More about the Descendant",
    "faq": [
        ("How are the Ascendant and Descendant connected?",
         "They're the two ends of the horizon line: the Ascendant in the east, the Descendant in the west, exactly "
         "opposite. So your Descendant is always in the sign opposite your rising sign: Aries opposite Libra, "
         "Taurus opposite Scorpio, and so on."),
        ("Does my Descendant tell me who I'll end up with?",
         "No, it doesn't predict a particular person. It describes the qualities that attract you in others — and "
         "that you often discover in yourself through partners, close friends and business allies."),
        ("My town isn't on the list. What should I pick?",
         "Pick the nearest city. A few dozen miles shift the Descendant by only a fraction of a degree, so the "
         "sign almost always stays the same."),
    ],
}
ANGLES = [ASC, MC, DSC]

ANGLE_FORM_TIME = "Time of birth"
ANGLE_FORM_TIME_HINT = "as exact as you can"
ANGLE_FORM_CITY = "City of birth"
ANGLE_FORM_CITY_HINT = "start typing the name"
ANGLE_JS = {
    "result": "{point} {loc}",
    "where": "{deg} · {place} · {time} local time ({utc})",
    "change": ("Your {point} changed signs at {time}: before that minute it was {from_loc}, after it, {to_loc}. "
               "You were born at {birth}, so yours is {nom}."),
    "close": ("The sign boundary is just {minutes} min from your birth time. If the time on record is approximate, "
              "the neighboring sign, {other}, is possible too."),
    "others": "The other angles of your chart:",
    "need_time": "Please enter your time of birth — this angle can't be calculated without it.",
    "need_city": "Please pick a city from the suggestions.",
    "no_city": "That city isn't on our list. Try another spelling or pick the nearest large city.",
    "bad_date": "Please enter your date of birth.",
    "range": "The calculator works for dates from {first} to {last}.",
    "more": "Read more about this sign",
    "more_point": "Read more",
    "lat": ["N", "S"],
    "lng": ["E", "W"],
}
ANGLE_PRIVACY = "Everything is calculated in your browser: your date, time and city of birth never leave your device."

# ---------- Місяць сьогодні (браузер показує час пристрою відвідувача) ----------
TODAY = {
    "slug": "en/moon-phase-today",
    "title": "Moon Phase Today: Moon Sign and Next Full Moon",
    "h1": "The Moon today",
    "description": ("Today's Moon phase, which sign the Moon is in and until when, and the dates of the next new "
                    "and full Moon — shown in your own time zone and updated every minute."),
    "nav": "Moon today",
    "lead": ("The Moon's phase and sign right now. The Moon changes signs every two to three days, and it takes "
             "about 29.5 days to go from one new Moon to the next."),
    "now": "Now",
    "phase": "Phase",
    "sign": "Moon sign",
    "until": "until {date}, {time}",
    "next_title": "Upcoming phases",
    "orbit_aria": "Diagram: the Moon in orbit around Earth on the dates of the upcoming phases",
    "orbit_earth": "Earth",
    "orbit_sun": "sunlight",
    "orbit_now": "now",
    "orbit_today": "Today",
    "orbit_note": ("Seen from above the North Pole: the Moon circles Earth counterclockwise. The small discs on the "
                   "orbit and on the timeline show how the Moon looks from Earth in each phase. The \"now\" position "
                   "is approximate, between the two nearest phases."),
    "mood_label": "Mood of the day",
    "zone_note": "Times are shown in your device's time zone.",
    "noscript": "To see today's Moon, please turn on JavaScript or open the Moon calendar.",
    "faq": [
        ("Why do calendars disagree about the day of the full Moon?",
         "The full Moon is a single instant for the whole Earth, but clocks in different countries show different "
         "times. If it happens late in the evening in London, it's still the same day in New York — and already the "
         "next day in Tokyo. This page shows the time in your own time zone."),
        ("What does \"the Moon in a sign\" mean?",
         "The Moon passes through one zodiac sign in two to three days. In astrology the Moon's sign sets the tone "
         "of those days: what you're drawn to, what comes more easily. It's a backdrop shared by everyone; how the "
         "Moon touches your own chart shows up in personal transits."),
    ],
}
SYZYGY = {
    "slug": "en/full-moon-new-moon",
    "title": "Next Full Moon and New Moon: Dates, Signs and Meaning",
    "h1": "Full Moon and New Moon",
    "description": ("When the next new Moon and full Moon happen, which sign they fall in, what's good to start and "
                    "what comes to the surface. In your time zone, eclipses marked."),
    "nav": "Full & new Moon",
    "lead": ("A new Moon is the moment when the Sun and the Moon stand together in the same sign: in astrology it "
             "opens a new lunar cycle and is a good time for fresh starts. A full Moon is when the Moon stands "
             "opposite the Sun: you can see what came of what you started, and whatever has been building up comes "
             "to the surface. It takes about 29.5 days to go from one new Moon to the next."),
    "next_new": "Next new Moon",
    "next_full": "Next full Moon",
    "today_new": "New Moon today",
    "today_full": "Full Moon today",
    "new_item": "New Moon {loc}",
    "full_item": "Full Moon {loc}",
    "line": "{date}, {time} · {deg}° {gen}",
    "eclipse": "It's also a {name}.",
    "eclipse_link": "All eclipses of the year",
    "step": "Something to try:",
    "list_title": "Upcoming new and full Moons",
    "list_new": "New Moon",
    "list_full": "Full Moon",
    "zone_note": ("Times are shown in your device's time zone. Dates, degrees and eclipses are calculated in advance "
                  "with an astronomy library."),
    "noscript": "To see the next new and full Moon, please turn on JavaScript or open the Moon calendar.",
    "new_title": "The new Moon in each sign: what's good to start",
    "full_title": "The full Moon in each sign: what comes to the surface",
    "faq": [
        ("What's the difference between a new Moon and a full Moon?",
         "At the new Moon the Sun and the Moon are in the same sign and the Moon is almost invisible. At the full "
         "Moon it stands opposite the Sun and is fully lit. In astrology the new Moon is linked with beginnings, and "
         "the full Moon with results and with feelings that become harder to ignore."),
        ("Why is the full Moon in one sign and the Sun in another?",
         "A full Moon happens when the Moon stands exactly opposite the Sun, so their signs are always opposite: "
         "Moon in Cancer, Sun in Capricorn. That's why full Moon readings talk about balancing those two signs."),
        ("How does a new or full Moon affect my own chart?",
         "This page describes the general tone for everyone. Which part of your life it touches depends on the "
         "house it falls in in your birth chart."),
    ],
}
PHASE_EVENT = {"new": "New Moon", "first_quarter": "First Quarter", "full": "Full Moon", "last_quarter": "Last Quarter"}
PHASE_EVENT_ICON = {"new": "🌑", "first_quarter": "🌓", "full": "🌕", "last_quarter": "🌗"}

# ---------- Місячний календар (UTC) ----------
MOONCAL = {
    "slug": "en/moon-calendar-{year}",
    "title": "Moon Calendar {year}: Moon Phases and Moon Signs",
    "h1": "Moon calendar {year}",
    "description": ("Moon calendar for {year}: dates and times of every new Moon, full Moon and quarter, and the "
                    "Moon's sign for each day. All 12 months, times in UTC."),
    "nav": "Moon calendar {year}",
    "lead": ("Moon phases and Moon signs for every day of {year}. All times are in UTC (Greenwich Mean Time). When "
             "the Moon changes signs partway through a day, the hour of the change is shown."),
    "lead_dec": "It starts with the rest of December {prev}, which is already under way.",
    "summary_title": "New and full Moons in {year}",
    "summary_title_dec": "New and full Moons: December {prev} and {year}",
    "legend": ("The disc shows how the Moon looks that day at noon. Days with a new Moon, full Moon or quarter are "
               "highlighted, with the exact time. Next to it is the Moon's sign; \"from 14:20\" is the hour the Moon "
               "moves into the next sign."),
    "from_time": "from {time} ",
    "growing": "waxing",
    "waning": "waning",
    "faq": [
        ("How many full Moons are there in {year}?",
         "In {year} there are {full_count} full Moons and {new_count} new Moons (counted in UTC)."),
        ("How do I read \"from 14:20 ♌ Leo\"?",
         "Until that hour the Moon is still in the previous sign; from then on it's in the new one. The mood of a "
         "day shifts gradually, so the boundary is a guide, not a switch."),
    ],
}
WEEKDAYS = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
MONTHS_NOM = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October",
              "November", "December"]

# ---------- Ретроградність (UTC) ----------
RETRO_MERCURY = {
    "slug": "en/mercury-retrograde-{year}",
    "title": "Mercury Retrograde {year}: Exact Dates and Shadow",
    "h1": "Mercury retrograde in {year}",
    "description": ("When Mercury is retrograde in {year}: exact dates of the stations, the shadow before and "
                    "after, and the signs. What goes well in those weeks and what to handle with care."),
    "nav": "Mercury retrograde {year}",
    "lead": ("Mercury retrograde is the stretch of weeks when, seen from Earth, Mercury seems to move backward. In "
             "{year} it happens {count_word}. Traditionally these weeks bring more delays in messages, paperwork and "
             "travel — but they're good for finishing things and returning to what you put aside. Times are in UTC."),
    "faq": [
        ("How many times is Mercury retrograde in {year}?",
         "{count_cap} — see the dates and signs above. The shadow before and after each period lasts a few more "
         "weeks."),
        ("Does Mercury really move backward?",
         "No, it's an apparent motion. Earth and Mercury orbit the Sun at different speeds, and at certain times "
         "Mercury seems, from Earth, to drift backward against the stars."),
    ],
}
RETRO_JUMP = "Jump to a planet"
RETRO_ALL = {
    "slug": "en/retrograde-planets-{year}",
    "title": "Retrograde Planets {year}: Retrograde Calendar",
    "h1": "Retrograde planets in {year}",
    "description": ("Retrograde calendar for {year}: Mercury, Venus, Mars, Jupiter, Saturn, Uranus, Neptune and "
                    "Pluto. Exact station dates, shadow periods and tips."),
    "nav": "Retrograde planets {year}",
    "lead": ("Every retrograde period that touches {year}, from Mercury to Pluto. Station times are in UTC; shadow "
             "dates are accurate to the day."),
    "faq": [
        ("Which retrogrades are the most noticeable?",
         "Mercury, Venus and Mars: they turn retrograde less often or for shorter spells, so they feel like an "
         "event. Jupiter, Saturn, Uranus, Neptune and Pluto are retrograde for several months every year — more of "
         "a background."),
        ("What is the retrograde shadow?",
         "The weeks before a planet stations retrograde and after it turns direct again, when it travels over the "
         "same stretch of the zodiac. The retrograde themes are already, or still, in the air."),
    ],
}
RETRO_ROW_PRE = "Shadow begins"
RETRO_ROW_SR = "Stations retrograde"
RETRO_ROW_SD = "Stations direct"
RETRO_ROW_POST = "Shadow ends"
RETRO_PLANET_TITLE = "{name} retrograde: {count}"
RETRO_PLANET_TITLE_FEM = "{name} retrograde: {count}"
RETRO_PERIOD = "{sr} – {sd}"
RETRO_THIS_TIME = "this time it lasts"
RETRO_EACH_TIME = "each time it lasts"
RETRO_OR = " or "
RETRO_COUNT = {1: "once", 2: "twice", 3: "three times", 4: "four times", 5: "five times"}

# ---------- Затемнення (UTC) ----------
ECLIPSES = {
    "slug": "en/eclipses-{year}",
    "title": "Eclipses {year}: Solar and Lunar Eclipse Dates",
    "h1": "Eclipses of {year}",
    "description": ("Every solar and lunar eclipse of {year}: date and time of greatest eclipse in UTC, the type "
                    "of eclipse, the sign and the degree."),
    "nav": "Eclipses {year}",
    "lead": ("Eclipses happen near a new Moon (solar) or a full Moon (lunar), when the Sun, the Moon and Earth line "
             "up almost exactly. In astrology they mark noticeable turning points, especially when an eclipse lands "
             "close to an important point in your chart. Times of greatest eclipse are in UTC."),
    "near_note": ("To see whether an eclipse touches your own chart, open the \"Year by month\" section of the app: "
                  "it compares the eclipse degree with the positions in your chart."),
    "faq": [
        ("How many eclipses are there in {year}?",
         "{solar} solar and {lunar} lunar, {total} in total."),
        ("Will I be able to see the eclipse?",
         "This page lists every eclipse on Earth. A lunar eclipse is visible from anywhere the Moon is above the "
         "horizon at that moment. A solar eclipse can only be seen from the strip the Moon's shadow passes over, "
         "so it may not be visible where you live."),
    ],
}
ECLIPSE_TYPE = {
    ("solar", "total"): "Total solar eclipse", ("solar", "annular"): "Annular solar eclipse",
    ("solar", "partial"): "Partial solar eclipse",
    ("solar", "annular-total"): "Hybrid solar eclipse",
    ("lunar", "total"): "Total lunar eclipse", ("lunar", "partial"): "Partial lunar eclipse",
    ("lunar", "penumbral"): "Penumbral lunar eclipse",
}
ECLIPSE_LINE = "{date}, {time} UTC · {deg}° {sign}"
ECLIPSE_SUN = "Sun"
ECLIPSE_MOON = "Moon"
ECLIPSE_EARTH = "Earth"
ECLIPSE_FIG = {
    "solar": "Diagram, not to scale: the Moon is between the Sun and Earth, and its shadow falls on Earth.",
    "lunar": "Diagram, not to scale: Earth is between the Sun and the Moon, and the Moon moves into Earth's shadow.",
}
ECLIPSE_FIG_KIND = {
    ("solar", "total"): "The Moon's full shadow reaches Earth.",
    ("solar", "annular"): "The Moon's full shadow falls short of Earth, leaving a ring of Sun around the Moon.",
    ("solar", "annular-total"): ("The Moon's full shadow barely reaches Earth: total in some places, annular in "
                                 "others."),
    ("solar", "partial"): "The Moon's full shadow misses Earth; only the partial shadow falls on it.",
    ("lunar", "total"): "The Moon is completely inside Earth's full shadow.",
    ("lunar", "partial"): "The Moon is partly inside Earth's full shadow.",
    ("lunar", "penumbral"): "The Moon passes only through Earth's partial shadow.",
}

# ---------- Головна ----------
INDEX = {
    # як українська головна (22.12.2026): карта з тлумаченням, потім калькулятори
    "title": f"Free Birth Chart Online with Interpretation — {SITE_NAME}",
    "h1": "Your birth chart, interpreted",
    "description": ("Free online birth chart with a plain-English reading: planets, houses, aspects, transits and "
                    "solar return. Plus Moon, Venus and Mars sign calculators and a Moon calendar."),
    "lead": ("The sky at the moment you were born had a pattern all its own. "
             f"{SITE_NAME} builds your birth chart and helps you see yourself in it: what inspires you, "
             "where your strengths lie and how to lean on them every day."),
    "calcs_title": "Free calculators",
    "cals_title": "Calendars",
    "card_more": "Open",
}
CARD_BLURB = {
    "en/zodiac-sign-calculator": "Your exact sign, even if you were born on the cusp.",
    "en/moon-sign-calculator": "The sign of your feelings. Shows both options if the Moon changed signs that day.",
    "en/mercury-sign-calculator": "How you think, talk and learn.",
    "en/venus-sign-calculator": "How you love and what gives you pleasure.",
    "en/mars-sign-calculator": "How you act and go after what you want.",
    "en/jupiter-sign-calculator": "Where you grow and where luck finds you.",
    "en/saturn-sign-calculator": "Your path to maturity and a solid foundation.",
    "en/north-node-calculator": "North and South Node: your direction of growth.",
    "en/chiron-sign-calculator": "Your sensitive spot and the strength that grows from it.",
    "en/lilith-sign-calculator": "The Black Moon: what you tend to keep hidden.",
    "en/rising-sign-calculator": ASC["card"],
    "en/midheaven-calculator": MC["card"],
    "en/descendant-calculator": DSC["card"],
    "en/moon-phase-today": "The Moon's phase and sign right now.",
    "en/full-moon-new-moon": "The next dates, their signs and what they mean.",
    "en/moon-calendar": "Moon phases and Moon signs for every day of the year.",
    "en/mercury-retrograde": "Exact dates and the shadow.",
    "en/retrograde-planets": "Every planet from Mercury to Pluto.",
    "en/eclipses": "The year's solar and lunar eclipses.",
}
NOT_FOUND = {"title": "Page not found", "text": "This page doesn't exist. Start from the home page:"}

# ======================================================================================
# Те, що українська версія бере з інших модулів (glyphs, interpret, texts_transits, retro, sky_today, texts_points)
# ======================================================================================
SIGN_NOM = {"Ari": "Aries", "Tau": "Taurus", "Gem": "Gemini", "Can": "Cancer", "Leo": "Leo", "Vir": "Virgo",
            "Lib": "Libra", "Sco": "Scorpio", "Sag": "Sagittarius", "Cap": "Capricorn", "Aqu": "Aquarius",
            "Pis": "Pisces"}
SIGN_LOC = {k: f"in {v}" for k, v in SIGN_NOM.items()}


def day_text(d, base_year=None):
    """«March 5» (рік той самий, що в заголовку сторінки) або «March 5, 2027»."""
    text = f"{MONTHS_NOM[d.month - 1]} {d.day}"
    return text if base_year == d.year else f"{text}, {d.year}"


def number(x):
    return str(x)


def span_words(days):
    """Тривалість для «from {min} to {max}»: «2 weeks», «1.5 months», «7 months», «2.5 years», «8 years»."""
    if days >= 730:
        years = round(days / 365.25 * 2) / 2
        return f"{years:g} years"
    if days < 56:
        weeks = max(1, round(days / 7))
        return f"{weeks} week" + ("" if weeks == 1 else "s")
    months = round(days / 30.44 * 2) / 2
    return f"{months:g} month" + ("" if months == 1 else "s")


def years_words(years):
    value = round(years, 1)
    return f"{value:g} year" + ("" if value == 1 else "s")


def duration(days):
    """Тривалість ретроградності: «3 weeks», «2.5 months», «5 months» (як retro.duration)."""
    if days < 45:
        n = max(1, round(days / 7))
        return f"{n} week" + ("" if n == 1 else "s")
    half = round(days / 30.44 * 2) / 2
    return f"{half:g} month" + ("" if half == 1 else "s")


def periods_text(n):
    return f"{n} period" + ("" if n == 1 else "s")


# Фази Місяця (порядок — як sky_today.PHASES: кожні 45° від молодика)
PHASES = ["New Moon", "Waxing Crescent", "First Quarter", "Waxing Gibbous", "Full Moon", "Waning Gibbous",
          "Last Quarter", "Waning Crescent"]
PHASE_MOOD = [
    "A time for quiet intentions: good for planning something new without rushing to show it.",
    "What you've planned starts to break through. A good moment for a small first step.",
    "A time for decisions and action: obstacles show you what needs adjusting.",
    "Things are gaining strength. Good for refining and getting the details right.",
    "Everything is in plain view: results, feelings, relationships. Time to notice what has worked out.",
    "A time for sharing: experience, what you've made, gratitude.",
    "A time to review: what to keep and what to let go.",
    "A time to rest and take stock before a new cycle begins.",
]
MOON_MOOD = {
    "Ari": "more drive and impatience; good for starting things.",
    "Tau": "a pull toward calm, good food and things you can rely on.",
    "Gem": "thoughts and conversations run faster; everything new is interesting.",
    "Can": "you're drawn to home and your people; feelings run finer.",
    "Leo": "a wish for warmth, play and attention.",
    "Vir": "good for tidying up and taking care of the small things.",
    "Lib": "harmony, beauty and agreements matter more.",
    "Sco": "feelings run deeper; you're drawn to the truth and to time alone.",
    "Sag": "a longing for space, meaning and travel.",
    "Cap": "good for planning and getting serious work done.",
    "Aqu": "you're drawn to friends, ideas and the unusual.",
    "Pis": "more dreaminess and sensitivity; good for creativity and rest.",
}

# Ретроградність (як texts_retro, лише те, що показує сайт)
RETRO_NAME = {"Mercury": "Mercury", "Venus": "Venus", "Mars": "Mars", "Jupiter": "Jupiter", "Saturn": "Saturn",
              "Uranus": "Uranus", "Neptune": "Neptune", "Pluto": "Pluto"}
RETRO_ADJ = {}                      # в англійській рід не потрібен
RETRO_FREQ = {
    "Mercury": "Happens three or four times a year; this time it lasts {dur}.",
    "Venus": "Happens about every year and a half; this time it lasts {dur}.",
    "Mars": ("Happens about every two years; this time it lasts {dur}. That makes it more of an event than the "
             "yearly retrogrades of Jupiter and Saturn."),
    "Jupiter": "Turns retrograde every year; this time it lasts {dur}, so it's a backdrop rather than an event.",
    "Saturn": "Turns retrograde every year; this time it lasts {dur}, so it's a backdrop rather than an event.",
    "Uranus": ("Turns retrograde every year; this time it lasts {dur}. It's a long backdrop that rarely shows up in "
               "day-to-day life."),
    "Neptune": ("Turns retrograde every year; this time it lasts {dur}. It's a quiet backdrop, felt more in your mood "
                "than in events."),
    "Pluto": ("Turns retrograde every year; this time it lasts {dur}. Shifts in this backdrop show up over months, not "
              "days."),
}
RETRO_GOOD = {
    "Mercury": "reread and correct your writing, pick up postponed conversations, reconnect with old acquaintances.",
    "Venus": "rethink what you truly value in relationships and spending, return to old passions.",
    "Mars": "finish what you've started, recharge, and look at where your energy actually goes.",
    "Jupiter": "complete the studies or plans you already have, and check that the goal is still yours.",
    "Saturn": "catch up on postponed obligations, review your schedule and your boundaries.",
    "Uranus": "come back to an old idea for change and calmly refine it.",
    "Neptune": "rest, create, and take an honest look at what you didn't want to see.",
    "Pluto": "let go of what has run its course and work through old fears.",
}
RETRO_CAREFUL = {
    "Mercury": "signing anything important without double-checking. Allow extra time for travel and messages.",
    "Venus": ("dramatic changes to your appearance and big beauty purchases. Decisions about relationships will be "
              "clearer after the planet turns direct."),
    "Mars": ("launching big new projects and settling arguments by force — it's better to talk your irritation "
             "through calmly."),
    "Jupiter": "taking on more than you can hold.",
    "Saturn": "cutting corners — a skipped step will come back to remind you.",
    "Uranus": "breaking off everything at once for the sake of freedom.",
    "Neptune": "promises that sound too good to be true — check the facts.",
    "Pluto": "pushing and controlling other people.",
}
RETRO_SHADOW_ABOUT = ("The shadow is the weeks before and after a retrograde, when the planet travels over the same "
                      "stretch of the zodiac. Before it, the themes are just appearing; after it, it's time to see "
                      "them through.")
RETRO_GOOD_LABEL = "A good time to:"
RETRO_CAREFUL_LABEL = "Be careful with:"

# ---------- Картинки прев'ю (og_image) ----------
OG_ALT_SITE = "birth chart with an interpretation in plain English"
OG_SITE_LINE = "Build your chart — free, no sign-up"
OG_CALC_KICKER = "Calculator"
OG_CALC_LINE = "Find out in a minute — then build your full chart"
OG_BUTTON = "Build a chart →"
OG_TAGLINE = "birth chart readings"
ADS_LABEL = "Advertisement"
