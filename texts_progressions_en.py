"""«Progressions» in English (22.12.2026): the same tables as texts_progressions.py, with the same keys and shape,
written anew in English (not machine-translated) in the voice of .claude/skills/natal-texts-voice.

Practical manner. The tips are global — for the years a position lasts: a habit, a goal, a standing rule (the user's
decision of 07.12.2026). A tip for a change that is still ahead appears only when it is less than a year away.
Steps start with a capital letter and end with a full stop, as everywhere in the English reading.
"""

TITLE = "Progressions"
OVERVIEW_LABEL = "Date and summary"
LEAD = "Your birth chart, moved forward one day for each year of life."
BUTTON = "Calculate progressions"
SPINNER = "Calculating progressions..."
DAY_LABEL = "Progressions for"
DAY_HELP = "The progressed chart for this date: one day after your birth stands for one year of your life."
EMPTY = (f"Choose a date and press “{BUTTON}”. The parts — the progressed Moon and the changes of sign — will appear "
         "in the left panel.")
WHEEL_TAB = "Double wheel"
DAYS_AFTER = "{days} after"
SAME_DAY = "on the very day of"
WHEEL_NOTE = "The inner wheel is your birth chart; the outer one is the progressed chart for {date}."
MOON_TAB = "Progressed Moon"
INGRESS_TAB = "Changes of sign"

INTRO = ("Progressions are your birth chart moved forward one day for each year of life. For {day}, we take the sky "
         "of {eph}, {days} your birth. Such a chart changes slowly, so it shows the mood and tasks of several years "
         "rather than the events of a single day. The Moon moves fastest, which is why it's the place to start.")
ACCURACY = ("The progressed chart is calculated by an astronomical library using the “day for a year” rule (a year "
            "is 365.24219 days). The house of the progressed Moon is counted by the houses of your birth chart. The "
            "dates of changes are accurate to within a day.")

# --- The progressed Moon ----------------------------------------------------------------------------------------
MOON_INTRO = ("The progressed Moon moves fastest: about 12–15° a year. It shows what you need emotionally in these "
              "particular years, and it changes sign roughly once every two and a half years.")
MOON_SIGN_TITLE = "Progressed Moon {loc}"
MOON_SIGN_FACT = ("Since {since}, your progressed Moon has been moving through {inst}, and around {until}, it will move "
                  "into {next_acc}.")
MOON_SIGN_FACT_OPEN = "Since {since}, your progressed Moon has been moving through {inst}."
MOON_SIGN_FACT_BIRTH = ("Since your birth, your progressed Moon has been moving through {inst}, and around {until}, it "
                        "will move into {next_acc}.")
MOON_SIGN_STEP_LABEL = "Moon {loc}, until {until}"
MOON_SIGN_STEP_LABEL_OPEN = "Moon {loc}"

