"""Solar return: more circumstances and conclusions for each item, in English (22.12.2026) — the texts of
texts_solar_more.py that the English reading shows, with the same keys and shape.

The extra circumstances (shown only in «Повністю» and in the PDF, EXTRA_MODE) — at the end of the file: the planet's
aspects within the solar return, retrograde motion, the houses it rules in the solar return, the ruler of the MC,
other solar return points to the same natal point, planets sharing a house with the Sun or Moon. The natal links of
a point and the houses it rules in the birth chart come from texts_links_en (shared with transits; the same keys as
the Ukrainian solar tables).
"""

# --- a solar return planet in a house: «In the solar return Saturn stands in the 2nd house, so this year …» --------
SOURCE = "In the solar return {planet} stands in the {h} house, so this year {text}."
SOURCE_AGAIN = "The solar return {planet}, which stands in the {h} house, is at the same time"
SOURCE_AGAIN_ANGLE = {"Ascendant": "The solar return Ascendant is at the same time",
                      "Medium_Coeli": "The solar return MC is at the same time"}
SOURCE_TEXT = {
    "Moon": {
        1: "your mood is more visible to others, and your needs are harder to put off",
        2: "your peace of mind depends more on whether you have some money set aside",
        3: "you want to talk things out more often, and what you hear affects your mood more",
        4: "you especially need a cosy home where you can relax",
        5: "you need more joy, tenderness and things that feed your soul",
        6: "how you feel depends noticeably on sleep, routine and how much you have to do each day",
        7: "your mood depends more on how things go with someone close to you",
        8: "deep feelings are harder to keep inside, and you need someone you can confide in",
        9: "it's easier for you to recover when there's a trip, new knowledge or an interesting goal ahead",
        10: "events at work touch your feelings more, and it matters that you care about what you do",
        11: "you need friends you feel warm with and don't have to pretend around",
        12: "you need more time alone to understand your own feelings",
    },
    "Mercury": {
        1: "you speak up for yourself more and make decisions faster",
        2: "you think more often about income and spending and look for better ways to manage them",
        3: "more conversations, messages and learning await you, and information needs organising",
        4: "there are more conversations and decisions at home: about everyday matters, housing or family plans",
        5: "ideas turn more easily into creativity, play or witty conversation",
        6: "your work fills up with details, lists and tasks that need attention",
        7: "in a relationship or when working together a lot depends on how clearly you agree on things",
        8: "you'll have to get to grips with something complicated: shared accounts, documents or subjects that are "
           "hard to talk about",
        9: "you're drawn to big subjects, foreign languages, study or planning a trip",
        10: "in your profession writing, negotiation and the ability to explain your view matter",
        11: "useful ideas and news come more often from friends and colleagues",
        12: "your thoughts need quiet: what matters is easier to understand alone than in conversation",
    },
    "Venus": {
        1: "you want to like what you see in the mirror, refresh your style and be warmer with people",
        2: "you want beautiful things around you, and it matters to know which spending truly makes "
           "you happy",
        3: "pleasant conversations and new acquaintances may become an important part of the year",
        4: "you want to make your home more beautiful and spend more time with the people you love",
        5: "you especially need love, creativity and simple pleasures",
        6: "you want your daily work to be more pleasant and your relationships with colleagues warmer",
        7: "it matters especially that a couple or a partnership feels warm and both sides feel equal",
        8: "trust and honesty matter in intimacy, including in conversations about shared money",
        9: "you're drawn to travel, the art of other countries and people with different experience",
        10: "goodwill, taste or a knack for getting on with people may help you at work",
        11: "warmth, joy and interesting acquaintances come more often through friends",
        12: "tender feelings may stay hidden, and beauty is felt best in quiet",
    },
    "Mars": {
        1: "you act more boldly, but also get irritated faster than usual",
        2: "you look for ways to earn more actively, but may also spend money on impulse",
        3: "you speak more bluntly, move around more and get drawn into arguments more easily",
        4: "energy builds up at home: it can go into renovation, otherwise it goes into arguments",
        5: "you're drawn to sport, competition, bold creativity and passionate feelings",
        6: "you work a lot and take on difficult things, and you'll have to plan rest on purpose",
        7: "there's more initiative in a relationship or when working together, but also more open disagreement",
        8: "you're ready to tackle debts, shared money or long-standing fears decisively",
        9: "you want to travel, study and stand up for what you believe in",
        10: "you pursue professional goals more persistently, but also react more sharply to pressure from above",
        11: "you start shared projects more often and may argue about how to run them",
        12: "a lot of energy goes into what's hidden: inner worries, recovery or work nobody sees",
    },
    "Jupiter": {
        1: "it's easier for you to believe in yourself and try what you didn't dare to before",
        2: "new ways to earn may appear, although you'll also want to spend more generously",
        3: "an interesting course or acquaintance may open up new opportunities",
        4: "your home may become roomier or more welcoming, and your family may give you more support",
        5: "there may be more joy, creativity and love if you find time for them",
        6: "your working day may become more comfortable, but new tasks may pile up too",
        7: "a partner, a client or a new acquaintance may help you see bigger opportunities",
        8: "it may be easier to agree on shared money, a loan or mutual support",
        9: "study, travel or a new understanding of life may give you a strong push to grow",
        10: "your work is easier to notice, and it's worth being ready for a new role or project",
        11: "friends and like-minded people may help you bring a bigger idea to life",
        12: "quiet, rest and helping others may bring back your faith in better things",
    },
    "Saturn": {
        1: "you're stricter with yourself, and it matters to tell useful discipline from self-criticism",
        2: "money needs a plan: it matters to know how much you earn, spend and save",
        3: "study, documents and important conversations need accuracy and patience",
        4: "home or family needs more of your time, energy or clear agreements",
        5: "creativity, love or your relationships with children need regular time, not just inspiration",
        6: "work and health need a steady routine, and overload shows sooner",
        7: "in a relationship or when working together you need to decide honestly who is responsible for what",
        8: "shared money, debts or questions of trust need clear rules",
        9: "study or a long journey needs serious preparation and time",
        10: "you may have more responsibility at work, but results are easier to make last",
        11: "you choose more carefully which friends and projects are worth your time",
        12: "it's time to finish old business and not carry every worry on your own",
    },
}

PAIR_REL = {"soft": "in harmony with", "conj": "right next to", "hard": "in tension with"}
INST = {"Sun": "the Sun", "Moon": "the Moon", "Mercury": "Mercury", "Venus": "Venus", "Mars": "Mars",
        "Jupiter": "Jupiter", "Saturn": "Saturn", "Uranus": "Uranus", "Neptune": "Neptune",
        "Pluto": "Pluto", "Ascendant": "the Ascendant", "Medium_Coeli": "the MC"}

