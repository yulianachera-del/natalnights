"""Solar return in English (22.12.2026): the texts of texts_solar.py with the same keys and shape.

Texts only, the logic is in en_solar.py. A solar return describes the theme of one year, from one birthday to the
next. The tone is «the weather of the year»: what comes to the fore and how the year can be lived consciously,
without predicting events.
"""

SOLAR_SUMMARY = ("A solar return is the chart of the moment when the Sun comes back to exactly the place it held in "
                 "your birth chart, as it does every year. It describes the theme of the year from one birthday to "
                 "the next: what comes to the fore and where your attention naturally goes. Your birth chart shows "
                 "who you are, and the solar return shows which side of you this year invites you to live out.")
SOLAR_PLACE = ("The houses of a solar return depend on where you spend your birthday. If you spent it somewhere "
               "other than where you were born, choose that city above.")

YEAR_TONE_TITLE = "The tone of the year: the solar return Ascendant"
YEAR_TONE_INTRO = ("The solar return Ascendant shows the mood and the style in which you live this year, and which "
                   "theme of your birth chart it brings to light.")
SUN_TITLE = "The main area of the year: the solar return Sun"
SUN_INTRO = ("The house of the solar return Sun is the area where your energy and attention go most naturally this "
             "year. This is where you grow the most and show yourself most clearly.")
MOON_TITLE = "The emotional focus of the year: the solar return Moon"
MOON_INTRO = ("The solar return Moon shows where your feelings and needs respond most strongly this year, and what "
              "helps you feel safe.")
ANGLES_TITLE = "Planets on the angles of the year"
ANGLES_INTRO = ("Planets in the first, fourth, seventh and tenth houses of the solar return are the most visible "
                "this year: their themes are hard to miss.")
ANGLES_NONE = ("This year there are no planets other than the Sun and Moon in the angular houses of the solar "
               "return. The year runs more evenly, without one dominant theme, and depends more on your own "
               "decisions.")

# The solar return Ascendant in a sign (follows the title «The solar return Ascendant in {sign}»)
ASC_SIGN = {
    "Ari": "This is a year of initiative and new beginnings: you want to act, try things and move forward without "
           "waiting for perfect conditions. Courage is your resource this year, while patience is worth "
           "cultivating on purpose.",
    "Tau": "This is a year that asks for stability and unhurried progress: it pays to invest in what has lasting "
           "value and to look after your body, your comfort and your financial footing. The pace is slower, but "
           "what you build will last.",
    "Gem": "This is a year of movement, conversation and curiosity: more talks, trips, new acquaintances and new "
           "ideas. It's worth letting yourself learn and try different things, while noticing when spreading "
           "yourself thin starts to tire you.",
    "Can": "This is a year centred on home, the people close to you and your feelings: you want cosiness, "
           "safety and warm ties. It helps to listen to your own needs and look after yourself as well as you "
           "look after others.",
    "Leo": "This is a year when you want to be seen and to create: a stronger wish to show yourself, to enjoy "
           "life and to do what fills your heart. It's worth letting yourself shine and accepting recognition.",
    "Vir": "This is a year of order, improvement and care for your health: a good time to fine-tune your daily "
           "habits, your work and your routine. Attention to detail helps, being too hard on yourself doesn't.",
    "Lib": "This is a year of relationships and finding balance: partnerships, agreements and beauty come to the "
           "fore. It helps to notice where you give yourself up for the sake of peace and where you genuinely "
           "find common ground.",
    "Sco": "This is a year of depth and inner change: less of the superficial, more honesty with yourself. It may "
           "touch shared resources, intimacy and what has long been asking to be let go, and strength comes "
           "through trusting the process.",
    "Sag": "This is a year of widening horizons: travel, study, the search for meaning and new beliefs. You want "
           "freedom and room, and it's worth letting yourself dream on a bigger scale.",
    "Cap": "This is a year of responsibility and long-term goals: a good time to build, plan and take on more "
           "serious commitments. Results come through consistency, so it's worth leaving room for rest too.",
    "Aqu": "This is a year of freedom, new ideas and new people: you want change, experiments and a community of "
           "like-minded people. It's worth letting yourself be different from what others expect of you.",
    "Pis": "This is a year of sensitivity, intuition and inspiration: you pick up people and atmospheres more "
           "finely and need more quiet, creativity and time to recover. It helps to protect your boundaries and "
           "trust your inner voice.",
}

