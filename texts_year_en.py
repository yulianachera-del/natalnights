"""«Year by month» in English (22.12.2026): the texts of year.py. Only texts; en_year.py puts them together. The tables
have the same keys and the same number of variants as in texts_year.py (a test checks it), so both languages pick the
same variant at the same place. Fragments (lower case, no full stop) are in FRAGMENT_TABLES. A pair (now, past):
the first is for months from the chosen date on, the second for months that have already passed."""

TITLE = "Year by month"
OVERVIEW_LABEL = "Year and overview"
LEAD = ("The solar return and transits together: what matters most in each month of the year from one birthday "
        "to the next.")
DAY_LABEL = "Year that includes the date"
DAY_HELP = "The overview covers the year from one birthday to the next, the one that includes this date."
CITY_LABEL = "Birthday city"
CITY_HELP = "The houses of the solar return depend on where you spend your birthday."
BUTTON = "Make the year overview"
SPINNER = "Calculating the solar return, transits, planetary stations and eclipses..."
EMPTY = (f"Choose a date and press “{BUTTON}”. The overview covers the year from one birthday to the next and "
         "calculates the solar return and transits itself, so you don't need to calculate them separately.")
INTRO = ("The year from one birthday to the next, month by month: the main event, what is still going on and what "
         "you can do. All dates and events are calculated, and the interpretation rests only on them.")
STRIP_HINT = "Click a month to jump to it."
PAST_SUMMARY = "Past months ({n}) — click to expand"
NOW_MARK = "now"
QUIET_MARK = "a quieter month"
PDF_TITLE = "Year by month"
PERIOD = "From one birthday to the next: {period}."
PDF_PAST = "The month has passed — the main point only."
LOCK = ("Year by month",
        "What matters most in each month, how it ties in with the theme of the year and what you can do — in the "
        "full report. Here you see the dates and names of the events, and the current month is open in full as a "
        "sample.")
FREE_SAMPLE = ("A sample of the full overview — the current month (without the links to the solar return: the "
               "solar return is in the full report).")
NO_EVENTS = "There are no exact dates of transits or eclipses this month."
CITY_OTHER_QUERY = "City for the solar return"
CITY_NOT_CHOSEN = "Type a city name. Until a city is chosen, the overview is calculated for the birth place."
PLACE = "city: {place}"

MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October",
          "November", "December"]

# --- the points of the chart ---------------------------------------------------------------------------------------
NAME = {"Sun": "Sun", "Moon": "Moon", "Mercury": "Mercury", "Venus": "Venus", "Mars": "Mars",
        "Jupiter": "Jupiter", "Saturn": "Saturn", "Uranus": "Uranus", "Neptune": "Neptune", "Pluto": "Pluto",
        "Ascendant": "Ascendant", "Medium_Coeli": "MC"}
NATAL = {"Sun": "your natal Sun", "Moon": "your natal Moon", "Mercury": "your natal Mercury",
         "Venus": "your natal Venus", "Mars": "your natal Mars", "Jupiter": "your natal Jupiter",
         "Saturn": "your natal Saturn", "Uranus": "your natal Uranus", "Neptune": "your natal Neptune",
         "Pluto": "your natal Pluto", "Ascendant": "your Ascendant", "Medium_Coeli": "your MC"}
NATAL_MANY = "your natal {names}"              # «your natal Sun and Mercury»
YOUR = {"Sun": "Your Sun", "Moon": "Your Moon", "Mercury": "Your Mercury", "Venus": "Your Venus",
        "Mars": "Your Mars", "Jupiter": "Your Jupiter", "Saturn": "Your Saturn", "Uranus": "Your Uranus",
        "Neptune": "Your Neptune", "Pluto": "Your Pluto"}
ASPECT_TO = {"conjunction": "conjunction with", "sextile": "sextile to", "square": "square to",
             "trine": "trine to", "opposition": "opposition to"}
SOLAR_POINT_NAME = {"Ascendant": "Ascendant", "Medium_Coeli": "MC"}

# The Ascendant and MC have no natal house: instead of a house — what they mean (whole sentences)
POINT_GIST = {"Ascendant": "The Ascendant describes your first reaction to people and new circumstances.",
              "Medium_Coeli": "The MC shows your professional aim and how you are seen in your work."}