# What the Moon looks for in the sign (two sentences: «…, so …» and «As a result, …») and a tip for the years.
MOON_SIGN = {
    "Ari": ("Aries seeks movement and independence, so you may want to act faster and decide without asking for "
            "advice. As a result, it's easier to start new things, but you may have less patience for slow tasks.",
            "Set one personal goal for these two years that you can reach on your own, and take a visible step "
            "towards it every month."),
    "Tau": ("Taurus looks for stability and tangible results, so it may matter more to you that life feels "
            "predictable and comfortable. As a result, it's easier to save your energy and see things through.",
            "Start a weekly habit that gives your body calm — a walk, unhurried sleep or slow cooking — and keep it "
            "up the whole time."),
    "Gem": ("Gemini looks for new knowledge and conversations, so you may want more talking, reading and short "
            "trips. As a result, your thoughts move faster, but your attention scatters more easily too.",
            "Choose one subject you want to learn over these years, and set aside regular time for it every week."),
    "Can": ("Cancer looks for safety and closeness, so it may matter more to you to have a cosy space and people you "
            "can rely on. As a result, home and close ties give you more strength than usual.",
            "Create a regular home ritual of rest, such as an evening with nothing planned or a shared dinner with "
            "people close to you, and protect it every week."),
    "Leo": ("Leo looks for recognition and joy, so you may want to create, be seen and get a sincere response. "
            "As a result, it's easier to show yourself, but other people's indifference may hurt more.",
            "Take up a regular creative activity just for yourself — drawing, music or dance — and every few months "
            "show the result to people."),
    "Vir": ("Virgo looks for order and usefulness, so it may matter more to you to sort out your routine, work and "
            "health. As a result, small improvements make a noticeable difference, but you may also grow more "
            "demanding of yourself.",
            "Choose one useful habit for your health or work routine, bring it in gradually, and once a month note "
            "what you've already managed."),
    "Lib": ("Libra looks for balance and fair agreements, so it may matter more to you that your relationships feel "
            "fair and calm. As a result, it's easier to notice where you give more than you get and to talk it "
            "through calmly.",
            "Make it a rule to agree on shared tasks in advance, and once a month check whether duties in your "
            "relationships are evenly shared."),
    "Sco": ("Scorpio looks for depth and honesty, so small talk may satisfy you less, and strong feelings may come to "
            "the surface. As a result, it's easier to let go of what has run its course and to trust those who are "
            "truly there for you.",
            "Keep a feelings journal: once a week write down what touched you most and why, and reread your notes "
            "after a few months."),
    "Sag": ("Sagittarius looks for meaning and space, so you may want to travel, study and take a wider view of your "
            "own life. As a result, it's easier to find a new aim, but routine may feel more confining.",
            "Set one big goal for these years connected with study or travel, and make a plan with steps for every "
            "six months."),
    "Cap": ("Capricorn looks for reliability and results, so it may matter more to you to take on responsibility and "
            "build something for the long term. As a result, it's easier to be disciplined, but rest is easy to "
            "forget.",
            "Set one life or career goal for two years, break it into stages and check your progress every month, "
            "and plan your rest the same way you plan your work."),
    "Aqu": ("Aquarius looks for freedom and like-minded people, so you may want to change your usual way of life and "
            "be among people who share your ideas. As a result, it's easier to try new things, but restrictions may "
            "irritate you more.",
            "Join a community or project where people share your ideas, and take part regularly, at least once a "
            "month."),
    "Pis": ("Pisces looks for quiet and compassion, so it may matter more to you to have time for solitude, dreams "
            "and creativity. As a result, your sensitivity grows, and noise and rush may tire you faster.",
            "Bring in a daily quiet pause of 15–20 minutes, such as a walk, music or meditation, and keep it up the "
            "whole time."),
}
# The link with the sign of the natal Moon (elements by the library's signs)
MOON_SAME_SIGN = ("Your natal Moon is also {loc}, so these needs have been familiar to you since childhood and now "
                  "sound stronger.")
MOON_SAME_ELEMENT = ("In your birth chart the Moon is {loc}, also {element} sign, so the new mood doesn't clash with "
                     "your usual one but adds to it.")
MOON_FRIENDLY = ("In your birth chart the Moon is {loc}, and these signs combine well, so the new mood fits easily "
                 "into your usual one.")
MOON_OTHER = ("In your birth chart the Moon is {loc}, so the new mood differs from your usual one, and getting used "
              "to it takes time.")
ELEMENT_LOC = {"Fire": "a fire", "Earth": "an earth", "Air": "an air", "Water": "a water"}

MOON_HOUSE_TITLE = "Progressed Moon in the {h} house"
MOON_HOUSE_FACT = ("Since {since}, your progressed Moon has been moving through your {h} house, and around {until}, "
                   "it will move into the {nxt}.")
MOON_HOUSE_FACT_OPEN = "Since {since}, your progressed Moon has been moving through your {h} house."
MOON_HOUSE_FACT_BIRTH = ("Since your birth, your progressed Moon has been moving through your {h} house, and around {until}, "
                         "it will move into the {nxt}.")