# The solar return Ascendant in a house of the birth chart (follows «It falls in your {N} natal house.»)
ASC_NATAL_HOUSE = {
    1: "The year brings you back to yourself: your image, how you feel and how you present yourself are renewed. "
       "A good time to start a new cycle and say clearly what you want.",
    2: "The year brings money, resources and your sense of your own worth to light: it helps to look at what "
       "you rely on and what truly matters to you.",
    3: "The year brings communication, learning and the people around you to light. Conversations, writing, "
       "trips and your relationships with siblings or neighbours matter more than usual.",
    4: "The year brings home, family and roots to light: there may be changes in where you live, in your "
       "relationships with the people close to you, or deeper work with what gives you inner support.",
    5: "The year brings creativity, joy, love and children to light: it's worth giving yourself more play, "
       "pleasure and self-expression.",
    6: "The year brings work, your daily rhythm and your health to light: a good time to sort out your routine, "
       "your habits and the ways you look after your body.",
    7: "The year brings partnership to light: close relationships, cooperation and agreements become the main "
       "theme, and other people mirror you back to yourself.",
    8: "The year brings depth to light: intimacy, shared money, trust and deep inner change. It helps to look "
       "honestly at what is asking to change.",
    9: "The year brings a wider outlook to light: study, travel, philosophy and everything that gives a sense of "
       "meaning.",
    10: "The year brings your calling and career to light: the world sees you more clearly, and it's a good time "
        "to set more ambitious goals and take responsibility for your path.",
    11: "The year brings friends, communities and dreams for the future to light: new people and shared projects "
        "help you understand where you are heading.",
    12: "The year brings your inner world to light: rest, self-reflection, closing old chapters and getting ready "
        "for a new cycle. The quiet of this year is not emptiness but recovery.",
}

# The solar return Sun in a house of the solar return
SUN_HOUSE = {
    1: "The solar return Sun in the first house makes this year your personal fresh start: you are at the centre "
       "of your own life, and a lot depends on your initiative. A good time to look after yourself, refresh "
       "your image and say clearly what you want.",
    2: "The solar return Sun in the second house directs your energy to money, resources and self-worth: this "
       "year it matters to strengthen your material footing and become aware of what you value. It's worth "
       "noticing how your skills could bring in income.",
    3: "The solar return Sun in the third house makes this a year of communication and learning: more "
       "conversations, messages, short trips and new knowledge. It helps to talk, write and share ideas.",
    4: "The solar return Sun in the fourth house turns your attention homewards: family, home and your inner "
       "world come to the fore. This year it's good to invest in your roots and your sense of safety.",
    5: "The solar return Sun in the fifth house invites creativity, joy and love: this year is for what fills "
       "your heart. It's worth allowing yourself play, hobbies, romance and time with children.",
    6: "The solar return Sun in the sixth house directs your energy to work, your daily rhythm and your health: "
       "this year a lot happens through everyday tasks. It helps to set up a routine that supports you rather "
       "than wears you out.",
    7: "The solar return Sun in the seventh house puts relationships at the centre of the year: partnership, "
       "marriage, cooperation and agreements. This year you learn a lot about yourself through other people.",
    8: "The solar return Sun in the eighth house makes the year deeper: intimacy, trust, shared resources and "
       "inner change come to the fore. It's a year when you can let go of the old and find new strength.",
    9: "The solar return Sun in the ninth house widens your horizons: travel, study, new beliefs and the search "
       "for meaning. This year you want to see further and go beyond the familiar.",
    10: "The solar return Sun in the tenth house brings career and calling to the fore: this year you are more "
        "visible, and your efforts are more easily recognised. A good time for ambitious goals.",
    11: "The solar return Sun in the eleventh house directs your energy to friends, communities and dreams: this "
        "year the people who share your road and your plans for the future matter.",
    12: "The solar return Sun in the twelfth house makes the year quieter and more inward: more need for rest, "
        "self-reflection and bringing old stories to a close. It's a preparation for a new cycle, and the "
        "strength of this year lies in listening to yourself.",
}

