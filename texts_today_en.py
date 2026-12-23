"""English texts for the «Today for you» card (stage 4, part 9, 21.12.2026). Keys as texts_today.

Visible text has no astrological words and no numbers (voice rule 13); the data are only under «Why this?».
"""

TITLE = "Today for you"
MAIN_LABEL = "What matters now"
MOOD_LABEL = "Mood of the day"
PACE_LABEL = "Pace"

# (what's going on, advice); easy — support, intense — a strong influence, hard — tension
MAIN = {
    "Sun": {
        "easy": ("These days it's easier to be yourself: you have more energy and confidence than usual, and others "
                 "notice.",
                 "A good time to take up something you've long wanted to show."),
        "intense": ("These days a lot of attention is on you: you want to do things your way, and your energy runs "
                    "out faster.",
                    "Choose one thing that really matters and don't spread yourself thin."),
        "hard": ("These days your plans may run into other people's plans or into circumstances, and your confidence "
                 "wavers.",
                 "It helps not to prove you're right every minute but to get on with your own thing calmly."),
    },
    "Moon": {
        "easy": ("Your feelings are calmer now, and it's easier to look after yourself and those close to you.",
                 "A good time for things at home and warm conversations."),
        "intense": ("Your feelings are stronger than usual now, and small things may hit deeper.",
                    "Leave yourself time for quiet and rest."),
        "hard": ("Your mood is changeable now: you want comfort, while circumstances ask for something else.",
                 "It helps to name to yourself what exactly worries you, which makes it easier to let go."),
    },
    "Mercury": {
        "easy": ("Your thoughts are clearer now, and conversations and messages come more easily.",
                 "A good time to agree on something important or learn something new."),
        "intense": ("Your head is busy now: there are more thoughts and talks, and they take a lot of energy.",
                    "Write down what matters, so nothing gets lost."),
        "hard": ("It's easier now to misunderstand each other in conversation, and decisions may come with doubts.",
                 "Before answering sharply, it's worth asking what the other person meant."),
    },
    "Venus": {
        "easy": ("It's easier now to enjoy pleasant things and find common ground with people.",
                 "A good time to see people dear to you, or to buy something you've been thinking over."),
        "intense": ("The wish for pleasure and closeness is stronger than usual now.",
                    "Notice what really makes you happy and what only distracts you."),
        "hard": ("There may be some tension now in your dealings with people or in money matters: what you want and "
                 "what's possible don't match.",
                 "Before a big expense, take a day to think."),
    },
    "Mars": {
        "easy": ("You have more energy now, and it's easy to put it into something useful.",
                 "A good time to get moving or to take on something that needs determination."),
        "intense": ("You have plenty of energy now, and it looks for a way out, sometimes through haste or "
                    "irritation.",
                    "Give your body some movement: a walk or a workout will ease the extra tension."),
        "hard": ("It's easy to rush or flare up now, and obstacles annoy you more.",
                 "It helps to pause before sharp words and decisions."),
    },
    "Jupiter": {
        "easy": ("You have more faith in yourself now and are more open to new opportunities.",
                 "A good time to start studying, a trip or something that widens your world."),
        "intense": ("You want more now: plans, promises and opportunities pile up.",
                    "Pick the ones you can really manage."),
        "hard": ("It's easy now to overestimate your strength or promise too much.",
                 "Check that you have the time and energy for everything you take on."),
    },
    "Saturn": {
        "easy": ("It's easier to stay focused now, and patience brings visible results.",
                 "A good time for tasks that need order and a steady approach."),
        "intense": ("Your duties feel heavier now, and things need a serious approach.",
                    "Break the load into small steps and don't expect everything of yourself at once."),
        "hard": ("Circumstances may feel strict now, and things may move more slowly than you'd like.",
                 "It helps to remember that what's built slowly stands for a long time."),
    },
    "Uranus": {
        "easy": ("It's easier now to try new things and change what you've grown tired of.",
                 "A good time for a fresh idea or an unexpected decision."),
        "intense": ("You want freedom and change more strongly now, and the familiar may suddenly feel tight.",
                    "Change things gradually, without breaking what's dear to you."),
        "hard": ("Plans may change unexpectedly now, which can leave you uneasy.",
                 "It helps to leave some slack in your schedule for surprises."),
    },
    "Neptune": {
        "easy": ("Your imagination and sensitivity to others are stronger now.",
                 "A good time for creative work, music or helping someone."),
        "intense": ("You're more sensitive than usual now, and the line between dream and reality grows thin.",
                    "Keep something concrete next to your dreams: a to-do list or a plan."),
        "hard": ("It's easier now to get confused or miss something, and you may have less energy.",
                 "Check important documents and agreements twice."),
    },
    "Pluto": {
        "easy": ("It's easier now to get to the root of things and change what has long needed changing.",
                 "A good time to get rid of what you don't need: things, habits or tasks."),
        "intense": ("Your feelings are deeper and stronger now, and you want to keep everything under control.",
                    "Notice where control helps and where it only wears you out."),
        "hard": ("Questions of power and control may flare up now, in you or around you.",
                 "It helps to let go of what you truly can't change."),
    },
    "Ascendant": {
        "easy": ("New people and situations come more easily now, and first impressions go well.",
                 "A good time to meet people, go to an interview or refresh your look."),
        "intense": ("You're more visible to others now, and the way you present yourself counts for more.",
                    "Look after your body: sleep, movement and food affect how you feel more than usual."),
        "hard": ("Other people or circumstances may press on you now, and you may want to defend yourself.",
                 "It helps not to take every remark personally."),
    },
    "Medium_Coeli": {
        "easy": ("Your efforts at work and towards your goals are more noticeable now, and things move more easily.",
                 "A good time to show the results of your work or take up your next goal."),
        "intense": ("A lot of attention is on your goals now and on what you do in life.",
                    "Decide which goal matters most to you right now."),
        "hard": ("Obstacles or other people's demands may appear now on the way to your goals.",
                 "It helps not to give up the goal but to look for another way to it."),
    },
}

