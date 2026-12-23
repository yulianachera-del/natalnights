"""English version of the «Бібліотека» (astrology library) — seo_site.py / seo_library.py build it under /en/library/
(20.12.2026, етап 2 англійської версії; прохання користувачки: не автоматичний переклад, природна англійська).

Тексти авторські англійською за змістом texts_library.py: довідка в третій особі («people with the Sun in Aries…»),
пізнавально, коротко, без води. Імена таблиць ті самі, що в texts_library.py, — seo_library бере модуль мови, що
збирається. Дані, які не є текстом (управителі, радості планет, стихії й хрести знаків), беруться з texts_library.
Користувачка ще не читала.
"""
import texts_library as _UK

FRAGMENT_TABLES = list(_UK.FRAGMENT_TABLES)
FRAGMENT_KEYS = list(_UK.FRAGMENT_KEYS)

# ---------- General ----------
TITLE = "Astrology Library"
MENU_TITLE = "Library"
MENU_ALL = "The whole library"
H1 = "Astrology Library"
DESCRIPTION = ("A plain-English astrology reference: the zodiac signs, the 12 houses, planets in signs and houses, "
               "aspects and retrograde planets. Short, interesting, no filler.")
LEAD = ("A short guide to what a birth chart is made of: twelve zodiac signs, twelve houses, ten planets, the aspects "
        "between them and retrograde planets. For each one you'll find the essence in a few words, some interesting "
        "facts and how they combine with one another.")
GROUP_SIGNS = "Zodiac signs"
GROUP_PLANETS = "Planets"
GROUP_HOUSES = "Houses"
GROUP_SIGNS_LEAD = "Twelve 30° slices of the sky. A sign describes style: how everything placed in it shows up."
GROUP_PLANETS_LEAD = ("The Sun, the Moon and eight planets. A planet shows what is at work: the mind, feelings, will, "
                      "growth.")
GROUP_HOUSES_LEAD = "Twelve areas of life. A house shows where it all happens: in money, work, relationships."
NAV_BACK = "Library"
PREV = "Previous"
NEXT = "Next"

SLUG = "en/library"
ANCHOR_SIGNS, ANCHOR_PLANETS, ANCHOR_HOUSES = "signs", "planets", "houses"
SIGN_SLUG, PLANET_SLUG, HOUSE_DIR = "signs", "planets", "houses"
# Page titles and search descriptions
SIGN_TITLE = "{name} Zodiac Sign: Traits, Myths and Planets"
SIGN_H1 = "{name}, the zodiac sign"
SIGN_DESC = "{name} ({dates}): {keywords}. The sign in brief, its myths and constellation, planets and houses in {name}."
PLANET_TITLE = "{name} in Astrology: Meaning in the Signs and Houses"
PLANET_H1 = "{name} in astrology"
PLANET_DESC = "{name} in the birth chart: {influence}. How the planet shows up in every sign and house."
HOUSE_TITLE = "The {nth} House in Astrology: {nick}"
HOUSE_H1 = "The {name}: {nick}"
HOUSE_DESC = "The {name} of the birth chart: {spheres}. How the house works in each zodiac sign."
HOUSE_FOOT = "Houses"
GROUP_ALL = "The whole library"

# Labels on the pages
SIGN_FACTS = "The sign at a glance"
DATES = "Sun in the sign"
DATES_NOTE = "approximate; the exact boundary shifts from year to year"
DATES_LINK = "exact calculator"
DATES_CALC = "en/zodiac-sign-calculator"
ELEMENT = "Element"
CROSS = "Modality"
RULER = "Ruler"
RULER_TRAD = "traditional ruler: {planet}"
RULER_TRAD_SHORT = "traditional:"
OPPOSITE = "Opposite sign"
ESSENCE = "Keywords"
MYTH_TITLE = "Myths and history"
PLANETS_IN_SIGN = "Planets {loc}"
HOUSES_IN_SIGN = "Houses {loc}"
PLANET_ABOUT = "What it stands for"
PLANET_INFLUENCE = "What it governs"
PLANET_RULES = "Rules"
PLANET_DIGNITY = "Where it's strongest and weakest"
PLANET_FACTS = "Good to know"
PLANET_SIGNS = "{planet} in the zodiac signs"
PLANET_HOUSES = "{planet} in the houses"
HOUSE_SPHERES = "Areas of life"
HOUSE_TYPE = "Type of house"
HOUSE_NATURAL = "Natural sign and ruler"
HOUSE_SIGNS = "The {house} in the zodiac signs"
POSITION = "Placement"
STRONG = "Strengths"
WEAK = "Weaknesses"
TRADITIONALLY = "traditional"
# Years of the slow planets in the signs (the years themselves are calculated by seo_library.slow_spans)
YEARS = "Years"
YEARS_NOW = "now, from {a} to {b}"
YEARS_NEXT = "next: {a}–{b}"
YEARS_LAST = "last time: {a}–{b}"
YEARS_NOTE = ("The years come from astronomical tables: for each sign, the planet's stay there that's closest to "
              "today. The span runs from the first entry to the final exit — at the start and end, retrograde motion "
              "can briefly carry the planet back into the neighboring sign.")
FEATURE = "In particular"
HOUSE_RULER_LINE = "The house ruler is {planet}."
HOUSE_RULER_NOTE = ("The sign on the cusp describes the style of a house, and the planet that rules that sign becomes "
                    "the house ruler. The house where the ruler sits shows where the energy of this house flows.")
SOON = "Texts on {what} are on the way."
SOON_PLANETS = "the other planets"
SOON_HOUSES = "the other houses"
SOON_IN_SIGNS = "{name} in the signs"
SOON_IN_HOUSES = "{name} in the houses"
IN_HOUSE_LINE = "in the {nth} house"
HOUSE_LOC_LINK = "{nth} house"
CHART_NOTE = ("In a real chart all of this works together: sign, house and the links to other planets. Build your "
              "own chart to read about your placement, not just a general description.")

