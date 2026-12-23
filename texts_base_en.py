"""«Chart foundations» in English (stage 4 of the English version, part 2, 21.12.2026).

The English counterpart of texts_base, texts_base_art, texts_detail and the parts of texts_figures and texts_core
that «Основа карти» uses. Written for an English reader, not translated word for word; the meaning of every text is
the same as in Ukrainian, so both languages say the same thing about the same chart. Keys are the same as in the
Ukrainian tables (signs «Ari», planets «sun», points «Sun», elements «вогонь», modalities «кардинальний»), so en_base
can look them up with the data chart_base works with.
"""

TITLE = "Chart foundations"
INTRO = ("What stands out first: the strongest accents of your chart, from the most important down. Each point is "
         "drawn from where the planets stand, and each comes with an image to help you feel it. Read slowly and "
         "notice what rings true for you.")
STEPS_TITLE = "What helps:"
IMAGE = "Image"

COUNT_WORDS = {2: "two", 3: "three", 4: "four", 5: "five", 6: "six", 7: "seven", 8: "eight", 9: "nine", 10: "ten"}

# --- names -------------------------------------------------------------------------------------------------------
POINT = {"Sun": "the Sun", "Moon": "the Moon", "Mercury": "Mercury", "Venus": "Venus", "Mars": "Mars",
         "Jupiter": "Jupiter", "Saturn": "Saturn", "Uranus": "Uranus", "Neptune": "Neptune", "Pluto": "Pluto",
         "Ascendant": "the Ascendant", "Medium_Coeli": "the MC"}
ARCHETYPE = {"sun": "the Sovereign", "moon": "the Guardian", "mercury": "the Messenger", "venus": "the Artist",
             "mars": "the Warrior", "jupiter": "the Sage", "saturn": "the Architect", "uranus": "the Inventor",
             "neptune": "the Dreamer", "pluto": "the Alchemist"}
ELEMENT = {"вогонь": "fire", "земля": "earth", "повітря": "air", "вода": "water"}
MODALITY = {"кардинальний": "cardinal", "фіксований": "fixed", "мутабельний": "mutable"}

# «Mars (energy, action and courage)»
PLANET_CORE = {
    "sun": "will, self-expression and vitality",
    "moon": "feelings, needs and sensitivity",
    "mercury": "the mind, language and the exchange of ideas",
    "venus": "love, beauty and values",
    "mars": "energy, action and courage",
    "jupiter": "growth, faith and expansion",
    "saturn": "responsibility, structure and endurance",
    "uranus": "freedom, renewal and the unexpected",
    "neptune": "imagination, compassion and inspiration",
    "pluto": "deep power, the will to change and influence",
}

# «Mars in Capricorn acts {style}», «the helm steers you {style}»
SIGN_STYLE = {
    "Ari": "boldly and directly, like a first step into something new",
    "Tau": "calmly and physically, through steadiness and the feel of solid ground underfoot",
    "Gem": "lightly and curiously, through words, questions and swapping ideas",
    "Can": "gently and protectively, through care and the need to feel safe",
    "Leo": "generously and from the heart, through creativity and the wish to be fully yourself",
    "Vir": "attentively and conscientiously, through useful work and an eye for detail",
    "Lib": "tactfully and with an eye on others, through the search for balance and beauty",
    "Sco": "deeply and with focus, needing to get to the very heart of things",
    "Sag": "openly and hopefully, through the search for meaning and the freedom to roam",
    "Cap": "with measure and stamina, through patient building for the long term",
    "Aqu": "independently and originally, with an eye on a shared future",
    "Pis": "subtly and imaginatively, through compassion, fantasy and a sense of oneness",
}
ACTS_IN_SIGN = "{name} {loc} acts {style}."

# «you invest in {HOUSE_AREA}»
HOUSE_AREA = {
    1: "yourself, your appearance and the way you start things",
    2: "money, possessions and your sense of your own worth",
    3: "conversations, learning, short trips, brothers and sisters",
    4: "home, family and roots",
    5: "creativity, falling in love, children and pleasure",
    6: "daily work, health and good habits",
    7: "partnership, marriage and close one-to-one relationships",
    8: "deep change, shared resources and intimacy",
    9: "your worldview, study, travel and the search for meaning",
    10: "your calling, career and place in the world",
    11: "friends, kindred spirits and dreams of the future",
    12: "quiet, your inner world and spiritual life",
}
# «the 7th house (partnership, marriage and one-to-one relationships)»
HOUSE_TOPIC = {
    1: "personality, appearance and new beginnings",
    2: "money, possessions and self-worth",
    3: "communication, learning, short trips, brothers and sisters",
    4: "home, family and roots",
    5: "creativity, romance, children and pleasure",
    6: "daily work, health and habits",
    7: "partnership, marriage and one-to-one relationships",
    8: "deep change, shared resources and intimacy",
    9: "worldview, study, travel and the search for meaning",
    10: "calling, career and place in the world",
    11: "friends, kindred spirits and dreams of the future",
    12: "quiet, the inner world and spiritual life",
}
# «Most of what happens to you happens {HOUSE_SCENE}»
HOUSE_SCENE = {
    1: "in the way you present yourself and start new things",
    2: "around money, possessions and self-esteem",
    3: "in conversations, studies and short trips",
    4: "at home, with your family",
    5: "in creative work, in love, with children and in your free time",
    6: "in your daily work, your routine and the care you take of your health",
    7: "in your relationship with a partner, in marriage or with business partners",
    8: "in intimacy, shared money and times of crisis",
    9: "in study, travel and the search for meaning",
    10: "at work, in your career and wherever you're judged in public",
    11: "among friends, in teams and communities",
    12: "on your own, in quiet and in inner work",
}

# --- stelliums ---------------------------------------------------------------------------------------------------
STELLIUM_TITLE = "Stellium {loc}"
STELLIUM_TITLE_HOUSE = "Stellium {loc} and in the {h} house"
STELLIUM_HOUSE_TITLE = "Stellium in the {h} house"
STELLIUM_LEAD = ("{count} planets have gathered in one sign, {loc}: {names}. When this many planets stand together, "
                 "the themes of the sign sound especially loud in your life, as if the whole chart speaks one "
                 "language.")
STELLIUM_GIFTS = "Each of these planets adds its own shade: {gifts}."
STELLIUM_LIFE_LINE = "In everyday life it looks like this: {life}."
STELLIUM_IN_HOUSE = "All of them are in the {h} house, so {text}"
STELLIUM_BALANCE_LINE = ("The other side of such a concentration is lopsidedness. Balance comes from the "
                         "opposite sign, {opp}: the ability to {balance}.")
STELLIUM_HOUSE_LEAD = ("{count} planets have gathered in one house, the {h}: {names}. A house is an area of life, "
                       "and when it holds this many planets, most of your strength flows there: {text}")
STELLIUM_HOUSE_SCENE = "Most of your events and decisions happen {scene}."
STELLIUM_HOUSE_BALANCE = ("So as not to live by this area alone, consciously give time to the opposite one, the {h} "
                          "house ({topic}): it balances the stellium and keeps it from wearing you out.")
STEP_STELLIUM = "Stellium {loc}"
STEP_STELLIUM_HOUSE = "Stellium in the {h} house"
STEP_STELLIUM_HOUSE_TEXT = "put this strength {apply}."
STEP_OPPOSITE_SIGN = "The quality of the opposite sign, {opp}"
STEP_OPPOSITE_SIGN_TEXT = "learn to {balance}."
STEP_OPPOSITE_HOUSE = "The opposite house, the {h}"
STEP_OPPOSITE_HOUSE_TEXT = "every week, give some time to this area too: {topic}."
STEP_STELLIUM_BOTH = "Stellium {loc} and the quality of the opposite sign, {opp}"

