"""Transits in English (22.12.2026): the same planets, periods and structure as texts_transits, written in English in
the practical voice. en_transits.py builds the reading from transits.py's data with these texts.

TRANSIT_TEXT[planet][point][nature] — the author's text of each transit. Its first sentence has the form «Saturn
tests your Sun: <a full clause>», so en_transits can turn the part after the colon into a conclusion («So <clause>»)
once the house and the link to the chart point have been explained. Texts whose first sentence has no colon (the
returns and cycle checkpoints) are shown whole. Mars comes from texts_month_en.MARS_TEXT, written for «Your month».
"""
import texts_month_en as TME

TRANSITS_TITLE = "Transits: your birth chart and the sky"
TRANSITS_SUMMARY = ("Transits are where the planets are on the chosen date compared with your birth chart. They don't "
                    "decide events; they describe the weather of a period: which themes come to the fore, what comes "
                    "more easily right now and what takes more effort. Mars, Jupiter, Saturn, Uranus, Neptune and "
                    "Pluto are included — the planets whose transits last from a few days to several months.")

TODAY_TITLE = "The sky on the chosen date"
TODAY_INTRO = ("Aspects in effect on this date: a planet in the sky is within 3° of an exact angle to a point of your "
               "chart. “Applying” means the aspect is still gaining strength; “separating” means it's already "
               "fading.")
TODAY_NONE = ("On this date none of the slow planets makes an aspect to your chart. It's a calmer period, when you "
              "can live at your own pace.")

HOUSES_NOW_TITLE = "Where the slow planets are now"
HOUSES_NOW_INTRO = ("Each planet in the sky is moving through one of the houses of your chart and lights up its theme. "
                    "The slower the planet, the longer this lasts: Jupiter about a year, Saturn two to three years, "
                    "Uranus, Neptune and Pluto many years.")
HOUSE_NOW_TITLE = "{planet} {loc}{retro} — your {h} house"
RETRO_MARK = " (retrograde)"

YEAR_TITLE = "The next 12 months: the slow planets"
YEAR_INTRO = ("Transits of the distant planets to your chart — to its planets and to the Ascendant and MC. These are "
              "periods lasting weeks and months. For each one you'll see when it's in effect and when the aspect is "
              "exact. If a planet makes a loop because of retrograde motion, there can be several exact dates. Each "
              "transit is felt most strongly in the weeks around the exact date: the theme builds up to it and "
              "gradually eases afterwards, and you can take stock of what has changed.")
YEAR_NONE = "Over the next 12 months the distant planets make no aspects to your chart."
MARS_TITLE = "The next 12 months: Mars"
MARS_INTRO = ("Mars moves fast, so its transits last from a few days to a few weeks. They're short waves of energy: "
              "it helps to know when you have more strength and drive, and when it's better to be patient. Each one "
              "is felt most strongly in the days around the exact date.")
MARS_NONE = "Over the next 12 months Mars makes no aspects to your chart."
TIMELINE_NOTE = ("Each bar shows when a transit is in effect, and a dot marks the day of the exact aspect. The dashed "
                 "line is the chosen date. Hover over a bar to see the exact dates, and click it to read the text "
                 "for that transit.")
TIMELINE_SLOW_TAB, TIMELINE_MARS_TAB = "The year on a chart", "The chart for Mars"
CHART_TAB = "Chart"
YEAR_GRAPH = "The year on a chart"

MOTION = {"Applying": "applying", "Separating": "separating", "Static": "exact", "Fixed": "exact"}
NOW_ORB = "Orb now {orb}°"
NOW_MOTION = ", the aspect is {motion}."
NEAR_EXACT = "comes closest on"

# Period lines: «In effect from … to …. Exact on ….»
PERIOD_BOTH = "In effect from {a} to {b}."
PERIOD_END = "In effect for over a year already, until {b}."
PERIOD_START = "In effect from {a} and for over a year after the chosen date."
ALL_PERIOD = "It began before the chosen date and will last for over a year after it."
PERIOD_EXACT = " Exact on {dates}."
PERIOD_NEAR = " Comes closest on {d} (within {orb}°)."

STEP_MAIN = "Main thing"
STEP_NEAR = "Around {dates}"
SEE_TODAY = "The interpretation and tips are under “The sky on the chosen date”."
SEE_TODAY_LINK = "“The sky on the chosen date”"

GLANCE_NOW = "In effect on the chosen date"
GLANCE_NEXT = "Next exact aspect"
GLANCE_SLOW = "Slow planets over 12 months"
COUNT = {"transit": ("transit", "transits"), "period": ("period", "periods")}

