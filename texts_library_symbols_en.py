"""Library: "Symbolism in Astrology" (25.12.2026). Ukrainian — texts_library_symbols.py; the structure is the same
(the site-parity test compares the two pages). Facts only from the English Wikipedia articles in SOURCES.
"""

FRAGMENT_TABLES = []

DIR = "symbolism"
GROUP = "About astrology"
GROUP_LEAD = "Where astrology's symbols came from and how people saw them in different ages."
ANCHOR = "about-astrology"
NAME = "Symbolism in Astrology"
MARK = "✦"
NICK = "where the glyphs and images came from"
TITLE = "Symbolism in Astrology: Glyphs from Babylon to Today"
DESC = ("Where the planet and zodiac glyphs came from, how people viewed astrological symbols across the ages, and "
        "what they changed in calendars, medicine and language.")
TOC = "Contents"
SOURCES_TITLE = "Sources"
SOURCES_NOTE = "Facts come from these English Wikipedia articles (read on 25.12.2026):"
# Джерела фактів (на сторінці не показуються — рішення користувачки 25.12.2026: «загальновідомі»)
SOURCES = [
    ("Astrological symbols", "https://en.wikipedia.org/wiki/Astrological_symbols"),
    ("Planetary symbols", "https://en.wikipedia.org/wiki/Planetary_symbols"),
    ("History of astrology", "https://en.wikipedia.org/wiki/History_of_astrology"),
    ("Babylonian astrology", "https://en.wikipedia.org/wiki/Babylonian_astrology"),
    ("Zodiac", "https://en.wikipedia.org/wiki/Zodiac"),
    ("Week", "https://en.wikipedia.org/wiki/Week"),
    ("Zodiac Man", "https://en.wikipedia.org/wiki/Zodiac_Man"),
    ("Psychological astrology", "https://en.wikipedia.org/wiki/Psychological_astrology"),
    ("Catasterismi", "https://en.wikipedia.org/wiki/Catasterismi"),
    ("Dendera zodiac", "https://en.wikipedia.org/wiki/Dendera_zodiac"),
    ("Abu Ma'shar al-Balkhi", "https://en.wikipedia.org/wiki/Abu_Ma%27shar_al-Balkhi"),
    ("Johannes Kepler", "https://en.wikipedia.org/wiki/Johannes_Kepler"),
    ("Astrology and science", "https://en.wikipedia.org/wiki/Astrology_and_science"),
    ("Shawn Carlson", "https://en.wikipedia.org/wiki/Shawn_Carlson"),
]

LEAD = ("Astrology speaks in symbols. The glyph ♄ is at once the planet Saturn, a Roman god, lead in alchemy and "
        "Saturday, and the circle of twelve signs grew out of a Babylonian calendar. This article is about where "
        "astrological symbols came from, how people saw them in different ages and what they changed in everyday "
        "life.")

