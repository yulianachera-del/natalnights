"""Solar return in the practical manner, in English (22.12.2026): the texts of texts_solar_art.py that the reading
shows, with the same keys and shape.

An aspect paragraph is one chain of reasons: where the solar return point stands and what it brings there
(texts_solar_more_en.SOURCE_TEXT) → which of your points it is linked with and which side of it → «So when {CAUSE},
{EFFECT}» → in which life situations it shows. CAUSE and EFFECT combine in any pair, so the fragments start with a
small letter and have no full stop: CAUSE is a clause after «when», EFFECT is the main clause.
"""

# Points without a house of their own: the solar return Ascendant and MC set the style of the year.
SOURCE_ANGLE = {
    "Ascendant": "The solar return Ascendant {loc} sets the style of the year: you act {style}.",
    "Medium_Coeli": "The solar return MC {loc} shows your path to this year's goals. You move towards them {style}.",
}
RESULT = "So when {cause}, {effect}."
CAUSE = {
    "Moon": {"conj": "you listen to your feelings",
             "soft": "you look after your peace of mind",
             "hard": "your mood swings and your own needs get put off until later"},
    "Mercury": {"conj": "you read, think and talk a lot",
                "soft": "you learn, ask questions and come to agreements",
                "hard": "your thoughts are scattered or people misunderstand you"},
    "Venus": {"conj": "there is more warmth and beauty in your life",
              "soft": "you allow yourself joy and closeness",
              "hard": "your wishes and your relationships pull you in different directions"},
    "Mars": {"conj": "you act decisively",
             "soft": "you get down to things without needless hesitation",
             "hard": "you rush or get drawn into arguments"},
    "Jupiter": {"conj": "you open up to new opportunities",
                "soft": "you boldly make use of chances",
                "hard": "you take on too much"},
    "Saturn": {"conj": "you take on more responsibility",
               "soft": "you act consistently and to a plan",
               "hard": "you run into limits or delays"},
    "Ascendant": {"conj": "you take on the new style of the year",
                  "soft": "you act in the spirit of this year",
                  "hard": "the new style of the year doesn't match your usual manner"},
    "Medium_Coeli": {"conj": "you take on a new role or set a professional goal",
                     "soft": "you openly show the results of your work",
                     "hard": "your work demands something different from what you're used to"},
}
EFFECT = {
    "Sun": {"conj": "your will and your wish to show yourself come to the fore",
            "soft": "it's easier for you to show yourself and stand firmly by your choices",
            "hard": "it's harder for you to stand up for your own choices and stay yourself"},
    "Moon": {"conj": "your need for warmth, safety and home becomes especially noticeable",
             "soft": "you feel calmer inside and find support more easily",
             "hard": "it's harder for you to calm down and feel supported"},
    "Mercury": {"conj": "your mind and your speech become especially lively",
                "soft": "it's easier for you to think clearly and find the right words",
                "hard": "it's harder for you to concentrate and make a balanced decision"},
    "Venus": {"conj": "love and your sense of your own worth become especially important",
              "soft": "it's easier for you to get close to people and value yourself",
              "hard": "it's harder for you to understand what you want in relationships and what you value"},
    "Mars": {"conj": "your wish to get what you want grows stronger",
             "soft": "it's easier for you to go after what you want and not give up halfway",
             "hard": "it's harder for you to hold back irritation and direct your energy towards your goal"},
    "Jupiter": {"conj": "your belief in yourself and your wish to grow get stronger",
                "soft": "it's easier for you to grow and believe in success",
                "hard": "it's harder for you to assess opportunities soberly and stop in time"},
    "Saturn": {"conj": "your need for clear boundaries and long-term plans becomes especially noticeable",
               "soft": "it's easier for you to hold your boundaries and see long tasks through",
               "hard": "it's harder for you to cope with the load and stick to your plans"},
    "Uranus": {"conj": "your wish for freedom and change grows stronger",
               "soft": "it's easier for you to try new things and live your own way",
               "hard": "you feel a stronger urge to break free and change everything abruptly"},
    "Neptune": {"conj": "your imagination and sensitivity sharpen",
                "soft": "it's easier for you to hear your intuition and find inspiration",
                "hard": "it's harder for you to tell a dream or a hunch from reality"},
    "Pluto": {"conj": "things that have long been waiting for change come to the surface",
              "soft": "it's easier for you to let go of the old and renew yourself",
              "hard": "it's harder for you to loosen control and accept change"},
    "Ascendant": {"conj": "it shows straight away in how you present yourself",
                  "soft": "it's easier for you to show yourself and start new things",
                  "hard": "it's harder for you to show yourself the way you'd like"},
    "Medium_Coeli": {"conj": "it immediately affects your career and your goals",
                     "soft": "it's easier for you to move towards your professional goals",
                     "hard": "it's harder for you to see where to go in your profession"},
}

