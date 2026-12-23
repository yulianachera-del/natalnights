"""English texts for the extra circumstances of a transit (22.12.2026): what else comes alive in your chart when a
point is touched — its close links in the birth chart, the houses it rules, other transits to it at the same time.
Logic — en_links.py (mirrors natal_links.natal_circumstances and transits.circumstances); keys and variants are the
same as in texts_solar_more.py and texts_transits_ties.py.

Rhythm as in the Ukrainian sample: the fact and its conclusion together («…, so …»), the result separately; two or
three sentences for each circumstance. Clauses in ALSO, HELP, RULED, SUPPORT and CAUTION start in lower case: they
follow «so» / «As a result,» or are capitalised as a sentence of their own.
"""

# --- the bridge to the circumstances: why they come up at all ---------------------------------------------------------
BRIDGE = ["Through {natal} this influence reaches other areas of your life too.",
          "The influence doesn't stop at one side of you: through {natal} it goes further.",
          "By touching {natal}, the transit reaches other parts of your chart as well."]
WHEN = "during this period"
ACTOR_NOW = "Right now {planet}"
ACTOR_PART = "For part of this period {planet}"

# --- links in the birth chart -----------------------------------------------------------------------------------------
NATAL_LEAD = ["In your birth chart ", "At the same time, since birth ", "Also, since birth "]
NATAL_NEXT = "Besides, "                       # before the ruled houses, when links were already named
RESULT = "As a result, {text}"                 # {Result}: once a paragraph and not before «this»
PAIR_REL = {"soft": "is in harmony with", "conj": "sits right next to", "hard": "is in tension with"}
NATAL_ALSO = {          # (this transit, the natal link); {when} — «during this period»
    ("open", "open"): ["{lead}{n} {rel}, so this support spreads further. {Result}.",
                       "{lead}{n} {rel}, so together these sides of you help even more. {Text}."],
    ("open", "hard"): ["{lead}{n} {rel}, but {when} this old tension is easier to ease. {Text}.",
                       "{lead}{n} {rel}, but {when} it's easier for the two of them to find common ground. {Result}."],
    ("hard", "open"): ["{lead}{n} {rel}, and that is your inner support. {Text}.",
                       "{lead}{n} {rel}, and this link will help you cope with the strain. {Text}."],
    ("hard", "conj"): ["{lead}{n} {rel}, so the strain touches both of these sides of you. {Text}.",
                       "{lead}{n} {rel}, and these two sides of you never act separately. So {text}."],
    ("conj", "open"): ["{lead}{n} {rel}, and {when} this link becomes more noticeable. {Text}.",
                       "{lead}{n} {rel}, so {when} these sides of you show up together. {Result}."],
    ("conj", "hard"): ["{lead}{n} {rel}, and {when} this inner contradiction becomes more noticeable. {Text}."],
    ("hard", "hard"): ["{lead}{n} {rel}, so a familiar inner contradiction may sharpen. {Text}.",
                       "{lead}{n} {rel}, and {when} it shows more. {Text}."],
}
NATAL_MORE = {("open", "open"): "{lead}{n} {rel}, so {text}.", ("open", "hard"): "{lead}{n} {rel}, but {when} {text}.",
              ("hard", "open"): "{lead}{n} {rel}, so {text}.", ("hard", "conj"): "{lead}{n} {rel}, so {text}.",
              ("hard", "hard"): "{lead}{n} {rel}, so {text}.", ("conj", "open"): "{lead}{n} {rel}, so {text}.",
              ("conj", "hard"): "{lead}{n} {rel}, so {text}."}
# Two of your points that are linked since birth are touched at once; {actor} — «Right now Saturn».
BOTH_HIT = {
    "open": ["{lead}{n} {rel}. {actor} supports both of these points, so it's easier for them to work together. "
             "{Result}."],
    "hard": ["{lead}{n} {rel}. {actor} is in tension with both of these points, so you'll need more patience. "
             "{Text}."],
    "mixed": ["{lead}{n} {rel}. {actor} helps one of these points and is in tension with the other. It takes "
              "balance, but you have something to lean on: {text}."],
}
BOTH_MORE = {
    "open": "{lead}{n} {rel}. {actor} supports both {n_acc} and {m_acc}, so {text}.",
    "hard": "{lead}{n} {rel}. {actor} strains both {n_acc} and {m_acc}, so {text}.",
    "mixed": "{lead}{n} {rel}. {actor} supports {calm_acc} and is in tension with {tense_inst}, so {text}.",
}
LINK_MAX = 2            # general links («so it's easier for them to work together») — at most twice a reading

