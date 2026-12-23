"""English texts for «Compatibility» (synastry and composite), 22.12.2026. Logic — en_synastry.py.

Same keys and variants as texts_synastry.py (SYN_PAIRS[(point, point)]["conj" | "soft" | "hard"], OUTER_TEXT,
OVERLAY_*[house], COMP_*[sign | house]). Tone as in the whole project: support and a gentle invitation to notice,
no verdicts; a tense aspect isn't «bad compatibility» but the place where a relationship learns and grows.
English names don't decline, so where Ukrainian says «this person» the English text uses the other person's name
when the chart has one ({other} — the name, {others} — the possessive «Emma's»), otherwise «this person».
"""

SYNASTRY_TITLE = "Compatibility"
SYNASTRY_SUMMARY = ("Synastry compares two birth charts: how one person's planets echo the other's, and which areas "
                    "of each other's lives you step into. It's not a forecast or a verdict on the relationship: the "
                    "chart shows what comes easily between you and what needs attention and agreement. It works for "
                    "any relationship — partners, friends, parents and children, colleagues.")

# --- The overall picture -------------------------------------------------------------------------------------
OVERVIEW_TITLE = "The overall picture"
OVERVIEW_INTRO = "In short: the score by Ciro Discepolo's method, and how your elements complement each other."
SCORE_TITLE = "Compatibility score: {score}"
SCORE_TEXT = ("The Italian astrologer Ciro Discepolo suggested counting a few classic links between two charts: Sun "
              "and Moon, Sun and Ascendant, Venus and Mars, and Sun signs in the same modality. The more of these "
              "links there are, the higher the score and the more strongly your charts echo each other. On this "
              "scale your charts have {level}. Discepolo's own names for the levels are “minimal,” “medium,” "
              "“important,” “very important” and “exceptional”: they describe the strength of the astrological link, "
              "not whether the relationship will be happy. The score counts only a few links, so the next steps — "
              "“Links between your planets” and each other's houses — fill in the rest.")
SCORE_LEVEL = {"Minimal": "a weak link", "Medium": "a moderate link", "Important": "a noticeable link",
               "Very Important": "a strong link", "Exceptional": "a very strong link",
               "Rare Exceptional": "an exceptionally strong link"}
SCORE_RULE = {
    "destiny_sign": "Both Sun signs belong to the same modality — you act in life in a similar way (+{points})",
    "sun_sun_major": "Sun and Sun in aspect — your life goals clearly echo each other (+{points})",
    "sun_sun_minor": "Sun and Sun in a softer aspect (+{points})",
    "sun_moon_conjunction": "One person's Sun conjoins the other's Moon — a classic sign of closeness (+{points})",
    "sun_moon_other": "One person's Sun aspects the other's Moon (+{points})",
    "sun_ascendant": "One person's Sun aspects the other's Ascendant (+{points})",
    "moon_ascendant": "One person's Moon aspects the other's Ascendant (+{points})",
    "venus_mars": "Venus and Mars in aspect — mutual attraction (+{points})",
}
SCORE_NONE = "None of the classic links of this method formed between your charts (0 points)."
SCORE_RANGE = ("Without a birth time the score depends on the hour: at different hours it runs from {low} to "
               "{high}; here it's given for the middle of the possible time.")

ELEMENTS_TITLE = "Elements: how you complement each other"
ELEMENTS_LINE = "You: {a}. {Other}: {b}."
ELEMENT_WORD = {"вогонь": "fire", "земля": "earth", "повітря": "air", "вода": "water"}
ELEMENT_SHARE = {
    "вогонь": "You both have a lot of fire: together it's easy to catch fire with an idea and act on it, but it "
              "helps to agree on pauses so you don't rush each other.",
    "земля": "You both have a lot of earth: it's easy for you to build a shared home life and plans, but it helps "
             "to bring a little spontaneity into the relationship.",
    "повітря": "You both have a lot of air: you can talk for hours, but don't forget about feelings and touch too.",
    "вода": "You both have a lot of water: you feel each other deeply, but it helps to put feelings into words so "
            "moods don't build up in silence.",
}
ELEMENT_GIVE = {
    "вогонь": "{More} more fire than {less}. Whoever has more of it brings passion and courage into the "
              "relationship; whoever has less teaches pausing and caution.",
    "земля": "{More} more earth than {less}. Whoever has more of it gives the relationship footing and "
             "practicality; whoever has less brings lightness and new ideas.",
    "повітря": "{More} more air than {less}. Whoever has more of it helps you talk things through and see a "
               "situation from the outside; whoever has less brings the conversation back to feelings and tasks.",
    "вода": "{More} more water than {less}. Whoever has more of it brings sensitivity and warmth; whoever has "
            "less brings calm and clarity when emotions run high.",
}
ELEMENTS_EVEN = ("Your elements are spread in a similar way, with no sharp contrasts: you naturally understand "
                 "each other's rhythm. Your differences show more clearly in the next steps — in the links between "
                 "your planets and in each other's houses.")
