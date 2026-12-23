"""English texts for «Quintiles and semi-sextiles» (stage 4, part 8, 21.12.2026). Keys and variants as texts_minor.

Ukrainian original: texts_minor.py (approved 02.12.2026). Only the words differ; the logic is in en_minor.py.
"""

TITLE = "Quintiles and semi-sextiles"
INTRO = ("Quintiles and semi-sextiles add to the major aspects, so read them after those. Astrologers disagree about "
         "how strong they are, so only the near-exact ones are shown here. A quintile can point to a knack for "
         "combining two qualities in your own way. A semi-sextile points to two different needs that are easier to "
         "reconcile in small steps.")
EMPTY = ("Your chart has no quintiles or semi-sextiles with an orb of up to {orb}° between the ten planets, the "
         "Ascendant and the MC. That doesn't mean you lack abilities. Other parts of the reading talk about them.")
ORB_TINY = "less than 0.1"
NAME = {"quintile": "quintile", "semi-sextile": "semi-sextile"}

# First sentence of an item (they take turns within the subsection)
FACT = {
    "quintile": ["In your chart, {a} forms a quintile with {b}.",
                 "{A} and {b} form a quintile in your chart.",
                 "There's a quintile, an angle of 72°, between {a} and {b} in your chart."],
    "semi-sextile": ["{A} and {b} form a semi-sextile in your chart.",
                     "In your chart, {a} forms a semi-sextile with {b}.",
                     "There's a semi-sextile, an angle of 30°, between {a} and {b} in your chart."],
}
AGAIN = "{A} also forms a {aspect} with {b}."

# What a point shows (after “{Point} shows …”)
ROLE = {
    "Sun": "where you put your energy", "Moon": "what gives you peace", "Mercury": "how you think and speak",
    "Venus": "what you enjoy", "Mars": "how you act", "Jupiter": "what you believe in",
    "Saturn": "where you need limits and order", "Uranus": "where you look for new solutions",
    "Neptune": "where you rely on imagination", "Pluto": "where you look for depth",
    "Ascendant": "how you take up new things", "Medium_Coeli": "what you're aiming for at work",
}
ROLES = "{A} shows {ra}, while {B} shows {rb}."
ROLE_ONE = "{A} shows {ra}."
ROLE_ONE_HOW = {"quintile": "{A} shows {ra}, and the quintile helps you use this in your own way.",
                "semi-sextile": "{A} shows {ra}, and this need doesn't always sit easily with the one described above."}

HOW = {
    "quintile": ["A quintile helps you combine these qualities in your own way.",
                 "A quintile is linked with a knack for combining them in an unusual way.",
                 "An angle like this can give you a way of finding your own mix of the two."],
    "semi-sextile": ["A semi-sextile joins two different needs that don't settle themselves on their own.",
                     "An angle like this doesn't cause open conflict, but it doesn't bring ease either.",
                     "A semi-sextile shows two needs that are worth bringing into agreement from time to time."],
}
NEIGHBOUR_SIGNS = ["Their signs sit side by side but are very different: {n1} and {n2}.",
                   "Their signs, {n1} and {n2}, are neighbours, yet very different in character."]

