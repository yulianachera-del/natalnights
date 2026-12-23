"""English «House in a sign» pages (seo_library; Ukrainian — texts_library_house_signs.py). 20.12.2026.

HS[house][sign] = (essence, [life], [helps]); MYTH[(house, sign)]; HOUSE_HISTORY[house].
A page is built only for what is written here.
"""

FRAGMENT_TABLES = ["HOUSE_HISTORY", "HISTORY_SOURCE"]

HS_TITLE = "{nth} House {loc}: Meaning in the Birth Chart"
HS_H1 = "{nth} house {loc}"
HS_DESC = "The {nth} house {loc} in the birth chart: {essence_short} How it shows up in life and what helps."
HS_LIFE = "How it shows up in life"
HS_TRADITION = "Where this comes from"
HS_HELP = "What helps"
HS_RULER = "House ruler"
HS_RULER_TRAD = "traditional:"
HS_ABOUT_HOUSE = "About the house"
HS_ABOUT_SIGN = "About the sign"
HS_OTHER_SIGNS = "The {nth} house in the other signs"
HS_OTHER_HOUSES = "{sign} in the other houses"
HS_MORE = "Read more: the {nth} house {loc}"
HS_PAGER = "The {nth} house in the signs"
HISTORY_TITLE = "A little history"
HISTORY_NOTE = ("Modern astrology often equates a house with the sign of the same number: the 1st house with "
                "Aries, the 8th with Scorpio. According to research by the astrologer Chris Brennan, there's no "
                "evidence that ancient astrologers derived the meanings of the houses this way: it's a later idea.")
HISTORY_SOURCE = ("Source: Chris Brennan, “The Planetary Joys and the Origins of the Significations of the Houses "
                  "and Triplicities.”")

# Ancient names of the houses and the planetary joys (Brennan; Valens, Paulus Alexandrinus, Firmicus Maternus)
HOUSE_HISTORY = {
    1: "In Hellenistic astrology (1st century BCE to 7th century CE) the 1st house was called the “Helm” (Greek "
       "oiax), like the helm of a ship. This is where Mercury “rejoiced”: that was said of a planet believed to "
       "work best in that house.",
    2: "In Hellenistic astrology the 2nd house was called the “Gate of Hades” (Greek Haidou pulē). No planet "
       "“rejoiced” here, so the name isn't tied to any planet.",
    3: "In Hellenistic astrology the 3rd house was called the “Goddess” (Greek Thea), because the Moon “rejoiced” "
       "here. Paulus Alexandrinus (4th century) called it just that — “the house of the Moon” — and Vettius "
       "Valens linked the “Goddess” with the mother.",
    4: "In Hellenistic astrology the 4th house was simply called the “Subterranean” place (Greek hupogeion), after "
       "its position in the sky. It's the lowest and most hidden part of the chart, so it was linked with a "
       "person's private life and home.",
    5: "In Hellenistic astrology the 5th house was called “Good Fortune” (Greek agathē tuchē). The Roman Firmicus "
       "Maternus explained that it got this name because it's the house of Venus, where she “rejoices.” The house "
       "lies below the horizon, and the ancients linked everything below the horizon with the body. The good "
       "things of bodily life are children — and so the 5th house became the house of children.",
    6: "In Hellenistic astrology the 6th house was called “Bad Fortune” (Greek kakē tuchē), because Mars "
       "“rejoices” here. The house lies below the horizon, in the realm of the body, so the bad things of bodily "
       "life — injuries and illness — belong to it.",
    7: "In Hellenistic astrology the 7th house was called the “Setting” place (Greek dusis): this is where planets "
       "sink below the horizon. Like the names of the 4th and 10th houses, it describes only a position in the "
       "sky.",
    8: "In Hellenistic astrology the 8th house was called the “Idle Place” (Greek argos). No planet “rejoiced” "
       "here, so the name isn't tied to any planet.",
    9: "In Hellenistic astrology the 9th house was called the “God” (Greek Theos), because the Sun “rejoices” "
       "here. Opposite it lies the 3rd house, the “Goddess,” where the Moon rejoices. Vettius Valens linked the "
       "“God” with the father.",
    10: "In Hellenistic astrology the 10th house was called the “Midheaven” (Greek mesouranēma), after its "
        "position in the sky. It's the highest and most visible part of the chart, so it was linked with what a "
        "person does in public. Vettius Valens wrote that the Midheaven shows a person's actions.",
    11: "In Hellenistic astrology the 11th house was called the “Good Spirit” (Greek agathos daimōn), because "
        "Jupiter “rejoices” here. The house lies above the horizon, and the ancients linked everything above the "
        "horizon with the soul. The good things of the soul include friendship, which Aristotle had already "
        "described as a kinship between two souls.",
    12: "In Hellenistic astrology the 12th house was called the “Bad Spirit” (Greek kakos daimōn), because Saturn "
        "“rejoices” here. The house lies above the horizon, in the realm of the soul, so the bad things of the "
        "soul — suffering — belong to it; that is just what Vettius Valens wrote.",
}