STELLIUM_SIGN = {
    "Ari": ("With several planets in Aries, it comes naturally to you to catch fire first, act fast and open up new "
            "paths. This courage is your resource. It helps to notice what keeps you going to the end once the "
            "first spark fades.",
            "A match that flares at a single touch."),
    "Tau": ("A stellium in Taurus gives great steadiness: you build without hurry but to last, and you value what "
            "you can touch — your body, nature, comfort, beauty. Relying on your own pace is your strength, and "
            "change comes easier when something nearby stays the same.",
            "An oak that grows slowly but outlives the storms."),
    "Gem": ("A stellium in Gemini makes curiosity and the mind your main tool: you need new ideas, conversations and "
            "people, you learn easily and bring different things together. It helps to have a few subjects you "
            "keep coming back to: then breadth turns into depth.",
            "A crossroads always busy with traffic, news and new encounters."),
    "Can": ("A stellium in Cancer puts feelings, family and safety at the centre: you feel deeply and look after "
            "your own. Your care is a gift, and it needs to be returned: let yourself be someone who is cared for "
            "too.",
            "A shell that keeps a pearl inside."),
    "Leo": ("A stellium in Leo brings warmth and creative fire: you need to show yourself, create and give yourself "
            "to things wholeheartedly. Your strength is greatest when you act out of joy rather than for applause.",
            "A sun on stage that warms the whole hall."),
    "Vir": ("A stellium in Virgo makes you a master of detail: you notice what could be improved and you value "
            "usefulness and quality. It helps to turn that careful eye not only to what's wrong but also to what "
            "has already worked out.",
            "A workshop where every tool is in its place."),
    "Lib": ("A stellium in Libra puts relationships and harmony at the centre: you see both sides and know how to "
            "build bridges. Balance becomes real when there's room in it for your own voice as well.",
            "A bridge joining two banks."),
    "Sco": ("A stellium in Scorpio gives depth and intensity: you live at full strength, look for the essence of "
            "things and know how to come back to life. This power serves you best where there is trust and where "
            "you don't have to keep everything under control.",
            "A deep well with clear water at the bottom."),
    "Sag": ("A stellium in Sagittarius calls you towards far horizons: you need freedom, meaning, travel and "
            "learning, and you know how to inspire others. It helps to see meaning not only in the distant goal but "
            "in today's step as well.",
            "An arrow shot into the sky."),
    "Cap": ("A stellium in Capricorn makes you a builder: you set distant goals and walk towards them patiently. It "
            "helps to remember that you're valuable for more than your results, and that rest is part of the way "
            "to the top too.",
            "A mountain climbed step by step."),
    "Aqu": ("A stellium in Aquarius gives an independent, inventive mind: you're drawn to the future, to ideas and "
            "to communities of like-minded people. Being different is a gift, and warmth with the people close to "
            "you keeps you from feeling on the outside.",
            "A network of stars: each shines on its own, but together they draw a pattern."),
    "Pis": ("A stellium in Pisces fills the personality with imagination and compassion: you sense the world finely "
            "and slip easily into art or service. Boundaries that protect your sensitivity keep this gift from "
            "draining you.",
            "An ocean that reflects the sky."),
}
STELLIUM_HOUSE = {
    1: "most of your energy goes into your own path and self-expression; it helps to let yourself be seen, boldly.",
    2: "most of your energy goes into resources and a sense of your own worth; the stability you create becomes "
       "your footing.",
    3: "most of your energy goes into learning, conversation and the people around you; talk and knowledge feed "
       "you.",
    4: "most of your energy goes into home, family and roots; your inner world and the people close to you are "
       "your main support.",
    5: "most of your energy goes into creativity, love and the joy of living; play and inspiration aren't a "
       "luxury for you but a need.",
    6: "most of your energy goes into work, service and looking after your health; a good daily rhythm helps you "
       "feel collected and calm.",
    7: "most of your energy goes into relationships and partnership; through other people you learn a great deal "
       "about yourself.",
    8: "most of your energy goes into deep change and intimacy: trust, shared money and resources, psychology, "
       "everything hidden beneath the surface; crises that frighten other people often become your moments of "
       "greatest clarity.",
    9: "most of your energy goes into the search for meaning, study and travel; a broad view of the world gives "
       "you strength.",
    10: "most of your energy goes into your calling and your place in the world; achievements fulfil you when they "
        "match your values.",
    11: "most of your energy goes into friendship, communities and dreams of the future; you flourish among "
        "kindred spirits.",
    12: "most of your energy goes into your inner world, quiet and spiritual life; time alone isn't an escape for "
        "you but a way to recover.",
}
STELLIUM_HOUSE_IMAGE = "A hearth where most of your strength gathers."
# «Each of these planets adds its own shade: the Sun — will and the wish to show yourself, …»
PLANET_GIFT = {
    "sun": "will and the wish to show yourself", "moon": "feelings and the need for comfort",
    "mercury": "thoughts and words", "venus": "taste and love", "mars": "energy and drive",
    "jupiter": "faith and breadth", "saturn": "endurance and seriousness",
    "uranus": "fresh ideas and a spirit of freedom", "neptune": "imagination and sensitivity",
    "pluto": "depth and the power to change",
}
STELLIUM_LIFE = {
    "Ari": "you're the first to take on something new, you get fired up easily and hate waiting, and dull routine "
           "wears you out faster than hard work",
    "Tau": "you don't like being rushed, you take a long time to choose but then choose for good; physical "
           "comfort directly affects your mood, and a financial cushion gives you peace of mind",
    "Gem": "you have several things and conversations on the go at once, you pick up new things quickly and find "
           "common ground easily, and without fresh information you soon get bored",
    "Can": "you sense people's mood the moment you walk in, you remember the small things that matter to the "
           "people you love, and without a cosy home you feel exposed",
    "Leo": "it matters to you that your work is seen and valued, you're genuinely glad about other people's "
           "successes, and you can turn an ordinary day into a celebration",
    "Vir": "you spot mistakes and inaccuracies before anyone else, you love it when everything runs like "
           "clockwork, and you feel good when you're useful",
    "Lib": "it's hard for you to make decisions on your own, you feel unfairness and rudeness almost physically, "
           "and quarrels stay with you for a long time",
    "Sco": "you either trust completely or not at all, you sense hidden motives and can't stand shallow "
           "relationships",
    "Sag": "you're quick to set off on a trip or a new course of study, you need a big goal, and routine without "
           "meaning puts your fire out",
    "Cap": "you plan ahead, take on responsibility even when no one asks you to, and rest best once the work is "
           "done",
    "Aqu": "you have your own opinion on almost everything, you get on easily with very different people, but you "
           "value your space and don't like being pressured",
    "Pis": "you soak up the mood around you like a sponge, you empathise and create easily, and noise and rush "
           "tire you quickly",
}
# «Balance comes from the opposite sign, Sagittarius: the ability to {STELLIUM_BALANCE}.» / «learn to …»
STELLIUM_BALANCE = {
    "Ari": "stop and ask what others think, and reach an agreement before rushing ahead",
    "Tau": "sometimes let go of the familiar and allow change to touch what seems unchangeable",
    "Gem": "choose a few subjects to go deep into and ask yourself why you need this information",
    "Can": "set goals of your own beyond the family and allow yourself to be not only caring but demanding too",
    "Leo": "see yourself as part of a team and enjoy a shared success as much as your own",
    "Vir": "trust the process when not everything is under control, and let things be imperfect",
    "Lib": "be the first to say “I want” and not wait until everyone agrees",
    "Sco": "lean on simple physical pleasures and let life be calm without drama",
    "Sag": "check big ideas against the facts and listen to views that differ from yours",
    "Cap": "rest without guilt and show the people close to you your softer side",
    "Aqu": "allow yourself to be the centre of attention and show your feelings warmly, not just your thoughts",
    "Pis": "give your dreams a concrete shape: a schedule, a list, a first small step",
}
STELLIUM_STEP = {
    "Ari": "catch fire first, but each time agree with yourself on who will finish the job once the spark has gone.",
    "Tau": "protect your own pace and build for the long term: one stable project will give you more than ten "
           "you've started.",
    "Gem": "pick two or three subjects to go deep into, and let yourself simply be curious about the rest.",
    "Can": "arrange your home and your circle so that they fill you up, not just take your strength.",
    "Leo": "have something to do where your creativity is visible, and don't wait for permission to shine.",
    "Vir": "take things to “good enough” rather than to perfect, and celebrate what you've already done.",
    "Lib": "before looking for a compromise, put into words what you yourself want.",
    "Sco": "choose a few people and pursuits to give yourself to completely, and honestly let go of what has run "
           "its course.",
    "Sag": "keep one big goal and take a small step towards it every day.",
    "Cap": "when you plan the peaks, plan the rest stops too: rest is part of the way.",
    "Aqu": "find a community or a project where your unusual ideas are needed.",
    "Pis": "leave a little time every day for quiet and creative work, so you can tell your own feelings from "
           "other people's.",
}
# Signs where the stellium's advice and the opposite sign's advice say the same thing: one shared piece of advice.
STELLIUM_BOTH = {
    "Gem": "both point to the same advice: pick two or three subjects to go deep into, let yourself simply be "
           "curious about the rest, and each time ask yourself why you need the new information.",
    "Vir": "both point to the same advice: take things to “good enough” rather than to perfect, trust the process "
           "when not everything is under control, and celebrate what you've already done.",
    "Lib": "both point to the same advice: before looking for a compromise, be the first to say “I want” — put into "
           "words what you yourself want, and don't wait until everyone agrees.",
    "Cap": "both point to the same advice: when you plan the peaks, plan the rest stops too, rest without guilt, "
           "and show the people close to you your softer side.",
}

# --- angles ------------------------------------------------------------------------------------------------------
# angle -> (where, short form for titles and step labels, what it means for a planet nearby)
ANGLE_TEXT = {
    "Ascendant": ("on the Ascendant", "on the Ascendant",
                  "These qualities show in your appearance, your manner and the first impression you make: people "
                  "notice them straight away."),
    "Descendant": ("on the Descendant", "on the Descendant",
                   "These qualities often come to you through partners and the people close to you: what you meet "
                   "in others tells you something about yourself too."),
    "Medium_Coeli": ("on the MC, the top of the chart", "on the MC",
                     "These qualities are tied to your calling and your place in the world: they want to show in "
                     "work that other people can see."),
    "Imum_Coeli": ("on the IC, the base of the chart", "on the IC",
                   "These qualities live in your roots, your family and your inner world: this is the depth you "
                   "draw your strength from."),
}
ANGLE_LEAD = ("{name} ({core}) stands {where} ({near}{orb}° from it). A planet near an angle sounds "
              "loudest in a chart, like a voice from the front of the stage rather than from the wings.")