DIGNITY_NAME = {
    "обитель": "domicile — its own sign, where the planet acts freely and naturally",
    "екзальтація": "exaltation — the planet is honored here, and its best qualities are amplified",
    "вигнання": "detriment — the sign opposite its own, where the planet is ill at ease and has to make an effort",
    "падіння": "fall — the sign opposite its exaltation, where the planet's strengths come out with more difficulty",
}
DIGNITY_LABEL = {"обитель": "Domicile", "екзальтація": "Exaltation", "вигнання": "Detriment", "падіння": "Fall"}
HOUSE_KIND = {
    "angular": "angular — planets here are at their strongest and most visible",
    "succedent": "succedent — it consolidates and builds on what the angular house began",
    "cadent": "cadent — it prepares change and works through learning, exchange and rethinking",
}
JOY_LINE = "the planet's joy — by tradition, this is where it feels most at home"
NATURAL_LINE = "the planet's natural house — in the zodiac it corresponds to its sign, {sign}"

ELEMENTS = {"fire": "fire", "earth": "earth", "air": "air", "water": "water"}
CROSSES = {"cardinal": "cardinal: to begin", "fixed": "fixed: to sustain", "mutable": "mutable: to adapt"}


def _sign(key, slug, dates, keywords, essence, myth):
    uk = _UK.SIGNS[key]
    return {"slug": slug, "dates": dates, "element": uk["element"], "cross": uk["cross"], "keywords": keywords,
            "essence": essence, "myth": myth}


# ---------- Signs ----------
SIGNS = {
    "Ari": _sign("Ari", "aries", "March 21 – April 20", "beginnings, courage, action, “me first”",
                 "The first sign of the zodiac, the spark that gets everything going. Aries acts directly and fast, "
                 "loves a challenge and isn't afraid to go first. The weak spot is impatience: starting is easy, "
                 "finishing is harder.",
                 ["Aries is the ram with the golden fleece that carried Phrixus and Helle, children of the Boeotian "
                  "king Athamas, away from their cruel stepmother. Helle fell from its back into the sea, and the "
                  "strait was named the Hellespont — today's Dardanelles.",
                  "The ram's golden fleece was hung in Colchis, and it was this fleece that Jason and the Argonauts "
                  "set out to find.",
                  "When the ancient Greeks mapped the zodiac, the spring equinox point lay in the constellation of "
                  "Aries. That's why the zodiac still starts with Aries, even though precession has since moved the "
                  "point into Pisces."]),
    "Tau": _sign("Tau", "taurus", "April 21 – May 20", "stability, the body, taste, reliability",
                 "Earth at its most generous: Taurus values what can be felt — food, touch, beauty, abundance. It's "
                 "slow but has stamina and stays loyal. The weak spot is stubbornness and a fear of change.",
                 ["Zeus turned himself into a white bull to carry off the Phoenician princess Europa to Crete. The "
                  "continent is named after her.",
                  "The constellation of Taurus holds two star clusters, the Pleiades and the Hyades, and the red star "
                  "Aldebaran is known as “the eye of the bull”.",
                  "It's also home to the Crab Nebula, the remains of a supernova that Chinese astronomers recorded "
                  "in 1054."]),
    "Gem": _sign("Gem", "gemini", "May 21 – June 21", "curiosity, words, flexibility, connections",
                 "The mind in motion: Gemini gathers news, ideas and acquaintances and moves easily from one to the "
                 "next. Witty, quick and young at heart. The weak spot is scattered attention.",
                 ["The Twins are Castor and Pollux, sons of Leda. Pollux was the immortal son of Zeus, and when "
                  "Castor was killed he shared his immortality with his brother: since then they take turns living "
                  "on Olympus and in the underworld.",
                  "The Dioscuri were seen as protectors of sailors; St. Elmo's fire on a ship's mast was taken as "
                  "their sign.",
                  "The two brightest stars of the constellation are still called Castor and Pollux. In 1930 Pluto "
                  "was discovered in Gemini."]),
    "Can": _sign("Can", "cancer", "June 22 – July 22", "home, care, memory, protection",
                 "The sign of home and roots: Cancer hides a sensitive soul under its shell and looks after the people "
                 "it considers its own. It remembers well and feels deeply. The weak spot is touchiness and "
                 "withdrawal.",
                 ["When Heracles fought the Lernaean Hydra, Hera sent a giant crab to bite his foot. Heracles crushed "
                  "it, and Hera placed the crab in the sky in gratitude.",
                  "Cancer is the faintest constellation of the zodiac, but it holds a lovely open star cluster, the "
                  "Beehive (Praesepe).",
                  "The Tropic of Cancer got its name because in ancient Greek times the Sun stood in Cancer on the "
                  "day of the summer solstice."]),
    "Leo": _sign("Leo", "leo", "July 23 – August 22", "heart, creativity, generosity, dignity",
                 "The sign of the Sun: Leo shines, warms and wants that light to be noticed. Generous, creative and "
                 "loyal to its own. The weak spot is pride and a painful reaction to criticism.",
                 ["No weapon could pierce the Nemean lion, so Heracles strangled it with his bare hands — the first "
                  "of his twelve labors. From then on he wore its hide as armor.",
                  "The constellation's brightest star is Regulus, Latin for “little king”. It lies almost on the "
                  "ecliptic, so the Moon often passes in front of it.",
                  "Every November the Leonid meteor shower seems to fly out of the constellation of Leo."]),
    "Vir": _sign("Vir", "virgo", "August 23 – September 22", "order, usefulness, precision, care",
                 "The craftsperson's sign: Virgo notices details, improves things and helps in practical ways. "
                 "Attentive, modest and hardworking. The weak spot is being overly critical — of itself most of all.",
                 ["Virgo is linked to Astraea, goddess of justice, the last of the gods to leave the earth when people "
                  "grew wicked — or to Demeter and Persephone, goddesses of the harvest.",
                  "Its brightest star is Spica, Latin for “ear of grain”. By comparing its position with older records, "
                  "Hipparchus discovered precession around 130 BC.",
                  "Virgo is the largest constellation of the zodiac and the second largest in the whole sky."]),
    "Lib": _sign("Lib", "libra", "September 23 – October 22", "balance, partnership, beauty, fairness",
                 "The sign of the pair and of harmony: Libra looks for balance, beauty and fairness in relationships. "
                 "Tactful, friendly and blessed with good taste. The weak spot is indecision and wanting to please "
                 "everyone.",
                 ["Libra is the only zodiac sign that shows an object rather than a living being.",
                  "The Greeks saw the claws of the Scorpion here; the Romans brought back the image of the scales, "
                  "already known to the Babylonians. The star names still “remember” the claws: Zubenelgenubi means "
                  "“the southern claw”.",
                  "In ancient Greek times the Sun stood here at the autumn equinox, when day and night are equal — "
                  "hence the image of scales in balance."]),
    "Sco": _sign("Sco", "scorpio", "October 23 – November 21", "depth, passion, power, rebirth",
                 "The deepest of the water signs: Scorpio looks for the core of things, real intimacy and the kind of "
                 "strength that has come through a crisis. Watchful and devoted. The weak spot is jealousy, suspicion "
                 "and going to extremes.",
                 ["The hunter Orion boasted that he would kill every animal on earth, so Gaia, goddess of the earth, "
                  "sent a scorpion that stung him. The two were placed on opposite sides of the sky: when Scorpius "
                  "rises, Orion sets.",
                  "The red star Antares got its name, “rival of Ares” — that is, of Mars — from its color. It's a "
                  "supergiant hundreds of times larger than the Sun.",
                  "In medieval tradition the higher symbol of Scorpio is the eagle. It belongs to the four fixed "
                  "signs together with the lion, the bull and the man (Aquarius)."]),
    "Sag": _sign("Sag", "sagittarius", "November 22 – December 21", "freedom, meaning, travel, faith",
                 "The traveler's and philosopher's sign: Sagittarius aims beyond the horizon — at new countries, "
                 "knowledge and meaning. Optimistic, frank and generous. The weak spot is overconfidence and "
                 "impatience with limits.",
                 ["Sagittarius is a centaur with a bow. It's often linked to the wise Chiron, teacher of Achilles and "
                  "Asclepius, and in another version to Crotus, son of Pan, credited with inventing archery.",
                  "The center of our galaxy, with its supermassive black hole, lies in the direction of Sagittarius.",
                  "The brightest stars of Sagittarius form a shape known in English as “the Teapot”."]),
    "Cap": _sign("Cap", "capricorn", "December 22 – January 19", "goals, responsibility, endurance, experience",
                 "The sign of the summit: Capricorn builds for the long term, step by step, and values results that "
                 "have stood the test of time. Serious, disciplined and dependable. The weak spot is coldness and "
                 "being too demanding of itself.",
                 ["Capricorn is the sea-goat: the head and forelegs of a goat with the tail of a fish. In the Greek "
                  "myth, the god Pan leapt into the Nile to escape the monster Typhon and turned half into a fish.",
                  "Another version links it to the goat Amalthea, who nursed the infant Zeus; her horn became the "
                  "horn of plenty.",
                  "The Tropic of Capricorn got its name because in ancient Greek times the Sun stood in this "
                  "constellation at the winter solstice. The goat-fish itself is even older — it was known in "
                  "Babylon."]),
    "Aqu": _sign("Aqu", "aquarius", "January 20 – February 18", "freedom, ideas, friendship, the future",
                 "The reformer's sign: Aquarius thinks beyond the rules and cares about the common cause. Independent, "
                 "friendly and original. The weak spot is detachment and stubbornness about its convictions.",
                 ["Aquarius is Ganymede, the most beautiful youth of Troy. Zeus's eagle carried him off to Olympus, "
                  "where he became cupbearer to the gods.",
                  "The constellation lies in the “watery” part of the sky next to Pisces, Cetus and Piscis Austrinus "
                  "— in Babylon this region was linked to rains and floods.",
                  "The “Age of Aquarius” is the time when precession will carry the spring equinox point from Pisces "
                  "into Aquarius. Astronomers and astrologers disagree about exactly when."]),
    "Pis": _sign("Pis", "pisces", "February 19 – March 20", "compassion, imagination, intuition, oneness",
                 "The last sign of the circle: Pisces feels everything and everyone and lives through imagination and "
                 "dreams. Sensitive, creative and big-hearted. The weak spot is blurred boundaries and escaping from "
                 "reality.",
                 ["Fleeing Typhon, Aphrodite and her son Eros turned into fish and tied themselves together with a cord "
                  "so as not to lose each other. The star at the knot of that cord is called Alrescha, “the cord”.",
                  "The spring equinox point — the start of the tropical zodiac, 0° Aries — now lies in the "
                  "constellation of Pisces.",
                  "The fish was one of the earliest Christian symbols, and the last two thousand years are often "
                  "called the “Age of Pisces”."]),
}