# “Where this comes from”: only combinations with a verified myth or ancient rule
MYTH = {
    (1, "Ari"): "The ruler of Aries is Mars. The Romans named March after him, and in the oldest Roman calendar "
                "March was the first month of the year. The 1st house is the house of beginnings, so under the "
                "sign of Mars this person starts things the way the Roman year did: with a spring push.",
    (1, "Tau"): "The ruler of Taurus is Venus, the Greek Aphrodite. According to Hesiod, Aphrodite was born from sea "
                "foam. The 1st house describes the body and appearance, so under the sign of the goddess of "
                "beauty this person often gives special weight to how they look and the impression they make.",
    (1, "Gem"): "A curious coincidence: in ancient astrology the 1st house is the “joy” of Mercury, the place where "
                "it was believed to work best. When Gemini is on the cusp of the 1st house, the house is ruled by "
                "Mercury itself.",
    (1, "Lib"): "The ruler of Libra is Venus, the Greek Aphrodite. In later versions of the myth of the Judgment of "
                "Paris, the golden apple was inscribed “To the fairest,” and Paris gave it to Aphrodite. The 1st "
                "house is about appearance and first impressions, so under the sign of Venus people often judge "
                "this person by their attractiveness — and they feel it themselves.",
    (2, "Gem"): "The ruler of Gemini is Mercury, the Greek Hermes. The Greeks honored him as the patron of "
                "merchants, and in the marketplace — the agora — as Hermes Agoraios, “of the market.” Under the "
                "sign of Hermes the 2nd house, the house of earning, works best wherever goods, services and news "
                "are briskly traded.",
    (2, "Leo"): "The ruler of Leo is the Sun, the Greek Helios. In the Odyssey, the cattle of Helios grazed on the "
                "island of Thrinacia. Odysseus's companions ate them, and their ship was destroyed by lightning. "
                "The 2nd house is the house of possessions, so under the sign of the Sun this person reacts "
                "sharply when someone lays claim to what's theirs.",
    (2, "Vir"): "The ruler of Virgo is Mercury, the Greek Hermes. While still a baby, Hermes stole Apollo's cattle. "
                "To make peace, he gave Apollo a lyre he had made himself from a tortoise shell, and the cattle "
                "stayed with Hermes. The 2nd house is the house of earning and talents, so under the sign of "
                "Hermes this person's prosperity grows from what they can make with their own hands.",
    (2, "Cap"): "The ruler of Capricorn is Saturn. The state treasury — the aerarium — was kept in the Temple of "
                "Saturn in the Roman Forum, and the Romans also honored Saturn as a god of plenty. The 2nd house "
                "is the house of money, so under the sign of Saturn this person treats their own funds like a "
                "treasury: guarding them and keeping count.",
    (3, "Gem"): "The ruler of Gemini is Mercury, the Greek Hermes, messenger of the gods. The Greeks also saw him "
                "as the patron of human heralds. The 3rd house is the house of messages and short trips, so under "
                "the sign of Hermes this person often becomes the one through whom news reaches others.",
    (3, "Can"): "A curious coincidence: in ancient astrology the 3rd house is the “joy” of the Moon, which is why "
                "it was called the “Goddess.” When Cancer is on the cusp of the 3rd house, the house is ruled by "
                "the Moon itself.",
    (3, "Vir"): "The ruler of Virgo is Mercury, the Greek Hermes, god of roads and travelers. At crossroads and "
                "boundaries the Greeks set up stone pillars topped with his head — herms — meant to protect "
                "those on the road. The 3rd house is the house of nearby roads and neighborhoods, so under the "
                "sign of Hermes this person pays attention to routes, addresses and how their area is laid out.",
    (4, "Ari"): "The ruler of Aries is Mars. According to Roman legend, Mars was the father of Romulus and Remus, "
                "the founders of Rome, so the Romans traced their roots to the god of war. The 4th house is the "
                "house of origins, so under the sign of Mars this person often sees their family history as a "
                "story of strength and beginnings.",
    (4, "Tau"): "The ruler of Taurus is Venus. The Romans considered her the ancestress of their people: according "
                "to legend, the Romans descended from her son Aeneas. The 4th house is the house of roots and "
                "ancestors, so under the sign of Venus this person values the warmth and beauty preserved in "
                "their family history.",
    (4, "Sag"): "The ruler of Sagittarius is Jupiter, the Greek Zeus. The Greeks honored Zeus Xenios, protector of "
                "strangers: hospitality toward them was a duty owed to the god. The 4th house is the house of the "
                "home, so under the sign of Zeus this person gladly opens their door to guests, even from far "
                "away.",
    (4, "Cap"): "The ruler of Capricorn is Saturn, the Greek Cronus. In myth, Cronus feared his children would "
                "overthrow him and swallowed them as soon as they were born. Their mother, Rhea, saved the "
                "youngest, Zeus, by giving Cronus a stone wrapped in swaddling clothes. The 4th house is the house "
                "of parents, so under the sign of Cronus it often speaks of strict family rules — and of how "
                "growing up means finding a path of one's own.",
    (5, "Tau"): "A curious coincidence: in ancient astrology the 5th house is the “joy” of Venus, which is why it "
                "was called “Good Fortune.” When Taurus is on the cusp of the 5th house, the house is ruled by "
                "Venus itself.",
    (5, "Leo"): "The ruler of Leo is the Sun, the Greek Helios. His son Phaethon took the reins of the sun chariot, "
                "couldn't control it, and Zeus struck him down with a thunderbolt. The 5th house is the house of "
                "children, play and risk, so under the sign of the Sun boldness in creativity and love works out "
                "well when experience and moderation are close at hand.",
    (5, "Lib"): "The ruler of Libra is Venus. In Ovid's Metamorphoses, the sculptor Pygmalion fell in love with a "
                "statue he had carved from ivory, and Venus brought it to life. The 5th house is the house of "
                "creativity and love, so under the sign of Venus this person pours a great deal of feeling into "
                "what they create.",
    (5, "Sco"): "The traditional ruler of Scorpio is Mars, the Greek Ares. Myths trace Harmonia and Eros to the "
                "union of Ares and Aphrodite. The 5th house is the house of love and children, so under the sign "
                "of Mars passion in love can give birth both to harmony and to new feelings.",
    (6, "Ari"): "A curious coincidence: in ancient astrology the 6th house is the “joy” of Mars, which is why it "
                "was called “Bad Fortune.” When Aries is on the cusp of the 6th house, the house is ruled by Mars "
                "itself.",
    (6, "Cap"): "The ruler of Capricorn is Saturn. The Romans honored him as a god of sowing and farming, and the "
                "scholar Varro derived Saturn's very name from the word for “sowing.” The 6th house is the house "
                "of daily work, so under the sign of Saturn everyday life resembles work in the fields: results "
                "come after patient effort.",
    (7, "Ari"): "The ruler of Aries is Mars, the Greek Ares. According to legend, the gods tried Ares on a hill in "
                "Athens for killing Halirrhothius, a son of Poseidon, and the hill has been called the Areopagus — "
                "“the hill of Ares” — ever since. The 7th house is the house of open rivals and disputes, so under "
                "the sign of Mars this person is more likely than most to settle disputes openly rather than "
                "behind someone's back.",
    (7, "Gem"): "The ruler of Gemini is Mercury, the Greek Hermes. After young Hermes stole Apollo's cattle, the "
                "brothers made peace: Hermes gave Apollo a lyre, and Apollo gave him a staff — the caduceus — as a "
                "sign of friendship. The 7th house is the house of alliances and agreements, so under the sign of "
                "Hermes even an argument can end in a deal that benefits both sides.",
    (7, "Leo"): "The ruler of Leo is the Sun, the Greek Helios, the god who sees everything. The Greeks also "
                "considered him a guardian of oaths. The 7th house is the house of agreements and promises, so "
                "under the sign of the Sun this person gives special weight to their word and expects the same "
                "of a partner.",
    (7, "Lib"): "The ruler of Libra is Venus, the Greek Aphrodite. In the Iliad, Hera borrows Aphrodite's girdle, "
                "which kindles desire, to win over Zeus. The 7th house is the house of marriage, and this story is "
                "a reminder that even in a long-standing union, attraction is worth tending.",
    (7, "Sco"): "The traditional ruler of Scorpio is Mars, the Greek Ares. The Odyssey contains a song about Ares "
                "and Aphrodite: Hephaestus, Aphrodite's husband, wove a fine net and caught the lovers in front of "
                "the other gods. It's a story of a union where passion is stronger than promises, and where what's "
                "hidden sooner or later comes to light. The 7th house is marriage and open rivals. The myth shows "
                "well why, under the sign of Mars, partnership can be a field of both love and battle.",
    (8, "Gem"): "The ruler of Gemini is Mercury, the Greek Hermes. In myth, Hermes is the guide of souls who leads "
                "the dead to Hades. He is one of the few gods who move freely between the world of the living and "
                "the underworld. So under the sign of Hermes, the house associated with death and crises speaks "
                "not of an end but of a passage. You can go into hard times, find your way through and come back "
                "out.",
    (8, "Vir"): "The ruler of Virgo is Mercury, the Greek Hermes. When the giant Aloadae shut Ares in a bronze jar "
                "and kept him there for thirteen months, it was Hermes who set him free. The 8th house is the "
                "house of crises, so under the sign of Hermes the way out of a dead end is often found through "
                "quick wits, a conversation or timely news.",
    (8, "Lib"): "The ruler of Libra is Venus, the Greek Aphrodite. Her beloved Adonis was gored by a wild boar and "
                "died in her arms, and every year he was mourned at the festival of the Adonia. The 8th house is "
                "the house of loss and intimacy, so under the sign of Venus this person often works through grief "
                "by way of memory and ritual.",
    (8, "Cap"): "The ruler of Capricorn is Saturn, the Greek Cronus. In one version of the myth, already known to "
                "the poet Pindar, the overthrown Cronus became ruler of the Isles of the Blessed. The 8th house is "
                "the house of endings and transitions, so under the sign of Cronus a loss often means not an end "
                "but a change of role.",
    (9, "Gem"): "The ruler of Gemini is Mercury, the Greek Hermes, god of roads and travelers. The 9th house is the "
                "house of long journeys, so under the sign of Hermes this person on the road is above all a "
                "collector: of words, stories and acquaintances.",
    (9, "Leo"): "A curious coincidence: in ancient astrology the 9th house is the “joy” of the Sun, which is why it "
                "was called the “God.” When Leo is on the cusp of the 9th house, the house is ruled by the Sun "
                "itself.",
    (9, "Vir"): "The ruler of Virgo is Mercury. Ancient astrologers attributed their teaching to Hermes "
                "Trismegistus, and a text under his name, quoted by Thrasyllus (died 36 CE), is the oldest known "
                "source for the names of the houses. The 9th house is the house of learned books and teachers, "
                "so under the sign of Mercury this person looks for knowledge in texts with a long history.",
    (9, "Lib"): "The ruler of Libra is Venus. The Romans honored Venus Euploia — she who calms the waves for "
                "sailors. The 9th house is the house of long journeys, so under the sign of Venus this person "
                "looks for pleasure and an easy passage on the road.",
    (9, "Sag"): "The ruler of Sagittarius is Jupiter, the Greek Zeus. At Dodona there was an oracle of Zeus, where "
                "the Greeks came with important questions. The 9th house is the house of faith and the search for "
                "meaning, so under the sign of Zeus this person often sets off on a journey in search of an "
                "answer.",
    (10, "Ari"): "The ruler of Aries is Mars. The Field of Mars in Rome was named after him, and in the days of the "
                 "Republic that's where elections were held. The 10th house is the house of status and public "
                 "role, so under the sign of Mars this person wins position and respect openly, through "
                 "competition.",
    (10, "Gem"): "The ruler of Gemini is Mercury, the Greek Hermes. The Greeks honored him as the god of eloquence "
                 "and patron of orators. The 10th house is the house of public role, so under the sign of Hermes "
                 "this person gains influence through words: a speech, an article, a negotiation.",
    (10, "Leo"): "The ruler of Leo is the Sun, the Greek Helios. The people of Rhodes raised a giant statue to him — "
                 "the Colossus of Rhodes. The 10th house is the highest and most visible point of the chart, so "
                 "under the sign of the Sun this person wants to leave behind something that stands out.",
    (10, "Lib"): "The ruler of Libra is Venus. Julius Caesar called Venus his ancestress. The 10th house is the "
                 "house of status and public image, so under the sign of Venus this person knows that an "
                 "attractive image opens doors.",
    (10, "Sag"): "The ruler of Sagittarius is Jupiter. The most important temple in Rome was that of Jupiter Best "
                 "and Greatest on the Capitoline Hill, and after a triumph generals laid the tokens of victory at "
                 "the feet of his statue. The 10th house is the house of success and recognition, so under the "
                 "sign of Jupiter this person feels that their achievements serve something greater.",
    (10, "Cap"): "The ruler of Capricorn is Saturn, the Greek Cronus. In myth, Cronus ruled the world in the Golden "
                 "Age, and the Romans honored Saturn as the first king of Latium, who brought farming to people. "
                 "The 10th house is the house of authority, so under the sign of Saturn power is tied, for this "
                 "person, to order and responsibility.",
    (11, "Sag"): "A curious coincidence: in ancient astrology the 11th house is the “joy” of Jupiter, which is why "
                 "it was called the “Good Spirit.” When Sagittarius is on the cusp of the 11th house, the house is "
                 "ruled by Jupiter itself.",
    (11, "Aqu"): "The traditional ruler of Aquarius is Saturn. At the Roman festival of Saturnalia the usual order "
                 "was turned upside down: by some accounts, masters waited on their slaves at table, people could "
                 "speak freely, and gifts were exchanged. The 11th house is the house of communities and friends, "
                 "so under the sign of Saturn this person values a circle where everyone is equal and can speak "
                 "openly.",
    (12, "Gem"): "The ruler of Gemini is Mercury, the Greek Hermes. In myth, his staff, the caduceus, woke the "
                 "sleeping and lulled the wakeful to sleep, and Hermes himself was considered a bringer of "
                 "dreams. The 12th house is the house of what's hidden and of rest, so under the sign of Hermes "
                 "this person's thoughts don't quiet down even at night.",
    (12, "Can"): "The ruler of Cancer is the Moon, the Greek Selene. Among her lovers, myths name Endymion, who "
                 "sleeps an eternal sleep. The 12th house is the house of sleep, silence and what's hidden, so "
                 "under the sign of the Moon this person's feelings often live in dreams rather than in words.",
    (12, "Leo"): "The ruler of Leo is the Sun, the Greek Helios, the god who sees everything. It was Helios who "
                 "saw the secret affair of Ares and Aphrodite and told Hephaestus about it. The 12th house is the "
                 "house of what's hidden, so under the sign of the Sun the secrets in this person's life sooner or "
                 "later come to light.",
    (12, "Cap"): "A curious coincidence: in ancient astrology the 12th house is the “joy” of Saturn, which is why "
                 "it was called the “Bad Spirit.” When Capricorn is on the cusp of the 12th house, the house is "
                 "ruled by Saturn itself.",
}


def _hs(rows):
    """12 tuples (essence, [life], [helps]) for Aries…Pisces → {"Ari": (...), …}"""
    assert len(rows) == 12
    return dict(zip(["Ari", "Tau", "Gem", "Can", "Leo", "Vir", "Lib", "Sco", "Sag", "Cap", "Aqu", "Pis"], rows))


HS = {}