# --- facts (the sky planets) ---------------------------------------------------------------------------------------
VERB = {   # (future, past); {again} — «again » or nothing
    "soft": ("will {again}exactly support {obj}", "{again}exactly supported {obj}"),
    "hard": ("will {again}be in exact tension with {obj}", "was {again}in exact tension with {obj}"),
    "conj": ("will {again}pass exactly over {obj}", "{again}passed exactly over {obj}"),
}
PAIR_OBJ = {"soft": "", "hard": "with ", "conj": "over "}      # before the second point of «…, and on March 3, …»
FACT = "On {d}, {Planet} {verb}."
FACT_AGAIN = "On {d}, {Planet} {verb}, as on {prev}."
FACT_PAIR = "On {d}, {Planet} {verb}, and on {d2}, {obj2}."
NEAR = ("On {d}, {Planet} will come very close to {target}, but will turn back before reaching it.",
        "On {d}, {Planet} came very close to {target}, but turned back before reaching it.")
NEAR_FAR = ("On {d}, {Planet} will come closest to making {target}, but the aspect won't become exact.",
            "On {d}, {Planet} came closest to making {target}, but the aspect didn't become exact.")
NEAR_CLOSE_ORB = 1.0     # degrees: closer than that — «very close»
NEAR_STATION = ("On {d}, {Planet} will stop in your {h} house and turn back. It will never reach {target}.",
                "On {d}, {Planet} stopped in your {h} house and turned back. It never reached {target}.")
PREV = ("The previous such wave was on {prev}.", "The previous such wave will be on {prev}.")   # (passed, still ahead)
BOTH_FACT = ("On {d}, two planets will make exact aspects to {point} at once.",
             "On {d}, two planets made exact aspects to {point} at once.")
STATE = {"soft": "in harmony with it", "hard": "in tension with it", "conj": "right next to it"}
BOTH_STATE = ("{P1} will be {s1}, and {P2} will be {s2}.", "{P1} was {s1}, and {P2} was {s2}.")
BOTH_SAME = ("Both {P1} and {P2} will be {s1}.", "Both {P1} and {P2} were {s1}.")
BOTH_PREV = "For {Planet} this isn't the first wave: the previous one {was} on {prev}."
WAS = ("was", "will be")                                       # (the previous wave is behind us, still ahead)
WHERE = "{Point} is in your {h} house, so {area}."
WHERE_MANY = "{count} points are in your {h} house, so {area}."
COUNT = {2: "Both", 3: "All three", 4: "All four"}
COUNT_OTHER = "All"
LEADS = ["So", "As a result,", "This means that"]
RESULT_LINE = "{lead} {result}."

# --- links with the solar return (only from the data) -------------------------------------------------------------
SOLAR_STATE = {"soft": "in harmony with", "hard": "in tension with", "conj": "next to"}
LINK_SAME = ["The solar return shows the same link for the whole year: the solar return {SP} is also {state} {inst}.",
             "This repeats a link from the solar return: the solar return {SP} is also {state} {inst}."]
LINK_SAME_END = ["On these days the year's main tendency is especially clear.",
                 "These days strengthen what the year promises.",
                 "What the solar return promises for the year becomes more noticeable on these days."]
LINK_MAX = 2
LINK_SUPPORT = ("There is support too: the solar return {SP} is in harmony with {inst} all year, so the tension of "
                "these days is easier to bear.")
LINK_SUPPORT_MORE = "On top of that, the solar return {SP} is in harmony with {inst} all year, which adds strength too."
LINK_EASE = ("This year the solar return {SP} is in tension with {inst}, so this support can help ease the tension "
             "of the year.")
LINK_BOTH_HARD = ("This year {subject} {be} already in tension with the solar return {SP}, so it's worth keeping "
                  "more strength in reserve than usual.")
LINK_BOTH_SOFT = ("The solar return {SP} is also in harmony with {inst} all year, so the result of these days has a "
                  "chance to last.")
RULER = ["{Planet} is the ruler of your year, so these days are closely tied to the main task of the year.",
         "On top of that, {Planet} rules your year, so this event matters more than other transits of the month.",
         "{Planet} also rules your year, so it's worth planning such dates more carefully."]