# ---------- Planets ----------
PLANETS = {
    "Sun": {
        "slug": "sun",
        "about": ("The center of the chart: vitality, will and the conscious self — who a person wants to become and "
                  "how they shine for others."),
        "influence": "self-esteem, creativity, leadership, father and authority figures, vitality",
        "facts": [
            "Over a year the Sun travels the whole zodiac, spending about a month in each sign. That's why the Sun "
            "sign is simply called your “zodiac sign”.",
            "In myth it's Helios, who drives his fiery chariot across the sky every day, and Apollo, god of light "
            "and the arts.",
            "In astrology the Sun and the Moon are called the luminaries rather than planets, but in a chart they "
            "work alongside all the others.",
        ],
    },
    "Moon": {
        "slug": "moon",
        "about": "Feelings, needs and habits: instinctive reactions and everything that makes a person feel safe and at home.",
        "influence": "emotions and mood, home and care, mother, well-being, memory and habits",
        "facts": [
            "The fastest body in the chart: the Moon goes around the zodiac in 27.3 days — about two and a half "
            "days in each sign. That's why the birth time matters for the Moon sign.",
            "An average of 29.5 days passes from one new Moon to the next — calendars have been built on this "
            "rhythm since ancient times.",
            "In myth it's Selene and Artemis. In many cultures the Moon is tied to motherhood and the passing of "
            "time.",
        ],
    },
    "Mercury": {
        "slug": "mercury",
        "about": "Mind and language: how a person thinks, speaks, learns, negotiates and exchanges information.",
        "influence": "thinking, speech and writing, learning, trade, short trips, brothers and sisters",
        "facts": [
            "In the sky Mercury never strays more than 28° from the Sun, so it's always in the same sign as the Sun "
            "or a neighboring one.",
            "About three times a year Mercury turns retrograde: seen from Earth, it seems to move backward.",
            "Named after Mercury, the Greek Hermes — messenger of the gods and patron of trade, travelers and "
            "words.",
        ],
    },
    "Venus": {
        "slug": "venus",
        "about": "Love, beauty and values: what a person enjoys, whom and what they choose, and how they take pleasure.",
        "influence": "love and attraction, taste and art, money and comfort, friendship, harmony in relationships",
        "facts": [
            "The brightest planet in the sky, the “morning star” or “evening star”. It never strays more than 47° "
            "from the Sun.",
            "Over eight years, the points where Venus catches up with the Sun trace an almost perfect five-pointed "
            "star in the sky.",
            "Named after the Roman goddess of love, the Greek Aphrodite.",
        ],
    },
    "Mars": {
        "slug": "mars",
        "about": "The energy of action: how a person wants, fights, defends themselves and gets what they're after.",
        "influence": "will and drive, passion, sport and physical strength, conflict, courage, anger",
        "facts": [
            "Mars gets its red color from iron oxide on its surface. It goes around the zodiac in about two years.",
            "Its moons are Phobos and Deimos, “Fear” and “Dread”, like the sons of the god of war.",
            "Named after the Roman god of war, the Greek Ares.",
        ],
    },
    "Jupiter": {
        "slug": "jupiter",
        "about": "Growth and meaning: where a person expands, believes, learns and gets lucky.",
        "influence": "opportunity and luck, education, travel, worldview and faith, generosity, the law",
        "facts": [
            "The largest planet in the Solar System. It goes around the zodiac in about 12 years — a sign a year.",
            "Ancient Chinese astronomers called Jupiter the “Year Star” and counted years by it.",
            "Named after Jupiter, the Greek Zeus, king of the gods.",
        ],
    },
    "Saturn": {
        "slug": "saturn",
        "about": "Structure and time: limits, duties, discipline and what a person builds to last.",
        "influence": "responsibility, fears and limits, a long career, authority, maturity",
        "facts": [
            "The farthest planet visible to the naked eye; until 1781 it was thought to mark the edge of the Solar "
            "System.",
            "Saturn takes about 29.5 years to go around the zodiac. Astrologers see its return to its birth "
            "position — at about 29 and 58 — as milestones of growing up.",
            "Named after the Roman Saturn, the Greek Cronus; the Romans held the Saturnalia festival in his honor.",
        ],
    },
    "Uranus": {
        "slug": "uranus",
        "about": "Freedom and surprises: where a person wants to be different, breaks the familiar and invents the new.",
        "influence": "independence, sudden change, technology, new ideas, rebellion, communities",
        "facts": [
            "The first planet discovered with a telescope: William Herschel spotted it in 1781.",
            "It goes around the zodiac in 84 years — about seven years in each sign, so its sign describes a "
            "generation more than a person.",
            "It rotates as if lying on its side: its axis is tilted by almost 98°.",
        ],
    },
    "Neptune": {
        "slug": "neptune",
        "about": "Dreams and dissolving: imagination, compassion, faith — and the fog it's easy to get lost in.",
        "influence": "intuition, art and music, spirituality, ideals, illusions and addictions",
        "facts": [
            "Discovered “with the tip of a pen”: in 1846 Urbain Le Verrier calculated where the planet had to be, "
            "and Johann Galle found it almost exactly there.",
            "Neptune spends about 14 years in a sign and takes 165 years to go around the whole zodiac.",
            "Named after the Roman god of the sea, the Greek Poseidon.",
        ],
    },
    "Pluto": {
        "slug": "pluto",
        "about": "Power and deep change: what in a person dies and is reborn, and where they come up against power.",
        "influence": "crises and rebirth, power and control, hidden things, psychology, shared resources",
        "facts": [
            "Discovered in 1930 by Clyde Tombaugh. In 2006 astronomers reclassified it as a dwarf planet, but in "
            "astrology it remains a full point in the chart.",
            "Its orbit is elongated, so Pluto spends anywhere from 11 to more than 30 years in a sign; the whole "
            "circle takes about 248 years.",
            "The name was suggested by Venetia Burney, an eleven-year-old schoolgirl from Oxford — after the god "
            "of the underworld.",
        ],
    },
}
PLANET_ORDER = list(PLANETS)
RULERS = _UK.RULERS
RULERS_TRAD = _UK.RULERS_TRAD
JOY = _UK.JOY