# The solar return Moon in a sign (follows the title «The solar return Moon in {sign}»)
MOON_SIGN = {
    "Ari": "Feelings are quick and hot this year: emotions flare up and pass just as fast. Calm comes through "
           "action, movement and the chance to decide for yourself, and impatience is worth noticing before it "
           "turns into sharpness.",
    "Tau": "Feelings are steadier and warmer this year: you want reliability, physical comfort and unhurried "
           "pleasures. Good food, nature, beautiful things and people you can rely on give you support.",
    "Gem": "Feelings are lively and changeable this year: your mood shifts with news, conversations and "
           "thoughts. It helps to talk through what you've been through, and to take a break from too much "
           "information now and then.",
    "Can": "Feelings are deep and tender this year: you need home, family and the warmth of the people close to "
           "you more. It helps to let yourself be vulnerable and to look after yourself as carefully as you look "
           "after others.",
    "Leo": "Feelings are generous and bright this year: you want warmth, attention and joy, and your heart opens "
           "more easily. Creativity, play and sincere recognition fill you up, while a strong need for applause "
           "is worth noticing.",
    "Vir": "Feelings are more restrained and practical this year: order, useful tasks and care for your body "
           "bring calm. It's worth being gentler with your own imperfections.",
    "Lib": "Feelings look for harmony this year: peace in relationships, beauty around you and a sense of give "
           "and take matter. It helps to notice when the wish to avoid conflict pushes your real needs aside.",
    "Sco": "Feelings are deep and strong this year: you want less of the superficial and more real closeness and "
           "honesty. Emotions can be intense, and it's living through them that gives you strength.",
    "Sag": "Feelings ask for room and hope this year: travel, study, new experiences and faith in better things "
           "lift your mood. Tight limits are harder to bear than usual this year.",
    "Cap": "Feelings are more restrained and focused this year: a sense of control, plans and achievements bring "
           "calm. It helps to leave room for rest and not keep everything to yourself.",
    "Aqu": "Feelings ask for freedom this year: you want to be among like-minded people and still have your own "
           "space. Friends, new ideas and the chance to be yourself without other people's expectations help.",
    "Pis": "Feelings are delicate and compassionate this year: you easily sense other people's moods and the "
           "atmosphere around you. Creativity, music, quiet and dreams fill you up, and boundaries are worth "
           "protecting so you don't dissolve in other people's feelings.",
}

# The solar return Moon in a house of the solar return (follows the title «The solar return Moon in the {N} house»)
MOON_HOUSE = {
    1: "Feelings are close to the surface this year: your mood is easier to see, and you want your needs to be "
       "taken into account. It helps to admit honestly what you feel.",
    2: "Your emotional calm this year is closely tied to material stability: financial footing and pleasant "
       "things around you give you a sense of safety.",
    3: "Feelings look for words this year: conversations, messages and the people close by help you live "
       "through your emotions. It helps to share what's on your mind.",
    4: "The Moon is in its natural area: this year home, family and cosiness matter especially. Your own space "
       "and time with the people close to you bring inner calm.",
    5: "Your heart opens to joy this year: creativity, romance, play and children fill you up emotionally. "
       "It's worth giving yourself time for what makes you happy.",
    6: "Your mood this year depends on your daily rhythm: routine, work and care for your body affect how you "
       "feel. It helps to notice what drains you and what supports you.",
    7: "Feelings open up in relationships this year: the people close to you and a partner matter especially, "
       "and you want emotional give and take.",
    8: "Feelings are deeper and more intense this year: trust, intimacy and shared matters touch you more "
       "strongly than usual. It helps to let yourself feel what comes up and not keep it to yourself.",
    9: "Your soul asks for room this year: travel, new knowledge and the search for meaning feed you "
       "emotionally. It's worth letting yourself go beyond your usual limits.",
    10: "Feelings this year are tied to your career and to how others see you: it matters to feel that your work "
        "speaks to your heart. Your emotions are more visible to others.",
    11: "Friends and community give you emotional support this year: it helps to be among people you feel at "
        "ease with and to nurture your dreams.",
    12: "Feelings are quieter and deeper this year: more need for solitude, rest and inner work. It helps to "
        "leave time for quiet and recovery.",
}