STEP_MAIN = "Main thing"
# The first tip instead of texts_solar_en.SR_STEP where that one leaned on «this», «here» — unclear on its own.
MAIN_STEP = {
    "Moon": {"conj": "Put your feelings into words and don't hide them from the people close to you",
             "soft": "When you're tired, go back to the people and activities that make you feel calm",
             "hard": "When there are too many emotions, pause and look after your sleep and calm first"},
    "Mercury": {"conj": "Write down thoughts and ideas as soon as they come: this year they're especially to the "
                        "point"},
    "Venus": {"conj": "Bring beauty and pleasant meetings into everyday life — this year they fill you up"},
    "Mars": {"conj": "Take things on energetically, but give yourself a physical outlet so the drive doesn't turn "
                     "into irritability",
             "soft": "Start the task you've long put off: this year determination pays off"},
    "Jupiter": {"conj": "Say yes to new opportunities, but don't promise more than you can manage",
                "soft": "Say «yes» to the chances that feel right to you — this year they often work out",
                "hard": "Decide in advance on a limit for spending and promises, and don't go past it"},
    "Saturn": {"conj": "Take on new responsibility gradually and plan with time to spare",
               "soft": "Choose one long-term project and give it time every week: regularity will bring a lasting "
                       "result"},
    "Ascendant": {"conj": "Don't hide your strengths: this year people notice them at first glance",
                  "soft": "Take on new things and show people what you can do — this year it comes easily"},
    "Medium_Coeli": {"conj": "Think about which of your talents could become part of your career, and take the "
                             "first step",
                     "hard": "Decide with yourself what you're not willing to sacrifice for work, and stick to it"},
}
# The second tip for the same point and nature: the first one has already been given above in the section.
SPARE_STEP = {
    "Moon": {"conj": "Every evening write down in one sentence what you felt that day",
             "soft": "Repeat what calms you and turn it into a weekly habit",
             "hard": "Before answering on emotion, check whether you've slept and eaten"},
    "Mercury": {"conj": "Choose one topic for the year and read at least three books about it",
                "soft": "Plan the conversation you've been putting off and write down three main points for it",
                "hard": "Confirm important agreements in writing"},
    "Venus": {"conj": "Tell the people close to you more often what exactly you value in them",
              "soft": "Plan a few get-togethers this year with people you feel good around",
              "hard": "Before a big purchase or promise, wait a day"},
    "Mars": {"conj": "Choose one goal and write the rest of your bold ideas down for later",
             "soft": "Set yourself a deadline and tell someone you trust about it",
             "hard": "Build spare time into your plans so you don't act in a hurry"},
    "Jupiter": {"conj": "This year try one thing you never dared to do before",
                "soft": "Make a list of the year's opportunities and pick one from it every quarter",
                "hard": "Before agreeing to something new, decide what you'll give up"},
    "Saturn": {"conj": "Write out your commitments and keep the ones you're truly ready to answer for",
               "soft": "Set goals for the whole year and break them down into monthly steps",
               "hard": "Move deadlines where they're unrealistic, and ask for help"},
    "Ascendant": {"conj": "Update something in your image so it matches the new year",
                  "soft": "Meet new people: this year it's easy for you to make a good impression",
                  "hard": "Ask someone close to you to tell you what has changed in you this year"},
    "Medium_Coeli": {"conj": "Write your professional goal for the year in one sentence and keep it in front of you",
                     "soft": "Tell someone your growth depends on about your results",
                     "hard": "Talk to whoever you work with or for about what's expected of you this year"},
}
# The third and further: a tip from your own point (soft and conj — «open»).
NATAL_STEP = {
    "Sun": {"open": "Choose one task where people can see the real you, and see it through to a result",
            "hard": "Once a month check your plans against what you yourself want"},
    "Moon": {"open": "Set up a spot at home where you feel calm",
             "hard": "Agree with the people you live with on a time when nobody disturbs you"},
    "Mercury": {"open": "Take a short course and put what you learn into practice straight away",
                "hard": "Make difficult decisions on paper: write down all the pros and cons"},
    "Venus": {"open": "Set aside an amount in your budget for what brings you joy",
              "hard": "Write down what is non-negotiable for you in relationships and where you're ready to give way"},
    "Mars": {"open": "Choose a regular form of exercise you enjoy",
             "hard": "When you're angry, go for a walk first and come back to the conversation afterwards"},
    "Jupiter": {"open": "Plan a trip or a course that will widen your outlook",
                "hard": "Check big plans against the numbers: how much they cost in money and time"},
    "Saturn": {"open": "Decide what you're saying «no» to this year, and stick to it",
               "hard": "Spread your workload and keep one free evening a week"},
    "Uranus": {"open": "Once a month try something completely unusual for you",
               "hard": "Start changes with a small step that's easy to undo"},
    "Neptune": {"open": "Find time for music, drawing or other creativity with no particular aim",
                "hard": "Before you believe a promise, ask for facts and deadlines"},
    "Pluto": {"open": "Get rid of one thing or habit that has long outlived its use",
              "hard": "Name one thing you can't control and try to let it go"},
    "Ascendant": {"open": "Take on one new venture in your own name",
                  "hard": "Before an important meeting, decide what impression you want to leave"},
    "Medium_Coeli": {"open": "Update your CV or portfolio and show it to the right people",
                     "hard": "Write down what truly matters to you in your work and what is only habit"},
}
# The fourth: when the tip from your point has already been given in the section too.
NATAL_SPARE = {
    "Sun": {"open": "Write down what you're proud of this year and tell the people close to you about it",
            "hard": "Before agreeing to someone else's request, ask yourself whether you really want to"},
    "Moon": {"open": "Start a family or home tradition that's nice to look forward to",
             "hard": "Ask the people close to you plainly for the support you need"},
    "Mercury": {"open": "Tell someone about something you've recently learned: that way it sticks better",
                "hard": "Turn off notifications when you need to concentrate"},
    "Venus": {"open": "Invite someone you'd like to get closer to for a get-together",
              "hard": "Make a list of what you value in yourself and reread it when you doubt yourself"},
    "Mars": {"open": "Write down a goal for the month and take one step towards it every week",
             "hard": "Take on tasks one at a time: finish one before starting the next"},
    "Jupiter": {"open": "Find someone who has already achieved what you want, and ask them about their path",
                "hard": "Put aside a small sum in case a big plan turns out to cost more"},
    "Saturn": {"open": "Finish one task that has long been waiting to be completed",
               "hard": "Review the deadlines of your plans and allow more time for each"},
    "Uranus": {"open": "Change one familiar routine in your day and see whether it works better",
               "hard": "Before an abrupt decision, wait a week and check whether the wish is still there"},
    "Neptune": {"open": "Write down dreams and hunches, and later check which of them came true",
                "hard": "Talk an important idea through with someone who thinks soberly"},
    "Pluto": {"open": "Sort through old things or papers and keep only what you need",
              "hard": "Hand one task you're used to controlling to someone else, and don't check every step"},
    "Ascendant": {"open": "Be the first to start a conversation with new people",
                  "hard": "Ask someone close to you what first impression you make"},
    "Medium_Coeli": {"open": "Talk about the next step in your profession with someone whose experience you value",
                     "hard": "Compare two possible directions for your work: write down what each would give you "
                             "in a year"},
}

