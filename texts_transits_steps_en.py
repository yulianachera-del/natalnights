"""Transit tips for the exact date, in English (22.12.2026): the same tips as texts_transits_steps.

NEAR[point][house] = (support, conjunction, tension). When the same point comes up again, the tip is taken from
HOUSE[house][nature] so the options alternate. A tip has to suit everyone: no assumption that there's a partner,
children, debts or a boss; if an action doesn't suit everyone, there's another one beside it. Lower case, no full
stop at the end.
"""

NEAR = {
    "Sun": {
        1: ("take the first step towards a goal you chose yourself", "say out loud what you want this month, and start",
            "before agreeing to someone else's request, ask yourself whether you want it"),
        2: ("name the price of your work or ask for fair pay", "write down one skill you could earn with, and check "
            "who pays for it",
            "don't judge yourself by the amount in your account. Write down three things you're good at"),
        3: ("share your opinion where you usually keep quiet", "write a short piece about something you know well",
            "if you're interrupted, pause and calmly finish your thought"),
        4: ("choose one change at home that you yourself need, and start it",
            "decide what you want your home to be like, and do one simple thing towards it",
            "before talking with your family, write down where you're ready to give way and where you're not"),
        5: ("show someone what you've made or learned", "set aside an evening for something that brings you joy",
            "don't wait for praise. Note for yourself one thing that went well"),
        6: ("put the most important task at the time of day when you have the most energy",
            "change one thing in your routine so it suits you",
            "cross one optional task off your plans and rest during that time"),
        7: ("choose one shared task with another person and divide the work",
            "tell someone close directly what you expect from your relationship",
            "if your wishes don't match, first write down your own, then look for a shared option"),
        8: ("make a schedule for paying off one debt or a list of shared property that needs sorting out. If you have "
            "no debts or shared property, write down one big change you want to prepare for and the first step",
            "name one change you've long been afraid of, and take the smallest step towards it",
            "don't let others decide for you. Ask for time to think and write down your conditions"),
        9: ("choose study or a trip that inspires you, and find out the details",
            "write down what you want to learn this year, and find the first lesson",
            "if people don't understand you, explain your view once and don't keep arguing it"),
        10: ("tell someone whose opinion matters to you about the results of your work",
             "put one professional goal into words and take the first step towards it",
             "before proving you're right, check what exactly is expected of you"),
        11: ("suggest your own idea to friends or a team", "find a community that values what matters to you",
             "don't agree with a group just to keep the peace. Say what you think briefly"),
        12: ("spend an hour alone and write down what you want", "finish one thing that only you know about",
             "if things are hard, tell at least one person about it"),
    },
    "Moon": {
        1: ("tell someone close what helps you feel better", "write down how you feel before you plan the day",
            "before answering in the heat of the moment, drink some water and wait ten minutes"),
        2: ("put aside a small sum that makes you feel calmer", "choose one thing that gives you comfort and find a "
            "place for it", "if you want to buy something to lift your mood, come back to the decision the next day"),
        3: ("call someone you always feel calm after talking to", "write down on paper what's worrying you right now",
            "if a message hurt you, ask what the person meant"),
        4: ("spend an evening at home in a way that really rests you", "set up a small spot at home just for rest",
            "if things are tense at home, step outside for a few minutes"),
        5: ("meet someone you can laugh with freely", "say the warm words to someone that you've long wanted to say",
            "don't wait for someone to guess what you need. Ask for attention directly"),
        6: ("go to bed a little earlier at least one evening", "choose one simple habit that leaves you calmer",
            "cancel one small task and spend that time resting"),
        7: ("ask someone close how they are, and tell them about yourself", "plan an evening when you'll simply be "
            "together with someone close", "before taking offence, say what exactly you're missing"),
        8: ("tell someone you trust about one feeling you've kept to yourself",
            "write freely about a feeling that keeps coming back",
            "if you feel jealousy or fear, write down the facts separately from the assumptions"),
        9: ("go somewhere you haven't been, even if it's close by", "choose a book or a place that lifts your mood",
            "if someone's views upset you, come back to the conversation later"),
        10: ("choose a work task that leaves you with more energy", "write down what in your work brings out warm "
             "feelings", "after a hard day, pause before discussing work at home"),
        11: ("meet friends somewhere you feel truly at ease", "write to someone you've missed",
             "if you feel left out, be the first to write to someone"),
        12: ("spend at least half an hour in quiet without your phone",
             "write down a dream or a thought that stirs a strong feeling",
             "if you're sad for no reason, rest and ask someone to be with you"),
    },
    "Mercury": {
        1: ("start a conversation that others usually start", "put one important thought into a few words",
            "before answering, repeat to yourself what exactly you want to say"),
        2: ("make a simple plan of income and spending for the month",
            "compare three offers before an important purchase",
            "check the amounts and terms before you pay for anything"),
        3: ("send the letter or message you've been putting off", "sign up for a short class or read about a new "
            "subject", "reread an important message before sending it"),
        4: ("agree on one household task with the people you live with, or if you live alone, write a plan of "
            "household jobs", "gather your important household documents in one place",
            "if a conversation at home goes round in circles, write down the question and come back to it later"),
        5: ("write down a fun or creative idea and share it", "try a game or activity that needs quick wits",
            "before joking, think whether it might hurt the other person"),
        6: ("make a to-do list and start with the shortest task", "find a simpler way to do one daily task",
            "check the dates and details of a piece of work before you consider it finished"),
        7: ("discuss with another person what each of you expects", "write down the terms on which you're comfortable "
            "working together", "repeat what you heard in your own words and ask whether you understood correctly"),
        8: ("gather the facts about a difficult question before discussing it", "ask someone you trust the question "
            "you've long avoided", "don't sign financial papers in a hurry. First write down what's unclear"),
        9: ("exchange views with someone who has different experience", "choose one big subject and find a good book "
            "or course on it", "if you're arguing about views, ask what the other person's opinion is based on"),
        10: ("briefly describe the results of your work", "update your CV, portfolio or a description of what you can "
             "do", "get the task in writing before you start working on it"),
        11: ("ask for advice from someone who knows the subject better", "invite people you know to discuss a useful "
             "idea", "write down what the group agreed and who is responsible for what"),
        12: ("write down your thoughts before bed and leave the decision until morning", "write a page about what's "
             "worrying you, just for yourself",
             "if your thoughts go round in circles, write them down and switch to a simple task"),
    },
    "Venus": {
        1: ("change one thing about your look that you like", "wear something you feel like yourself in and meet "
            "someone pleasant", "don't change yourself just because someone gave their opinion"),
        2: ("buy just one thing that you really need and that delights you, or write down what you already have "
            "enough of", "make a list of what you genuinely enjoy paying for",
            "put off an unplanned purchase for at least a day"),
        3: ("pay someone a sincere compliment", "write a warm message to someone you're interested in",
            "if words hurt you, calmly explain what exactly was unpleasant"),
        4: ("make one corner of your home cosier", "cook something tasty for yourself or invite someone close",
            "don't keep quiet just to keep the peace at home. Mention one wish without reproach"),
        5: ("plan a date or an evening for a favourite activity", "make something beautiful with your own hands",
            "don't test feelings with hints. Say directly what you'd like"),
        6: ("make one work or household duty more pleasant", "add a small daily pleasure to your routine",
            "don't take on someone else's work just to avoid upsetting them"),
        7: ("choose an activity with someone close that you both enjoy",
            "tell someone close what you value them for", "write down what you get from a relationship and what "
            "you're missing. Start the conversation with one point"),
        8: ("calmly discuss with someone close how you share expenses, and write down what you agreed. If you have no "
            "shared expenses, tell them one thing that helps you trust",
            "honestly name one need that's hard to talk about with someone close",
            "don't start a conversation about money or jealousy while you're angry. First write down what exactly "
            "upset you, and talk once you've calmed down"),
        9: ("go to an exhibition or a concert, or watch a film from another culture",
            "get to know the food, music or art of another country",
            "if you and someone close see the future differently, name one shared goal"),
        10: ("thank someone who helped you at work or in your studies", "present your work so it's pleasant to look "
             "at", "don't accept unfavourable terms just to be liked"),
        11: ("invite friends to a simple get-together", "go somewhere you can meet people with similar tastes",
             "tell a friend about your boundary kindly but directly"),
        12: ("listen to your favourite music on your own", "do someone a kindness and don't expect thanks",
             "don't rescue someone at the cost of your own strength. First decide what you have time for"),
    },
    "Mars": {
        1: ("take the first step in something you've long put off", "try physical exercise that's within your "
            "strength", "if you're angry, go for a walk before you answer"),
        2: ("make one call or send one email that could bring in income", "finish a piece of work you could be paid "
            "for", "don't spend money on impulse. Come back to the purchase a day later"),
        3: ("ask directly the question you need answered", "sort out one errand near home",
            "don't answer a sharp message straight away, and don't rush on the road"),
        4: ("fix or tidy one thing at home", "start a household task you lacked the resolve for",
            "let irritation out through movement before talking to your family"),
        5: ("take part in a game or an active pastime", "take the first step towards a person or a passion that "
            "attracts you", "don't try to win at any cost. Decide in advance when you'll stop"),
        6: ("take on a work task you've long put off, or start training at a level that's within your strength",
            "choose one difficult task and give it half an hour without breaks",
            "take a break before you feel you have no strength left"),
        7: ("suggest doing one useful thing together with another person", "be the first to say what you want from "
            "working together", "in an argument, name your goal rather than the other person's mistake"),
        8: ("take the first step in a difficult matter: make a call, ask a question or work out the costs",
            "calmly name the fear that stops you from acting", "don't demand an answer at once. Write down the facts "
            "and talk once you've calmed down"),
        9: ("plan an active walk or a weekend trip", "sign up for a course or do the first assignment",
            "don't try to convince someone who doesn't want to listen"),
        10: ("suggest a solution to a problem at work or in your studies", "take on one task where you can show "
             "initiative", "if you're criticised, first write down the remarks, then answer"),
        11: ("suggest a concrete first step to friends or colleagues", "start a shared project with a short, simple "
             "task", "don't do everything for the group. Ask someone else to take on one part"),
        12: ("finish something that has long taken up your attention", "release tension with a calm walk or "
             "stretching", "if anger has built up, write about it, then get moving"),
    },
    "Jupiter": {
        1: ("try something you haven't done before but have wanted to", "say yes to one new opportunity that feels "
            "right to you", "before promising, check how much free time you have"),
        2: ("compare two ways to increase your income", "invest a little time or money in a skill that will be useful",
            "set a spending limit before you buy anything"),
        3: ("learn something useful and tell someone else about it", "get to know someone whose experience interests "
            "you", "choose just one new subject and write the rest down for later"),
        4: ("clear space at home for what you really need", "invite guests or think about how to make your home more "
            "comfortable", "work out all the costs before planning big changes at home"),
        5: ("try a new activity just for the pleasure of it", "add a happy event to your plans to look forward to",
            "before a game, a celebration or a purchase, decide how much you're ready to spend"),
        6: ("simplify one thing you do every day", "add one useful habit to your routine",
            "don't take on a new task until you've finished an old one"),
        7: ("discuss a plan that could benefit you and one other person",
            "get to know someone you find it interesting to grow with",
            "before a deal, write down what exactly each side promises"),
        8: ("ask about the terms of the help or support you need", "find out more about a difficult subject you used "
            "to avoid", "don't take on new financial commitments until you know the full amount"),
        9: ("plan one trip or find a course for the future", "talk to someone who knows more about a subject that "
            "matters to you", "check the dates and cost of a trip or course before you pay"),
        10: ("tell someone who could advise you about your goal", "find one opportunity for growth in your work",
             "don't accept an impressive offer straight away. Ask for the terms in writing and take a pause"),
        11: ("go to a gathering of people who are interested in the same thing", "suggest a shared project and say "
             "how it would help", "choose one get-together and calmly decline the extra one"),
        12: ("rest without planning any useful result", "help someone with something within your means",
             "don't wait for everything to sort itself out. Choose one small step"),
    },
    "Saturn": {
        1: ("keep one small promise you made to yourself", "choose one habit and set a convenient time for it",
            "replace one harsh reproach to yourself with a description of what you've already done"),
        2: ("put aside an amount you can afford or write down your regular expenses", "make a financial plan for the "
            "next three months", "cut one unnecessary expense, but keep money for what you need"),
        3: ("write down an important agreement and check that everyone understands it the same way",
            "start studying with a short, regular session", "if it's hard to start a conversation, write down the "
            "first sentence"),
        4: ("finish one household task that has been waiting a long time", "make a plan of household duties for the "
            "month", "don't take all the household worries on yourself. Put one off or ask for help"),
        5: ("give half an hour to a favourite activity and finish at least one part of it",
            "set a regular time for creativity or for the people close to you",
            "keep at least half an hour for what brings you joy"),
        6: ("stick to one useful rule for the day", "make a schedule with room for both work and rest",
            "move one task to a more realistic day and take a break"),
        7: ("clarify in writing or out loud who is responsible for what", "discuss a long-term shared plan with "
            "another person", "if an agreement hasn't been kept, calmly review its terms"),
        8: ("take one manageable step to sort out a difficult money matter. If there's no such matter, clear away "
            "one outdated agreement", "work out which rules help you trust others",
            "don't carry a heavy worry alone. Ask someone you trust for advice"),
        9: ("mark time in your calendar for study or for preparing a trip", "make a study plan of a few simple "
            "stages", "if a plan is delayed, find one step you can take right now"),
        10: ("finish one part of a long piece of work", "decide which result you're ready to be responsible for",
             "discuss or write down the limits of your task so you don't take on extra"),
        11: ("keep a promise you made to friends or a team", "decide on your role in a long-term shared project",
             "if you're tired of shared duties, give up one of them"),
        12: ("finish one old task you still remember", "add a regular time for quiet to your week",
             "write down what weighs on you and mark what you're not responsible for"),
    },
    "Uranus": {
        1: ("try changing one familiar detail of your look", "meet new people in a way you usually don't",
            "if you want to do something out of defiance, first name what you want"),
        2: ("look into one unusual way of earning or saving", "review your subscriptions and usual expenses",
            "don't change your source of income in a hurry. First work out your money reserve"),
        3: ("try a new app or way of learning", "write down the first unusual idea that comes to mind",
            "confirm the time before a meeting and have a backup plan"),
        4: ("rearrange something at home to make it more convenient", "try a new routine at home for at least a day",
            "don't change everything at home at once. Start with what's easy to undo"),
        5: ("try a creative activity you've never tried", "spend a day off differently from usual",
            "if a passion is changing, don't rush into a promise or a refusal"),
        6: ("test one more convenient way of doing a daily task", "change the order of your tasks for one day",
            "keep a free hour in your schedule in case things change"),
        7: ("ask another person how much free time each of you needs",
            "suggest a new way of spending time together",
            "if you want to pull away, ask for a pause and say when you'll continue the conversation"),
        8: ("let go of one fear that no longer helps: name it and find an example that shows the opposite",
            "try to look at an old problem in a new way",
            "if financial terms suddenly change, ask for an explanation in writing"),
        9: ("listen to a view that differs from yours", "go somewhere nearby without a detailed plan, if it's safe",
            "before changing study or travel plans, check the cancellation costs"),
        10: ("suggest an unconventional solution in your work", "try a new role or a new way of presenting your "
             "work", "don't quit work or study over one argument. Write down two other options"),
        11: ("drop in on a gathering of people with an unusual hobby", "suggest a new format for a shared project",
             "don't break off a connection in the heat of the moment. Say that you need time"),
        12: ("change an evening ritual that no longer helps", "write down an unexpected thought that comes in the "
             "quiet", "if you feel restless, do a familiar simple task and put off any big decision"),
    },
    "Neptune": {
        1: ("show your creative side in the way you like", "listen to yourself and write down what you want without "
            "anyone's advice", "before adapting to others, name one wish of your own"),
        2: ("use a creative skill or support something that inspires you", "write down which things have more than "
            "money value for you", "check the amount, date and terms before giving or taking money"),
        3: ("write a short story, a poem or a few images", "go for a walk and write down the thoughts that come",
            "repeat anything important in writing and confirm the date and place"),
        4: ("create a calm atmosphere at home with light, music or quiet", "spend time at home without your phone and "
            "think about what makes you feel at home", "if something goes unsaid in the family, ask rather than "
            "making up the answer"),
        5: ("give time to music, drawing or dance", "start a creative project without judging the result",
            "write down what you know for sure about a person and what you only imagine"),
        6: ("add music or a short pause to a routine task", "do one task carefully and without hurrying",
            "if your schedule falls apart, keep only two tasks a day"),
        7: ("share a dream with someone you trust", "spend time with someone close without phones",
            "ask for a promise to be made clear, and don't fill in the gaps for the other person"),
        8: ("write a letter about what you've been through that you don't have to send", "find music or art that helps "
            "you live through a strong feeling", "write down the facts and the fears about a difficult situation "
            "separately"),
        9: ("choose a film, a book or a place that inspires you", "get to know a new teaching, but keep your own "
            "questions", "check the promises of a teacher, a course or trip organisers"),
        10: ("add creativity to one task", "write down what meaning you want to see in your work",
             "if a task is unclear, ask for a description of the expected result"),
        11: ("help a shared cause that's close to your heart", "tell friends about a dream you're ready to work on",
             "clarify who does each part of a shared plan, and when"),
        12: ("spend time alone and listen to quiet music", "write down a dream or an image that intrigued you",
             "if you want to hide from everything, first get some sleep and talk to someone"),
    },
    "Pluto": {
        1: ("change one thing you usually do to protect yourself from people", "write down which of your strengths you "
            "want to show more often", "if someone takes over the initiative, calmly name one boundary of yours"),
        2: ("change one money habit that harms you", "write down what gives you a sense of worth other than money",
            "don't make a financial decision under pressure. Ask for time to think"),
        3: ("find the root cause of a question that has long interested you", "study one complex subject more deeply "
            "than usual", "if a conversation turns into pressure, suggest a break and a time to continue"),
        4: ("get rid of one thing at home that's tied to an unpleasant past", "ask your family about its history or "
            "write down what you know", "don't repeat an old family argument. Name only what matters now"),
        5: ("put a strong feeling into creative work", "give time to what truly absorbs you",
            "if you feel jealous, don't check up on the person. Say what's worrying you"),
        6: ("give up one harmful habit for at least a day", "focus on one difficult task without extra jobs",
            "if you're trying to control everything, hand over or simplify one task"),
        7: ("talk with someone close about what helps you trust", "name one important change you want in a "
            "relationship", "if pressure appears in a conversation, name your boundary and take a pause"),
        8: ("take a small step towards finishing something that has long weighed on you", "write down what you're "
            "ready to change after a hard experience", "write down what you can change and what you can't. Start only "
            "with the first"),
        9: ("check one of your long-held beliefs against the facts", "look into a view that makes you think",
            "don't impose your own truth, and don't accept someone else's under pressure"),
        10: ("decide what influence you want to have in your work", "take on a change that really matters for your "
             "work or studies", "don't get drawn into a power struggle. Clarify what each person is responsible for"),
        11: ("support a shared cause that can change something", "work out who you share real values with",
             "if someone is running everyone, suggest deciding together or step back from the argument"),
        12: ("write down an old fear and what helps you cope with it", "say goodbye to one habit that no longer helps",
             "if an old feeling has become too strong, reach out for support"),
    },
}