# A planet in an angular house of the solar return: ANGULAR[planet][house]
ANGULAR = {
    "Mercury": {
        1: "Mercury in the first house of the solar return makes this a year of thoughts and words: you talk, ask "
           "and learn more. Good for study, writing and new contacts.",
        4: "Mercury in the fourth house of the solar return brings conversations and plans home: a lot of thinking "
           "about family, where you live or a move. It helps to talk openly with the people close to you.",
        7: "Mercury in the seventh house of the solar return strengthens dialogue in relationships: agreements, "
           "contracts and conversations with a partner matter especially.",
        10: "Mercury in the tenth house of the solar return turns your thoughts and words to your career: "
            "negotiations, presentations, writing and work-related learning become important.",
    },
    "Venus": {
        1: "Venus in the first house of the solar return adds charm and ease to the year: you want beauty, harmony "
           "and pleasant meetings. A good time to look after yourself with love.",
        4: "Venus in the fourth house of the solar return fills home and family with warmth: you want cosiness, "
           "harmony with the people close to you and beauty in your own space.",
        7: "Venus in the seventh house of the solar return favours relationships: love, partnership and "
           "cooperation come more easily, and important meetings are possible.",
        10: "Venus in the tenth house of the solar return brings goodwill and support to your career: people notice "
            "and value your taste and your ability to get on with others.",
    },
    "Mars": {
        1: "Mars in the first house of the solar return gives the year energy and determination: you want to act, "
           "stand up for what's yours and take on new things. It helps to give this strength an outlet in movement "
           "so it doesn't turn into haste.",
        4: "Mars in the fourth house of the solar return brings energy into home matters: renovation, a move or "
           "active changes in the family. It's worth gently keeping an eye on tension with the people close to "
           "you.",
        7: "Mars in the seventh house of the solar return livens up relationships: more passion, but also more "
           "arguments. An honest, open conversation helps turn the tension into shared action.",
        10: "Mars in the tenth house of the solar return directs your energy to your career: this is a year of "
            "ambition, competition and decisive steps towards your goals.",
    },
    "Jupiter": {
        1: "Jupiter in the first house of the solar return opens a year of optimism and new opportunities: more "
           "self-belief and a wish to grow. It's worth seizing chances while remembering moderation.",
        4: "Jupiter in the fourth house of the solar return gives your home more room: better living conditions, a "
           "new family member or a deeper sense of safety are possible.",
        7: "Jupiter in the seventh house of the solar return favours partnership: successful alliances, support "
           "from others and new relationships that widen your world.",
        10: "Jupiter in the tenth house of the solar return supports your career: growth, recognition and new "
            "professional opportunities. A good year to aim higher.",
    },
    "Saturn": {
        1: "Saturn in the first house of the solar return makes the year more serious: more responsibility, "
           "maturity and need for self-discipline. What you build this year will become a solid foundation.",
        4: "Saturn in the fourth house of the solar return asks you to strengthen your foundations: responsibility "
           "for home or family, putting your living space and your inner support in order.",
        7: "Saturn in the seventh house of the solar return tests relationships for strength: honesty, agreements "
           "and mature decisions matter. What survives this year will become more reliable.",
        10: "Saturn in the tenth house of the solar return means a year of serious work on your career: more "
            "duties, but also a chance to consolidate what you've achieved.",
    },
    "Uranus": {
        1: "Uranus in the first house of the solar return brings a year of change and freedom: you want to renew "
           "yourself, your image and your way of life. The unexpected this year nudges you to live the way you "
           "want rather than the way you're used to.",
        4: "Uranus in the fourth house of the solar return can change the way your household runs. A move, new "
           "circumstances in the family or a wish for more freedom in your own space are possible.",
        7: "Uranus in the seventh house of the solar return brings surprises into relationships: new people, "
           "changes in partnership and a need for more freedom alongside others.",
        10: "Uranus in the tenth house of the solar return can change your professional path: unexpected "
            "opportunities, new directions and a wish to work in your own way.",
    },
    "Neptune": {
        1: "Neptune in the first house of the solar return makes the year more sensitive and dreamy: more "
           "inspiration and intuition, fewer clear boundaries. It helps to save your strength and trust your inner "
           "sense.",
        4: "Neptune in the fourth house of the solar return wraps home and family in a subtle atmosphere. More need "
           "for solitude and harmony, while some household questions may stay unresolved.",
        7: "Neptune in the seventh house of the solar return gives relationships romance and compassion: it matters "
           "to see the person next to you as they are, not only as you'd like to see them.",
        10: "Neptune in the tenth house of the solar return invites you to look for meaning and inspiration in your "
            "work: good for creative and caring professions, and it helps to clarify your goals from time to "
            "time.",
    },
    "Pluto": {
        1: "Pluto in the first house of the solar return makes this a year of deep renewal. The way you see "
           "yourself changes, and you gain more inner strength.",
        4: "Pluto in the fourth house of the solar return touches your roots: family stories, home and your deepest "
           "sense of safety change from the ground up.",
        7: "Pluto in the seventh house of the solar return makes relationships more intense. Questions of trust, "
           "power and intimacy come to the surface, and relationships can change deeply.",
        10: "Pluto in the tenth house of the solar return can deeply change your career and your place in the "
            "world: this is a year of influence, responsibility and rethinking your goals.",
    },
}