RULER_MAX = 3
TONE = "{Point} is in your {h} house, where the Ascendant of the solar return falls, so {note}."

# --- a quiet month --------------------------------------------------------------------------------------------------
QUIET = ("In {mon}, no new long transit begins, and {exact}. So the month may pass more smoothly, without sharp "
         "turns.",
         "In {mon}, no new long transit began, and {exact_past}. So the month may have passed more smoothly, without "
         "sharp turns.")
QUIET_EXACT = {0: ("there are no exact dates of the slow planets", "there were no exact dates of the slow planets")}

# --- background: the Sun through your houses -----------------------------------------------------------------------
SUN_ALL = ("All month the Sun moves through your {h} house, so {x} come to the front.",
           "All month the Sun moved through your {h} house, so {x} came to the front.")
SUN_FROM = ("From {d}, the Sun will move through your {h} house, so {x} will come to the front.",
            "From {d}, the Sun moved through your {h} house, so {x} came to the front.")
SUN_NOW = "From {d}, the Sun is moving through your {h} house, so {x} come to the front."
SUN_TONE = "This is also the house where the Ascendant of the solar return falls, so {note}."

# --- eclipses (library) --------------------------------------------------------------------------------------------
ECL_TYPE = {"solar": {"total": "total", "annular": "annular", "partial": "partial", "annular-total": "hybrid",
                      "hybrid": "hybrid"},
            "lunar": {"total": "total", "partial": "partial", "penumbral": "penumbral"}}
ECL_FACT = ("On {d}, there will be {name}.", "On {d}, there was {name}.")
ECL_KIND = {"solar": "solar", "lunar": "lunar"}
ECL_WHERE = ("It falls in your {h} house{near}, so {area}.", "It fell in your {h} house{near}, so {area}.")
ECL_NEAR = ", close to {inst}"
ECL_NEAR_NOTIME = ("It happens close to {inst}.", "It happened close to {inst}.")
ECL_MEANS = {"solar": ["Solar eclipses often open a new stage.",
                       "A solar eclipse is a moment when it's convenient to start something new."],
             "lunar": ["Lunar eclipses often sum up what has already begun.",
                       "A lunar eclipse often shows what has ripened and what is no longer needed."]}
ECL_RESULT = {"solar": [("something new started around this date has a chance to take root",
                         "something new started around that date had a chance to take root"),
                        ("it's good to notice what asks for a new beginning, and not to rush the first step",
                         "it was good to notice what asked for a new beginning, and not to rush the first step")],
              "lunar": [("it becomes clear what is worth finishing or letting go of",
                         "it became clear what was worth finishing or letting go of"),
                        ("it's easier to sum up and honestly admit what no longer works",
                         "it was easier to sum up and honestly admit what no longer worked")]}
ECL_NEAR_ORB = 3.0
ECL_STEP = {"solar": "write down one thing you want to start in the coming months, and take the first step within a "
                     "week after the eclipse",
            "lunar": "list what has already run its course among the things you started, and finish one of them"}
ECL_STEP_LABEL = "Eclipse on {d}"

# --- the lists in «Full» -------------------------------------------------------------------------------------------
ALSO = "Also this month: {items}."
ALSO_AGAIN = "{d} — {title}, again"
ALSO_NEAR = "{d} — {title}, closest approach"
ALSO_EXACT = "{d} — {title}"
ALSO_START = "{d} — {title} begins"
ALSO_END = "{d} — {title} ends"
ALSO_STATION = {"SR": "{d} — {planet} turns retrograde (your {h} house)",
                "SD": "{d} — {planet} turns direct again (your {h} house)"}
ALSO_ECLIPSE = "{d} — {type} {kind} eclipse (your {h} house)"
CONTINUE = "Still going: {items}."
POINTER = "At the start of next month: {d} — {title}."
LINKS_TEXT = ("You'll find each transit in detail in the step “Your year · transits”, and the theme of the year in the "
              "step “Solar return”.")
LINKS_TEXT_FREE = "You'll find each transit in detail in the step “Your year · transits”."
LINK_TRANSITS = "“Your year · transits”"
LINK_SOLAR = "“Solar return”"

