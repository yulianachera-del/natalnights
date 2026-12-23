"""Links between the sentences of a transit, in English (22.12.2026): the same chain as texts_transits_ties.

A transit paragraph is a chain of reasons: HOUSE_PASS (which house the planet is moving through and what changes
there) → LINK + FACET (which point of your chart it's linked to and which side of it is involved) → «So» + the
author's text (texts_transits_en) → where it shows (texts_transits_scenes_en) → what it means in practice. The second
paragraph gives the waves with dates, a repeat or «In practice…». Tenses are relative to the chosen date; everything
is a possibility, not a prediction.
"""

# --- the sky planet moves through a house of your chart: «Pluto is moving through your 3rd house, so …» ----------
HOUSE_PASS = "{planet} is moving through your {h} house, so {text}"
HOUSE_PASS_TEXT = {
    "Mars": {
        1: "you want to act on your own, and people notice your resolve before you say anything.",
        2: "you look harder for ways to earn, and you want to buy things faster than you can think them over.",
        3: "you answer faster, argue more and set off on errands more often.",
        4: "you want to redo something at home, and with your family it's easier both to start a joint task and to "
           "quarrel.",
        5: "you want play, competition and romance, and your hobbies ask for action rather than thought.",
        6: "you work faster at your daily tasks and can easily miss the moment when your body needs a rest.",
        7: "things get livelier in a relationship or at work with others: one of you takes the initiative more often, and "
           "differences come out sooner.",
        8: "you want to finally settle questions of debts, shared spending or trust that have long been put off.",
        9: "you're drawn to travel, to new study or to arguments about what you believe in.",
        10: "at work you take on tasks more decisively and show more openly what you want to achieve.",
        11: "you take the initiative more often among friends or in a team and want to move from plans to action "
            "sooner.",
        12: "your strength goes into what others don't see: finishing things, recovering, working on yourself.",
    },
    "Jupiter": {
        1: "you try new things more boldly, and it's easier for others to notice your strengths.",
        2: "new ways to earn may appear, and with them a wish to spend more freely.",
        3: "there are more interesting conversations, acquaintances and chances to learn around you, and more reasons "
           "for short trips.",
        4: "you want more space and warmth at home: some people plan repairs or a move, others gather their family more "
           "often.",
        5: "it's easier to find time for what delights you: creativity, dates, play with children or an old passion.",
        6: "your work and daily schedule may become more comfortable, although the number of tasks easily grows too.",
        7: "offers that widen your world may come through a partner, clients or new acquaintances.",
        8: "it's easier than usual to agree on shared money, support or trust.",
        9: "you're drawn to study, travel or other views, and chances for it come up more often.",
        10: "your work is easier to notice, so a new role, project or interesting offer may appear.",
        11: "your circle of friends and like-minded people may widen, and shared plans find support sooner.",
        12: "the need for quiet and rest does you good: on your own it's easier to recover and understand what you want "
            "next.",
    },
    "Saturn": {
        1: "you take yourself more seriously: you review your habits, your promises and how you want others to see "
           "you.",
        2: "money asks for bookkeeping and a plan: it matters to know how much you earn, spend and put aside.",
        3: "words and study need precision: fewer topics, but each one seen through, and agreements with nothing left "
           "unsaid.",
        4: "your home and family need more of your responsibility: it may be daily chores, housing or helping "
           "relatives.",
        5: "love, creativity and time with children need not only inspiration but also patience and regular time.",
        6: "your work, routine and health need order: what used to run on haste now calls for a steady schedule.",
        7: "in a relationship or in working with others it becomes important who is responsible for what and what each of "
           "you is really ready for.",
        8: "questions of debts, shared spending and trust can no longer be put off: they need to be talked over and "
           "put in order.",
        9: "your studies and beliefs are being tested: what stays is what really helps you in life.",
        10: "you may have more duties at work, and the result depends on how consistently you build it.",
        11: "you choose more carefully whom to be friends with, what to take part in and which plans to really see "
            "through.",
        12: "it's time to finish old things and rest more often, even if from the outside it seems nothing is "
            "happening.",
    },
    "Uranus": {
        1: "you want to change your image, your habits or your way of life and care less about what's expected of you.",
        2: "your income, your spending or the very way you earn may change unexpectedly.",
        3: "you may suddenly take up a new subject or change the way you learn or the people you talk to every day. "
           "Trips become less predictable too: they come up on the spur of the moment or change at the last minute.",
        4: "the usual way of life at home may change: who lives there, where you live or how much personal space you "
           "need.",
        5: "something unusual appears in love, creativity or leisure, and the old rules no longer seem binding.",
        6: "your schedule, duties or way of working may change, and you'll have to adjust your usual routine.",
        7: "in a relationship or in working with others you may both need more freedom, and new people turn up "
           "unexpectedly.",
        8: "what you share with others may change unexpectedly: a joint budget, debts or the level of trust.",
        9: "your views, studies or travel plans may change direction sharply.",
        10: "your professional path may turn in a new direction: your position, your tasks or your very idea of "
            "success change.",
        11: "your circle of friends and communities is renewed: some people drift away, and people with unusual ideas "
            "appear.",
        12: "the changes begin inside: old fears or the habit of keeping everything to yourself gradually stop "
            "working.",
    },
    "Neptune": {
        1: "you sense people more finely, but sometimes it's harder to say what you yourself want.",
        2: "in money matters it's easier to rely on impressions, so it's worth checking terms and figures twice.",
        3: "there's more imagination in conversations and study, but also more misunderstanding: what's said is easily "
           "heard in your own way. Trips may inspire you more, although it's easy to mix something up in the plans.",
        4: "you want quiet and comfort at home, while family questions may lack clarity.",
        5: "there's more inspiration in creativity and love, and it's easy to fall in love not only with a person but "
           "with your own dream of them.",
        6: "your usual schedule is thrown off more easily, and how you feel depends more on sleep, rest and mood.",
        7: "there's more compassion in a relationship or in working with others, but boundaries and promises may become "
           "vague.",
        8: "closeness becomes more delicate, and shared money and debts need especially clear agreements.",
        9: "spiritual subjects, faraway places or a new teaching may captivate you, so it matters to keep your own "
           "judgement.",
        10: "you want more meaning at work, and your professional goal may become less clear for a while.",
        11: "among friends and in communities you look first of all for shared dreams, although people aren't always "
            "what they seem.",
        12: "you need more quiet: dreams, music or solitude help you hear what gets lost during the day.",
    },
    "Pluto": {
        1: "who you feel you are is gradually changing: the old image becomes too tight, and you want to act from a "
           "greater inner strength.",
        2: "your attitude to money is changing deeply: what you spend it on, how you earn it and whether you tie your "
           "own worth to it.",
        3: "the way you communicate and learn is changing deeply in these years. Small talk no longer satisfies you; "
           "you want to get to the heart of things, and in study to really understand rather than just memorise. Trips "
           "may change too: more frequent, with a new purpose, or on the contrary rarer if you used to travel a lot.",
        4: "your attitude to home and family is changing deeply: an old family story may surface, or a need to arrange "
           "your life in a new way.",
        5: "the way you love, create and enjoy life is changing deeply: shallow passions no longer hold you, and real "
           "ones matter more.",
        6: "your work habits and attitude to your body are gradually being rebuilt: what wore you out for years becomes "
           "harder to put up with.",
        7: "in a relationship or in working with others, questions of trust and influence come up: who decides, who gives "
           "way and whether that suits you both.",
        8: "old fears and questions of trust or shared money that went undiscussed for years come to the surface.",
        9: "what you believe in is changing deeply: old convictions are being tested, and study or travel may change "
           "your view of life.",
        10: "your attitude to your profession is changing deeply: influence, the meaning of your work and the mark it "
            "leaves become important.",
        11: "your circle is changing deeply: the people who stay are those you share something real with, and your "
            "plans for the future change.",
        12: "the changes happen inside, unnoticed by others: old feelings come back that it's time to let go of.",
    },
}

