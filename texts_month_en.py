"""«Your month» in English (22.12.2026): the same events as texts_month (en_month.py builds them from month.py's
data), written in English in the same practical voice — short texts, because fast transits last one to three days.

An event is put together by en_month.transit_item:
  1) the house the sky planet is moving through: «{Planet} is moving through your Nth house, so {HOUSE_FOCUS}»;
  2) the aspect to a point of the chart: «That day it {VERB} {POINT}, which shows {POINT_ROLE}»;
  3) the house of that point in the birth chart: «In your birth chart {the Moon} is in the Nth house, so this is
     about {HOUSE_ABOUT}»;
  4) the conclusion «So {RESULT}» and a tip.
Mars has its own texts (MARS_TEXT, MARS_STEP), as in the Ukrainian version, where they come from the transits.
Tables in lower case are fragments of sentences (FRAGMENT_TABLES).
"""

TITLE = "Your month"
LEAD = "A 30-day calendar: where the Moon is going and which days are special for your chart."
BUTTON = "Calculate the month"
DAY_LABEL = "First day"
DAY_HELP = "The calendar starts on this day and covers 30 days."
EMPTY = ("Choose the first day and click “Calculate the month.” You'll get a 30-day calendar: which of your houses "
         "the Moon is in, the exact aspects of the Sun, Mercury, Venus and Mars to your chart, the new and full "
         "Moon, and the days when planets change direction.")
HINT = "Click a day to see its events below the calendar."
QUIET_DAY = "No special aspects on this day: the Moon simply moves on through your houses."
QUIET_DAYS = "Days with no special aspects, when the Moon simply moves on through your houses: {days}."   # PDF
SLOW_NOTE = ("The slow planets (Jupiter to Pluto) work over months rather than days: they're explained in the "
             "“Transits” section, under “The sky on the chosen date”.")
SLOW_LINK = "“Transits”"
ACCURACY = ("Days are given in your computer's time zone. The Moon's house is for noon UTC; new and full Moons are "
            "accurate to the day. The day a planet changes direction comes from the exact moment calculated by the "
            "library.")
STEPS_LABEL = "Around {day}"
WEEKDAYS = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
WEEKDAYS_FULL = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
LEGEND = [("soft", "support"), ("conj", "conjunction"), ("hard", "tension")]
LEGEND_MOON_HOUSE = "the house of your chart the Moon is moving through"
LEGEND_MOON_SIGN = "the sign the Moon is in"
LEGEND_NEW, LEGEND_FULL, LEGEND_STATION = "new Moon", "full Moon", "a planet changes direction"
LEGEND_INGRESS = "the Sun moves into your next house"
MOON_IN_HOUSE = "The Moon in your {h} house"
MOON_IN_SIGN = "The Moon {loc}"

NAME = {"Sun": "Sun", "Moon": "Moon", "Mercury": "Mercury", "Venus": "Venus", "Mars": "Mars",
        "Jupiter": "Jupiter", "Saturn": "Saturn", "Uranus": "Uranus", "Neptune": "Neptune", "Pluto": "Pluto",
        "Ascendant": "Ascendant", "Medium_Coeli": "MC"}
THE = {"Sun": "the Sun", "Moon": "the Moon", "Ascendant": "the Ascendant", "Medium_Coeli": "the MC"}   # «the Sun is»
ASPECT = {"conjunction": "conjunction", "sextile": "sextile", "square": "square", "trine": "trine",
          "opposition": "opposition"}

# The point of the chart and what it shows: «… your natal Moon, which shows what you need to feel at ease»
POINT = {"Sun": "your natal Sun", "Moon": "your natal Moon", "Mercury": "your natal Mercury",
         "Venus": "your natal Venus", "Mars": "your natal Mars", "Jupiter": "your natal Jupiter",
         "Saturn": "your natal Saturn", "Uranus": "your natal Uranus", "Neptune": "your natal Neptune",
         "Pluto": "your natal Pluto", "Ascendant": "your Ascendant", "Medium_Coeli": "your MC"}
WHICH = {"Ascendant": "the point that shows", "Medium_Coeli": "the point that shows"}       # the rest — «which shows»
POINT_ROLE = {
    "Sun": "where you put your energy and what you want for yourself",
    "Moon": "what you need to feel at ease",
    "Mercury": "how you think and reach agreements",
    "Venus": "what you find pleasant and valuable",
    "Mars": "how you act and stand up for yourself",
    "Jupiter": "where you want to grow",
    "Saturn": "where you take on responsibility",
    "Uranus": "where you need freedom and change",
    "Neptune": "where you dream and sense things more finely",
    "Pluto": "where your deepest feelings and your wish for control lie",
    "Ascendant": "how you start new things and the impression you make",
    "Medium_Coeli": "your professional direction and your place among people",
}

# How the sky planet stands to the point
VERB = {"trine": "makes a harmonious angle to {point}", "sextile": "makes a harmonious angle to {point}",
        "square": "makes a tense angle to {point}", "opposition": "stands opposite {point}",
        "conjunction": "joins {point}", "conjunction_angle": "crosses {point}"}