ANGLE_NEAR = {True: "just ", False: ""}
ANGLE_IMAGE = {
    "Ascendant": "A shop window: everything in it can be seen from the street.",
    "Descendant": "A mirror: you see yourself through other people.",
    "Medium_Coeli": "A spotlight over the stage: whatever is under it, everyone can see.",
    "Imum_Coeli": "The roots of a tree: unseen, but holding up the whole crown.",
}
ANGLE_USE = {
    "Ascendant": "at first meetings, interviews and in new places, don't hide this quality: it works for you before "
                 "you've even said a word.",
    "Descendant": "when you choose partners and associates, notice which of your own qualities you look for in "
                  "them, and develop it in yourself too.",
    "Medium_Coeli": "when you choose a job or a project, ask yourself whether there's room in it for this quality; "
                    "where it's needed, you get noticed and valued.",
    "Imum_Coeli": "arrange your home and daily life so that this quality has somewhere to live: that's how you "
                  "recover your strength best.",
}
ANGLE_PLANET = {
    "Ascendant": {
        "sun": "You radiate confidence and vitality, and people often see a leader in you. It helps to remember that "
               "you don't have to be strong all the time.",
        "moon": "Your feelings show on your face; you come across as soft, warm and sensitive to the atmosphere, so "
                "looking after your own mood is an important part of looking after yourself.",
        "mercury": "You come across as lively and curious; the first impression is of a quick, bright person who's "
                   "interesting to talk to.",
        "venus": "You're charming at first sight; beauty, taste and friendliness are your calling card.",
        "mars": "You give the impression of an energetic, direct and decisive person who isn't afraid of a "
                "challenge. Calm alongside that strength makes you even more convincing.",
        "jupiter": "You come across as open, generous and optimistic; people feel there's more room to breathe "
                   "around you.",
        "saturn": "You come across as serious and reserved, older than your years, and people trust you as someone "
                  "reliable. Over the years a lightness joins this seriousness.",
        "uranus": "You look unusual and independent; people sense that you don't fit the mould, and that's exactly "
                  "what draws them to you.",
        "neptune": "You come across as gentle, dreamy and a little mysterious; people see their own dreams in you, "
                   "so it matters that you know who you really are, not just how others imagine you.",
        "pluto": "You make a strong, magnetic impression; you're hard to overlook and hard to forget.",
    },
    "Descendant": {
        "sun": "You're drawn to bright, confident partners; through relationships you discover your own strength.",
        "moon": "You need caring, emotionally close relationships; a partner becomes home for you.",
        "mercury": "You need a partner you can talk to; your relationships rest on conversation and shared ideas.",
        "venus": "Relationships are a source of joy and harmony for you; you attract friendly, beautiful people.",
        "mars": "You're drawn to strong, assertive partners; there's a spark in your relationships, and arguments "
                "can help you understand each other better.",
        "jupiter": "Partnerships widen your world; you're lucky with people who support you and teach you.",
        "saturn": "You take relationships seriously; partnership may come later, but it becomes a reliable "
                  "support.",
        "uranus": "You need freedom in relationships; partners may be unusual and connections unexpected.",
        "neptune": "You tend to idealise partners; relationships can be spiritually deep when there's clarity in "
                   "them.",
        "pluto": "Relationships change you deeply; you're drawn to strong personalities, and you're happiest where "
                 "power is shared equally.",
    },
    "Medium_Coeli": {
        "sun": "You were born to be seen; your calling and career are the main stage for your self-expression.",
        "moon": "Your calling is linked to people, care or the public, and society feels you're one of its own.",
        "mercury": "Your profession is linked to words, knowledge, communication or trade.",
        "venus": "Your calling is linked to beauty, art, diplomacy or working with people.",
        "mars": "You're ambitious and driven in your career; you need work where you can lead and achieve.",
        "jupiter": "You're lucky in your career; you can earn authority, teach, lead or inspire.",
        "saturn": "You build your career slowly and steadily, and over the years you earn real authority.",
        "uranus": "Your career is unconventional: you need a profession where you can innovate and change the "
                  "rules.",
        "neptune": "You're drawn to a creative, spiritual or helping calling; the path to it can be a long search, "
                   "and that's fine.",
        "pluto": "You seek influence and are capable of deep change in your field.",
    },
    "Imum_Coeli": {
        "sun": "Your strength is centred at home and in your inner world; family and roots are the heart of your "
               "life.",
        "moon": "Home and family are sacred to you; deep emotional roots feed your whole life.",
        "mercury": "Your home is full of books, conversation and movement; you think a lot about family and the "
                   "past.",
        "venus": "You create a beautiful, cosy home; family is a source of harmony and joy.",
        "mars": "A lot of energy goes into family, making a home and protecting your own; things can get heated at "
                "home, but they're alive.",
        "jupiter": "Your home is spacious and welcoming; family gives you faith and support.",
        "saturn": "Perhaps already in childhood you had to grow up early and take on responsibility. Over the years "
                  "this early seriousness can become an inner support that you rely on and give to others. Now and "
                  "then it's worth giving yourself the warmth that may have been missing back then.",
        "uranus": "Your home life is changeable and unusual; you need freedom even in your own home.",
        "neptune": "Home is a quiet refuge for your dreams; there may be something unspoken in your family story, "
                   "and you can explore it with curiosity.",
        "pluto": "Your family story is deep and not simple; you transform your roots and grow stronger.",
    },
}

# --- the chart ruler ---------------------------------------------------------------------------------------------
RULER_TITLE = "Chart ruler: {name}"
RULER_LEAD = ("Every chart has a helm — the planet that rules the sign on the Ascendant. Your Ascendant is {loc}, so "
              "the helm is held by {name}. {Name} is {ploc}, in your {h} house, so {house_text}")
RULER_STYLE = "In other words, the helm steers you {style}."
RULER_OWN_OUTER = "The planet is in the sign it rules itself, so its strength shows here with particular clarity."
RULER_TRAD = ("{sign} also has an older, traditional ruler — {trad}. In your chart it is {loc}, in the {h} house, so "
              "part of your energy also goes into {area}.")
RULER_IMAGE = "The helm of your ship is held by {archetype} ({planet})."
RULER_STEP_RETURN = "When you lose your bearings"
RULER_STEP_RETURN_TEXT = "come back to {text}."
STEP_IN_HOUSE = "{name} in the {h} house"
RULER_HOUSE = {
    1: "you are your own main project: it matters to develop yourself, your body and your path, and you feel best "
       "when you choose the direction yourself.",
    2: "life revolves around resources and values: what you have, what you can do and what you're worth in your "
       "own eyes.",
    3: "life revolves around knowledge, words and communication; you're a lifelong student and messenger.",
    4: "life revolves around home, family and your inner footing.",
    5: "life revolves around creativity, love and joy.",
    6: "life revolves around work, skill and being useful.",
    7: "life revolves around partnership: you open up through other people.",
    8: "life revolves around deep transformation, intimacy and shared resources.",
    9: "life revolves around the search for meaning, study and distant horizons.",
    10: "life revolves around your calling, career and achievements.",
    11: "life revolves around friends, communities and the future.",
    12: "life revolves around your inner world, spirituality and service.",
}
# «When you lose your bearings: come back to {RULER_RETURN}.»
RULER_RETURN = {
    1: "yourself — your body, your own wishes and the things you choose to start",
    2: "what you can touch — sort out your money, make something with your own hands, remind yourself what you "
       "can already do",
    3: "conversation and learning — talk to a brother, sister or friend, write your thoughts down, take a short "
       "course",
    4: "home and family — put your space in order, spend time with the people close to you, remember your roots",
    5: "creativity and joy — do something just for the pleasure of it, play, make something of your own",
    6: "your daily rhythm — sort out your sleep, movement and order in your affairs, take on a concrete useful "
       "task",
    7: "the people beside you — talk the situation over with a partner or a trusted associate and look for a "
       "solution together",
    8: "depth — look honestly at what's worth letting go of, and open up to someone close",
    9: "meaning — read, travel, talk to a teacher or mentor",
    10: "your goal — put into words what you want to achieve, and take one visible step in your work",
    11: "kindred spirits — meet up with friends or your community, remember the future you dream of",
    12: "quiet — spend time alone, rest, write down your dreams or your thoughts before sleep",
}
DIGNITY_TEXT = {
    "обитель": "The planet is in its own sign: it feels at home here, and its qualities come through easily and "
               "cleanly.",
    "екзальтація": "The planet is exalted: its best qualities seem lit up here.",
    "вигнання": "The planet is in detriment, the sign opposite its own: its qualities come through in an unusual "
                "way, and that may become your own particular manner.",
    "падіння": "The planet is in its fall: its qualities don't always come easily, so patience and kindness to "
               "yourself help here, and strength comes with experience.",
}

# --- the dominant planet -----------------------------------------------------------------------------------------
DOMINANT_TITLE = "Dominant planet: {name} ({archetype})"
DOMINANT_TITLE_ANGLE = "Dominant planet: {name} {short} ({archetype})"
DOMINANT_LEAD = ("If you listen to your chart as an orchestra, the loudest voice in it is {name} ({core}). "
                 "Here's what points to it: {why}. So {name} is the dominant planet, the lead instrument of your "
                 "chart: its melody can be heard through all the others.")
DOMINANT_LEAD_PLAIN = ("If you listen to your chart as an orchestra, the loudest voice in it is {name} ({core}): the "
                       "lead instrument of your chart, whose melody can be heard through all the others.")