# --- the link to a point of the chart: «At the same time Pluto is in tension with your Ascendant, which …» -------
LINK_START = {"house": ["At the same time {planet} is"],
              "again": ["{planet}, which is moving through your {h} house, is also"],     # the same planet's 2nd pair
              "alone": ["During this period {planet} is", "At this time {planet} is"]}
LINK = {"soft": "{start} in harmony with {natal}",
        "conj": "{start} right next to {natal}",
        "hard": "{start} in tension with {natal}"}
# A repeat wave: the side of the point was named in the previous item, so only «again».
LINK_AGAIN = {"soft": "{start} again in harmony with {natal}.", "conj": "{start} again right next to {natal}.",
              "hard": "{start} again in tension with {natal}."}
NATAL = {"Sun": "your natal Sun", "Moon": "your natal Moon", "Mercury": "your natal Mercury",
         "Venus": "your natal Venus", "Mars": "your natal Mars", "Jupiter": "your natal Jupiter",
         "Saturn": "your natal Saturn", "Uranus": "your natal Uranus", "Neptune": "your natal Neptune",
         "Pluto": "your natal Pluto", "Ascendant": "your natal Ascendant", "Medium_Coeli": "your natal MC"}
WHICH = {"Ascendant": "the point that", "Medium_Coeli": "the point that"}        # the rest — «which»
OWNER = {"Sun": "Your Sun", "Moon": "Your Moon", "Mercury": "Your Mercury", "Venus": "Your Venus", "Mars": "Your Mars",
         "Jupiter": "Your Jupiter", "Saturn": "Your Saturn", "Uranus": "Your Uranus", "Neptune": "Your Neptune",
         "Pluto": "Your Pluto", "Ascendant": "Your Ascendant", "Medium_Coeli": "Your MC"}