# ---------- Houses ----------
HOUSES = {
    1: {"nick": "Self and Beginnings",
        "spheres": "personality, body and appearance, temperament, first impressions, new ventures",
        "text": ("The house that begins at the Ascendant. It shows how a person steps into the world: their manner, "
                 "physical energy and what others notice first.")},
    2: {"nick": "The Treasury",
        "spheres": "money and income, possessions, talents, self-worth",
        "text": ("The house of personal resources: what a person has, can do and values. It describes their attitude "
                 "to money and their sense of their own worth.")},
    3: {"nick": "The Messenger",
        "spheres": "communication, learning, brothers and sisters, neighbors, short trips",
        "text": ("The house of the near world: conversations, messages, school and everyday routes. It shows how a "
                 "person thinks out loud and trades information.")},
    4: {"nick": "Roots",
        "spheres": "home and family, parents, origins, property, inner foundation",
        "text": ("The lowest point of the chart, beginning at the IC. This is family history, the home a person grew "
                 "up in and the place where they feel safe.")},
    5: {"nick": "The Stage",
        "spheres": "creativity, romance, children, hobbies, play and risk",
        "text": "The house of joy and self-expression: everything done for pleasure, from romance to creative projects."},
    6: {"nick": "The Workshop",
        "spheres": "daily work, duties, routine, health, pets",
        "text": ("The house of everyday life: how an ordinary day is organized, how a person works, looks after their "
                 "body and keeps things in order.")},
    7: {"nick": "The Mirror",
        "spheres": "marriage and partnership, business alliances, contracts, open rivals",
        "text": ("The house that begins at the Descendant — the house of “you”. It shows whom a person chooses to have "
                 "by their side and what they learn in one-to-one relationships.")},
    8: {"nick": "The Depths",
        "spheres": "shared money, loans and inheritance, intimacy, crises, deep change",
        "text": ("The house of what a person shares with others and what changes them from within: trust, risk, loss "
                 "and renewal.")},
    9: {"nick": "The Horizon",
        "spheres": "travel, higher education, worldview, faith, foreign countries, books and teachers",
        "text": ("The house of expansion: everything that takes a person beyond the familiar — long journeys, big "
                 "ideas and the search for meaning.")},
    10: {"nick": "The Summit",
         "spheres": "career, calling, status, reputation, bosses",
         "text": ("The house that begins at the MC, the highest point of the chart. It shows a person's goals, their "
                  "public role and how they're seen by the world.")},
    11: {"nick": "The Circle",
         "spheres": "friends, like-minded people, communities, hopes and plans for the future",
         "text": "The house of “we”: friends, teams and goals that reach beyond one's own life."},
    12: {"nick": "Behind the Scenes",
         "spheres": "the unconscious, solitude, hidden things, service, retreat from the world",
         "text": ("The last house of the circle — endings and quiet. It holds what works unseen: fears, dreams, "
                  "intuition and the need to be alone.")},
}
ORDINAL = {1: "1st", 2: "2nd", 3: "3rd", 4: "4th", 5: "5th", 6: "6th", 7: "7th", 8: "8th", 9: "9th", 10: "10th",
           11: "11th", 12: "12th"}