QUIET = ("There are no strong outside influences on you these days.",
         "A good time to live at your own pace and finish what you've started.")

MOOD_HOUSE = {
    1: "Today you want to think more about yourself: how you feel, how you look and what you want.",
    2: "Today your attention drifts to money, belongings and a sense of stability.",
    3: "Today is a day for conversations, messages, news and short trips.",
    4: "Today you're drawn home, to quiet and to those close to you.",
    5: "Today you want joy, creativity and things that are simply fun.",
    6: "Today everyday tasks, tidying and looking after your health go well.",
    7: "Today other people come first: one-to-one talks and things you do together.",
    8: "Today feelings run deeper, and questions of shared money or trust may come up.",
    9: "Today you want a wider view: reading, learning, thinking about travel.",
    10: "Today your attention goes to work, duties and how others see you.",
    11: "Today it's good to see friends and like-minded people and think about the future.",
    12: "Today it helps to slow down: spend time alone, rest and listen to yourself.",
}

# without a birth time: the mood by the sign the Moon is in
MOOD_SIGN = {
    "Ari": "Today the mood is impulsive: you want to act fast and start something new.",
    "Tau": "Today the mood is calm: you want comfort, good food and no rush.",
    "Gem": "Today the mood is lively: you're drawn to conversations, news and new impressions.",
    "Can": "Today the mood is gentle: you want warmth, home and care.",
    "Leo": "Today the mood is bright: you want joy, attention and creativity.",
    "Vir": "Today the mood is businesslike: tidying and small tasks go well.",
    "Lib": "Today the mood is friendly: you want harmony and good company.",
    "Sco": "Today the mood runs deep: feelings are stronger and you want sincerity.",
    "Sag": "Today the mood is light: you're drawn to new things, learning and open space.",
    "Cap": "Today the mood is focused: serious tasks and plans go well.",
    "Aqu": "Today the mood is free: you want something unusual and people who think like you.",
    "Pis": "Today the mood is dreamy: you're more sensitive and need rest.",
}

PACE = {
    "Mercury": "It's a good time to check, reread and finish what you've started; take more care with messages and "
               "agreements.",
    "Venus": "It's a good time to rethink what you value in relationships and spending; think over big purchases.",
    "Mars": "It's better to put your energy into unfinished things than to start new ones; haste gets you less than "
            "usual.",
}
PACE_NONE = "Nothing much is holding back new projects, conversations or purchases right now."

WHY_MAIN = "The most exact transit today: {title}, orb {orb}°."
WHY_QUIET = "Today Mars through Pluto form no aspects to your chart within a 3° orb."
WHY_MOON_HOUSE = "The Moon today (noon universal time) is in your {nth} house, {sign}."
WHY_MOON_SIGN = "The Moon today (noon universal time) is {sign}; without a birth time there are no houses."
WHY_RETRO = "Retrograde today: {names}."
WHY_RETRO_NONE = "Mercury, Venus and Mars are moving forward today."

MORE = "What's coming next, day by day, is in the “Your month” step."
MORE_LINK = "“Your month”"