# --- the ending: what it means in practice ---------------------------------------------------------------------------
# By the solar return planet and its house: (support or conjunction, tension).
PRACTICE = {
    "Moon": {
        1: ("In practice, you may notice sooner what you're missing and say so before you get tired.",
            "In practice, people may sense your mood before you explain it, so it's better to say it plainly."),
        2: ("In practice, even a small cushion of money may give you noticeably more peace.",
            "In practice, the urge to buy something may come not from need but from tiredness or worry."),
        3: ("In practice, one sincere conversation may give you more than several days of thinking.",
            "In practice, a short message may hurt you simply because you can't hear the tone of voice in it."),
        4: ("In practice, a quiet evening at home may restore you better than a busy weekend.",
            "In practice, an argument at home may start over a trifle when you simply need rest."),
        5: ("In practice, a simple joy — a game, a date or a hobby — may quickly bring your energy back.",
            "In practice, you may wait for warm words and miss that people show they care through actions."),
        6: ("In practice, good sleep and a comfortable schedule may lift your mood faster than you'd think.",
            "In practice, a bad mood may be a sign that there are too few breaks in your day."),
        7: ("In practice, a simple «how are you?» between you and someone close may strengthen the relationship.",
            "In practice, someone close to you may not know what's worrying you until you tell them."),
        8: ("In practice, an honest conversation with one reliable person may ease what you've long kept inside.",
            "In practice, jealousy or fear may point to a lack of safety rather than to what the other person did."),
        9: ("In practice, even a short trip or a new subject to study may refresh your feelings.",
            "In practice, the urge to drop everything and go away may mean you simply need ordinary rest."),
        10: ("In practice, it may become clear to you which work gives you energy and which only takes it.",
             "In practice, criticism at work may hurt you more, so it's worth thinking it over after you've rested."),
        11: ("In practice, meeting friends may give you support you didn't dare to ask for.",
             "In practice, silence from friends doesn't always mean indifference: sometimes it's worth writing "
             "first."),
        12: ("In practice, an hour of quiet may help you understand what exactly you're feeling.",
             "In practice, sadness may grow in solitude if you don't tell anyone about it."),
    },
    "Mercury": {
        1: ("In practice, it's easier for you to explain briefly and directly what you want.",
            "In practice, your first thought may come out sharper than you meant, so it's worth clarifying it."),
        2: ("In practice, a simple table of income and spending may show you where to find extra money.",
            "In practice, a missed detail in a bill may cost more than a few minutes of checking."),
        3: ("In practice, a timely question or message may get moving a matter that has long been stuck.",
            "In practice, both sides may use the same words but mean different things."),
        4: ("In practice, a household question is easier to settle if you write down who does what and when.",
            "In practice, your family may argue not about the matter itself but about not being listened to."),
        5: ("In practice, an idea that seemed only a joke may turn into a good creative plan.",
            "In practice, a joke may sound hurtful if the other person isn't ready to laugh right now."),
        6: ("In practice, a short to-do list may free up more time than an extra hour of work.",
            "In practice, mistakes may come from haste, not because you can't cope."),
        7: ("In practice, expectations spelled out clearly may prevent many misunderstandings in a relationship.",
            "In practice, an agreement may seem obvious to only one of you."),
        8: ("In practice, a difficult conversation may turn out easier if you gather the facts first.",
            "In practice, suspicion grows when information is missing, so a direct question helps more than "
            "guessing."),
        9: ("In practice, one well-chosen course may give you more than several random ones.",
            "In practice, an argument about views may go on simply because each of you understands the key word "
            "differently."),
        10: ("In practice, a well-prepared account of your work may open up new opportunities.",
             "In practice, a vague work task may take more energy than the work itself."),
        11: ("In practice, useful advice may come from someone you rarely talk to.",
             "In practice, a shared plan may not work simply because everyone understood it in their own way."),
        12: ("In practice, the answer may come when you stop searching for it so hard.",
             "In practice, anxious thoughts before sleep seem more serious than they do in the morning."),
    },
    "Venus": {
        1: ("In practice, a small refresh of your style may make socialising feel easier.",
            "In practice, the wish to please everyone may tire you more than an honest no."),
        2: ("In practice, one thing you truly need may give you joy for longer than several random purchases.",
            "In practice, a purchase may lift your mood for a while but can't replace rest or attention."),
        3: ("In practice, a warm message may restore a connection that seemed lost.",
            "In practice, polite silence may create more misunderstandings than the calm truth."),
        4: ("In practice, a few pleasant changes at home may help everyone spend more time together.",
            "In practice, outward calm at home doesn't yet mean everyone is happy with everything."),
        5: ("In practice, joy is easier to notice if you free up time for it in advance.",
            "In practice, someone may show love differently from what you expect, even though the feeling is real."),
        6: ("In practice, a small pleasant touch in your working day may lift your mood noticeably.",
            "In practice, you may do more than others in the hope of thanks they don't even notice."),
        7: ("In practice, it's easier to understand each other if each of you says plainly what helps them feel "
            "warmth.",
            "In practice, it may seem you have to choose between a relationship and freedom. Often it's enough to "
            "agree how much time you spend together and how much apart."),
        8: ("In practice, an honest conversation about money may strengthen trust as much as words about feelings.",
            "In practice, an argument about money may hide a question of trust or respect."),
        9: ("In practice, a new place or culture may help you understand your own tastes better.",
            "In practice, different views don't necessarily get in the way of closeness if both of you respect "
            "boundaries."),
        10: ("In practice, good relationships with people may open up a professional opportunity before your CV "
             "does.",
             "In practice, the wish to be pleasant to everyone may get in the way of standing up for your own "
             "results."),
        11: ("In practice, a pleasant meeting in company may gradually grow into an important connection.",
             "In practice, the wish not to upset your friends may make you agree to too much."),
        12: ("In practice, music, art or a quiet walk may bring back your sense of joy.",
             "In practice, a hidden feeling doesn't go away, so it's better to be honest at least with yourself."),
    },
    "Mars": {
        1: ("In practice, a small first step may give you more courage than long preparation.",
            "In practice, irritation may be a sign that you need movement or a break."),
        2: ("In practice, persistence may help you get a better-paid job or project.",
            "In practice, a quick purchase may give you a minute of pleasure and a month of extra spending."),
        3: ("In practice, a short, direct conversation may quickly settle a question you've long put off.",
            "In practice, a hasty reply may create a problem that wasn't there before."),
        4: ("In practice, a shared household task may bring your family closer than a long talk.",
            "In practice, an argument at home may start with tiredness you brought back from work."),
        5: ("In practice, sport or an active hobby may give your energy an outlet and lift your mood.",
            "In practice, a competitive streak may push you to prove something to someone who didn't ask for it."),
        6: ("In practice, a difficult task is easier to do if you split it into short stretches of work.",
            "In practice, extra effort may not speed up the work, only wear you out."),
        7: ("In practice, acting together may show the strength of a couple better than promises.",
            "In practice, it may seem the other person is against you, when they may simply be defending their own "
            "plan."),
        8: ("In practice, the first bill, phone call or honest question may shrink a long-standing fear.",
            "In practice, the urge to settle a money question quickly may push you into unfavourable terms."),
        9: ("In practice, a trip or a course may begin with one bold decision.",
            "In practice, convincing someone else may be impossible, but you can calmly explain your own position."),
        10: ("In practice, a proposal you voice boldly may give you a new professional chance.",
             "In practice, a strong reaction to a remark may point to tiredness rather than to your mistake."),
        11: ("In practice, a shared idea may come to life as soon as someone decides on the first step.",
             "In practice, a team may resist not your idea but a pace that's too fast."),
        12: ("In practice, calm movement may ease tension better than trying to ignore it.",
             "In practice, suppressed anger may show up as tiredness or indifference."),
    },
    "Jupiter": {
        1: ("In practice, a chance may open up if you're the first to say what you want.",
            "In practice, confidence may whisper «I can do it all» when it's wiser to choose one thing."),
        2: ("In practice, a good idea may bring in income if you check the demand and the costs.",
            "In practice, even a bigger income may leave no cushion if your spending grows along with it."),
        3: ("In practice, an acquaintance or a course may give you knowledge you'll need straight away.",
            "In practice, too many new subjects may get in the way of learning even one of them well."),
        4: ("In practice, you may gain more space at home even without moving, if you clear out what you don't "
            "need.",
            "In practice, a big plan for your home may look attractive until you add up all the costs."),
        5: ("In practice, joy may come more often if you don't wait for a special occasion.",
            "In practice, excitement or big expectations may crowd out simple joy."),
        6: ("In practice, a small improvement to your schedule may save you time every day.",
            "In practice, several convenient new tasks together may become an exhausting load."),
        7: ("In practice, good cooperation may give you both more than each of you would achieve alone.",
            "In practice, attractive promises from the other side don't yet mean their plans match yours."),
        8: ("In practice, a frank conversation about money may open up an option that's better for everyone.",
            "In practice, a loan may seem an easy solution until you add up the full amount to repay."),
        9: ("In practice, even a short trip or a lecture may change your view of an important question.",
            "In practice, being sure of your beliefs may stop you hearing a useful opinion."),
        10: ("In practice, a chance may come sooner if people know which role you're hoping for.",
             "In practice, a high-profile role may turn out less useful than a task that fits your goals."),
        11: ("In practice, one acquaintance may lead you to people who share your plans.",
             "In practice, a big shared idea may not move until everyone knows their own task."),
        12: ("In practice, rest may help you see an opportunity you didn't notice because you were tired.",
             "In practice, hoping everything will sort itself out may postpone a simple, necessary step."),
    },
    "Saturn": {
        1: ("In practice, a small promise to yourself that you keep regularly will gradually add confidence.",
            "In practice, you may see only your shortcomings, while others already notice how reliable you are."),
        2: ("In practice, this means that even a small sum you set aside regularly will make you more confident in "
            "your own decisions.",
            "In practice, a shortage of money may be temporary, but you'll need a spending plan right now."),
        3: ("In practice, short regular sessions may give you more than one long attempt to learn everything.",
            "In practice, a delayed reply doesn't always mean no: sometimes people need time."),
        4: ("In practice, a clear division of household tasks may give the whole family more peace.",
            "In practice, caring for your family may wear you out if nobody knows you need help."),
        5: ("In practice, talent grows from ordinary regularity, even when inspiration is scarce.",
            "In practice, duties may eat up all the time for joy unless you put it in your schedule."),
        6: ("In practice, one steady habit may do more good than a strict regime for a week.",
            "In practice, having no breaks may slow your work down, even if it seems you're saving time."),
        7: ("In practice, clear mutual responsibilities may make a relationship calmer, not colder.",
            "In practice, the other person may treat as an agreement what for you was only a wish."),
        8: ("In practice, clear rules about money may strengthen trust rather than destroy it.",
            "In practice, a money question you keep putting off may seem scarier than it really is."),
        9: ("In practice, thorough preparation may make a trip or a course calmer and more useful.",
            "In practice, a delay in study or travel may give you time to prepare better."),
        10: ("In practice, work done consistently may become your best recommendation.",
             "In practice, recognition may come later than the effort, so it's worth marking your interim successes "
             "yourself."),
        11: ("In practice, a few reliable friends may help more than a wide circle of acquaintances.",
             "In practice, a smaller social circle may be a choice of quality rather than loneliness."),
        12: ("In practice, finishing an old task may free up more energy than starting a new one.",
             "In practice, a burden may seem heavier simply because you haven't told anyone about it."),
    },
}