# The main conclusion for a pair: CORE[(point, point)] = (quintile, semi-sextile); None — the aspect can't happen
CORE = {
    ("Sun", "Moon"): (
        "So you can find your own way of combining what you're reaching for with what keeps you balanced.",
        "So what you want and what you need for peace of mind don't always match, and it's worth looking for a balance "
        "between them now and then."),
    ("Sun", "Venus"): (
        None,
        "So what matters to you and enjoyable company aren't always easy to combine."),
    ("Sun", "Mars"): (
        "So you can act in your own style and find an unexpected way of reaching your goal.",
        "So the urge to act at once and your wider aim sometimes pull in different directions."),
    ("Sun", "Jupiter"): (
        "So you can skilfully link your own goals to a wider meaning and inspire others with it.",
        "So the wish to broaden your horizons sometimes distracts you from what matters to you right now."),
    ("Sun", "Saturn"): (
        "So you can find your own way of bringing order and carrying out a plan step by step.",
        "So the wish to show what you can do and caution don't always agree, and decisions may take time."),
    ("Sun", "Uranus"): (
        "So you can find unusual routes to your goal and show yourself in a new light.",
        "So the need for change sometimes throws you off course when you're already heading for your chosen goal."),
    ("Sun", "Neptune"): (
        "So you can turn a fantasy into a plan others understand, and carry it out in your own way.",
        "So dreams and concrete goals don't always coincide, and at times it's hard to tell what you want."),
    ("Sun", "Pluto"): (
        "So you can see the heart of a situation and find a strong, if unusual, way of changing it.",
        "So the urge to control everything can quietly get in the way of simply being yourself."),
    ("Sun", "Ascendant"): (
        "So you can come across in a way that makes your intention clear straight away.",
        "So the first impression you make doesn't always show what you're really after."),
    ("Sun", "Medium_Coeli"): (
        "So you can combine personal goals with your work in your own recognisable way.",
        "So personal goals and the demands of work don't always match and need to be squared."),
    ("Moon", "Mercury"): (
        "So you can find the right words for feelings and explain them so that you're understood.",
        "So feelings and words don't always keep pace with each other, and talking about what you've been through isn't "
        "always easy."),
    ("Moon", "Venus"): (
        "So you can create a cosiness around you that others enjoy too.",
        "So what you like doesn't always bring you peace, and pleasant things can sometimes tire you."),
    ("Moon", "Mars"): (
        "So you can quickly sense what's needed and act precisely at the right moment.",
        "So irritation may show up before you've worked out what exactly upset you."),
    ("Moon", "Jupiter"): (
        "So you can support others in a way that calms them and helps them believe in themselves.",
        "So your generosity to others sometimes outweighs care for your own peace of mind."),
    ("Moon", "Saturn"): (
        "So you can calmly put your feelings in order and find something to lean on in a hard moment.",
        "So the need for warmth and the habit of holding back sometimes get in each other's way."),
    ("Moon", "Uranus"): (
        "So you can adapt to change quickly and find an unexpected source of calm.",
        "So the need for peace and the wish for change don't always get along, and your mood can shift suddenly."),
    ("Moon", "Neptune"): (
        "So you can sense people's moods finely and express that through creativity or care.",
        "So other people's moods pass to you easily, and at times it's hard to tell them from your own."),
    ("Moon", "Pluto"): (
        "So you can understand feelings deeply, your own and other people's, and help others get through hard times.",
        "So strong feelings sometimes build up unnoticed and then come out all at once."),
    ("Moon", "Ascendant"): (
        "So people can quickly sense your sincerity, and you can sense their mood.",
        "So the way you behave in public doesn't always show what you feel inside."),
    ("Moon", "Medium_Coeli"): (
        "So you can bring care and a feel for people into your work, and it gets noticed.",
        "So the demands of work sometimes clash with your need for rest and calm."),
    ("Mercury", "Venus"): (
        "So you can speak pleasantly and persuasively and find a graceful shape for a thought.",
        "So the wish to tell the truth and the wish to keep good relations sometimes don't coincide."),
    ("Mercury", "Mars"): (
        "So you can find a witty answer quickly and stand by your view without needless sharpness.",
        "So words can escape faster than you can weigh them."),
    ("Mercury", "Jupiter"): (
        "So you can explain complicated things simply and see the bigger picture behind small details.",
        "So big ideas sometimes swallow the details, and details sometimes swallow the main point."),
    ("Mercury", "Saturn"): (
        "So you can think clearly and consistently and find a solution that actually works.",
        "So fear of being wrong sometimes holds your thoughts back, and you put off a conversation or a decision."),
    ("Mercury", "Uranus"): (
        "So unexpected ideas may come to you that help you look at things differently.",
        "So your thoughts sometimes jump from one to another, and it's hard to finish what you've started."),
    ("Mercury", "Neptune"): (
        "So you can speak in images and find words for what others only feel.",
        "So facts and impressions sometimes get mixed, and important details are easy to miss."),
    ("Mercury", "Pluto"): (
        "So you can see what's behind the words and ask questions that go to the heart of things.",
        "So the wish to get to the bottom of things sometimes stops you from simply hearing someone out."),
    ("Mercury", "Ascendant"): (
        "So you can catch people's interest easily and quickly find something to talk about.",
        "So you sometimes say something you didn't mean because you're in a hurry to make an impression."),
    ("Mercury", "Medium_Coeli"): (
        "So you can explain your work persuasively, and that helps you move forward.",
        "So it's sometimes hard for you to describe your achievements in a way that gets them noticed."),
    ("Venus", "Mars"): (
        "So you can combine gentleness with determination and stand up for yourself in an attractive way.",
        "So the wish to keep the peace and the wish to act your own way don't always coincide."),
    ("Venus", "Jupiter"): (
        "So you can see beauty where others miss it, and share it.",
        "So generosity and a love of pleasant things sometimes lead to extra spending or promises."),
    ("Venus", "Saturn"): (
        "So you can combine taste with practicality and make things that last.",
        "So the need for warmth and caution in relationships don't always go together."),
    ("Venus", "Uranus"): (
        "So your taste can be distinctive, and your unusual combinations recognisable.",
        "So the need for closeness and the need for freedom sometimes pull in different directions."),
    ("Venus", "Neptune"): (
        "So you can feel beauty finely and create a mood that moves others.",
        "So you may see people as better than they are and be disappointed later."),
    ("Venus", "Pluto"): (
        "So you can feel people deeply and find strength in things that frighten others.",
        "So strong feelings sometimes mix with a wish to control, and closeness becomes tense."),
    ("Venus", "Ascendant"): (
        "So you can easily make a pleasant first impression in a style of your own.",
        "So the wish to be liked sometimes outweighs the wish to be yourself."),
    ("Venus", "Medium_Coeli"): (
        "So you can make useful work enjoyable for others too.",
        "So personal tastes and the demands of work aren't always easy to combine."),
    ("Mars", "Jupiter"): (
        "So you can take on bold projects and find an unexpected way of seeing them through.",
        "So enthusiasm sometimes pushes you to take on more than you have time for."),
    ("Mars", "Saturn"): (
        "So you can work with stamina and find the most effective order of action.",
        "So the urge to act and caution sometimes brake each other."),
    ("Mars", "Uranus"): (
        "So you can act quickly and resourcefully when circumstances change suddenly.",
        "So the urge to act at once sometimes leads to hasty steps."),
    ("Mars", "Neptune"): (
        "So you can act on inspiration and do it skilfully.",
        "So your energy sometimes scatters, and it's hard to tell where to direct it."),
    ("Mars", "Pluto"): (
        "So you can focus your strength on what matters and act decisively when others hesitate.",
        "So the urge to act and the wish to control everything sometimes create needless strain."),
    ("Mars", "Ascendant"): (
        "So you can tackle new things boldly and inventively, and it gets noticed.",
        "So you sometimes act more sharply than you meant to, and the first impression suffers."),
    ("Mars", "Medium_Coeli"): (
        "So you can take initiative at work and do things your way.",
        "So the wish to do things your way and the demands of work sometimes clash."),
    ("Jupiter", "Saturn"): (
        "So you can combine bold plans with a sober approach and make them real.",
        "So the wish to grow and the need for stability sometimes hold each other back."),
    ("Jupiter", "Uranus"): (
        "So unexpected opportunities may come your way, and you're quick to spot them.",
        "So the wish for new opportunities sometimes makes it hard to stick to your chosen path."),
    ("Jupiter", "Neptune"): (
        "So you can inspire others with ideas and dreams that mean something.",
        "So faith in the best sometimes makes it hard to see a situation as it is."),
    ("Jupiter", "Pluto"): (
        "So you can see big opportunities for change and find ways to use them.",
        "So the drive to grow sometimes turns into a wish to get everything done at once."),
    ("Jupiter", "Ascendant"): (
        "So you can come across as an open person who's interesting to be with.",
        "So you sometimes promise more than you plan to do in order to make a good impression."),
    ("Jupiter", "Medium_Coeli"): (
        "So you can see how to expand your work and find unusual ways to do it.",
        "So the wish to develop sometimes doesn't match what work needs right now."),
    ("Saturn", "Uranus"): (
        "So you can renew the familiar without breaking what already works.",
        "So you may want something new but not want to lose what you can lean on."),
    ("Saturn", "Neptune"): (
        "So you can give dreams a clear shape and bring them to life bit by bit.",
        "So a plan and a dream don't always join up at once, even if there may be no open conflict between them."),
    ("Saturn", "Pluto"): (
        "So you can withstand pressure and find a way to change what others think can't be changed.",
        "So the wish for change and the fear of losing stability sometimes keep you where you are."),
    ("Saturn", "Ascendant"): (
        "So you can come across as a collected person who knows how to find a way out.",
        "So reserve in public sometimes stops others seeing your warmth."),
    ("Saturn", "Medium_Coeli"): (
        "So you can progress steadily at work and find your own way of reaching goals.",
        "So being demanding of yourself at work sometimes holds you back more than it helps."),
    ("Uranus", "Ascendant"): (
        "So in an unfamiliar situation you can find an approach others hadn't thought of.",
        "So you may behave unexpectedly, even to yourself, when you want to show your independence."),
    ("Uranus", "Medium_Coeli"): (
        "So you can find unconventional solutions at work, and they're what set you apart.",
        "So the wish for freedom sometimes clashes with the demands and rules of work."),
    ("Neptune", "Ascendant"): (
        "So you can reach people through gentleness and imagination and create a special mood around you.",
        "So people sometimes see in you something other than you are, and it's hard to explain yourself."),
    ("Neptune", "Medium_Coeli"): (
        "So you can bring imagination and compassion into your work, and that makes it special.",
        "So dreams of a calling sometimes don't match what can be done at work right now."),
    ("Pluto", "Ascendant"): (
        "So you can make a strong impression and notice what people are hiding.",
        "So you sometimes hold yourself warily, and it's hard for people to get close to you."),
    ("Pluto", "Medium_Coeli"): (
        "So you can change your work, or your approach to it, deeply and in your own way.",
        "So the wish to have influence at work sometimes leads to a struggle that drains you."),
}