DOMINANT_WHY = {
    "ruler": "it rules your chart",
    "trad": "it is the traditional ruler of your Ascendant",
    "angle": "it stands {angle} ({orb}°)",
    "own": "it is in its own sign",
    "exalted": "it is exalted",
    "own_outer": "it is in the sign it rules",
    "sun_sign": "it rules your Sun sign",
    "moon_sign": "it rules your Moon sign",
    "aspects": "it has {n} close aspect{s}",
}
DOMINANT_WHY_ANGLE = {"Ascendant": "on the Ascendant", "Descendant": "on the Descendant", "Medium_Coeli": "on the MC",
                      "Imum_Coeli": "on the IC"}
DOMINANT_LIFE_LINE = "In everyday life it shows like this: {life}."
DOMINANT_ARENA = "{acts} Its main arena is the {h} house ({topic})."
STEP_DOMINANT = "{name} as the dominant planet"
DOMINANT_TEXT = {
    "sun": ("When the Sun dominates, the personality is built around will and self-expression: it matters to be the "
            "author of your own life and to have something that is yours. Your area of growth is not depending on "
            "recognition: your light is yours even without applause.",
            "The Sun at the centre of its own system: everything else turns around it."),
    "moon": ("A dominant Moon puts feelings, the people close to you and a sense of home at the centre of life: "
             "decisions are made with the heart, and your strength lies in feeling and caring. Your area of growth "
             "is guarding your own sensitivity as carefully as you guard other people.",
             "A Moon that reflects the light: you finely mirror the atmosphere around you."),
    "mercury": ("A dominant Mercury puts the mind and words at the centre: you get to know the world through "
                "questions, conversation and information, and you're strongest where something needs explaining, "
                "connecting or agreeing on. Your area of growth is giving your mind a rest, so your thoughts don't "
                "go round and round without end.",
                "A messenger between worlds: you carry ideas from one person to another."),
    "venus": ("A dominant Venus makes love, beauty and harmony your main values: you want life to be pleasant and "
              "relationships to be warm. Your area of growth is not avoiding conflict at your own expense, because "
              "honesty serves harmony too.",
              "An artist who makes any space beautiful."),
    "mars": ("A dominant Mars gives the personality a fighting spirit: you need a goal, movement and a challenge, "
             "and your strength shows in action. Your area of growth is choosing what's worth fighting for and "
             "resting between battles.",
             "A warrior who wakes at the sound of the trumpet: you feel best on the move."),
    "jupiter": ("A dominant Jupiter makes the personality broad and optimistic: it matters to you to grow, learn and "
                "see meaning, and people are drawn to your faith that things can be better. Your area of growth is "
                "finding the right measure, so breadth doesn't turn into scattering.",
                "A wandering sage for whom the horizon is always a little further on."),
    "saturn": ("A dominant Saturn puts responsibility, patience and structure at the centre: you build your life to "
               "last, brick by brick, and over the years you become a support for others. Your area of growth is "
               "gentleness with yourself: you have the right to make mistakes and to rest.",
               "An architect raising a solid house: slowly, but for many years."),
    "uranus": ("A dominant Uranus makes the personality independent and unconventional: you need freedom, novelty "
               "and the right to do things your own way. Your area of growth is changing without destroying what "
               "you hold dear.",
               "Lightning that lights up the sky suddenly and brightly."),
    "neptune": ("A dominant Neptune fills the personality with imagination, compassion and a feel for the subtle: "
                "you sense more than you can explain. Your area of growth is clear boundaries that give your "
                "inspiration a shape.",
                "Mist over the sea: everything soft, mysterious and deep at once."),
    "pluto": ("A dominant Pluto gives the personality depth, power and the capacity for transformation: you're not "
              "content with the surface, you go through crises and come out of them changed. Your area of growth "
              "is trusting life and letting go of the need to control everything.",
              "A phoenix rising from the ashes."),
}
DOMINANT_LIFE = {
    "sun": "you feel best where you can make your own decisions and see your contribution, and you quickly fade "
           "when you have to follow someone else's rules that make no sense to you",
    "moon": "your mood noticeably affects your energy, you remember how people treated you, and you feel the "
            "atmosphere at home or at work keenly",
    "mercury": "you're always reading, writing or discussing something, you explain complicated things easily, and "
               "without new information you soon get bored",
    "venus": "it matters to you how the space around you looks, you know how to smooth over conflicts, and "
             "rudeness throws you off balance for a long time",
    "mars": "you make decisions fast, you compete even where nobody else is competing, and without movement you "
            "get irritable",
    "jupiter": "you're easily inspired by new plans, you love learning and travelling, and people come to you for "
               "advice or hope",
    "saturn": "you take on responsibility before anyone else, you don't like to rely on chance, and you're harder "
              "on yourself than on anyone",
    "uranus": "rigid frameworks feel cramped, you're the first to try new things, and unexpected turns happen in "
              "your life more often than in other people's",
    "neptune": "you sense the mood of people and places, you sink easily into music, art or daydreams, and you "
               "find it hard to say “no” to people who are struggling",
    "pluto": "small talk doesn't interest you, you sense hidden motives, and you go through crises that change you "
             "for real",
}
DOMINANT_PRACTICE = {
    "sun": "have at least one area where you're in charge (a project, a hobby, a business) and every week do "
           "something in it you can show",
    "moon": "watch your basic needs (sleep, food, warmth) as closely as your work, and have a place where you can "
            "just be yourself",
    "mercury": "write your thoughts down so they don't keep circling in your head, and take breaks with no screens "
               "and no conversation",
    "venus": "do something every day purely for pleasure, and say honestly what you want, even when it disturbs "
             "the general peace",
    "mars": "plan regular physical exercise, and choose one battle a season that's worth your strength",
    "jupiter": "check big plans against your calendar and your budget, and direct your generosity where it's "
               "really needed",
    "saturn": "plan rest as a non-negotiable task, and every week note what's already done, not just what's left",
    "uranus": "keep a zone of complete freedom for yourself, and bring in changes gradually so you don't break "
              "what you hold dear",
    "neptune": "give your imagination a regular form (creative work, a practice, service) and check the facts "
               "before important decisions",
    "pluto": "find a safe space for depth (therapy, a journal, an honest friendship) and notice where you could "
             "let go of control",
}

# --- chart shapes (Marc Edmund Jones) ------------------------------------------------------------------------------
CHART_SHAPES = {
    "bundle": ("Chart shape: Bundle", "The Bundle shape",
               "All ten planets are gathered within a third of the circle. Marc Edmund Jones, who described the "
               "shapes of charts, saw concentration in this: your powers are focused on a few themes, and there you "
               "can reach real depth. It's worth glancing into the empty areas now and then: unexpected resources "
               "may be waiting there.",
               "A ray of light gathered by a lens."),
    "bowl": ("Chart shape: Bowl", "The Bowl shape",
             "All the planets are within half of the circle, and the other half is empty. A chart like this speaks of "
             "self-sufficiency and inner fullness: you carry a bowl of experience within you. The empty half isn't "
             "a lack but a space your experience can pour into when you share it.",
             "A bowl that is filled and then offered to others."),
    "bucket": ("Chart shape: Bucket", "The Bucket shape",
               "Nine planets are gathered in one half of the circle, while {planet} stands apart, like the handle of "
               "a bucket. Through this planet your energy goes out into the world: its themes ({core}) become the "
               "lever that lifts everything else. It deserves your attention: it's your special channel.",
               "A bucket with a handle: the whole weight is lifted at one point."),
    "locomotive": ("Chart shape: Locomotive", "The Locomotive shape",
                   "The planets take up two thirds of the circle, and a third is left empty. A chart like this gives "
                   "drive and persistence: you seem to be always on the move towards a goal. The empty third is a "
                   "reminder that strength needs rest too.",
                   "A train confidently pulling its carriages."),
    "seesaw": ("Chart shape: Seesaw", "The Seesaw shape",
               "The planets form two groups facing each other. Life often unfolds between two poles, and you see "
               "both sides well. Your strength isn't in choosing one but in finding movement between them and "
               "bringing them together.",
               "A seesaw that moves only because it has two ends."),
    "splash": ("Chart shape: Splash", "The Splash shape",
               "The planets are scattered around the whole circle with no big gaps. Almost everything interests you, "
               "and you can open up in many areas. It helps to have a few main directions, so that a wealth of "
               "interests gathers your strength rather than scattering it.",
               "A starry sky with light everywhere."),
}
SHAPE_BUCKET_TITLE = "{title}, with {planet} as the handle"
SHAPE_LEAD = ("The leading planet is {planet} ({core}): it stands at the front edge of the group and pulls the rest "
              "along, so new stages of your life most often begin with its themes.")
SHAPE_EMPTY = ("The empty part of the circle falls on {houses}: {topics}. These areas don't vanish from your life; "
               "you just come to them on purpose rather than out of habit, and unexpected discoveries often wait "
               "there.")
SHAPE_STEP = {
    "bundle": "every few months, allow yourself one thing from an “empty” area — resources may be waiting there.",
    "bowl": "notice what the empty half of the circle points to, and consciously look there for people and things "
            "that complement you.",
    "bucket": "give the handle planet something to do where it can lead: all your energy is channelled through it.",
    "locomotive": "take a step towards your main goal every day: your strength lies in movement that doesn't stop.",
    "seesaw": "don't choose one side for good — look for ways the two groups of planets can work together.",
    "splash": "choose a few main themes for each year, so the breadth of your interests doesn't scatter your "
              "strength.",
}