SENTENCE_ASPECT = "On this day {pronoun} {verb}, {which} {role}."
SENTENCE_ASPECT_SAME = "On the same day, {Planet} also {verb}, {which} {role}."   # {Planet}: «the Sun», «Venus»       # a second event of the same planet
SENTENCE_HOUSE = "{Planet} is moving through your {h} house, so {focus}."
SENTENCE_HOUSE_AGAIN = "{Planet} is still moving through your {h} house, as it was around {first}."
SENTENCE_NATAL = "In your birth chart {point} is in the {h} house, so this is about {about}."
SENTENCE_RESULT = "That's why {result}."      # «So» — уже в двох реченнях перед ним (23.12.2026)
AGAIN = ("{Planet} again {verb} — as it did around {prev}. So you can come back to what opened up then and finish "
         "what you started.")

# The point's house in the birth chart: «so this is about …»
HOUSE_ABOUT = {
    1: "you yourself: how you feel, how you look and new beginnings", 2: "money, earnings and self-worth",
    3: "conversations, learning and the people around you", 4: "home, family and your inner footing",
    5: "creativity, rest and what brings you joy", 6: "daily work, habits and health",
    7: "partnership and agreements with people", 8: "trust, intimacy and shared money",
    9: "learning, travel and your outlook on life", 10: "career and reputation",
    11: "friends, communities and plans for the future", 12: "rest, solitude and your inner world",
}

# What thoughts and energy are busy with while the sky planet moves through your house
HOUSE_FOCUS = {
    "Sun": {
        1: "the focus is on you: your wishes, your look and how you feel",
        2: "the focus is on money, earnings and what you value",
        3: "the focus is on conversations, learning and things close to home",
        4: "the focus is on home, family and getting your strength back",
        5: "the focus is on creativity, rest and what makes you happy",
        6: "the focus is on work tasks, routine and health",
        7: "the focus is on partners, agreements and joint decisions",
        8: "the focus is on trust, intimacy and shared money",
        9: "the focus is on learning, travel and big questions about meaning",
        10: "the focus is on career, goals and how others see you",
        11: "the focus is on friends, communities and plans for the future",
        12: "the focus is on rest, quiet and taking stock",
    },
    "Mercury": {
        1: "your thoughts are on yourself and on how you come across",
        2: "your thoughts and conversations turn more often to money, purchases and earnings",
        3: "there are more conversations, messages and small errands, and your mind works quickly",
        4: "conversations turn more often to home, family and household matters",
        5: "your thoughts are drawn to creative ideas, hobbies and what you enjoy",
        6: "your mind is busy with work details, lists and your daily routine",
        7: "there are more conversations and agreements with other people",
        8: "your thoughts go deeper: to shared money, trust and difficult subjects",
        9: "your mind looks for something new: learning, trips and a wider view",
        10: "your thoughts and conversations turn more often to work, plans and career",
        11: "there's more contact with friends, communities and like-minded people",
        12: "your thoughts turn inward, and you want quiet to think everything over",
    },
    "Venus": {
        1: "it's easier to win people over, and you want to look after yourself",
        2: "you're in the mood for nice purchases and think more about money",
        3: "conversations grow warmer, and it's easier to agree with the people around you",
        4: "you want a cosy home and warmth with your family",
        5: "you want more joy, creativity and rest",
        6: "relationships at work soften, and you want to bring order to your routine",
        7: "relationships and partnership come to the fore",
        8: "intimacy and trust matter more, and shared money becomes a more delicate subject",
        9: "you're drawn to something new: trips, learning, other cultures",
        10: "it's easier to build work connections and make a good impression",
        11: "you're drawn to friends, shared projects and good company",
        12: "you want quiet, time alone and simple, calm pleasures",
    },
}