HS[1] = _hs([
    ("Aries on the cusp of the 1st house makes action the first move. This person responds with a deed first and "
     "words second.",
     ["They're the first to get up when something needs to get moving.",
      "In an unfamiliar group they're quicker to suggest a plan than to wait for an invitation.",
      "With this Ascendant, a person takes on independent projects early in life."],
     ["Give the body a daily workout — a walk, sport, physical work.",
      "Before an important conversation, pause for a few breaths.",
      "Carry what's been started through to the first visible result instead of only launching things."]),
    ("Taurus on the cusp of the 1st house gives an unhurried pace and a solid presence. Trust in this person is "
     "built not by words but by steadiness.",
     ["They take a long time choosing clothes and things, but then wear and use them for years.",
      "In an argument they rarely raise their voice, but they don't give ground easily either.",
      "With Taurus rising, a person is closely in tune with the body: tiredness, hunger, cold."],
     ["Leave some time in reserve so as not to act in a rush.",
      "Notice when stubbornness gets in the way, and try at least one new approach.",
      "Support the body with regular sleep and simple food."]),
    ("Gemini on the cusp of the 1st house makes words this person's first tool. They get to know the world by "
     "asking questions and trying things out.",
     ["They gesture as they talk and change their intonation easily.",
      "They start a new acquaintance with a question or a joke.",
      "With Gemini rising, a person quickly picks up the other person's way of speaking."],
     ["Pick one main task for the day out of all the interesting ones.",
      "Write ideas down to clear the head.",
      "Get the body moving when thoughts start going around in circles."]),
    ("Cancer on the cusp of the 1st house makes a person sensitive to the atmosphere of a place. First they sense "
     "whether it's safe, and only then do they show themselves.",
     ["In a new place they look for a familiar face or a quiet corner.",
      "Their face easily gives away their mood, even when they say nothing.",
      "With Cancer rising, a person often looks after others before anyone asks."],
     ["Carry a small item that's a reminder of home.",
      "Notice when caring for others drains the strength you need for yourself.",
      "Give yourself time to get used to new people instead of demanding instant openness."]),
    ("Leo on the cusp of the 1st house gives presence and a wish to be noticed. This person walks in as if they "
     "were expected.",
     ["They pay attention to how they look and rarely leave home looking careless.",
      "In a group they naturally take on the role of host.",
      "With Leo rising, a person genuinely enjoys compliments and doesn't hide it."],
     ["Look for a place where you can show your work to others.",
      "Praise others as generously as you'd like to be praised.",
      "Separate criticism of an action from a verdict on yourself."]),
    ("Virgo on the cusp of the 1st house makes a person observant of details. They size up a situation before "
     "acting in it.",
     ["They notice stains, mistakes and inaccuracies that others miss.",
      "They're quicker to offer help in practical ways than in words.",
      "With Virgo rising, a person keeps a close eye on routine and how they feel."],
     ["Praise yourself for what's done instead of only looking for what to fix.",
      "Choose one thing to improve instead of ten.",
      "Keep a simple daily routine that calms the nerves."]),
    ("Libra on the cusp of the 1st house gives gentleness and a sense of proportion. From the first minute, this "
     "person adjusts their tone to the other person.",
     ["They pay attention to how colors go together in clothes and in a room.",
      "They feel other people's harsh tone almost physically.",
      "With Libra rising, a person often ends up as the go-between among friends."],
     ["Before answering “yes,” ask yourself whether it's really what you want.",
      "Make small decisions quickly to build confidence.",
      "Surround yourself with things that are pleasant to look at."]),
    ("Scorpio on the cusp of the 1st house gives focus and restrained strength. This person opens up slowly, but "
     "for the long term.",
     ["They first watch others closely and only then share something about themselves.",
      "People often tell them they look more serious than they really are.",
      "With Scorpio rising, a person rarely shows tiredness or pain in public."],
     ["Have at least one person you can talk to openly.",
      "Notice when mistrust comes from past experience rather than the present situation.",
      "Give strong emotions an outlet through sport or creative work."]),
    ("Sagittarius on the cusp of the 1st house gives openness and big gestures. This person behaves as if "
     "something interesting always lies ahead.",
     ["They easily strike up conversations with strangers while traveling.",
      "They speak frankly and are sometimes surprised by how others react.",
      "With Sagittarius rising, a person can't stand cramped rooms or a rigid schedule."],
     ["Before a pointed joke, consider who it's aimed at.",
      "Plan a walk or a trip as rest for both body and mind.",
      "Keep promises to the end, even when a new goal has appeared."]),
    ("Capricorn on the cusp of the 1st house makes a person look grown-up from an early age. Composure and a word "
     "they keep are what earn trust.",
     ["They choose understated clothes and value things that last.",
      "People often think they're older than they are.",
      "With Capricorn rising, a person rarely jokes with strangers, but has a dry sense of humor among their own."],
     ["Plan rest as seriously as work.",
      "Ask for help without waiting until things get really hard.",
      "Celebrate small achievements, not just big ones."]),
    ("Aquarius on the cusp of the 1st house gives an independent air and a style of one's own. This person rarely "
     "bends to fashion or expectations.",
     ["They may dress unlike anyone else in the room and not even notice.",
      "They talk easily with anyone, but are reluctant to talk about feelings.",
      "With Aquarius rising, a person often seems calmer than they feel."],
     ["Explain to loved ones why you need freedom, so they don't take distance for coldness.",
      "Have a project or a community where your ideas are useful to others.",
      "Notice your own feelings, even when it's easier to think them through."]),
    ("Pisces on the cusp of the 1st house makes a person receptive to the mood around them. They seem to soak up "
     "the atmosphere of whatever room they walk into.",
     ["They sense that someone is upset before a word is said.",
      "They change their manner easily depending on the company.",
      "With Pisces rising, a person tires quickly in noisy places."],
     ["After crowded places, give yourself quiet time to recover.",
      "Check impressions against facts before making decisions.",
      "Have a creative pastime where feelings can flow out."]),
])

HS[2] = _hs([
    ("Aries on the cusp of the 2nd house ties self-worth to what a person has won for themselves. Money means, "
     "above all, the freedom to act.",
     ["They're happy to take on work with a bonus for results.",
      "They often make a big purchase the same day they decide they want it.",
      "Depending on others financially is painful for them."],
     ["Wait a day before a big purchase.",
      "Keep a separate reserve that can't be touched on a whim.",
      "Look for work where the link between effort and earnings is visible."]),
    ("Taurus on the cusp of the 2nd house ties a sense of security to things you can touch. This person values "
     "not the number in the account but what it provides: a home, good food, comfort.",
     ["They compare prices for a long time but don't skimp on things that will last for years.",
      "They often have a talent linked to their hands, taste or voice.",
      "They're reluctant to lend and even more reluctant to borrow."],
     ["Keep a simple record so you can see your savings grow.",
      "Go through your things from time to time and let go of what no longer serves.",
      "Develop a craft or skill that can be sold."]),
    ("Gemini on the cusp of the 2nd house makes knowledge and contacts this person's main capital. Earnings grow "
     "when they trade information.",
     ["They know where to buy things cheaper and gladly share it with friends.",
      "They may earn from writing, sales, teaching or acting as a go-between.",
      "They quickly lose interest in work that's the same every day."],
     ["Put all sources of income into one table.",
      "Keep an eye on small purchases that are easy to forget.",
      "Turn a gift for explaining things into a paid service."]),
    ("Cancer on the cusp of the 2nd house ties money to caring for one's own. This person feels rich when their "
     "loved ones are fed and protected.",
     ["They keep things with family history, even if they aren't worth much.",
      "Their mood noticeably affects how much they spend.",
      "They may earn from food, care work, household services or real estate."],
     ["Separate money “for everyone” from money “for me,” so as not to forget your own needs.",
      "Notice the purchases you use to soothe anxiety.",
      "Put aside a small sum regularly, not only after worrying news."]),
    ("Leo on the cusp of the 2nd house ties self-worth to dignity. This person wants their prosperity to be "
     "visible.",
     ["They love giving gifts and picking up the bill for friends.",
      "They'd rather buy one luxurious thing than several mediocre ones.",
      "They take offense when their work is valued cheaply."],
     ["Know your market value and say it out loud.",
      "Set a monthly amount for gifts and celebrations.",
      "Look for work where others can see your talent."]),
    ("Virgo on the cusp of the 2nd house ties a person's worth to their usefulness. Money is payment for a job "
     "done well.",
     ["They know how much they spent in a month, down to the last detail.",
      "They hesitate for a long time before raising the price of their services.",
      "They buy practical things and rarely regret a purchase."],
     ["Once a year, compare the price of your work with the market.",
      "Leave room in the budget for pleasure, not just for needs.",
      "Trust the skills you already have instead of waiting for perfect qualifications."]),
    ("Libra on the cusp of the 2nd house ties money to fair exchange. This person earns better where agreements "
     "are equal and the atmosphere is pleasant.",
     ["They spend more than planned on art, clothes or decorating the home.",
      "They're reluctant to haggle for fear of seeming greedy.",
      "They often consult someone close about money."],
     ["Agree on payment in advance and in writing.",
      "Make decisions about big expenses yourself, not only on someone's advice.",
      "See your taste as a skill people may pay for."]),
    ("Scorpio on the cusp of the 2nd house ties money to control over one's own life. This person keeps their "
     "finances to themselves and doesn't like to talk about them.",
     ["They have savings that only those closest to them know about.",
      "They can lose a lot and build it up again, each time more carefully.",
      "They feel acute anxiety when someone else manages their money."],
     ["Have a clear plan in case of financial trouble.",
      "Share at least the overall picture of your finances with someone you trust.",
      "Notice when the wish to control money turns into fear of spending it."]),
    ("Sagittarius on the cusp of the 2nd house ties money to space and freedom. This person values not "
     "accumulating but where money can take them.",
     ["They happily spend on books, courses and trips.",
      "They believe the money will turn up — and it often does.",
      "They may earn from teaching, publishing or work with people from abroad."],
     ["Track spending for at least a month to see the real picture.",
      "Set financial goals with a specific amount and date.",
      "Keep a reserve that lets you seize an unexpected opportunity."]),
    ("Capricorn on the cusp of the 2nd house ties money to responsibility for the future. This person feels calm "
     "when they have a plan for years ahead.",
     ["They start saving early and rarely spend on a whim.",
      "They treat debt as a serious obligation and pay it off as fast as possible.",
      "They buy something new only to replace what's worn out."],
     ["Allow yourself pleasant purchases without guilt.",
      "See savings as a means, not an end.",
      "Review the financial plan once a year, not every day."]),
    ("Aquarius on the cusp of the 2nd house gives a person their own ideas about value. They easily do without "
     "what others consider essential.",
     ["They share things with friends or the community without a second thought.",
      "They may have an irregular income and not worry much about it.",
      "They're curious about new ways of paying and earning."],
     ["Keep a reserve for months without income.",
      "Test new financial ideas with small sums.",
      "Name clearly for yourself what you truly value."]),
    ("Pisces on the cusp of the 2nd house ties money to trust and compassion. This person gives easily and doesn't "
     "always remember where the money went.",
     ["They lend money to people they can't bear to refuse.",
      "They may earn from art, helping people or work connected with water.",
      "They feel guilty asking to be paid for their work."],
     ["Write down loans and agree on when they'll be repaid.",
      "Have someone who can help you take a sober look at big expenses.",
      "Decide on an amount you can give to help others, and stay within it."]),
])