# --- «The tone of the year» as one item -------------------------------------------------------------------------
TONE_TITLE = "The solar return Ascendant {loc}, in your {h} natal house"
TONE_HOUSE = "The solar return Ascendant falls in your {h} natal house. {text}"
SIGN_INST = {"Ari": "Aries", "Tau": "Taurus", "Gem": "Gemini", "Can": "Cancer", "Leo": "Leo", "Vir": "Virgo",
             "Lib": "Libra", "Sco": "Scorpio", "Sag": "Sagittarius", "Cap": "Capricorn", "Aqu": "Aquarius",
             "Pis": "Pisces"}
RULER = ("The ruler of the year is {planet}, because it rules {sign}, the sign of the solar return Ascendant. In the "
         "solar return {planet} stands {loc}, in the {h} house, so {text}")
RULER_FIRST_HOUSE = "the focus comes back to you: "        # the 1st house: in the table this stands before the colon
STEP_RULER = "The ruler of the year in the {h} house"
STEP_TONE_BOTH = "The ruler of the year and the Ascendant both point to the {h} house"
TONE_BOTH = "One tip covers both: {step}"      # the ruler's house = the natal house of the Ascendant
STEP_TONE_HOUSE = "The Ascendant in the {h} natal house"
TONE_HOUSE_STEP = {
    1: "Update one thing about your image and take on one new venture in your own name.",
    2: "Choose a skill that could bring in income, and get paid for it at least once during the year.",
    3: "Choose one course or communication skill (writing, speaking, a language) and see it through to a result.",
    4: "Plan one concrete change at home and regular time with your family.",
    5: "Put weekly time for a hobby or creativity in your calendar.",
    6: "Choose one healthy habit and keep it up for at least three months.",
    7: "Once a month talk with a partner or a colleague about what's going well between you and what's worth "
       "changing.",
    8: "Make a list of shared money, debts and agreements and put it in order.",
    9: "Plan one trip or course and set the date straight away.",
    10: "Decide on one professional result for the year and the person you'll show it to.",
    11: "Join one community or team and go along at least a few times.",
    12: "Keep one evening a week free of tasks, and write down what you want to finish this year.",
}