# The conclusion «So …» and the tip: RESULT[planet][point][nature] = (conclusion, tip)
RESULT = {
    "Sun": {
        "Sun": {
            "conj": ("your energy and your wishes line up, and it's easy to feel what you want for yourself in the "
                     "new year of your life", "write down two or three goals for the time until your next birthday"),
            "soft": ("it's easier to act with confidence: your wishes and the day's circumstances don't pull against "
                     "each other", "take up something that matters to you, not to other people"),
            "hard": ("it may feel as if circumstances are pulling you away from where you want to go, and you'll "
                     "have to choose", "name one thing you want right now and take a small step towards it"),
        },
        "Moon": {
            "conj": ("your feelings and intentions line up, and it's easier to understand what you really need",
                     "look after yourself the way you truly want to: sleep, quiet, a favourite meal or a meeting"),
            "soft": ("it's easier to come to terms with yourself: what needs doing doesn't clash with your mood",
                     "do one thing for your home or the people close to you that you'll enjoy too"),
            "hard": ("the clash between duties and your own needs may sharpen. Tiredness or hurt may show more "
                     "strongly than usual",
                     "don't make important decisions on emotion; first tell someone close to you what's bothering "
                     "you"),
        },
        "Mercury": {
            "conj": ("your thoughts are clearer and your words land better. It's a good day to explain where you "
                     "stand", "have the conversation or write the letter you've been putting off"),
            "soft": ("it's easier to reach agreement and get your point across without needless arguments",
                     "write down the idea that keeps going round in your head and show it to someone"),
            "hard": ("it's easy to say something more sharply than you meant, or to dig in on your opinion",
                     "before you reply in an argument, reread what you wrote and remove the harsh words"),
        },
        "Venus": {
            "conj": ("you want something pleasant, and people respond with warmth more readily",
                     "give yourself or someone else a small present, or spend the evening the way you like"),
            "soft": ("anything to do with relationships, beauty or money goes more smoothly",
                     "arrange a pleasant meeting or take care of how you look"),
            "hard": ("the wish for something pleasant may clash with your duties, and you may be tempted to spend "
                     "more than you planned", "before a purchase you didn't plan, put the decision off until "
                                              "tomorrow"),
        },
        "Mars": {
            "conj": ("there's more energy, but also more impatience: it's easy to rush or quarrel",
                     "channel your energy into exercise or into something you've long wanted to start"),
            "soft": ("you have enough strength and resolve to see a task through",
                     "take on a task that needs effort and carry it through to a result"),
            "hard": ("it's easy to get irritated and push too hard, and arguments flare up faster",
                     "let your energy out through sport or physical work, and put sharp conversations off for a "
                     "day"),
        },
        "Jupiter": {
            "conj": ("you feel more optimistic and want to widen your options",
                     "send in an application, put forward an idea or ask for an opportunity that seems big"),
            "soft": ("it's easier to see opportunities and get support",
                     "say “yes” to a chance to learn something new"),
            "hard": ("it's easy to overestimate your strength and promise too much",
                     "before you take on a new commitment, check that you have the time for it"),
        },
        "Saturn": {
            "conj": ("there may seem to be more demands than strength, but it's easy to see what really matters",
                     "pick one thing that needs putting in order and give it your time"),
            "soft": ("it's easier to be consistent and do things properly",
                     "plan something important a week ahead and take the first step"),
            "hard": ("you may feel the weight of your duties or someone's criticism",
                     "don't take on what isn't yours: do the one main thing and give yourself a break"),
        },
        "Uranus": {
            "conj": ("you want change and freedom, and the usual limits may feel tight",
                     "change something small in your daily routine"),
            "soft": ("it's easier to try something new and look for unexpected solutions",
                     "try a new way of doing something familiar"),
            "hard": ("plans may change unexpectedly, and you may feel like dropping everything",
                     "leave some spare time in your schedule for the unexpected, and don't tear up what's settled "
                     "in one go"),
        },
        "Neptune": {
            "conj": ("you're more sensitive, and the line between dream and reality is thinner",
                     "make time for music, creativity or a walk, and check important documents twice"),
            "soft": ("it's easier to sense people and to create",
                     "do something creative or help someone who needs it"),
            "hard": ("it's easy to get tired, confused or to believe in something that isn't there",
                     "check promises and facts before you rely on them"),
        },
        "Pluto": {
            "conj": ("events may touch you deeply, and the wish to control everything grows stronger",
                     "notice where you're trying to control everything, and let go of at least one small thing"),
            "soft": ("you have the strength to change something that's been in your way for a long time",
                     "get rid of one thing or habit that drains your energy"),
            "hard": ("clashes over influence and control are possible, and tension feels sharper",
                     "don't get drawn into a fight over who's in charge: say what you want calmly and directly"),
        },
        "Ascendant": {
            "conj": ("you're more visible, and it's easier to make yourself known",
                     "show people your work or idea, or start something new"),
            "soft": ("it's easier to make a good impression and find common ground",
                     "go to a meeting or event where you can get to know new people"),
            "hard": ("your wishes may differ from what others expect of you",
                     "before you agree to someone else's plan, check whether it suits you"),
        },
        "Medium_Coeli": {
            "conj": ("career and goals come to the fore, and your efforts are more visible",
                     "show the results of your work to the people your professional growth depends on"),
            "soft": ("it's easier to see how your skills lead to your goal, and to say so out loud",
                     "write down one skill people are ready to pay you for, and think about where to show it"),
            "hard": ("work and personal life may pull in different directions",
                     "write down how much time you give to work and how much to yourself, and adjust one of them"),
        },
    },
    "Mercury": {
        "Sun": {
            "conj": ("it's easier to put what you want into words and say it out loud",
                     "talk about your plans with someone whose opinion matters to you"),
            "soft": ("your words sound convincing, and people are glad to listen",
                     "settle something you've long wanted to discuss"),
            "hard": ("your thoughts may not match your wishes, and it's easy to hear criticism in conversations",
                     "hear the other view out before you defend your own"),
        },
        "Moon": {
            "conj": ("it's easier to put feelings into words",
                     "tell someone close to you what's worrying you, or write it down for yourself"),
            "soft": ("conversations with family and close friends go more gently",
                     "call someone in your family or a friend just to talk"),
            "hard": ("head and heart pull in different directions. It's easy to say something you'll regret",
                     "in a difficult conversation, name your feelings first and then the facts"),
        },
        "Mercury": {
            "conj": ("your mind is busy, and it's easy to take on several things at once",
                     "put all your ideas on one list and choose one"),
            "soft": ("it's easy to learn, write and reach agreements",
                     "start the book or course that's been waiting"),
            "hard": ("misunderstandings and mix-ups in messages or agreements are possible",
                     "reread an important message before sending it, and confirm agreements in writing"),
        },
        "Venus": {
            "conj": ("it's easier to talk about feelings, and kind words reach the person they're meant for",
                     "tell someone the good thing you've long thought about them"),
            "soft": ("conversations about money and relationships go calmly",
                     "talk over shared plans or purchases while the conversation comes easily"),
            "hard": ("arguments about money or tastes may come up",
                     "agree on the amount before a joint purchase"),
        },
        "Mars": {
            "conj": ("words come fast and sharp, and there's less patience",
                     "pause in an argument before you answer"),
            "soft": ("it's easier to decide quickly and move from words to action",
                     "finish something that needs a decisive conversation"),
            "hard": ("it's easy to quarrel over a trifle or speak more sharply than you need to",
                     "put a heated conversation off for a day, and take more care on the road, because haste lets "
                     "you down right now"),
        },
        "Jupiter": {
            "conj": ("your thinking is broader, and big plans appear",
                     "write down a big idea and the first realistic step towards it"),
            "soft": ("it's easy to learn, share what you know and agree on something worthwhile",
                     "sign up for a course or consultation that will help you grow"),
            "hard": ("it's easy to promise too much or underestimate how much time and money an idea will take",
                     "before you agree to a new project, work out how many hours and how much money it will really "
                     "take"),
        },
        "Saturn": {
            "conj": ("your thoughts are more serious, and you want to think everything through",
                     "make a plan for the month and put one difficult task in it"),
            "soft": ("it's easy to concentrate on hard mental work",
                     "take on paperwork or calculations that need care"),
            "hard": ("it may seem that no one hears you and things are dragging",
                     "break a difficult task into small parts and do one of them today"),
        },
        "Uranus": {
            "conj": ("unexpected ideas and solutions turn up",
                     "write down an unexpected idea, even if it seems strange"),
            "soft": ("it's easy to see an unusual way out",
                     "try to solve an old problem in a completely different way"),
            "hard": ("your thoughts jump around, and plans change at the last moment",
                     "leave a gap between meetings and check whether arrangements have changed"),
        },
        "Neptune": {
            "conj": ("your imagination is richer, but your thoughts are less clear",
                     "use the day for creative ideas, and put off signing important papers"),
            "soft": ("it's easier to sense what's left unsaid and find words for subtle things",
                     "write something creative or simply have a heart-to-heart talk"),
            "hard": ("it's easy to misunderstand someone or to be misunderstood",
                     "confirm agreements in writing and don't rely on “it seems”"),
        },
        "Pluto": {
            "conj": ("conversations go deep, and your thinking gets to the heart of things",
                     "ask the question you've long wanted to get to the bottom of"),
            "soft": ("it's easy to get to the bottom of things and win others over",
                     "deal with a question that's long been bothering you, and see it through to an answer"),
            "hard": ("conversations may turn into a fight over who's right",
                     "if a conversation turns into pressure, say you'll come back to it later"),
        },
        "Ascendant": {
            "conj": ("you talk about yourself more confidently, and people notice you",
                     "tell people who might be interested about your idea or your work"),
            "soft": ("it's easy to find common ground with new people",
                     "write to someone you've long wanted to get to know better"),
            "hard": ("your words may come across differently from how you meant them",
                     "in an important conversation, ask how you've been understood"),
        },
        "Medium_Coeli": {
            "conj": ("conversations about work matter more, and your ideas get noticed",
                     "discuss your professional plans with someone who can help"),
            "soft": ("it's easier to agree on work matters and show what you know",
                     "put an idea you've long been thinking over to the people you work with"),
            "hard": ("work conversations may be tense, and home matters may get in the way of work",
                     "schedule important work conversations for a time when nothing will distract you"),
        },
    },
    "Venus": {
        "Sun": {
            "conj": ("you want joy and warmth, and people enjoy being around you",
                     "spend time with someone you feel good with"),
            "soft": ("it's easier to receive warmth and support",
                     "ask for help or advice: people are glad to respond right now"),
            "hard": ("the wish to please may push your own goals aside",
                     "notice when you agree only so as not to upset someone"),
        },
        "Moon": {
            "conj": ("your feelings are softer, and you want cosiness",
                     "make your home cosy: flowers, a favourite meal, a quiet evening"),
            "soft": ("it's easier to be tender and to accept care",
                     "do something nice for your family or for yourself"),
            "hard": ("you're more sensitive, and a small hurt may spoil your mood",
                     "if something has hurt you, say so gently rather than waiting for it to pass"),
        },
        "Mercury": {
            "conj": ("conversations grow warmer, and your words become more tactful",
                     "write someone a few warm words or thank them"),
            "soft": ("it's easy to reach agreement and smooth over misunderstandings",
                     "make up with someone you recently quarrelled with"),
            "hard": ("it may be hard to say an unpleasant truth for fear of spoiling the relationship",
                     "say what you think, but in gentle words"),
        },
        "Venus": {
            "conj": ("what you find pleasant and valuable is renewed: your tastes, relationships and attitude to "
                     "money", "think about what you truly like in your relationships and spending, and make one "
                               "change"),
            "soft": ("relationships and enjoyment of life come easily",
                     "allow yourself something pleasant without feeling guilty"),
            "hard": ("you may start to doubt your relationships or your spending",
                     "don't make hasty decisions about relationships or big purchases; give yourself a few days"),
        },
        "Mars": {
            "conj": ("passion appears, along with the wish to act for the sake of what you love",
                     "take up something creative or sporty together with someone you find interesting"),
            "soft": ("it's easier to combine desire and action, and in relationships tenderness and initiative",
                     "take the first step in a project or relationship where you've been hesitating"),
            "hard": ("sparks may fly in relationships: anything from passion to an argument",
                     "if tension grows, switch to exercise or a shared task instead of having it out"),
        },
        "Jupiter": {
            "conj": ("generosity and optimism grow",
                     "treat someone or yourself, but within your budget"),
            "soft": ("it's easy to get support and good news",
                     "take the chance of a meeting that could open up new possibilities"),
            "hard": ("it's easy to overdo spending, food or promises",
                     "decide in advance how much you'll spend on fun and shopping"),
        },
        "Saturn": {
            "conj": ("your feelings are more reserved, and reliability matters more in relationships",
                     "do something that strengthens trust: keep a promise or agree on a shared plan"),
            "soft": ("it's easy to build steady relationships and handle money sensibly",
                     "make a simple spending plan for the month"),
            "hard": ("joy may give way to a sense of duty: it seems more is expected of you than you're ready to "
                     "give", "decide in advance how much time and energy you're ready to give others, and calmly "
                              "say so"),
        },
        "Uranus": {
            "conj": ("you're drawn to the new and unusual in relationships and tastes",
                     "try a new place, style or way of relaxing"),
            "soft": ("unexpected acquaintances and pleasant surprises are possible",
                     "accept a spontaneous invitation"),
            "hard": ("the need for freedom may clash with the wish for closeness",
                     "say plainly how much space you need right now"),
        },
        "Neptune": {
            "conj": ("a romantic mood and the pull towards beauty are stronger",
                     "go to a concert or exhibition, or do something creative"),
            "soft": ("sensitivity and compassion help you understand others",
                     "do something kind for someone who's having a hard time"),
            "hard": ("it's easy to idealise a person or a purchase",
                     "before an important decision about a relationship or money, ask someone level-headed what "
                     "they think"),
        },
        "Pluto": {
            "conj": ("likes and dislikes are felt very keenly, and a small hurt may seem more serious than it is",
                     "if something has hurt you, give yourself a day before you respond"),
            "soft": ("feelings deepen, and it's easier to open up",
                     "talk to someone close about what really matters to you"),
            "hard": ("jealousy, pressure or a struggle for influence in relationships are possible",
                     "notice where you want to control the other person, and state your own need plainly"),
        },
        "Ascendant": {
            "conj": ("people are readier to make contact, and it's easier for you to be gentler and friendlier",
                     "arrange the meeting you've been putting off, or change something about your look you've "
                     "long wanted to"),
            "soft": ("it's easy to make a pleasant impression and get along",
                     "go somewhere you can meet new people"),
            "hard": ("the wish to be liked may make you agree to something you don't want",
                     "before you agree out of politeness, ask yourself whether you need it"),
        },
        "Medium_Coeli": {
            "conj": ("it's easier to build work connections, and people like your work",
                     "get in touch with someone who can help with your professional matters"),
            "soft": ("relationships at work soften, and it's easier to agree",
                     "thank the people you work with for their help: it strengthens the relationship"),
            "hard": ("personal and work life may pull in different directions",
                     "split your time between work and the people close to you, and don't give it all to one"),
        },
    },
}