MOON_SIGN_IN_HOUSE = "The Moon {loc} adds {need} to this."
MOON_HOUSE_STEP_LABEL = "Moon in the {h} house, until {until}"
MOON_HOUSE_STEP_LABEL_OPEN = "Moon in the {h} house"
# What the Moon in a sign adds to the house (continues «The Moon in Libra adds … to this»)
SIGN_NEED = {
    "Ari": "the wish to act on your own and without delay",
    "Tau": "a need for stability and tangible results",
    "Gem": "curiosity and the wish to talk everything through",
    "Can": "a need for warmth and protection",
    "Leo": "the wish to be noticed and sincerely appreciated",
    "Vir": "a need for order and useful work",
    "Lib": "a need for equal relationships and honest agreements",
    "Sco": "a need for depth and complete trust",
    "Sag": "the wish for space, movement and new meaning",
    "Cap": "a need for reliability and long-term plans",
    "Aqu": "a need for freedom and like-minded people",
    "Pis": "a need for quiet, compassion and imagination",
}
# What the house means for the progressed Moon (two sentences: «…, so …» and «That's why …») and a tip for the whole
# time in the house.
MOON_HOUSE = {
    1: ("The 1st house is about you yourself: your appearance, your manner and your first steps, so right now "
        "emotional support comes from being yourself. That's why you may want to refresh your look, your habits or "
        "the way you deal with people.",
        "Choose one change in yourself that you want to make stick over these years — a routine, a style or a new "
        "skill — and every month note how it's taking root."),
    2: ("The 2nd house is about money, belongings and your sense of self-worth, so right now your peace of mind may "
        "depend on financial stability. That's why it's easier to put your spending in order and notice what you do "
        "best.",
        "Start a monthly review of income and spending, and set one financial goal for these years, such as savings "
        "to cover a few months of living."),
    3: ("The 3rd house is about communication, learning and the people around you, so right now you may miss "
        "conversations and new knowledge. That's why it's easier to study, write and build ties with people nearby.",
        "Choose a short course or a subject to study on your own, and work on it regularly, at least twice a week."),
    4: ("The 4th house is about home, roots and inner peace, so right now emotional support comes from your own "
        "space. That's why you may want to make your home more comfortable, spend more time there or learn more about "
        "your family's history.",
        "Make a plan for improving your home over these years, and carry out one part of it every month."),
    5: ("The 5th house is about creativity, joy and hobbies, so right now you may miss what gives you pleasure. "
        "That's why it's easier to return to a hobby, to create and not to feel shy about your own joy.",
        "Bring in a regular activity just for pleasure, such as a creative hobby, and set aside time for it every "
        "week."),
    6: ("The 6th house is about daily work, routine and health, so right now your peace of mind may depend on "
        "well-ordered days. That's why it's easier to change your schedule and look after your body.",
        "Bring in one habit for your health — movement, sleep or food — and keep it up the whole time, noting the "
        "result once a month."),
    7: ("The 7th house is about partnership and one-to-one relationships, so right now it may matter especially who "
        "is by your side. That's why it's easier to build alliances and reach agreements, but loneliness may also "
        "feel sharper.",
        "Once a month, spend an evening with someone you have an important relationship with, personal or work, and "
        "talk about your shared plans."),
    8: ("The 8th house is about deep change, trust and shared resources, so right now strong feelings may come to the "
        "surface. That's why it's easier to let go of what has run its course and look honestly at your fears.",
        "Every few months, review what you're ready to give up — habits, things or commitments — and let go of one "
        "of them each time."),
    9: ("The 9th house is about travel, study and your outlook on life, so right now you may miss new experience and "
        "meaning. That's why it's easier to set off on a journey, begin serious study or rethink your beliefs.",
        "Set a goal for these years connected with study or travel, and take a step towards it every month."),
    10: ("The 10th house is about career, status and life goals, so right now achieving things and being recognised "
         "matter to you emotionally. That's why it's easier to take on responsibility and move forward "
         "professionally.",
         "Put a professional goal for these years into words, and once a quarter check how much closer you've "
         "come."),
    11: ("The 11th house is about friends, communities and plans for the future, so this is where you now look for "
         "emotional support. As a result, people who share your goals may grow closer to you.",
         "Write down a goal for the next two years, and regularly, at least once a month, spend time with people who "
         "share your interests."),
    12: ("The 12th house is about quiet, rest and your inner life, so right now you may miss time alone. That's why "
         "it's easier to let go of the old, recover your strength and listen to yourself.",
         "Set aside regular time for solitude and recovery, at least one calm evening a week, and protect it from "
         "other tasks."),
}