# --- the planet moves through your house: TRANSIT_HOUSE[planet][house] («Where the slow planets are now») -------
TRANSIT_HOUSE = {
    "Mars": {
        1: ("You have more energy and drive than usual right now: you want to act, start things and make yourself "
            "known. It's a good time for sport and bold steps; just notice when drive turns into sharpness."),
        2: ("Your strength goes into earning and material matters right now: you want to earn more and manage your "
            "own resources. It helps to weigh your spending, because impulse buys are possible too."),
        3: ("Your thoughts and words are quicker and sharper right now: lots of conversations, messages, trips and "
            "errands close to home. It's good for negotiating and learning; in arguments, watch your tone."),
        4: ("Your energy turns towards home right now: repairs, setting things up, a move or busy family matters. "
            "Tension with the people close to you is possible, so doing something physical together helps more than "
            "having it out."),
        5: ("You want to play, create and love right now: more passion, more zest and a stronger wish to enjoy life. "
            "It's a good time for hobbies, sport and romance; take risks with your head."),
        6: ("Your strength goes into work and daily tasks right now: you can get a lot done if you don't overload "
            "yourself. It helps to add movement to your routine and not ignore signs of tiredness."),
        7: ("Relationships and partnerships are livelier right now: more passion, more initiative on both sides, but "
            "also more risk of arguments. An honest, direct talk helps turn tension into acting together."),
        8: ("Your energy goes deep right now: intimacy, shared money and trust come to the fore. It's a good time to "
            "deal with debts or joint matters and to look honestly at what drives you."),
        9: ("You want to go further and wider right now: travel, study, bold ideas and standing up for what you "
            "believe. It helps to leave room for other people's views too."),
        10: ("Your energy turns to your career and goals right now: plenty of ambition, initiative and the wish to "
             "achieve. It's a good time for decisive professional steps; be more diplomatic with the people in "
             "charge."),
        11: ("Your strength goes into shared projects, friends and plans for the future right now: you want to act "
             "together with like-minded people. It helps not to take everything on yourself but to share out the "
             "roles."),
        12: ("Your energy is quieter right now and turned inward: less strength for the outside world, more need for "
             "rest. It's a good time for gentle movement, finishing things off and work that doesn't show at once."),
    },
    "Jupiter": {
        1: ("This year brings more faith in yourself and more optimism: you want to grow, try new things and be more "
            "visible. Opportunities come more easily, and a sense of measure keeps you from scattering them."),
        2: ("This period favours money and your sense of your own worth: new sources of income and resources appear. "
            "Invest in what really matters, and don't mistake generosity for extravagance."),
        3: ("This period widens your circle and your knowledge: new courses, books, trips and useful acquaintances "
            "close by. It's a good time to learn, write and share ideas."),
        4: ("This period brings space and warmth to your home and family: a better home, a move to a better place or "
            "a new family member are possible. Your inner sense of safety grows too."),
        5: ("This period is generous with joy, creativity and love: more pleasure, inspiration and lightness. It's a "
            "good time for romance, creative projects and time with children."),
        6: ("This period improves your work and daily rhythm: new duties, useful habits and more satisfaction in what "
            "you do. Watch that too much of a good thing doesn't harm your health."),
        7: ("This period favours relationships and partnerships: good alliances, support from other people and new "
            "acquaintances who widen your world. It's a good time for agreements and joint projects."),
        8: ("This period supports shared resources and depth: profitable joint decisions and support from a partner "
            "or from investments are possible. Inner change comes more gently than usual."),
        9: ("This period widens your horizons: travel, study, new beliefs and the search for meaning come especially "
            "easily. It's a good time to dream big and step beyond your usual limits."),
        10: ("This period supports your career: growth, recognition and new professional opportunities. Your efforts "
             "are more visible, so speak up about your goals more boldly."),
        11: ("This period widens your circle of friends and like-minded people: communities, networks and shared "
             "projects bring support. It's a good time for plans for the future and new acquaintances."),
        12: ("This period is quiet but generous inside: more intuition, compassion and inner peace. It's a good time "
             "for rest, spiritual practice and preparing for a new cycle."),
    },
    "Saturn": {
        1: ("These years ask for maturity and responsibility for yourself: less carelessness, more self-discipline and "
            "clear decisions. You may feel tired, but this is when a sturdier sense of yourself takes shape."),
        2: ("These years teach you to handle money and resources sensibly: it helps to plan, save and build a "
            "financial base. Your sense of your own worth matures too."),
        3: ("These years ask you to take study, words and agreements more seriously: accuracy and follow-through "
            "matter. It's a good time for in-depth learning and responsible conversations."),
        4: ("These years strengthen your foundations: responsibility for your home, family or parents and putting "
            "your living space in order. What you build here will support you for years."),
        5: ("These years teach you to take creativity and love more seriously: joy takes effort, and talent takes "
            "discipline. What passes this test will become truly yours."),
        6: ("These years ask you to bring order to your work, routine and health: steady habits and a sensible load "
            "matter. Looking after your body now is an investment in the future."),
        7: ("These years test relationships and partnerships: honesty, commitment and mature decisions matter. What "
            "comes through this period becomes more reliable."),
        8: ("These years teach responsibility in shared matters: debts, loans, shared money and trust need attention. "
            "Inner work with deep fears gives you a calm strength."),
        9: ("These years ask for depth in your outlook: study becomes more serious, and beliefs become tested ones. "
            "It's a good time for education that has practical value."),
        10: ("These years are a time of serious work on your career: more duties, but also a chance to consolidate "
             "what you've achieved and get the recognition you've earned."),
        11: ("These years teach you to be selective about friends and communities: the connections that have real "
             "value stay. Plans for the future become more realistic and longer-term."),
        12: ("These years are a time of taking stock and finishing things: it helps to let go of what has run its "
             "course and to give more time to rest and inner work. This prepares you for a new cycle."),
    },
    "Uranus": {
        1: ("These years bring a thirst for renewal and freedom: your sense of yourself, your style and your way of "
            "life change. Unexpected turns here are an invitation to be yourself, even if it surprises others."),
        2: ("These years change your attitude to money and values: unexpected income and expenses and new ways of "
            "earning are possible. It helps to have a financial cushion and to stay flexible."),
        3: ("These years refresh the way you think and communicate: new ideas, technology, unexpected acquaintances "
            "and trips. Your thoughts speed up, and you want to learn something unusual."),
        4: ("These years may change the way you live at home: moves, new circumstances in the family or a wish for "
            "more freedom in your own space. It helps to look for stability in yourself, not only in your walls."),
        5: ("These years bring surprises in love and creativity: new passions, original ideas and relationships that "
            "don't fit the usual mould. It's a good time to experiment."),
        6: ("These years change your work and daily rhythm: new ways of working, flexible hours or unexpected changes "
            "in your duties are possible. Your body may ask for unusual approaches to health."),
        7: ("These years bring surprises to relationships: new people, changes in partnership and a need for more "
            "freedom alongside others. Relationships that give each other space grow stronger."),
        8: ("These years bring unexpected changes in shared resources and intimacy: sharp financial turns and sudden "
            "inner insights are possible."),
        9: ("These years refresh your outlook: unexpected travel, new teachings and views that change your picture of "
            "the world. It's a good time to step beyond your usual beliefs."),
        10: ("These years may change your professional path: unexpected opportunities, new directions and a wish to "
             "work in your own way. It helps to leave room for freedom in your career."),
        11: ("These years refresh your circle of friends and communities: new like-minded people, unusual projects and "
             "dreams about the future. Some old connections may naturally fall away."),
        12: ("These years bring quiet inner changes: unexpected insights, new ways of resting and release from old "
             "fears. Much of it changes on the inside first."),
    },
    "Neptune": {
        1: ("These years make you more sensitive and dreamy: you sense people and atmosphere more finely, and your "
            "sense of yourself becomes less sharp. It helps to protect your boundaries and trust your intuition."),
        2: ("These years blur the lines in money matters: check deals carefully and don't rely on promises. At the "
            "same time your values become subtler, and money may come through creative work."),
        3: ("These years add imagination to your thinking and communication: more images, inspiration and intuitive "
            "guesses. It helps to check information, because details slip away easily."),
        4: ("These years wrap your home and family in a delicate atmosphere: more need for solitude and harmony, while "
            "some family questions may stay unresolved. Home becomes a place to recover."),
        5: ("These years inspire creativity and romance: more dreaminess, idealism and inspiration. See people as they "
            "are, and let your imagination out through art."),
        6: ("These years make your body and daily rhythm more sensitive: it helps to pay attention to your routine "
            "and to gentler ways of looking after your health. At work you want more meaning."),
        7: ("These years bring romance and compassion to relationships: deep spiritual closeness is possible, but so "
            "is idealising the other person. It helps to see the person beside you clearly and with love."),
        8: ("These years deepen your sensitivity to closeness and what you share: intuition is stronger, and shared "
            "finances need particular care. It's a good time for psychological work."),
        9: ("These years call you to a spiritual search: inspiration, faith, distant travel and images that inspire. "
            "It helps to combine the dream with your own experience."),
        10: ("These years invite you to look for meaning and inspiration in your work: good for creative and helping "
             "professions. It helps to check your goals from time to time, because they may shift."),
        11: ("These years give friendship and communities an idealistic tinge: you want shared dreams and to serve "
             "something. Choose carefully whom you trust."),
        12: ("These years deepen your inner world: intuition, dreams, meditation and creativity come to the fore. It's "
             "important to give yourself time for quiet and recovery."),
    },
    "Pluto": {
        1: ("These years bring a deep renewal of who you are: the way you see yourself changes, and more inner strength "
            "appears. Old images of yourself gradually fall away."),
        2: ("These years transform your attitude to money and values: deep changes in your finances and a reassessment "
            "of what really matters to you are possible."),
        3: ("These years deepen your thinking: you want to get to the heart of things, and words gain weight. "
            "Important conversations that change how you see things are possible."),
        4: ("These years reach your roots: family stories, your home and your deepest sense of safety change at the "
            "core. What you let go of makes room for new support."),
        5: ("These years make love and creativity more intense: passion, strong attachments and creative work that "
            "changes you. It helps to remember that love doesn't need control."),
        6: ("These years deeply change your work and daily life: old habits fall away, and you pay closer attention to "
            "your health. It's a good time for a thorough renewal of your routine."),
        7: ("These years make relationships deeper and more intense: trust, power and closeness come to the surface. A "
            "partnership may change deeply."),
        8: ("These years deepen everything to do with intimacy, shared resources and inner change. It's a time of deep "
            "change, after which a new strength appears."),
        9: ("These years change your outlook: beliefs are tested, and the search for meaning becomes deep and "
            "personal. Travel and study may become turning points."),
        10: ("These years may deeply change your career and your place in the world: more influence, more "
             "responsibility and a rethinking of your goals. Your strength becomes more visible."),
        11: ("These years transform your circle of friends and communities: deep connections stay, and shared work "
             "may have a big impact. Your dreams about the future change too."),
        12: ("These years deepen your inner work: old fears and hidden things come out so that you can let them go. "
             "It's a slow but deep release."),
    },
}