# When the planet already had its ending above, or for the solar return Ascendant and MC: by your point.
PRACTICE_NATAL = {
    "Sun": {"open": ("In practice, it may become easier to explain to people what you want without justifying "
                     "yourself.",
                     "In practice, your confidence may grow after every decision you make on your own."),
            "hard": ("In practice, other people's expectations may sound louder than your own wishes, although the "
                     "last word is yours.",
                     "In practice, doubt may be a sign that the decision isn't yours yet, not that you're weak.")},
    "Moon": {"open": ("In practice, you may notice that you calm down faster in a familiar place or near the people "
                      "close to you.",
                      "In practice, it may be easier for you to ask for care and accept it."),
             "hard": ("In practice, a strong feeling may pass after rest, so it doesn't have to drive your decision.",
                      "In practice, people may not notice your tiredness until you tell them about it plainly.")},
    "Mercury": {"open": ("In practice, a well-put question may give you more than a long explanation.",
                         "In practice, an idea becomes clearer as soon as you tell someone else about it."),
                "hard": ("In practice, a complex thought may seem wrong simply because it hasn't taken shape yet.",
                         "In practice, a misunderstanding may vanish after one clarifying question.")},
    "Venus": {"open": ("In practice, a pleasant evening or sincere thanks may bring you closer than an expensive gift.",
                       "In practice, it's easier to value yourself when you notice what you do well."),
              "hard": ("In practice, a wish for closeness may hide behind hurt feelings or a cold reply.",
                       "In practice, an expensive thing may not give you the attention you're really missing.")},
    "Mars": {"open": ("In practice, even a small action may shrink the fear of a big task.",
                      "In practice, you have more energy when you know exactly what to take on."),
             "hard": ("In practice, anger may show you where a boundary of yours has been crossed, but it doesn't have "
                      "to mean an argument.",
                      "In practice, a break may help you reach your goal faster than one more push.")},
    "Jupiter": {"open": ("In practice, someone with different experience may see an opportunity you've missed.",
                         "In practice, hope grows stronger when it has at least one concrete step."),
                "hard": ("In practice, a smaller plan may bring more if you truly have time for it.",
                         "In practice, giving up what's unnecessary may make room for an opportunity you really "
                         "need.")},
    "Saturn": {"open": ("In practice, regularity may bring results even if the changes are invisible at first.",
                        "In practice, a finished stage may give you more peace than a long list of plans."),
               "hard": ("In practice, an obstacle may show which duty is worth handing over or putting off.",
                        "In practice, tiredness may point not to weakness but to too much work.")},
    "Uranus": {"open": ("In practice, a small change to your usual routine may give you a lot of freedom.",
                        "In practice, an unusual decision may be simpler than it seems."),
               "hard": ("In practice, the wish to change everything may concern just one habit or agreement.",
                        "In practice, a surprise may throw your plan off for a while, but it won't cancel the goal "
                        "itself.")},
    "Neptune": {"open": ("In practice, intuition may suggest a direction, and the facts will help you choose the path.",
                         "In practice, creativity may help you express what's hard to explain."),
                "hard": ("In practice, you may hear a promise where the other person meant only «maybe», so it's "
                         "better to ask directly.",
                         "In practice, a dream may still matter even if it needs a different plan.")},
    "Pluto": {"open": ("In practice, the old is easier to let go of when you understand what will replace it.",
                       "In practice, inner strength may show itself as calmly stepping out of a fight."),
              "hard": ("In practice, too much control may not reduce fear but keep reminding you of it.",
                       "In practice, an ending may give you strength, even if at first it seems only a loss.")},
    "Ascendant": {"open": ("In practice, new people may notice your strong side sooner.",
                           "In practice, behaving naturally may make a better impression than a carefully played role."),
                  "hard": ("In practice, people may react to your tiredness rather than to your real intentions.",
                           "In practice, one meeting that didn't go well doesn't yet decide how others see you.")},
    "Medium_Coeli": {"open": ("In practice, people may support your goal if you tell them about it directly.",
                              "In practice, one result you show may be more convincing than many promises."),
                     "hard": ("In practice, a change in your professional plan may sharpen your goal rather than push "
                              "it further away.",
                              "In practice, high expectations at work are worth discussing, because some of them may "
                              "be only assumptions.")},
}

SUN_BASE = ("In your birth chart the Sun is in the {natal} house, so {habit}. This year that strength will help you in "
            "the {h} house. {Use}.")
SUN_BASE_SAME = ("In your birth chart the Sun is in the {natal} house too, so the year is especially yours. Since birth "
                 "{habit}, and this year exactly that comes to the fore. It's best to rely on what you can already do "
                 "and take the step you've long put off.")