# Advice for a pair: STEP[(point, point)] = (quintile, semi-sextile)
STEP = {
    ("Sun", "Moon"): (
        "choose something that both brings you closer to your goal and gives you peace, and do it regularly.",
        "before an important decision, write down what you want and what you need to feel calm. Look for an option that "
        "has both."),
    ("Sun", "Venus"): (
        None,
        "when you're invited somewhere, check before answering whether you'll still have an hour to rest that day."),
    ("Sun", "Mars"): (
        "when you take on something difficult, think of at least one way to do it differently from usual.",
        "before diving into something, write one sentence about how it brings you closer to your goal."),
    ("Sun", "Jupiter"): (
        "tell someone about your goal in a way that shows who else it could help.",
        "when you want to take on something new and big, first check there'll be time left for what you've already "
        "started."),
    ("Sun", "Saturn"): (
        "break one big plan into a few stages and put a date for the first one in your calendar.",
        "when doubts hold up a decision, name one condition under which you're ready to start, and check whether it's "
        "already met."),
    ("Sun", "Uranus"): (
        "this week, try a new way of doing a familiar task and notice what changed.",
        "before changing something abruptly, ask yourself whether it brings you closer to the goal you've already "
        "chosen."),
    ("Sun", "Neptune"): (
        "write down one dream and next to it the first small step you can take this week.",
        "when you're unsure what you want, describe what the result would look like in a year, and reread it the next "
        "day."),
    ("Sun", "Pluto"): (
        "when something isn't working, write down three possible reasons and start with the one you usually avoid.",
        "notice one thing you keep under full control, and let someone do it their way."),
    ("Sun", "Ascendant"): (
        "before meeting someone new, think of one sentence about what you're excited about right now.",
        "when someone jumps to a conclusion about you, briefly say what really matters to you."),
    ("Sun", "Medium_Coeli"): (
        "add one detail to your current work that shows your own approach.",
        "write down which part of your work really matters to you and which is only a duty, and think how to do more of "
        "the first."),
    ("Moon", "Mercury"): (
        "in the evening, write a few sentences about what you felt during the day, in your own words.",
        "when it's hard to explain how you are, start with a simple “Right now I'm…” and add one word."),
    ("Moon", "Venus"): (
        "change one small thing in your space so that it's nicer for you and your guests.",
        "after a pleasant but tiring get-together, plan an hour of quiet for yourself."),
    ("Moon", "Mars"): (
        "when you feel something needs to change, take a first small step the same day.",
        "when you feel irritated, take a few deep breaths or go for a walk first, then answer."),
    ("Moon", "Jupiter"): (
        "tell someone who's worried right now what exactly you value in them.",
        "before agreeing to help, check you'll have enough energy left for yourself."),
    ("Moon", "Saturn"): (
        "make a short list of what helps you calm down and keep it close at hand.",
        "once a week, tell someone close about one of your feelings, even if you'd rather keep quiet."),
    ("Moon", "Uranus"): (
        "when plans change, think of one small new thing that will help you feel good.",
        "when your mood changes suddenly, note what happened just before, so you can spot a pattern later."),
    ("Moon", "Neptune"): (
        "try to express your mood in a drawing, music or a few words in a note.",
        "after a conversation that drained you, ask yourself which of those feelings are yours and which aren't."),
    ("Moon", "Pluto"): (
        "when someone shares something difficult, just listen and name the feeling you heard.",
        "every few days, write down what got to you, so the feelings don't pile up."),
    ("Moon", "Ascendant"): (
        "somewhere new, start the conversation by asking how the other person is feeling.",
        "if you have to hide tiredness around others, let yourself take a short break alone."),
    ("Moon", "Medium_Coeli"): (
        "think how you could look after people in your work, and take one such step.",
        "block out time in your schedule with no work matters and guard it like an important meeting."),
    ("Mercury", "Venus"): (
        "rewrite an important message so that it's not only accurate but pleasant to read.",
        "before a difficult conversation, write down your main point and one warm sentence to start with."),
    ("Mercury", "Mars"): (
        "in an argument, give one unexpected example instead of repeating your point.",
        "before answering an unpleasant message, wait at least ten minutes."),
    ("Mercury", "Jupiter"): (
        "explain a complicated subject to someone in one sentence and one example.",
        "after reading or talking, write down the main idea and one detail worth remembering."),
    ("Mercury", "Saturn"): (
        "make a three-point plan for something complicated and start with the first.",
        "write a draft of what you're afraid to say, and let it be imperfect."),
    ("Mercury", "Uranus"): (
        "carry a notebook or your phone so you can jot down unexpected ideas at once.",
        "when a new idea appears, write it down, but finish what you've already started first."),
    ("Mercury", "Neptune"): (
        "try describing a familiar mood or place through a comparison.",
        "after an important conversation, note what exactly you agreed on and send a short summary."),
    ("Mercury", "Pluto"): (
        "in your next conversation, ask one question that helps get to the real reason.",
        "in a conversation, first repeat what you heard in your own words, then ask."),
    ("Mercury", "Ascendant"): (
        "before a meeting, think of one interesting question to start with.",
        "in new company, listen for a few minutes first, then talk about yourself."),
    ("Mercury", "Medium_Coeli"): (
        "prepare a one-minute account of what you do and why it's useful.",
        "write down three things that went well at work last month and share at least one."),
    ("Venus", "Mars"): (
        "when you ask for something, say directly what you want and add what it will give you both.",
        "when you want to agree for the sake of peace, first say one sentence about what you want."),
    ("Venus", "Jupiter"): (
        "show someone a place, book or piece of music that inspires you, and say why.",
        "before an unplanned purchase or promise, put the decision off until the next day."),
    ("Venus", "Saturn"): (
        "take something you use every day and make it both handier and nicer.",
        "tell someone you value what exactly you're grateful to them for."),
    ("Venus", "Uranus"): (
        "try an unusual combination in your clothes, a design or a gift, and watch the reaction.",
        "tell someone close how much time alone you need, so it isn't taken as pulling away."),
    ("Venus", "Neptune"): (
        "this week, find time for art that moves you and share it with someone.",
        "when a new person fascinates you, write down what you actually know about them and what you only imagine."),
    ("Venus", "Pluto"): (
        "write down what moved you deeply in a book, film or conversation, and why.",
        "when you feel jealous or want to control, put your worry into words rather than actions."),
    ("Venus", "Ascendant"): (
        "add one detail to your look that you really like, even if it's unusual.",
        "notice when you agree only to be liked, and at least once say what you think."),
    ("Venus", "Medium_Coeli"): (
        "prepare two versions of one piece of work and ask someone you trust which is handier and why.",
        "find something you enjoy in your work and give it more time."),
    ("Mars", "Jupiter"): (
        "choose something that inspires you and decide on a first step you can take today.",
        "before taking up something new, finish or set aside one of the things already started."),
    ("Mars", "Saturn"): (
        "spread a complicated task over a few days and do one item each day.",
        "when you feel stuck, take the smallest action you can, something that takes no more than ten minutes."),
    ("Mars", "Uranus"): (
        "when things don't go to plan, think of two new ways to act and choose one.",
        "before making a sharp decision, give yourself at least an hour to think."),
    ("Mars", "Neptune"): (
        "choose something you believe in and give it a little time this week.",
        "when you're low on energy, write down one concrete action for today and take on nothing else."),
    ("Mars", "Pluto"): (
        "decide what matters most right now and give it the best time of your day.",
        "when you want to push so that things go your way, first ask what the other person thinks."),
    ("Mars", "Ascendant"): (
        "with something new, take the first step today without waiting for the perfect moment.",
        "in a new situation, watch for a few minutes first, then act."),
    ("Mars", "Medium_Coeli"): (
        "suggest one idea at work that you can carry out yourself.",
        "when work rules annoy you, write down which part of the job you can do your own way."),
    ("Jupiter", "Saturn"): (
        "write down one big goal and next to it three steps that will bring you closer within a month.",
        "when you're unsure whether to take up something new, estimate how much time and energy it will take each week."),
    ("Jupiter", "Uranus"): (
        "this week, say yes to one new offer that interests you.",
        "before grabbing a new opportunity, compare it with what you already have."),
    ("Jupiter", "Neptune"): (
        "tell someone you trust about your dream and ask what they think.",
        "before an important decision, write the facts down separately from your hopes."),
    ("Jupiter", "Pluto"): (
        "write down one change that would really improve your life and take the first step.",
        "choose one big goal for this year and set the others aside."),
    ("Jupiter", "Ascendant"): (
        "in new company, talk about what inspires you right now.",
        "before promising something, check you have time for it."),
    ("Jupiter", "Medium_Coeli"): (
        "write down what you'd like to learn for work and find a first source for it.",
        "choose one new skill that will help with your current work and start with that."),
    ("Saturn", "Uranus"): (
        "choose one old way of working and improve one detail of it.",
        "pick one daily habit and try another version for a week. Then decide which suits you better."),
    ("Saturn", "Neptune"): (
        "choose one plan and decide how much time you can give it each week.",
        "write down one dream and next to it a first step that takes no more than half an hour."),
    ("Saturn", "Pluto"): (
        "pick one long-standing problem and write a three-step plan for solving it gradually.",
        "name one thing that hasn't worked for a long time and decide what you'll do about it this month."),
    ("Saturn", "Ascendant"): (
        "in a new situation, suggest a plan of action, even a simple one.",
        "somewhere new, say a few words about yourself, even if you'd rather stay quiet."),
    ("Saturn", "Medium_Coeli"): (
        "set one professional goal for the year and mark three checkpoints in your calendar.",
        "write down a work task you've already done well, even if it seems minor."),
    ("Uranus", "Ascendant"): (
        "before something new, write down your usual way of starting and another, quite different one. Choose the one "
        "that's easier to try.",
        "when you notice you're acting against expectations, ask yourself whether you really want to."),
    ("Uranus", "Medium_Coeli"): (
        "suggest one new solution at work and agree how to test it.",
        "find a task at work where you can choose for yourself how to do it."),
    ("Neptune", "Ascendant"): (
        "in new company, share something that inspires you: music, a film or an idea.",
        "when you feel you've been misunderstood, say plainly what you meant."),
    ("Neptune", "Medium_Coeli"): (
        "find room for a creative approach at work and try it this week.",
        "write down what your ideal job would look like and find at least one similar feature in your current one."),
    ("Pluto", "Ascendant"): (
        "in an important conversation, trust your first impression but check it with one question.",
        "in new company, share one simple thing about yourself, to make it easier for people to start talking."),
    ("Pluto", "Medium_Coeli"): (
        "decide on one thing at work that's worth changing and suggest how to do it.",
        "when a struggle for influence starts at work, ask yourself whether it's worth your energy."),
}