# --- The phase (8 phases of 45°, as in the solar return) -----------------------------------------------------------
PHASE_NAME = ["New Moon", "Crescent Moon", "First Quarter", "Gibbous Moon", "Full Moon", "Disseminating Moon",
              "Last Quarter", "Balsamic Moon"]
PHASE_GEN = ["New Moon", "Crescent", "First Quarter", "Gibbous", "Full Moon", "Disseminating", "Last Quarter",
             "Balsamic"]
PHASE_TITLE = "Progressed Moon phase: {name}"
PHASE_FACT = ("The angle between the progressed Sun and Moon is now {angle}°: this is the {gen} phase, which lasts "
              "from {since}, to {until}.")
PHASE_FACT_OPEN = ("The angle between the progressed Sun and Moon is now {angle}°: this is the {gen} phase, which "
                   "has lasted since {since}.")
PHASE_FACT_BIRTH = ("The angle between the progressed Sun and Moon is now {angle}°: this is the {gen} phase you were "
                    "born in, and it lasts until {until}.")
PHASE_CYCLE = ("A full cycle of phases takes about 30 years, and the current one began with a progressed New Moon "
               "around {start}.")
PHASE_CYCLE_BIRTH = ("A full cycle of phases takes about 30 years, and the first progressed New Moon of your life "
                     "will come around {next}.")
PHASE_CYCLE_BIRTH_PAST = "A full cycle of phases takes about 30 years, and the current one began before you were born."
PHASE_NEXT = "Around {until}, the {gen} phase will begin."
PHASE_STEP_LABEL = "{gen} phase, until {until}"
PHASE_STEP_LABEL_OPEN = "{gen} phase"
# The meaning of the phase for the years (two sentences: «So …» and «As a result, …») and a tip.
PHASE = [
    ("So a new cycle begins: old goals lose their pull, and new ones are only taking shape. As a result, these years "
     "suit trying different things and listening to new wishes.",
     "Write down what you'd like to start in the coming years, and every six months review the list, keeping what "
     "still interests you."),
    ("So new plans face their first test from old habits and doubts. As a result, these years suit protecting the new "
     "and working on it regularly, without waiting for quick results.",
     "Set aside regular time each week for something you've started in recent years, and don't cancel it over small "
     "things."),
    ("So it's time for decisive action: your plans need to take shape, and old habits may hold you back. As a result, these "
     "years suit making decisions and laying the foundation for something new.",
     "Set a goal for these years, break it into stages, and finish at least one of them every month."),
    ("So what you've done needs refining: you can already see what worked and what still needs work. As a result, "
     "these years suit learning, polishing your skills and getting ready for results.",
     "Once a quarter, assess what already works in your main project and what doesn't, and choose one thing to "
     "improve."),
    ("So you can see where the efforts of recent years have led, and relationships with people come to the fore. "
     "As a result, these years bring clarity: it's easier to understand what worked and what didn't.",
     "Every six months, take stock of what you've done, and write down what matters most to you now."),
    ("So it's time to share your experience: what you've learned can help others. As a result, these years suit "
     "teaching, telling and passing on what you've done.",
     "Choose a way to share your knowledge regularly, such as mentoring, a blog or talks, and do it at least once a "
     "month."),
    ("So old goals may lose their meaning, and your views may change. As a result, these years suit rethinking your "
     "priorities and freeing yourself from what no longer fits.",
     "Every six months, review your commitments and habits, and give up one that no longer matches your goals."),
    ("So the cycle is coming to an end: these are years of taking stock, rest and quiet preparation for the new. "
     "As a result, it's easier to let go of the past, while new plans ripen inside.",
     "Set aside regular time for rest and reflection, and write down the ideas that come up: they'll be useful at the "
     "start of the new cycle."),
]