# Mars: its own texts and tips (in Ukrainian they come from the transits; here they're written for this step)
MARS_TEXT = {
    "Sun": {
        "conj": ("Mars boosts your Sun: you feel a surge of energy, courage and the wish to make yourself known. It's a "
                 "good time to start what you've long put off; just watch that your drive doesn't turn into haste or "
                 "arguments."),
        "soft": ("Mars supports your Sun: you have more strength and confidence than usual, and your plans come "
                 "off more easily. These days suit sport, decisive steps and anything that needs initiative."),
        "hard": ("Mars strains your Sun: impatience, irritation or a clash of wills with others are possible. This "
                 "energy is useful when it has an outlet — in movement, work or an honest conversation."),
    },
    "Moon": {
        "conj": ("Mars touches your Moon: feelings run hotter and reactions come faster. It helps to notice what "
                 "exactly sets you off, and to let emotions out through your body and movement."),
        "soft": ("Mars gently encourages your Moon: you find the strength to look after yourself and the people "
                 "close to you, and household tasks come easier. The emotional energy of these days works well for "
                 "practical steps."),
        "hard": ("Mars presses on your Moon: irritability, tiredness or flare-ups in family conversations are "
                 "possible. Give yourself more rest, and don't settle important things at the height of your "
                 "emotions."),
    },
    "Ascendant": {
        "conj": ("Mars crosses your Ascendant: you're more visible, more decisive and more direct than usual. It's "
                 "a time for new beginnings and physical activity; just remember to take care when you're in a "
                 "hurry."),
        "soft": ("Mars supports your Ascendant: it's easier to take the initiative and stand up for yourself. "
                 "People respond more readily to your energy, so use these days for action."),
        "hard": ("Mars tests your Ascendant: arguments, haste or the feeling of being rushed are possible. Physical "
                 "exercise helps, and so does being ready not to answer every challenge."),
    },
    "Medium_Coeli": {
        "conj": ("Mars crosses your MC: in work and career you feel a fighting spirit and the wish to act and be "
                 "noticed. It's a good time for professional steps; keep an eye on your relationships with the "
                 "people in charge."),
        "soft": ("Mars supports your MC: work moves more briskly, and your efforts show results more visibly. These "
                 "days are good for taking on an ambitious task."),
        "hard": ("Mars strains your MC: pressure at work, competition or a clash of priorities between work and "
                 "home are possible. It helps to channel your energy into concrete actions rather than a fight to "
                 "come first."),
    },
    "Mercury": {
        "conj": ("Mars crosses your Mercury: thoughts speed up, words get sharper and decisions bolder. It's a good "
                 "time for negotiations and for things that need clarity; just watch for sharpness in "
                 "conversations."),
        "soft": ("Mars supports your Mercury: it's easy to take on study, correspondence and complex tasks that "
                 "need focus. Thought and action go hand in hand right now."),
        "hard": ("Mars strains your Mercury: arguments, hasty words or nervous rushing are possible. It helps to "
                 "reread your messages and not argue just to win."),
    },
    "Venus": {
        "conj": ("Mars meets your Venus: passion, desire and appetite for life grow stronger. It's a good time for "
                 "romance and creativity; just remember that intensity doesn't always mean depth."),
        "soft": ("Mars and your Venus are in harmony: it's easier to show your feelings, flirt and create. These "
                 "days suit dates, beauty and pleasant things."),
        "hard": ("Mars and your Venus are in tension: sparks may fly in relationships — both passion and "
                 "irritation. Talk about what you want plainly, without turning closeness into a struggle."),
    },
    "Mars": {
        "conj": ("Mars crosses your natal Mars — the start of a new two-year cycle of action: fresh energy appears, "
                 "along with the wish to start something. Choose a goal you'd like to put this energy into."),
        "soft": ("Mars supports your natal Mars: you have more strength and resolve, and your body is glad to "
                 "move. It's a good time for sport and for things that have long been waiting for a push."),
        "hard": ("Mars tests your natal Mars: irritation, tiredness from pressure or the urge to act against the "
                 "grain are possible. It's a moment to check where your energy is going and correct course."),
    },
    "Jupiter": {
        "conj": ("Mars boosts your Jupiter: enthusiasm and the courage to take on big plans appear. It's a good time "
                 "for bold steps towards growth; just don't overestimate your strength."),
        "soft": ("Mars supports your Jupiter: belief in success is backed by action, and your plans work out. These "
                 "days are good for travel, study and bold initiatives."),
        "hard": ("Mars rocks your Jupiter: you want everything at once, and too much risk or hasty promises are "
                 "possible. Enthusiasm helps when there's a plan next to it."),
    },
    "Saturn": {
        "conj": ("Mars crosses your Saturn: energy meets limits, and things may seem to move stiffly. It's a good "
                 "time for persistent, methodical work that won't be rushed."),
        "soft": ("Mars supports your Saturn: discipline and strength go together, and it's easy to take on a hard, "
                 "long task. The effort of these days gives lasting results."),
        "hard": ("Mars presses on your Saturn: obstacles, a sense of being held back or irritation with rules are "
                 "possible. Rather than beating on a closed door, look for a patient way round."),
    },
    "Uranus": {
        "conj": ("Mars touches your Uranus: sudden impulses, a wish for freedom and unexpected decisions may come up. "
                 "These days suit bold experiments; take more care on the road and with machines."),
        "soft": ("Mars supports your Uranus: it's easy to try new things and act in unusual ways. The inventiveness "
                 "of these days helps get something moving that has been stuck."),
        "hard": ("Mars shakes up your Uranus: nervousness, impulsiveness and sudden changes of plan are possible. "
                 "Caution helps, and so does being ready not to react to every jolt."),
    },
    "Neptune": {
        "conj": ("Mars crosses your Neptune: energy may scatter and motivation may waver. These days are better "
                 "given to creativity, dance or helping others than to pushing for results."),
        "soft": ("Mars supports your Neptune: inspiration easily turns into action — in art, movement or care. "
                 "Your intuition tells you where to direct your strength."),
        "hard": ("Mars strains your Neptune: tiredness, confusion or vague intentions are possible. Save your "
                 "strength and check whether you really want what you're taking on."),
    },
    "Pluto": {
        "conj": ("Mars touches your Pluto: a powerful, focused strength appears, along with the wish to see things "
                 "through. Direct this energy into deep work rather than a struggle for control."),
        "soft": ("Mars supports your Pluto: determination and stamina grow, and you can shift even something "
                 "difficult. It's a good time for tasks that need deep concentration."),
        "hard": ("Mars presses on your Pluto: strong emotions, power struggles or pressure from circumstances are "
                 "possible. Don't rise to provocation, and choose which fights are really worth having."),
    },
}
MARS_STEP = {
    "conj": ["start one thing you've long put off these days, and carry it to a first result",
             "plan some physical exercise so that surplus energy doesn't turn into irritation",
             "say plainly what you want while you have more courage than usual"],
    "soft": ["take on things that need initiative (calls, negotiations, starting a project)",
             "use these days for sport or physical work — you have the strength for it",
             "stand up for yourself calmly: people hear you more readily right now"],
    "hard": ["don't make important decisions in anger; put them off at least until the next morning",
             "let irritation out through movement rather than an argument",
             "take more care when driving, in sport and with sharp objects, because haste lets you down right now"],
}