# Where it shows in life: the planet's house. SCENE — quintile (after “so …”), NEED — semi-sextile
SCENE = {
    "Sun": {
        1: "your own style shows as soon as you take up something new",
        2: "you can find your own way of earning or managing money",
        3: "your approach shows in how you explain things and learn",
        4: "you can set up your home your own way, so that it fills you up",
        5: "this ability shows most in creativity, hobbies and play",
        6: "you can find a handier way of doing everyday tasks",
        7: "this ability shows most in joint ventures and agreements",
        8: "you can find a way out of hard situations when others are lost",
        9: "you can combine knowledge from different fields into a view of your own",
        10: "your style can become your calling card at work",
        11: "you can offer friends or a team unusual ideas",
        12: "your best ideas may come when you're alone",
    },
    "Moon": {
        1: "people can quickly sense your sincerity",
        2: "you can sense what's worth spending on and what isn't",
        3: "you can put feelings into just the right words",
        4: "you can create a special cosiness at home",
        5: "feelings flow easily into your creativity or play",
        6: "you can sense which daily rhythm suits you",
        7: "you can sense finely what another person needs",
        8: "you can support someone in a crisis so that it eases for them",
        9: "you can sense what knowledge you really need",
        10: "you can bring care into your work, and it gets noticed",
        11: "you can sense the mood of a group and keep it up",
        12: "you can understand your feelings when you spend time on your own",
    },
    "Mercury": {
        1: "you can catch people's interest with your thinking at once",
        2: "you can find practical solutions in money matters",
        3: "in talks and studies you can find just the right word",
        4: "you can find a way to reach agreement at home",
        5: "you can play with words, joke and invent stories",
        6: "you can organise daily tasks so that they take less time",
        7: "you can find words that help you reach agreement with others",
        8: "you can talk about hard things calmly and clearly",
        9: "you can explain complex ideas in simple words",
        10: "you can present your work persuasively",
        11: "you can bring people together around a shared idea",
        12: "your thoughts may come together best when you write for yourself",
    },
    "Venus": {
        1: "your taste shows in how you look and carry yourself",
        2: "you can find beautiful things at a sensible price",
        3: "you can speak pleasantly and find common ground",
        4: "you can make your home beautiful and cosy",
        5: "this ability shows in creativity, hobbies and dates",
        6: "you can make everyday tasks more pleasant",
        7: "in joint work you can see a solution that suits both sides",
        8: "you can sense how to grow closer to someone without rushing",
        9: "you can find beauty in other cultures and ideas",
        10: "your taste can become a visible part of your work",
        11: "you can easily find friends with shared interests",
        12: "you can find joy in quiet things that others don't notice",
    },
    "Mars": {
        1: "you can take up new things decisively and resourcefully",
        2: "you can find energetic ways to earn",
        3: "you can find an answer quickly in an argument",
        4: "you can take on household jobs and do them your own way",
        5: "this ability shows in sport, creativity or games",
        6: "you can quickly work out how to handle your workload",
        7: "you can stand up for yourself honestly and inventively in joint matters",
        8: "you can act decisively when things get tough",
        9: "you can defend your convictions with passion",
        10: "you can show initiative at work and lead the way",
        11: "you can fire up friends or a team with a shared cause",
        12: "you can do your best work when no one is rushing you",
    },
    "Jupiter": {
        1: "you can inspire people from the very first impression",
        2: "you can see how to grow your resources",
        3: "you can explain things engagingly and teach others",
        4: "you can make your home a place people are glad to come to",
        5: "this ability shows in creativity and hobbies",
        6: "you can see a wider meaning in everyday work",
        7: "you can find agreements that benefit both sides",
        8: "you can see opportunities even in a crisis",
        9: "you can bring knowledge from different fields into one picture",
        10: "you can see how to expand your work",
        11: "you can gather like-minded people around you",
        12: "you can find meaning in quiet and reflection",
    },
    "Saturn": {
        1: "you can come across as someone who can be relied on",
        2: "you can build a financial plan that actually works",
        3: "you can explain complex things clearly and in order",
        4: "you can set up order at home that suits everyone",
        5: "you can go on refining a favourite pursuit for years",
        6: "you can organise daily work so that it runs smoothly",
        7: "you can reach agreements reliably and honestly",
        8: "you can keep a cool head in a crisis",
        9: "you can master new things deeply and systematically",
        10: "you can build a career step by step",
        11: "you can take on organising a joint project",
        12: "you can work with focus on your own",
    },
    "Uranus": {
        1: "you can turn up in unexpected ways and be remembered",
        2: "you can find unusual ways to earn",
        3: "in a conversation you can ask a question that shows a familiar topic from another side",
        4: "you can set up your home in an unusual but practical way",
        5: "you can come up with original ideas for creativity or play",
        6: "you can find new ways of doing everyday things",
        7: "you can offer unconventional solutions in joint matters",
        8: "you can find an unexpected way out of a crisis",
        9: "you can see things from an unusual angle",
        10: "you can be an innovator in your work",
        11: "you can bring friends or a team fresh ideas",
        12: "unexpected insights may come to you when you're alone",
    },
    "Neptune": {
        1: "people can sense a special softness and imagination in you",
        2: "you can sense what work would bring you both money and inspiration",
        3: "you can speak in images and inspire with words",
        4: "you can create an atmosphere of calm at home",
        5: "this ability shows in music, drawing or other creativity",
        6: "you can bring creativity into everyday work",
        7: "you can sense another person without many words",
        8: "you can feel for people in their hardest moments",
        9: "you can sense meaning where others see only facts",
        10: "you can bring imagination and compassion into your work",
        11: "you can inspire friends with a shared dream",
        12: "your imagination works best in quiet",
    },
    "Pluto": {
        1: "you can make a strong impression without many words",
        2: "you can see how to make resources work harder",
        3: "you can ask questions that get to the heart of things",
        4: "you can change how things are done at home once they're outdated",
        5: "this ability shows in deep, powerful creativity",
        6: "you can find and remove the cause of everyday troubles",
        7: "you can understand what's really going on in relationships",
        8: "you can go through crises and find new strength in them",
        9: "you can study what interests you in depth",
        10: "you can change your work deeply and in your own way",
        11: "you can influence a group when it needs to change",
        12: "you can understand your own deeper motives when you're alone",
    },
}
NEED = {
    "Sun": {
        1: "you need to show yourself as you are",
        2: "you need to earn your own money and decide what to spend it on",
        3: "you need your opinion to be heard",
        4: "at home you need a space of your own",
        5: "you need things you do for joy, where you can show who you are",
        6: "in everyday work you need to see your own contribution",
        7: "in relationships you need to stay yourself",
        8: "in hard situations you need to keep your own choice",
        9: "you need your own view of the world",
        10: "at work you need to reach your own goal",
        11: "among friends you need a role of your own",
        12: "you may need solitude to recover your energy",
    },
    "Moon": {
        1: "you need people to see how you're feeling",
        2: "security in money and belongings gives you peace",
        3: "talking over what you've been through gives you peace",
        4: "at home you need cosiness and predictability",
        5: "you need simple pleasures to lift your mood",
        6: "a comfortable daily rhythm gives you peace",
        7: "you need someone close to share things with",
        8: "you often keep your feelings to yourself until you trust someone",
        9: "a sense of meaning and space gives you peace",
        10: "you need to be valued at work",
        11: "you need friends around whom you feel at ease",
        12: "you need time alone to sort out your feelings",
    },
    "Mercury": {
        1: "you tend to say what you think straight away",
        2: "you think practically and weigh the consequences",
        3: "in conversation you move quickly from one topic to another",
        4: "at home you often talk over plans and news",
        5: "you love playing with words and ideas",
        6: "at work you focus on details and order",
        7: "you need to talk decisions over with others",
        8: "you tend to think long and deeply about hard things",
        9: "big ideas and other points of view interest you",
        10: "at work you do a lot of explaining and negotiating",
        11: "you love swapping ideas with friends",
        12: "you often keep your thoughts to yourself",
    },
    "Venus": {
        1: "you need to look good and be liked",
        2: "you enjoy spending on beautiful, good-quality things",
        3: "you enjoy light conversation and new acquaintances",
        4: "at home you care about beauty and comfort",
        5: "creativity, fun and dates bring you joy",
        6: "you like daily work to go on in a pleasant atmosphere",
        7: "in relationships you care about harmony and equality",
        8: "closeness means deep trust to you",
        9: "you like discovering new cultures and places",
        10: "at work you need to be valued and liked",
        11: "you often find pleasant moments among friends",
        12: "quiet, private things bring you joy",
    },
    "Mars": {
        1: "you tend to act quickly and go first",
        2: "you go after earnings with energy",
        3: "in conversation you're quick to defend your opinion",
        4: "at home you take matters into your own hands",
        5: "you need movement, excitement and competition",
        6: "in daily work you tend to do everything quickly",
        7: "in relationships you say directly what you want",
        8: "in a crisis you tend to act decisively",
        9: "you defend your convictions passionately",
        10: "at work you aim to act independently",
        11: "in a team you take the initiative",
        12: "you often keep irritation to yourself",
    },
    "Jupiter": {
        1: "you need to stay open to new things",
        2: "you tend to spend generously",
        3: "you like learning and sharing what you know",
        4: "at home you need space and hospitality",
        5: "you need pursuits that widen your horizons",
        6: "at work you need to see the meaning",
        7: "in relationships you value generosity and trust",
        8: "you believe even a crisis can lead to something better",
        9: "you care about travel, study and a search for meaning",
        10: "at work you aim to grow and find bigger opportunities",
        11: "you need a wide circle of like-minded people",
        12: "quiet and reflection give you your strength back",
    },
    "Saturn": {
        1: "in public you hold yourself with reserve and care",
        2: "with money you need a plan and a reserve",
        3: "you choose your words very carefully",
        4: "at home you may need clear rules",
        5: "you're demanding of yourself in creative work",
        6: "in daily work you need order and a timetable",
        7: "in relationships you need clear agreements",
        8: "you find it hard to trust others until you've checked",
        9: "in study you're used to system and depth",
        10: "at work you're demanding of yourself and careful",
        11: "among friends you keep to a small circle of tried and tested people",
        12: "you often keep your worries to yourself",
    },
    "Uranus": {
        1: "you need to act independently",
        2: "your income may be uneven",
        3: "in conversation you often jump to new ideas",
        4: "at home you need freedom rather than a rigid routine",
        5: "you need unusual hobbies",
        6: "at work you find it hard to stick to one timetable for long",
        7: "in relationships you need freedom",
        8: "in a crisis you tend to change everything at once",
        9: "unusual ideas attract you",
        10: "at work you need freedom to decide",
        11: "you're drawn to unusual people and communities",
        12: "new ideas come to you suddenly when you're alone",
    },
    "Neptune": {
        1: "people often see in you what they want to see",
        2: "you're careless or dreamy about money",
        3: "in conversation you sometimes guess more than you ask",
        4: "at home you need quiet and a dreamy atmosphere",
        5: "you need creative work where your imagination can run free",
        6: "in daily work you find it hard to keep to a clear timetable",
        7: "in relationships you tend to idealise the other person",
        8: "you easily take on other people's feelings",
        9: "spiritual searching and far-off dreams attract you",
        10: "at work you look for a calling, not just a pay packet",
        11: "among friends you may give more than you get",
        12: "you need time alone to recover",
    },
    "Pluto": {
        1: "you stay on your guard until you trust",
        2: "with money you need to control everything",
        3: "in conversation you look for hidden meaning",
        4: "at home you need to have a say in what happens",
        5: "you throw yourself into things deeply and completely",
        6: "at work you tend to control everything",
        7: "in relationships you need depth and complete trust",
        8: "crises change you profoundly",
        9: "you search for truth and aren't satisfied with easy answers",
        10: "at work you need to have influence",
        11: "in a group you notice the hidden struggle for influence",
        12: "you keep deep experiences to yourself",
    },
}