# --- the author's text of each transit ---------------------------------------------------------------------------
TRANSIT_TEXT = {
    "Mars": TME.MARS_TEXT,
    "Jupiter": {
        "Sun": {
            "conj": ("Jupiter crosses your Sun — one of the most generous transits: your faith in yourself grows, and "
                     "new opportunities and the wish for a fuller life appear. Plan boldly, just don't take on more "
                     "than you can carry out."),
            "soft": ("Jupiter supports your Sun: this is a period of luck, optimism and support. Doors open more "
                     "easily than usual, and it helps to step forward rather than wait."),
            "hard": ("Jupiter rocks your Sun: the wish to grow is strong, but there's a risk of overestimating your "
                     "strength or promising too much. This period gives you a chance to expand if you combine scope "
                     "with realism."),
        },
        "Moon": {
            "conj": ("Jupiter warms your Moon: you feel more open-hearted and warmer inside, and you want comfort, "
                     "family and generosity towards yourself. Changes at home — a move, repairs or a new family "
                     "member — are possible."),
            "soft": ("Jupiter supports your Moon: you're calmer emotionally, and it's easier to trust and receive "
                     "support. It's a good time for household matters and everything that fills you up inside."),
            "hard": ("Jupiter amplifies your Moon beyond measure: feelings may run too high — both joy and anxiety. "
                     "Notice where care turns into excess, and keep a sense of measure in spending and promises."),
        },
        "Ascendant": {
            "conj": ("Jupiter crosses your Ascendant: you're more open, more confident and more attractive to new "
                     "opportunities. This period often brings new acquaintances, travel or a fresh view of yourself."),
            "soft": ("Jupiter supports your Ascendant: it's easier to make contacts and show yourself. People are "
                     "readier to meet you halfway, and it's worth making use of that."),
            "hard": ("Jupiter stretches your Ascendant at a tense angle: you want more than circumstances allow. "
                     "Growth is possible if you keep to your agreements with others and don't scatter yourself."),
        },
        "Medium_Coeli": {
            "conj": ("Jupiter crosses your MC — one of the most favourable periods for career and recognition. A "
                     "promotion, new projects or a visible role are possible; be ready to say “yes.”"),
            "soft": ("Jupiter supports your MC: your professional affairs move upward, and your efforts get noticed. "
                     "It's a good time for plans for the future and new professional connections."),
            "hard": ("Jupiter strains your MC: your ambitions grow, but there's a gap between what you want and what's "
                     "possible. It helps to check plans for realism and not sacrifice home life for quick success."),
        },
        "Mercury": {
            "conj": ("Jupiter crosses your Mercury: your thinking widens, and new ideas and a wish to learn and share "
                     "what you know appear. It's a good time for study, writing and negotiations; just don't take on "
                     "everything at once."),
            "soft": ("Jupiter supports your Mercury: conversations and agreements go well, and learning comes easily. "
                     "These weeks favour trips, writing and new acquaintances."),
            "hard": ("Jupiter rocks your Mercury: you have lots of ideas, but it's easy to scatter yourself or promise "
                     "too much. Read terms carefully and leave time for the details."),
        },
        "Venus": {
            "conj": ("Jupiter meets your Venus — one of the most pleasant transits: life becomes richer in love, joy, "
                     "beauty and generosity. It's a good time for relationships, creativity and nice purchases, as long "
                     "as you keep a sense of measure."),
            "soft": ("Jupiter and your Venus are in harmony: relationships grow warmer, and life seems more generous. "
                     "These weeks suit get-togethers, celebrations and everything that brings pleasure."),
            "hard": ("Jupiter and your Venus are in tension: you want more pleasure than you need, and it's easy to "
                     "overdo spending or expectations. Joy lasts when there's a sense of measure beside it."),
        },
        "Mars": {
            "conj": ("Jupiter boosts your Mars: courage, energy and the wish to act on a big scale appear. It's a good "
                     "time to start big projects; just don't overestimate what your body can do."),
            "soft": ("Jupiter supports your Mars: your efforts pay off generously, and your initiative finds support. "
                     "These weeks are good for sport, travel and bold steps."),
            "hard": ("Jupiter rocks your Mars: haste, too much risk or the urge to prove you're right are possible. "
                     "You have plenty of energy, and it helps to direct it at one goal."),
        },
        "Jupiter": {
            "conj": ("Jupiter returns to its place in your chart — the start of a new twelve-year cycle of growth. "
                     "It's a good time to decide where you want to grow and to plant seeds for the years ahead."),
            "soft": ("Jupiter supports your natal Jupiter: your faith in yourself grows stronger, and opportunities "
                     "come naturally. It's a good time for study, travel and plans that widen your horizon."),
            "hard": ("Jupiter tests your natal Jupiter — a checkpoint in the twelve-year cycle, when you can see which "
                     "plans have grown and which need rethinking. It helps not to scatter yourself and to choose what "
                     "matters most."),
        },
        "Saturn": {
            "conj": ("Jupiter crosses your Saturn: limits loosen, and long-term plans get a chance to grow. It's a good "
                     "time to get moving on something that has been stuck for a long time."),
            "soft": ("Jupiter supports your Saturn: optimism and realism go together, and your plans come out both bold "
                     "and achievable. These weeks favour serious career steps."),
            "hard": ("Jupiter strains your Saturn: the wish to grow runs into duties or limited resources. It helps to "
                     "look for a balance between risk and caution."),
        },
        "Uranus": {
            "conj": ("Jupiter touches your Uranus: unexpected opportunities, sudden ideas and a wish for freedom "
                     "appear. It's a good time for bold changes and new directions, especially ones that have long "
                     "been brewing."),
            "soft": ("Jupiter supports your Uranus: luck comes through what's new, unusual and original. These weeks "
                     "favour experiments, technology and new acquaintances."),
            "hard": ("Jupiter shakes up your Uranus: you want sharp changes, and it's easy to rush. It helps to tell a "
                     "real chance from the temptation to drop everything."),
        },
        "Neptune": {
            "conj": ("Jupiter crosses your Neptune: dreams, compassion, inspiration and spiritual searching grow "
                     "stronger. It's a good time for creativity and helping others; just check whether promises are "
                     "realistic."),
            "soft": ("Jupiter supports your Neptune: intuition and imagination work for you, and generosity comes back "
                     "to you as kindness. These weeks favour art, rest by the water and quiet."),
            "hard": ("Jupiter blurs your Neptune: it's easy to idealise people or plans and miss important details. "
                     "Leave room for dreams, but make decisions based on facts."),
        },
        "Pluto": {
            "conj": ("Jupiter touches your Pluto: strength, ambition and a wish for deep change appear. It's a good "
                     "time for big goals and work with resources; remember to use power ethically."),
            "soft": ("Jupiter supports your Pluto: your inner strength grows, and you can change something essential "
                     "in your life. These weeks favour deep work on yourself and financial decisions."),
            "hard": ("Jupiter strains your Pluto: your ambitions grow, and competition for influence or too much "
                     "pressure are possible. It helps not to try to control everything and to choose honest ways."),
        },
    },
    "Saturn": {
        "Sun": {
            "conj": ("Saturn crosses your Sun — a period of taking stock and growing up: responsibility increases, and "
                     "whatever was built on weak foundations becomes more visible. It's a time to lay groundwork for "
                     "years ahead; you may have less energy, so protect your rhythm and your rest."),
            "soft": ("Saturn supports your Sun: your efforts give lasting results, and your decisions come out mature. "
                     "It's a good time for long-term plans, study and anything that needs staying power."),
            "hard": ("Saturn tests your Sun: obstacles, tiredness or a feeling that everything takes more effort are "
                     "possible. This period tests what you're building and helps you drop what's unnecessary; "
                     "patience is your best resource here."),
        },
        "Moon": {
            "conj": ("Saturn crosses your Moon: your feelings become more reserved, and you may need solitude or feel "
                     "more responsible for the people close to you. It helps to look after your emotional support and "
                     "not carry everything alone."),
            "soft": ("Saturn supports your Moon: you're steadier emotionally, and it's easier to put your home and "
                     "family matters in order. It's a good time for decisions that give a sense of security."),
            "hard": ("Saturn presses on your Moon: sadness, tiredness or a feeling of not having enough support are "
                     "possible. This period teaches you to take care of yourself as seriously as your duties, and to "
                     "ask for help when you need it."),
        },
        "Ascendant": {
            "conj": ("Saturn crosses your Ascendant: you're more serious and focused, and you may feel the weight of "
                     "new duties. It's a time to rethink how you present yourself and become more yourself — more "
                     "mature and more honest."),
            "soft": ("Saturn supports your Ascendant: it's easier to bring in discipline and useful habits. You come "
                     "across as a reliable person, and that opens serious opportunities."),
            "hard": ("Saturn tests your Ascendant: limits, pressure in relationships or a feeling that too much is "
                     "expected of you are possible. It helps to set clear boundaries and not take on what isn't "
                     "yours."),
        },
        "Medium_Coeli": {
            "conj": ("Saturn crosses your MC — the peak of a long career cycle: recognition comes for what you've been "
                     "building, or it becomes clear that it's time to change direction. Responsibility grows, and it "
                     "can support you for the years ahead."),
            "soft": ("Saturn supports your MC: your professional efforts give lasting results, and your reputation "
                     "grows stronger. It's a good time for serious career decisions and long projects."),
            "hard": ("Saturn strains your MC: work may demand more than you want to give, or a conflict between career "
                     "and home arises. This period helps you understand which duties are really yours."),
        },
        "Mercury": {
            "conj": ("Saturn crosses your Mercury: your thinking becomes more serious and focused, and your words carry "
                     "more weight. It's a good time for study, paperwork and well-considered decisions; doubts are "
                     "possible too, so don't be too hard on yourself."),
            "soft": ("Saturn supports your Mercury: it's easy to concentrate, plan and see things through. These weeks "
                     "favour contracts, study and putting your thoughts in order."),
            "hard": ("Saturn presses on your Mercury: delays, pessimistic thoughts or difficult conversations are "
                     "possible. It helps not to jump to conclusions and to write agreements down."),
        },
        "Venus": {
            "conj": ("Saturn meets your Venus: relationships are tested for maturity and genuineness. What's strong "
                     "becomes stronger, and what was held together by habit may fall away; it's a time to value depth "
                     "over ease."),
            "soft": ("Saturn and your Venus are in harmony: relationships become steadier, and feelings more mature. "
                     "It's a good time for serious agreements in a relationship and sensible financial decisions."),
            "hard": ("Saturn and your Venus are in tension: a chill in relationships, loneliness or fewer pleasures "
                     "are possible. This period helps you understand what you really value and to be kind to "
                     "yourself."),
        },
        "Mars": {
            "conj": ("Saturn crosses your Mars: you need to pace your energy and plan your actions. It's a time of "
                     "endurance and discipline; haste may wear you out, while patient work gives solid results."),
            "soft": ("Saturn supports your Mars: strength combines with staying power, and long, demanding work goes "
                     "well. These weeks favour training and tasks that need a methodical approach."),
            "hard": ("Saturn presses on your Mars: obstacles, a feeling that your efforts bring no results or "
                     "irritation with limits are possible. Look after your body, don't force things and look for ways "
                     "round."),
        },
        "Jupiter": {
            "conj": ("Saturn crosses your Jupiter: your beliefs and plans are tested against reality. It's a good time "
                     "to pick out the opportunities that are really worth the effort and build them patiently."),
            "soft": ("Saturn supports your Jupiter: growth becomes stable, and plans become achievable. These weeks "
                     "favour long projects, education and career steps."),
            "hard": ("Saturn strains your Jupiter: you may have to cut back plans or rethink your beliefs. This period "
                     "teaches you to tell a dream from a real opportunity."),
        },
        "Saturn": {
            "conj": ("Saturn returns to its place in your chart — an important milestone of growing up that comes "
                     "around the ages of 29, 58 and 87. It's a time to take stock, take responsibility for your life "
                     "and lay the foundation for the next stage."),
            "soft": ("Saturn supports your natal Saturn: the efforts of past years give lasting results. It's a good "
                     "time for mature decisions and long-term plans."),
            "hard": ("Saturn tests your natal Saturn — a checkpoint in the cycle, when you can see which parts of what "
                     "you've built are holding and which need repair. It helps to review your commitments and keep the "
                     "ones that are really yours."),
        },
        "Uranus": {
            "conj": ("Saturn crosses your Uranus: the wish for freedom meets the need for structure. This period helps "
                     "you give new ideas a lasting form, as long as you don't rush."),
            "soft": ("Saturn supports your Uranus: you can bring in changes gradually and reliably. It's a good time "
                     "for reforms in your life that are long overdue."),
            "hard": ("Saturn presses on your Uranus: you may feel that the old holds you back and the new won't let you "
                     "in. It helps to look for a compromise between security and freedom rather than choosing only "
                     "one."),
        },
        "Neptune": {
            "conj": ("Saturn crosses your Neptune: dreams are tested against reality, and illusions may fade. It's a "
                     "time to give inspiration a concrete form and let go of what was only a fantasy."),
            "soft": ("Saturn supports your Neptune: you can turn a dream into a plan and intuition into practical "
                     "action. It's a good time for creative and spiritual work that needs discipline."),
            "hard": ("Saturn tests your Neptune: disappointment, tiredness or doubts about meaning are possible. It "
                     "helps to look after yourself gently and not demand clarity from yourself at once."),
        },
        "Pluto": {
            "conj": ("Saturn crosses your Pluto: deep changes call for endurance and responsibility. It's a time of "
                     "serious inner work that gives lasting strength."),
            "soft": ("Saturn supports your Pluto: you have the strength for long, deep transformations. It's a good "
                     "time for decisions that change your life for years."),
            "hard": ("Saturn presses on your Pluto: pressure from circumstances, struggles for control or difficult "
                     "endings are possible. This period teaches you to let go of what no longer holds and not to cling "
                     "to power."),
        },
    },
    "Uranus": {
        "Sun": {
            "conj": ("Uranus crosses your Sun — a rare transit of awakening: a strong wish for freedom, change and "
                     "being yourself without compromise appears. Unexpected events may open new paths; just don't tear "
                     "everything down at once for the sake of novelty."),
            "soft": ("Uranus supports your Sun: changes come naturally and inspire you. It's a good time to try "
                     "something new, refresh your way of life or discover unexpected talents."),
            "hard": ("Uranus shakes up your Sun: sudden changes of plan, restlessness and a wish to break out of the "
                     "frame are possible. This period loosens what's outdated, and it helps to tell a real need for "
                     "freedom from running away."),
        },
        "Moon": {
            "conj": ("Uranus crosses your Moon: your feelings become changeable, and unexpected changes at home or in "
                     "the family are possible. You need emotional freedom; give yourself space and don't be afraid of "
                     "the new."),
            "soft": ("Uranus supports your Moon: it's easier to let go of old emotional habits and try a different "
                     "rhythm of life. Changes at home or in daily life during this period will most likely refresh "
                     "you."),
            "hard": ("Uranus shakes up your Moon: nervousness, mood swings and unexpected events in the family are "
                     "possible. Flexibility, steady rituals and accepting that not everything can be controlled help."),
        },
        "Ascendant": {
            "conj": ("Uranus crosses your Ascendant: you're drawn to change your image, your surroundings or your very "
                     "way of living. People may notice something new in you; live this period as an experiment, not "
                     "an escape."),
            "soft": ("Uranus supports your Ascendant: it's easy to try new things and meet unusual people. Your "
                     "originality is attractive right now."),
            "hard": ("Uranus shakes up your Ascendant: unexpected turns in relationships or a sudden wish to change "
                     "everything are possible. It helps not to act rashly and to leave time to test your decisions."),
        },
        "Medium_Coeli": {
            "conj": ("Uranus crosses your MC: your career may change sharply — a new direction, an unexpected offer or "
                     "a wish to work in your own way. Use this period to find work that gives you more freedom."),
            "soft": ("Uranus supports your MC: new ideas, technology or unusual opportunities appear at work. Your "
                     "originality becomes a professional advantage."),
            "hard": ("Uranus shakes up your MC: sudden changes at work or in your plans, or a clash with rules or the "
                     "people in charge, are possible. It helps to have a backup plan and look for the freedom these "
                     "changes really offer."),
        },
        "Mercury": {
            "conj": ("Uranus crosses your Mercury: your thoughts become faster and more original, and unexpected ideas "
                     "and an interest in the new appear. It's a good time to learn technology and change your usual "
                     "way of thinking."),
            "soft": ("Uranus supports your Mercury: insights come easily, and conversations with unusual people "
                     "inspire you. These months favour new knowledge and creative solutions."),
            "hard": ("Uranus shakes up your Mercury: nervous strain, scattered attention and unexpected news are "
                     "possible. Give your mind a rest and don't make decisions in a hurry."),
        },
        "Venus": {
            "conj": ("Uranus meets your Venus: a wish for novelty and freedom appears in your relationships and tastes. "
                     "Unexpected acquaintances or changes in a relationship are possible; make room for the new without "
                     "destroying what's valuable."),
            "soft": ("Uranus and your Venus are in harmony: relationships feel fresher, and your taste for beauty is "
                     "renewed. These months favour new acquaintances and creative experiments."),
            "hard": ("Uranus and your Venus are in tension: sudden changes in relationships, a need for space or "
                     "unplanned expenses are possible. It helps to talk honestly about your needs and not act rashly."),
        },
        "Mars": {
            "conj": ("Uranus touches your Mars: your energy becomes abrupt, and urges for freedom and unexpected "
                     "actions appear. It's a good time for bold beginnings; take more care with risk and speed."),
            "soft": ("Uranus supports your Mars: it's easy to act in new ways and break outdated habits. These months "
                     "favour a new sport, new projects and decisive changes."),
            "hard": ("Uranus shakes up your Mars: impulsiveness, impatience and sudden conflicts are possible. Physical "
                     "exercise and a pause before abrupt steps help."),
        },
        "Jupiter": {
            "conj": ("Uranus touches your Jupiter: unexpected opportunities, sudden rises and a wish to widen your "
                     "freedom appear. It's a good time for bold changes in your outlook, study or travel."),
            "soft": ("Uranus supports your Jupiter: luck comes from where you didn't expect it. These months favour new "
                     "directions and unusual chances."),
            "hard": ("Uranus rocks your Jupiter: sudden changes of plan and the temptation to risk everything are "
                     "possible. Check how solid a chance is before you jump."),
        },
        "Saturn": {
            "conj": ("Uranus crosses your Saturn: old structures and rules are shaken, and something needs renewing. "
                     "This period helps you free yourself from what has become too tight while keeping the "
                     "foundation."),
            "soft": ("Uranus supports your Saturn: you can bring in changes sensibly and without destruction. It's a "
                     "good time to refresh your work, routine or long-term plans."),
            "hard": ("Uranus shakes up your Saturn: unexpected changes in your duties, at work or in your usual way of "
                     "life are possible. It helps to stay flexible and look for what in the new can become support."),
        },
        "Uranus": {
            "conj": ("Uranus returns to its place in your chart — this happens around the age of 84 and completes a "
                     "great cycle of freedom and individuality. It's a time to look back on the road you've travelled "
                     "and allow yourself one more bold step."),
            "soft": ("Uranus supports your natal Uranus: changes feel natural, and it's easy to refresh your life. It's "
                     "a good time for bold ideas and fresh decisions."),
            "hard": ("Uranus tests your natal Uranus — a milestone of the cycle (squares around 21 and 63, the "
                     "opposition around 42), when you strongly want change and freedom. This period helps you "
                     "understand what you really want and change what has become foreign to you."),
        },
        "Neptune": {
            "conj": ("Uranus touches your Neptune: dreams and spiritual searching suddenly come alive, and insights and "
                     "new ideals are possible. It's a good time for creativity and a change of outlook."),
            "soft": ("Uranus supports your Neptune: intuition and imagination unexpectedly sharpen. These months "
                     "favour creative and spiritual discoveries."),
            "hard": ("Uranus shakes up your Neptune: anxiety, disappointment in ideals or confused intentions are "
                     "possible. It helps to lean on familiar rituals and not jump to conclusions."),
        },
        "Pluto": {
            "conj": ("Uranus touches your Pluto: deep changes speed up and may come unexpectedly. This period helps you "
                     "free yourself from the old and discover a new strength in yourself."),
            "soft": ("Uranus supports your Pluto: deep transformations happen more easily than usual. It's a good time "
                     "for changes that have long been brewing."),
            "hard": ("Uranus shakes up your Pluto: sharp turns and a feeling that the old is collapsing are possible. "
                     "It helps not to resist changes that have already begun, and to take care of yourself."),
        },
    },
    "Neptune": {
        "Sun": {
            "conj": ("Neptune crosses your Sun: boundaries blur, and sensitivity, dreaminess and the need for meaning "
                     "grow. It's a period of inspiration and spiritual searching; at the same time, check facts and "
                     "save your strength."),
            "soft": ("Neptune supports your Sun: intuition, creative imagination and compassion grow stronger. It's a "
                     "good time for art, spiritual practice and helping others."),
            "hard": ("Neptune blurs your Sun: confusion, tiredness or disappointment in something that seemed certain "
                     "are possible. This period teaches you to tell a dream from an illusion; it helps not to make "
                     "hasty decisions."),
        },
        "Moon": {
            "conj": ("Neptune crosses your Moon: your feelings deepen, your dreams become more vivid, and you become "
                     "more sensitive to other people's moods. Protect your own boundaries and give yourself quiet."),
            "soft": ("Neptune supports your Moon: tenderness, compassion and a fine sense of the people close to you "
                     "appear. It's a good time for creativity, rest by the water or simply dreaming."),
            "hard": ("Neptune blurs your Moon: foggy feelings, anxiety or a wish to hide from reality are possible. "
                     "Clear boundaries, a sleep routine and talks with people you trust help."),
        },
        "Ascendant": {
            "conj": ("Neptune crosses your Ascendant: your sense of yourself softens and changes, and people may see in "
                     "you what they want to see. It helps to stay in touch with your body and not get lost in other "
                     "people's expectations."),
            "soft": ("Neptune supports your Ascendant: you're more charming and more sensitive, and you sense people "
                     "more easily. It's a good time for creativity and gentle self-expression."),
            "hard": ("Neptune blurs your Ascendant: misunderstandings in relationships or a lack of clarity about what "
                     "you want are possible. Clarify agreements and trust facts more than impressions."),
        },
        "Medium_Coeli": {
            "conj": ("Neptune crosses your MC: your professional path may become less defined but more inspired. "
                     "You're drawn to meaningful work — creative, helping or spiritual; it helps not to rush to final "
                     "conclusions."),
            "soft": ("Neptune supports your MC: your work may fill with creativity and meaning. It's a good time for "
                     "projects where imagination, compassion and intuition matter."),
            "hard": ("Neptune blurs your MC: uncertainty in your career or disappointment in your goals are possible. "
                     "This period helps you let go of what's no longer yours; check promises and terms carefully."),
        },
        "Mercury": {
            "conj": ("Neptune crosses your Mercury: your thinking becomes more imaginative, and your intuition "
                     "stronger. It's a good time for creativity, poetry and meditation; at the same time, double-check "
                     "facts and agreements."),
            "soft": ("Neptune supports your Mercury: imagination and words go hand in hand, and your understanding of "
                     "people deepens. These months favour writing, art and compassionate conversations."),
            "hard": ("Neptune blurs your Mercury: absent-mindedness, misunderstandings or muddled paperwork are "
                     "possible. Ask again, write things down and don't sign anything in a hurry."),
        },
        "Venus": {
            "conj": ("Neptune meets your Venus: love becomes more romantic, and your taste more refined. Deep infatuation "
                     "or creative inspiration are possible; just see the person as they really are."),
            "soft": ("Neptune and your Venus are in harmony: tenderness, compassion and a sense of beauty grow "
                     "stronger. It's a good time for art, music and gentle closeness."),
            "hard": ("Neptune and your Venus are in tension: idealisation, disappointment or a lack of clarity in "
                     "relationships and money are possible. Don't sacrifice yourself for a dream, and check promises."),
        },
        "Mars": {
            "conj": ("Neptune crosses your Mars: your energy becomes softer and more changeable, and your motivation "
                     "may waver. It's a good time for creativity, dance and helping others, not for fighting."),
            "soft": ("Neptune supports your Mars: intuition and inspiration guide your actions. These months favour "
                     "art, movement and work for the good of others."),
            "hard": ("Neptune blurs your Mars: tiredness, confusion or a feeling that your efforts dissolve are "
                     "possible. Save your strength, set realistic goals and rest more."),
        },
        "Jupiter": {
            "conj": ("Neptune touches your Jupiter: your faith and dreams widen, and a pull towards the spiritual and "
                     "the uplifting appears. It's a good time for inspiration and generosity; keep a sober view of "
                     "promises."),
            "soft": ("Neptune supports your Jupiter: intuition points you to the right opportunities, and compassion "
                     "opens doors. These months favour spiritual searching and creativity."),
            "hard": ("Neptune blurs your Jupiter: it's easy to believe in something too good to be true. Check the "
                     "facts before you invest strength or money."),
        },
        "Saturn": {
            "conj": ("Neptune crosses your Saturn: firm structures soften, and familiar boundaries may blur. This "
                     "period helps you let go of unnecessary rigidity and find meaning in your duties."),
            "soft": ("Neptune supports your Saturn: dream and discipline work together. It's a good time to give a "
                     "creative or spiritual idea a real form."),
            "hard": ("Neptune blurs your Saturn: uncertainty, a loss of footing or doubts about the path you've chosen "
                     "are possible. It helps to return gently to simple daily rhythms."),
        },
        "Uranus": {
            "conj": ("Neptune touches your Uranus: ideals and the wish for freedom intertwine, and new visions of the "
                     "future appear. It's a good time for creative and spiritual experiments."),
            "soft": ("Neptune supports your Uranus: intuition suggests unusual solutions. These months favour inspired "
                     "changes."),
            "hard": ("Neptune blurs your Uranus: restlessness, unclear goals or a wish to escape reality are possible. "
                     "Rely on concrete steps rather than vague promises of change."),
        },
        "Neptune": {
            "conj": ("Neptune returns to its place in your chart — the full cycle takes about 165 years. It's a symbol "
                     "of a great circle of dreams and searching for meaning coming to a close."),
            "soft": ("Neptune supports your natal Neptune: intuition and compassion deepen, and it's easier to trust "
                     "your inner voice. It's a good time for creativity and spiritual growth."),
            "hard": ("Neptune tests your natal Neptune — a milestone of the cycle (the square around 41), when old "
                     "dreams are reconsidered. This period helps you let go of illusions and find a deeper meaning."),
        },
        "Pluto": {
            "conj": ("Neptune touches your Pluto: deep changes happen quietly, through feelings, dreams and intuition. "
                     "This period helps you let go of old fears."),
            "soft": ("Neptune supports your Pluto: inner renewal goes gently, without sharp crises. It's a good time "
                     "for spiritual and psychological work."),
            "hard": ("Neptune blurs your Pluto: vague worries or a feeling that something important is slipping away "
                     "are possible. Observe yourself gently and don't be afraid of depth."),
        },
    },
    "Pluto": {
        "Sun": {
            "conj": ("Pluto crosses your Sun — one of the deepest transits: the old falls away, and in its place come "
                     "a new strength and clarity about what you want from life. The process can be intense, but it's "
                     "what gives you new inner strength."),
            "soft": ("Pluto supports your Sun: focus, willpower and the ability to change your life deeply appear. "
                     "It's a good time for serious goals and inner work."),
            "hard": ("Pluto presses on your Sun: struggles for control, pressure from circumstances or a need to give "
                     "up something important are possible. This period rebuilds deeply, and it helps not to resist "
                     "changes that are already due."),
        },
        "Moon": {
            "conj": ("Pluto crosses your Moon: your feelings become very deep, and old experiences and family themes "
                     "rise up. It's a time of emotional renewal, and support from a psychologist or the people close "
                     "to you can be especially valuable."),
            "soft": ("Pluto supports your Moon: it's easier to understand your feelings and let go of what held you "
                     "back. The emotional changes of this period give deep strength."),
            "hard": ("Pluto presses on your Moon: strong emotions, jealousy or tension in the family are possible. "
                     "This period brings hidden things out, so take care of yourself the way you would care for the "
                     "person dearest to you."),
        },
        "Ascendant": {
            "conj": ("Pluto crosses your Ascendant: your very way of being in the world changes — your image, your "
                     "body, your manner. People may sense a new strength in you; let the old skin fall away."),
            "soft": ("Pluto supports your Ascendant: your inner strength and your influence on others grow. It's a good "
                     "time to change what you've long wanted to change in yourself."),
            "hard": ("Pluto presses on your Ascendant: difficult relationships, struggles for influence or a feeling of "
                     "pressure are possible. This period teaches you to protect your boundaries and not give your "
                     "power away."),
        },
        "Medium_Coeli": {
            "conj": ("Pluto crosses your MC: your career and life direction transform deeply. More influence, a change "
                     "of profession or the end of a big stage are possible; it's a time to take charge of your own "
                     "path."),
            "soft": ("Pluto supports your MC: your influence at work grows, and you can deeply change your "
                     "professional role. It's a good time for ambitious, long-term goals."),
            "hard": ("Pluto presses on your MC: pressure at work, power crises or circumstances that are hard to "
                     "influence are possible. This period helps you let go of what has run its course and find work "
                     "that is truly yours."),
        },
        "Mercury": {
            "conj": ("Pluto crosses your Mercury: your thinking deepens, and you need to get to the heart of things. "
                     "It's a good time for research, psychology and honest conversations that change views."),
            "soft": ("Pluto supports your Mercury: your mind becomes penetrating, and your words persuasive. These "
                     "months favour deep study and important negotiations."),
            "hard": ("Pluto presses on your Mercury: obsessive thoughts, tense arguments or pressure in conversations "
                     "are possible. Notice when a thought goes round in circles, and give it a rest."),
        },
        "Venus": {
            "conj": ("Pluto meets your Venus: your feelings become deep and strong, and relationships transform. "
                     "Passionate closeness is possible; remember that love doesn't need control."),
            "soft": ("Pluto and your Venus are in harmony: closeness deepens, and there's more honesty in "
                     "relationships. It's a good time for honesty in a relationship and for reassessing your values."),
            "hard": ("Pluto and your Venus are in tension: jealousy, strong feelings or crises in relationships and "
                     "money are possible. This period teaches you to tell love from dependence."),
        },
        "Mars": {
            "conj": ("Pluto touches your Mars: your willpower and endurance grow, and your desires grow stronger. "
                     "Direct this powerful energy at big goals rather than at fighting."),
            "soft": ("Pluto supports your Mars: a deep, focused strength appears that can shift difficult things. "
                     "These months favour ambitious projects and body-based practices."),
            "hard": ("Pluto presses on your Mars: conflicts, pressure or a feeling that you have to fight are possible. "
                     "Avoid forceful methods and protect your body from overload."),
        },
        "Jupiter": {
            "conj": ("Pluto touches your Jupiter: your drive for growth and influence gains depth. It's a good time for "
                     "big goals; make sure your ambitions stay honest."),
            "soft": ("Pluto supports your Jupiter: opportunities grow thanks to the strength of your convictions. These "
                     "months favour education, business and deep changes of outlook."),
            "hard": ("Pluto presses on your Jupiter: your beliefs and convictions may run up against pressure from "
                     "circumstances. It helps neither to impose your truth nor to give in to someone else's."),
        },
        "Saturn": {
            "conj": ("Pluto crosses your Saturn: the structures of your life are deeply rebuilt, and something old may "
                     "come to an end. This period calls for endurance but gives a solid new foundation."),
            "soft": ("Pluto supports your Saturn: you have the strength for deep and lasting changes. It's a good time "
                     "to rebuild your career or your way of life."),
            "hard": ("Pluto presses on your Saturn: pressure, endings or a feeling that your supports are changing are "
                     "possible. It helps to accept changes gradually and lean on what is really solid."),
        },
        "Uranus": {
            "conj": ("Pluto touches your Uranus: your wish for freedom transforms, and radical ideas appear. This "
                     "period helps you change what has long held you back."),
            "soft": ("Pluto supports your Uranus: renewal goes deep and at the same time freely. It's a good time for "
                     "bold, well-thought-out changes."),
            "hard": ("Pluto presses on your Uranus: sudden upheavals or a feeling that change is getting out of "
                     "control are possible. It helps to stay flexible and keep your inner centre."),
        },
        "Neptune": {
            "conj": ("Pluto touches your Neptune: your dreams and ideals change deeply. What you believe in is tested, "
                     "and the faith that really helps you remains."),
            "soft": ("Pluto supports your Neptune: intuition and spiritual searching deepen. It's a good time for inner "
                     "work and creativity with deep meaning."),
            "hard": ("Pluto presses on your Neptune: disappointment in ideals or fog around important questions are "
                     "possible. Let go of illusions gently without losing faith."),
        },
        "Pluto": {
            "conj": ("Pluto returns to its place in your chart — the full cycle takes about 248 years. It's a symbol of "
                     "the deepest renewal, which happens across generations rather than within one person's life."),
            "soft": ("Pluto supports your natal Pluto: your inner strength grows calmly, and it's easier to change your "
                     "life. It's a good time for deep work on yourself."),
            "hard": ("Pluto tests your natal Pluto — a milestone of mature age, when questions of strength, control and "
                     "meaning come up. This period helps you let go of the old and find deeper support."),
        },
    },
}