OWNER_SAME = "Your natal {planet}"      # Mars → Mars: so the two aren't confused
# Which side of the point is involved with this particular planet: FACET[point][sky planet].
FACET = {
    "Sun": {"Mars": "shows how you assert your will and make yourself known",
            "Jupiter": "shows where you look for success and recognition",
            "Saturn": "stands for your will and your ability to work towards a goal",
            "Uranus": "shows which path you want to take",
            "Neptune": "shows what gives you a sense of meaning and vitality",
            "Pluto": "stands for your inner core and your right to choose your own path"},
    "Moon": {"Mars": "shows how quickly you react and what gets to you",
             "Jupiter": "shows what warms you and gives you a sense of plenty",
             "Saturn": "shows what helps you feel safe",
             "Uranus": "shows what calms you when everything around is moving",
             "Neptune": "shows how finely you pick up the atmosphere around you",
             "Pluto": "holds the memory of what has touched you most deeply"},
    "Mercury": {"Mars": "shows how quickly you think and answer",
                "Jupiter": "shows what you're curious to find out",
                "Saturn": "shows how you think decisions through and reach agreements",
                "Uranus": "shows how you think when an unusual solution is needed",
                "Neptune": "shows how you take in what you hear and read",
                "Pluto": "shows how deeply you get into what interests you"},
    "Venus": {"Mars": "shows what attracts you in other people",
              "Jupiter": "shows what you find pleasant and beautiful",
              "Saturn": "shows how you love and what you value in the people close to you",
              "Uranus": "shows whom and what you choose with your heart",
              "Neptune": "shows how you imagine love and what you find beautiful",
              "Pluto": "shows how you become attached to people and what is precious to you"},
    "Mars": {"Mars": "shows how you act and get what you want",
             "Jupiter": "shows which tasks you take on with zest",
             "Saturn": "shows how you pace your strength for a long task",
             "Uranus": "shows how you act when you need to change course quickly",
             "Neptune": "shows what makes you want to act",
             "Pluto": "shows how you fight for what really matters to you"},
    "Jupiter": {"Mars": "shows where you want to grow",
                "Jupiter": "shows where you easily believe in success",
                "Saturn": "shows which hopes you rely on when you plan the future",
                "Uranus": "shows how you make big plans and how readily you take risks",
                "Neptune": "shows what you believe in and whom you're ready to trust",
                "Pluto": "shows what gives you hope and leads you forward"},
    "Saturn": {"Mars": "shows where you hold back and act with caution",
               "Jupiter": "shows where you're at your most serious and careful",
               "Saturn": "shows which rules your life rests on",
               "Uranus": "shows which order you're used to keeping",
               "Neptune": "shows what you rely on when things are hard",
               "Pluto": "shows what you build over years and are afraid to lose"},
    "Uranus": {"Mars": "shows where you find limits hardest to bear",
               "Jupiter": "shows how you're unlike other people",
               "Saturn": "shows where other people's rules feel too tight",
               "Uranus": "shows where you value freedom most",
               "Neptune": "shows what kind of life you'd like to create your own way",
               "Pluto": "shows what you're ready to rebel against"},
    "Neptune": {"Mars": "shows what inspires you and what takes away your clarity",
                "Jupiter": "shows what you dream about most boldly",
                "Saturn": "shows which dreams you'd like to make real",
                "Uranus": "shows what gives you a sense of wonder and meaning",
                "Neptune": "shows what feeds your imagination",
                "Pluto": "shows which faith supports you in hard times"},
    "Pluto": {"Mars": "shows where you most want to keep everything under control",
              "Jupiter": "shows where it matters to you to have weight and a voice",
              "Saturn": "shows how you say goodbye to what has had its day",
              "Uranus": "shows what has long been ripe for change in you",
              "Neptune": "holds fears and wishes you rarely speak about aloud",
              "Pluto": "shows where you find strength after a crisis"},
    "Ascendant": {"Mars": "shows how you enter a conversation or a new task",
                  "Jupiter": "shows the first impression you make",
                  "Saturn": "shows how people are used to seeing you",
                  "Uranus": "shows how you're used to looking and starting new things",
                  "Neptune": "shows how easily others read your intentions",
                  "Pluto": "shows how you deal with people and protect your space"},
    "Medium_Coeli": {"Mars": "shows which professional heights you aim for",
                     "Jupiter": "shows what you may be valued for at work",
                     "Saturn": "shows which goal you hold on to for years",
                     "Uranus": "shows which professional path you imagine for yourself",
                     "Neptune": "shows in which work you see your calling",
                     "Pluto": "shows what mark you want your work to leave"},
}