# --- «What you can do:» --------------------------------------------------------------------------------------------
STEP_LABEL = "Around {d}"
SUN_STEP_LABEL = "While the Sun is in your {h} house"

# --- «Why this?» ---------------------------------------------------------------------------------------------------
WHY_ECLIPSE = "{kind} eclipse ({type}, library): {when}, {pos}"
WHY_HOUSE = ", your {h} house"
WHY_SOLAR = "Solar return {SP} → {point}: {aspect}, orb {orb}"
WHY_RULER = "Ruler of the year: {planet} (rules the sign of the solar return Ascendant)"
WHY_STATION = "{planet} {motion} from {when}, {pos}"
WHY_DIRECT, WHY_RETRO = "direct", "retrograde"
WHY_COMPUTER_TIME = "{date}, {time}, your computer's time"
WHY_SUN_RULE = "the Sun in the sky — at noon UTC on each day, by the cusps of your chart"
WHY_MAIN_RULE = ("the main thing is the most weighty event of the month: the exact dates of the slow planets, "
                 "transits to the Sun, Moon, Ascendant, MC and the ruler of the chart{solar} — above; a repeated "
                 "wave — below")
WHY_MAIN_SOLAR = " and the links with the solar return"
HEADLINE_ECLIPSE = "{d} · {kind} eclipse"
EVENT_ECLIPSE = "{d} · {type} {kind} eclipse"

NO_TIME_NOTE = ("Without a birth time, the overview is built from transits alone, without the solar return: the "
                "solar return can't be calculated without it.")