YOU_HAVE, OTHER_HAS = "You have", "{Other} has"          # «You have more fire than {other} does»
YOU_LESS, OTHER_LESS = "you do", "{other} does"

# --- Aspects between the charts ------------------------------------------------------------------------------
ASPECTS_TITLE = "Links between your planets"
ASPECTS_INTRO = ("Aspects between the planets of two charts — from the ones that matter most in close "
                 "relationships (Sun, Moon, Venus, Mars, Ascendant) to the rest, and in each group from the most "
                 "exact. Harmonious aspects show what comes easily; tense ones show where you teach each other, and "
                 "that's exactly where a relationship grows most.")
ASPECTS_NONE = "There are no close aspects between the personal planets of your charts."
ASPECTS_NONE_HOUSES = ("There are no close aspects between the personal planets of your charts. The relationship is "
                       "described more by the houses — the “{theirs}” and “{yours}” steps.")
ASPECT_WHO = "You have {a}; {other} has {b}."
ASPECT_TITLE = "{a} (you) → {b} ({other}): {aspect}"
ORB = "Orb {orb}°."
OUTER_TEXT = {
    "Uranus": {
        "conj": "One person's Uranus meets a personal point of the other: around each other you want freedom, "
                "change and sudden decisions. The relationship keeps you lively, and it helps to leave each other "
                "room.",
        "soft": "One person's Uranus supports a personal point of the other: you refresh each other, inspire each "
                "other to try new things and don't put on pressure.",
        "hard": "One person's Uranus strains a personal point of the other: things can get unpredictable, and "
                "stability has to be agreed on. It helps to say honestly how much freedom each of you needs.",
    },
    "Neptune": {
        "conj": "One person's Neptune meets a personal point of the other: there's a lot of tenderness, dreaming "
                "and compassion between you. Now and then it's worth checking dreams against facts so you don't "
                "idealise each other.",
        "soft": "One person's Neptune supports a personal point of the other: you sense each other finely, and "
                "together it's easier to create and dream.",
        "hard": "One person's Neptune strains a personal point of the other: it's easy to misunderstand each other "
                "or leave something unsaid. Direct questions and clear agreements help.",
    },
    "Pluto": {
        "conj": "One person's Pluto meets a personal point of the other: the relationship is deep and strong, and "
                "it noticeably changes you both. It matters that this power doesn't turn into control.",
        "soft": "One person's Pluto supports a personal point of the other: together it's easier to get through "
                "crises and change for the better.",
        "hard": "One person's Pluto strains a personal point of the other: the relationship can bring struggles "
                "for influence and strong emotions. Equal say in decisions and respect for each other's boundaries "
                "help.",
    },
}