HOUSE_NAME = "{nth} house"
HOUSE_SLUG = "house-{n}"

# ---------- Names (Ukrainian ones come from natal_core, glyphs and interpret) ----------
PLANET_NAME = {"Sun": "Sun", "Moon": "Moon", "Mercury": "Mercury", "Venus": "Venus", "Mars": "Mars",
               "Jupiter": "Jupiter", "Saturn": "Saturn", "Uranus": "Uranus", "Neptune": "Neptune", "Pluto": "Pluto"}
# «the Sun», «the Moon» inside a sentence; other planets have no article
PLANET_THE = {"Sun": "the Sun", "Moon": "the Moon"}
SIGN_NAME = {"Ari": "Aries", "Tau": "Taurus", "Gem": "Gemini", "Can": "Cancer", "Leo": "Leo", "Vir": "Virgo",
             "Lib": "Libra", "Sco": "Scorpio", "Sag": "Sagittarius", "Cap": "Capricorn", "Aqu": "Aquarius",
             "Pis": "Pisces"}
SIGN_LOC = {k: "in " + v for k, v in SIGN_NAME.items()}
ASPECT_NAME = {"conjunction": "conjunction", "sextile": "sextile", "square": "square", "trine": "trine",
               "opposition": "opposition", "semi-sextile": "semi-sextile", "quintile": "quintile",
               "quincunx": "quincunx"}
DECIMAL = "."

# ---------- Planets in signs, planets in houses, houses in signs ----------
# Written in texts_library_en_combos.py (the same shape as in texts_library); what isn't written yet isn't shown.
from texts_library_en_combos import PLANET_IN_SIGN, PLANET_IN_HOUSE, HOUSE_IN_SIGN  # noqa: E402

# ---------- Aspects ----------
GROUP_ASPECTS = "Aspects"
GROUP_ASPECTS_LEAD = ("Angles between planets. An aspect shows how two planets work together: whether they boost, "
                      "support or argue with each other.")
ANCHOR_ASPECTS = "aspects"
ASPECT_DIR = "aspects"
ASPECT_TITLE = "{name} in Astrology: the {angle} Aspect, Meaning and Orb"
ASPECT_H1 = "{name} in astrology"
ASPECT_DESC = "The {name} ({angle}) in the birth chart: {nick}. What the aspect means, which signs it links, orb and facts."
ASPECT_FACTS = "The aspect at a glance"
ASPECT_ANGLE = "Angle"
ASPECT_CIRCLE = "Share of the circle"
ASPECT_SIGNS = "Signs"
ASPECT_EXAMPLE = "Example"
ASPECT_ORB = "Orb on this site"
ASPECT_KIND = "Type"
ASPECT_HOW = "How it shows up"
ASPECT_SIGNS_NOTE = ("Aspects are measured in degrees, not by sign. So near the edge of a sign an aspect sometimes "
                     "links different elements than usual.")
ASPECT_ORB_NOTE = ("The orb is how far an aspect may be from the exact angle. Astrologers use different orbs; this is "
                   "the one this site works with.")
CIRCLE_ZERO = "the planets sit side by side, the angle is close to zero"
CIRCLE_PART = "{part} of the circle"
ASPECT_REL = {
    "same": "the same sign: shared element and modality",
    "next": "neighboring signs: different elements and different modalities",
    "friendly": "signs two apart: elements that get on well — {pairs}",
    "cross": "signs of the same modality but different elements",
    "element": "signs of the same element",
    "opposite": "opposite signs: the same modality and elements that complement each other — {pairs}",
    "far": "signs with no shared element or modality",
    "none": "the angle doesn't match sign boundaries — it's {signs} plus {deg}°, so any elements can meet",
}
ASPECT_PAIRS = "{a} and {b}"
SIGNS_COUNT = {1: "one sign", 2: "two signs", 3: "three signs", 4: "four signs", 5: "five signs"}
ASPECT_EXAMPLE_TEXT = "{deg_a}° {sign_a} — {deg_b}° {sign_b}"
ORB_MAJOR = "up to {natal}° in the birth chart, up to {transit}° in transits"
ORB_MINOR = "up to {orb}° in the birth chart, in a separate list of minor aspects"
ORB_YOD = "up to {orb}°, only within a yod"
ASPECT_KINDS = {"major": "major (classical) aspect", "minor": "minor aspect"}