HS[3] = _hs([
    ("Aries on the cusp of the 3rd house turns conversation into a contest. This person reacts fast and is the "
     "first to speak their mind.",
     ["They interrupt when a subject grabs them, without even noticing.",
      "With siblings, if they have any, there's often a lot of rivalry.",
      "They move around town quickly and hate waiting for transport."],
     ["Hear the other person out to the end of the sentence.",
      "Reread a heated message before sending it.",
      "Learn through practice and short, intensive courses."]),
    ("Taurus on the cusp of the 3rd house gives calm, weighty speech. This person doesn't say much, but their "
     "words stick.",
     ["They don't like being hurried for an answer.",
      "They have a pleasant voice and read aloud well.",
      "They walk the same routes for years."],
     ["Give yourself time to answer, and say so honestly.",
      "Learn new things with your hands: notes, drawings, models.",
      "Change a familiar route now and then to see something new."]),
    ("Gemini on the cusp of the 3rd house makes conversations, messages and trips around town even livelier. "
     "This person is always in touch.",
     ["They read several books at once and don't finish them all.",
      "Their phone is full of chats, and they reply in almost all of them.",
      "They know the neighbors, the shopkeepers and the news of their block."],
     ["Turn off notifications for an hour or two a day.",
      "Finish at least one course out of the several you've started.",
      "Write down the main points of what you've read in a few sentences."]),
    ("Cancer on the cusp of the 3rd house ties conversation to feelings. This person remembers not so much what "
     "was said as the tone it was said in.",
     ["They remember a hurtful word for a long time, even one said in passing.",
      "They often have almost family-like relationships with neighbors or siblings.",
      "They learn more easily in a warm atmosphere than under pressure."],
     ["Ask what someone meant before taking offense.",
      "Keep a journal to put feelings into words.",
      "Choose teachers and courses where you feel safe."]),
    ("Leo on the cusp of the 3rd house gives the gift of storytelling. This person speaks in a way people want "
     "to listen to.",
     ["They embellish a story with details to make it more vivid.",
      "At school they were happy to answer in front of the class.",
      "They love to talk about the town they live in and about their relatives."],
     ["Let others speak, and ask them questions.",
      "Put the storyteller's gift to use in talks, writing or teaching.",
      "Take objections as an exchange of views, not a challenge."]),
    ("Virgo on the cusp of the 3rd house makes language precise. This person likes things to be called by their "
     "proper names.",
     ["They notice mistakes in signs and menus.",
      "They write lists, instructions and reminders.",
      "They prepare carefully for a conversation if it matters."],
     ["Check whether your correction is really needed by the other person.",
      "Turn your gift for step-by-step explanation into instructions for others.",
      "Give the mind a rest from analysis — with a walk without the phone."]),
    ("Libra on the cusp of the 3rd house makes a person a skilled conversationalist. They look for words that "
     "don't wound.",
     ["They soften criticism with a compliment.",
      "In arguments between friends they often become the peacemaker.",
      "They like to study in pairs or groups."],
     ["Give your opinion first, at least sometimes.",
      "Say “no” briefly, without long explanations.",
      "Write down the pros and cons when a decision drags on."]),
    ("Scorpio on the cusp of the 3rd house gives a watchful mind and measured words. This person hears what's "
     "left between the lines.",
     ["They ask questions others don't dare to ask.",
      "They keep other people's secrets and rarely share their own.",
      "They may have difficult but deep relationships with siblings, if they have any."],
     ["Share thoughts before they build up into tension.",
      "Choose subjects to study that call for depth: psychology, research.",
      "Notice when suspicion runs ahead of the facts."]),
    ("Sagittarius on the cusp of the 3rd house widens everyday conversations into big subjects. From a practical "
     "question this person easily moves on to philosophy.",
     ["They learn languages for the sake of travel and meeting people.",
      "They often answer with a proverb or an example from experience.",
      "They're always up for a short weekend trip."],
     ["Check the details before speaking with confidence.",
      "Turn trips into learning: take notes, take photos, ask questions.",
      "Listen to others without wanting to teach them right away."]),
    ("Capricorn on the cusp of the 3rd house makes speech businesslike and learning a means to an end. This "
     "person speaks when they have something to say.",
     ["Their messages are brief and to the point.",
      "They felt responsible for younger ones early on — siblings or neighborhood children.",
      "They learn best when they can see where it will come in handy."],
     ["Allow yourself light conversation with no purpose.",
      "Set learning goals for the year and track progress.",
      "Remember that asking questions isn't a sign of weakness."]),
    ("Aquarius on the cusp of the 3rd house gives unexpected associations. This person thinks in leaps and loves "
     "new ways of communicating.",
     ["They're the first to try new apps and programs.",
      "They may argue out of curiosity rather than to win.",
      "They easily find common ground with neighbors of any age."],
     ["Explain your train of thought so others can keep up.",
      "Learn in online communities and interest groups.",
      "Write down unexpected ideas right away."]),
    ("Pisces on the cusp of the 3rd house makes language imaginative. This person understands more than they can "
     "explain.",
     ["They remember things through images, music and emotions.",
      "They often guess what the other person wants to say.",
      "They can get lost on the way somewhere and forget small arrangements."],
     ["Write down arrangements and dates.",
      "Learn through drawings, diagrams and colors.",
      "Ask again if you're not sure you've understood correctly."]),
])

HS[4] = _hs([
    ("Aries on the cusp of the 4th house makes the home a place to gather strength for new steps. Having their "
     "own territory at home matters to this person.",
     ["They want their own room or their own place early on.",
      "Arguments in their family flare up fast and die down just as fast.",
      "They move the furniture or start renovating themselves as soon as they feel like a change."],
     ["Have a place at home where you can be alone.",
      "Agree on house rules calmly, not in the heat of an argument.",
      "Let energy out away from home — through sport or a walk."]),
    ("Taurus on the cusp of the 4th house looks for solid stability at home. This person wants to live in one "
     "place for a long time.",
     ["Moving is hard on them, and they take a long time to settle into a new home.",
      "They love home cooking, a garden, potted plants or a plot of their own.",
      "They keep family heirlooms and recipes."],
     ["Keep home rituals: a shared dinner, a Sunday breakfast.",
      "Invest in your home gradually, step by step.",
      "When you have to move, take along things that bring back the feeling of home."]),
    ("Gemini on the cusp of the 4th house makes the home lively and changeable. This person feels at home "
     "wherever there's someone to talk to.",
     ["They may move several times or live between two homes.",
      "Their childhood may have been full of relatives, neighbors and guests.",
      "They keep lots of books, magazines or notes at home."],
     ["Have a quiet corner at home to rest from conversation.",
      "Write down family stories while there's still someone to ask.",
      "When moving, keep at least one habit that repeats every day."]),
    ("Cancer on the cusp of the 4th house makes family memory this person's main support. They carry the habits, "
     "dishes and words of their childhood with them.",
     ["They keep photographs, letters and belongings of older relatives.",
      "They often become the center of family gatherings.",
      "They feel it keenly when things at home are unsettled."],
     ["Separate your own needs from what the family expects.",
      "Have a place where you feel at home, even far from your family.",
      "Talk about painful parts of the family's past with someone you trust."]),
    ("Leo on the cusp of the 4th house ties home to pride. This person wants people to be glad to visit.",
     ["They love having guests and throwing parties at home.",
      "In the family they often have the final say, even if no one admits it out loud.",
      "They put more into decorating the home than into comfort."],
     ["Share household decisions with other family members.",
      "Set up a creative corner at home.",
      "Remember that the family values ordinary days, not just celebrations."]),
    ("Virgo on the cusp of the 4th house ties the feeling of home to a well-run household. This person relaxes "
     "when everything is in its place.",
     ["They know where everything is and notice when something has been moved.",
      "They often care for older relatives or pets.",
      "They feel better in a small but convenient home."],
     ["Leave a spot at home where you don't have to tidy up.",
      "Share household chores fairly instead of doing everything yourself.",
      "Notice when cleaning becomes a way to drown out anxiety."]),
    ("Libra on the cusp of the 4th house looks for balance at home. This person wants the home to be comfortable "
     "for everyone.",
     ["They take a long time choosing furniture and wall colors.",
      "They smooth over family conflicts and dislike quarrels at the table.",
      "They rarely want to live alone."],
     ["Voice disagreement at home calmly, but in good time.",
      "Brighten the home with flowers, light and music.",
      "Remember that peace in the family shouldn't rest on your giving in alone."]),
    ("Scorpio on the cusp of the 4th house makes the home a place of complete privacy. This person closes the "
     "door on outsiders and dislikes unexpected guests.",
     ["They know more about the family than they let on.",
      "They may have lived through a family crisis that changed how they see home.",
      "They recover at home only when they feel completely safe."],
     ["Explore family history — through conversations, archives, photographs.",
      "See a therapist if family subjects hurt.",
      "Set up a place at home that no one enters without an invitation."]),
    ("Sagittarius on the cusp of the 4th house ties the sense of roots to the family's faith and worldview. What "
     "supports this person is not walls but the convictions they took from home.",
     ["They may live in a different city or country from their parents.",
      "Their family may have blended different cultures, languages or faiths.",
      "They love a home with big windows and a view into the distance."],
     ["Keep things from your travels at home as reminders of the wider world.",
      "Host guests from other cities and countries.",
      "Decide what home means to you, regardless of the address."]),
    ("Capricorn on the cusp of the 4th house ties home to structure and tradition. This person learned their "
     "family's rules early.",
     ["They treat their own home as a long-term project.",
      "They may have grown up early and taken on family responsibilities.",
      "They value family traditions, even strict ones."],
     ["Add warmth and carefree moments at home.",
      "Review family rules and keep the ones that truly suit you.",
      "Allow yourself to rest at home, not only to work."]),
    ("Aquarius on the cusp of the 4th house gives a need for space even at home. This person likes it when "
     "everyone in the family lives their own life.",
     ["They often change the décor or rearrange things.",
      "They keep tech and gadgets at home that the neighbors don't have.",
      "They're comfortable sharing a home with friends."],
     ["Agree with the household about personal time and space.",
      "Build a bond with family through shared interests, not only duty.",
      "Have a place at home for your experiments and hobbies."]),
    ("Pisces on the cusp of the 4th house makes the home a refuge from the noise of the world. This person needs "
     "quiet and softness at home.",
     ["They remember the smells and sounds of their childhood home for a long time.",
      "They may live near water or dream of it.",
      "They sometimes struggle to sense where the family's needs end and their own begin."],
     ["Have a place at home for silence, music or prayer.",
      "Agree clearly with the family on how much help you can give.",
      "Notice when you're idealizing the family's past."]),
])