# --- «So» + the author's text after the colon ---------------------------------------------------------------------
RESULT = "So {text}"
WHOLE_LEAD = "At the same time, "      # a whole text after the house sentence: «At the same time, Saturn returns…»

# --- where it shows (the scenes are in texts_transits_scenes_en) -------------------------------------------------------
WHERE = ["In your birth chart {point} is in the {h} house, so {lead} {scene}.",
         "In your chart {point} is in the {h} house, so {lead} {scene}.",
         "{Point} stands in the {h} house of your birth chart, so {lead} {scene}."]
WHERE_SAME = "In your birth chart {point} is in the {h} house too, so {lead} {scene}."
WHERE_LEAD = {
    "soft": ["this support helps most", "it's easiest to make use of it", "this support is easiest to notice"],
    "conj": ["it shows most", "it's felt most strongly", "it shows first of all"],
    "hard": ["this tension is felt most", "this tension is easiest to notice", "it's worth being most careful"],
}

# --- waves: the sentence about the cause -------------------------------------------------------------------------------
ASPECT_EXACT = {"conjunction": "an exact conjunction", "sextile": "an exact sextile", "square": "an exact square",
                "trine": "an exact trine", "opposition": "an exact opposition"}
TIMES = {2: "twice", 3: "three times"}
TIMES_OPEN = "more than once"      # the start or end of the period lies outside the calculation
WAVES = {"hard": "the tension comes in waves", "soft": "the support comes in waves",
         "conj": "the theme comes back in waves"}