ANGLE = {
    "Ascendant": {"Ari": "boldness and directness", "Tau": "calm and an unhurried manner",
                  "Gem": "curiosity and lightness", "Can": "sensitivity and caution",
                  "Leo": "generosity and confidence", "Vir": "attention to detail", "Lib": "politeness and tact",
                  "Sco": "an eye for what's essential", "Sag": "openness and optimism",
                  "Cap": "reserve and composure", "Aqu": "independence and friendliness",
                  "Pis": "gentleness and sensitivity"},
    "Medium_Coeli": {"Ari": "a wish to run things yourself", "Tau": "a drive for lasting results",
                     "Gem": "a knack for explaining", "Can": "care for people", "Leo": "a wish to be noticed",
                     "Vir": "a love of accuracy", "Lib": "a knack for reaching agreement",
                     "Sco": "a drive to get to the bottom of things", "Sag": "a drive for wider horizons",
                     "Cap": "persistence and responsibility", "Aqu": "a wish to change the usual way",
                     "Pis": "sensitivity and imagination"},
}
ANGLE_LINE = "{A} {loc} adds {x}."
SCENE_FIRST = "{A} is in the {nth} house, so {scene}."
SCENE_SECOND = "{A} is in the {nth} house, which means {scene}."
SCENE_SAME = "{A} is also in the {nth} house, which means {scene}."
NEED_HOUSES = "{A} is in the {n1} house, and {b} in the {n2}."
NEED_SAME = "{A} and {b} are both in the {nth} house."
NEED_ONE = "{A} is in the {nth} house, so {need}."
NEED_JOIN = "{x}, while {y}."
NEED_ALSO = "{x}. At the same time, {y}."