# --- Changes of sign ---------------------------------------------------------------------------------------------
INGRESS_INTRO = ("In progressions the Sun moves about 1° a year, so it changes sign once every 30 years. Mercury and "
                 "Venus move unevenly, and Mars and the slower planets move even more slowly. That's why each change "
                 "of sign is a background for many years.")
PROG = {"Sun": "progressed Sun", "Mercury": "progressed Mercury", "Venus": "progressed Venus",
        "Mars": "progressed Mars", "Jupiter": "progressed Jupiter", "Saturn": "progressed Saturn",
        "Uranus": "progressed Uranus", "Neptune": "progressed Neptune", "Pluto": "progressed Pluto"}
YOUR = {"Sun": "your", "Venus": "your"}                     # the rest — «your» too (the Ukrainian has genders)
PAST_GO = {"Sun": "moved", "Venus": "moved"}                # the rest — «moved»
PAST_BACK = {"Sun": "moved back", "Venus": "moved back"}    # the rest — «moved back»
ING_TITLE = "{planet} {loc} from {date}"
ING_PAST = "Around {date}, {your} {prog} {go} {old} {new}"
ING_PAST_BACK = "Around {date}, because of retrograde motion, {your} {prog} {back} {old} {new}"
ING_UNTIL = " and will stay there until {until}."
ING_STAYS = "and won't change sign again within 100 years of your birth."
ING_FUTURE = "Around {date}, your {prog} will move {old} {new}."
ING_FUTURE_BACK = "Around {date}, because of retrograde motion, your {prog} will move back {old} {new}."
ING_NOW = "So now {phrase}."
ING_THEN = "After the change, {phrase}."
ING_THEN_BACK = "After it moves back, {phrase}."
ING_STEP_LABEL = "{planet} {loc}, until {until}"
ING_STEP_LABEL_OPEN = "{planet} {loc}"
ING_STEP_LABEL_SOON = "{planet} {loc}, from {date}"
NO_CHANGE = "Within 100 years of your birth, {names} won't change sign: in progressions {it} {moves} very slowly."
NO_CHANGE_TITLE = "No change of sign"
TABLE_TITLE = "All changes of sign over 100 years"
TABLE_LINE = "{date} ({age}) — {planet}: {old} {new}{mark}"
TABLE_AHEAD = " — still ahead"
TABLE_BACK = " (retrograde)"
NONE_AT_ALL = "Within 100 years of your birth, no progressed planet changes sign."