# --- aspect patterns ---------------------------------------------------------------------------------------------
# «on one side, the need to {NEED}»
NEED = {
    "Sun": "show yourself and be noticed",
    "Moon": "feel safe and have emotional support",
    "Mercury": "understand, explain and have your own opinion",
    "Venus": "love, feel loved in return and live in harmony",
    "Mars": "act, win and stand up for yourself",
    "Jupiter": "grow, have room and believe in a meaning",
    "Saturn": "be reliable, keep order and meet your obligations",
    "Uranus": "be free and live your own way",
    "Neptune": "dream, feel compassion and sense oneness with something greater",
    "Pluto": "have power over your own life and get to the very heart of things",
    "Ascendant": "be yourself in the way you appear to people",
    "Medium_Coeli": "be recognised and have your own place in the world",
}
# «Under pressure, it looks like this: {STRESS}.»
STRESS = {
    "Sun": "you either prove your worth beyond your strength or hide so as not to risk being judged",
    "Moon": "your mood shifts sharply, anxiety creeps in, and you want to hide at home or “eat” your worries",
    "Mercury": "thoughts go round in circles and arguments flare easily — or, the other way round, you're afraid to "
               "say what you think",
    "Venus": "you give in for the sake of peace, get jealous, or try to “earn” love with gifts and favours",
    "Mars": "irritation, sharp words and hasty decisions appear, or anger gets clamped down inside",
    "Jupiter": "you take on too many plans and promises at once, overestimate your strength and live by “all or "
               "nothing”",
    "Saturn": "fear of making a mistake shows up, along with harsh self-criticism and the habit of carrying "
              "everything yourself without asking for help",
    "Uranus": "sudden breaks and rebellion against the rules happen, and you feel restricted even where there are "
              "no restrictions",
    "Neptune": "confusion and disappointment in people appear, and you're tempted to escape into fantasy, TV series "
               "or rescuing others",
    "Pluto": "you want to control everything, reactions become “all or nothing”, power struggles arise, and crises "
             "force you to change",
    "Ascendant": "you watch too closely how you look, or hide behind a mask that keeps others from seeing what you "
                 "really feel",
    "Medium_Coeli": "work takes everything, and you fear failing in public or come to depend on other people's "
                    "opinion",
}
# «what emerges is {MATURE}.»
MATURE = {
    "Sun": "a confidence that doesn't need to prove anything",
    "Moon": "the ability to give yourself a sense of safety",
    "Mercury": "clear, persuasive speech and the ability to reach agreement",
    "Venus": "a closeness that has room for your wishes too",
    "Mars": "courage aimed at a goal rather than at people",
    "Jupiter": "generosity and faith backed by real steps",
    "Saturn": "calm reliability and the ability to see things through",
    "Uranus": "a freedom that destroys nothing",
    "Neptune": "creativity, compassion and intuition with clear boundaries",
    "Pluto": "a deep strength: the ability to let go, renew yourself and help others through crises",
    "Ascendant": "the ease with which you walk into any situation",
    "Medium_Coeli": "a calling that is truly yours, not someone else's",
}
STEP = {
    "Sun": "every week, do one thing just for yourself and show the result to at least one person",
    "Moon": "set up a simple calming ritual (a walk, a warm shower, a few lines in a journal), and on tense days ask "
            "yourself: “What am I missing right now?”",
    "Mercury": "before an important conversation, write down your view in three sentences, and at the end agree on "
               "a concrete next step",
    "Venus": "before you agree, ask yourself what you want, not just what will keep the peace",
    "Mars": "give your energy a physical outlet (sport, a brisk walk, a push at work) before it explodes on people",
    "Jupiter": "choose one big goal a year, and test every plan with the question “how much time and energy will "
               "this really take?”",
    "Saturn": "break big tasks into small steps, celebrate what's done, and consciously hand part of the "
              "responsibility to others",
    "Uranus": "keep space in your schedule that belongs to you alone, and change things gradually rather than "
              "with a break",
    "Neptune": "check the facts before decisions, and give your dreams a form: creative work, volunteering, a "
               "spiritual practice",
    "Pluto": "notice the moments when you want to control everything, and let go of at least part of it; therapy "
             "or an honest talk with someone close helps you live through a crisis rather than fight it",
    "Ascendant": "allow yourself to show up imperfect: in your looks, your manner, your first steps in something "
                 "new",
    "Medium_Coeli": "separate your worth from your job title and other people's ratings, and set goals that suit "
                    "you rather than someone else's expectations",
}
CROSS_STYLE = {
    "кардинальний": "The pattern is cardinal: the tension switches on through crises and demands immediate action. "
                    "You react fast and take the situation in hand, but you risk acting in a hurry and taking on "
                    "everything at once.",
    "фіксований": "The pattern is fixed: the tension builds up slowly and lasts a long time. You have stamina and "
                  "don't give up, but you may stubbornly hold on to what no longer works and change only under "
                  "strong pressure.",
    "мутабельний": "The pattern is mutable: the tension scatters into many small tasks and worries. You're flexible "
                   "and inventive, but you may rush between options, so one clear priority helps.",
}
# «when the pressure builds, it helps to {RELEASE_HOUSE}.»
RELEASE_HOUSE = {
    1: "take things into your own hands and choose where to begin yourself, without waiting for permission",
    2: "lean on your own resources (money, skills, your body) and do something tangible with your hands",
    3: "talk through and write down what's happening, consult your brothers, sisters or friends, and learn "
       "something new",
    4: "go back home, to your family and your roots, and arrange a space where you recover",
    5: "create, play and do something for joy rather than for the result",
    6: "sort out your daily rhythm: sleep, movement, order in your affairs and small useful actions",
    7: "turn to a partner or someone close: talk through what's happening, ask for support and look for a "
       "solution together rather than on your own",
    8: "look honestly at what's worth letting go of, and trust someone you can be open with",
    9: "look for a wider meaning: study, travel, consult mentors",
    10: "set yourself a clear goal and take visible steps in the work you're responsible for",
    11: "lean on friends and kindred spirits, and remember the future it's all for",
    12: "withdraw, rest and give yourself quiet so you can hear yourself",
}
# «learn to {RELEASE_SIGN}.»
RELEASE_SIGN = {
    "Ari": "act at once and directly, without putting it off",
    "Tau": "take your time and lean on your body (sleep, food, a walk) and on what has stood the test of time",
    "Gem": "talk, ask, gather different opinions and keep several options open",
    "Can": "look after feelings, yours and other people's, and create a sense of safety",
    "Leo": "act sincerely and from the heart, without hiding yourself or what you want",
    "Vir": "break the situation down into concrete steps and take the first useful one",
    "Lib": "look for a fair balance, hear the other side out and reach agreement",
    "Sco": "speak honestly about deep things, even uncomfortable ones, and not settle for half-truths",
    "Sag": "look at the bigger picture, search for meaning and not be afraid of new experience",
    "Cap": "take responsibility, plan and build gradually, step by step",
    "Aqu": "look at the situation from the outside, leave room for freedom for yourself and others, and try the "
           "unconventional",
    "Pis": "trust your intuition, leave room for compassion and quiet, and not demand instant clarity of yourself",
}

TSQUARE_TITLE = "T-square: {a} and {b} in opposition, {c} at the apex"
TSQUARE_LEAD = ("Your chart has a pattern that looks like a drawn bow: three points bound by tension. The two ends of "
                "the bow — {a} and {b} — stand opposite each other, and {c} holds the arrow: all the tension "
                "converges at the apex.")
TSQUARE_NEEDS = ("The main tension lies between two needs: on one side, the need to {need_a}; on the other, the "
                 "need to {need_b}. It looks for a way out through {c}: the need to {need_c}.")
TSQUARE_OUT = "This tension breaks out into the open{where}."
TSQUARE_OUT_WHERE = " through {area}"
TSQUARE_APEX = "Under pressure, it looks like this: {stress}."
TSQUARE_MATURE = "When you work with this tension consciously, what emerges is {mature}."
TSQUARE_RELEASE = ("The bow also has an empty spot — opposite the apex, in your {h} house ({topic}), in {sign}. There "
                   "are no planets there, and that's exactly why this area becomes your key to balance: it helps "
                   "you live through the tension you carry more calmly.")
STEP_RELEASE_HOUSE = "The {h} house — your support"
STEP_RELEASE_HOUSE_TEXT = "when the pressure builds, it helps to {text}."
STEP_RELEASE_SIGN = "The sign of {sign}"
STEP_RELEASE_SIGN_TEXT = "learn to {text}."
STEP_APEX = "{c} at the apex"
STEP_SWING = "{a} and {b}"
SWING_STEP = "plan your week so there's time for both areas — then the seesaw won't have to swing so hard."
SWING = ("{a} and {b} stand opposite each other, so life feels like a seesaw: when you put yourself into {area_a}, "
         "you're pulled towards {area_b}, and back again.")
SWING_PLAIN = ("{a} and {b} stand opposite each other: two needs pull in different directions, and the balance "
               "between them is rarely steady.")
SWING_SHORT = ("So life feels like a seesaw: when you put yourself into {area_a}, you're pulled towards {area_b}, "
               "and back again.")
SWING_SHORT_PLAIN = "Two needs pull in different directions, and the balance between them is rarely steady."