# What the other natal point adds: (open, hard) × 2.
ALSO = {
    "Sun": {"open": ("it's easier to understand what you yourself want", "you have more confidence for an important "
                     "decision"),
            "hard": ("it's harder to stand up for your own choice", "doubts can take the strength you need for the "
                     "main thing")},
    "Moon": {"open": ("you feel calmer inside, and your needs are easier to notice", "it's easier to accept support "
                      "from people close to you"),
             "hard": ("feelings react more strongly, and rest becomes a must",
                      "hurt or tiredness can go deeper than usual")},
    "Mercury": {"open": ("it's easier to find the right words and think a decision through",
                         "a useful idea turns into a plan faster"),
                "hard": ("it's harder to talk calmly and hear every argument",
                         "your thoughts keep circling one topic, and writing them down helps")},
    "Venus": {"open": ("it's easier to look after your relationships and notice what makes you glad",
                       "warm relationships give you strength"),
              "hard": ("relationships or spending may need an honest conversation",
                       "it's harder to tell whether you really need what you want")},
    "Mars": {"open": ("it's easier to move from thinking to doing", "you have more strength for a difficult step"),
             "hard": ("irritation can push you into a hasty step",
                      "you need to move, or irritation easily turns into an argument")},
    "Jupiter": {"open": ("it's easier to see an opportunity where there used to be only a problem",
                         "faith in success supports a long-term plan"),
                "hard": ("it's easy to overestimate what you can do or promise too much",
                         "hopes need some calculation, or they may end in disappointment")},
    "Saturn": {"open": ("it's easier to keep a promise and make a result last", "patience helps you see a task through"),
               "hard": ("duties feel heavier, and it's worth sharing some of them",
                        "your inner critic may speak louder than it should")},
    "Uranus": {"open": ("it's easier to drop a habit that gets in the way", "an unusual idea helps you find a way out"),
               "hard": ("the urge for change grows, and changes go better step by step",
                        "surprises throw you off balance more than usual")},
    "Neptune": {"open": ("intuition tells you what facts don't show", "imagination helps you find a new approach"),
                "hard": ("it's easy to take wishful thinking for fact, and important things need checking",
                         "tiredness can blur the line between a guess and a fact")},
    "Pluto": {"open": ("you find the strength to change what hasn't worked for a long time",
                       "it's easier to let go of control you don't need"),
              "hard": ("the wish to control everything may grow", "an old fear may sway your decisions more")},
    "Ascendant": {"open": ("this will be noticed even by people who have only just met you",
                           "it's easier to start something new with confidence"),
                  "hard": ("other people may notice your inner tension",
                           "your first impression may come across more reserved or sharper than you'd like")},
    "Medium_Coeli": {"open": ("this can help in your work as well", "it's easier to take a step towards an important "
                              "goal"),
                     "hard": ("this can affect decisions at work",
                              "before a big step at work, it helps to weigh all the consequences")},
}
# When the touched point is under strain and the other one supports it: what helps.
HELP = {
    "Sun": ("remind yourself what you yourself want", "lean on what you're already sure of"),
    "Moon": ("looking after your own peace and talking with people close to you will help",
             "rest will bring back your clarity"),
    "Mercury": ("putting the problem down on paper will help", "a calm conversation will help you find a solution"),
    "Venus": ("warmth from people close to you and things you enjoy will restore your strength",
              "remember what truly matters to you"),
    "Mars": ("a concrete action or physical activity will ease the tension", "you'll have enough strength to take the "
             "first step"),
    "Jupiter": ("looking ahead will help you see other options", "advice from someone with more experience will help"),
    "Saturn": ("a clear plan and patience will help you keep your balance", "lean on what has stood the test of time"),
    "Uranus": ("an unusual solution may be the way out", "more freedom in your usual schedule will ease the tension"),
    "Neptune": ("music, quiet or creative work will help you calm down",
                "listen to your intuition, then check it against the facts"),
    "Pluto": ("you can lean on the crises you've already come through",
              "you'll have the strength to let go of what's in the way"),
    "Ascendant": ("your knack for starting something new will help get things moving",
                  "your natural way with people will help you understand each other"),
    "Medium_Coeli": ("a long-term goal will help you tell what's important from what's passing",
                     "your experience at work will suggest a calm decision"),
}