RESULT = {   # [sky planet][nature] → [(now, past)]: the conclusion after «So / As a result / This means that»
    "Jupiter": {
        "soft": [("it's easier to take advantage of a chance that other people offer",
                  "it was easier to take advantage of a chance that other people offered"),
                 ("a bolder plan has a better chance of coming true", "a bolder plan had a better chance of coming true"),
                 ("a request for help or for a new opportunity gets a “yes” more often",
                  "a request for help or for a new opportunity got a “yes” more often"),
                 ("it's easier to believe in yourself and show what you can do",
                  "it was easier to believe in yourself and show what you could do")],
        "conj": [("you feel like stretching your usual limits and taking on more",
                  "you felt like stretching your usual limits and taking on more"),
                 ("new opportunities are easier to spot if you don't turn them down right away",
                  "new opportunities were easier to spot if you didn't turn them down right away"),
                 ("you want more, and it's worth weighing how much you can really take on",
                  "you wanted more, and it was worth weighing how much you could really take on"),
                 ("a familiar project can grow to a new scale", "a familiar project could grow to a new scale")],
        "hard": [("it's easy to agree to more than your time and strength allow",
                  "it was easy to agree to more than your time and strength allowed"),
                 ("it's worth checking promises, yours and other people's, against the numbers",
                  "it was worth checking promises, yours and other people's, against the numbers"),
                 ("optimism can run ahead of your resources, so it helps to leave some slack",
                  "optimism could run ahead of your resources, so it helped to leave some slack"),
                 ("the wish to get everything done at once can scatter your energy",
                  "the wish to get everything done at once could scatter your energy")]},
    "Saturn": {
        "soft": [("projects planned over months rather than days go especially well",
                  "projects planned over months rather than days went especially well"),
                 ("agreements made in these weeks can turn out to be reliable",
                  "agreements made in those weeks could turn out to be reliable"),
                 ("regular small steps give a result you can rely on",
                  "regular small steps gave a result you could rely on"),
                 ("it's easier to put your affairs in order and finish what you started",
                  "it was easier to put your affairs in order and finish what you started")],
        "conj": [("you have to take duties and deadlines more seriously",
                  "you had to take duties and deadlines more seriously"),
                 ("whatever rests on habit alone may ask to be reviewed",
                  "whatever rested on habit alone might ask to be reviewed"),
                 ("responsibility grows, but so does the strength of the result",
                  "responsibility grew, but so did the strength of the result"),
                 ("it's worth honestly checking which of your promises are within your strength",
                  "it was worth honestly checking which of your promises were within your strength")],
        "hard": [("things can move more slowly than you'd like and call for patience",
                  "things could move more slowly than you would have liked and called for patience"),
                 ("it becomes clear where support or a plan is missing",
                  "it became clear where support or a plan was missing"),
                 ("limits help you see what really matters", "limits helped you see what really mattered"),
                 ("tiredness builds up faster, so it's worth planning rest in advance",
                  "tiredness built up faster, so it was worth planning rest in advance")]},
    "Uranus": {
        "soft": [("it's easier to change a familiar routine without needless losses",
                  "it was easier to change a familiar routine without needless losses"),
                 ("an unexpected idea or meeting can open a new path",
                  "an unexpected idea or meeting could open a new path"),
                 ("trying something new is easier, and it quickly takes root",
                  "trying something new was easier, and it quickly took root"),
                 ("you have more freedom, and you can direct it at what you've long wanted to change",
                  "you had more freedom, and you could direct it at what you had long wanted to change")],
        "conj": [("sudden changes of plans and a strong wish for freedom are possible",
                  "sudden changes of plans and a strong wish for freedom were possible"),
                 ("your usual way of life can change suddenly", "your usual way of life could change suddenly"),
                 ("old frames feel too tight, and you want to try things a new way",
                  "old frames felt too tight, and you wanted to try things a new way"),
                 ("decisions can arrive unexpectedly, so it's worth writing them down",
                  "decisions could arrive unexpectedly, so it was worth writing them down")],
        "hard": [("plans can change at the last moment, so a backup option is useful",
                  "plans could change at the last moment, so a backup option was useful"),
                 ("you want to change everything abruptly, though often changing one thing is enough",
                  "you wanted to change everything abruptly, though often changing one thing was enough"),
                 ("nervous tension is higher than usual and needs an outlet",
                  "nervous tension was higher than usual and needed an outlet"),
                 ("surprises call for flexibility, not hasty decisions",
                  "surprises called for flexibility, not hasty decisions")]},
    "Neptune": {
        "soft": [("it's easier to trust your intuition and see what you share with other people",
                  "it was easier to trust your intuition and see what you shared with other people"),
                 ("imagination and compassion become a noticeable support",
                  "imagination and compassion became a noticeable support"),
                 ("creative ideas come more easily than usual", "creative ideas came more easily than usual"),
                 ("it's easier to forgive and let go of an old grievance",
                  "it was easier to forgive and let go of an old grievance")],
        "conj": [("boundaries blur, and it's important to ask rather than guess",
                  "boundaries blurred, and it was important to ask rather than guess"),
                 ("there is more dreaming and inspiration, but also more tiredness if you don't rest",
                  "there was more dreaming and inspiration, but also more tiredness without rest"),
                 ("you feel more sensitive, so quiet and rest are needed more often",
                  "you felt more sensitive, so quiet and rest were needed more often"),
                 ("it's easy to idealize people or plans, so it helps to keep the facts in front of you",
                  "it was easy to idealize people or plans, so it helped to keep the facts in front of you")],
        "hard": [("it's easy to take what you wish for as real, so it's better to check decisions against the facts",
                  "it was easy to take what you wished for as real, so it was better to check decisions against the "
                  "facts"),
                 ("you may have less strength than usual, and it's worth saving it",
                  "you may have had less strength than usual, and it was worth saving it"),
                 ("things get murkier, so it's better to confirm important matters in writing",
                  "things got murkier, so it was better to confirm important matters in writing"),
                 ("disappointment is possible where you expected more",
                  "disappointment was possible where you expected more")]},
    "Pluto": {
        "soft": [("you have the strength to change what has long been in your way",
                  "you had the strength to change what had long been in your way"),
                 ("a deep conversation or decision can change the situation for the better",
                  "a deep conversation or decision could change the situation for the better"),
                 ("it's easier to get to the heart of things and get rid of what's unnecessary",
                  "it was easier to get to the heart of things and get rid of what was unnecessary"),
                 ("your inner strength grows, and you can put it into something important",
                  "your inner strength grew, and you could put it into something important")],
        "conj": [("the old goes away, and room appears for the new",
                  "the old went away, and room appeared for the new"),
                 ("inner renewal takes place, though it isn't always easy",
                  "inner renewal took place, though it wasn't always easy"),
                 ("what matters becomes more important, and the secondary loses weight",
                  "what mattered became more important, and the secondary lost weight"),
                 ("something deep is changing, and these changes need time",
                  "something deep was changing, and these changes needed time")],
        "hard": [("it's easier to decide once and for all where you no longer give way",
                  "it was easier to decide once and for all where you no longer gave way"),
                 ("pressure from outside is possible, and it's important not to give up what matters most to you",
                  "pressure from outside was possible, and it was important not to give up what mattered most to "
                  "you"),
                 ("the fight for influence takes energy, so it's worth choosing what to really fight for",
                  "the fight for influence took energy, so it was worth choosing what to really fight for"),
                 ("old fears can remind you of themselves, and they are easier to look at calmly",
                  "old fears could remind you of themselves, and they were easier to look at calmly")]},
    "Mars": {
        "soft": [("it's easier to get down to work and see it through",
                  "it was easier to get down to work and see it through"),
                 ("determination helps instead of getting in the way",
                  "determination helped instead of getting in the way"),
                 ("you have the energy for what you usually put off",
                  "you had the energy for what you usually put off"),
                 ("your initiative finds a response in people", "your initiative found a response in people")],
        "conj": [("your energy rises and needs a clear task", "your energy rose and needed a clear task"),
                 ("you are more visible and more decisive than usual",
                  "you were more visible and more decisive than usual"),
                 ("you want to act at once, so it helps to have a plan",
                  "you wanted to act at once, so it helped to have a plan"),
                 ("your drive is high and worth directing into one project",
                  "your drive was high and worth directing into one project")],
        "hard": [("haste easily turns into arguments, so important decisions are better left overnight",
                  "haste easily turned into arguments, so important decisions were better left overnight"),
                 ("irritation appears over small things and needs an outlet in movement",
                  "irritation appeared over small things and needed an outlet in movement"),
                 ("impatience pushes you on while the work calls for care",
                  "impatience pushed you on while the work called for care"),
                 ("an argument can flare up quickly, so it's better to take a pause earlier",
                  "an argument could flare up quickly, so it was better to take a pause earlier")]},
}