CROSS_TITLE = "Grand cross: {names}"
CROSS_LEAD = ("Four points of your chart ({names}) form a grand cross: two pairs of needs that pull in opposite "
              "directions, like four winds from the four corners of the world.")
CROSS_PAIR = "{nth} pair: on one side, the need to {need_a}; on the other, the need to {need_b}. {swing}"
CROSS_PAIR_NTH = ("The first", "The second")
CROSS_STRESS = ("Under pressure you try to hold everything at once, “put out fires” one after another and wear "
                "yourself out. A cross you've worked with gives rare stamina: you can hold several areas of life "
                "and not break.")
CROSS_STEP_LABEL = "Grand cross"
CROSS_STEP = ("for each period (a month, a season), make one side of the cross the main one and put the others on "
              "“maintenance mode”, instead of pulling all four at once.")

TRINE_TITLE = "Grand trine: {names}"
TRINE_LEAD = ("Three points of your chart — {links} — are joined by trines into a closed circle, like three rivers "
              "flowing into one another. Your natural talent is {theme}: what others get through hard work seems "
              "to come to you by itself.")
TRINE_MIXED = "the ability to bring different areas of life together"
TRINE_AREAS = "So you easily bring different areas of life together: {areas}. "
TRINE_TRAP = ("The trap of a grand trine is inertia: what comes easily is easy to undervalue, so a talent can stay "
              "“just a nice trait” for years.")
TRINE_STEP_LABEL = "Grand trine"
# «Your natural talent is {ELEMENT_TRINE}»
ELEMENT_TRINE = {
    "вогонь": "inspiration, self-belief and creative fire",
    "земля": "practical matters, money and the material world",
    "повітря": "thinking, learning and communication",
    "вода": "feelings, intuition and compassion",
}
TRINE_STEP = {
    "вогонь": "take on a project where your enthusiasm has to deliver a result by a set date: a talk, a launch, a "
              "competition",
    "земля": "turn a skill into a product or a service people pay for, and keep a simple record of the results",
    "повітря": "shape your ideas into something finished: a course, an article, a talk or regular meetings",
    "вода": "give your sensitivity a form and boundaries: creative work, helping people at set hours rather than "
            "around the clock",
    "mixed": "choose one undertaking where all three strengths work together, and take it to a visible result",
}

KITE_TITLE = "Kite: {names} and {tails}"
KITE_TITLE_MANY = "Kite: {names}; the strings are {tails}"
KITE_LEAD = ("The grand trine in your chart also has a string: a fourth point, {d}, stands opposite one of the "
             "corners and in sextile to the other two. This gives the ease of the trine a direction, like a kite "
             "held by a hand.")
KITE_NEED = "Your talents open up best through the need to {need}."
KITE_LEAD_MANY = ("The grand trine in your chart also has {n} strings: {ds} — each of these points stands opposite "
                  "one of the corners and in sextile to the other two. This gives the ease of the trine a "
                  "direction, like a kite held by several strings.")
KITE_NEED_MANY = "Your talents open up best through several needs: {needs}."
KITE_WHERE = " They work best when it comes to {areas}."
KITE_STEP_LABEL = "Kite"
KITE_STEP = ("choose one goal linked to this point, and take a step towards it every week, leaning on exactly what "
             "comes easily to you.")
KITE_STEP_MANY = ("choose one goal linked to these points, and take a step towards it every week, leaning on "
                  "exactly what comes easily to you.")

YOD_TITLE = "Yod (“the Finger of God”): {a}, {b} → {c}"
YOD_LEAD = ("Your chart has a rare pattern — a yod, “the Finger of God”: two points aim at a third, {c}, like the "
            "needle of a compass. This is where your special task lives: the need to {need}.")
YOD_INTRO = ("{a} and {b} are linked by a sextile, and the third point, {c}, is quincunx (150°) to both. A quincunx "
             "joins things that understand each other poorly, so there's neither ease nor open conflict here: "
             "just a feeling that something always needs adjusting.")
YOD_WHERE = " You feel it most often when it comes to {area}."
YOD_STRESS = ("Under pressure, it looks like this: {stress}. When you accept this awkwardness as your path, what "
              "emerges is {mature}.")
STEP_YOD = "{c} at the apex of the yod"

PATTERN_IMAGE = {
    "tsquare": "A bow drawn before the shot: tension that gives the power to move.",
    "gtrine": "A closed circle where energy flows without obstacles.",
    "cross": "Four winds that teach you to stand firm.",
    "tight": "A tuning fork that sets the tone for the whole melody.",
    "kite": "A kite: lightness gets a string and a direction.",
    "yod": "A compass needle: a quiet but persistent hint of direction.",
    "reception": "Two hosts who are each other's guests.",
}

# --- mutual reception ----------------------------------------------------------------------------------------------
RECEPTION_TITLE = "Mutual reception: {a} and {b}"
RECEPTION_LEAD = ("{a} and {b} in your chart seem to have swapped homes: {a} is a guest {la}, the sign ruled by {b}, "
                  "and {b} is {lb}, the sign ruled by {a}. Astrologers call this mutual reception: the planets "
                  "readily help each other, like good neighbours. So the themes “{ta}” and “{tb}” are interwoven "
                  "for you, and when one is hard going, the other comes to the rescue.")
RECEPTION_WHERE = ("{a} is in the {ha} house ({ta}), and {b} is in the {hb} ({tb}). So when you get stuck in one of "
                   "these areas, the way out most often comes through the other.")
RECEPTION_SAME = "Both planets are in the {h} house ({t}), so in this area you have two allies at once."
STEP_RECEPTION = "Stuck in the {h} house"
RECEPTION_STEP = "look for a way out through {area}."
STEP_RECEPTION_SAME = "Both in the {h} house"
RECEPTION_SAME_STEP = ("when something in this area isn't working out, lean on the other theme: where “{ta}” is "
                       "lacking, “{tb}” helps, and the other way round.")

# --- the tightest aspect ---------------------------------------------------------------------------------------------
TIGHT_TITLE = "The most exact aspect: {a} — {aspect} — {b} (orb {orb}°)"
TIGHT_LEAD = ("The smaller the orb, the more clearly an aspect sounds: one that is almost exact, like a tuning fork, "
              "sets the tone for your whole life.")
TIGHT_PAIR = "This aspect brings together {a} and {b}. {general}"
ASPECTS_STEP = "The closest aspects"          # the step's title, as texts_aspects_en.TITLE
ASPECTS_QUOTED = f"“{ASPECTS_STEP}”"
TIGHT_MORE = f"There's more on this aspect under {ASPECTS_QUOTED}."
ASPECT_NAME = {"conjunction": "conjunction", "sextile": "sextile", "square": "square", "trine": "trine",
               "opposition": "opposition"}
ASPECT_GENERAL = {
    "conjunction": "These themes are fused into one and strengthen each other.",
    "trine": "These themes naturally support each other: this is a resource you can lean on.",
    "sextile": "These themes work well together when you combine them on purpose.",
    "square": "There's tension between these themes, and over time that very tension becomes a source of growth.",
    "opposition": "These themes pull in different directions; the balance between them is often found through "
                  "relationships with other people.",
}
ASPECT_THEMES = {"Sun": "will and self-expression", "Moon": "emotions and needs", "Mercury": "thinking and speech",
                 "Venus": "love and values", "Mars": "action and desire", "Jupiter": "growth and faith",
                 "Saturn": "duty and limits", "Uranus": "freedom and change", "Neptune": "dreams and intuition",
                 "Pluto": "deep transformation", "Ascendant": "the way you carry yourself and first impressions",
                 "Medium_Coeli": "your calling and place in the world"}
# «Venus in Aquarius {ACT} {SIGN_STYLE}»
ACT = {"Sun": "expresses itself", "Moon": "feels", "Mercury": "thinks and speaks", "Venus": "loves", "Mars": "acts",
       "Jupiter": "looks for meaning", "Saturn": "builds", "Ascendant": "meets the world",
       "Medium_Coeli": "leads towards your goals", "Chiron": "heals old wounds",
       "Mean_Lilith": "reveals its hidden strength", "Mean_North_Lunar_Node": "calls you to grow"}
SAME_SIGN = "Both points are {loc}, so they act {style}."

# --- elements (one item) -----------------------------------------------------------------------------------------
ELEMENTS_TITLE = "Elements: {parts}"
ELEMENT_T_DOMINANT = "a lot of {e}"
ELEMENT_T_NONE = "no {e}"
ELEMENT_T_ONE = "{e} only through {planet}"
ELEMENT_T_SINGLES = "{es} with a single voice each"
ELEMENT_T_MODERATE = "{es} in moderation"
ELEMENT_LEAD = "{N} of your ten planets are in {e} signs ({names}). {meaning}"
ELEMENT_SINGLE = ("{E} sounds in your chart with a single voice — {planet} {loc}{house}: this one planet carries all "
                  "the qualities of the element ({trine}), so through it you most easily touch what your chart has "
                  "little of.{scene}")
ELEMENT_SINGLE_HOUSE = ", in the {h} house"
ELEMENT_SINGLE_SCENE = " This element switches on most easily {scene}."
ELEMENT_NONE = ("{text} What's missing from birth often becomes what you consciously look for and value in people "
                "and in what you do.")