# Personal points with each other: SYN_PAIRS[(point, point)][nature]; the key is the pair in SYN_POINTS order
SYN_POINTS = ["Sun", "Moon", "Mercury", "Venus", "Mars", "Jupiter", "Saturn", "Ascendant"]
SYN_PAIRS = {
    ("Sun", "Sun"): {
        "conj": "Your two Suns are conjunct: you have similar goals and a similar way of shining, and you easily "
                "recognise yourselves in each other. It helps to leave each of you room for your own achievements.",
        "soft": "Your two Suns are in harmony: your life goals support each other, and together each of you feels "
                "like yourself.",
        "hard": "Your two Suns are in tension: each of you has your own direction, and at times you want to pull "
                "different ways. The relationship grows when you respect each other's path instead of trying to "
                "convince.",
    },
    ("Sun", "Moon"): {
        "conj": "One person's Sun conjoins the other's Moon — one of the warmest links there is: one of you "
                "inspires, the other gives a feeling of home. You complement each other naturally.",
        "soft": "The Sun and Moon of your charts are in harmony: one person's will and the other's feelings get "
                "along easily, so there's a lot of natural agreement in your life together.",
        "hard": "The Sun and Moon of your charts are in tension: what one of you wants and what the other needs "
                "emotionally don't always match. It helps to ask what each of you needs right now rather than "
                "guess.",
    },
    ("Sun", "Mercury"): {
        "conj": "One person's Sun conjoins the other's Mercury: one of you easily understands and puts into words "
                "what matters to the other. It's easy for you to plan and talk things over together.",
        "soft": "The Sun and Mercury of your charts are in harmony: your conversations inspire you, and you hear "
                "each other's ideas well.",
        "hard": "The Sun and Mercury of your charts are in tension: now and then one person's words hurt the "
                "other's pride. It helps to talk about the matter at hand, not about the person.",
    },
    ("Sun", "Venus"): {
        "conj": "One person's Sun conjoins the other's Venus: there's a lot of liking, warmth and admiration "
                "between you. Together you want to be better and more beautiful.",
        "soft": "The Sun and Venus of your charts are in harmony: you enjoy being together and easily give each "
                "other attention.",
        "hard": "The Sun and Venus of your charts are in tension: the liking is there, but tastes and expectations "
                "can differ. It helps to take an interest in what brings the other person joy.",
    },
    ("Sun", "Mars"): {
        "conj": "One person's Sun conjoins the other's Mars: a lot of energy, excitement and wanting to act "
                "together. It's worth agreeing who leads in what, so you don't compete.",
        "soft": "The Sun and Mars of your charts are in harmony: you fire each other up with resolve and get "
                "things done well together.",
        "hard": "The Sun and Mars of your charts are in tension: arguments about who's right and who's in charge "
                "flare up easily. It helps to channel the energy into a shared goal, a sport or a project.",
    },
    ("Sun", "Jupiter"): {
        "conj": "One person's Sun conjoins the other's Jupiter: one of you believes in the other and helps them "
                "grow. Together there's more optimism.",
        "soft": "The Sun and Jupiter of your charts are in harmony: you're generous with each other and together "
                "see more possibilities.",
        "hard": "The Sun and Jupiter of your charts are in tension: together it's easy to overdo things — promises, "
                "spending, plans. It helps to check what's realistic.",
    },
    ("Sun", "Saturn"): {
        "conj": "One person's Sun conjoins the other's Saturn: the relationship is serious and dependable, and "
                "one of you gives the other structure. It matters that support doesn't turn into control.",
        "soft": "The Sun and Saturn of your charts are in harmony: together it's easier to be responsible and to "
                "build for the long term.",
        "hard": "The Sun and Saturn of your charts are in tension: one of you may feel held back or criticised. "
                "Frank talks about expectations, and praise for what's been done, help.",
    },
    ("Sun", "Ascendant"): {
        "conj": "One person's Sun sits on the other's Ascendant: you notice each other at once, and the connection "
                "is felt from the first meeting.",
        "soft": "The Sun and Ascendant of your charts are in harmony: you easily accept each other's style and look "
                "good together.",
        "hard": "The Sun and Ascendant of your charts are in tension: one person's manner can seem too sharp or "
                "foreign to the other. Time and shared experience smooth out the first impression.",
    },
    ("Moon", "Moon"): {
        "conj": "Your two Moons are conjunct: you have similar emotional needs and a similar idea of comfort. "
                "Together you feel at ease, as if at home.",
        "soft": "Your two Moons are in harmony: you sense each other's mood by intuition and know how to comfort "
                "each other.",
        "hard": "Your two Moons are in tension: each of you needs something different to feel safe. It helps to "
                "say plainly what calms you in particular.",
    },
    ("Moon", "Mercury"): {
        "conj": "One person's Moon conjoins the other's Mercury: it's easy to talk about feelings, and one of you "
                "helps the other name what they feel.",
        "soft": "The Moon and Mercury of your charts are in harmony: talking calms you, and you hear each other "
                "well.",
        "hard": "The Moon and Mercury of your charts are in tension: one person's logic can hurt the other's "
                "feelings. It helps to listen first and explain afterwards.",
    },
    ("Moon", "Venus"): {
        "conj": "One person's Moon conjoins the other's Venus: a lot of tenderness, care and warmth. It's one of "
                "the gentlest links for a close relationship.",
        "soft": "The Moon and Venus of your charts are in harmony: it's cosy being together, and you give care "
                "easily.",
        "hard": "The Moon and Venus of your charts are in tension: each of you shows love in your own way. It's "
                "worth finding out what care means to the other person.",
    },
    ("Moon", "Mars"): {
        "conj": "One person's Moon conjoins the other's Mars: a strong pull and a lot of emotion. Passion sits next "
                "to vulnerability, so it helps to stay gentle.",
        "soft": "The Moon and Mars of your charts are in harmony: one of you inspires action, the other gives "
                "emotional support.",
        "hard": "The Moon and Mars of your charts are in tension: one person's bluntness can touch the other's "
                "feelings. A pause before speaking in an argument helps.",
    },
    ("Moon", "Jupiter"): {
        "conj": "One person's Moon conjoins the other's Jupiter: together your hearts feel lighter, and hope and "
                "generosity appear.",
        "soft": "The Moon and Jupiter of your charts are in harmony: you cheer each other on and feel a sense of "
                "plenty together.",
        "hard": "The Moon and Jupiter of your charts are in tension: emotional expectations can run too high. It "
                "helps to agree on realistic steps.",
    },
    ("Moon", "Saturn"): {
        "conj": "One person's Moon conjoins the other's Saturn: one of you gives the other stability but may seem "
                "reserved with feelings. Warmth is worth showing in words too.",
        "soft": "The Moon and Saturn of your charts are in harmony: the relationship is dependable, something to "
                "lean on in hard times.",
        "hard": "The Moon and Saturn of your charts are in tension: one of you may feel misunderstood or held in. "
                "Patience, thanks and plain words of support help.",
    },
    ("Moon", "Ascendant"): {
        "conj": "One person's Moon sits on the other's Ascendant: it's as if you've known each other for a long "
                "time, and it's easy to be yourselves without masks.",
        "soft": "The Moon and Ascendant of your charts are in harmony: you pick up each other's moods easily, "
                "without words.",
        "hard": "The Moon and Ascendant of your charts are in tension: one person's behaviour may not match what "
                "the other expects. It helps to ask rather than draw conclusions from a first impression.",
    },
    ("Mercury", "Mercury"): {
        "conj": "Your two Mercuries are conjunct: you think alike and understand each other in half a word.",
        "soft": "Your two Mercuries are in harmony: conversations are easy and interesting, and you learn and plan "
                "well together.",
        "hard": "Your two Mercuries are in tension: you think and speak differently, so arguments start over "
                "words. It helps to ask what exactly the other person meant.",
    },
    ("Mercury", "Venus"): {
        "conj": "One person's Mercury conjoins the other's Venus: you enjoy talking, and compliments and tender "
                "words come naturally.",
        "soft": "The Mercury and Venus of your charts are in harmony: you know how to reach agreement gently and "
                "with respect.",
        "hard": "The Mercury and Venus of your charts are in tension: one person's words can sound cold to the "
                "other. It helps to put warmth into the tone, not just into the content.",
    },
    ("Mercury", "Mars"): {
        "conj": "One person's Mercury conjoins the other's Mars: conversations are lively and you make decisions "
                "quickly together, but arguments can get sharp.",
        "soft": "The Mercury and Mars of your charts are in harmony: you're good at turning each other's ideas "
                "into action.",
        "hard": "The Mercury and Mars of your charts are in tension: words easily turn into an argument. It helps "
                "to agree on ground rules: no interrupting and no raised voices.",
    },
    ("Mercury", "Jupiter"): {
        "conj": "One person's Mercury conjoins the other's Jupiter: your conversations widen your outlook, and you "
                "learn a lot from each other.",
        "soft": "The Mercury and Jupiter of your charts are in harmony: you enjoy dreaming together and planning "
                "trips and studies.",
        "hard": "The Mercury and Jupiter of your charts are in tension: one of you sees the details, the other "
                "the big picture. It helps to combine both views rather than argue about whose is right.",
    },
    ("Mercury", "Saturn"): {
        "conj": "One person's Mercury conjoins the other's Saturn: conversations are serious and considered, and "
                "one of you helps the other think more clearly.",
        "soft": "The Mercury and Saturn of your charts are in harmony: you agree well on practical matters and "
                "keep your word.",
        "hard": "The Mercury and Saturn of your charts are in tension: one of you may feel their ideas are being "
                "criticised. It helps to recognise what's valuable first and only then discuss a plan's weak spots.",
    },
    ("Mercury", "Ascendant"): {
        "conj": "One person's Mercury sits on the other's Ascendant: you've found each other interesting from the "
                "first conversation.",
        "soft": "The Mercury and Ascendant of your charts are in harmony: talking is easy, and you quickly find "
                "common ground.",
        "hard": "The Mercury and Ascendant of your charts are in tension: a way of talking can grate. Patience "
                "and humour help.",
    },
    ("Venus", "Venus"): {
        "conj": "Your two Venuses are conjunct: you have similar tastes and values and a similar idea of beauty "
                "and love.",
        "soft": "Your two Venuses are in harmony: you like similar things, and it's easy to relax together.",
        "hard": "Your two Venuses are in tension: your tastes and ways of showing love differ. That can enrich you "
                "if you treat the difference with curiosity.",
    },
    ("Venus", "Mars"): {
        "conj": "One person's Venus conjoins the other's Mars — a classic sign of attraction: there's a lot of "
                "romance and passion between you.",
        "soft": "The Venus and Mars of your charts are in harmony: tenderness and passion blend easily, and you're "
                "good together.",
        "hard": "The Venus and Mars of your charts are in tension: the attraction is strong, but desires and pace "
                "may not match. It helps to talk about them directly and without taking offence.",
    },
    ("Venus", "Jupiter"): {
        "conj": "One person's Venus conjoins the other's Jupiter: the relationship is generous and joyful, and "
                "together you feel like celebrating.",
        "soft": "The Venus and Jupiter of your charts are in harmony: you give each other warmth, support and a "
                "good mood.",
        "hard": "The Venus and Jupiter of your charts are in tension: together it's easy to overdo spending or "
                "promises. It helps to agree on what's enough.",
    },
    ("Venus", "Saturn"): {
        "conj": "One person's Venus conjoins the other's Saturn: the feelings are serious and loyal, and links "
                "like this often last. Don't forget lightness and gifts for no reason.",
        "soft": "The Venus and Saturn of your charts are in harmony: the relationship is stable, and loyalty and "
                "responsibility come naturally.",
        "hard": "The Venus and Saturn of your charts are in tension: one of you may feel short of warmth or "
                "approval. It helps to say out loud what you value in each other.",
    },
    ("Venus", "Ascendant"): {
        "conj": "One person's Venus sits on the other's Ascendant: you find each other attractive and pleasant "
                "from the first meeting.",
        "soft": "The Venus and Ascendant of your charts are in harmony: being together feels easy and graceful, "
                "and you're comfortable together in company.",
        "hard": "The Venus and Ascendant of your charts are in tension: your ideas of style and manners differ. It "
                "helps to accept the difference without trying to remake each other.",
    },
    ("Mars", "Mars"): {
        "conj": "Your two Marses are conjunct: you have a similar temperament and pace. Together there's a lot of "
                "energy, and arguments can run hot.",
        "soft": "Your two Marses are in harmony: you work well as one team and back each other's resolve.",
        "hard": "Your two Marses are in tension: each of you is used to doing things your own way, and competition "
                "starts easily. Dividing areas of responsibility helps.",
    },
    ("Mars", "Jupiter"): {
        "conj": "One person's Mars conjoins the other's Jupiter: together you want to take on big things, travel "
                "and take risks.",
        "soft": "The Mars and Jupiter of your charts are in harmony: you inspire each other to bold and successful "
                "steps.",
        "hard": "The Mars and Jupiter of your charts are in tension: together it's easy to overestimate your "
                "strength. It helps to have a plan and time to spare.",
    },
    ("Mars", "Saturn"): {
        "conj": "One person's Mars conjoins the other's Saturn: one of you wants to act, the other slows down and "
                "checks. Together you're capable of long, thorough work.",
        "soft": "The Mars and Saturn of your charts are in harmony: one person's energy and the other's staying "
                "power combine well in shared tasks.",
        "hard": "The Mars and Saturn of your charts are in tension: one of you may feel held back, the other "
                "pushed. Clear agreements about pace help.",
    },
    ("Mars", "Ascendant"): {
        "conj": "One person's Mars sits on the other's Ascendant: there's a lot of energy and attraction between "
                "you, and together you want to act.",
        "soft": "The Mars and Ascendant of your charts are in harmony: you cheer each other on and give each other "
                "courage.",
        "hard": "The Mars and Ascendant of your charts are in tension: one person's pushiness can irritate the "
                "other. A softer tone and a shared task help.",
    },
    ("Jupiter", "Jupiter"): {
        "conj": "Your two Jupiters are conjunct: you have similar views on life, similar faith and a similar idea "
                "of growth.",
        "soft": "Your two Jupiters are in harmony: you share values and easily support each other's growth.",
        "hard": "Your two Jupiters are in tension: your outlooks differ. That broadens your view if you respect "
                "each other's beliefs.",
    },
    ("Jupiter", "Saturn"): {
        "conj": "One person's Jupiter conjoins the other's Saturn: one of you widens horizons, the other brings "
                "order. Together you're good at long-term plans.",
        "soft": "The Jupiter and Saturn of your charts are in harmony: optimism and good sense balance each other.",
        "hard": "The Jupiter and Saturn of your charts are in tension: one of you wants scope, the other caution. "
                "It helps to look for the middle rather than to win.",
    },
    ("Jupiter", "Ascendant"): {
        "conj": "One person's Jupiter sits on the other's Ascendant: with the other nearby, a person feels more "
                "confident and happier.",
        "soft": "The Jupiter and Ascendant of your charts are in harmony: you bring each other luck and new "
                "opportunities.",
        "hard": "The Jupiter and Ascendant of your charts are in tension: one person's advice can sound preachy to "
                "the other. It helps to share experience only when asked.",
    },
    ("Saturn", "Saturn"): {
        "conj": "Your two Saturns are conjunct: you have a similar attitude to duty and similar life lessons.",
        "soft": "Your two Saturns are in harmony: you understand responsibility and reliability in the same way.",
        "hard": "Your two Saturns are in tension: your ideas of rules and duties differ. It helps to agree on them "
                "in advance.",
    },
    ("Saturn", "Ascendant"): {
        "conj": "One person's Saturn sits on the other's Ascendant: the relationship is serious from the very "
                "start, and one of you feels the other as support — and sometimes as strictness.",
        "soft": "The Saturn and Ascendant of your charts are in harmony: together you feel calm and secure.",
        "hard": "The Saturn and Ascendant of your charts are in tension: one of you may feel constrained around "
                "the other. Warmth, humour and fewer judgements help.",
    },
    ("Ascendant", "Ascendant"): {
        "conj": "Your two Ascendants are conjunct: other people see you in a similar way, and you start new things "
                "in a similar way.",
        "soft": "Your two Ascendants are in harmony: your manners and styles go well together.",
        "hard": "Your two Ascendants are in tension: you approach people and new situations differently. It helps "
                "to see this as complementing each other.",
    },
}