REASON_EXACT = "Because of retrograde motion {planet} makes {aspect} {times}, so {waves}."
REASON_NEAR = "Because of retrograde motion {planet} comes close to the exact aspect more than once, so {waves}."

# What you might notice around the first date: THEME[planet][nature].
THEME = {
    "Mars": {"hard": "irritation or haste", "soft": "a surge of resolve", "conj": "a surge of energy"},
    "Jupiter": {"hard": "a wish to take on too much", "soft": "a lucky chance", "conj": "a new opportunity"},
    "Saturn": {"hard": "limits or delays", "soft": "a chance for an important conversation or a reliable agreement",
               "conj": "a new responsibility"},
    "Uranus": {"hard": "a wish for sharp changes", "soft": "a fresh idea", "conj": "a sudden wish to live differently"},
    "Neptune": {"hard": "doubts or confusion", "soft": "a wave of inspiration", "conj": "unusual sensitivity"},
    "Pluto": {"hard": "pressure or a struggle for influence", "soft": "the strength to change something important",
              "conj": "the first signs of deep change"},
}
# Waves in order (first, again — in the middle, last) and in time (past / future from the chosen date).
STAGE = {
    "hard": {
        "first": {"past": ["Around {d} you may have noticed {theme}.",
                           "Around {d} a situation may have come up that brought {theme}."],
                  "future": ["Around {d} you may notice {theme}.",
                             "Around {d} a situation may come up that brings {theme}."]},
        "again": {"past": ["Around {d} a familiar situation may have repeated itself and shown what exactly gets to "
                           "you.",
                           "Around {d} you may have run into the same thing again and seen it differently."],
                  "future": ["Around {d} a familiar situation may repeat itself, and then it will be easier to see "
                             "what exactly gets to you.",
                             "Around {d} you may run into the same thing again, and it's a chance to see the situation "
                             "differently."]},
        "last": {"past": ["Around {d} there was a chance to decide what to do differently. If it didn't work out then, "
                          "you can still come back to it calmly, without rushing.",
                          "Around {d} it may have become clear what you're ready to put up with and what you're not. "
                          "You can keep relying on that decision."],
                 "future": ["Around {d} there will be a chance to decide what to do differently: what to accept and "
                            "where to say “no.”",
                            "Around {d} it may become clear what you're ready to put up with and what you're not.",
                            "Around {d} you'll already know what to expect, so it will be easier to react more "
                            "calmly."]},
    },
    "soft": {
        "first": {"past": ["Around {d} you may have noticed {theme}.", "Around {d} life may have brought {theme}."],
                  "future": ["Around {d} you may notice {theme}.", "Around {d} life may bring {theme}."]},
        "again": {"past": ["Around {d} you could come back to it and see what really suits you.",
                           "Around {d} another chance may have come up, including for what didn't work the first "
                           "time."],
                  "future": ["Around {d} you'll be able to come back to it and see what really suits you.",
                             "Around {d} another chance may come up, including for what didn't work the first time."]},
        "last": {"past": ["Around {d} there was a chance to secure what suits you or change uncomfortable conditions. "
                          "It's worth keeping what worked.",
                          "Around {d} you could bring what you started to a result. If something was left unfinished, "
                          "come back to it while the experience is fresh."],
                 "future": ["Around {d} you'll be able to come back to it: confirm what suits you or change "
                            "uncomfortable conditions.",
                            "Around {d} it will be a good moment to bring what you started to a result or fix what "
                            "didn't work at first.",
                            "Around {d} it will become clear which of the things you started have taken root, and it "
                            "will be easier to make them part of your life."]},
    },
    "conj": {
        "first": {"past": ["Around {d} you may have noticed {theme}."],
                  "future": ["Around {d} you may notice {theme}.", "Around {d} life may bring {theme}."]},
        "again": {"past": ["Around {d} it may have come back and shown what is really changing and what was only a "
                           "first impression."],
                  "future": ["Around {d} it may come back and show what is really changing and what was only a first "
                             "impression."]},
        "last": {"past": ["Around {d} it may have become clear which of the new things are really yours. Those are the "
                          "ones to develop further.",
                          "Around {d} there was a chance to decide on your next step. If you haven't taken it yet, "
                          "start with a small one."],
                 "future": ["Around {d} it will become clear which of the new things are really yours and how to live "
                            "with them.",
                            "Around {d} there will be a chance to decide on your next step."]},
    },
}