SECTIONS = [
    ("what-is-a-symbol", "What a symbol is in astrology", [
        "In astrology, a symbol is a sign that carries a whole set of meanings. When an astrologer sees ♂ in a "
        "chart, they read more than \"Mars\". Behind the glyph stand the Roman god of war, iron in alchemy and "
        "Tuesday in the old planetary week. One glyph recalls all these layers at once.",
        "Astrology uses several kinds of symbols:",
        ["**planet glyphs** — ☉ ☽ ☿ ♀ ♂ ♃ ♄ and the newer ♅ ♆ ♇;",
         "**zodiac sign glyphs** — from ♈ to ♓;",
         "**chart point glyphs** — the nodes ☊, Chiron ⚷, Lilith ⚸ — and the mark ℞ for retrograde motion;",
         "**the images of the signs themselves** — the animals, people and objects that people placed in the sky: "
         "the Ram, the Twins, the Scales."],
        "What each sign and planet means in a chart is covered in separate articles in the [Library](library). "
        "This one tells the story of the symbols themselves.",
    ]),
    ("mesopotamia", "The earliest records: the sky as a message from the gods", [
        "Historians of astrology believe people were noting the Moon's cycles as early as 25,000 years ago. Yet "
        "the earliest known organised system of astrology is Babylonian. It took shape in the 2nd millennium BC.",
        "The Babylonians took events in the sky as messages from the gods. By the 16th century BC, the omen "
        "collection Enūma Anu Enlil (\"When Anu and Enlil…\") ran to 70 clay tablets and about 7,000 celestial "
        "omens.",
        "This astrology was almost wholly about the state and the king: the gods' messages were addressed to the "
        "ruler. Kings received regular reports on the sky — reports on lunar eclipses for the Assyrian king "
        "Esarhaddon (7th century BC) have survived, for example. Nobody yet cast horoscopes for individual people.",
        "The calendar and astrology were closely linked. The habit of avoiding the days around eclipses and new "
        "moons carried over into the scheduling of every month.",
        "The Babylonians recorded the stars in catalogues. The MUL.APIN catalogue was compiled around 1000 BC, and "
        "the zodiac later grew out of lists like it. Some constellation names are very old: the Sumerians called "
        "Gemini \"the Great Twins\" and Cancer \"the Crayfish\".",
    ]),
    ("zodiac", "How the twelve signs were born", [
        "Dividing the Sun's path into 12 equal signs was a Babylonian invention. It was introduced at the end of "
        "the 5th century BC, most likely around 401 BC, when Babylon was under Persian rule.",
        "The signs were made equal by analogy with the calendar: 12 schematic months of 30 days each. That is why "
        "every sign spans exactly 30°.",
        "The name \"zodiac\" is Greek: zōdiakos means \"of or relating to little animals\". The circle got its name "
        "because animals and mythical creatures dominate the signs.",
        "Babylonian star catalogues reached Greek astronomers in the 4th century BC through Eudoxus of Cnidus. "
        "Egypt had its own division of the sky — 36 decans of 10° each; a full list of them already appears in "
        "the tomb of the pharaoh Seti I (14th century BC). In Ptolemaic Alexandria, Babylonian astrology merged "
        "with Egyptian astrology, and horoscopic astrology was born — the root of the Western tradition.",
        "The earliest zodiac found in Egypt is the one at Dendera, from around 50 BC; its unusual fate is told "
        "below, in \"Curious stories\". On the Greek word "
        "\"horoscope\" and its link with the rising horizon, see the article [\"Ascendant\"](point:Ascendant).",
    ]),
    ("planet-glyphs", "Where the planet glyphs came from", [
        "The planet glyphs weren't invented in one go — they took shape over more than a thousand years. Their "
        "ancestors are the attributes of the gods. On the Roman \"Bianchini planisphere\" of the 2nd century, now "
        "in the Louvre, the planetary gods hold their emblems:",
        ["Mercury — the caduceus, the herald's staff;",
         "Venus — a necklace with a cord;",
         "Mars — a spear;",
         "Jupiter — a staff;",
         "Saturn — a scythe;",
         "the Sun wears a radiate crown, and the Moon a crescent on her head."],
        "In the Greek horoscope papyri of late antiquity, the Sun was drawn as a circle with a ray and the Moon as a "
        "crescent. The glyphs of Jupiter and Saturn are monograms — the first letters of the gods' Greek names "
        "fused together. Mercury's glyph is a stylised caduceus.",
        "In the astrological compendium of the Byzantine scholar Johannes Kamateros (12th century), Jupiter is the "
        "Greek letter zeta — the first letter of Zeus — and Mars is a round shield crossed by a spear.",
        "The crosses in the planet glyphs appeared only in the late 15th or early 16th century. The researcher "
        "Annie Maunder saw them as an attempt to give the symbols a savour of Christianity. The glyphs look "
        "familiar, for example, in a woodcut in the Latin translation of Abu Ma'shar's \"On the Great "
        "Conjunctions\", printed in Venice in 1506. Their final form is a product of the European Renaissance.",
        "What each planet means in a chart is covered in the articles on the [Sun](planet:Sun), the "
        "[Moon](planet:Moon), [Mercury](planet:Mercury), [Venus](planet:Venus), [Mars](planet:Mars), "
        "[Jupiter](planet:Jupiter) and [Saturn](planet:Saturn).",
    ]),
    ("sign-glyphs", "The zodiac sign glyphs", [
        "Like the planet glyphs, the sign glyphs are known from medieval Byzantine manuscripts. Their familiar "
        "forms took shape in the Renaissance as simplified drawings of the same animals and objects.",
        "The glyph of Libra has a double history: the Babylonians saw scales in this part of the sky, while the "
        "Greeks saw the claws of Scorpio. One theory links the glyph of Cancer to an Egyptian scarab in Demotic "
        "script.",
        "The myths and meanings of each sign are in the library articles — for example on [Libra](sign:Lib), "
        "[Scorpio](sign:Sco) and [Cancer](sign:Can).",
    ]),
    ("new-symbols", "New planets, new symbols", [
        "Each time a new body was found in the sky, someone had to invent a glyph for it:",
        ["**Uranus.** J. G. Köhler proposed a glyph meant to represent platinum — and the sign for platinum "
         "combines the alchemical signs for iron (♂) and gold (☉). In 1784 Lalande suggested another: a globe "
         "topped by the first letter of the discoverer's name.",
         "**Neptune.** The French Bureau des Longitudes proposed both the name Neptune and the familiar trident.",
         "**Pluto.** The discoverers announced the PL monogram together with the name on 1 May 1930. Astrologers "
         "more often use another glyph — a bident; it was popularised by Paul Clancy's American magazine "
         "\"American Astrology\".",
         "**Chiron.** The key-shaped glyph, which is also a monogram of the letters O and K, was proposed by the "
         "astrologer Al Morrison. For the point itself, see the article [\"Chiron\"](point:Chiron).",
         "**The first asteroids** were given glyphs right after discovery too: Ceres a sickle, Pallas a spear, "
         "Juno a sceptre with a star, Vesta an altar with fire.",
         "**℞.** The retrograde mark comes from the scribal abbreviation of the Latin word recipe. What "
         "retrograde motion is — in the separate article [\"Retrograde planets\"](retro)."],
    ]),
    ("seven", "Seven planets, seven metals, seven days", [
        "The seven planets visible to the eye — the Sun, Moon, Mercury, Venus, Mars, Jupiter and Saturn — became "
        "the basis of several systems that lived far beyond astrology.",
        "**Metals.** Alchemists used the planet glyphs for the seven metals known in antiquity:",
        ["the Sun — gold, the Moon — silver;",
         "Mercury — quicksilver, Venus — copper;",
         "Mars — iron, Jupiter — tin, Saturn — lead."],
        "**The week.** The week began as a \"planetary\" one: each day was named after a planet and the god linked "
        "with it. Where the cycle came from is still debated. In AD 321 Emperor Constantine the Great decreed a "
        "seven-day week in the Roman Empire. The planets still show in English day names: Sunday is the Sun's "
        "day, Monday the Moon's day, Saturday Saturn's day.",
        "**Biology.** The glyphs of Venus and Mars, ♀ and ♂, mark female and male. The convention was introduced "
        "by Carl Linnaeus in the 1750s.",
        "**The digital age.** The sign and planet glyphs are part of the international Unicode standard, so they "
        "can be typed on any device: ♈ is U+2648, ♓ is U+2653. The International Astronomical Union, by contrast, "
        "advises using letter abbreviations rather than glyphs in scientific papers.",
    ]),
    ("zodiac-man", "The body under the signs", [
        "In the Hellenistic era, the idea arose that each sign governs its own part of the body. Manilius gave "
        "the earliest account of it in his Astronomica. The list runs from top to bottom: Aries is the head, "
        "Taurus the neck, Gemini the shoulders, and so on down to Pisces, which got the feet.",
        "The drawing of the \"Man of Signs\" (Latin Homo signorum) often appeared in medieval calendars, Books of "
        "Hours and medical treatises. Physicians used it to choose the time for surgery, medicine and "
        "bloodletting. A rule attributed to Ptolemy advised against touching a part of the body with iron while "
        "the Moon was in the sign that governs it.",
        "Such drawings were still printed in the early 18th century, for example in an almanac of 1702. Only with "
        "the rise of the scientific approach in the 17th century did physicians gradually stop looking to the "
        "sky for guidance.",
    ]),
    ("stories", "Curious stories", [
        ["**Myths in the sky.** The Greeks explained the constellations with myths: the gods were said to have "
         "placed heroes and creatures from legend among the stars. Eratosthenes of Cyrene gathered these stories "
         "in a book called Catasterismi — \"Placings Among the Stars\". The book itself is lost; only a short "
         "summary survives, made in the 1st century BC or AD. It covers 43 of the 48 classical constellations, and "
         "Libra is among the five left out. The first illustrated edition was printed by Erhard Ratdolt in Venice "
         "in 1482. The myths of individual signs are in the sign articles — for example on [Leo](sign:Leo) or "
         "[Gemini](sign:Gem).",
         "**A zodiac cut out with gunpowder.** The Dendera zodiac is a stone relief from the ceiling of a chapel "
         "of Osiris in the temple of Hathor at Dendera. During Napoleon's Egyptian campaign, Vivant Denon drew it. "
         "After his engravings were published in 1802, a dispute broke out over its age — anywhere from tens of "
         "thousands of years to a few hundred: Joseph Fourier put it at 2500 BC, Champollion in the 4th century AD. "
         "In 1821, on the orders of the antiquities dealer Sébastien Louis Saulnier, Claude Lelorrain cut the "
         "relief out of the ceiling with saws, jacks and gunpowder and took it to Paris. It has been in the Louvre "
         "since 1922. Its modern date, around 50 BC, was set from the positions of the planets and two eclipses, "
         "in 51 and 52 BC. The researcher John H. Rogers called it the only complete map we have of an ancient "
         "sky. In 2022 the Egyptologist Zahi Hawass started a petition to bring it back to Egypt.",
         "**Punished for a correct forecast.** Abu Ma'shar, whose book \"On the Great Conjunctions\" was printed in "
         "Venice in 1506, is said to have taken up astrology only at 47 (in 832/833); before that he studied "
         "hadith. Under Caliph al-Musta'in he was flogged for a prediction that came true. \"I hit the mark and I "
         "was severely punished,\" he recalled. His textbook was first translated into Latin in 1133, and through "
         "translations Abu Ma'shar deeply influenced western Europe and Byzantium.",
         "**Kepler the astrologer.** As a student in Tübingen, Johannes Kepler cast horoscopes for his fellow "
         "students and earned a reputation as a skilful astrologer. In Graz he issued official calendars with "
         "forecasts, and in Prague, as imperial mathematician, his first duty was to give astrological advice to "
         "Emperor Rudolf II. Yet he took a dim view of astrologers who tried to predict events precisely. When a "
         "new star blazed up in 1604, astrologers expected great events because a \"fiery trigon\" had begun at "
         "the end of 1603. In his book \"On the New Star\", Kepler treated such readings sceptically."],
    ]),
    ("through-the-ages", "How people saw the symbols across the ages", [
        ["**Babylon.** The sky was a message from the gods to the king; omens served the state.",
         "**Greece and Rome.** Around 280 BC the Babylonian priest Berossus moved to the island of Kos to teach "
         "astrology to the Greeks. Ptolemy, who lived in Alexandria in Roman times, wrote the Tetrabiblos — the "
         "book that laid the basis of the Western astrological tradition. It was said to have held almost the "
         "authority of a Bible among astrologers for a thousand years.",
         "**The Middle Ages.** From the 12th century, Arabic astrological books were translated into Latin. Plato "
         "of Tivoli translated the Tetrabiblos from Arabic in Spain in 1138. Astrology became part of everyday "
         "medicine.",
         "**The early modern era.** By the end of the 17th century, new ideas in astronomy, heliocentrism among "
         "them, had undermined the theoretical basis of astrology, and it came to be regarded as a pseudoscience.",
         "**The 20th century.** Astrology returned to mass culture through horoscope columns in newspapers and "
         "magazines. Psychological astrology appeared at the same time: the Swiss psychiatrist Carl Jung linked "
         "archetypes — recurring mythical images he noticed in his patients' dreams and paintings — with the gods "
         "of the planets and signs. He is the author of the line that astrology is \"the sum of all the "
         "psychological knowledge of antiquity\". In 1936 Dane Rudhyar published \"The Astrology of Personality\" "
         "and called his approach humanistic astrology. In 1983 Liz Greene and Howard Sasportas founded the Centre "
         "for Psychological Astrology in London.",
         "**The view of science.** The scientific community rejects astrology. In 1985 the journal Nature "
         "published Shawn Carlson's double-blind test: 28 astrologers had to match over 100 birth charts to "
         "people's psychological profiles, and they did no better than chance."],
    ]),
    ("for-a-person", "What symbols give a person", [
        "A symbol compresses a long story into one sign. Behind ♀ stand a goddess, copper and Friday in the old "
        "week; behind ♈ stands a circle the Babylonians divided into equal parts to make counting easier. That's "
        "why glyphs are easy to remember and read: one look at a chart wheel shows where each planet stands.",
        "Psychological astrology reads these symbols as archetypes — images familiar from myths — or as a "
        "language of a person's needs and motives. A symbol decides nothing for anyone: it only offers words to "
        "think about oneself with. That is how this site suggests reading a chart — as a prompt for reflection, "
        "not a verdict.",
        "The same glyphs appear on the wheel of your birth chart: each shows where a planet, a point or a sign "
        "boundary stood at the moment of your birth.",
    ]),
]