# --- the main tip of each transit: TRANSIT_STEP[planet][nature] (no repeats within a section) --------------------
TRANSIT_STEP = {
    "Mars": {"conj": TME.MARS_STEP["conj"], "soft": TME.MARS_STEP["soft"], "hard": TME.MARS_STEP["hard"]},
    "Jupiter": {
        "conj": ["announce a goal you've long cherished, because doors open more easily right now",
                 "say yes to study, a trip or an acquaintance that widens your horizon",
                 "write down the new opportunities and pick one or two of them so as not to scatter yourself"],
        "soft": ["send in applications and ask for a promotion or support, because your chances are higher right now",
                 "invest in study and new acquaintances, because they'll bear fruit later",
                 "allow yourself to plan more boldly than you're used to"],
        "hard": ["before taking on new commitments, count your time, strength and money soberly",
                 "don't promise more than you can deliver, even when you want to",
                 "notice where “more” doesn't mean “better,” and choose quality"],
    },
    "Saturn": {
        "conj": ["make a plan for the next year or two and break it into monthly steps",
                 "put in order what has long needed it (paperwork, your routine, your duties)",
                 "let go of commitments that are no longer yours, so you have strength for what matters"],
        "soft": ["take on long-term tasks (study, repairs, a career step), because your efforts stick right now",
                 "agree on serious matters and put what you've agreed in writing",
                 "build the routine you want to keep for a long time, because it takes root more easily now"],
        "hard": ["lower the bar to a realistic one and give yourself credit for each step you complete",
                 "ask for help before tiredness gets heavy",
                 "tell a real obstacle from fear, and work with what can be changed"],
    },
    "Uranus": {
        "conj": ["leave free space in your schedule for the unexpected, so changes don't knock you off course",
                 "once a week do something familiar in a new way, for example change your route or the order of tasks",
                 "notice sudden insights and write them down, because they point the way"],
        "soft": ["try unusual solutions, because they work right now",
                 "update one habit or rule that has long weighed on you",
                 "meet new people and ideas, because they open unexpected paths"],
        "hard": ["keep a cushion of money and time for sudden changes",
                 "don't break everything at once; change one step at a time and look at the result",
                 "give yourself more freedom in advance, so it doesn't burst out as rebellion"],
    },
    "Neptune": {
        "conj": ["leave time for quiet, creativity or spiritual practice, because inspiration is close right now",
                 "check the facts before important decisions, because it's easy to see what you want to see right now",
                 "protect your strength and your sleep, because you're more sensitive right now"],
        "soft": ["let your inspiration out through music, art or helping others",
                 "trust your intuition in small things and check it in big ones",
                 "find time to dream, but write down what the first real step will be"],
        "hard": ["put agreements in writing and don't sign anything important in a hurry",
                 "avoid decisions in a fog of tiredness or disappointment; give yourself time",
                 "protect your boundaries and don't rescue others at your own expense"],
    },
    "Pluto": {
        "conj": ["list the habits and things you no longer need, and give up one of them",
                 "look for support (people, therapy) for deep changes; don't go through them alone",
                 "allow yourself to change slowly, because deep transformations don't like haste"],
        "soft": ["take on deep changes, because you have the strength for them right now",
                 "look honestly at where you give your power away, and take it back",
                 "trust the feeling that it's time to renew something at the root"],
        "hard": ["notice struggles for control and choose to let go of at least one thing",
                 "protect your boundaries calmly, without a war",
                 "don't hold on to what is already ending; look for what is being born in its place"],
    },
}
# Spare tips when this planet's tips have already been used in the section
TRANSIT_STEP_SPARE = {
    "conj": ["name the question that worries you most right now, and plan a small first step for tomorrow",
             "briefly write down what's changing for you right now, and reread the note in a month",
             "set aside an hour for what matters most to you right now, and don't fill it with anything else",
             "ask someone you trust what new things they notice in you, and compare it with your own impressions"],
    "soft": ["notice what comes more easily than usual right now, and give it a little more time",
             "make agreements and start right now, while circumstances are on your side",
             "ask for what you've long wanted, because the answer is more likely to be “yes” right now",
             "turn the good that has appeared into a habit or an agreement, so it stays after the transit"],
    "hard": ["spread the load over several weeks and don't demand everything of yourself at once",
             "talk about the tension with someone close to you rather than carrying it alone",
             "each evening note one thing that went well, so the tension doesn't hide what you've done",
             "put off secondary things, so you have strength for what matters most"],
}