# The Moon is moving through your house (all day; the house changes every 2–3 days)
MOON_HOUSE = {
    1: ("The Moon is moving through your 1st house, so your mood shows at once, and you feel your own needs more "
        "keenly. Good days to look after yourself and start something new."),
    2: ("The Moon is moving through your 2nd house, so you want stability and the feeling that everything is under "
        "control. Good days for money matters and small pleasures."),
    3: ("The Moon is moving through your 3rd house, so you want to talk, write and be among people. Good days for "
        "conversations, short trips and learning."),
    4: "The Moon is moving through your 4th house, so you're drawn home and to your family. Good days for "
       "household tasks and rest.",
    5: ("The Moon is moving through your 5th house, so you want joy, play and creativity. Good days for hobbies, "
        "rest and whatever inspires you."),
    6: ("The Moon is moving through your 6th house, so you want order in your affairs and to take care of your "
        "body. Good days for work tasks, tidying up and healthy habits."),
    7: ("The Moon is moving through your 7th house, so how things go with people matters more. Good days for shared "
        "tasks and agreements."),
    8: ("The Moon is moving through your 8th house, so feelings run deeper and the need for trust is stronger. Good "
        "days for an honest talk with someone you trust, or for calmly reviewing shared expenses."),
    9: ("The Moon is moving through your 9th house, so you're drawn to something new: knowledge, trips, a wider "
        "view. Good days for learning and planning travel."),
    10: ("The Moon is moving through your 10th house, so work comes to the fore, and your mood depends on how well "
         "it goes. Good days to show the results of your work."),
    11: ("The Moon is moving through your 11th house, so you want to be among friends and like-minded people. Good "
         "days for get-togethers and shared plans."),
    12: ("The Moon is moving through your 12th house, so you have less energy and need more quiet. Good days to "
         "rest, sleep well and spend time alone."),
}