GIST = {
    "Sun": "The Sun shows where you direct your life force.",
    "Mercury": "Mercury shows how you think and speak.",
    "Venus": "Venus shows what you enjoy and what you expect from the people close to you.",
    "Mars": "Mars shows how you act and what you go after.",
    "Jupiter": "Jupiter shows where you look for growth and meaning.",
    "Saturn": "Saturn shows where you learn responsibility.",
    "Uranus": "Uranus shows where you need freedom and renewal.",
    "Neptune": "Neptune shows what you dream of and where you look for inspiration.",
    "Pluto": "Pluto shows where deep changes happen in your life.",
}
# What changes with the new sign (continues «So now …» / «After the change, …») and a tip for the years.
PLANET_SIGN = {
    "Sun": {
        "Ari": ("courage and your own initiative come to the fore, and you feel less like waiting for anyone's "
                "permission",
                "Set yourself a big personal goal, and every year choose one bold step towards it."),
        "Tau": ("stability, physical calm and tangible results come to the fore, and rushing tires you faster",
                "Build a steady routine with time for both work and rest, and review it once a year."),
        "Gem": ("curiosity, learning and conversation come to the fore, and monotony tires you faster",
                "Make learning a permanent part of your life: every year master one new skill or subject."),
        "Can": ("home, the people close to you and a sense of safety come to the fore, and solid support matters "
                "more than new impressions",
                "Name a place or habit where you recover your strength, and keep time for it even in busy weeks."),
        "Leo": ("creativity, generosity and the wish to be seen come to the fore, and life without joy feels empty",
                "Find something through which you can express yourself, and show its result to people every year."),
        "Vir": ("usefulness, skill and care for your health come to the fore, and disorder bothers you more",
                "Choose a craft or skill you want to master, and work at it every week."),
        "Lib": ("relationships, cooperation and harmony come to the fore, and decisions come more easily together "
                "with others",
                "Make a habit of regular honest conversations with the people you live or work with about what "
                "matters to you."),
        "Sco": ("depth, trust and inner strength come to the fore, and the superficial no longer satisfies you",
                "Once a year, look at what in your life has run its course, and consciously let one thing go."),
        "Sag": ("the search for meaning, travel and a wider view of the world come to the fore, and narrow limits "
                "weigh on you",
                "Set a goal connected with travel or study, and take a big step towards it every year."),
        "Cap": ("responsibility, achievement and long-term plans come to the fore, and results matter more than "
                "praise",
                "Make a plan for several years ahead, and once a year check what has already come true."),
        "Aqu": ("freedom, new ideas and like-minded people come to the fore, and other people's rules feel more "
                "confining",
                "Find a community or project where your ideas are useful, and take part in it on a regular basis."),
        "Pis": ("compassion, imagination and the spiritual search come to the fore, and your need for quiet grows",
                "Take up a regular practice that fills you up — creativity, volunteering or meditation — and keep "
                "time for it every week."),
    },
    "Mercury": {
        "Ari": ("you think and speak faster and more directly, and you make decisions without long hesitation",
                "Make a habit of pausing briefly and checking the facts before an important reply."),
        "Tau": ("you think more slowly but more thoroughly, and practical knowledge sinks in better than theory",
                "Every year master one practical skill that gives a tangible result."),
        "Gem": ("your thoughts grow livelier and your interests wider: you want to know and discuss many different "
                "things",
                "Keep a notebook of ideas, and once a month pick one of them to develop."),
        "Can": ("you think more with your heart, and memories and feelings have a stronger say in your decisions",
                "Keep a journal and write in it at least once a week, to separate feelings from facts."),
        "Leo": ("your speech becomes more confident and personal: you want not only to explain your idea but to be "
                "heard",
                "At least every few months, tell people who don't know you yet about what you do."),
        "Vir": ("your thinking becomes more precise and attentive to detail, and clutter in your thoughts and tasks "
                "bothers you more",
                "Bring in weekly planning: at the end of each week, write down the main tasks for the next one."),
        "Lib": ("it's easier to see different points of view and reach agreements, but decisions may also take "
                "longer",
                "Before an important decision, make a habit of writing down the arguments for and against and "
                "discussing them with someone you trust."),
        "Sco": ("your thinking becomes deeper and more penetrating, and simple explanations no longer satisfy you",
                "Choose a subject you want to explore in depth, and give it regular time every week."),
        "Sag": ("your thoughts turn to big ideas, study and other cultures, and small details interest you less",
                "Set a goal of learning a language or a subject, and work at it regularly."),
        "Cap": ("your thinking becomes more practical and goal-focused, and your words more measured",
                "Make a plan for your learning or professional growth for several years, and check it once a "
                "quarter."),
        "Aqu": ("your thinking becomes more independent and bolder, and unusual ideas come more easily",
                "Exchange ideas regularly with people from other fields or with other views, for example in a club or "
                "community."),
        "Pis": ("your thinking becomes more imaginative and intuitive, and logic sometimes gives way to feeling",
                "Make a habit of writing ideas down at once, and reread them with a sober eye once a week."),
    },
    "Venus": {
        "Ari": ("in relationships you want more passion and honesty, and new experiences bring you joy",
                "Every month, allow yourself one new adventure: a new place, activity or acquaintance."),
        "Tau": ("you enjoy calm, comfort and physical pleasures, and in relationships you value reliability",
                "Bring in a regular ritual of pleasure, such as a walk in nature or caring for your body, and protect "
                "it every week."),
        "Gem": ("you enjoy light conversation, new acquaintances and variety, and in relationships it matters that "
                "things stay interesting",
                "At least once a month, discover new places and activities together with friends or people close to "
                "you."),
        "Can": ("you enjoy care, comfort and closeness, and in relationships what matters most is feeling safe",
                "Create a lasting tradition with the people close to you, such as a weekly shared dinner or talk."),
        "Leo": ("you enjoy celebrations, creativity and sincere recognition, and in relationships you want brightness "
                "and generosity",
                "Start a tradition of celebrating your own and other people's successes, even small ones, and keep it "
                "up regularly."),
        "Vir": ("you enjoy useful things and practical care, and love is easier to show through actions than words",
                "Make a habit of doing something useful for yourself or people close to you every week, and notice "
                "how it affects your mood."),
        "Lib": ("you enjoy harmony, beauty and equal relationships, and rudeness or unfairness hurt more",
                "Bring more beauty into your day regularly — flowers, music, art — and go to an exhibition or concert "
                "once a month."),
        "Sco": ("your feelings become deeper and stronger, and in relationships trust and openness matter most",
                "Make a habit of talking openly once a month with someone close about what pleases and worries you."),
        "Sag": ("you enjoy travel, freedom and discoveries made together, and relationships need to leave room to "
                "grow",
                "Plan at least one trip or other big new experience every year."),
        "Cap": ("in relationships you value reliability and serious intentions, and joy comes from achievement and "
                "quality",
                "Every year, set one goal that makes your life more pleasant for a long time, such as improving your "
                "home, and work towards it step by step."),
        "Aqu": ("you enjoy friendship, freedom and surprises, and relationships need to leave room for independence",
                "At least once a month, spend time with like-minded people: in a club, on a course or as a "
                "volunteer."),
        "Pis": ("your feelings become gentler and more compassionate, and joy comes from art, music and dreams",
                "Take up art or music just for yourself, and give it time every week."),
    },
    "Mars": {
        "Ari": ("you act faster and more decisively, and you have enough energy for new beginnings",
                "Bring in regular intense workouts, and every year direct your energy into one main goal."),
        "Tau": ("you act more slowly but more persistently, and results come through patience",
                "Choose a long-term goal that needs endurance, and take at least one step towards it every week."),
        "Gem": ("your energy is spread across many tasks, and it's easier to act with words than with force",
                "Every month, choose no more than three main tasks and finish them before taking on new ones."),
        "Can": ("you act more cautiously and more often for the sake of people close to you, and your energy depends "
                "on your mood",
                "Take up a calming kind of movement — swimming, walks or yoga — and do it regularly."),
        "Leo": ("you act more confidently and want to show what you can do, and creative work and recognition give "
                "you energy",
                "Take on something where you can lead others, and raise the bar in it every year."),
        "Vir": ("you act more precisely and methodically, and it's easier to channel your energy into work and "
                "useful habits",
                "Bring in a clear routine of work and rest, keep to it, and review it once a quarter."),
        "Lib": ("it's easier to act together with others, and decisiveness sometimes gives way to the wish to please "
                "everyone",
                "Make it a habit to settle disagreements calmly and at once, without putting them off."),
        "Sco": ("you act with focus and persistence, and your strength shows in endurance and the ability not to back "
                "down",
                "Choose one difficult goal for several years, and put your energy into it regularly without spreading "
                "yourself thin."),
        "Sag": ("your energy pulls you towards the road, sport and new horizons, and you want to act with a big aim",
                "Set a sporting or travel goal for the year, and prepare for it regularly."),
        "Cap": ("you act with discipline and for results, and your energy goes into your career and long projects",
                "Make a plan for the year with clear stages, check against it every month, and plan your rest the "
                "same way."),
        "Aqu": ("you act more independently and unconventionally, and shared projects and new ideas give you energy",
                "Join a shared cause or initiative, and take part in it regularly."),
        "Pis": ("you act more gently and more on inspiration, and energy is easier to spend than to restore",
                "Set aside regular time for recovery — sleep, water, a quiet walk — and plan it the same way you plan "
                "work."),
    },
}
# In progressions the slow planets change sign rarely: the general side of the sign and a tip.
SIGN_TONE = {
    "Ari": "courage and initiative", "Tau": "stability and practicality", "Gem": "curiosity and flexibility",
    "Can": "care and sensitivity", "Leo": "confidence and creativity", "Vir": "precision and usefulness",
    "Lib": "harmony and cooperation", "Sco": "depth and strength", "Sag": "breadth and the search for meaning",
    "Cap": "responsibility and endurance", "Aqu": "freedom and renewal", "Pis": "compassion and imagination",
}
# Continues «So now …» for the slow planets: what takes on the sign's features (refers back to GIST, so the
# sentence doesn't repeat it)
SLOW_PHRASE = {
    "Jupiter": "that search takes on more {tone}",
    "Saturn": "these lessons come with more {tone}",
    "Uranus": "that need takes on more {tone}",
    "Neptune": "your dreams take on more {tone}",
    "Pluto": "these changes come with more {tone}",
}
SLOW_STEP = {
    "Ari": "Every year, choose one task where you can take the initiative, and see it through.",
    "Tau": "Build a steady routine that protects your energy, and review it once a year.",
    "Gem": "Make learning a lasting habit: every year take up one new subject.",
    "Can": "Keep regular time for the people close to you and for your home, at least one evening a week.",
    "Leo": "Find a lasting creative activity, and show its result to people every year.",
    "Vir": "Bring in one useful habit for your health or work, and keep it up for years.",
    "Lib": "Make a habit of agreeing on things in advance, and every few months check whether your relationships "
           "are balanced.",
    "Sco": "Once a year, look at what in your life has run its course, and let one thing go.",
    "Sag": "Set a distant goal connected with study or travel, and take a step towards it every year.",
    "Cap": "Make a plan for several years, and once a year check what has already come true.",
    "Aqu": "Take a regular part in a community or project where people share your ideas.",
    "Pis": "Take up a regular practice of quiet or creativity, and keep time for it every week.",
}