STEP_TITLE = "Your year · transits"
TIMELINE_EMPTY = "There are no aspects to your chart over these 12 months."
SKY_NOTE = ("Positions are calculated by the Swiss Ephemeris library (noon UTC). How the sky touches your chart is "
            "explained in detail in the “Your year · transits” step.")
SKY_NOTE_LINK = {"text": "“Your year · transits”", "step": STEP_TITLE, "key": None}

# Without a birth time (notime.py)
NOTIME_NOTE = ("Without an exact birth time, only aspects to the planets of your chart are shown here, apart from the "
               "Moon. The houses, Ascendant and MC are unknown, and the Moon moves about half a degree every hour, so "
               "the dates of transits to it would be inaccurate.")
NOTIME_HOUSES = ("Without a birth time the houses of your chart are unknown, so it isn't possible to see which areas of "
                 "life the slow planets are moving through now. Their aspects to your planets are in the steps "
                 "“The sky on the chosen date” and “The next 12 months”.")
NEXT_YEAR_TAB = "The next 12 months"
NOTIME_LINKS = ("“The sky on the chosen date”", "“The next 12 months”")

# «Why this?»
WHY_SKY = "{planet} in the sky on {day} (noon UTC): {pos}"
WHY_SKY_ONLY = "{planet} in the sky: {pos}"
WHY_HOUSE = ", your {h} house"
WHY_ASPECT = "{planet} in the sky — {aspect} — {point} in your chart, orb {orb}"
WHY_EXACT = "Exact aspect: {d}, orb {orb}"
WHY_NEAREST = "Closest approach: {d}, orb {orb}"
WHY_SPAN = "Within the 3° orb: {span}"
WHY_RULE = ("a transit is in effect while the angle between the sky planet and the chart point differs from the exact "
            "one by no more than 3°; the exact date is when the difference is smallest")
WHY_HOUSE_RULE = ("a sky planet is moving through the house of your chart between whose cusp and the next cusp its "
                  "degree falls")

FRAGMENT_TABLES = ("TRANSIT_STEP", "TRANSIT_STEP_SPARE")