ASPECTS = {
    "conjunction": {
        "slug": "conjunction", "kind": "major", "nick": "two planets side by side",
        "keywords": "merging, amplifying, focus, a new quality",
        "essence": ("Two planets sit next to each other and act as one. Their themes merge and amplify each other, "
                    "which is why a conjunction stands out in a chart right away."),
        "how": ("What a conjunction is like depends on the planets. Venus with Jupiter adds warmth and ease, while "
                "Mars with Saturn adds tension between drive and restraint. A person rarely feels these planets "
                "separately: to them it's a single trait."),
        "plus": "strong focus, wholeness, the energy of two planets pulling in one direction",
        "minus": "it's hard to tell one planet from the other; extremes when conflicting forces end up together",
        "facts": [
            "One of the five aspects already used by the Alexandrian astronomer Claudius Ptolemy.",
            "Almost all astrologers give the conjunction the widest orb: planets side by side are noticeable even "
            "a few degrees apart.",
            "The meetings of Jupiter and Saturn have long been called “great conjunctions”. In his 1606 book “On the "
            "New Star”, Kepler showed how these meetings move from one element to the next.",
        ],
    },
    "sextile": {
        "slug": "sextile", "kind": "major", "nick": "an opportunity waiting for a step",
        "keywords": "opportunity, exchange, cooperation, skill",
        "essence": ("A sextile links planets that find it easy to agree. But on its own it does nothing: the benefit "
                    "appears when the person acts."),
        "how": ("A sextile gives two planets a common language: one makes a suggestion, the other picks it up. It "
                "shows most often in conversation, learning and teamwork. It's more concrete than a trine and more "
                "turned toward the people around."),
        "plus": "ease in communication, the knack of combining different abilities, readiness to seize a chance",
        "minus": "an opportunity can slip by unnoticed if nobody responds to it",
        "facts": [
            "One of Ptolemy's five classical aspects. Together with the trine it counts as an “easy” aspect.",
            "The sextile is often called the aspect of communication: it's about trading ideas, meeting people and "
            "making agreements.",
            "Its orb is usually a little narrower than that of the conjunction, square, trine and opposition.",
        ],
    },
    "square": {
        "slug": "square", "kind": "major", "nick": "tension that pushes to act",
        "keywords": "friction, challenge, action, growth",
        "essence": ("Planets in a square pull in different directions. The friction doesn't let a person stand still "
                    "and makes them look for a solution."),
        "how": ("A square feels like two needs arguing: you want both at once. A person may swing between them for a "
                "long time. Yet it's the square that gives strength and persistence once they learn to act rather "
                "than avoid the tension."),
        "plus": "energy, courage, the ability to overcome obstacles, experience gained through one's own effort",
        "minus": "inner strain, hasty decisions, conflicts that keep coming back",
        "facts": [
            "One of Ptolemy's five aspects. Together with the opposition it counts as a “hard” aspect.",
            "Some astrologers call the square the most interesting aspect: it gives strength to those with enough "
            "courage and stamina.",
            "“Square” here isn't a shape but a right angle between two planets on the chart wheel.",
        ],
    },
    "trine": {
        "slug": "trine", "kind": "major", "nick": "natural ease and a gift",
        "keywords": "harmony, gift, ease, good fortune",
        "essence": ("A trine usually links signs of the same element, so the planets understand each other "
                    "effortlessly. It's the most harmonious of the major aspects."),
        "how": ("A trine is what comes naturally: a talent, support, a lucky coincidence. People often don't notice "
                "it, because to them it's normal. Its risk is passivity: a gift that isn't developed stays unused."),
        "plus": "natural talent, inner calm, the ability to accept support",
        "minus": "laziness, getting used to comfort, underrating one's own gift",
        "facts": [
            "One of Ptolemy's five aspects. Together with the sextile it counts as an “easy” aspect.",
            "The name comes from the Greek for “triangle”. The three signs of one element form an equilateral "
            "triangle on the circle, which is why the elements are also called triplicities, or trigons.",
        ],
    },
    "opposition": {
        "slug": "opposition", "kind": "major", "nick": "two poles in search of balance",
        "keywords": "polarity, balance, other people, awareness",
        "essence": ("The planets face each other from opposite signs. They pull in opposite directions, and the main "
                    "task of an opposition is to find a balance."),
        "how": ("An opposition is like a seesaw: a person gives themselves to one planet, then rushes to the other. "
                "Often they see one of the two in other people — partners, rivals, loved ones. Once they can hold "
                "both poles, an opposition gives a broad view and a talent for negotiation."),
        "plus": "a broad view, seeing both sides, a gift for partnership",
        "minus": "swinging between extremes, a habit of blaming others for difficulties",
        "facts": [
            "One of Ptolemy's five aspects. The opposition was traditionally seen as unfavorable, while modern "
            "astrologers also see it as a path to maturity.",
            "The best-known opposition is the full Moon: the Sun and the Moon stand opposite each other.",
        ],
    },
    "semi-sextile": {
        "slug": "semi-sextile", "kind": "minor", "nick": "neighbors who speak different languages",
        "keywords": "neighborliness, subtle friction, adjustment",
        "essence": ("A semi-sextile usually links neighboring signs that have nothing in common. The tension between "
                    "the planets is quiet but constant."),
        "how": ("The two planets are close but don't understand each other well. A person feels it as a minor "
                "discomfort rather than a conflict. Gradually they learn to combine two different needs, and that "
                "becomes a useful skill."),
        "plus": "flexibility, the ability to adapt, a practical blend of different qualities",
        "minus": "a slight but constant sense of unease that's hard to explain",
        "facts": [
            "A minor aspect. Some sources describe it as mildly harmonious, others as an aspect of subtle friction.",
            "Its orb is narrow: usually about 1°.",
        ],
    },
    "quintile": {
        "slug": "quintile", "kind": "minor", "nick": "creative flair and a signature style",
        "keywords": "talent, creativity, craft, originality",
        "essence": ("The quintile is linked to creative ability and a knack for seeing patterns. It doesn't press "
                    "like a square, and it doesn't come for free like a trine."),
        "how": ("A quintile shows up as a particular flair that unfolds through practice and a style of one's own. "
                "The planets in a quintile hint at what exactly a person could master. Without working on it, this "
                "flair easily goes unnoticed."),
        "plus": "originality, a creative approach, a flair for craft and problem-solving",
        "minus": "the ability is easy to overlook and never develop",
        "facts": [
            "The quintile is among the aspects Johannes Kepler described in “The Harmony of the World” (1619). "
            "Ptolemy didn't use it.",
            "Its orb is very narrow: usually from half a degree to two.",
        ],
    },
    "quincunx": {
        "slug": "quincunx", "kind": "minor", "nick": "two themes that need constant adjusting",
        "keywords": "adjustment, correction, discomfort, the search for balance",
        "essence": ("A quincunx links signs with no shared element or modality, so the planets don't understand each "
                    "other well. The tension doesn't explode as in a square; it builds up."),
        "how": ("A person keeps adjusting something, and each time only for a while: it seems that one area of life "
                "gets in the way of another. A quick, final solution rarely works here. Once they accept constant "
                "fine-tuning as normal, these planets start working together."),
        "plus": "flexibility, attention to detail, the ability to change approach",
        "minus": "a sense of discomfort, tiredness from constant correcting",
        "facts": [
            "Its other name is the inconjunct, meaning “not joined”.",
            "Two planets in a sextile, both quincunx a third, form the figure called a yod. It's also known as the "
            "“Finger of God”.",
        ],
    },
}
ASPECT_ORDER = list(ASPECTS)