SUN_HABIT = {
    1: "you've been used to relying on yourself and making the first move",
    2: "you've been used to relying on your own work and on what you've built yourself",
    3: "you show yourself best when you learn, talk and share your thoughts",
    4: "home, the people close to you and a sense of your own place give you the most strength",
    5: "you show yourself best in creativity, love and what you do with pleasure",
    6: "you've been used to showing yourself through good work and care for everyday matters",
    7: "you understand yourself better through close relationships and cooperation",
    8: "your strength shows most in difficult situations that call for trust and a readiness to change",
    9: "study, travel and the wish to see further give you strength",
    10: "it matters to you to reach your goals and see the results of your work",
    11: "you show yourself best among like-minded people and in shared projects",
    12: "you need time alone and work whose results aren't immediately visible to others",
}
SUN_USE = {
    1: "try directing it at a personal goal and starting without waiting for the perfect moment",
    2: "try putting it into growing your income and learning to value your work",
    3: "try using it in study, in writing or in the conversation you've long put off",
    4: "try directing it at your home, your family relationships and a place where you can rest",
    5: "try putting it into what brings you joy: creativity, dates or time with children",
    6: "try using it to make your work more comfortable and your routine healthier",
    7: "try bringing it into your relationships: speak directly, listen and decide together",
    8: "try directing it at what calls for trust: shared money, intimacy or a long-standing problem",
    9: "try putting it into study or a trip that will change your outlook",
    10: "try using it to show your results openly and take a professional step",
    11: "try putting it into a shared project or into meeting people who share your views",
    12: "try directing it at rest, finishing tasks and understanding your own needs",
}
TRAD = ("Traditionally this sign is also ruled by {planet}. In the solar return it stands {loc}, in the {h} house, so "
        "{text}")
TRAD_SAME = ("Traditionally this sign is also ruled by {planet}. In the solar return it stands {loc}, also in the {h} "
             "house, so {text}.")
TRAD_SAME_TEXT = {    # both rulers in one house: what exactly grows stronger (not the same as TONE_END of this house)
    1: "your ability to look after yourself matters even more this year",
    2: "income and spending influence your decisions even more this year",
    3: "conversations and learning may take up even more of your time this year",
    4: "household matters may need even more of your involvement this year",
    5: "the wish to create and enjoy life may be even stronger this year",
    6: "looking after your energy and your daily routine matters even more this year",
    7: "your ability to hear the other person matters even more this year",
    8: "the wish to let go of the old and change may be even stronger this year",
    9: "the wish to go beyond the familiar may be even stronger this year",
    10: "professional matters may need even more of your attention this year",
    11: "time with friends and like-minded people may take up even more of your time this year",
    12: "the need to be on your own may be even more noticeable this year",
}
# The ruler of the year and your chart: only the links and a general conclusion, the details are in the last section.
TONE_LINKS = "The ruler of the year is linked with your birth chart too. The solar return {planet} is {links}. So {text}."
TONE_LINKS_TEXT = {
    "soft": "in the main theme of the year it's easier to rely on what you can already do",
    "hard": "in the main theme of the year you'll have to change your usual approaches, and it's better to do it "
            "gradually",
    "conj": "the main theme of the year is especially close to you personally, and these traits show more strongly",
    "mixed": "some things in the main theme of the year will come easily, while elsewhere you'll have to change "
             "your usual approach",
}
TONE_END = {          # by the house of the ruler of the year
    1: "In practice, many events of the year will start with your own decision, even if it seems a small one.",
    2: "In practice, feeling calm about money may give you the strength to take on the rest of your plans more boldly.",
    3: "In practice, a timely conversation or new knowledge may change more than long efforts on your own.",
    4: "In practice, everything else may be easier to manage when there is calm and a clear order at home.",
    5: "In practice, time for joy may give you energy for everything else rather than take it away.",
    6: "In practice, a well-organised day may help you more than a few bursts of effort.",
    7: "In practice, the important decisions of the year will more often need the agreement of one more person.",
    8: "In practice, an honest conversation about trust or money may free up energy for other changes.",
    9: "In practice, new knowledge or a trip may show you an option you hadn't thought of before.",
    10: "In practice, the results of your work may affect other decisions of the year too.",
    11: "In practice, the right opportunity may more often come through people who share your goals.",
    12: "In practice, time for rest and finishing tasks will help you not to carry the old into the new year.",
}
ANGULAR_END = {
    "Mercury": {1: "In practice, people may ask you more often to explain, advise or settle a question quickly.",
                4: "In practice, important family decisions are easier to make when everyone gets to speak.",
                7: "In practice, a clear agreement may protect a relationship better than silent expectations.",
                10: "In practice, your words, writing or ideas may become more visible than your job title."},
    "Venus": {1: "In practice, people may be more willing to get to know you and notice your style.",
              4: "In practice, even a little cosiness at home may bring you closer to your family.",
              7: "In practice, mutual attention in small things may strengthen a relationship more than big promises.",
              10: "In practice, your knack for getting on with people may help you land an important project."},
    "Mars": {1: "In practice, you can get more done if you notice in time when drive turns into sharpness.",
             4: "In practice, working together at home may ease tension that words can't resolve.",
             7: "In practice, an honest argument may clear the air in a relationship if both of you are looking for a "
                "solution.",
             10: "In practice, the people your work depends on may notice your persistence sooner."},
    "Jupiter": {1: "In practice, people may be more willing to support you if you tell them your plans directly.",
                4: "In practice, there may be more room at home for guests, rest or new plans.",
                7: "In practice, a new person or a shared plan may show you wider opportunities.",
                10: "In practice, a chance at work may come if you show what you can already do."},
    "Saturn": {1: "In practice, people may see you as someone who can be trusted with a serious task.",
               4: "In practice, a household question you settle may give you peace for a long time.",
               7: "In practice, a relationship may grow stronger if each of you knows what you're responsible for.",
               10: "In practice, results may come more slowly, but they'll be easier to keep."},
    "Uranus": {1: "In practice, you may surprise yourself and others when you choose a path that's unusual for you.",
               4: "In practice, the usual order at home may change, so a flexible plan will keep you calm.",
               7: "In practice, more freedom for each of you may make a relationship stronger.",
               10: "In practice, a change in your work plans may open up a direction you hadn't considered before."},
    "Neptune": {1: "In practice, people may see you in different ways, so it's better to say important things about "
                   "yourself directly.",
                4: "In practice, household questions may seem foggy until you find out the facts together.",
                7: "In practice, compassion brings you closer, but promises still need to be spelled out clearly.",
                10: "In practice, inspiration may help you find meaning in your work, and a clear plan will help you "
                    "not lose sight of the goal."},
    "Pluto": {1: "In practice, others may notice changes in you even before you can explain them yourself.",
              4: "In practice, an old family theme may open up not for new pain but for an honest decision.",
              7: "In practice, an important conversation may change a relationship deeply if there is no pressure in "
                 "it.",
              10: "In practice, you may be trusted with more influence, so it matters to know its limits clearly."},
}
# A second cause for the same planet and nature, so that «So when…» doesn't repeat word for word.
CAUSE_MORE = {
    "Moon": {"conj": "you take your mood into account", "soft": "you rest in time",
             "hard": "you're tired or don't speak about your needs"},
    "Mercury": {"conj": "you talk your thoughts through out loud or write them down",
                "soft": "you ask questions and clarify things",
                "hard": "you rush your answer or miss details"},
    "Venus": {"conj": "you give time to the people close to you and to pleasant things",
              "soft": "you meet people with goodwill",
              "hard": "you want harmony very badly"},
    "Mars": {"conj": "you put your energy into one task", "soft": "you take the first step",
             "hard": "you're angry or act out of defiance"},
    "Jupiter": {"conj": "you allow yourself to dream bigger", "soft": "you look for new opportunities",
                "hard": "you count on success coming too fast"},
    "Saturn": {"conj": "you take your duties seriously", "soft": "you move in small, regular steps",
               "hard": "the duties pile up"},
    "Ascendant": {"conj": "you try behaving in a new way", "soft": "you allow yourself a new style",
                  "hard": "you try to combine new habits with old ones"},
    "Medium_Coeli": {"conj": "a work goal becomes more important", "soft": "you move towards your goal",
                     "hard": "the demands at work change"},
}
# The side of the point that best fits this particular solar return point; the rest come from
# texts_transits_ties_en.FACET.
FACET = {("Uranus", "Venus"): "shows where you need freedom",
         ("Neptune", "Venus"): "shows what you want to believe in",
         ("Sun", "Saturn"): "shows how you move towards your goal"}