ELEMENT_MODERATE_LEAD = "{E} is present in moderation in your chart, with {n} planet{s}: {names}."
ELEMENT_MODERATE = {
    "вогонь": "There's enough fire and self-belief to start things and feel inspired, without too much haste.",
    "земля": "There's enough practicality and reliance on the tangible to see things through to a result, without "
             "sliding into routine.",
    "повітря": "There's enough curiosity and ease in conversation to reach agreements and see a situation from the "
               "outside.",
    "вода": "There's enough feeling and compassion to understand people without dissolving into their moods.",
}
ELEMENT_MODERATE_TAIL = "This element doesn't need special attention: it works evenly, as a reliable background for "\
                        "the rest."
ELEMENT_DOMINANT = {
    "вогонь": ("You live by enthusiasm, action and self-belief: you catch fire quickly, inspire others and aren't "
               "afraid of risk. It helps to notice when it's worth slowing down and listening to feelings, your own "
               "and other people's.",
               "A campfire that warms you and calls you to act."),
    "земля": ("You take a sober view of things and trust what you can see and touch: you value results, stability "
              "and concrete steps. It helps to leave room for intuition and surprises too.",
              "Fertile soil in which everything grows."),
    "повітря": ("You live by thoughts, ideas and conversation: you easily see a situation from the outside, explain "
                "and reach agreements. It helps to come back now and then from your thoughts into your body and "
                "feelings: there's a great deal of wisdom there too.",
                "A wind that scatters the seeds of ideas."),
    "вода": ("You live by feelings and intuition: you sense people finely, feel deeply and empathise easily. Your "
             "sensitivity is a gift that needs boundaries and time to recover.",
             "A deep river with strong currents."),
}
ELEMENT_MISSING = {
    "вогонь": "There isn't a single planet in fire signs. Enthusiasm and self-belief may not switch on by "
              "themselves, and that's not a flaw but a feature: you can kindle them on purpose — with movement, "
              "creative work and people who make you want to act.",
    "земля": "There isn't a single planet in earth signs. Routine, money and caring for your body may not come "
             "automatically, so simple daily rituals become an especially valuable support for you.",
    "повітря": "There isn't a single planet in air signs. Stepping back to look at a situation and talking it "
               "through can be hard; a conversation with a friend or writing your thoughts down helps you find "
               "distance and clarity.",
    "вода": "There isn't a single planet in water signs. Feelings aren't always easy to recognise and name, though "
            "they're no less real for that; a pause, music or attention to your body helps you hear them.",
}
ELEMENT_MISSING_IMAGE = {
    "вогонь": "A campfire you light with your own hands.",
    "земля": "A ship that has to drop anchor on purpose.",
    "повітря": "A room whose windows you open on purpose.",
    "вода": "A well you have to find the path to.",
}
SINGLETON_IMAGE = "A single voice in the choir, heard especially clearly."
ELEMENT_FEED = {
    "вогонь": "movement and sport, new challenges, projects that light you up, and people who make you want to act",
    "земля": "a regular routine, working with your hands, walks in nature, a simple record of money and tasks",
    "повітря": "conversation, books, writing your thoughts down, learning and looking at a situation from the "
               "outside",
    "вода": "music, water, creative work, quiet and people you can share your feelings with",
}
ELEMENT_FEED_STEP = "feed this element — {feed}."
ELEMENT_DOM_STEP = {
    "вогонь": "leave room every day for quiet and feelings — yours and other people's — so your fire doesn't burn "
              "out.",
    "земля": "allow yourself experiments and unplanned joys, so practicality doesn't turn into routine.",
    "повітря": "every day, come back from your thoughts into your body: a walk, sport, working with your hands.",
    "вода": "give your feelings a form — words, creative work — and guard your boundaries so you don't dissolve in "
            "other people's.",
}
STEP_ELEMENT_DOM = "A lot of {e}"
STEP_ELEMENT_ONE = "{E} through {planet}"
STEP_ELEMENT_NONE = "No {e}"

# --- modality, hemispheres, Moon phase, unaspected, retrograde ------------------------------------------------------
MODALITY_TITLE = "Mostly {adj} signs: {n} of 10 planets"
MODALITY_LEAD = "{N} of your ten planets are in {adj} signs ({names}). {meaning}"
STEP_MODALITY = "{Adj} signs"
MODALITY_DEEP = {
    "кардинальний": ("You're a starter: you begin easily, take the initiative and lead others. It helps to notice "
                     "what keeps you going to the end once the novelty wears off.",
                     "An engine that starts at the first touch."),
    "фіксований": ("You know how to hold on and go deeper: you see things through and stay loyal to what you've "
                   "chosen. It helps to check from time to time whether the old ways still serve you.",
                   "An anchor that holds a ship in a storm."),
    "мутабельний": ("You're flexible and adapt easily, combine different things and switch quickly. It helps to "
                    "have a few fixed points of support, so flexibility doesn't scatter your strength.",
                    "Water that flows around stones and always finds a way."),
}
MODALITY_PRACTICE = {
    "кардинальний": "keep a list of what you've started, and don't take on anything new until you've finished, or "
                    "consciously closed, at least one old project.",
    "фіксований": "once a season, review your habits, plans and commitments, and ask yourself which of them you "
                  "keep only out of inertia.",
    "мутабельний": "choose two or three fixed points of support (a morning ritual, a main goal, a person you can "
                   "rely on) and come back to them when everything around you is changing.",
}

HEMISPHERE_TITLE = "{title}: {n} of 10"
HEMISPHERE_LEAD = "{N} of your ten planets are {where} ({names}). {text}"
HEMISPHERE_WHERE = {"below": "below the horizon, in the night half of the chart",
                    "above": "above the horizon, in the day half of the chart",
                    "east": "in the eastern half of the chart (“on my own”)",
                    "west": "in the western half of the chart (“through others”)"}
HEMISPHERE_TEXT = {
    "below": ("Most planets below the horizon",
              "Your strength ripens on the inside: your personal life, the people close to you and your inner world "
              "matter more than outside recognition. Trust this rhythm: what has ripened inside shows on the "
              "outside too, in time."),
    "above": ("Most planets above the horizon",
              "Your energy is directed outwards: towards society, work and people. It matters to you to see your "
              "efforts echo in the world, and it's worth keeping time for yourself outside your roles."),
    "east": ("Most planets in the eastern half of the chart",
             "You create a lot on your own initiative. That's a strength; it just helps to notice when you can let "
             "others lend a shoulder."),
    "west": ("Most planets in the western half of the chart",
             "Your strength lies in cooperation and sensitivity to others; it helps not to forget your own wishes "
             "as well."),
}
HEMISPHERE_IMAGE = {
    "below": "Roots growing deep before the tree reaches upwards.",
    "above": "A tree with a tall crown that can be seen from afar.",
    "east": "The captain of your own ship.",
    "west": "A dance for two: the movement is born together with a partner.",
}
HEMISPHERE_PRACTICE = {
    "below": "don't measure yourself by other people's public successes; your progress is often inward, so note "
             "what has changed in how you understand yourself and in your relationships with the people close to "
             "you.",
    "above": "plan time when you owe nobody anything: no roles, no ratings and no audience.",
    "east": "every week, hand someone one task you're used to carrying yourself, and notice that nothing falls "
            "apart.",
    "west": "before agreeing to someone else's plan, ask yourself what you want, and say your answer out loud.",
}

PHASE_LEAD = ("You were born when the Moon had moved {angle}° away from the Sun: this is {phase}. Dane Rudhyar, who "
              "described eight lunar personality types, saw the phase at birth as a season in the lunar cycle — "
              "your natural rhythm. {text}")
PHASE_SAME_SIGN = ("And since the Sun and Moon stand in the same sign ({loc}), your will and your feelings act as "
                   "one, and the qualities of this sign are very strong.")
PHASE_DATA = "The Sun is {sun}, and the Moon is {moon}."
STEP_PHASE = "Your lunar rhythm"
PHASE_NAMES = ["the New Moon, the start of the lunar cycle", "a young Moon, a thin growing crescent",
               "the first quarter", "a gibbous Moon, growing towards full", "the Full Moon",
               "a Moon just past full, beginning to wane", "the last quarter",
               "a balsamic Moon, the last days of the cycle before the next New Moon"]