HS[5] = _hs([
    ("Aries on the cusp of the 5th house brings a wish to win, even at play. Passions flare up quickly.",
     ["They're keen on sport, competitions and fast-paced games.",
      "When they fall in love, they make the first move themselves.",
      "They drop a hobby once it becomes routine."],
     ["Choose pastimes with a clear goal: a race, an exhibition, a tournament.",
      "Play for the game's sake, not only to win.",
      "Give a new pastime at least a month before giving up on it."]),
    ("Taurus on the cusp of the 5th house ties joy to the body's senses. This person enjoys things slowly and "
     "thoroughly.",
     ["They love cooking, gardening, sculpting or sewing.",
      "When they fall in love, they take a long look first, then become deeply devoted.",
      "They may stick with one hobby for years."],
     ["Set aside time every week for making things by hand.",
      "Don't put pleasure off until “someday”: a good dinner or a concert matters too.",
      "Share what you make — give it, sell it, show it."]),
    ("Gemini on the cusp of the 5th house makes a game of words and ideas the best fun. This person enjoys an "
     "interesting conversation.",
     ["They do crosswords and love board games and quizzes.",
      "When they fall in love, they write long messages and talk a lot.",
      "They may have several hobbies at once."],
     ["Write: a journal, poems, short pieces.",
      "Find company for games and quizzes.",
      "Pick one main pastime per season."]),
    ("Cancer on the cusp of the 5th house ties joy to closeness. This person creates for the people they love.",
     ["They put their heart into preparing celebrations for loved ones.",
      "When they fall in love, they look after a partner like family.",
      "They remember the games and fun of their childhood well."],
     ["Create at home: cook, take photos, keep a family album.",
      "Notice when care in love turns into overprotection.",
      "Make time for play — with children, if you have them, or with friends."]),
    ("Leo on the cusp of the 5th house makes creativity and love a way of saying, “Here I am.” This person puts "
     "their whole heart into what they love doing.",
     ["They're happy to sing, dance or perform at a family celebration.",
      "When they fall in love, they make grand gestures and give beautiful gifts.",
      "They're delighted when their creative work is praised."],
     ["Find an audience for your creative work: a club, a stage, a blog.",
      "Create even when nobody is watching.",
      "Give others attention as generously as you'd like to receive it."]),
    ("Virgo on the cusp of the 5th house ties pleasure to skill. This person is happy when something has turned "
     "out well.",
     ["They spend years refining the technique of their hobby.",
      "When they fall in love, they show their feelings through care rather than words.",
      "They're critical of their own creative work."],
     ["Allow yourself to create imperfectly, for the process.",
      "Sign up for a craft workshop.",
      "Say your feelings out loud instead of only showing them through deeds."]),
    ("Libra on the cusp of the 5th house makes pleasure a matter of taste and proportion. This person chooses "
     "entertainment where everyone is comfortable.",
     ["They notice whether the table is nicely set and whether the music suits the evening.",
      "When they fall in love, they value reciprocity and courtesy more than stormy passion.",
      "They rarely have fun on their own and usually invite someone along."],
     ["Try creating alone, so you can hear your own taste.",
      "Voice your wishes in relationships instead of only adapting.",
      "Go to concerts or exhibitions when inspiration runs low."]),
    ("Scorpio on the cusp of the 5th house ties pleasure to mystery and risk. This person is drawn to what's "
     "hidden or forbidden.",
     ["They love detective stories, psychological films and puzzles.",
      "When they fall in love, they shield the relationship from prying eyes.",
      "They can turn their own hard experience into art."],
     ["Choose creative work that gives strong feelings an outlet: writing, theater, music.",
      "Talk to a partner about jealousy before it grows.",
      "Keep risky gambles under control."]),
    ("Sagittarius on the cusp of the 5th house ties joy to discovery. This person has fun by heading off into "
     "something new.",
     ["They choose holidays with a route: a hike, a rafting trip, a new city.",
      "When they fall in love, they value shared adventures more than evenings at home.",
      "They love teaching others what they love themselves."],
     ["Turn a passion into a learning project — a course, a talk, a club.",
      "Remember safety in sport and on trips.",
      "Share your discoveries with loved ones."]),
    ("Capricorn on the cusp of the 5th house ties pleasure to duty done. This person lets themselves have fun "
     "once the work is finished.",
     ["They choose hobbies that may bring in money over time.",
      "When they fall in love, they don't rush and let time test their feelings.",
      "They may have been more serious than other children even when young."],
     ["Put rest in the schedule, like an appointment.",
      "Do what you enjoy, even if it brings no benefit.",
      "Allow yourself carefree play and laughter."]),
    ("Aquarius on the cusp of the 5th house ties pleasure to good company and freedom. This person has the most "
     "fun among kindred spirits.",
     ["They're passionate about technology, science or digital art.",
      "In love they value each person having a life of their own.",
      "They easily organize games and parties for friends."],
     ["Find a club or community built around your interests.",
      "Speak to a partner directly about the need for freedom.",
      "Try creative work in new formats, not only classic ones."]),
    ("Pisces on the cusp of the 5th house ties pleasure to immersion in something bigger: music, a film, a "
     "feeling. This person loses track of time when absorbed.",
     ["They can listen to music or gaze at water for hours.",
      "When they fall in love, they see the best in a partner and don't notice the flaws.",
      "They're drawn to creative work that helps others."],
     ["Have a creative practice that doesn't need a result.",
      "Let time test feelings before making big promises.",
      "Set limits on entertainment that pulls you in: series, games."]),
])

HS[6] = _hs([
    ("Aries on the cusp of the 6th house demands movement and a fast pace from everyday life. This person works "
     "in bursts and can't stand downtime.",
     ["They get down to a task at once, without long preparation.",
      "At work they quickly get irritated with slow colleagues.",
      "They may cut or bump themselves when in a hurry."],
     ["Alternate intensive work with short breaks.",
      "Warm up before physical exertion.",
      "Break a long task into short stages with their own deadlines."]),
    ("Taurus on the cusp of the 6th house ties work to comfort and a steady pace. This person needs a working day "
     "without sudden changes.",
     ["They have lunch at the same time every day and dislike having it moved.",
      "At work they finish the job, even when others have given up.",
      "They work better in a comfortable chair and in good light."],
     ["Set up a workspace where the body is comfortable.",
      "Bring changes into the routine gradually.",
      "Add movement to the day, since desk work tires you quickly."]),
    ("Gemini on the cusp of the 6th house makes everyday life fast-moving. This person switches between tasks "
     "quickly.",
     ["Their desk is covered with lists, sticky notes and jottings.",
      "They know all the news in the team.",
      "They often work with texts, documents or communications."],
     ["Group similar tasks to switch less often.",
      "Take breaks away from screens.",
      "Breathe slowly when thoughts are racing."]),
    ("Cancer on the cusp of the 6th house ties everyday life to caring. This person looks after colleagues, "
     "animals or the people in their charge as if they were family.",
     ["They bring home-cooked food to work and share it.",
      "They work worse when there's tension in the team.",
      "They may have a pet that's deeply attached to them."],
     ["Keep work problems separate from personal ones.",
      "Make your workspace cozy.",
      "Notice how mood affects appetite and sleep."]),
    ("Leo on the cusp of the 6th house demands dignity from work. This person wants to be proud of what they do "
     "every day.",
     ["They do even routine tasks as if they were going to be judged.",
      "They take offense when their contribution goes unnoticed.",
      "They often become the informal leader of the team."],
     ["Find the part of everyday work that brings creative joy.",
      "Tell your manager or colleagues about your results.",
      "Don't take everything on just to show that you can."]),
    ("Virgo on the cusp of the 6th house turns the day into a system of small adjustments. This person keeps "
     "looking for ways to make work simpler and more precise.",
     ["They make schedules, spreadsheets and to-do lists.",
      "They read ingredient lists and instructions carefully.",
      "They take on more than they were asked to."],
     ["Leave free time in the schedule.",
      "Decide what level of precision is enough, and stop there.",
      "Take health worries to a doctor instead of searching for symptoms online."]),
    ("Libra on the cusp of the 6th house looks for a fair division of duties. This person suffers when work is "
     "shared out unfairly.",
     ["They suggest drawing up a rota or splitting tasks equally.",
      "They're reluctant to work alone and often look for a partner.",
      "Conflict drains them more than workload does."],
     ["Raise an unfair division of work in good time.",
      "Make work decisions without waiting for everyone's approval.",
      "Alternate work and rest in equal measure."]),
    ("Scorpio on the cusp of the 6th house makes a person a dogged worker. They dig down to the cause of any "
     "problem.",
     ["They work persistently and silently until the job is done.",
      "They notice hidden glitches in processes.",
      "They can put up with exhaustion for a long time without showing it."],
     ["Set limits on working hours and stick to them.",
      "Look for work that calls for investigation, analysis or restoring things.",
      "Pay attention to the first signs of fatigue."]),
    ("Sagittarius on the cusp of the 6th house turns everyday life into a field for learning. This person is "
     "always looking for something new to learn at work.",
     ["They're keen on business trips and work on the road.",
      "They teach newcomers even when nobody asked them to.",
      "They may take on too much and fall behind."],
     ["Write down every promise so you don't take on more than you can manage.",
      "Make outdoor movement part of your routine.",
      "Add at least one new task a month to your usual work."]),
    ("Capricorn on the cusp of the 6th house ties everyday life to responsibility toward others. This person "
     "can't allow themselves to let anyone down.",
     ["They arrive at work earlier and leave later than others.",
      "Over the years they become a master of their trade.",
      "They ignore tiredness until the body forces them to stop."],
     ["Get health checkups regularly, not only when something hurts.",
      "Hand some tasks over to others.",
      "Keep work time separate from personal time."]),
    ("Aquarius on the cusp of the 6th house ties everyday life to a team of equals. This person works better "
     "where they can have their say.",
     ["They propose changing a process when they see a better way.",
      "They work remotely with ease.",
      "Their sleep and eating may be irregular."],
     ["Keep at least a few fixed habits within a changing schedule.",
      "Look for a team that values new ideas.",
      "Explain your proposals in a way that others can accept."]),
    ("Pisces on the cusp of the 6th house makes everyday life less predictable. This person works by mood and "
     "doesn't always stick to a schedule.",
     ["They may forget to eat lunch when absorbed in something.",
      "They sense colleagues' tension and take it on themselves.",
      "They often work with people who need support, or in the arts."],
     ["Set reminders for water, meals and breaks.",
      "Write a plan for the day so as not to scatter your energy.",
      "After a hard working day, have a recovery ritual: a shower, quiet, a walk."]),
])

