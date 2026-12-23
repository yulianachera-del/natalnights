"""English chart-point pages: nodes, angles, Chiron, Lilith (seo_library; Ukrainian — texts_library_points.py).
20.12.2026. A page is built only for a point written here; ORDER lists them.
"""

FRAGMENT_TABLES = ["POINTS"]

GROUP = "Chart points"
GROUP_LEAD = ("The lunar nodes, the chart angles, Chiron and Lilith. They aren't planets, but in a chart they show "
              "something important: the direction of growth, first impressions, relationships, a calling, a "
              "sensitive spot.")
ANCHOR = "points"
DIR = "points"
TITLE = "{name}: History, Myth and Meaning in the Birth Chart"
DESC_TAIL = "History, myth, interesting facts and meaning in the birth chart."
KEYWORDS = "Associated with"
SOURCES = "Sources"
SOURCES_NOTE = ("Facts about the sky, history and myths come from the English Wikipedia and astrological "
                "reference works; the time spent in each sign was calculated from astronomical tables.")
OTHER = "Other chart points"
CHART = "How to read it in a chart"

ORDER = ["Mean_North_Lunar_Node", "Ascendant", "Descendant", "Medium_Coeli", "Imum_Coeli", "Chiron", "Mean_Lilith"]

# Inline links in "chart": [text](slug) — English site slugs; "zatemnennya" = this year's eclipses page.
POINTS = {
    "Mean_North_Lunar_Node": {
        "slug": "lunar-nodes",
        "name": "The Lunar Nodes",
        "menu": "Lunar Nodes",
        "mark": "☊",
        "nick": "direction of growth",
        "lead": ("The lunar nodes are two points in the sky where the Moon's path crosses the Sun's. Eclipses happen "
                 "near them. In astrology, the nodes describe the direction a person grows in and what already "
                 "comes naturally to them."),
        "sections": [
            ("What it is in the sky", [
                "The Moon's orbit is tilted relative to the Sun's path, so twice a month the Moon crosses it. The "
                "North, or ascending, node is where the Moon crosses to the north of the Sun's path. The South, or "
                "descending, node is where it crosses to the south. The nodes always lie exactly opposite each "
                "other.",
                "An eclipse is possible only when a new or full moon falls close to a node. For a solar eclipse the "
                "new moon must be no more than about 17° from a node; for a lunar eclipse, the full moon no more "
                "than about 11°. That's why eclipses come in “seasons,” roughly every six months.",
            ]),
            ("Where the point comes from", [
                "The nodes are among the oldest points astrologers calculate. People began tracking them to "
                "predict eclipses: without the nodes there's no explaining why eclipses don't happen every month.",
                "The image of a dragon whose head and tail lie opposite each other goes back to the Chaldeans. The "
                "Zoroastrians took it from them, and later Arab astronomers and astrologers. Arabic texts describe "
                "the nodes as an eighth “pseudo-planet” that causes eclipses. It was called the Dragon and divided "
                "into the Head and the Tail. Hence the medieval Latin names “head of the dragon” (caput draconis) "
                "and “tail of the dragon” (cauda draconis), and with them the symbols ☊ and ☋.",
                "In India the nodes, together with the seven visible luminaries, make up the nine celestial forces, "
                "the navagraha. There the North Node is called Rahu and the South Node Ketu.",
            ]),
            ("Myth and symbol", [
                "An Indian myth explains where the dragon came from. The gods and the asuras churned the Ocean of "
                "Milk to obtain the drink of immortality, amrita. It was served by Mohini, a female form of the god "
                "Vishnu. The asura Svarbhanu sat down among the gods and managed to drink some amrita. The Sun and "
                "the Moon noticed the deception and told Mohini. Vishnu cut off the asura's head, but he had "
                "already become immortal.",
                "The head became Rahu, the body Ketu. Ever since, Rahu has chased the Sun and the Moon and "
                "swallowed them. But he has no body, so the luminaries always slip out through his throat. That's "
                "how the myth explains eclipses.",
                "In Jyotish, Indian astrology, Rahu is linked with desire and all things worldly. Ketu is linked "
                "with detachment, spiritual searching and liberation. Interestingly, Rahu's “hunger” and Ketu's "
                "“letting go” echo the modern Western reading of the nodes. The North Node is what a person grows "
                "toward. The South Node is what they already have and can let go of.",
            ]),
            ("Interesting facts", [[
                "The nodes move backward through the zodiac and return to the same place every 18.6 years. So the "
                "nodes return to their positions in your chart at around 18–19, and again at 37.",
                "In the same rhythm, repeating every 18.6 years, the Moon alternately rises farthest north and "
                "south and keeps to a narrower band of sky. Astronomers call these extremes the “major” and "
                "“minor lunar standstill.”",
                "The nodes had critics as early as the Middle Ages. The Arab scholar Ibn Qayyim al-Jawziyya "
                "(1292–1350) asked how influence could be attributed to two imaginary points.",
            ]]),
        ],
        "keywords": ("direction of growth; new qualities that feel unfamiliar; familiar skills that are easy to lean "
                     "on; what's worth letting go of; eclipses"),
        "chart": [
            "**The sign of the North Node** shows which qualities a person cultivates throughout life. The South "
            "Node is in the opposite sign. You can find both from your date of birth with the [North Node "
            "calculator](en/north-node-calculator).",
            "**The house of the North Node** shows the area of life where growth is most visible. The house of the "
            "South Node is where a person feels at home and safe.",
            "**Most important** is to keep both nodes in view together. The South Node isn't a “bad past” but the "
            "foundation movement starts from. Growth only slows down when a person stays put there.",
            "**Eclipses** always happen near the nodes in the sky. When they fall close to the nodes in your chart, "
            "the theme of growth comes to the fore. Dates of the upcoming ones are on the [Eclipses](zatemnennya) "
            "page.",
        ],
        "calc": "en/north-node-calculator",
    },
    "Ascendant": {
        "slug": "ascendant",
        "name": "The Ascendant",
        "menu": "Ascendant",
        "mark": "AC",
        "nick": "first impression",
        "lead": ("The Ascendant is the sign and degree of the zodiac rising on the eastern horizon at the moment of "
                 "birth. The circle of the chart and the count of the houses begin from it. In astrology, the "
                 "Ascendant describes how a person enters a new situation and the first impression they make."),
        "sections": [
            ("What it is in the sky", [
                "The Earth turns, so over a day all twelve signs of the zodiac rise above the eastern horizon. The "
                "sign rising at the very moment of birth is the Ascendant, or rising sign.",
                "The Ascendant changes sign roughly every two hours. So it depends on the exact time and place of "
                "birth: people born on the same day can have different Ascendants.",
                "Signs don't rise at the same speed. In Paris, Pisces and Aries take about an hour to rise above the "
                "horizon, while Virgo and Libra take 2 hours 45 minutes. The farther north, the bigger the "
                "difference: in St. Petersburg it's 35 minutes and 3 hours 20 minutes. In the Southern Hemisphere "
                "it's the other way around.",
            ]),
            ("Where the point comes from", [
                "The Greeks called the Ascendant horoskopos, “the one who watches the hour.” That's where the word "
                "“horoscope” comes from: at first it meant just the rising point, and later the whole chart.",
                "Babylonian astronomers watched the signs rise, but there's no Ascendant on their clay tablets. By "
                "the 3rd century BCE the Egyptians were watching which groups of stars rose over the horizon and "
                "used them to tell the time at night.",
                "The oldest known written mention of the Ascendant is in the works of the astrologer Balbillus. It "
                "was the Ascendant that first gave the houses of the horoscope a clear structure, around the 2nd "
                "century BCE.",
            ]),
            ("Symbol", [
                "The east is where the Sun appears every morning. So the Ascendant is a symbol of birth, of "
                "beginnings and of how a person “appears” before others.",
                "On the chart wheel the Ascendant is drawn on the left, “at nine o'clock.” From there the houses run "
                "counterclockwise: the Ascendant is the start of the 1st house.",
            ]),
            ("Interesting facts", [[
                "The planet that rules the Ascendant's sign is called the chart ruler. A planet right next to the "
                "Ascendant is called a rising planet.",
                "Above the Arctic Circle some signs never rise at all, and at the pole none do. There the Ascendant "
                "behaves strangely: at certain hours it even moves backward.",
                "Most astrologers consider the Ascendant and the MC the most important points of the horoscope.",
            ]]),
        ],
        "keywords": "appearance and manner, first impressions, how a person presents themselves, new beginnings, the body",
        "chart": [
            "**The Ascendant's sign** describes a style: how a person meets people, starts things and reacts to "
            "the new. Find the sign from your date, time and place of birth with the [Rising Sign "
            "calculator](en/rising-sign-calculator).",
            "**The chart ruler** is the planet that rules the Ascendant's sign. Its sign and house suggest where a "
            "person directs their energy.",
            "**Planets near the Ascendant** become especially visible: they're what others see in a person first.",
            "**An exact birth time** matters here more than anywhere: an error of even half an hour can change the "
            "Ascendant's sign and all the houses.",
        ],
        "calc": "en/rising-sign-calculator",
    },
    "Descendant": {
        "slug": "descendant",
        "name": "The Descendant",
        "menu": "Descendant",
        "mark": "DC",
        "nick": "relationships",
        "lead": ("The Descendant is the point of the zodiac setting on the western horizon at the moment of birth. "
                 "It lies exactly opposite the Ascendant. In astrology, the Descendant describes relationships: the "
                 "people we choose as partners and what we learn to receive from others."),
        "sections": [
            ("What it is in the sky", [
                "When one sign of the zodiac rises in the east, the opposite sign sets in the west. The setting "
                "point is the Descendant. So the Descendant's sign is always opposite the Ascendant's: Aries "
                "opposite Libra, Leo opposite Aquarius.",
                "Like the Ascendant, the Descendant changes sign roughly every two hours and depends on the exact "
                "time and place of birth.",
            ]),
            ("Where the point comes from", [
                "The Descendant is one of the four angles of the horoscope, along with the Ascendant, the Midheaven "
                "and the Imum Coeli. It opens the 7th house, the house of partnership and marriage. The Latin motto "
                "of this house is Uxor, “spouse.”",
            ]),
            ("Symbol", [
                "The west is where the Sun leaves the sky. If the Ascendant is the “I” that appears, the Descendant "
                "is the “you,” the one standing opposite. So the Descendant is a symbol of meeting another person.",
            ]),
            ("Interesting facts", [[
                "On the chart wheel the Descendant is drawn on the right, opposite the Ascendant.",
                "The Ascendant and Descendant change signs at the same time: when a new sign begins to rise in the "
                "east, the opposite one begins to set in the west.",
            ]]),
        ],
        "keywords": ("partnership and marriage, business alliances, how we see others, open rivals, what we learn "
                     "from a partner"),
        "chart": [
            "**The Descendant's sign** describes which traits attract a person in partners and what matters to them "
            "in a union. Find the sign from your date, time and place of birth with the [Descendant "
            "calculator](en/descendant-calculator).",
            "**The pair with the Ascendant.** The Descendant is read together with the Ascendant: they're two "
            "halves of a single “I — you” axis. What a person develops in themselves, they also look for in "
            "relationships, and vice versa.",
            "**Planets near the Descendant** often enter a person's life through other people — partners, clients, "
            "rivals.",
            "**The ruler of the 7th house** is the planet that rules the Descendant's sign. Its house suggests "
            "where a person most often meets the people who matter to them.",
        ],
        "calc": "en/descendant-calculator",
    },
    "Medium_Coeli": {
        "slug": "midheaven",
        "name": "The MC (Midheaven)",
        "menu": "Midheaven",
        "mark": "MC",
        "nick": "calling",
        "lead": ("The MC, or Midheaven, is the point of the zodiac that stood highest above the horizon at the "
                 "moment of birth. In astrology it describes calling, career, reputation and how the world sees a "
                 "person."),
        "sections": [
            ("What it is in the sky", [
                "Over the course of a day, every point of the zodiac rises and sets. It stands highest when it "
                "crosses the celestial meridian, the north–south line overhead. The point that was there at the "
                "moment of birth is the MC. Opposite it is the IC, the Imum Coeli, the lowest point of the chart.",
                "The MC also depends on the exact time of birth and changes sign on average every two hours.",
            ]),
            ("Where the point comes from", [
                "The name is Latin: medium coeli, “middle of the sky.” In most house systems the MC is the start of "
                "the 10th house.",
                "Astrologers invented and revised house systems over centuries. The Porphyry system was first "
                "described by the 2nd-century astrologer Vettius Valens. The Placidus system first appears in Arabic "
                "texts around the 13th century and was printed in 1602. The oldest is considered to be the "
                "whole-sign system, in which the MC can fall not on the boundary of the 10th house but inside "
                "another one.",
            ]),
            ("Symbol", [
                "The highest point of the sky is a symbol of the summit, of goals and of what everyone can see. So "
                "the MC is read as calling and public life, and the opposite point, the IC, as roots, home and "
                "family.",
            ]),
            ("Interesting facts", [[
                "Most astrologers consider the MC and the Ascendant the most important points of the horoscope.",
                "Beyond the polar circles some house systems don't work: Placidus and Koch are defined only between "
                "66° north and 66° south. For such places our site calculates the houses using Porphyry.",
            ]]),
        ],
        "keywords": "calling and career, reputation, public image, goals, achievement, authority figures",
        "chart": [
            "**The MC's sign** describes the path along which a person naturally moves toward their goals, and "
            "how they're seen at work and in society. Find the sign from your date, time and place of birth with "
            "the [Midheaven calculator](en/midheaven-calculator).",
            "**The MC ruler** is the planet that rules the sign on the Midheaven. Its house shows where a person "
            "draws strength and ideas for their calling.",
            "**Planets near the MC** are among the most visible in the chart: their qualities often become part "
            "of a person's profession or reputation.",
            "**The MC — IC axis** is read as a whole: what a person builds in the outside world (MC) rests on what "
            "they have inside and in the family (IC).",
        ],
        "calc": "en/midheaven-calculator",
    },
    "Imum_Coeli": {
        "slug": "imum-coeli",
        "name": "The IC (Imum Coeli)",
        "menu": "Imum Coeli",
        "mark": "IC",
        "nick": "roots",
        "lead": ("The IC, or Imum Coeli, is the point of the zodiac that was lowest, beneath the earth, at the "
                 "moment of birth — exactly opposite the Midheaven. In astrology it describes roots: family, home, "
                 "where a person comes from and what they rest on."),
        "sections": [
            ("What it is in the sky", [
                "Over the course of a day, every point of the zodiac rises above the horizon and sinks below it. It "
                "is lowest when it crosses the celestial meridian underfoot, on the north side. The point that was "
                "there at the moment of birth is the IC. It can't be seen: it's below the horizon.",
                "The IC always lies exactly opposite the MC, so its sign is opposite the Midheaven's. Like the MC, "
                "it depends on the exact time of birth and changes sign on average every two hours.",
            ]),
            ("Where the point comes from", [
                "The name is Latin: imum coeli, “bottom of the sky.” In most house systems the IC is the start of "
                "the 4th house. The Latin motto of this house is Genitor, “parent.”",
                "For Hellenistic astrologers the IC was the point farthest from the visible part of the sky. So it "
                "was considered the home of the underworld, Hades. They linked the 4th house with the father, but "
                "didn't make the IC its starting point. Their houses were divided by whole signs, so the IC could "
                "fall in the 3rd, 4th or 5th house.",
            ]),
            ("Symbol", [
                "The lowest, hidden point of the sky is a symbol of roots and foundations: of what can't be seen "
                "from outside but holds everything else up. If the MC is the summit a person climbs toward, the IC "
                "is the ground they grow from.",
            ]),
            ("Interesting facts", [[
                "Traditionally the IC was linked with one of the parents, most often the mother. Modern astrologers "
                "also see the father here, or both parents — there's no consensus.",
                "The IC also describes circumstances at the end of life: the “bottom” of the chart is both the "
                "beginning and the end of the road.",
                "The link between the 4th house and Cancer is a modern idea: traditional astrologers, who divided "
                "houses by whole signs, didn't make it.",
            ]]),
        ],
        "keywords": ("roots and family, home, parents, heritage, the need for security, inner foundations, bringing "
                     "things to an end"),
        "chart": [
            "**The IC's sign** describes what a person needs in order to feel at home and the atmosphere they carry "
            "from their family. There's no separate IC calculator: its sign is opposite the MC's, which you can "
            "find with the [Midheaven calculator](en/midheaven-calculator).",
            "**The IC ruler** is the planet that rules the sign on the Imum Coeli. Its house suggests where a "
            "person looks for support and a sense of home.",
            "**Planets near the IC** work deeply and out of sight: their qualities often come from childhood and "
            "family.",
            "**The IC — MC axis** is read as a whole: what a person builds in the outside world (MC) rests on what "
            "they have inside and in the family (IC).",
        ],
        "calc": "en/midheaven-calculator",
    },
    "Chiron": {
        "slug": "chiron",
        "name": "Chiron",
        "mark": "⚷",
        "nick": "sensitive spot",
        "lead": ("Chiron is a small celestial body discovered only in 1977. It was named after the wise centaur, "
                 "healer and teacher of heroes, who was wounded by an arrow — a wound that never healed. In "
                 "astrology, Chiron shows a person's sensitive spot and how the experience of pain becomes the "
                 "ability to support others."),
        "sections": [
            ("What it is in the sky", [
                "Chiron orbits the Sun between Saturn and Uranus. The point of its orbit closest to the Sun is near "
                "Saturn, and the farthest is near Uranus. One orbit takes about 50 years.",
                "The orbit is very elongated. So Chiron stays in some signs for little more than a year, and in "
                "others for up to 8 years.",
                "Chiron is the first known body of a new class, the centaurs, and at the same time both a minor "
                "planet and a comet. In 1989 a hazy envelope like a comet's was spotted around Chiron, and in 1993 "
                "a tail. That's why it also has a comet designation: 95P/Chiron.",
            ]),
            ("Where the point comes from", [
                "Chiron was discovered by the astronomer Charles Kowal on November 1, 1977, on photographs taken at "
                "Palomar Observatory on October 18. At the time it was the most distant known minor planet, and "
                "newspapers briefly called it the “tenth planet.” The name after the centaur was approved in 1978. "
                "Later, other bodies of the same class began to be named after centaurs.",
                "Ancient astrologers knew nothing of Chiron: it entered astrology only at the end of the 20th "
                "century. Its symbol ⚷ was devised by the astrologer Al Morrison. The symbol looks like a key and "
                "also like the letters O and K — “Object Kowal.”",
            ]),
            ("Myth and symbol", [
                "The centaur Chiron was the son of the titan Cronus and the nymph Philyra. His mother abandoned "
                "him. Chiron was raised by Apollo, who taught him music, archery, medicine and prophecy. Artemis "
                "taught him to hunt.",
                "Myths describe the other centaurs as wild, but Chiron as the wisest and most just of them. He was "
                "credited with discovering healing herbs. His pupils included Asclepius, the god of healing, as "
                "well as Achilles, Jason, Actaeon and Aristaeus.",
                "During a fight near the cave of the centaur Pholus, Chiron was struck in the thigh by an arrow "
                "poisoned with the Hydra's blood. He was immortal, so he could neither die nor heal. Chiron gave up "
                "his immortality of his own free will, which allowed Zeus to free Prometheus. The Greeks saw Chiron "
                "in the sky as the constellation Centaurus.",
                "Hence Chiron's main image in astrology: the “wounded healer,” someone who can help others "
                "precisely because they know pain from the inside.",
            ]),
            ("Interesting facts", [[
                "Chiron was photographed long before its discovery: the oldest known image was taken in 1895 at "
                "Harvard Observatory, but no one noticed it then.",
                "Chiron has rings. Among known comets, it's the only one that does.",
                "Chiron most likely came from the Kuiper Belt beyond Neptune. Centaur orbits are unstable: in about "
                "a million years Chiron will probably become an ordinary comet.",
            ]]),
        ],
        "keywords": ("a sensitive spot and an old pain; healing that doesn't come at once; the ability to teach, "
                     "advise and support; compassion born of one's own experience"),
        "chart": [
            "**Chiron's sign** is shared by a whole generation: it shows what hurts for many people born in those "
            "years. Find the sign from your date of birth, with a description of each sign, in the [Chiron "
            "calculator](en/chiron-sign-calculator).",
            "**Chiron's house** makes the theme personal: it shows the area where a person is most vulnerable — "
            "and where, in time, they best understand others.",
            "**Close aspects to Chiron** show which planet this sensitivity touches. With the Moon it touches "
            "feelings and family; with Mars, the right to act and defend oneself.",
            "**The Chiron return** to its place in the chart comes at around 50–51. The sensitive theme becomes "
            "noticeable again, but now a person meets it with experience they can share.",
        ],
        "calc": "en/chiron-sign-calculator",
    },
    "Mean_Lilith": {
        "slug": "lilith",
        "name": "Lilith (Black Moon)",
        "menu": "Lilith",
        "mark": "⚸",
        "nick": "what's hidden",
        "lead": ("Lilith, or the Black Moon, is a point, not a body: the place where the Moon is farthest from the "
                 "Earth. It's named after the legendary first wife of Adam, who refused to submit. In astrology, "
                 "Lilith describes the desires and sides of oneself that a person has learned to hold back."),
        "sections": [
            ("What it is in the sky", [
                "The Moon orbits the Earth not in a circle but in an elongated ellipse. The point of this ellipse "
                "farthest from the Earth is called the apogee, and that's what astrologers today call Lilith. Some "
                "astrologers use the second, “empty” focus of the ellipse instead: the Earth sits in the first "
                "focus.",
                "The point itself moves too: it goes around the whole zodiac in 8 years and 10 months, spending "
                "about 9 months in each sign. Nothing can be seen in the sky at that spot — hence the name “Black "
                "Moon.”",
                "There are two common versions. Mean Lilith moves evenly, while true Lilith oscillates, and the "
                "difference between them reaches several degrees, sometimes more than ten. Our site calculates the "
                "mean one.",
            ]),
            ("Where the point comes from", [
                "In 1898 the scientist Georg Waltemath claimed he had discovered a second moon of the Earth. This "
                "couldn't be confirmed, and by the early 20th century scientists had rejected his discovery.",
                "In 1918 the astrologer Walter Gorn Old, who wrote as Sepharial, announced that the Earth had an "
                "invisible dark moon and named it Lilith. He claimed it was the same moon as Waltemath's and that "
                "he had seen it pass in front of the Sun himself.",
                "No second moon of the Earth was found. But the name stuck: astrologers now give it to the apogee "
                "of the real Moon's orbit.",
            ]),
            ("Myth and symbol", [
                "In Mesopotamia people believed in night spirits called lilītu. Lilith is mentioned only once in "
                "the Bible, in the Book of Isaiah (34:14). Scholars still debate whether she is a demoness or a "
                "night bird: the old English translation has “screech owl.”",
                "The oldest known mention of Lilith as a separate being is in the Dead Sea Scrolls. The best-known "
                "story is told in the medieval Alphabet of Ben Sira: Lilith is Adam's first wife, created at the "
                "same time as him and from the same clay. She refused to submit to Adam, spoke the secret name of "
                "God and flew out of Eden. God sent three angels to bring her back, but Lilith did not return.",
                "So Lilith became a symbol of the part of oneself that can't be tamed: independence, desire and the "
                "right to say “no.” In the 20th century her image was reinterpreted, and some see her as a symbol "
                "of strong women and their rights.",
            ]),
            ("Interesting facts", [[
                "There's also the asteroid 1181 Lilith, discovered in 1927. It's a real body, but it has nothing to "
                "do with the astrologers' Black Moon.",
                "The point opposite Lilith — the point of the Moon's orbit closest to the Earth — is called Priapus "
                "by some astrologers.",
                "If another site shows a different Lilith sign, it most likely calculates true Lilith rather than "
                "mean Lilith.",
            ]]),
        ],
        "keywords": "hidden desires, instincts, independence, the right to say “no,” the shadow, shame and freedom from it",
        "chart": [
            "**Lilith's sign** shows which desires and traits a person may have learned to see as “wrong.” Find the "
            "sign from your date of birth with the [Lilith calculator](en/lilith-sign-calculator).",
            "**Lilith's house** shows the area where a person feels prohibition most keenly or wants to break free "
            "of the rules.",
            "**Close aspects to Lilith** show which planet the held-back desire touches: with Venus, desire and "
            "attractiveness; with the Sun, the right to be oneself.",
            "**What helps:** not fighting this side of oneself, but giving it a calm form. Then it becomes a "
            "strength rather than a source of shame.",
        ],
        "calc": "en/lilith-sign-calculator",
    },
}