# ---------- Retrograde planets in the chart ----------
GROUP_RETRO = "Retrograde planets"
GROUP_RETRO_LEAD = ("Planets that, at the moment of birth, seemed from Earth to be moving backward. What this means in "
                    "a birth chart, how often it happens and how it differs from a retrograde in the sky.")
ANCHOR_RETRO = "retrograde"
RETRO_SLUG = "retrograde"
RETRO_MENU_ALL = "What retrograde means"
RETRO_TITLE = "Retrograde Planets in the Birth Chart: What They Mean"
RETRO_H1 = "Retrograde planets in the birth chart"
RETRO_DESC = ("What a retrograde planet means in a birth chart: Mercury, Venus, Mars and the outer planets, how often "
              "it happens and how it differs from a retrograde in the sky.")
RETRO_LEAD = ("A retrograde planet in a chart is one that, at the moment of birth, seemed from Earth to be moving "
              "backward. In the table of planets it's marked with the letter R or Rx.")
RETRO_SECTIONS = [
    ("Why a planet “goes backward”",
     "No planet actually turns back. Earth is moving along its orbit too, and when it overtakes a more distant "
     "planet, that planet seems to stop in the sky, step back and then move forward again. In the same way, a car "
     "you overtake on the highway seems for a moment to be going backward. Mercury and Venus “step back” when they "
     "pass between the Sun and Earth."),
    ("The Sun and the Moon are never retrograde",
     "Seen from Earth, the Sun and the Moon always move forward through the zodiac. So only planets can be "
     "retrograde in a chart — from Mercury to Pluto."),
    ("What a retrograde planet means in a chart",
     "The energy of such a planet is turned inward: a person first lives through and thinks over its theme, and only "
     "then shows it outwardly. The theme may unfold later, by an unusual route or through returning to something "
     "already covered. A retrograde planet isn't weaker than the others; it works differently."),
    ("Personal and outer planets",
     "Retrogrades matter most for Mercury, Venus and Mars: they describe how a person thinks, feels and acts. "
     "Jupiter, Saturn, Uranus, Neptune and Pluto are retrograde for months every year, so in a chart it's an "
     "ordinary thing. Their retrograde is read as a shade of meaning, together with the sign, house and aspects."),
    ("A refinement, not a verdict",
     "A planet's sign, house and aspects weigh more than its motion. That's why many astrologers don't bring up "
     "retrogrades when they first look at a chart. Traditional astrology saw delays and obstacles in them, while "
     "modern astrology sees a different, inward way of expression."),
]
RETRO_HISTORY_TITLE = "A little history"
RETRO_HISTORY = [
    "The word “retrograde” comes from the Latin for “stepping backward”.",
    "The word “planet” means “wanderer” in Greek. Ancient astronomers were puzzled that these lights sometimes "
    "moved forward and sometimes stepped back.",
    "To explain the backward steps, back in the 3rd century BC Apollonius proposed epicycles — small circles a "
    "planet travels along while it circles the Earth.",
    "Ptolemy used the words “retrograde” and “direct” for the motion of planets among the stars. That it's only an "
    "illusion caused by Earth's own motion was understood in Copernicus's time.",
]
RETRO_TABLE_TITLE = "How often planets are retrograde"
RETRO_COL_PLANET = "Planet"
RETRO_COL_EVERY = "Turns retrograde"
RETRO_COL_LONG = "Retrograde lasts"
RETRO_COL_SHARE = "People born with it retrograde"
RETRO_TABLE_NOTE = ("Calculated from astronomical tables for {a}–{b}. The share of people is the share of time the "
                    "planet is retrograde: that's what you get if births are spread evenly through the year.")
RETRO_CALENDAR = "When the planets are retrograde this year and next — see the {link}."
RETRO_CALENDAR_LINK = "retrograde planets calendar"
RETRO_ARTICLES = "Each planet in detail"
RETRO_PLANET_TITLE = "{adj} {name} in the Birth Chart: Meaning"
RETRO_PLANET_H1 = "{adj} {name} in the birth chart"
RETRO_PLANET_DESC = "{adj} {name} in the birth chart: {nick}. What it means, strengths and weaknesses, how common it is."
RETRO_ADJ = {"m": "Retrograde", "f": "Retrograde"}
RETRO_FACTS = "Retrograde at a glance"
RETRO_HOW = "How it shows up"
RETRO_MORE = "Retrograde"
RETRO_PLANET_LINK = "{adj} {name} in the birth chart"
RETRO_ABOUT_PLANET = "About the planet itself"
RETRO_BACK = "Retrograde planets"
RETRO_EVERY_DAYS = "every {days} days"
RETRO_EVERY_YEAR = "about once a year, every {days} days"
RETRO_EVERY_YEARS = "once every {years} years"
RETRO_LONG_TEXT = "{a} to {b} days"
RETRO_SHARE_TEXT = "about {p}%"