# --- Each other's houses -------------------------------------------------------------------------------------
HOUSES_THEIRS_TITLE = "{Other} in your houses"
HOUSES_THEIRS_INTRO = ("The other person's planets fall into the houses of your chart: this shows which areas of "
                       "your life they bring to life. Houses depend on the exact birth time, so an exact time "
                       "matters here.")
HOUSES_YOURS_TITLE = "You in {others} houses"
HOUSES_YOURS_INTRO = "And here it's the other way round: your planets in the houses of the other person's chart — " \
                     "which areas of their life you bring to life."
OVERLAY_LINE = "{Others} {planets} {verb} in your {nth} house."
OVERLAY_LINE_YOURS = "Your {planets} {verb} in {others} {nth} house."
OVERLAY_ADDS_FIRST = "{Planet} brings {gift} here"
OVERLAY_ADDS_NEXT = "{planet} {gift}"
VERB = ("falls", "fall")
# How the other person touches your house N
OVERLAY_THEIRS = {
    1: "Around {other} you show yourself more visibly: they affect your image, how you feel and the "
       "things you start.",
    2: "{Other} touches your area of money and values: around them you look differently at what you "
       "value, and you may earn or spend together.",
    3: "{Other} livens up your conversations, studies and everyday errands: with them there's a lot of "
       "talk, trips and new thoughts.",
    4: "{Other} touches your sense of home and family: around them you want comfort, and the "
       "relationship can become almost like family.",
    5: "{Other} wakes up your joy, creativity and romance: around them you want to play, fall in love "
       "and create.",
    6: "{Other} affects your everyday life, work and health: around them your habits, routine and daily "
       "tasks change.",
    7: "{Other} lands in your area of partnership: it's natural to see them as a partner, a business "
       "partner or an important mirror.",
    8: "{Other} touches the deep end: trust, intimacy and shared resources. Around them feelings run "
       "stronger and changes go deeper.",
    9: "{Other} widens your outlook: around them you want to learn, travel and look for meaning.",
    10: "{Other} affects your career and reputation: they may support your ambitions or become a "
        "reference point.",
    11: "{Other} becomes part of your dreams and your circle of friends: around them it's easier to see "
        "the future and find kindred spirits.",
    12: "{Other} touches your inner world: a lot happens without words, and the connection feels subtle, at times "
        "beyond explaining.",
}
# How you touch the other person's house N
OVERLAY_YOURS = {
    1: "Around you, {other} shows themselves more visibly: you affect how they feel and the things "
       "they start.",
    2: "You touch {others} area of money and values: around you they look differently at what "
       "they value.",
    3: "You liven up {others} conversations, studies and everyday errands: with you there's a lot of talk and new "
       "thoughts.",
    4: "You touch {others} sense of home and family: around you they can feel as cosy as at home.",
    5: "You wake up {others} joy, creativity and romance: around you they want to play and create.",
    6: "You affect {others} everyday life, work and health: around you their habits and routine "
       "change.",
    7: "You land in {others} area of partnership: they naturally see you as a partner, a business "
       "partner or an important mirror.",
    8: "You touch {others} deep end: trust, intimacy and shared resources. Around you their "
       "feelings run stronger.",
    9: "You widen {others} outlook: around you they want to learn, travel and look for meaning.",
    10: "You affect {others} career and reputation: you may support their ambitions or become a "
        "reference point.",
    11: "You become part of {others} dreams and circle of friends: around you it's easier for them to "
        "see the future.",
    12: "You touch {others} inner world: a lot happens without words, and the connection feels subtle.",
}
HOUSES_THEIRS_GRID_TITLE = "{Others} planets in your houses"
HOUSES_YOURS_GRID_TITLE = "Your planets in {others} houses"
HOUSES_NONE = "None of the personal planets falls in the houses of this chart."
HOUSES_NONE_NOTIME = {False: "Without your birth time your chart has no houses, so we can't say which of your houses "
                             "{others} planets fall in.",
                      True: "Without {others} birth time their chart has no houses, so we can't say which of their "
                            "houses your planets fall in."}