ANGLE = {          # Ascendant and MC: (support), (conjunction), (tension) — three options each
    "Ascendant": {
        "soft": ("meet a new person or be the first to start a conversation", "take on a small new project in your own "
                 "name", "show people what you're good at"),
        "conj": ("change one thing about your look or the way you start conversations", "write down how you want to be "
                 "in a new situation, and try it", "start something new with the smallest step"),
        "hard": ("before responding to pressure, pause and name your boundary", "before an important meeting, write "
                 "down how you want to behave", "if you were misunderstood, explain your intention in one sentence"),
    },
    "Medium_Coeli": {
        "soft": ("show the results of your work or studies", "tell someone who could advise you about your goal",
                 "take one step that brings you closer to an important goal"),
        "conj": ("write down your professional goal in one sentence and start with the simplest part", "try a new role "
                 "or task that feels right to you", "update your description of what you can do and want to achieve"),
        "hard": ("clarify what's expected of your work or studies before changing anything", "write down what you're "
                 "not prepared to sacrifice for achievement", "don't answer criticism straight away. First write down "
                 "what's useful in it"),
    },
}

HOUSE = {          # second and third tips for the same house
    1: {"soft": ("do something you've long wanted to try on your own", "say hello first and tell people a little "
                 "about yourself"),
        "conj": ("decide what new thing you want to bring into your day", "choose one trait you want to show more "
                 "boldly"),
        "hard": ("don't rush to change everything about yourself. Pick one small thing", "take a few calm breaths "
                 "before a conversation")},
    2: {"soft": ("work out what your money already covers", "use a skill that could be useful to others"),
        "conj": ("look at what you spend the most on", "write down what's truly valuable to you"),
        "hard": ("check a purchase against your budget", "don't lend or spend money under pressure")},
    3: {"soft": ("ask about something you've long not understood", "send a message to someone you enjoy talking to"),
        "conj": ("learn something new in half an hour", "walk down an unfamiliar but safe street"),
        "hard": ("clarify the main point with one short question", "leave more time for the journey and for replies")},
    4: {"soft": ("clear away one thing that gets in the way at home", "make something at home that brings back your "
                 "calm"),
        "conj": ("work out what your home is missing to feel cosy", "look through old photos or write down a good "
                 "memory"),
        "hard": ("put off a difficult conversation at home until you've calmed down", "do one household task instead "
                 "of all of them at once")},
    5: {"soft": ("do something pleasant with no use at all", "share your joy with someone else"),
        "conj": ("go back to a hobby you once loved", "try drawing, playing or making up something new"),
        "hard": ("don't compare your hobby with someone else's results", "rest first, then decide whether you want "
                 "to carry on")},
    6: {"soft": ("get your workspace ready in the morning", "add a short walk to your day"),
        "conj": ("write down the time of day when work comes most easily", "swap one awkward habit for a simpler one"),
        "hard": ("leave time for a breather between two tasks", "cross the least important task off your list")},
    7: {"soft": ("suggest meeting someone for a talk", "thank someone for a specific thing they did"),
        "conj": ("ask another person what matters to them", "decide what kind of cooperation or closeness you want"),
        "hard": ("hear the answer out before you object", "offer a compromise only where you're ready to keep it")},
    8: {"soft": ("ask a question that will help you trust more", "write down which hard experience made you "
                 "stronger"),
        "conj": ("name one thing you're ready to let go of", "start a journal about a difficult change"),
        "hard": ("don't look for hidden meanings until you know the facts", "put off a decision if you feel fear or "
                 "pressure")},
    9: {"soft": ("watch a lecture on a subject that interests you", "find out about a place you'd like to visit"),
        "conj": ("start reading a book that could change your view", "write down a question you're looking for an "
                 "answer to"),
        "hard": ("check the source before you argue", "don't change travel or study plans without working out the "
                 "costs")},
    10: {"soft": ("ask for feedback on your work or project", "note one result you're proud of"),
         "conj": ("decide what result you want in three months", "find out more about a role or kind of work that "
                  "interests you"),
         "hard": ("write down the requirements and mark what's unclear", "don't take on a new task until you've "
                  "assessed your time")},
    11: {"soft": ("ask friends how you could be useful to them", "find an event where people with your interests get "
                  "together"),
         "conj": ("write down one dream and someone you'd like to talk to about it", "join a new shared project"),
         "hard": ("check that everyone understands the shared plan the same way", "don't reply in a group chat while "
                  "you're angry")},
    12: {"soft": ("go for a walk alone and without hurrying", "throw out or finish something you've long not needed"),
         "conj": ("give an evening to rest and to writing for yourself", "write down what you'd like to finish"),
         "hard": ("rest before looking for the cause of your anxiety", "ask for a little help rather than putting up "
                  "with things in silence")},
}

# The intro with the date stays in the label: «Around December 22, 2026: …».
FRAGMENT_TABLES = ("NEAR", "ANGLE", "HOUSE")