# --- aspects of the solar return to the birth chart ---------------------------------------------------------------
NATAL_TITLE = "The solar return and your birth chart"
NATAL_INTRO = ("Aspects within 3° from the planets of the solar return to the planets and points of your birth chart. "
               "They show which sides of your nature this year touches most. The solar return Sun stands in its "
               "natal place every year, and Uranus, Neptune and Pluto move slowly and are described under transits. "
               "So these solar return points are included here: the Moon, Mercury, Venus, Mars, Jupiter, Saturn, "
               "the Ascendant and the MC.")
NATAL_NONE = ("This year the planets of the solar return make no close aspects to your birth chart. The year runs "
              "more evenly, and its themes unfold more through the houses of the solar return.")
YEAR_RULER_HOUSE = {
    1: "The ruler of the year in the first house of the solar return brings the focus back to you: the year calls "
       "for personal decisions, care for your body and perhaps a new style. In practice: Set your own goals for the "
       "year and don't put off what you've long wanted to start on your own.",
    2: "The ruler of the year in the second house of the solar return: the year revolves around money, earnings, "
       "possessions and self-esteem. In practice: Make a financial plan for the year and invest in skills people "
       "are glad to pay you for.",
    3: "The ruler of the year in the third house of the solar return: the year is full of conversations, learning, "
       "short trips and dealings with siblings or neighbours. In practice: Sign up for a short course or take up "
       "writing, and check documents and agreements carefully.",
    4: "The ruler of the year in the fourth house of the solar return: the main events of the year concern home, "
       "family, where you live and your parents. In practice: Plan what needs doing at home and time with your "
       "family, and set up a calm spot at home for yourself.",
    5: "The ruler of the year in the fifth house of the solar return: the year is about joy, creativity, love and "
       "children. In practice: Set aside time for a hobby or a creative project and allow yourself fun without "
       "guilt.",
    6: "The ruler of the year in the sixth house of the solar return: the year revolves around work, routine and "
       "health. In practice: Sort out your daily schedule, have preventive check-ups and put your work matters in "
       "order.",
    7: "The ruler of the year in the seventh house of the solar return: the year runs through partnership — "
       "marriage, business alliances, deals and sometimes open disagreements. In practice: Make clear agreements "
       "in writing, and if you're in a relationship, talk through your shared plans for the year.",
    8: "The ruler of the year in the eighth house of the solar return: the year touches shared money, loans, "
       "intimacy and deep change. In practice: Put your debts and shared finances in order and let go of what "
       "has already ended.",
    9: "The ruler of the year in the ninth house of the solar return: the year calls you to learn, travel and "
       "reconsider your views. In practice: Plan a trip or a course and look for a teacher or a book that widens "
       "your view of the world.",
    10: "The ruler of the year in the tenth house of the solar return: the year is about career, status and visible "
        "achievements. In practice: Set a professional goal for the year and be ready to take on more "
        "responsibility.",
    11: "The ruler of the year in the eleventh house of the solar return: the year runs through friends, teams and "
        "plans for the future. In practice: Join communities and shared projects, and name one dream you want to "
        "bring closer this year.",
    12: "The ruler of the year in the twelfth house of the solar return: the year is quieter and turned more "
        "inwards — rest, taking stock, working through feelings. In practice: Plan more time for recovery and "
        "finish old tasks rather than taking on a lot of new ones at once.",
}