# --- The summary at the top ----------------------------------------------------------------------------------------
TILE_MOON = "Progressed Moon"
TILE_HOUSE = "House of the Moon"
TILE_PHASE = "Phase"
TILE_NEXT = "Next change of sign"
TILE_TABS = {TILE_MOON: MOON_TAB, TILE_HOUSE: MOON_TAB, TILE_PHASE: MOON_TAB, TILE_NEXT: INGRESS_TAB}
NEXT_TILE = "{planet}: {sign}, {date}"
HOUSE_TILE = "{h} house"

# --- Without a birth time (notime.py): only the sign of the progressed Moon ---------------------------------------
NOTIME_MOON = ("Without an exact time of birth, the progressed Moon is known only roughly: every hour you don't know "
               "shifts the dates of progressions by about two weeks. That's why only its sign is shown here, without "
               "dates, house or phase.")
NOTIME_IF = "if you were born at {time}"
NOTIME_RULE = "without a birth time — only what is the same at the start and the end of the possible time of birth"

# --- «Why this?» --------------------------------------------------------------------------------------------------
WHY_DATE = "Progressed chart: the sky of {eph}, {time} UTC"
WHY_MOON = "Progressed Moon: {pos}"
WHY_SUN = "Progressed Sun: {pos}"
WHY_NATAL_MOON = "Moon in your birth chart: {pos}"
WHY_ANGLE = "Angle from the progressed Sun to the Moon: {angle}°"
WHY_PLANET = "{planet}: {natal} in your birth chart, {prog} in the progressed chart"
WHY_RULE_DAY = "one day after birth stands for one year of life"
WHY_RULE_HOUSE = "the house is counted by the cusps of your birth chart"
WHY_RULE_PHASE = "8 phases of 45° of the angle from the Sun to the Moon, as in the solar return"
WHY_RULE_INGRESS = "the date of a change is the first day the progressed planet is already in the new sign"

# Sentence fragments (lower case, no full stop) — for the tone test
FRAGMENT_TABLES = ("SIGN_NEED", "SIGN_TONE", "ELEMENT_LOC", "ING_STAYS", "SLOW_PHRASE", "DAYS_AFTER", "SAME_DAY",
                   "PHASE_NAME", "PHASE_GEN", "PROG", "YOUR", "PAST_GO", "PAST_BACK", "PLANET_SIGN",
                   "WHY_RULE_DAY", "WHY_RULE_HOUSE", "WHY_RULE_PHASE", "WHY_RULE_INGRESS", "NOTIME_IF", "NOTIME_RULE")