MIX = {   # two planets to the same point within a week: the conclusion by their natures
    ("hard", "soft"): [("an argument is possible, but a calm agreement on these days can hold well",
                        "an argument was possible, but a calm agreement on those days could hold well"),
                       ("tension and support arrive together, so haste does more harm than patience",
                        "tension and support arrived together, so haste did more harm than patience"),
                       ("a difficult issue can be solved if you don't decide it in the heat of the moment",
                        "a difficult issue could be solved if you didn't decide it in the heat of the moment")],
    ("soft", "soft"): [("the support is double, and what you planned works out more easily",
                        "the support was double, and what you planned worked out more easily"),
                       ("these days suit an important step well", "those days suited an important step well"),
                       ("people and circumstances meet you halfway more readily",
                        "people and circumstances met you halfway more readily")],
    ("hard", "hard"): [("the load is heavier, so it's worth planning these days with some slack",
                        "the load was heavier, so it was worth planning those days with some slack"),
                       ("there is more pressure than usual, and it's important not to take everything on yourself",
                        "there was more pressure than usual, and it was important not to take everything on "
                        "yourself"),
                       ("decisions are better put off until a calmer day",
                        "decisions were better put off until a calmer day")],
}

HOUSE_AREA = {   # after «so»: where exactly in life (several wordings, so that a house doesn't sound the same each time)
    1: ["it's about how you present yourself and how you feel",
        "it shows most in your initiative and the way you behave",
        "it's about your well-being and personal plans"],
    2: ["it's about your own money, earnings and belongings", "it shows most in how much you earn and spend",
        "it's about your self-esteem and how you value your work"],
    3: ["it's about conversations, study and short trips",
        "it shows most in correspondence, agreements and relations with neighbors or siblings",
        "it's about how you learn and exchange news"],
    4: ["it's about home, family and daily life", "it shows most in household matters and relations with relatives",
        "it's about your sense of support and your housing"],
    5: ["it's about creativity, hobbies and joy", "it shows most in romance, hobbies and time for yourself",
        "it's about what gives you pleasure"],
    6: ["it's about daily work, routine and health", "it shows most in your work duties and habits",
        "it's about your daily schedule and how you look after your body"],
    7: ["it's about partnership and one-to-one relationships",
        "it shows most in agreements with a partner or colleague", "it's about the people you do things with"],
    8: ["it's about trust and money you share with someone",
        "it shows most in paperwork, accounts and long-postponed agreements",
        "it's about closeness and conversations that call for candor"],
    9: ["it's about study, travel and your views", "it shows most in far-off plans and new experience",
        "it's about what you believe in and what you want to learn"],
    10: ["it's about work, reputation and professional goals",
         "it shows most in your career and in how others see you", "it's about your aim and the results of your work"],
    11: ["it's about friends, like-minded people and plans for the future",
         "it shows most in shared projects with friends or colleagues",
         "it's about your hopes and the people who share them"],
    12: ["it's about rest, solitude and inner calm", "it shows most in what happens behind the scenes",
         "it's about time to recover and quiet pursuits"],
}