# --- the Sun, the Moon, the angles --------------------------------------------------------------------------------
SUN_TITLE = "The solar return Sun in the {h} house"
STEP_SUN = "The solar return Sun in the {h} house"

STEP_MOON_SIGN = "The solar return Moon {loc}"
STEP_MOON_HOUSE = "The solar return Moon in the {h} house"
STEP_PHASE = "The rhythm of the year"
MOON_SIGN_STEP = {
    "Ari": "When tension builds up, let it out through movement before you speak or decide.",
    "Tau": "Write down three simple things that calm you, and make time for at least one of them every day.",
    "Gem": "Once a week meet or call someone you can easily talk to about anything.",
    "Can": "Plan evenings at home in advance, and time with the people you feel at ease with.",
    "Leo": "Share what you create with people who know how to be happy with you.",
    "Vir": "When you feel anxious, put one small thing in order and stop there.",
    "Lib": "When something troubles you in a relationship, say so calmly, without waiting for the right moment.",
    "Sco": "Choose one person you can talk to frankly, and don't carry the heavy stuff alone.",
    "Sag": "Plan at least one trip or new experience for every season.",
    "Cap": "Plan rest as seriously as work, and let the people close to you help you.",
    "Aqu": "Keep some free space in your week and see friends who accept you as you are.",
    "Pis": "After busy days recover on your own: music, water or quiet will help most.",
}

ANGULAR_TITLE = "The solar return {planet} in the {h} house, {loc}"
STEP_ANGULAR = "The solar return {planet} in the {h} house"
# The style of the sign, tied to the theme of the planet: «In Aquarius these deep changes happen independently…».
ANGULAR_STYLE = {
    "Mercury": "{Loc} this year you think and speak {style}.",
    "Venus": "{Loc} this warmth shows itself {style}.",
    "Mars": "{Loc} this energy is expressed {style}.",
    "Jupiter": "{Loc} this growth happens {style}.",
    "Saturn": "{Loc} you carry this responsibility {style}.",
    "Uranus": "{Loc} these changes happen {style}.",
    "Neptune": "{Loc} this sensitivity shows itself {style}.",
    "Pluto": "{Loc} these deep changes happen {style}.",
}

FRAGMENT_TABLES = ("CAUSE", "EFFECT", "SPARE_STEP", "NATAL_STEP", "NATAL_SPARE", "MAIN_STEP", "TONE_BOTH",
                   "SIGN_INST", "RULER_FIRST_HOUSE", "TONE_HOUSE_STEP", "MOON_SIGN_STEP", "STEP_RULER", "STEP_PHASE")