FACET_LIKE = {"Moon": "Neptune", "Mercury": "Uranus", "Venus": "Jupiter", "Ascendant": "Pluto",
              "Medium_Coeli": "Saturn"}
EXTRA_MODE = "full"

FRAGMENT_TABLES = ("SOURCE_TEXT", "SOURCE_AGAIN", "SOURCE_AGAIN_ANGLE", "TONE_LINKS_TEXT", "PAIR_REL", "INST",
                   "TRAD_SAME_TEXT", "SUN_HABIT", "SUN_USE", "EXTRA_MODE", "CAUSE_MORE", "FACET", "FACET_LIKE",
                   "PAIR", "PAIR_ANGLE", "LIGHT_THEME", "SUN_HELP", "MOON_HELP", "MC_RULER_TEXT", "SHARE_TEXT",
                   "SUPPORT", "CAUTION", "YEAR_LEAD", "MULTI_LEAD")


# === the extra circumstances (22.12.2026): «Повністю» and the PDF only =============================================
# Leads and bridges: why these circumstances come up at all (so the paragraph isn't just a list).
YEAR_LEAD = ["In the solar return ", "Besides, in the solar return ", "At the same time, in the solar return ",
             "There's one more circumstance of the year: ", "Also, in the solar return "]
YEAR_BRIDGE = ["This year {planet} has other roles too.", "The role {planet} plays this year doesn't end there.",
               "This year {planet} affects more than this."]
NATAL_BRIDGE = ["Through {natal} this influence reaches other areas of your life too.",
                "The influence doesn't stop at one side of you: through {natal} it goes further.",
                "By touching {natal}, the year reaches other parts of your chart as well."]