# Extra circumstances (only “Full” and PDF)
MORE_LEAD = ["Other aspects affect this link too.", "Other aspects in your chart matter here as well.",
             "Other aspects add to this link."]
MORE_LEAD_ONE = ["One more aspect matters here.", "One more aspect adds to this link.",
                 "One more aspect affects this link."]
MORE_LINE = "{other} {rel} {target}, so {text}."
REL = {"soft": "is in harmony with", "conj": "sits next to", "hard": "is in tension with"}
OTHER = {
    "Sun": {"soft": "it's easier for you to lean on your own goals",
            "conj": "a lot depends on what you yourself want",
            "hard": "you sometimes have to choose between your own aim and other needs"},
    "Moon": {"soft": "it may be easier for you to say calmly what matters to you",
             "conj": "a lot depends on your mood",
             "hard": "your mood sometimes stops you doing what you've decided"},
    "Mercury": {"soft": "it's easier for you to put your idea into words",
                "conj": "a lot depends on how you think and talk about it",
                "hard": "words sometimes run ahead of thought"},
    "Venus": {"soft": "it's easier for you to reach agreement gently",
              "conj": "it matters that the work brings you pleasure",
              "hard": "the wish to please sometimes gets in the way"},
    "Mars": {"soft": "it may be easier for you to act consistently once you've picked a first step",
             "conj": "it takes plenty of energy and movement",
             "hard": "you sometimes want to act before you've thought it through"},
    "Jupiter": {"soft": "it may be easier for you to share your idea openly",
                "conj": "there's more faith and more scope",
                "hard": "you sometimes want to take on more than you can realistically do"},
    "Saturn": {"soft": "it's easier for you to finish what you start",
               "conj": "it takes patience and a plan",
               "hard": "doubts and caution sometimes slow you down"},
    "Uranus": {"soft": "it's easier for you to try new things",
               "conj": "it may matter to you to decide for yourself how to act",
               "hard": "sudden changes sometimes throw off your rhythm"},
    "Neptune": {"soft": "imagination and intuition help you",
                "conj": "the line between dream and reality grows thin",
                "hard": "you sometimes want to act on a hunch"},
    "Pluto": {"soft": "you have the strength for deep change",
              "conj": "there's a lot of power that's worth steering consciously",
              "hard": "the wish to control everything sometimes gets in the way"},
    "Ascendant": {"soft": "people easily notice your strength",
                  "conj": "your style shows from the first impression",
                  "hard": "it's sometimes hard to show people what matters to you"},
    "Medium_Coeli": {"soft": "work often gives you a chance to use it",
                     "conj": "work becomes especially important for this",
                     "hard": "the demands of work sometimes pull the other way"},
}
SHARED = ("People born within a few days or months of you may have this angle too. Their houses, though, depend on the "
          "time and place of birth, so this aspect shows up differently in each life.")