TONE_NOTE = {   # the house of the solar return Ascendant: what weighs more this year (after «so»)
    1: "personal plans and well-being come first this year",
    2: "questions of earnings need more attention this year",
    3: "conversations and study take up more room this year",
    4: "home and family need more of your involvement this year",
    5: "creativity and joy matter more than usual this year",
    6: "routine and work habits decide a lot this year",
    7: "relationships and partnership are at the center of attention this year",
    8: "shared money and trust call for candor this year",
    9: "study and travel open up more possibilities this year",
    10: "career and reputation are in the spotlight this year",
    11: "friends and shared plans count for a lot this year",
    12: "rest and quiet are needed more often this year",
}

SUN_FOCUS = {   # the Sun in a house: what comes to the front (a plural noun phrase)
    1: "your personal plans and well-being", 2: "your own earnings and spending",
    3: "conversations, study and short trips", 4: "home, family and daily life",
    5: "creativity, hobbies and leisure", 6: "daily work, routine and health",
    7: "partnership and shared projects", 8: "shared money, paperwork and trust",
    9: "study, travel and new views", 10: "work, goals and reputation",
    11: "friends, like-minded people and plans for the future", 12: "rest, quiet and taking stock",
}

SUN_STEP = {   # a tip for the time the Sun is in a house
    1: "set aside half an hour a day for what supports your well-being: a walk, sleep or exercise",
    2: "go over last month's spending and pick one item you could cut",
    3: "sign up for a short course or read the book you've been putting off",
    4: "put in order one corner of your home, the one that has been annoying you for a long time",
    5: "plan one evening a week just for a hobby or a pleasant meeting",
    6: "choose one useful habit and repeat it every day for two weeks",
    7: "agree with a partner or colleague on one shared task and divide who does what",
    8: "list the accounts and documents that need attention and close the first item",
    9: "plan the trip or course you've long been thinking about and find out the price or dates",
    10: "write down one professional goal for the next six months and the first step toward it",
    11: "write to a friend or like-minded person you haven't talked to in a while and suggest meeting",
    12: "set aside one evening a week without chores or screens to rest",
}