# --- aspects within the solar return: «In the solar return Mars is in tension with Saturn, so …» ------------------
PAIR_LINE = "{lead}{a} {rel}, so {text}."
PAIR = {
    ("Sun", "Moon"): {
        "conj": "what you want and what you need line up, and decisions come more easily",
        "soft": "your goals don't disturb your peace of mind, and it's easier to live at your own pace",
        "hard": "your goals pull you one way and your need for calm another, and you'll have to find a balance "
                "between them"},
    ("Sun", "Mercury"): {
        "conj": "your words and decisions are closely linked, and it's easier to talk about your plans directly",
        "soft": "it's easier to explain to others what you want",
        "hard": "there may be gaps between what you have in mind and how you explain it"},
    ("Sun", "Venus"): {
        "conj": "kindness and good taste help you with the main things of the year",
        "soft": "it's easier to combine work with pleasant company",
        "hard": "the wish to be liked may keep you from choosing what's yours"},
    ("Sun", "Mars"): {
        "conj": "you have more strength and courage for what matters, but haste and hot-headed decisions are more "
                "likely too",
        "soft": "it's easier to go from a decision to action and see it through",
        "hard": "drive easily turns into an argument unless you give it a concrete task"},
    ("Sun", "Jupiter"): {
        "conj": "you believe in success more, and a big plan is easier to start",
        "soft": "opportunities and support turn up more easily just when you act",
        "hard": "plans may grow faster than your time and money, and it's worth checking them against the numbers"},
    ("Sun", "Saturn"): {
        "conj": "the year asks for maturity: there's more responsibility, but what you build will last",
        "soft": "patience and a clear plan bring a result that haste won't",
        "hard": "you'll move towards your goal more slowly, and rest needs planning as seriously as work"},
    ("Sun", "Uranus"): {
        "conj": "you want to live your own way, and the year may suddenly change your usual plans",
        "soft": "new and unusual things take root more easily than you think",
        "hard": "plans may change suddenly, and it matters to have a backup option"},
    ("Sun", "Neptune"): {
        "conj": "intuition and dreams sway your choices more, and the facts are worth checking separately",
        "soft": "inspiration and compassion help you find meaning in what you do",
        "hard": "your goal sometimes seems vague, and it helps to write it down in simple words"},
    ("Sun", "Pluto"): {
        "conj": "the year deeply changes your idea of what you really want",
        "soft": "you have the strength to change what you've put up with for a long time",
        "hard": "a struggle for influence is possible, and it's better to work out what depends on you and what "
                "doesn't"},
    ("Moon", "Mercury"): {
        "conj": "feelings turn into words more easily, and a conversation or a diary helps you calm down",
        "soft": "it's easier to say calmly what worries you",
        "hard": "your head says one thing and your feelings another, and important decisions are better made after "
                "a rest"},
    ("Moon", "Venus"): {
        "conj": "tenderness, beauty and pleasant people help you recover faster",
        "soft": "it's easier to accept care and give it back",
        "hard": "the wish to please the people close to you may clash with your need for rest"},
    ("Moon", "Mars"): {
        "conj": "you react quickly and hotly, and moving your body helps you not take the tension out on people "
                "close to you",
        "soft": "feelings easily push you towards useful action",
        "hard": "irritation may flare up from tiredness rather than from what you're arguing about"},
    ("Moon", "Jupiter"): {
        "conj": "you need more warmth and space, and generosity brings back your good mood",
        "soft": "a good mood and people's support come more easily",
        "hard": "it's easy to exaggerate joy or worry, and then to want too much just to calm down"},
    ("Moon", "Saturn"): {
        "conj": "feelings become more reserved, and it matters to say out loud that you need support",
        "soft": "a calm routine and reliable people give you a sense of safety",
        "hard": "duties may push your feelings into the background, and it's worth asking for support earlier"},
    ("Moon", "Uranus"): {
        "conj": "your mood changes quickly, and you need more freedom in everyday life",
        "soft": "new experiences help you shake off feelings you've long been tired of",
        "hard": "sudden changes may throw you off balance, and small daily rituals will help you stay steady"},
    ("Moon", "Neptune"): {
        "conj": "you absorb other people's moods more strongly, and you need more quiet",
        "soft": "music, daydreams or an honest conversation help you recover gently",
        "hard": "it's easy to take other people's feelings for your own, and it helps to check what you really feel"},
    ("Moon", "Pluto"): {
        "conj": "your feelings run very deep, and holding them back is harder than naming them honestly",
        "soft": "you have the strength to look openly at what has hurt for a long time",
        "hard": "strong feelings or jealousy may call for an honest conversation, not control"},
    ("Mercury", "Venus"): {
        "conj": "kind words do more good than arguments, at work and in love alike",
        "soft": "it's easier to say pleasant things, make up and agree about money",
        "hard": "the wish to be polite may keep you from telling the truth"},
    ("Mercury", "Mars"): {
        "conj": "you think and answer quickly, and a short pause before a sharp message helps",
        "soft": "it's easier to speak directly without hurting anyone and get straight to the point",
        "hard": "a sharp word may start an argument nobody really wanted"},
    ("Mercury", "Jupiter"): {
        "conj": "ideas grow bigger, and studying may open a new opportunity",
        "soft": "it's easier to learn, explain and persuade",
        "hard": "in conversations it's easy to promise too much, and the small print is worth rereading"},
    ("Mercury", "Saturn"): {
        "conj": "you think more seriously, and careful preparation brings a good result",
        "soft": "it's easier to concentrate, master something difficult and make a reliable deal",
        "hard": "doubts or a delayed answer don't mean the idea is bad"},
    ("Mercury", "Uranus"): {
        "conj": "unusual ideas come suddenly, and it's worth writing them down at once",
        "soft": "an unconventional solution may turn out to be the simplest",
        "hard": "news and thoughts change quickly, and a break before deciding helps"},
    ("Mercury", "Neptune"): {
        "conj": "imagination enriches your words, but important facts and dates need checking",
        "soft": "you understand better what people don't say directly",
        "hard": "it's easy to mix something up in words and documents, and important things are better confirmed "
                "in writing"},
    ("Mercury", "Pluto"): {
        "conj": "you get to the heart of things, but one thought may hold you for a long time",
        "soft": "an honest question helps you quickly find the main cause",
        "hard": "a conversation may turn into pressure if each side only tries to prove their point"},
    ("Venus", "Mars"): {
        "conj": "attraction and the wish to act strengthen each other, and feelings are hard to hide",
        "soft": "it's easier to make the first move and still hear the other person",
        "hard": "the wish for closeness and impatience collide, and a couple may have both passion and arguments"},
    ("Venus", "Jupiter"): {
        "conj": "there may be more warmth, meetings and pleasures, but spending grows easily too",
        "soft": "generosity and good relationships may bring new opportunities",
        "hard": "it's easy to expect too much from pleasures, purchases or a person"},
    ("Venus", "Saturn"): {
        "conj": "relationships and spending become more serious, and reliability matters more than impressions",
        "soft": "patience strengthens closeness, and sensible spending brings lasting benefit",
        "hard": "the wish for warmth runs into duties or a tight budget, and it's better to set aside time for "
                "loved ones and a spending limit in advance"},
    ("Venus", "Uranus"): {
        "conj": "you want something new in love and in your tastes, and an acquaintance may begin unexpectedly",
        "soft": "more freedom can make relationships more interesting, not colder",
        "hard": "attraction or cooling may come suddenly, and big decisions are better not rushed"},
    ("Venus", "Neptune"): {
        "conj": "there's more romance, and it's easy to see a person as better than they are",
        "soft": "tenderness, music and compassion bring people closer",
        "hard": "a dream may hide the real person or the real price, and important things are better checked"},
    ("Venus", "Pluto"): {
        "conj": "feelings run deep, and in love it matters not to confuse closeness with control",
        "soft": "honesty helps make closeness deeper",
        "hard": "jealousy or a struggle for influence is possible, money included, and agreements need to be clear"},
    ("Mars", "Jupiter"): {
        "conj": "you take on big things with enthusiasm, but your strength and time need counting",
        "soft": "a bold step has a better chance of finding support",
        "hard": "excitement may push you into a risk that simple calculation could avoid"},
    ("Mars", "Saturn"): {
        "conj": "you want to act but there are limits, and a clear order of steps will help",
        "soft": "persistence and a plan let you finish even a hard task",
        "hard": "you may feel you're pressing the accelerator and the brake at once, and you'll have to slow down"},
    ("Mars", "Uranus"): {
        "conj": "you want to act at once and your own way, and you need extra care on the road and with machines",
        "soft": "an unconventional move helps get things going quickly",
        "hard": "a sudden impulse may break a good plan, and a pause before a sharp step is needed"},
    ("Mars", "Neptune"): {
        "conj": "inspiration moves you best, and without it your energy quickly scatters",
        "soft": "you can act gently and still get your way, especially in creative work or in helping others",
        "hard": "your energy may go to a vague goal, and it's worth breaking it into simple steps"},
    ("Mars", "Pluto"): {
        "conj": "your will is stronger than usual, and it matters not to force decisions through at any cost",
        "soft": "you have the stamina for a difficult change",
        "hard": "an argument easily becomes a power struggle, and sometimes it's wiser to step out of it in time"},
    ("Jupiter", "Saturn"): {
        "conj": "a big plan has a chance to become real if you break it into stages",
        "soft": "optimism and calculation help each other, and your plans turn out to be doable",
        "hard": "the wish to grow runs into limits, and you'll have to choose what really matters"},
    ("Jupiter", "Uranus"): {
        "conj": "an unexpected opportunity may open a completely new direction",
        "soft": "a fresh idea may quickly find support",
        "hard": "a sudden offer may look better than its terms, and they're worth reading carefully"},
    ("Jupiter", "Neptune"): {
        "conj": "dreams get bolder, but promises need facts and deadlines",
        "soft": "faith and imagination help you find an inspiring goal",
        "hard": "it's easy to believe a promise that's too good, and money and deadlines are worth checking "
                "separately"},
    ("Jupiter", "Pluto"): {
        "conj": "ambitions are strong, and great influence needs fair rules",
        "soft": "a deep change may open new opportunities",
        "hard": "the wish for more may turn into pressure, and it matters to remember what you're doing it for"},
    ("Saturn", "Uranus"): {
        "conj": "old rules need updating, but it's better done gradually",
        "soft": "changes are easier to bring in calmly, step by step",
        "hard": "stability and freedom pull in different directions, and it's worth changing one rule, not "
                "everything at once"},
    ("Saturn", "Neptune"): {
        "conj": "dreams will have to be tested against reality, but the doable part will become a concrete plan",
        "soft": "it's easier to turn a dream into a series of simple steps",
        "hard": "when clarity fades, a simple schedule and checked facts give you support"},
    ("Saturn", "Pluto"): {
        "conj": "an old problem is hard to get around, but solving it may change your life for a long time",
        "soft": "endurance helps you go through deep changes calmly",
        "hard": "the pressure of circumstances may be strong, and it's worth holding on only to what really matters"},
}
PAIR_ANGLE = {          # a solar return planet and an angle of the solar return: (support or conjunction, tension)
    "Sun": {"Ascendant": ("it's easier to act openly and be yourself",
                          "what you want and how you behave with people may not match"),
            "Medium_Coeli": ("your efforts are easier to notice at work",
                             "personal goals may part ways with what work demands")},
    "Moon": {"Ascendant": ("others understand your feelings more easily", "your mood may spoil a first impression"),
             "Medium_Coeli": ("sensitivity helps you at work", "pressure at work may disturb your peace of mind")},
    "Mercury": {"Ascendant": ("it's easier to find the right words at the right moment",
                              "your first words may be misunderstood"),
                "Medium_Coeli": ("negotiations and texts may help your career",
                                 "work agreements are worth checking especially carefully")},
    "Venus": {"Ascendant": ("it's easier to win people over and create a pleasant atmosphere",
                            "the wish to be liked may keep you from acting naturally"),
              "Medium_Coeli": ("friendliness or good taste may strengthen your reputation",
                               "personal likes are worth keeping apart from work decisions")},
    "Mars": {"Ascendant": ("you start new things more boldly", "your directness may come across as harshness"),
             "Medium_Coeli": ("initiative helps you move ahead at work",
                              "at work it's easier to clash with management or competitors")},
    "Jupiter": {"Ascendant": ("people notice your openness sooner and are happy to help",
                              "you may promise more than you're ready to deliver"),
                "Medium_Coeli": ("at work it's easier to spot a new opportunity",
                                 "career plans may grow faster than your resources")},
    "Saturn": {"Ascendant": ("you come across as a reliable person who can be trusted with something serious",
                             "you may seem more reserved than you feel"),
               "Medium_Coeli": ("responsibility and consistency strengthen your reputation",
                                "work may demand more, and it matters to agree on limits")},
    "Uranus": {"Ascendant": ("it's easier to show how different you are",
                             "the wish to change everything may puzzle the people around you"),
               "Medium_Coeli": ("an unusual approach may give you an edge at work",
                                "sudden changes at work or in your career plans are possible")},
    "Neptune": {"Ascendant": ("your sensitivity and creativity are more visible to others",
                              "people may see their own idea of you rather than you"),
                "Medium_Coeli": ("at work it's easier to find something with a deeper meaning",
                                 "your career goal or duties are worth clarifying, as they may be vague")},
    "Pluto": {"Ascendant": ("people feel your inner strength more",
                            "someone may take your determination for pressure"),
              "Medium_Coeli": ("you may gain more influence in your field",
                               "a struggle for influence at work is possible, and it matters to know where your "
                               "responsibility lies")},
}
# An aspect to the solar return Sun or Moon seen from the other planet: where success leads and why care gets in the way.
LIGHT_LINK = {
    "Sun": {"soft": "{lead}{planet} is in harmony with the Sun, that is, with the main area of the year. So {theme} "
                    "will also help you {text}.",
            "conj": "{lead}{planet} sits right next to the Sun, so this year the way to the main thing runs through "
                    "{theme}. That makes it easier to {text}.",
            "hard": "{lead}{planet} is in tension with the Sun, that is, with the main area of the year. So {theme} "
                    "may take the time you need to {text}."},
    "Moon": {"soft": "{lead}{planet} is in harmony with the Moon, so {theme} will bring you more calm. They'll help "
                     "you {text}.",
             "conj": "{lead}{planet} sits right next to the Moon, so {theme} directly affect your mood. When they go "
                     "well, it's easier to {text}.",
             "hard": "{lead}{planet} is in tension with the Moon, so {theme} can throw you off balance. Then it's "
                     "harder to {text}."},
}
LIGHT_THEME = {
    "Mercury": "study and agreements", "Venus": "relationships and pleasures", "Mars": "active steps",
    "Jupiter": "new opportunities", "Saturn": "duties and long-term plans",
}
SUN_HELP = {
    1: "start more boldly what matters to you", 2: "strengthen your income and believe in your own worth",
    3: "learn and talk openly with people", 4: "make your home comfortable and find time for family",
    5: "create, love and do more often what brings you joy", 6: "sort out your work and look after your health",
    7: "build an equal relationship or a reliable partnership", 8: "strengthen trust and put shared money in order",
    9: "set off on a trip or take up important studies", 10: "get closer to your career goal",
    11: "find like-minded people and bring a shared plan to life", 12: "finish the old and have a good rest",
}
MOON_HELP = {
    1: "say honestly what you need", 2: "feel more secure about money",
    3: "talk things through and hear a reply", 4: "rest at home, among your own people",
    5: "enjoy yourself and feel loved", 6: "get enough sleep and keep a routine that suits you",
    7: "feel mutual care in your relationship", 8: "trust others and not carry heavy feelings alone",
    9: "break out of your usual circle and see something new", 10: "get more than tiredness from your work",
    11: "feel your friends' support", 12: "spend time in quiet and recover",
}
RETRO = {
    "Mercury": "In the solar return Mercury is retrograde, so this year it helps to go back to unfinished "
               "conversations, texts and agreements, and to check new decisions twice.",
    "Venus": "In the solar return Venus is retrograde, so this year you may rethink whom and what you love. Big "
             "spending and decisions about relationships are better not made in a hurry.",
    "Mars": "In the solar return Mars is retrograde, so this year your energy comes in waves: it's better to finish "
            "what you've started than to keep taking on new things.",
    "Jupiter": "In the solar return Jupiter is retrograde, so this year it's easier to grow inwardly: first understand "
               "what you really want, and only then widen your plans.",
    "Saturn": "In the solar return Saturn is retrograde, so this year it helps to review old commitments and let go "
              "of those that are no longer yours.",
}
# The houses the planet rules in the solar return; the conclusions of the houses — texts_links_en.RULED.
RULES_YEAR = "{lead}{planet} {rules} {houses}, so {text}."
RULER_NOTE = ("{planet} is also the ruler of the year, so these circumstances will most likely be felt more strongly "
              "than the others. They'll keep coming back all year.")