# --- the houses a point rules in the birth chart ------------------------------------------------------------------
RULES_NATAL = "{lead}{point} {rules} {houses}, so {text}."
RULES_TRAD = ", and traditionally also "       # «rules the 2nd house, and traditionally also the 5th»
RULES_AND = ". On top of that, "               # the conclusions of two houses — separate sentences
RULED = {
    1: {"open": ("it's easier to start something in your own name", "people notice your confidence sooner"),
        "hard": ("it may feel as if people don't see you as you are", "starting something new may be harder than "
                 "usual")},
    2: {"open": ("earning or saving may get easier", "it's easier to set a fair price for your work"),
        "hard": ("extra spending or doubts about your own worth may come up",
                 "before a big purchase it helps to check your budget once more")},
    3: {"open": ("studying, or a conversation you've long put off, comes more easily",
                 "useful news may come from relatives, neighbours or acquaintances"),
        "hard": ("messages or talks with relatives may lead to misunderstandings",
                 "studying or a short trip may take longer than planned")},
    4: {"open": ("home may feel calmer, and it's easier to come to an agreement with family",
                 "it's a good time for matters to do with your home"),
        "hard": ("the tension may spill over into household matters or talks with family",
                 "housing or day-to-day chores may take the strength you need for other things")},
    5: {"open": ("it's easier to find inspiration and time for joy", "your relationship with a loved one or with "
                 "children may grow warmer"),
        "hard": ("joy, creative work or a date is easy to put off, though these are exactly what give you strength",
                 "love or time with children may call for more patience")},
    6: {"open": ("it's easier to sort out your tasks and make a useful habit stick", "your daily work may run more "
                 "smoothly"),
        "hard": ("small tasks at work may pile up, and it's important to protect your sleep and energy",
                 "tension can easily knock you off your routine, and it helps to leave room in it for rest")},
    7: {"open": ("it's easier to come to an agreement with a partner or find someone to work with",
                 "close relationships may become steadier and calmer"),
        "hard": ("in a relationship or a working partnership you may need to talk through what you expect from each "
                 "other again", "a partner may react more sharply to what they used to let pass")},
    8: {"open": ("it's easier to talk about shared money, debts or trust",
                 "it may be easier to say goodbye to an old fear"),
        "hard": ("shared money or trust may become a sore subject that's better discussed in advance",
                 "an old fear or an unfinished story may make itself felt again")},
    9: {"open": ("it's easier to find a course, a book or a trip that widens your view",
                 "someone with different experience may help you see a way out"),
        "hard": ("plans for study or travel may need to be adjusted",
                 "in arguments about views it may be hard to hear the other side")},
    10: {"open": ("it's easier to show the results of your work and get support from those in charge",
                  "a career goal may come closer"),
         "hard": ("at work it may take more time to be recognised",
                  "before changing your career plan, it's worth finding out what's expected of you")},
    11: {"open": ("friends or colleagues may give you a timely hint or a hand", "it's easier to find people with "
                  "similar plans"),
         "hard": ("expectations may part ways in a friendship or a team", "a shared plan may need rethinking")},
    12: {"open": ("rest and time alone will help you recover faster", "it's easier to finish what has long been "
                  "draining you"),
         "hard": ("tension may build up unnoticed, and it's important to rest in time",
                  "what you keep quiet about may take more strength than it seems")},
}

# --- other transits to the same point at the same time --------------------------------------------------------------
# {q} — «From March 5 to 30, 2027, Jupiter» or «Until February 9, 2027, Mars».
SPAN = {"both": "From {a} to {b}, {planet}", "end": "Until {b}, {planet}", "start": "From {a}, {planet}",
        "open": "At the same time {planet}"}
MULTI = {          # (this transit, the other transit)
    ("open", "open"): ["{q} {rel}, and that's one more support. {Text}.", "{q} {rel}, so there's even more help. "
                       "{Text}."],
    ("open", "hard"): ["{q} {rel}, so things may not go evenly. {Text}.",
                       "{q} {rel}, so not everything will work out at once. {Text}."],
    ("hard", "open"): ["{q} {rel}, so the difficulties have a way out too. {Text}.",
                       "{q} {rel}, and that will help soften the strain. {Text}."],
    ("hard", "hard"): ["{q} {rel}, so it needs more attention. {Text}.",
                       "{q} {rel}, so leave yourself some spare time and energy. {Text}."],
}
MULTI_MORE = "{q} {rel}, so {text}."
SUPPORT = {
    "Mars": ("a decisive but well-thought-out step will pay off", "you'll have the strength to move to action"),
    "Jupiter": ("a new opportunity may show you a wider choice", "advice from someone experienced may help"),
    "Saturn": ("patience and a plan will help you hold on to the result", "steady steps will make the support "
               "reliable"),
    "Uranus": ("an unusual solution may turn out to be the simplest", "it's easier to try a new way"),
    "Neptune": ("intuition may point the way", "creative work or quiet will help you recover"),
    "Pluto": ("you'll have the strength for a deep change", "it's easier to let go of what's in the way"),
}
CAUTION = {
    "Mars": ("before a sharp move, take a pause", "put your drive into the task, not into an argument"),
    "Jupiter": ("count the time and money before you agree to more", "don't measure success by scale alone"),
    "Saturn": ("mind your tiredness and leave yourself spare time", "don't take on other people's responsibilities"),
    "Uranus": ("have a backup plan in case things change", "change one thing, not everything at once"),
    "Neptune": ("check facts and promises", "don't decide anything important when you're tired"),
    "Pluto": ("don't try to control everything", "if you feel pressure, take a pause"),
}

FRAGMENT_TABLES = ("ALSO", "HELP", "RULED", "SUPPORT", "CAUTION", "PAIR_REL", "SPAN", "NATAL_LEAD", "NATAL_NEXT",
                   "RULES_TRAD", "RULES_AND", "WHEN", "ACTOR_NOW", "ACTOR_PART")