SLOW = ("{A} and {b} move slowly, so many people born in nearby years have this aspect. On its own it says little "
        "about your personal character. Aspects to the Sun, Moon, Mercury, Venus, Mars and the Ascendant tell more about "
        "you.")

RULE = ("A quintile is 72°, a semi-sextile 30°, orb up to {orb}° (calculated by the library); circumstances are "
        "major aspects up to 4°.")

STEP_PAIR = "{A} and {b}"
STEP_HOUSE = "{A} in the {nth} house"
HOUSE_STEP = {
    "quintile": {
        1: "start one new thing your own way and notice how others react.",
        2: "write down one of your skills that could help you earn or save, and try using it.",
        3: "when you learn something new, explain the main idea in two ways, for example in words and in a drawing.",
        4: "change one detail at home so the space suits you better.",
        5: "give an hour this week to a hobby where you can experiment.",
        6: "find a daily chore that could be simpler and try a new way.",
        7: "suggest a new way of sharing the work to whoever you're doing something with.",
        8: "when a difficult situation comes up, write down three possible ways out before choosing.",
        9: "choose a topic that interests you and look for a view opposite to yours.",
        10: "show one thing at work that you've done your own way and ask for feedback.",
        11: "offer friends or a team one idea for something to do together.",
        12: "set aside half an hour of quiet and write down the thoughts that come.",
    },
    "semi-sextile": {
        1: "before something new, ask yourself what you want, not what's expected of you.",
        2: "once a week, look through your spending and mark what really makes you happy.",
        3: "in conversation, check you've been understood rather than just guessing.",
        4: "name one rule at home that you treat as obvious and talk it over with those you live with. If you live "
           "alone, check whether you still need it.",
        5: "plan one thing purely for joy and don't turn it into a duty.",
        6: "plan your day with a little slack for the unexpected.",
        7: "tell someone close about one of your needs directly, without hinting.",
        8: "before an important decision about shared money or trust, give yourself a day to think.",
        9: "test one of your beliefs in a conversation with someone who thinks differently.",
        10: "write down what matters to you in your work and what matters to others, and compare.",
        11: "before agreeing to a joint project, check you really have the time.",
        12: "plan one quiet evening for yourself this week and don't fill it with other things.",
    },
}