# The last wave, when the planet only comes close: first the fact, then what it means for you.
NEAR_FACT = {"past": "Around {d} {planet} came close once more, although the {aspect} wasn't exact.",
             "future": "Around {d} {planet} will come close once more, although the {aspect} won't be exact."}
ASPECT_NO = {"conjunction": "conjunction", "sextile": "sextile", "square": "square", "trine": "trine",
             "opposition": "opposition"}
NEAR_MEANS = {
    "hard": {
        "past": ["In practice, a familiar situation may have reminded you of itself, usually more gently. If you "
                 "reacted more calmly than before, the new way is already working.",
                 "In practice, it was more of a test: whether you can act differently from before. If not, nothing is "
                 "lost, because now you can see what still needs changing."],
        "future": ["In practice, a familiar situation may remind you of itself, usually more gently. For example, "
                   "{example}",
                   "In practice, it's more of a test than a new challenge: a similar situation may come up, and you'll "
                   "see whether what you've already changed helps."]},
    "soft": {
        "past": ["In practice, a familiar chance may have come round again, though less brightly. If you didn't take "
                 "it, you can still carry on what you started with your own effort."],
        "future": ["In practice, a familiar chance may come round again, though less brightly. If you've been putting "
                   "something off, it's a good moment to take one more step rather than wait for the perfect time.",
                   "In practice, the support will be quieter, so it's easier to notice if you take a step yourself: "
                   "write to someone, ask, or go back to something unfinished."]},
    "conj": {
        "past": ["In practice, the theme may have come back briefly. If it still worries you, there's something there "
                 "to change or finish."],
        "future": ["In practice, the theme may come back briefly. It's a good chance to finish what you started or "
                   "decide to move on without it.",
                   "In practice, you'll be able to see how much you've changed since the first time and decide what "
                   "still needs doing."]},
}
# An example for the tense last wave — its own for each planet.
NEAR_EXAMPLE = {
    "Mars": ("you may again want to answer sharply or do everything in a rush. If you can already take a pause, it "
             "will help this time too, and if not, it's a chance to try."),
    "Jupiter": ("you may again want to agree to more than you can manage. If you've already learned to count your "
                "time, choosing will be easy, and if not, start with one “no.”"),
    "Saturn": ("some task may be delayed again, or your duties may pile up. If you've already shared out the load, it "
               "will pass more calmly, and if not, you'll see what to hand over or postpone."),
    "Uranus": ("you may again want to change everything abruptly, or a plan may fall through. If you've already given "
               "yourself more freedom, it will bother you less, and if not, start with one small change."),
    "Neptune": ("doubts may come back, or clarity may be lacking. If you're already used to checking facts, rely on "
                "them, and if not, don't hurry to decide and ask for more details."),
    "Pluto": ("someone may test a boundary you've set. If you've already learned to say “no” calmly, just stick to your "
              "decision. If it's still hard, you'll have a chance to agree differently."),
}