# New and full Moon in your house
NEW_TITLE = "New Moon {loc}, your {h} house"
FULL_TITLE = "Full Moon {loc}, your {h} house"
NEW_LEAD = "The new Moon is the start of the lunar cycle, and this time it falls in your {h} house."
NEW_START = {
    1: "in looking after yourself: your routine, your look, a personal project",
    2: "in money and your own resources: a savings plan, a new way of earning, or learning that will raise your "
       "income",
    3: "in communication and learning: a course, correspondence, new acquaintances nearby",
    4: "at home: setting things up, household habits, quiet family traditions",
    5: "in creativity and rest: a hobby, a creative project, whatever brings you joy",
    6: "in daily habits and work: a new routine, exercise, order in your affairs",
    7: "in relationships and partnership: a new agreement or a shared project",
    8: "in shared money and trust: sorting out a joint budget, debts or old fears",
    9: "in learning and travel: a course, a trip, a new book",
    10: "in your career: a new goal, a project or a step towards growth",
    11: "in friendship and communities: a new group, a shared plan with friends",
    12: "in rest and inner work: quiet, a journal, finishing off the old",
}
NEW_THEN = "So it's best to start something new {start}."
NEW_STEP = {
    1: "set one personal goal for the coming month", 2: "set one money goal for the coming month",
    3: "sign up for a course or start the correspondence you've long put off",
    4: "choose one thing at home you'll do this month", 5: "start a creative project that makes you happy",
    6: "take up one useful habit and stick to it for a month", 7: "suggest a shared project to someone",
    8: "on your own or with someone close, write down your shared or large expenses",
    9: "choose what you'll learn this month", 10: "write down a professional goal for the month and the first step",
    11: "write to your friends and agree on a plan together", 12: "set aside an evening for quiet and taking stock",
}
FULL_LEAD = "The full Moon is the peak of the lunar cycle, and this time it lights up your {h} house."
FULL_SEE = {
    1: "with your personal plans", 2: "with money and spending", 3: "in conversations and learning",
    4: "at home and in your family", 5: "in creativity and the things that make you happy", 6: "in work and habits",
    7: "in relationships and agreements", 8: "with shared money and trust", 9: "in learning and travel plans",
    10: "in your career", 11: "in friendship and shared projects", 12: "with rest and your inner world",
}
FULL_THEN = ("So it becomes clear where things stand {see}. Emotions may run higher, so it's better to make "
             "important decisions calmly.")