RULER_NOTE_ONLY = ("{planet} is also the ruler of the year, so this aspect will most likely be felt more strongly "
                   "than the others. It will keep reminding you of itself all year.")
MC_RULER = ("The sign of this MC is ruled by {planet}. In the solar return it stands in the {h} house, so you can "
            "also reach your goal through {text}.")
MC_RULER_TEXT = {
    1: "your own initiative: it's better to put yourself forward than to wait for an invitation",
    2: "a sensible financial plan and the ability to name the price of your work",
    3: "a timely conversation, a well-written text or a short course",
    4: "a reliable home base: when things are calm at home, it's easier to take a risk at work",
    5: "creative work: show what you enjoy doing",
    6: "good everyday work, even if few people notice it at first",
    7: "working with others: the right person may help more than your efforts alone",
    8: "the ability to handle difficult things: other people's money, trust or crises",
    9: "studying, a trip or someone with more experience",
    10: "visible work: show your results and ask for more responsible tasks",
    11: "the support of friends, colleagues and your professional community",
    12: "quiet preparation without an audience, which will pay off later",
}

# --- other solar return points to the same natal point («Besides, the solar return Mars is in harmony with …») ----
MULTI_LEAD = ["Besides, ", "At the same time, ", "Also, "]
SUPPORT = {
    "Moon": ("listen to what makes you feel calmer", "care and openness with people close to you will help"),
    "Mercury": ("a conversation, a written plan or a timely question will help",
                "it's easier to find an explanation others will understand"),
    "Venus": ("kindness and an eye for what's pleasant will help", "people will be more willing to meet you halfway"),
    "Mars": ("a decisive but well-thought-out step will pay off", "you'll have the strength to move to action"),
    "Jupiter": ("a new opportunity may show you a wider choice", "advice from someone experienced may open another way"),
    "Saturn": ("patience and a plan will help you hold on to the result", "steady steps will make the support reliable"),
    "Ascendant": ("your new way of behaving will help you take the first step",
                  "openness will help people understand you"),
    "Medium_Coeli": ("work experience or a new role will add confidence",
                     "a clear career goal will help you choose what matters most"),
}
CAUTION = {
    "Moon": ("when your mood changes, don't rush to conclusions", "first consider whether it's tiredness talking"),
    "Mercury": ("clarify what was said and write agreements down",
                "don't settle anything complicated in the heat of a conversation"),
    "Venus": ("don't agree just to keep the peace", "check whether your wishes fit your budget"),
    "Mars": ("before a sharp move, take a pause", "put your drive into the task, not into an argument"),
    "Jupiter": ("count the time and money before you agree to more", "don't measure success by scale alone"),
    "Saturn": ("mind your tiredness and leave yourself spare time", "don't take on other people's responsibilities"),
    "Ascendant": ("notice when a new way of behaving goes against your needs",
                  "don't try to meet everyone's expectations"),
    "Medium_Coeli": ("make sure the demands of work don't push out what matters",
                     "keep apart what you need and what you need only for status"),
}