# One closest point, and it has already passed: the influence is fading.
FADING = {
    "hard": ["{planet} came closest on {d}, so the tension is now gradually easing. In practice, it's now easier to "
             "take a sober second look at what seemed urgent then and decide what really needs changing.",
             "{planet} came closest on {d}, so the tension is now gradually easing. In practice, it's now easier to "
             "calmly return to a conversation or decision you didn't have the strength for then."],
    "soft": ["{planet} came closest on {d}, so this support is now gradually fading. In practice, it's better to finish "
             "what you started then fairly soon, while it still comes easily.",
             "{planet} came closest on {d}, so this support is now gradually fading. In practice, the good changes won't "
             "disappear, but from now on you'll need to keep them going with your own actions."],
    "conj": ["{planet} came closest on {d}, so the influence is now gradually fading. In practice, you can now calmly "
             "assess what has changed and choose what to keep in your life.",
             "{planet} came closest on {d}, so the influence is now gradually fading. In practice, the first impressions "
             "have settled, and it's clearer which of the new things you really need."],
}

# A repeat of the same pair: the date of the previous wave; tense relative to the chosen date.
REPEAT = {"past": "The previous wave like this was around {d}. ", "future": "The previous wave like this comes around {d}. "}
REPEAT_MEANS = {
    "hard": {
        "past": ["If something was left unresolved then, this time you already know what to expect and can act more "
                 "calmly.",
                 "Remember what helped then and what only added tension: that experience will be useful now too.",
                 "If the same argument comes back, try answering differently from last time."],
        "future": ["Notice then what gets to you most: this time it will be easier to prepare.",
                   "Write down then what helped and what only added tension: this time the note will come in handy.",
                   "If something is left unresolved then, this time you'll be able to return to it more calmly."]},
    "soft": {
        "past": ["If something worked then, this time you can take the next step, and if not, try again.",
                 "Remember what came easily then: that's most likely where to use the support again.",
                 "If you hesitated then and missed the chance, you can come back to it now."],
        "future": ["If you start something then, this time you'll be able to carry it on, and if you don't manage, "
                   "you'll have another chance.",
                   "Notice then what comes easily: this time you'll be able to do the same more boldly.",
                   "Then you can try a little, and this time develop what you liked."]},
    "conj": {
        "past": ["If you started something new then, this time you can take the next step. For example, develop what "
                 "worked or change what didn't.",
                 "Compare what has changed since then: it makes it easier to see where to put your strength now."],
        "future": ["If you start something new then, this time you'll be able to take the next step. For example, "
                   "develop what worked or change what didn't.",
                   "Then is a good time to start, and this time to look at what came of it and decide what to do "
                   "next."]},
}