NO_TIME_NOTE = ("{who}: without a birth time there are no houses, no Ascendant and no Moon aspects, so they're not "
                "in the compatibility reading either; only the aspects that hold at any hour of birth are shown.")
NO_TIME_WHO = {"you": "You", "both": "You and {other}", "other": "{Other}"}

# --- The composite: the couple as a chart of its own ---------------------------------------------------------
COMPOSITE_TITLE = "Composite: your couple as a whole"
COMPOSITE_INTRO = ("A composite is a separate chart of the relationship itself. The library takes the midpoint "
                   "between the same planets of the two charts (for example, halfway between one chart's Sun and "
                   "the other's) and builds the houses the same way. Synastry shows how you affect each other; the "
                   "composite shows what your “us” becomes: its purpose, mood and style.")
COMP_UNAVAILABLE = ("The composite couldn't be built for this pair: one of the charts is for a birth beyond the "
                    "Arctic Circle, where the chosen house system doesn't exist, so the two charts' houses were "
                    "calculated with different systems. The other compatibility steps don't depend on this. To get "
                    "a composite, choose the Equal or Whole Sign house system for both charts.")
COMP_NOTIME = ("A composite can't be built when either person's birth time is unknown: the couple's Ascendant and "
               "houses are unknown, and the Moon's midpoint shifts by several degrees over the day.")