RETRO_PLANETS = {
    "Mercury": {
        "slug": "mercury", "nick": "a mind that comes back to check",
        "keywords": "reflection, depth, double-checking, a train of thought of one's own",
        "essence": ("With Mercury retrograde, the mind works inward: it thinks first and speaks later. Such a person "
                    "takes in information more slowly but more deeply."),
        "how": ("They often ask again, reread and go back to what was said. An answer on the spot is harder for them "
                "than a considered one. Their thoughts take unusual routes, so they notice what others miss."),
        "plus": "depth of thought, attention to detail, an original angle, humor with a logic of its own",
        "minus": "second-guessing their own words, slow reactions in conversation, a habit of checking many times",
        "facts": [
            "Mercury retrograde in a birth chart isn't the same as Mercury retrograde in the sky right now. The sky "
            "changes within weeks, while a birth chart describes a lasting trait.",
            "Mercury turns retrograde more often than any other planet, several times a year. So a retrograde "
            "Mercury in a birth chart is fairly common.",
        ],
    },
    "Venus": {
        "slug": "venus", "nick": "love and taste shaped by one's own experience",
        "keywords": "personal values, depth of feeling, reserve, independent taste",
        "essence": ("With Venus retrograde, feelings run deep but don't always show. Such a person forms their own "
                    "values and taste rather than following fashion."),
        "how": ("In relationships they need time to understand what they really feel. Light small talk can be harder "
                "for them than a serious conversation. Sometimes reserve hides doubts about their own worth, and then "
                "it matters to learn to value themselves without others' approval."),
        "plus": "depth of feeling, loyalty to their values, independent taste, taking closeness seriously",
        "minus": "shyness, doubts about their own worth, a habit of hiding feelings",
        "facts": [
            "Venus retrograde is the rarest retrograde in birth charts: fewer people have it than any other "
            "retrograde planet.",
            "Venus moves backward around its inferior conjunction with the Sun, when it passes between the Sun and "
            "Earth.",
        ],
    },
    "Mars": {
        "slug": "mars", "nick": "strength that gathers inside first",
        "keywords": "considered action, inner energy, one's own pace, conviction",
        "essence": ("With Mars retrograde, energy first builds up inside. Such a person weighs things for a long time "
                    "before acting, but then acts with deep conviction."),
        "how": ("Head-on competition and pressure can unsettle them, and anger sometimes bursts out suddenly after "
                "being held back for a long time. They more often reach their goals by indirect routes. They work "
                "best at their own pace, without being rushed."),
        "plus": "stamina, thoughtfulness, inner strength, the ability to act in their own way",
        "minus": "difficulty standing up for themselves, held-back anger that suddenly breaks through, doubting "
                 "their own strength",
        "facts": [
            "Mars turns retrograde less often than any other planet, so a retrograde Mars in a chart is uncommon.",
            "The middle of a Mars retrograde falls at its opposition, when Earth passes between the Sun and Mars.",
        ],
    },
    "Jupiter": {
        "slug": "jupiter", "nick": "faith and growth found along one's own path",
        "keywords": "personal convictions, inner growth, first-hand experience",
        "essence": ("With Jupiter retrograde, a person looks for meaning and faith on their own. Ready-made answers "
                    "and other people's authority convince them less than their own experience."),
        "how": ("Their views may be unusual, and their growth goes inward: understanding first, outward success "
                "later. They're reluctant to rely on luck, so they plan carefully. Sometimes they need to allow "
                "themselves what others take for granted without hesitation."),
        "plus": "independent views, wisdom drawn from experience, prudence",
        "minus": "distrust of good luck, worrying too much about the future, doubting they deserve good things",
        "facts": [
            "Jupiter is retrograde for several months every year, so a retrograde Jupiter in a chart is ordinary, "
            "not rare.",
            "As with the other outer planets, Jupiter's retrograde is a refinement rather than a main trait: its sign "
            "and house matter more.",
        ],
    },
    "Saturn": {
        "slug": "saturn", "nick": "inner discipline and rules of one's own",
        "keywords": "responsibility, self-control, inner rules",
        "essence": ("Saturn retrograde turns limits and duties inward. Such a person is their own strict judge and "
                    "learns their own rules through personal experience."),
        "how": ("On the outside they may look confident, while inside they doubt themselves and fear letting someone "
                "down. Formal rules and protocol sometimes make them tense. Over the years they develop a discipline "
                "of their own that holds better than any outside demand."),
        "plus": "self-discipline, responsibility, maturity earned through their own work",
        "minus": "guilt, being too demanding of themselves, a hidden fear of failure",
        "facts": [
            "Saturn is retrograde for several months every year, so this placement is common in birth charts.",
            "Saturn turns retrograde about once a year — every time Earth catches up with it along its orbit.",
        ],
    },
    "Uranus": {
        "slug": "uranus", "nick": "freedom that grows from within",
        "keywords": "inner independence, quiet change, originality",
        "essence": ("Uranus retrograde makes the need for freedom an inner one. Such a person changes quietly, and "
                    "how different they are isn't always visible from outside."),
        "how": ("They may hide their quirks and be wary of sudden change. The strain of holding back sometimes breaks "
                "out in a sudden rebellion, after which life returns to its usual course. They do best when their "
                "independence has a calm outlet in everyday life."),
        "plus": "original thinking, inner freedom, the ability to change gradually",
        "minus": "fear of change, hidden discontent, sudden outbursts after long patience",
        "facts": [
            "Uranus is retrograde for about five months every year, so a great many people have it retrograde, and "
            "it partly describes a generation.",
            "Uranus was the first planet discovered with a telescope: William Herschel found it in 1781.",
        ],
    },
    "Neptune": {
        "slug": "neptune", "nick": "dreams and faith kept out of sight",
        "keywords": "inner world, dreams, compassion, intuition",
        "essence": ("Neptune retrograde turns dreams, faith and compassion inward. Such a person rarely shows their "
                    "vulnerability and spiritual search."),
        "how": ("They guard their inner world and share it only with those close to them. Sometimes they're afraid "
                "to dream too boldly, or they expect the worst so as not to be disappointed. Creative work and quiet "
                "spiritual practices help them open up what they've kept inside for a long time."),
        "plus": "deep intuition, rich imagination, a sober view of illusions",
        "minus": "distrust, fear of dreaming, hidden vulnerability",
        "facts": [
            "People born in roughly the same months of each year have Neptune retrograde, so it's read together with "
            "the sign, house and aspects.",
            "Galileo saw Neptune in 1612–1613 but took it for a star. On the day he first noticed it, Neptune had "
            "just turned retrograde.",
        ],
    },
    "Pluto": {
        "slug": "pluto", "nick": "inner strength and deep change",
        "keywords": "inner strength, depth, control, renewal",
        "essence": ("Pluto retrograde turns the themes of power, control and deep change inward. Such a person goes "
                    "through them privately and rarely talks about them."),
        "how": ("They may be wary of being controlled or betrayed, and keep those fears to themselves. They aren't "
                "always aware of their own wish to have influence. Deep changes in their life more often start on "
                "the inside, with rethinking, and only later become visible."),
        "plus": "inner strength, a capacity for deep renewal, insight",
        "minus": "hidden distrust, fear of losing control, a habit of going through everything alone",
        "facts": [
            "Pluto is retrograde for more than five months every year, so a great many people have it retrograde.",
            "Retrograde motion is also seen in the dwarf planets of the Kuiper Belt, the group Pluto belongs to.",
        ],
    },
}
RETRO_ORDER = list(RETRO_PLANETS)