SUN_STEP = {
    1: "In practice: Choose one personal goal for the year — your body, your style, a new venture — and start on it "
       "in the first month after your birthday.",
    2: "In practice: Decide how much you want to earn and save this year, and look at what people are most willing "
       "to pay you for.",
    3: "In practice: Make a habit of learning something new every week and writing down your thoughts, and don't "
       "put off important conversations.",
    4: "In practice: Devote the year to making your home comfortable and to your family relationships — even a "
       "small repair or a shared dinner counts.",
    5: "In practice: Start the creative project or hobby you've long put off, and do something just for joy every "
       "week.",
    6: "In practice: Choose two or three healthy habits for the year — sleep, movement, food — and bring them in "
       "gradually.",
    7: "In practice: Give attention to relationships and agreements — if you have a partner, talk through what you "
       "both expect from this year.",
    8: "In practice: Review shared finances, debts and insurance, and let yourself let go of what has run its "
       "course.",
    9: "In practice: Plan a trip or a course that widens your horizons, and write down what you believe in at the "
       "start of the year.",
    10: "In practice: Put a professional goal for the year into words and show your results to the people your "
        "growth depends on.",
    11: "In practice: Find like-minded people — a club, a team, a community — and write down one dream you want to "
        "bring closer by your next birthday.",
    12: "In practice: Leave more free time in your calendar, take stock of the last few years and save your strength "
        "for the new cycle.",
}

MOON_STEP = {
    1: "In practice: On tired days don't take on extra, and tell people plainly what you need right now.",
    2: "In practice: Keep a small financial cushion — this year it's especially reassuring — and don't buy things "
       "to chase away sadness.",
    3: "In practice: Talk about your feelings with the people close to you or keep a journal — that way this "
       "year's emotions become clearer.",
    4: "In practice: Spend more time at home and with your family, and if you can, set up a spot at home just for "
       "yourself.",
    5: "In practice: Give yourself small pleasures every week — a walk, something creative, time with children or "
       "with someone you love.",
    6: "In practice: Watch your sleep and your eating — this year your body is the first to show that you're having "
       "a hard time emotionally.",
    7: "In practice: Tell the people close to you plainly what you're missing, and don't expect your mood to be "
       "guessed without words.",
    8: "In practice: For frank conversations choose people you truly trust, and give yourself time for strong "
       "feelings.",
    9: "In practice: When things feel cramped, change your surroundings — a trip or even a new route home brings "
       "back your balance.",
    10: "In practice: Keep work worries and personal ones apart, and don't let other people's opinions at work set "
        "your mood.",
    11: "In practice: Stay close to friends you feel warm with, and don't be afraid to ask for support.",
    12: "In practice: Write anxious thoughts down on paper before sleep, and make important decisions during the day "
        "when you're rested.",
}

# The Moon phase of the solar return: the Moon–Sun angle (eight phases of 45°, as in the birth chart)
SR_PHASE_TITLE = "The Moon phase of the solar return: {name}"
SR_PHASE_LINE = "The solar return Moon has travelled {angle}° of its cycle from the New Moon (the full cycle is 360°)."
SR_PHASE = [
    ("a New Moon year", "The year is like the start of a new cycle: new plans appear, and the results will come "
                        "later. In practice: Start things and try them out without waiting for quick results."),
    ("a crescent year", "A year when the new is only just breaking through old habits and doubts. In practice: "
                        "Protect your plans from other people's criticism and take small steps every day."),
    ("a first quarter year", "A year of action and decisions: you'll have to overcome obstacles and make choices. "
                             "In practice: Don't put off important decisions, and break big changes down into "
                             "concrete steps."),
    ("a gibbous year", "A year of refining: what you've already started needs improving and patience. In practice: "
                       "Bring your tasks into shape, but decide in advance when it will be «good enough»."),
    ("a Full Moon year", "The Moon and the Sun of the solar return stand opposite each other: the year brings "
                         "results, clarity and encounters in which a lot becomes visible. In practice: Take stock, "
                         "show what you've done and look for a balance between your own wishes and the needs of the "
                         "people close to you."),
    ("a disseminating year", "A year for sharing experience: teaching, telling, passing on what you've done. In "
                             "practice: Shape your experience into something you can share — a lesson, a text, a "
                             "piece of advice."),
    ("a last quarter year", "A year of reassessment: old beliefs and tasks no longer fit, and you want change. In "
                            "practice: Review your commitments and drop what is no longer yours."),
    ("a balsamic year", "The solar return Moon is finishing its cycle before a new New Moon: this is a year of "
                        "completing a cycle, quiet and preparing for something new. In practice: Finish what "
                        "you've started, rest and listen to the ideas that appear in the quiet."),
]