HS[7] = _hs([
    ("Aries on the cusp of the 7th house makes relationships the place where this person learns to stand up for "
     "themselves. Another person awakens their fighting spirit.",
     ["They often choose a partner or associate with a strong character.",
      "They're quick to decide on an alliance or a deal.",
      "They compete openly with rivals."],
     ["Agree on who's responsible for what in the couple or in a joint venture.",
      "Take a day to think before signing a contract.",
      "Tell the difference between an argument about the matter at hand and a fight over who comes first."]),
    ("Taurus on the cusp of the 7th house draws a person to partners with both feet on the ground. They value "
     "someone who knows how to handle material things.",
     ["They notice how a partner treats money and possessions.",
      "They take a long time to end a relationship, even when it no longer brings joy.",
      "In business deals they bargain calmly and persistently."],
     ["Discuss shared expenses openly with a partner.",
      "Notice when habit holds the relationship together more than feeling does.",
      "Put agreements about property on paper."]),
    ("Gemini on the cusp of the 7th house makes partnership an alliance of two curious people. This person is "
     "drawn to witty partners who are young at heart.",
     ["They may have several business partners in different ventures.",
      "They talk things over a lot with a partner before deciding.",
      "They make agreements easily but don't always read the fine print."],
     ["Read contracts in full before signing.",
      "Talk with a partner about ideas, not just everyday matters.",
      "Notice when lightness in the relationship gets in the way of talking about serious things."]),
    ("Cancer on the cusp of the 7th house makes a person very sensitive to a partner's mood. They sense changes in "
     "the relationship before anyone mentions them.",
     ["They remember a partner's special dates, favorite dishes and little habits.",
      "They take offense silently and wait for the other person to guess.",
      "In business they value an old acquaintance more than favorable terms."],
     ["Put hurt feelings into words instead of waiting for a partner to guess.",
      "Have your own pursuits and friends outside the couple.",
      "Check out business partners, even if they're like family."]),
    ("Leo on the cusp of the 7th house draws a person to vivid, confident partners. Next to them, they feel "
     "stronger themselves.",
     ["They choose a partner or associate who gets noticed.",
      "They love it when the couple appears in public together.",
      "They react sharply when a partner doesn't appreciate them."],
     ["Praise a partner for specific things.",
      "Share both attention and decisions with a partner.",
      "Don't compete with a partner over who matters more."]),
    ("Virgo on the cusp of the 7th house makes partnership a joint effort. This person invests in a relationship "
     "through everyday tasks.",
     ["They notice a partner's little habits, both pleasant and annoying.",
      "They often choose a partner who needs help.",
      "They check the terms of a deal carefully."],
     ["Share household chores fairly.",
      "Notice when helping a partner turns into correcting them.",
      "Tell a partner what you like about them, not only what they should change."]),
    ("Libra on the cusp of the 7th house makes relationships this person's main school. Through a partner they "
     "see themselves more clearly.",
     ["They're rarely alone for long: relationships come easily.",
      "They know how to negotiate so that both sides are satisfied.",
      "They may hand too many decisions over to a partner."],
     ["Hold on to your own opinion, even when a partner thinks otherwise.",
      "Check whether a deal is really equal for both sides.",
      "Have pursuits of your own that don't depend on the couple."]),
    ("Scorpio on the cusp of the 7th house demands all or nothing from partnership. This person chooses few "
     "partners, but each union has a marked effect on them.",
     ["They quickly sense insincerity in a partner, even when nothing is said.",
      "In a business deal they check the other side for a long time, then keep to the agreement to the end.",
      "Breaking up is hard for them: they either forgive completely or leave for good."],
     ["Say jealousy and suspicions out loud before they become a verdict.",
      "Agree with a partner on boundaries: what each of you considers betrayal and what you don't.",
      "In business alliances, put the terms on paper — then checking up doesn't eat up your energy."]),
    ("Sagittarius on the cusp of the 7th house makes partnership a shared journey. This person needs a partner "
     "to grow with.",
     ["They choose a partner who can teach them something.",
      "They're direct in relationships, sometimes too direct.",
      "They easily make deals with partners from other countries."],
     ["Share a goal or a dream with a partner.",
      "Be frank, but gentle.",
      "Have a specialist check the terms of deals made abroad."]),
    ("Capricorn on the cusp of the 7th house ties relationships to duty and status. This person treats a union "
     "as a serious project.",
     ["They often choose a partner who's older or more experienced.",
      "They rarely show feelings in public but are always there when there's work to do.",
      "They draw up contracts carefully and keep to them."],
     ["Talk with a partner about feelings, not only plans.",
      "Don't take on all the responsibility in the couple.",
      "Celebrate shared achievements."]),
    ("Aquarius on the cusp of the 7th house draws a person to independent and unusual partners. They're "
     "interested in people who aren't like anyone else.",
     ["They may build a long-distance relationship or one with an unusual schedule.",
      "They agree on rules with a partner that other couples don't have.",
      "They easily collaborate with specialists from other fields."],
     ["Discuss what you expect from the relationship honestly.",
      "Don't confuse independence with coldness.",
      "Look for project partners in communities built around shared interests."]),
    ("Pisces on the cusp of the 7th house makes a person very compassionate toward a partner. They're ready to "
     "give up a great deal for the sake of the union.",
     ["They often choose a partner they want to rescue.",
      "They sense a partner's mood from a distance.",
      "In business deals they may trust more than they should."],
     ["Check partners' promises against the facts.",
      "Remember your own needs in the relationship.",
      "Have a lawyer or adviser for serious deals."]),
])

HS[8] = _hs([
    ("Aries on the cusp of the 8th house makes a person brave where others are afraid: in debt, loss and "
     "intimacy. They walk straight into hard things.",
     ["They're quick to decide to lend money or take out a loan.",
      "In intimacy they're passionate and impatient.",
      "They get angry when a decision depends on others."],
     ["Don't sign financial commitments in a hurry.",
      "Turn anger into action: a plan, movement, a conversation.",
      "Talk about shared money briefly and honestly."]),
    ("Taurus on the cusp of the 8th house ties what's shared to a sense of ownership. It matters to this person "
     "to know what belongs to them and what belongs to others.",
     ["They keep inherited things and take their time deciding what to do with them.",
      "In intimacy they value touch and simply being close.",
      "They're reluctant to take out loans and try to pay them off quickly."],
     ["Have written agreements about shared property.",
      "Let go of things that bring back painful memories gradually.",
      "In a crisis, support the body: sleep, food, quiet."]),
    ("Gemini on the cusp of the 8th house brings curiosity and agility to the realm of crises, shared money and "
     "intimacy. This person approaches difficult things with questions rather than silence.",
     ["Before trusting, they gather information: they ask around, read and compare.",
      "With shared money and agreements, messages, notes and contracts on paper are what save them.",
      "They feel calmer when they can put a fear into words instead of carrying it around inside."],
     ["Write down agreements about shared money and reread them once a year.",
      "Share hard things with someone you trust instead of keeping it all in your head.",
      "Look for explanations: a book or a talk with a specialist often removes half the anxiety."]),
    ("Cancer on the cusp of the 8th house makes intimacy a question of safety. This person opens up only when "
     "they're sure they won't be hurt.",
     ["They keep the belongings of relatives who are gone for a long time.",
      "They may receive an inheritance or help from family.",
      "In a crisis they seek protection within familiar walls."],
     ["Allow yourself to grieve for as long as you need.",
      "Discuss family financial matters in advance.",
      "Have someone you can call in a hard moment."]),
    ("Leo on the cusp of the 8th house ties intimacy to dignity. This person opens up when they feel valued.",
     ["Borrowing money is hard for them because it wounds their pride.",
      "In intimacy they're generous and ardent.",
      "They hide pain behind a confident front."],
     ["Let loved ones see you tired, too.",
      "Divide shared money transparently.",
      "See other people's help as a sign of trust."]),
    ("Virgo on the cusp of the 8th house makes a person careful with shared money and debts. They keep a close "
     "count of who owes whom.",
     ["They keep track of shared expenses and loans.",
      "In intimacy they take a long look first and can be shy.",
      "They may help others with taxes, insurance or paperwork."],
     ["Don't take on all the shared bookkeeping yourself.",
      "Tell loved ones about your anxiety instead of only doing the math.",
      "Have a plan of action for financial surprises."]),
    ("Libra on the cusp of the 8th house looks for fairness in what people share. This person suffers when what's "
     "shared is unequal.",
     ["They suggest splitting costs equally.",
      "In intimacy they value tenderness and beauty.",
      "They weigh for a long time whether to take on shared obligations."],
     ["Talk about shared money regularly, not only in a crisis.",
      "Decide what's fair for you, not just what's convenient for the other person.",
      "Find a mediator if you can't reach an agreement."]),
    ("Scorpio on the cusp of the 8th house deepens everything to do with crises, intimacy and shared money. This "
     "person isn't satisfied with the surface and gets to the heart of everything hidden.",
     ["They're drawn to psychology, medicine or investigation.",
      "In intimacy they expect complete devotion.",
      "They keep shared money and agreements under control."],
     ["Share control over what's shared with people you trust.",
      "See a therapist in times of major change.",
      "Choose in-depth work where your insight is useful."]),
    ("Sagittarius on the cusp of the 8th house ties shared resources to trust and generosity. This person shares "
     "easily and accepts easily.",
     ["They may receive help from relatives or organizations abroad.",
      "In intimacy they're open and direct.",
      "They sometimes judge loans and debts too optimistically."],
     ["Calculate debts realistically.",
      "Read about what frightens you — that makes the fear smaller.",
      "Talk about shared money in concrete figures."]),
    ("Capricorn on the cusp of the 8th house makes a person cautious in everything that calls for trust. They "
     "open up slowly and check others out.",
     ["They may be responsible for an inheritance, family property or other people's money.",
      "In intimacy they're reserved, though they feel deeply.",
      "They carry old losses inside for a long time."],
     ["Allow yourself to grieve, not only to hold it together.",
      "Keep property documents in order.",
      "Tell loved ones about your fears."]),
    ("Aquarius on the cusp of the 8th house gives a detached view of hard things. This person looks at a crisis "
     "as a problem to solve.",
     ["They're interested in unusual ways of sharing resources.",
      "In intimacy they need freedom and friendship.",
      "They talk about death and loss calmly, without taboos."],
     ["Notice feelings, not only analyze them.",
      "Look for support in communities of people with similar experiences.",
      "Have a specialist check new financial schemes."]),
    ("Pisces on the cusp of the 8th house blurs the boundaries in what's shared. This person easily merges with "
     "a partner and their problems.",
     ["They may not know exactly how much money is in the joint budget.",
      "They feel other people's pain as their own.",
      "In times of loss they're drawn to spiritual practices."],
     ["Keep an account of your own, even in a relationship.",
      "Recover alone after difficult conversations.",
      "Turn to a professional for help when the pain doesn't pass."]),
])