# When there are no waves and no repeat: what it means in daily life. Not a tip (tips are a separate block).
PRACTICE_MAX = 2       # no more often within one transits reading; after that the item ends with the author's text
PRACTICE = {
    "Mars": {
        "soft": ["In practice, what usually needs a run-up is easier to simply go and do right now.",
                 "In practice, it may be an ordinary day when you finally have the courage to take the first step.",
                 "In practice, you may notice that you hesitate less before you start something."],
        "conj": ["In practice, your energy builds quickly, and it needs a clear task, or it will go into fuss.",
                 "In practice, you may find it hard to sit still until you get down to something.",
                 "In practice, you move from thought to action faster than usual."],
        "hard": ["In practice, small things may irritate you that on another day you wouldn't notice.",
                 "In practice, it may seem that everyone around is too slow or getting in your way on purpose, although "
                 "often it's just your tiredness.",
                 "In practice, an argument may flare up over a trifle, although the real cause lies elsewhere."],
    },
    "Jupiter": {
        "soft": ["In practice, these may be simple things: timely advice, a good acquaintance or an easy yes to your "
                 "request.",
                 "In practice, luck comes more often when you ask about something or approach someone yourself.",
                 "In practice, you may notice that people agree to help you more readily."],
        "conj": ["In practice, there are more options than usual, and the main thing is to choose the ones that are "
                 "really yours.",
                 "In practice, it may be an invitation or an idea after which your usual plans seem too small.",
                 "In practice, you may want more than has seemed possible so far."],
        "hard": ["In practice, it's easy to say “yes” to everything at once and then find you're short of time and "
                 "strength.",
                 "In practice, a perfectly good idea may turn out more expensive or longer than it first seemed.",
                 "In practice, it may be hard to stop in time: with purchases, promises or the number of tasks."],
    },
    "Saturn": {
        "soft": ["In practice, it's better to take small steps, but regularly: they're what will give a result you can "
                 "rely on later.",
                 "In practice, it's easier to stick to a plan, and what you do now won't have to be redone.",
                 "In practice, you may notice that a complicated task has become simply a sequence of clear steps."],
        "conj": ["In practice, your duties may grow, but it becomes clear which of them are really worth your strength.",
                 "In practice, the result comes slowly, but what you do carefully will last a long time.",
                 "In practice, you may need to give up the unnecessary in order to see the main thing through."],
        "hard": ["In practice, a familiar task may take longer than you planned. It doesn't mean you're doing "
                 "something wrong.",
                 "In practice, it may seem that nobody supports you, although often people simply don't know you need "
                 "help.",
                 "In practice, the weak spots in your plans become visible, and it's better to fix them now than "
                 "later."],
    },
    "Uranus": {
        "soft": ["In practice, a new solution may turn up where you've done everything the same way for years.",
                 "In practice, a change you were afraid of may turn out simpler than it seemed.",
                 "In practice, you may come across a person or an idea that suggests another way to live your usual "
                 "life."],
        "conj": ["In practice, what suited you for years may suddenly feel too tight.",
                 "In practice, plans may change faster than you can get used to them.",
                 "In practice, you may be drawn to something you never expected of yourself."],
        "hard": ["In practice, you may want to drop everything at once, although in fact one thing needs changing.",
                 "In practice, plans may fall through at the last minute, so a backup option will save your peace of "
                 "mind.",
                 "In practice, rules that used to seem ordinary may irritate you."],
    },
    "Neptune": {
        "soft": ["In practice, a good idea may come during a walk, music or sleep rather than at your desk.",
                 "In practice, you may understand people better, even when they don't say everything.",
                 "In practice, it may be easier to rest your soul and see beauty in an ordinary day."],
        "conj": ["In practice, the line between what you want and what's real gets thinner, so it helps to check "
                 "feelings against facts.",
                 "In practice, you may soak up other people's moods more, so you need more quiet.",
                 "In practice, you may be more inspired by things with no visible use: music, art, prayer."],
        "hard": ["In practice, clarity may be lacking even when you try: sometimes the answer simply isn't ripe yet.",
                 "In practice, you may hear a promise where the other person meant only “maybe.”",
                 "In practice, you may get tired faster than usual, and that's a sign to rest more often."],
    },
    "Pluto": {
        "soft": ["In practice, something you were afraid to take on for years may turn out to be quite manageable.",
                 "In practice, you may speak more calmly and briefly, and people will listen to you more.",
                 "In practice, it may become easier to say goodbye to what has long drained your strength."],
        "conj": ["In practice, it may no longer be possible to return to the old way of living, and the new one takes "
                 "shape gradually.",
                 "In practice, you may see what you hold on to only out of fear.",
                 "In practice, changes may go slowly, but they touch what has stayed unchanged for a long time."],
        "hard": ["In practice, it may seem that you either have to win or give up, although there's often a third "
                 "way.",
                 "In practice, the harder you try to control everything, the faster you get tired.",
                 "In practice, you may need to let go of what no longer works, even if you're used to it."],
    },
}

FRAGMENT_TABLES = ("HOUSE_PASS_TEXT", "LINK_START", "LINK", "LINK_AGAIN", "NATAL", "WHICH", "OWNER", "FACET",
                   "WHERE_LEAD", "ASPECT_EXACT", "ASPECT_NO", "TIMES", "TIMES_OPEN", "WAVES", "THEME", "NEAR_EXAMPLE",
                   "WHOLE_LEAD")