LUNAR_PHASES = [
    ("Born at the New Moon",
     "You approach life directly, as if for the first time: you do a lot on an inner impulse, before you've had time "
     "to explain it. It helps now and then to notice how others see what you do: this helps your impulse find a "
     "response."),
    ("Born under a crescent Moon",
     "You seem to push up through the soil: you have a drive to break free of the pressure of the past and assert "
     "what's yours. Sometimes the old pulls you back, and overcoming that resistance is exactly what gives you "
     "confidence."),
    ("Born at the first quarter",
     "You're a person of action: it matters to you to build, make decisions and overcome obstacles. A crisis is a "
     "signal to act, and strength comes with every step you take."),
    ("Born under a gibbous Moon",
     "You want to refine, understand and get things right, and it matters to you that your efforts make sense. It "
     "helps to notice the moment when it's good enough, so you can let the work out into the world."),
    ("Born at the Full Moon",
     "Your life unfolds through relationships and awareness: you see things in their opposites and look for a "
     "balance between yourself and others. Through meeting another person you often discover yourself."),
    ("Born after the Full Moon",
     "It comes naturally to you to share what you've understood: to teach, tell, pass on experience. Your strength "
     "lies in carrying ideas to people."),
    ("Born at the last quarter",
     "You question old beliefs and look for new ones. Inner turning points can be hard, but they're exactly what "
     "opens up your own, genuine view of life."),
    ("Born under a balsamic Moon",
     "You sense finely what is leaving and what is only being born: endings of cycles and a feeling for the future "
     "come naturally to you. Quiet, taking stock and time alone are the space in which something new ripens in "
     "you."),
]
LUNAR_IMAGES = [
    "A seed planted in the earth: all its strength is still inside, reaching upwards.",
    "The first shoot pushing through the soil.",
    "A builder raising walls against the wind.",
    "A sculptor polishing the work before showing it.",
    "A full moon over water: everything is lit, both banks can be seen.",
    "A teacher sharing the harvest.",
    "An autumn garden: a time to let go of the old and keep what matters most.",
    "The quiet before dawn.",
]
LUNAR_PRACTICE = [
    "start important things as soon as you feel the impulse, explain later, and ask the people close to you how "
    "your actions look from the outside.",
    "when old habits pull you back, take a small step forward every day rather than waiting for a big leap.",
    "break big changes down into decisions you can make today, and don't put off a difficult conversation.",
    "set a date when the work counts as done, and show it to people before it's perfect.",
    "in relationships, talk through what you see and what the other person sees, and look for a solution that "
    "takes both into account.",
    "share your experience regularly (teach, write, tell people about it): that's how you understand what you've "
    "lived through better yourself.",
    "once a year, honestly review your beliefs and commitments, and let go of the ones that are no longer yours.",
    "plan time for quiet and for finishing things before each new stage, and write down your hunches so you can "
    "check them later.",
]

UNASPECTED_TITLE = "Unaspected planet: {name}"
UNASPECTED_LEAD = ("{name} ({core}) isn't linked to the other planets or the angles of your chart by any major "
                   "aspect — it stands like an island in the middle of the sea. A planet like this works apart: its "
                   "qualities sound bright and clear, though blending them with the rest of your character can be "
                   "tricky. {text}")
UNASPECTED_WHERE = "Its place in the chart: {loc}{house}, so this separateness is felt most {scene}."
UNASPECTED_IMAGE = "An island: separate from the mainland, but self-sufficient."
STEP_UNASPECTED = "{name} as an island"
UNASPECTED_TEXT = {
    "sun": "Will and self-expression seem to live apart from the rest: you may spend a long time searching for who "
           "you are, but once you've found it, you shine on your own.",
    "moon": "Your feelings live a life of their own: they can be hard to explain, but your emotional world is "
            "truly your own.",
    "mercury": "Your mind works on its own: thoughts can be unexpected and independent of your mood and wishes.",
    "venus": "Love and taste live apart: you love in your own way and don't bend your feelings to circumstances.",
    "mars": "Your energy seems to switch on and off by itself: a burst of action, then a pause; it helps to notice "
            "what wakes it up.",
    "jupiter": "Faith and luck seem to come out of nowhere: you have a philosophy of your own, unlike anyone "
               "else's.",
    "saturn": "Discipline and duty live apart: you're either very demanding of yourself or seem free of rules, "
              "and the balance between the two is your search.",
    "uranus": "Your need for freedom breaks through unexpectedly and isn't always connected with the rest of your "
              "life.",
    "neptune": "Dreams and intuition live in a world of their own, one you come back to in order to recover.",
    "pluto": "A deep strength lies dormant and wakes in crises, as if independently of your will.",
}
UNASPECTED_PRACTICE = {
    "sun": "consciously connect who you are with what you do, and choose pursuits in which you can be yourself.",
    "moon": "name your feelings out loud or on paper, so they don't live apart from your decisions.",
    "mercury": "write down unexpected thoughts, and before a decision check whether they fit with what you want.",
    "venus": "ask yourself whether your relationships and purchases really match your taste, rather than habit or "
             "other people's expectations.",
    "mars": "notice what switches your energy on, and consciously create those conditions when you need to act.",
    "jupiter": "put your philosophy of life into words, and check whether your everyday actions support it.",
    "saturn": "set yourself external frameworks (deadlines, agreements), so discipline comes on time rather than in "
              "bursts.",
    "uranus": "plan regular small changes, so the need for freedom doesn't break out suddenly.",
    "neptune": "set aside separate time for dreams and creative work, so they feed you rather than taking you away "
               "from reality.",
    "pluto": "in a crisis, lean on people and professionals, not just on yourself: that way the deep strength works "
             "for you.",
}

RETRO_TITLE = "Retrograde personal planets: {names}"
RETRO_LEAD = ("{names} {are} retrograde in your chart: seen from Earth, {they} to move backwards across the "
              "sky. Planets like this turn their themes inwards: you think things over, feel them through and check "
              "them for longer before you act. This rhythm of your own isn't a delay but depth, and the "
              "conclusions you reach are deeply yours.")
RETRO_IMAGE = "A river returning to its old bed to fill it again."
RETRO_PLANET = {
    "mercury": "Retrograde Mercury: you think thoroughly and not in a straight line, often come back to what has "
               "been said, and your best ideas come when you reread and rethink.",
    "venus": "Retrograde Venus: you form your own values and taste rather than following fashion, and in "
             "relationships you need time to understand what you really feel.",
    "mars": "Retrograde Mars: energy first builds up inside, you weigh things up for a long time before acting, but "
            "then you act with deep inner conviction.",
}
STEP_RETRO = "Retrograde planets"
RETRO_PRACTICE = ("give yourself time to think before you answer, and don't compare your pace with other "
                  "people's: it's different, not slower.")

# --- «Why this?» rules ---------------------------------------------------------------------------------------------
RULE_STELLIUM = "a stellium is {n} or more of the 10 planets in one sign"
RULE_STELLIUM_SAME_HOUSE = " (here they're also in one house)"
RULE_STELLIUM_HOUSE = "a stellium is {n} or more of the 10 planets in one house"
RULE_ANGLE = "a planet within {orb}° of an angle is angular; within 3° it's at its strongest"
RULE_RULER = "the chart ruler is the planet that rules the sign on the Ascendant"
RULE_DOMINANT = ("the dominant planet has the highest total of these: chart ruler, an angle (up to 8°), its own "
                 "sign or exaltation, ruling the Sun or Moon sign, close aspects (up to 6°); the Sun and Moon get "
                 "extra weight")
RULE_SHAPE = {
    "bundle": "Bundle — all 10 planets within 120°",
    "bowl": "Bowl — all 10 planets within 180°",
    "bucket": "Bucket — 9 planets within 180°, and one apart, at least 30° from the others",
    "seesaw": "Seesaw — two groups of 3 or more planets with two gaps of 60° or more between them",
    "locomotive": "Locomotive — one gap of 120° or more, the rest of the circle filled",
    "splash": "Splash — no gap over 60°, and planets in at least 7 signs",
}
RULE_CROSS = "a grand cross is two oppositions, with each point square to both points of the other opposition"
RULE_TSQUARE = "a T-square is an opposition whose two points are both square to a third (the apex)"
RULE_TRINE = "a grand trine is three points, each in trine to the other two"
RULE_KITE = ("a kite is a grand trine plus a point in opposition to one of its corners and in sextile to the other "
             "two")
RULE_FIGURE_TAIL = "; aspects and orbs come from the calculation library"
RULE_YOD = ("a yod is two planets in sextile, both quincunx (150° ± {orb}°) to a third; the quincunx is measured "
            "from the calculated longitudes")
RULE_RECEPTION = "mutual reception — each of two planets stands in the sign ruled by the other"
RULE_TIGHT = ("the most exact of the major aspects, if the orb is up to {orb}°; aspects between Uranus, Neptune and "
              "Pluto aren't counted (they belong to a whole generation)")
RULE_ELEMENTS = ("a dominant element has 5 or more of the 10 planets, a missing one has none, a “single voice” has "
                 "one planet, a moderate one 2–4")
RULE_MODALITY = "a modality dominates if it holds 5 or more of the 10 planets"
RULE_HEMISPHERE = "an accent is {n} or more of the 10 planets in one half of the chart; {where}"
HEMISPHERE_RULE = {"below": "below the horizon means houses 1–6", "above": "above the horizon means houses 7–12",
                   "east": "the east means houses 10–3", "west": "the west means houses 4–9"}
RULE_PHASE = "eight phases of 45° each (after Dane Rudhyar); this one runs from {a}° to {b}°"
RULE_UNASPECTED = ("none of the five major aspects (with the library's orbs) to the other planets, the Ascendant "
                   "or the MC")
RULE_RETRO = "retrograde motion comes from the calculation library; Mercury, Venus and Mars are counted"
WHY_ANGLE_DIST = "From {a} to the {b}: {deg}"
WHY_SIGN_RULER = "Ruler of {sign}: {planet}"
WHY_SIGN_RULER_TRAD = "Traditional ruler of {sign}: {planet}"
WHY_FEATURE = "Factor: {text}"
WHY_SPAN = "All 10 planets take up {deg} of the circle: from {a} to {b}"
WHY_GAP = "The largest empty stretch: {deg}"
WHY_HANDLE = "From {a} to the nearest planet: {deg}"
WHY_LEADING = "The first planet after the gap (the leading one): {a}"
WHY_QUINCUNX = "{a} — quincunx — {b}: {deg} between their longitudes"
WHY_COUNT = "{label}: {n} — {names}"
WHY_PHASE = "The Moon from the Sun, in the order of the signs: {deg}"