HS[9] = _hs([
    ("Aries on the cusp of the 9th house makes the search for meaning active. This person learns by throwing "
     "themselves headfirst into new things.",
     ["They set off on a trip a few days after deciding to go.",
      "They argue heatedly about faith and politics.",
      "They quickly drop a course if the teacher is too slow."],
     ["Hear other people's arguments out to the end.",
      "Choose learning that involves practice and competition.",
      "Plan trips, at least a little."]),
    ("Taurus on the cusp of the 9th house looks for a philosophy that can be lived. This person trusts what "
     "they've tested for themselves.",
     ["They travel unhurriedly and like to linger in one place.",
      "They're interested in the cuisine, nature and crafts of other countries.",
      "They're slow to change their views."],
     ["Choose trips where you can live somewhere, not just see it.",
      "Learn from a master, not only from books.",
      "Check now and then whether your convictions are still your own."]),
    ("Gemini on the cusp of the 9th house makes a person's worldview a dialogue. They shape their views through "
     "conversation and debate.",
     ["They travel often and rarely stay long in one place.",
      "They may have several degrees, or several unfinished ones.",
      "They write or translate."],
     ["Finish a course of study through to the diploma or certificate.",
      "Write down impressions from trips.",
      "Choose one subject to study in depth."]),
    ("Cancer on the cusp of the 9th house turns the search for meaning into a search for home. This person feels "
     "confident in a faith that offers warmth.",
     ["They'd rather travel with loved ones than alone.",
      "They may live abroad and miss the places they come from.",
      "They learn best from people they trust like family."],
     ["Take things on trips that help you feel at home.",
      "Choose teachers you feel safe with.",
      "Share your knowledge with the younger ones in the family."]),
    ("Leo on the cusp of the 9th house makes convictions part of a person's dignity. They defend their views "
     "passionately and personally.",
     ["They choose trips full of experiences: festivals, theaters, palaces.",
      "They talk about their faith or philosophy with fervor.",
      "They choose teachers they can admire."],
     ["Listen to people who think differently, without trying to win them over.",
      "Write, speak or teach about what you believe in.",
      "Remember that doubt is no humiliation."]),
    ("Virgo on the cusp of the 9th house tests every big idea in practice. This person trusts facts, not "
     "promises.",
     ["They draw up a detailed plan for every trip.",
      "They read books with a pencil in hand, taking notes.",
      "They're critical of loud teachers and gurus."],
     ["Leave a day without plans on a trip.",
      "Share knowledge with those who need it.",
      "Choose learning that has a concrete application."]),
    ("Libra on the cusp of the 9th house looks for balance in a worldview. This person hears out different views "
     "before choosing their own.",
     ["They travel for museums, architecture and beautiful cities.",
      "They may study law, diplomacy or art.",
      "They avoid heated arguments about faith."],
     ["Put your own position into words, even if not everyone will like it.",
      "Spend time in places where art inspires.",
      "Read different views on the same question."]),
    ("Scorpio on the cusp of the 9th house makes the search for meaning passionate. This person isn't satisfied "
     "with textbook answers.",
     ["They're drawn to psychology, the history of religions or esoteric teachings.",
      "They travel to places with a difficult or mysterious history.",
      "They ask teachers awkward questions."],
     ["Check sources, especially on subjects that fascinate you.",
      "Choose learning that goes deep.",
      "Notice when convictions become too rigid."]),
    ("Sagittarius on the cusp of the 9th house makes travel, learning and the search for meaning a constant need. "
     "This person keeps broadening their horizons — with knowledge, journeys and new acquaintances.",
     ["They plan the next trip as soon as they're back from the last.",
      "They may teach, publish books or work with people from abroad.",
      "They easily persuade others that they're right."],
     ["Turn ideas into concrete steps.",
      "Respect views that differ from your own.",
      "Share knowledge through talks, writing or mentoring."]),
    ("Capricorn on the cusp of the 9th house ties a worldview to tradition and authority. This person trusts "
     "knowledge tested over centuries.",
     ["They choose an education that brings status and a profession.",
      "They travel for business more often than for leisure.",
      "They study for a long time and become a teacher to others late."],
     ["Travel without a specific purpose, too.",
      "Allow yourself to question authorities.",
      "Set learning goals several years ahead."]),
    ("Aquarius on the cusp of the 9th house makes a person's worldview their own invention. They assemble their "
     "convictions from many sources.",
     ["They learn online and in communities of like-minded people.",
      "They travel by unusual routes.",
      "They may change their views abruptly after a new discovery."],
     ["Find kindred spirits to discuss ideas with.",
      "Test new theories against the facts.",
      "Share knowledge openly."]),
    ("Pisces on the cusp of the 9th house makes the search for meaning a path of compassion. This person senses "
     "the truth with the heart before they can explain it.",
     ["They travel to the sea, to holy places or wherever it's quiet.",
      "They may be drawn to several teachings at once.",
      "They trust teachers easily and are sometimes disappointed."],
     ["Judge teachers by their actions.",
      "Write down ideas and hunches that come suddenly.",
      "Choose trips that restore you."]),
])

HS[10] = _hs([
    ("Aries on the cusp of the 10th house makes the career a field of action. This person gets noticed when they "
     "start something or come to the rescue.",
     ["They change jobs quickly once they get bored.",
      "They react sharply to unfairness from a boss.",
      "They readily take on new directions and projects."],
     ["Choose work with a challenge and quick results.",
      "Keep your word to your manager, even when you're itching to argue.",
      "Build a reputation steadily, not only in bursts."]),
    ("Taurus on the cusp of the 10th house ties a calling to tangible results. This person wants to see what "
     "they've made.",
     ["They choose professions linked to finance, beauty, food or the land.",
      "They stay in one job for a long time.",
      "They're rarely in a hurry for promotion."],
     ["Develop the skill you're known for.",
      "Try a new direction when the old one no longer brings joy.",
      "Insist on fair pay for your work."]),
    ("Gemini on the cusp of the 10th house makes a person's reputation depend on what people say about them. "
     "They're known as someone who knows everything and can explain it.",
     ["They often change positions or career direction.",
      "They work with writing, media, sales or teaching.",
      "They easily build connections with management."],
     ["Have one main professional subject.",
      "Keep a portfolio or a professional page.",
      "Stay out of gossip at work."]),
    ("Cancer on the cusp of the 10th house ties a public role to family. This person brings into their career "
     "what they learned at home.",
     ["They may carry on their parents' or family's business.",
      "They treat their team as their own people.",
      "They're vulnerable to criticism from a boss."],
     ["Separate the assessment of your work from the assessment of yourself.",
      "Choose work where care is valued.",
      "Build a reputation rather than only pleasing managers."]),
    ("Leo on the cusp of the 10th house makes reputation a matter of honor. This person wants their name to "
     "stand for quality.",
     ["They choose a profession where they can be in the public eye: the stage, management, teaching.",
      "They find it hard to work under a boss they don't respect.",
      "They give themselves wholly to their work and expect to be valued accordingly."],
     ["See your colleagues' contributions and say so.",
      "Choose projects you can be proud of.",
      "Take criticism as information."]),
    ("Virgo on the cusp of the 10th house makes reputation a matter of everyday work. This person is respected "
     "for a precision others can rely on.",
     ["They choose professions linked to health, analysis, editing or service.",
      "They often become an indispensable assistant or specialist.",
      "For a long time they don't consider themselves ready for a management position."],
     ["Put yourself forward for promotion without waiting to feel perfectly ready.",
      "Hand details over to others so you can see the whole.",
      "Notice your own professional achievements and name them out loud."]),
    ("Libra on the cusp of the 10th house ties reputation to tact and taste. This person is known as pleasant and "
     "fair.",
     ["They choose professions in art, design, law or negotiation.",
      "They know how to win over managers and clients.",
      "They hesitate when an unpopular decision has to be made."],
     ["Make professional decisions even when someone will be unhappy with them.",
      "Treat your style and appearance as part of your profession.",
      "Look for mentors and partners."]),
    ("Scorpio on the cusp of the 10th house makes a person a career strategist. They don't show all their cards "
     "and move toward the goal persistently.",
     ["They may work in medicine, finance, psychology or investigation.",
      "They prepare silently for a long time, then make a sudden move.",
      "They keep their professional plans secret."],
     ["Build trust with colleagues through openness.",
      "Choose work that calls for depth.",
      "Let go of a position once it has run its course."]),
    ("Sagittarius on the cusp of the 10th house turns a calling into a mission. This person wants their work to "
     "change something in the world.",
     ["They choose a profession where they can teach or champion an idea.",
      "They set ambitious goals and sometimes overrate what they can do.",
      "They highly value freedom at work."],
     ["Break big goals down into real steps.",
      "Look for a manager who respects your independence.",
      "Describe your goal in simple words."]),
    ("Capricorn on the cusp of the 10th house gives career and reputation patience and a view measured in years. "
     "This person's calling is built step by step, and their reputation rests on what's been done, not on "
     "promises.",
     ["They think about a profession early and choose a path where the rungs of the ladder are visible.",
      "People often expect responsibility from them even before they're given a position.",
      "They trust authority earned through experience and want to be judged by results themselves."],
     ["Set goals several years ahead and break them into stages.",
      "Celebrate each stage completed, not only the summit.",
      "Ask yourself now and then whether this is still your goal or merely a duty."]),
    ("Aquarius on the cusp of the 10th house ties a calling to benefiting the community. It matters to this "
     "person that their work serves people, not just the boss.",
     ["They work in technology, science or civic organizations.",
      "They're reluctant to submit to hierarchy.",
      "They may change professions several times in their life."],
     ["Look for work with a team of like-minded people.",
      "Explain your ideas in language managers understand.",
      "Keep a stable base while you try new things."]),
    ("Pisces on the cusp of the 10th house blurs a person's public image. Others often see in them what they want "
     "to see.",
     ["They take a long time to find their profession.",
      "They may work in film, music, medicine or charity.",
      "They're easily swayed by other people's expectations about their career."],
     ["Write down what success means to you.",
      "Have a professional mentor.",
      "Agree clearly on the terms of your work."]),
])