COMPOSITE_WHEEL_NOTE = "Composite chart: each planet stands halfway between yours and {others}."
COMP_SUN_TITLE = "The couple's Sun {sign_loc}, {nth} house"
COMP_MOON_TITLE = "The couple's Moon {sign_loc}, {nth} house"
COMP_ASC_TITLE = "The couple's Ascendant {sign_loc}"
COMP_HOUSE_LINE = "The couple's Sun is in the {nth} house of the composite."
COMP_MOON_HOUSE = "You feel closest to each other {scene}."
COMP_SUN = {
    "Ari": "The heart of your relationship is movement and starting new things. Together you want to act, compete "
           "and discover; the couple stays alive as long as it has a challenge and a shared goal.",
    "Tau": "The heart of your relationship is stability and shared well-being. Together you're good at building a "
           "home, saving and enjoying simple things, and the couple's value lies in being dependable.",
    "Gem": "The heart of your relationship is conversation and curiosity. Together you have plenty to talk about, "
           "learn and explore; the couple stays alive as long as there's a lot of talk and new impressions.",
    "Can": "The heart of your relationship is care and a sense of home. Together you create a shelter where each "
           "of you belongs; the couple is held together by emotional closeness.",
    "Leo": "The heart of your relationship is joy, creativity and generosity. Together you want to shine, "
           "celebrate and admire each other; the couple grows on recognition and warmth.",
    "Vir": "The heart of your relationship is shared work and care in the small things. Together you're good at "
           "running daily life, helping each other and improving what you have.",
    "Lib": "The heart of your relationship is partnership and balance. Together you look for harmony, fairness and "
           "beauty; the couple is held together by the ability to agree.",
    "Sco": "The heart of your relationship is depth and trust. Together you go through strong experiences and "
           "change; the couple is held together by honesty and devotion.",
    "Sag": "The heart of your relationship is the search for meaning, and adventure. Together you want to travel, "
           "learn and dream; the couple grows when it shares a horizon.",
    "Cap": "The heart of your relationship is shared goals and responsibility. Together you build something "
           "lasting; the couple is held together by reliability and respect for each other's effort.",
    "Aqu": "The heart of your relationship is friendship and freedom. Together it's good to be yourselves and to "
           "share ideas and friends; the couple stays alive as long as each of you has room.",
    "Pis": "The heart of your relationship is compassion and a subtle bond. Together you sense each other without "
           "words and dream; the couple is held together by tenderness and acceptance.",
}
COMP_MOON = {
    "Ari": "Emotionally the couple is quick and hot: feelings flare up and pass just as fast. It helps not to hold "
           "grudges and to make up quickly.",
    "Tau": "Emotionally the couple is calm and steady: you feel cosy together, and shared rituals — food, walks, "
           "touch — give a sense of safety.",
    "Gem": "Emotionally the couple lives on conversation: feelings get easier once they've been talked through. "
           "It matters not to let talking replace the feeling itself.",
    "Can": "Emotionally the couple is deeply attached: you need a home, care and a sense of “we belong.” It "
           "matters to stay tactful, because hurt is felt strongly.",
    "Leo": "Emotionally the couple is warm and generous: it matters to feel valued and noticed. Words of thanks "
           "and shared joys help.",
    "Vir": "Emotionally the couple shows love through deeds: help, care, small tasks. It's worth not letting care "
           "turn into criticism.",
    "Lib": "Emotionally the couple seeks peace and harmony: you dislike quarrels. Still, it matters to talk about "
           "awkward things, so the peace isn't only on the surface.",
    "Sco": "Emotionally the couple is deep and passionate: feelings are strong, and trust is what matters most. "
           "Openness without control helps.",
    "Sag": "Emotionally the couple is optimistic and free: trips, laughter and new impressions lift the mood. "
           "It's worth not avoiding serious talks.",
    "Cap": "Emotionally the couple is reserved and dependable: feelings show through loyalty and responsibility. "
           "It's worth saying them out loud more often.",
    "Aqu": "Emotionally the couple is friendly and free: respect for each other's space matters to you. It's "
           "worth not forgetting warmth and closeness.",
    "Pis": "Emotionally the couple is sensitive and attuned: you sense each other's mood without words. It matters "
           "to keep boundaries, so you don't dissolve into each other.",
}
COMP_ASC = {
    "Ari": "From the outside your couple looks energetic and bold: together you're quick to take on new things.",
    "Tau": "From the outside your couple looks calm and dependable: people feel at ease around you.",
    "Gem": "From the outside your couple looks sociable and lively: together you easily meet people and talk.",
    "Can": "From the outside your couple looks warm and homely: you're like a family even to others.",
    "Leo": "From the outside your couple is bright and noticeable: together you draw attention and know how to "
           "celebrate.",
    "Vir": "From the outside your couple looks organised and caring: together you're helpful and careful.",
    "Lib": "From the outside your couple looks harmonious and attractive: you know how to be together in company.",
    "Sco": "From the outside your couple looks deep and a little mysterious: you keep a lot of what matters "
           "between yourselves.",
    "Sag": "From the outside your couple looks open and cheerful: together you go looking for adventure.",
    "Cap": "From the outside your couple looks serious and dependable: people see you as a solid partnership.",
    "Aqu": "From the outside your couple looks unusual and free: together you're not like anyone else.",
    "Pis": "From the outside your couple looks gentle and romantic: people feel calm around you.",
}
COMP_HOUSE = {
    1: "Your couple itself is the main theme: the relationship visibly changes you both and how others see you.",
    2: "The couple lives most through shared resources: money, possessions, daily life and shared values.",
    3: "The couple lives most through conversation, study, trips and everyday contact.",
    4: "The couple lives most through home and family: a shared home, comfort and family traditions.",
    5: "The couple lives most through joy: creativity, romance, leisure and perhaps children.",
    6: "The couple lives most through everyday life: shared work, routine, looking after each other's health.",
    7: "The couple lives most through the partnership itself: agreements, equality and shared decisions.",
    8: "The couple lives most through depth: trust, intimacy, shared finances and changes you go through "
       "together.",
    9: "The couple lives most through a shared outlook: travel, study and the search for meaning.",
    10: "The couple lives most through shared goals in the world: career, status and what you achieve together.",
    11: "The couple lives most through friendship and community: friends, kindred spirits and plans for the "
        "future.",
    12: "The couple lives most quietly, on the inside: a lot of what matters happens without witnesses or words.",
}
COMP_FULL_TITLE = "The couple's busiest house: the {nth}"
COMP_FULL_LINE = "The {nth} house of the composite holds {planets}."
COMP_PLANET_TITLE = "The couple's {planet} {sign_loc}, {nth} house"
COMP_PLANET_LINE = {
    "Mercury": "You talk and reach agreements {style}; you consult each other most often {scene}.",
    "Venus": "Tenderness and love show in the couple {style}; warmth comes through most easily {scene}.",
    "Mars": "The couple's shared energy and arguments run {style}; the most energy shows {scene}.",
    "Saturn": "The couple's responsibilities and lessons show {style}; the most effort is needed {scene}.",
}
COMP_SUN_MOON_TITLE = "The couple's Sun and Moon: {aspect}"
COMP_SUN_MOON = {
    "conj": "The couple's Sun and Moon are conjunct: the purpose of the relationship and its feelings coincide, so "
            "the couple is whole and easily knows what it wants.",
    "soft": "The couple's Sun and Moon are in harmony: what you strive for together and what you need emotionally "
            "support each other.",
    "hard": "The couple's Sun and Moon are in tension: shared goals and emotional needs sometimes pull different "
            "ways. It helps to check regularly what each of you expects from the relationship.",
}
COMP_CARDS = {"Sun": "The couple's Sun", "Moon": "The couple's Moon", "Ascendant": "The couple's Ascendant"}

# --- The step's summary tiles --------------------------------------------------------------------------------
GLANCE = ("Compatibility score", "Links between planets", "Harmonious / tense", "Conjunctions")

# --- «Why this?» ---------------------------------------------------------------------------------------------
WHY_ELEMENTS_YOU = "Your elements: {line}"
WHY_ELEMENTS_OTHER = "{Others} elements: {line}"
WHY_HOUSE = "{Others} {planet}: {pos}, between the cusps of your {nth} house ({c1}) and {nth2} house ({c2})"
WHY_HOUSE_YOURS = "Your {planet}: {pos}, between the cusps of {others} {nth} house ({c1}) and {nth2} house ({c2})"
WHY_COMP = "The couple's {planet}: {pos} — the midpoint of yours ({a}) and {others} ({b})"
WHY_RULE_ASPECT = "aspects between the two charts with the library's orbs; Uranus, Neptune and Pluto only to " \
                  "personal points and within 3°"
WHY_RULE_COMP = "the composite is built from the midpoints of the two charts"