FULL_STEP = {
    1: "take stock of what you've managed to do for yourself this month",
    2: "go over the month's spending and close one debt or bill",
    3: "finish a conversation or correspondence that's been dragging on",
    4: "clear out something at home that's long been in the way",
    5: "show someone what you've made", 6: "note which habits have stuck and which are worth letting go",
    7: "tell your partner or colleague what you've achieved together",
    8: "tell someone close to you honestly what's bothering you",
    9: "write down what you've learned this month", 10: "assess what went well at work and celebrate it",
    11: "thank your friends for their support", 12: "give yourself an evening of rest with nothing to do",
}

# The Sun moves into a new house of yours (for about a month)
INGRESS_TITLE = "The Sun moves into your {h} house"
INGRESS = "The Sun moves into your {h} house and will stay there for about a month. So over the coming weeks {focus}."

# A planet changes direction (the day comes from the library's exact moment)
STATION_TITLE = {"retro": "{planet} turns retrograde", "direct": "{planet} turns direct"}
STATION_MEANING = {"Mercury": "conversations, paperwork and agreements", "Venus": "relationships and money decisions",
                   "Mars": "things that need strength and resolve", "Jupiter": "plans for growth and learning",
                   "Saturn": "long-term tasks and duties"}
STATION_RETRO = ("{planet} turns retrograde, so for now {meaning} are better reviewed and finished than started "
                 "from scratch. It's moving through your {h} house, so this is about {about}.")