HS[11] = _hs([
    ("Aries on the cusp of the 11th house makes a person the instigator among friends. They're the first to "
     "suggest a plan.",
     ["They make friends quickly through sport and shared projects.",
      "They may fall out with a friend and make up the next day.",
      "They set bold goals for the future."],
     ["Give friends the right to make their own decisions.",
      "Write down your dreams and the first step toward each.",
      "Look for a team for big plans."]),
    ("Taurus on the cusp of the 11th house ties friendship to shared pleasures. This person bonds with friends "
     "over food, nature and music.",
     ["They invite friends over for dinner or out to the countryside.",
      "They dream of concrete things: a house, land, prosperity.",
      "They take a long time to let new people into their circle."],
     ["Open up to new acquaintances at least once a season.",
      "Turn a dream into a plan with an amount and a date.",
      "Keep old friendships alive with regular get-togethers."]),
    ("Gemini on the cusp of the 11th house makes friendship an exchange of news and ideas. This person knows who "
     "can do what and connects people.",
     ["They're in lots of chats and groups.",
      "They introduce their friends to each other.",
      "They have several dreams and change them over time."],
     ["Set aside time for deep conversations with close friends.",
      "Pick one dream to make real this year.",
      "Use your connections to help others."]),
    ("Cancer on the cusp of the 11th house ties the future to the safety of loved ones. This person dreams of "
     "peace for those they love.",
     ["They remember friends' birthdays and congratulate every one.",
      "It's hard for them when an old circle of friends drifts apart.",
      "They dream of a home of their own and a quiet life."],
     ["Let friends take care of you, too.",
      "Set goals about yourself, not only about the family.",
      "Look for a community where you feel you belong."]),
    ("Leo on the cusp of the 11th house ties dreams to creativity. This person wants to achieve something to be "
     "proud of.",
     ["They organize celebrations and parties for friends.",
      "They're friends with creative, high-profile people.",
      "They take offense when friends don't notice their efforts."],
     ["Celebrate friends' successes as you would your own.",
      "Have a creative dream and take a step toward it every month.",
      "Look for a community where you can perform or show your work."]),
    ("Virgo on the cusp of the 11th house makes the future a matter of planning. This person dreams "
     "realistically.",
     ["They keep a list of goals for the year and check it.",
      "They often volunteer or help organizations.",
      "They're critical of friends, even while helping them."],
     ["Dream without a plan sometimes — at least a little.",
      "Accept friends with their flaws.",
      "Find a community where your help is valued."]),
    ("Libra on the cusp of the 11th house ties dreams to partnership. This person wants to build the future "
     "together with someone.",
     ["They're friends with people of art and taste.",
      "They reconcile friends who have fallen out.",
      "They rarely join a new community alone — they bring a friend along."],
     ["Have a dream that belongs to you alone.",
      "Don't take on the peacemaker's role in every quarrel.",
      "Look for communities that bring art lovers together."]),
    ("Scorpio on the cusp of the 11th house makes a person's dreams secret and powerful. They keep quiet about "
     "what matters most until they've achieved it.",
     ["They may have friends bound together by a shared hard experience.",
      "They sense which friends aren't sincere.",
      "They may break off a friendship abruptly after a betrayal."],
     ["Share your dreams with at least one friend.",
      "Give friends a second chance if the mistake isn't serious.",
      "Look for a support group when things are hard."]),
    ("Sagittarius on the cusp of the 11th house makes a person's dreams big and bright. They believe the future "
     "will be better.",
     ["They dream of travel, study or living abroad.",
      "They introduce friends to new ideas and books.",
      "They easily make promises to friends that are hard to keep."],
     ["Reality-check your dreams: what would it take to make them come true?",
      "Keep your promises to friends.",
      "Look for communities that bring together people from different countries."]),
    ("Capricorn on the cusp of the 11th house turns a person's dreams into goals with a plan. They dream of what "
     "can be built.",
     ["They set goals five and ten years ahead.",
      "They often belong to professional communities and associations.",
      "They rarely ask friends for help."],
     ["Spend time with friends with no useful purpose, too.",
      "Break big goals into steps and celebrate each one.",
      "Share difficulties with friends, not just successes."]),
    ("Aquarius on the cusp of the 11th house puts friendship and communities at the heart of plans for the "
     "future. This person dreams of a world where everyone is equal and free.",
     ["They may organize a community or a civic initiative.",
      "They're friends with people of all ages and backgrounds.",
      "They find it easier to talk to a group than one-on-one."],
     ["Have a few close friends, not only a wide circle.",
      "Turn ideals into concrete action.",
      "Accept that not everyone shares your views."]),
    ("Pisces on the cusp of the 11th house makes a person's dreams bright and a little otherworldly. They dream "
     "of the world becoming kinder.",
     ["They're often friends with people who need support.",
      "They may belong to charitable or spiritual communities.",
      "They hold on to a dream for a long time, even after it has changed."],
     ["Check whether the dream is still yours.",
      "Set limits on helping friends.",
      "Choose communities where you're supported, too."]),
])

HS[12] = _hs([
    ("Aries on the cusp of the 12th house ties a person's inner world to hidden courage. Strength appears "
     "precisely when no one is watching.",
     ["They act decisively in a crisis, though they're reserved on ordinary days.",
      "They can get angrier with themselves than with others.",
      "They help others quietly, without fanfare."],
     ["Say your own wishes out loud.",
      "Notice when anger is turned inward.",
      "Write down what makes you angry, to understand the cause."]),
    ("Taurus on the cusp of the 12th house ties what's hidden to material things. This person may conceal "
     "anxiety about money or property.",
     ["They have savings few people know about.",
      "They find comfort in music, singing or gardening.",
      "They find it hard to let go of things, even ones they don't need."],
     ["Talk about financial fears with someone you trust.",
      "Have calming physical practices: massage, a warm bath.",
      "Sort through belongings gradually."]),
    ("Gemini on the cusp of the 12th house makes a person's inner dialogue lively. They talk to themselves more "
     "often than to others.",
     ["They lie awake for a long time because their thoughts won't stop.",
      "They may have dreams full of conversations and journeys.",
      "They find it easier to write about feelings than to talk about them."],
     ["Read a paper book before bed instead of the news feed.",
      "Go for walks without the phone.",
      "Talk to a therapist about what's hard to say to loved ones."]),
    ("Cancer on the cusp of the 12th house makes a person a quiet caretaker. They look after others almost "
     "invisibly.",
     ["They hide their own vulnerability behind caring for others.",
      "They may spend a lot of time dreaming about the past.",
      "They cry alone and keep it together in front of people."],
     ["Share feelings with someone you trust.",
      "Have a resting ritual at home.",
      "Notice when memories get in the way of living today."]),
    ("Leo on the cusp of the 12th house ties the inner world to hidden generosity. This person is generous where "
     "no one says thank you.",
     ["They help anonymously and don't tell anyone.",
      "They're shy about showing what they're genuinely good at.",
      "They find joy in solitary pursuits: reading, drawing, music."],
     ["Show your creative work to at least one person.",
      "Praise yourself for what you've done, even when no one saw.",
      "Rest in places with plenty of light and warmth."]),
    ("Virgo on the cusp of the 12th house makes a person a quiet helper. They serve others without fanfare.",
     ["They work in, or help out at, hospitals, shelters or other closed institutions.",
      "They criticize themselves silently more than they criticize others out loud.",
      "They may not notice when they're wearing themselves out."],
     ["Notice the inner critic and answer it more gently.",
      "Have a schedule for rest, not only for work.",
      "Choose a way of serving that doesn't take all your strength."]),
    ("Libra on the cusp of the 12th house ties what's hidden to relationships. This person may have secret "
     "attachments or unresolved conflicts.",
     ["They avoid open arguments and live them through inside.",
      "They sometimes give more in relationships than they show.",
      "They dream of the perfect relationship."],
     ["Voice dissatisfaction in good time.",
      "Deal with unresolved conflicts instead of putting them off.",
      "Have a source of calm of your own outside relationships."]),
    ("Scorpio on the cusp of the 12th house makes what's hidden a source of strength. This person feels deeply "
     "about the things they keep quiet about.",
     ["They carry grudges and secrets inside for a long time.",
      "They sense danger before others do.",
      "They may have dreams that mirror their inner changes."],
     ["Let go of old grudges through writing or conversation.",
      "Trust the sense of danger, but check it.",
      "Have a place where you can be alone."]),
    ("Sagittarius on the cusp of the 12th house gives an inner optimism. Even in hard times this person finds "
     "hope.",
     ["They travel to be alone and think.",
      "They feel as if something greater is watching over them.",
      "They may hold beliefs they tell few people about."],
     ["Share your views with people you trust.",
      "Have a practice that gives meaning: reading, reflection, nature.",
      "Don't rely on hope where decisions are needed."]),
    ("Capricorn on the cusp of the 12th house ties the inner world to the stern voice of duty. This person is "
     "harder on themselves than they show.",
     ["They work on themselves alone, without witnesses.",
      "They may carry an old sense of guilt.",
      "They help institutions and people quietly and for the long haul."],
     ["Forgive yourself for mistakes.",
      "Ask for help when the load is heavy.",
      "Have time with no obligations at all."]),
    ("Aquarius on the cusp of the 12th house makes a person a quiet rebel. They disagree inwardly but rarely "
     "show it.",
     ["They have ideas they don't share until they're ready.",
      "They may help communities anonymously.",
      "They feel a little apart even among friends."],
     ["Share ideas with like-minded people.",
      "Have a community where you can be yourself.",
      "Voice disagreement when it matters."]),
    ("Pisces on the cusp of the 12th house makes dreams, sleep and silence very important. This person easily "
     "turns inward.",
     ["They have vivid dreams and sometimes remember them for years.",
      "They may work where people who suffer are helped.",
      "They need a lot of sleep and quiet."],
     ["Set limits on helping others.",
      "Have a creative practice for the images that come from within.",
      "Come back to the body: walking, water, breathing."]),
])