# --- planets sharing a house with the solar return Sun or Moon ------------------------------------------------------
SHARE = "Next to {light}, in the same {h} house, stands {planet}, so {text}."
SHARE_MORE = "{planet} stands there too, so {text}."
SHARE_TEXT = {
    "Sun": {          # only next to the Moon
        1: "you want not only to feel but also to speak up for yourself directly",
        2: "it matters to you not only to have money put aside but also to earn with what you can do",
        3: "you want not only to share your feelings but also to voice your opinion more boldly",
        4: "at home you want not only to rest but also to decide how everything is arranged",
        5: "you want not only to enjoy yourself but also to show others what you create",
        6: "it matters to you not only to save your energy but also to see the results of your daily work",
        7: "in relationships you need not only care but also respect for your goals",
        8: "you want not only to feel deeply but also to choose consciously whom to trust",
        9: "you want not only to dream of studying or travelling but also to take the first step",
        10: "you need work that is not only close to your heart but also shows what you contribute",
        11: "among friends you want not only warmth but also a say in shared decisions",
        12: "when you're alone, you want not only to rest but also to understand what you're striving for",
    },
    "Moon": {         # only next to the Sun
        1: "how others see you affects your mood more",
        2: "income and big expenses affect your mood more",
        3: "even a short conversation or message can change your mood",
        4: "your mood depends more on how calm things are at home",
        5: "a favourite pastime can quickly bring back your good mood",
        6: "when there's too much to do, it shows in your mood sooner",
        7: "the words and actions of someone you're close to or work with affect you more",
        8: "insincerity from someone close may hurt you more than usual",
        9: "new experiences can lift your mood, while monotony tires you sooner",
        10: "praise or criticism of your work affects you more than usual",
        11: "an invitation from friends, or their silence, can noticeably change your mood",
        12: "without time on your own you may tire of other people's emotions sooner",
    },
    "Mercury": {
        1: "it's easier to explain to others what you want and what you're planning",
        2: "you may compare prices more often, discuss payment or learn something that helps you earn",
        3: "it's easier to study, write and ask the questions that have long interested you",
        4: "it's easier to talk through plans for your home and reach a decision",
        5: "you want to talk, write or find out more about what you love doing",
        6: "it's easier to notice what takes up extra time during the day",
        7: "in relationships and in working together it's easier to ask a direct question instead of guessing",
        8: "it's easier to find words for a difficult conversation about trust or money",
        9: "a course, a language or a book may catch your interest and show something familiar from another side",
        10: "it's easier to tell people who can help about your career plans",
        11: "talking with friends can quickly turn your idea into a plan",
        12: "a diary or notes can help you understand what's hard to say out loud",
    },
    "Venus": {
        1: "new people may be more willing to meet you halfway, and looking after yourself feels more enjoyable",
        2: "you may want to buy one beautiful thing instead of several random ones",
        3: "a gentle tone can help clear up a misunderstanding in a conversation or in messages sooner",
        4: "at home you may especially enjoy cosy evenings and small updates",
        5: "a concert, a date or a creative evening may bring you a lot of warmth",
        6: "small pleasures during the day help you keep your energy up",
        7: "it's easier to find a solution that suits both you and the other person",
        8: "it's easier to talk about private things gently and without reproach",
        9: "a pleasant acquaintance may begin on a trip or while studying",
        10: "in your work it's easier to win people over to your ideas",
        11: "there may be more warmth among friends, and meeting new people gets easier",
        12: "music, nature and unhurried time may help you especially",
    },
    "Mars": {
        1: "it's easier to go first, but you may lack the patience to wait for others",
        2: "it's easier to bring up payment, but big purchases are better not rushed",
        3: "it's easier to stand your ground, but a pause before a sharp reply helps",
        4: "at home you want to change everything at once, but it's easier to take on one thing",
        5: "hobbies may bring out your competitive streak, but joy matters more than winning",
        6: "you may get through a lot of tasks quickly, but it's easy to forget to take a break",
        7: "you're quicker to suggest a solution, but the other person may need more time",
        8: "it's easier to start a frank conversation, but the answer is worth waiting for without pressure",
        9: "you want to set off or start studying sooner, but preparing takes time too",
        10: "it's easier to take on a difficult task at work, but your strength needs pacing to the very end",
        11: "you may lead your friends, but it's worth hearing their opinion first",
        12: "you want to finish old matters sooner, but leave time for rest too",
    },
    "Jupiter": {
        1: "it's easier to notice the opportunities your own initiative opens up",
        2: "it's easier to see which of your skills could bring in more money",
        3: "a conversation, a book or a short trip may give you a useful hint",
        4: "at home it's easier to find room for guests, new activities or calm rest",
        5: "a new hobby may reveal abilities you hadn't noticed in yourself",
        6: "even a small change to your schedule may free up time for what matters",
        7: "another person's advice or experience may help you dare to do more",
        8: "in a hard moment it's easier to accept help and see a way out",
        9: "an invitation to study or travel may come from where you didn't expect it",
        10: "it's easier to notice a career opportunity that fits your plans",
        11: "new acquaintances may tell you about opportunities you hadn't seen",
        12: "in quiet moments it's easier to notice the good things already in your life",
    },
    "Saturn": {
        1: "your confidence may grow gradually as you keep the promises you've made to yourself",
        2: "even small regular savings may give you more peace of mind",
        3: "new knowledge may sink in more slowly, but more firmly",
        4: "big household jobs are easier to do in small stages",
        5: "skill in creative work or a hobby may grow slowly, and it's worth noticing small successes",
        6: "a new routine may take root slowly, and it's easier to change one habit at a time",
        7: "trust in relationships and in working together grows when everyone keeps their word",
        8: "trust may come slowly, and you have the right not to rush into opening up",
        9: "a big goal in studying or travel is easier to split into several stages",
        10: "a career result may not come at once, and it matters to notice each finished stage",
        11: "you may see friends less often but value more those you can rely on",
        12: "old matters are easier to finish one by one, not all at once",
    },
    "Uranus": {
        1: "you may suddenly want to change your appearance or the way you usually behave",
        2: "you may find an unusual way to earn or to cut your spending",
        3: "an unexpected conversation or piece of news may give you a useful idea",
        4: "a sudden change at home may help make everyday life more convenient",
        5: "you may suddenly get carried away by something you've never tried",
        6: "your usual routine may suddenly change and become more flexible",
        7: "an unexpected acquaintance may change your ideas about relationships or working together",
        8: "you may suddenly see an old problem differently and find a new way out",
        9: "your plan for studying or a trip may change, but the new option may turn out more interesting",
        10: "an unusual idea may help you solve a work task in a different way",
        11: "people with unusual views may appear among your acquaintances",
        12: "an important insight may come out of the blue while you're resting",
    },
    "Neptune": {
        1: "intuition may tell you when to act, but check the facts before an important step",
        2: "a purchase may seem more necessary than it really is, and the amount is worth checking twice",
        3: "you sense more finely what wasn't said out loud, but a guess is better clarified",
        4: "at home you may long for quiet, but bills and documents still need checking",
        5: "imagination may suggest a creative idea, but in love it's better not to rush to conclusions",
        6: "you sense more finely when it's time for a break, but deadlines are better written down",
        7: "it's easy to idealise the other person, and it's better to go by their actions as well as their words",
        8: "you may sense that something is being kept from you, but a guess is worth checking with a question",
        9: "a dream of travel or studying may inspire you, but the terms and costs are worth checking",
        10: "you may be drawn to work with a deeper meaning, but the terms of an offer are worth reading carefully",
        11: "a shared idea may carry you away, but it's better to agree on everyone's duties in advance",
        12: "dreams may hint at what's bothering you, but conclusions are better drawn without haste",
    },
    "Pluto": {
        1: "the way you speak about your wishes and protect your boundaries may change deeply",
        2: "your attitude to money and to the price of your work may change deeply",
        3: "in conversations and studies you may want to get to the very heart of things",
        4: "you may rethink family habits that used to seem the only possible ones",
        5: "a favourite pastime may become more important to you than just a way to rest",
        6: "you may firmly give up a habit that has long been draining you",
        7: "you may notice where you give in against your will and start negotiating differently",
        8: "an old fear may weaken if you name it and don't stay alone with it",
        9: "new experience may help you rethink beliefs you've long lived by",
        10: "you may rethink which kind of career success truly matters to you",
        11: "your circle of friends may change, and it will become clearer who you share a path with",
        12: "you may gradually let go of a feeling you've long kept inside",
    },
}