STEP = {   # [natal house of the point][nature] → two tips (the Ascendant counts as the 1st house, the MC as the 10th)
    1: {"soft": ["take on a small project in your own name and show people the result",
                 "ask for what you've long wanted, directly and without excuses"],
        "conj": ["change one thing in how you start projects or conversations",
                 "write down what you want for yourself, and take the first step"],
        "hard": ["when someone pushes, answer the next day rather than right away",
                 "name one boundary you no longer want to cross, and stick to it"]},
    2: {"soft": ["ask for fair pay for work you do well",
                 "set aside a small sum and decide what you're saving it for"],
        "conj": ["list your sources of income and think about which one you could strengthen",
                 "decide which thing is worth buying to last, and which to give up"],
        "hard": ["don't buy anything expensive until you've compared at least three options",
                 "set an amount you definitely won't spend this month, and stick to it"]},
    3: {"soft": ["write the letter or message you've been putting off",
                 "sign up for a class that will help at work or in life"],
        "conj": ["check that all important agreements are in writing",
                 "pick one question you want to understand and read about it a little every day"],
        "hard": ["reread important messages before you send them",
                 "before a conversation that might turn into an argument, write down your three main points"]},
    4: {"soft": ["invite your family to a shared dinner or a walk", "make one change at home that adds coziness"],
        "conj": ["settle one long-standing household question that everyone keeps putting off",
                 "talk with your family about plans that involve housing"],
        "hard": ["before arguing at home, give yourself an hour to cool down",
                 "divide household chores in writing so you don't carry everything yourself"]},
    5: {"soft": ["start the creative project or hobby you've long wanted to try",
                 "plan a date or a meeting that makes you happy"],
        "conj": ["devote one day off entirely to what brings you joy",
                 "show someone your creative work, even if it's unfinished"],
        "hard": ["don't promise anyone more time than you have, even for something pleasant",
                 "if joy has turned into an obligation, change the format of your hobby for a week"]},
    6: {"soft": ["take on the work task you've been putting off", "book the health check-up you've long been planning"],
        "conj": ["rebuild your daily routine so that it has time for movement",
                 "remove one thing from your workday that takes time and brings no benefit"],
        "hard": ["don't take on extra tasks until you finish the current ones",
                 "plan your day with time to spare and take a break every hour"]},
    7: {"soft": ["propose a shared project to a partner or colleague that is good for both of you",
                 "thank the person you work or live with for one specific thing"],
        "conj": ["discuss with a partner or colleague what each of you expects from working together",
                 "review the terms of a joint project and write down what should change"],
        "hard": ["in an argument, first restate the other person's position, then give your own",
                 "don't sign joint agreements in haste; take a day to think"]},
    8: {"soft": ["close one long-standing financial matter or put your documents in order",
                 "talk frankly with someone close about what matters to you"],
        "conj": ["list your shared expenses or commitments and check what has changed",
                 "decide which old habit or thing you're ready to give up"],
        "hard": ["put off decisions about shared money until you have all the facts",
                 "if a conversation about money or trust is coming, start with what you agree on"]},
    9: {"soft": ["apply for the course or trip you've long been thinking about",
                 "talk to someone who knows more than you about something that interests you"],
        "conj": ["choose a new field to study and set aside an hour a week for it",
                 "review your old beliefs and write down what no longer matches reality"],
        "hard": ["check your documents and tickets well ahead of a trip",
                 "don't argue about views if the aim of the conversation is to reach an agreement"]},
    10: {"soft": ["show the people your work depends on a result you're proud of",
                  "send the résumé, application or proposal you've long been preparing"],
         "conj": ["write down the professional goal you want to reach within a year, and the first step",
                  "take on a task that will show what you're capable of"],
         "hard": ["don't promise more at work than you can deliver on time",
                  "before an important work conversation, prepare facts and figures"]},
    11: {"soft": ["propose a shared project to friends or like-minded people",
                  "join a group or community close to you in interests"],
         "conj": ["review your plans for the year and cross out those that are no longer yours",
                  "meet someone who shares your goals"],
         "hard": ["don't agree to shared plans you don't like just to keep company",
                  "if there's tension in a group, talk about the matter, not about people"]},
    12: {"soft": ["plan a day of rest without chores or messages", "help someone quietly, without expecting thanks"],
         "conj": ["write down in the evening the thoughts that keep you awake",
                  "set aside time alone to think about what matters to you now"],
         "hard": ["go to bed on time and don't put rest off for later",
                  "if anxiety doesn't go away, talk to someone you trust"]},
}

FRAGMENT_TABLES = ("RESULT", "MIX", "HOUSE_AREA", "TONE_NOTE", "SUN_FOCUS", "SUN_STEP", "STEP", "ECL_RESULT",
                   "ECL_STEP", "NATAL", "ASPECT_TO", "STATE", "SOLAR_STATE", "ECL_TYPE", "ECL_KIND", "QUIET_EXACT",
                   "SOLAR_POINT_NAME", "VERB", "NEAR", "NEAR_STATION", "ECL_NEAR", "COUNT", "LEADS", "PREV",
                   "NEAR_FAR", "BOTH_SAME", "ECL_WHERE", "LINK_SAME_END", "PAIR_OBJ", "WAS")