STATION_DIRECT = ("After its retrograde motion {planet} turns direct, so {meaning} gradually start moving. It's "
                  "moving through your {h} house, so this is about {about}.")
STATION_STEP = {"retro": "go back to an unfinished task before you start a new one",
                "direct": "pick up the task you put aside while the planet was retrograde"}

# Without a birth time (no houses)
NOTIME_NEW_TITLE = "New Moon {loc}"
NOTIME_NEW_TEXT = ("The new Moon is the start of a new lunar cycle: the Sun and Moon meet in one sign. Without a birth "
                   "time it's unknown which area of your life it touches, so only the day itself is shown here.")
NOTIME_NEW_STEP = "write down one thing you want to start this month, and take a small first step."
NOTIME_FULL_TITLE = "Full Moon {loc}"
NOTIME_FULL_TEXT = ("The full Moon is the peak of the lunar cycle: the Moon stands opposite the Sun. This is often "
                    "when it becomes clear where what you started at the new Moon has led. Without a birth time "
                    "it's unknown in which area of your life this shows more.")
NOTIME_FULL_STEP = "sum up what has worked over the last two weeks, and set aside one task you no longer need."
NOTIME_NOTE = ("Without a birth time the calendar has no houses and no Moon of your chart: it shows only aspects to "
               "the planets that are known for certain.")

# «Why this?»
WHY_SKY = "{planet} in the sky at noon on {day}: {pos}"
WHY_SKY_HOUSE = ", your {h} house"
WHY_EXACT = "Exact aspect ({aspect}): {when}, your computer's time"
WHY_RULE_TRANSIT = ("the day of the exact aspect (orb at the point up to {exact}°), transit orb {orb}° — as in the "
                    "transits")
WHY_LUNATION = "{what}: the Moon {loc}"
WHY_LUNATION_RULE = ("the moment is found between two noons from the angle between the Sun and Moon (0° — new Moon, "
                     "180° — full Moon), accurate to the day")
WHY_LUNATION_RULE_NOTIME = WHY_LUNATION_RULE + "; without a birth time there are no houses"
WHY_INGRESS_RULE = "the Sun's house is for noon UTC, by the cusps of your chart"
WHY_STATION = "Moment of the station: {when}, your computer's time"
WHY_STATION_RULE = "the moment of the change of direction comes from the library's exact calculation; the day is in your computer's time"
NEW_WORD, FULL_WORD = "New Moon", "Full Moon"

FREE_TEXT = "The texts and tips for each day are in the full report."

FRAGMENT_TABLES = ("POINT_ROLE", "HOUSE_ABOUT", "HOUSE_FOCUS", "RESULT", "NEW_START", "NEW_STEP", "FULL_SEE",
                   "FULL_STEP", "STATION_MEANING", "STATION_STEP", "POINT", "WHICH", "VERB", "MARS_STEP", "THE")