# Planets on the angles of the solar return: a practical step
ANGULAR_STEP = {
    "Mercury": "In practice: This year check documents and agreements carefully and write ideas down while they're "
               "fresh.",
    "Venus": "In practice: Plan get-togethers, celebrations and beauty in everyday life — this year they support "
             "you more than usual.",
    "Mars": "In practice: Give your energy an outlet in sport or physical work, and don't make decisions in anger.",
    "Jupiter": "In practice: Make use of opportunities, but check promises against the numbers and don't take on "
               "too much.",
    "Saturn": "In practice: Take on responsibility gradually, plan with time to spare and don't forget to rest.",
    "Uranus": "In practice: Leave room in your plans for surprises, and don't tear down the old before the new has "
              "appeared.",
    "Neptune": "In practice: Check the facts before you trust, and give your imagination an outlet in creativity or "
               "music.",
    "Pluto": "In practice: Notice what is asking for deep change, and change it consciously, step by step, rather "
             "than by force.",
}

# The main tip of an aspect when texts_solar_art_en.MAIN_STEP has none
SR_STEP = {
    "Moon": {
        "conj": "In practice: Listen carefully to your feelings about this and don't hide them from the people close "
                "to you.",
        "soft": "In practice: Lean on this support when you're tired — it's easier for you to recover here.",
        "hard": "In practice: When your emotions run high, pause and look after your sleep and calm first.",
    },
    "Mercury": {
        "conj": "In practice: Write down your thoughts and ideas — this year they're especially to the point.",
        "soft": "In practice: Use the ease you have in conversation and learning to agree on what matters.",
        "hard": "In practice: Ask again and clarify before drawing conclusions, and don't argue in a hurry.",
    },
    "Venus": {
        "conj": "In practice: Bring beauty and pleasant meetings into your life — this year they fill you up.",
        "soft": "In practice: Use the year for making peace, meeting people and everything that brings pleasure.",
        "hard": "In practice: Work out honestly what you want before giving in for the sake of peace or spending "
                "money on a whim.",
    },
    "Mars": {
        "conj": "In practice: Take things on energetically, but give yourself a physical outlet so the drive doesn't "
                "turn into irritability.",
        "soft": "In practice: Determination works well this year — start what you've long put off.",
        "hard": "In practice: In arguments pause before you answer, and channel the tension into sport or work.",
    },
    "Jupiter": {
        "conj": "In practice: Open up to new opportunities, but make sure you don't promise too much.",
        "soft": "In practice: Say «yes» to the chances that come along — this year they often work out.",
        "hard": "In practice: Keep a sense of proportion, because it's easy to overdo things — both spending and "
                "expectations.",
    },
    "Saturn": {
        "conj": "In practice: Take on responsibility gradually and plan with time to spare.",
        "soft": "In practice: Build for the long term — this year effort gives lasting results.",
        "hard": "In practice: Don't demand everything of yourself at once; break the task into steps and mark each "
                "one.",
    },
    "Ascendant": {
        "conj": "In practice: Show this part of yourself openly — this year people notice it at first glance.",
        "soft": "In practice: Make use of how easy it is to show this side of you this year, and try new things.",
        "hard": "In practice: Notice where the style of the year clashes with how you usually behave, and look for a "
                "middle ground rather than extremes.",
    },
    "Medium_Coeli": {
        "conj": "In practice: Link this side of you with your work or your public role — this year it can become "
                "part of your career.",
        "soft": "In practice: Use this support for professional steps and visible achievements.",
        "hard": "In practice: Look for ways to combine the demands of work with this part of yourself, and don't "
                "sacrifice one for the other.",
    },
}

