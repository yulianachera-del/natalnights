"""«Planets in signs and houses» in English (stage 4 of the English version, part 4, 21.12.2026).

The same pieces as the Ukrainian step (interpret.planets_reading, texts_core, texts_practice): a planet in its sign
(PLANET_IN — Mercury to Saturn and the North Node; for Uranus, Neptune, Pluto, Chiron and Lilith — what the point is
plus the style of the sign), the house (HOUSE_IN — Mercury to Pluto; for the other points — the area of the house),
dignity, retrograde motion, the closest aspect, the houses the planet rules and a practical step (HOUSE_STEP).
Keys are the Ukrainian ones: planets by attribute («mercury»), signs «Ari»…, houses 1–12.
"""

TITLE = "Planets in signs and houses"
INTRO = ("A sign describes how a planet acts — its style. A house shows where in life it acts most of all. Read them "
         "together: the same planet looks different in different signs and houses.")

NAME = {"mercury": "Mercury", "venus": "Venus", "mars": "Mars", "jupiter": "Jupiter", "saturn": "Saturn",
        "uranus": "Uranus", "neptune": "Neptune", "pluto": "Pluto", "mean_north_lunar_node": "North Node",
        "chiron": "Chiron", "mean_lilith": "Lilith"}
ITEM_TITLE = "{name} {loc}"
ITEM_TITLE_HOUSE = "{name} {loc}, {nth} house"

# What the point is — the first sentence where there's no text for the planet in its sign
ABOUT = {
    "uranus": "Uranus is the need for freedom, renewal and the right to be yourself, even if that's unusual.",
    "neptune": "Neptune is imagination, compassion and a fine sense of what can't be measured.",
    "pluto": "Pluto is deep power and the ability to renew yourself after the hardest changes.",
    "chiron": "Chiron is a sore spot whose pain can, in time, become a source of wisdom and compassion for others.",
    "mean_lilith": "Lilith (the Black Moon) stands for desires and sides of yourself you may be used to hiding.",
}
SIGN_LINE = "{Loc} this energy shows itself {style}."
GENERATIONAL_NOTE = ("This planet stays in one sign for a long time, so the sign describes your generation more than "
                     "you, and it's the house that carries the personal meaning.")
RETRO_NOTE = ("The planet is retrograde: its energy is turned more inwards, so you often come back to these themes "
              "and rethink them at your own pace.")

# The house: «In the 3rd house, …» + HOUSE_IN; for the North Node, Chiron and Lilith — HOUSE_AREA
HOUSE_LINE = "In the {nth} house, {text}"
HOUSE_AREA_LINE = "The {nth} house directs this towards {area}."

# The closest aspect (orb up to 6°)
TIGHT_LINE = "{Whose} closest aspect in your chart is {a} {label} with {other} (orb {orb}°), {tail}."
WHOSE = {"mean_north_lunar_node": "The North Node's"}          # the rest: NAME + «'s»
ARTICLE = {"opposition": "an"}                                 # the rest: «a»
TIGHT_TAIL = {"conj": "so the two energies work as one",
              "soft": "so there's natural support here that you can lean on",
              "hard": "so this theme lives with tension and grows through conscious choices"}
# Houses the planet rules (by the sign on the cusp)
RULES_ONE = ("In your chart, {planet} also rules the {nth} house ({topic}), so this area depends on the state of "
             "this planet too.")
RULES_MANY = ("In your chart, {planet} also rules the {houses} houses, so these areas depend on the state of this "
              "planet too.")
RULES_TRADITION = "by traditional rulership"
PRACTICE = "In practice: {step}."

# The North Node, Chiron and Lilith: the scene of the house + a step
POINT_LIFE = {
    "mean_north_lunar_node": "you grow most of all {scene}: new steps feel unfamiliar there, but they move you forward",
    "chiron": "the sore spot is touched most often {scene}, and that's exactly where your experience later helps "
              "other people most",
    "mean_lilith": "hidden strength is easiest to notice {scene}: there you want more than is “the done thing”",
}
POINT_STEP = {
    "mean_north_lunar_node": "in this area, take one step that's unusual for you at a time, even when an old habit "
                             "pulls you back",
    "chiron": "talk about what hurts in this area with people you trust, instead of putting up with it in silence",
    "mean_lilith": "notice the desires you feel ashamed of here, and ask yourself what real need they carry",
}

# A planet in a sign
PLANET_IN = {
    "mercury": {
        "Ari": "You think fast and speak directly: decisions come in an instant, and an argument fires you up. It "
               "helps now and then to give a thought a few minutes to catch up with your words; then your "
               "directness sounds even more convincing.",
        "Tau": "You think unhurriedly and thoroughly. You need time to weigh everything up, but your conclusions are "
               "practical and reliable. Your pace of thinking isn't slowness but depth.",
        "Gem": "You have a lively, curious mind: you learn easily, switch between topics and love conversation and "
               "news. It helps to have a place to keep your thoughts, so that something whole grows out of many "
               "ideas.",
        "Can": "You think with your heart and remember what touched you. Your words are warm and vivid, and your mood "
               "colours your judgement. It's worth noticing when your thoughts are fed by anxiety, and then giving "
               "yourself time to calm down.",
        "Leo": "You speak confidently and vividly, and you can tell a story so that people listen. It helps to leave "
               "room in a conversation for other people's stories too: your voice doesn't get any quieter for it.",
        "Vir": "You have a precise, analytical mind: you notice details and can explain complicated things simply. "
               "It's worth making sure that an eye for mistakes doesn't turn into unease — not everything needs "
               "fixing.",
        "Lib": "You weigh up all the pros and cons and look for a fair solution; you speak tactfully and negotiate "
               "well. When a choice is hard, it helps to ask yourself not “what's right?” but “what will feel good "
               "to me?”",
        "Sco": "Your mind is penetrating: you see hidden motives, can keep a secret, and your words hit the mark. "
               "This depth helps others when you share it with warmth.",
        "Sag": "You think broadly and love big ideas, study and travel; you speak openly and inspire people. It helps "
               "now and then to come down from the big picture to the details: there are discoveries there too.",
        "Cap": "You think soberly and step by step, value the concrete and plan ahead, so your words carry weight. "
               "It's worth allowing yourself light conversations with no purpose too: they feed the mind as well.",
        "Aqu": "You think in an original, independent way; you're drawn to the new and unconventional, and your own "
               "truth matters more to you than any authority. It helps to share your ideas so that others can keep "
               "up with your thinking.",
        "Pis": "You think in images and feelings; you have a rich imagination and good intuition. It's worth writing "
               "down what matters and checking the facts: then your sensitivity becomes a precise tool.",
    },
    "venus": {
        "Ari": "You fall in love quickly and love to win someone over, and in relationships you need a spark and "
               "honesty. It helps to notice what comes after the first rush: that's where a different, deeper joy "
               "begins.",
        "Tau": "You love faithfully and physically — through touch, comfort, good food and gifts — and stability and "
               "beauty matter to you. This loyalty is a gift as long as it doesn't turn into a fear of change.",
        "Gem": "In love, conversation matters most to you: you're drawn to clever, witty people. It helps to notice "
               "that besides interesting talk, you also need quiet and warmth beside you.",
        "Can": "You love tenderly and caringly; you need closeness and a sense of family, and you hold on to hurt for "
               "a long time. It's worth learning to talk about your feelings before they grow heavy.",
        "Leo": "You love generously and beautifully; you need to admire your partner and to feel that they're proud "
               "of you. It helps to remember that love also shows in ordinary, unnoticed things.",
        "Vir": "You show love through care and deeds rather than grand words, and you can be demanding of yourself "
               "and others. It's worth letting yourself be loved not for being useful, but just because.",
        "Lib": "You're made for partnership: you value harmony, good manners and beauty, and you know how to be "
               "liked. It helps to notice where you give yourself up for the sake of peace, because real harmony "
               "rests on both people being honest.",
        "Sco": "You love deeply and never by halves; you need complete trust, and betrayal is hard for you to "
               "forgive. This strength of feeling becomes a support wherever it's safe to be vulnerable.",
        "Sag": "In love you need freedom and shared adventures, and you're drawn to someone you can grow with. It "
               "helps to notice that closeness doesn't take freedom away — it can become one more space for it.",
        "Cap": "You take feelings seriously and don't rush to open up; you value reliability and relationships built "
               "to last. It's worth allowing yourself carefree moments too: love isn't only a duty.",
        "Aqu": "In relationships you need friendship and personal space; you're drawn to unusual people, and control "
               "pushes you away. It helps to notice that closeness and freedom can live together.",
        "Pis": "You love selflessly and romantically; you sympathise easily and tend to idealise the people you love. "
               "It matters to see a person as they really are, and not to forget your own needs.",
    },
    "mars": {
        "Ari": "You act quickly, boldly and head-on; you have plenty of energy and love to be first. It helps to have "
               "things to do where this drive can pour out, and to notice when it needs a rest.",
        "Tau": "You're slow to get going, but once you move, you keep going stubbornly to the end; you're hard to "
               "anger and hard to stop. Your stamina is a resource as long as you notice in time when stubbornness "
               "no longer serves you.",
        "Gem": "Your energy goes into words, ideas and several things at once; you're quick and resourceful. It helps "
               "now and then to see one thing through to the end: then your energy doesn't scatter.",
        "Can": "You act according to your mood and defend your own people most fiercely, but you often keep anger "
               "inside. It's worth finding safe ways to express it, so this strength doesn't turn against you.",
        "Leo": "You act on a grand scale and at full strength, and the chance to lead others fires you up. It helps "
               "to notice when you act from the heart and when you're proving something to others: the first gives "
               "you more strength.",
        "Vir": "You work carefully and methodically, without fuss, and put your energy into usefulness and quality. "
               "It's worth keeping an eye on tiredness: your conscientiousness needs rest too.",
        "Lib": "You act through agreement and cooperation, stand up for fairness and avoid open conflict. It helps to "
               "remember that an honest “no” can also be a sign of respect for the relationship.",
        "Sco": "You have great inner strength and endurance: you act strategically and don't back down. This "
               "strength serves you best when you choose what's worth fighting for and what you can let go.",
        "Sag": "You're driven by enthusiasm and a big goal; you love movement, sport and adventure. It helps to break "
               "big plans into steps: then inspiration makes it all the way to a result.",
        "Cap": "You act with discipline and good sense, and you can work for a long time towards a goal. It's worth "
               "remembering that rest doesn't take strength away — it gives it back.",
        "Aqu": "You do things your own way and can't stand being forced; your energy is at its highest where there's "
               "an idea and like-minded people. It helps to notice the difference between fighting for freedom and "
               "resisting for the sake of it.",
        "Pis": "Your energy changes and depends on inspiration: you act gently and intuitively, and best of all for a "
               "dream or to help others. It's worth saving your strength and noticing when a “yes” to others means "
               "a “no” to yourself.",
    },
    "jupiter": {
        "Ari": "You grow through bold beginnings and initiative, and self-belief opens doors for you. It helps to "
               "notice when it's worth stopping to weigh things up before you jump.",
        "Tau": "You grow through patience and the ability to enjoy life. Abundance comes when you trust your own pace "
               "and value what you already have.",
        "Gem": "You grow through learning, conversation and new acquaintances, and opportunities often come through "
               "information and people. It helps to choose a few main directions, so that breadth bears fruit.",
        "Can": "Your support and your source of growth are family, home and caring for others. You know how to create "
               "a warmth in which people flourish, and that warmth comes back to you.",
        "Leo": "You grow when you create and share yourself generously, and that big-heartedness draws people and "
               "opportunities to you. It helps to remember that generosity doesn't need a stage.",
        "Vir": "You grow through skill and useful work, and luck comes where you keep improving. It's worth noticing "
               "and celebrating what you've already achieved, not only what lies ahead.",
        "Lib": "You grow through relationships, cooperation and the ability to reach agreement. Fairness and beauty "
               "are your path to meaning, and good partnerships widen your world.",
        "Sco": "You grow through deep change and honesty with yourself, and you come out of every crisis wiser. You "
               "may be drawn to psychology, research or anything that lies beneath the surface.",
        "Sag": "You're an optimist and a seeker of meaning who grows through travel, study and a broad view of the "
               "world. Your faith in the good is a strength that helps other people too.",
        "Cap": "You grow slowly but surely: through discipline, responsibility and work. Luck comes as a well-earned "
               "result, and that's why it lasts.",
        "Aqu": "You grow through new ideas, friends and shared projects. You're lucky where independence and an eye "
               "on the future are needed.",
        "Pis": "You grow through compassion, faith and creative work. Intuition shows you the way, and generosity to "
               "others comes back as kindness.",
    },
    "saturn": {
        "Ari": "Your path to maturity is learning to act on your own and, at the same time, patiently. At first a "
               "fear of making mistakes may hold back your initiative, but over the years a calm courage comes.",
        "Tau": "Your path to maturity has to do with a sense of your own worth and a material footing. Security is "
               "built gradually, and every step makes you surer of yourself.",
        "Gem": "Your path to maturity lies in focused thinking and precise words. Learning or communication may not "
               "have come easily at first, but in time your mind becomes deep and reliable.",
        "Can": "Your path to maturity is emotional security. Showing your feelings or asking for support may not be "
               "easy, but the support you gradually build inside yourself becomes very strong.",
        "Leo": "Your path to maturity is allowing yourself to be yourself and to be seen. Confidence comes through "
               "your own projects, and over the years it becomes real rather than for show.",
        "Vir": "You're responsible and precise. Your path to maturity is finding a measure in what you demand of "
               "yourself, so conscientiousness doesn't turn into anxiety.",
        "Lib": "You take commitments and fairness seriously. Relationships may come together more slowly, but you can "
               "rely on them.",
        "Sco": "Your path to maturity is trust and the ability to let go of control. You're resilient in a crisis, "
               "and you gradually learn not to fear closeness.",
        "Sag": "Your beliefs have been hard-won and tested by experience. You don't take truths on faith, and that's "
               "exactly why your view of the world becomes a support.",
        "Cap": "You're disciplined and ready to work for a long time towards a goal. Your path to maturity is to "
               "remember rest and feelings on the way to the top.",
        "Aqu": "Your path to maturity is combining freedom with responsibility. You think in systems and can turn "
               "new ideas into useful work.",
        "Pis": "Your path to maturity is giving shape to feelings and setting limits where you'd like to dissolve. A "
               "creative or spiritual practice becomes your support.",
    },
    "mean_north_lunar_node": {
        "Ari": "Your direction of growth is independence and courage. You may be used to looking to others; a step "
               "taken in your own name gives you back your strength.",
        "Tau": "Your direction of growth is calm, simplicity and relying on yourself. The stability you build with "
               "your own hands gives you more than a life that lurches from one crisis to the next.",
        "Gem": "Your direction of growth is curiosity and the ability to listen. A question asked with genuine "
               "interest opens up more than a ready-made answer.",
        "Can": "Your direction of growth is closeness and care. Allowing yourself feelings and a home matters just as "
               "much as achievements in the world.",
        "Leo": "Your direction of growth is creativity and the courage to be noticed. It's worth trusting your own "
               "heart rather than dissolving into the crowd.",
        "Vir": "Your direction of growth is practical work and useful skills. A small step every day brings a dream "
               "closer than waiting for a miracle.",
        "Lib": "Your direction of growth is cooperation and the ability to hear the other person. A solution that's "
               "good for both of you is often stronger than a victory on your own.",
        "Sco": "Your direction of growth is depth and a readiness for change. Trust and the ability to let go of the "
               "old open up new strength.",
        "Sag": "Your direction of growth is a broad view, faith and the search for meaning. It's worth trusting your "
               "intuition rather than drowning in details.",
        "Cap": "Your direction of growth is responsibility and goals of your own. By relying on yourself, you build "
               "something of your own in the outside world.",
        "Aqu": "Your direction of growth is shared work and looking to the future. Being part of a team of "
               "like-minded people can bring you more joy than personal fame.",
        "Pis": "Your direction of growth is trust in life, compassion and spirituality. You can allow yourself less "
               "control and more gentleness.",
    },
}

# A planet in a house — after «In the 3rd house, »
HOUSE_IN = {
    "mercury": {
        1: "you're quick-witted and sociable; a thought quickly becomes a word, and people see you as a bright, "
           "lively person.",
        2: "your mind is practical; knowledge, words and business sense help you earn.",
        3: "you're a born conversationalist; learning, writing and reaching agreements come easily and bring you "
           "joy.",
        4: "you think a lot about home and family; conversations with your family and memories help you understand "
           "yourself.",
        5: "your mind is creative and playful; words, humour, games and time with children fill you up.",
        6: "you think like an organiser and notice details; it's worth making sure that looking after the small "
           "things doesn't take away your peace of mind.",
        7: "you need a partner you can talk to; you think best in dialogue.",
        8: "your mind is a researcher's; you're interested in psychology, secrets and everything hidden from view.",
        9: "you're captivated by big ideas, languages and faraway countries; you keep learning all your life, and "
           "it keeps you young.",
        10: "your words and knowledge work for your career; people know you as someone who can explain things and "
            "reach an agreement.",
        11: "you have many acquaintances and shared ideas; you easily find common ground in a group and think about "
            "the future.",
        12: "many thoughts stay unspoken; you think intuitively, and a journal or quiet helps you hear them.",
    },
    "venus": {
        1: "you're friendly and attractive; you know how to be liked and have a natural sense of taste.",
        2: "you love beautiful, well-made things; comfort matters to you, and you know how to attract abundance.",
        3: "you're pleasant to talk to; warm ties with the people around you and a kind word bring you joy.",
        4: "you love your home and fill it with beauty; family is a source of harmony.",
        5: "you're romantic and creative; falling in love, art and fun fill you up.",
        6: "a pleasant atmosphere at work matters to you; you show love through care in small things.",
        7: "relationships are at the centre of your life; you can build a harmonious partnership as long as you "
           "remember yourself too.",
        8: "you long for deep closeness; your feelings are strong, and trust matters more to you than ease.",
        9: "you're drawn to other cultures and to people with a broad outlook; love may come from far away.",
        10: "your charm helps your career; beauty, art or working with people may become your calling.",
        11: "you have many friends, and friendship easily turns into attraction; shared projects bring you joy.",
        12: "you love quietly and devotedly; you find joy in solitude, creative work and helping others.",
    },
    "mars": {
        1: "you're energetic and decisive and act at once; it helps to have work where this strength can unfold.",
        2: "you work hard to earn and stand up for your independence; money is a way for you to feel your strength.",
        3: "you have a sharp tongue and a quick mind; an argument fires you up, and a pause before you answer makes "
           "your answer stronger.",
        4: "a lot of your energy goes into home and family; you know how to build and protect what's yours, and "
           "things can get heated at home now and then.",
        5: "you're passionate in love, creative work and sport; you need passion and vivid experiences.",
        6: "you're hard-working and tireless; it matters to make sure work doesn't take all your strength.",
        7: "you're drawn to strong partners, and relationships can be stormy; an honest argument can help you "
           "understand each other better.",
        8: "you have a powerful will and a passionate nature; you act well in a crisis and can fight to the end.",
        9: "you defend your beliefs with fire; roads, adventures and new knowledge call to you.",
        10: "you're ambitious and persistent in your career; you need a goal you want to give your all for.",
        11: "you can rally people around a shared goal; the energy of a group inspires you.",
        12: "you don't always show your anger; it's good to channel your strength into inner work, sport or helping "
            "others.",
    },
    "jupiter": {
        1: "you're optimistic and big-hearted; people are drawn to you, and life often gives you good chances.",
        2: "you're lucky with material matters; you share generously, and it's worth remembering moderation in "
           "spending.",
        3: "learning and communication come easily to you; good opportunities come through acquaintances and trips.",
        4: "your luck is tied to home and family; the people close to you can be a great support.",
        5: "you're lucky in creative work and love; children, hobbies and the joy of living bring a lot of good.",
        6: "you're lucky in your work; work satisfies you when it has meaning.",
        7: "you're lucky with partners; relationships and cooperation widen your opportunities.",
        8: "shared resources and the support of people close to you help you; you come out of crises stronger.",
        9: "travel, study and philosophy are a source of growth for you; you may be lucky abroad and in education.",
        10: "you're lucky in your career and public life; you can win recognition and authority.",
        11: "you have many friends and supporters; plans often come true thanks to people's help.",
        12: "you seem to have an invisible protection; strength and wisdom come through solitude, faith and helping "
            "others.",
    },
    "saturn": {
        1: "you're serious and reserved, and may have grown up early; your self-confidence grows over the years.",
        2: "money comes through work and thrift; you learn to value yourself whatever your income.",
        3: "you think thoroughly and speak with care; what once came hard becomes your strength.",
        4: "you feel responsible for your family; you build your own support yourself, and it's very strong.",
        5: "it can be hard for you to relax and simply enjoy yourself; allowing yourself to play becomes part of "
           "your maturity.",
        6: "you're very responsible at work; it matters to look after your health and not overload yourself.",
        7: "you take relationships seriously; partnership may come later, but it will be reliable.",
        8: "you're careful with trust and closeness; crises toughen you and make you wiser.",
        9: "your beliefs are measured and tested by experience; study takes effort but gives you depth.",
        10: "you're ready to work for a long time for your place in the world; success comes gradually, but it "
            "lasts.",
        11: "you have few friends, but they're tried and true; dreams come true through patience and a plan.",
        12: "you may carry hidden fears or an excessive sense of duty; quiet and inner work help you let them go.",
    },
    "uranus": {
        1: "you're independent and unlike anyone else; you need the freedom to be yourself.",
        2: "your income may change sharply; unconventional ways of earning often suit you.",
        3: "you have an original mind and unexpected ideas; your surroundings and interests often change.",
        4: "there can be a lot of change in your home life; you need freedom even in your own home.",
        5: "in love and creative work you look for the unusual; passions flare up suddenly.",
        6: "unconventional work with flexible hours suits you; monotony wears you out.",
        7: "you need free, unusual relationships; a partnership holds together through respect for each other's "
           "space.",
        8: "life changes sharply more than once, and you know how to start over.",
        9: "you have an independent outlook; travel and study bring unexpected discoveries.",
        10: "your career may be unconventional; a profession where you can innovate suits you.",
        11: "you have unusual friends and bold plans; you feel at home among innovators.",
        12: "your longing for freedom is hidden deep; sudden insights come when you're alone.",
    },
    "neptune": {
        1: "you're sensitive and dreamy and easily pick up other people's moods; it matters to protect your own "
           "boundaries.",
        2: "you're not very practical about money; clarity in your finances protects you from disappointment.",
        3: "you think in images and have a rich imagination; your words can be poetic, and it's worth checking them "
           "for accuracy.",
        4: "you dream of home as a quiet refuge; there may be something unspoken in your family history.",
        5: "you're romantic and creatively gifted; in love you may tend to idealise.",
        6: "work where you can help or create suits you; a routine and looking after your body matter a lot.",
        7: "you look for the ideal partner; honesty helps you see the real person and love them.",
        8: "you have strong intuition and an interest in the hidden; clarity and caution help with shared money.",
        9: "you're drawn to a spiritual search and big dreams; your faith is personal, not formal.",
        10: "you're drawn to a creative or helping vocation; finding your path at work can take a long time, and "
            "that's normal.",
        11: "you dream of a better future and idealise your friends; it's worth choosing your circle with a clear "
            "head.",
        12: "you have a deep inner world and strong intuition; solitude and quiet fill you up.",
    },
    "pluto": {
        1: "you have a strong, magnetic personality; more than once you change yourself and your life from the "
           "ground up.",
        2: "your attitude to money and possessions goes through deep changes; you're able to rebuild your "
           "security.",
        3: "you have a penetrating mind and the power to persuade; your words have an effect on people.",
        4: "there may have been difficult processes in your family history; you transform your own roots and grow "
           "stronger.",
        5: "you love and create passionately; through creative work and love you change deeply.",
        6: "you can work with total commitment; through work or health you go through deep renewals.",
        7: "relationships are a field of deep change for you; it matters to build a partnership as equals, without "
           "a struggle for power.",
        8: "you have great inner strength and a gift for rising again; you're not afraid of topics others avoid.",
        9: "your view of the world changes from the ground up more than once; you look for the truth right down to "
           "its core.",
        10: "you seek influence and are capable of great achievements; your career may go through sharp turns.",
        11: "friends and communities change you deeply; you can influence a group and its goals.",
        12: "your strength is hidden deep; inner work renews you.",
    },
}

# A practical step for a planet in a house («In practice: …»; «What helps» in «Chart foundations»)
HOUSE_STEP = {
    "mercury": {
        1: "speak first and ask questions — your words shape the impression you make",
        2: "learn to count and plan your money on paper, because a clear figure gives you peace of mind",
        3: "take notes, write to people, learn through short courses — this is your natural element",
        4: "talk important things over with your family out loud instead of keeping them in your head",
        5: "let your thoughts play — write, play word games, tell stories",
        6: "put your tasks in order with lists, and plan your day the evening before",
        7: "agree on things with your partner directly, and write down important agreements",
        8: "explore psychology or difficult subjects in depth, and keep other people's secrets to yourself",
        9: "learn a language or a subject that opens up a different view of the world",
        10: "develop your professional voice — talks, writing, negotiation",
        11: "share your ideas in groups and communities, where they get picked up",
        12: "write down your dreams and your thoughts before sleep — that's how intuition turns into words",
    },
    "venus": {
        1: "take care of how you look as a way of enjoying yourself, not of pleasing others",
        2: "spend on what truly brings you lasting pleasure, and notice how that differs from an impulse",
        3: "say nice things to people out loud — a warm word strengthens your ties",
        4: "make your home beautiful, because the beauty around you directly affects your mood",
        5: "give yourself dates, hobbies and art — joy here is a need for you",
        6: "make your workplace pleasant, and your working relationships polite and warm",
        7: "in a relationship, agree on things openly, and don't buy peace at the cost of your own wishes",
        8: "be honest about shared money and desires — then trust grows deeper",
        9: "travel for the sake of beauty — cities, museums and other cultures feed your heart",
        10: "choose work that has beauty, people or harmony in it",
        11: "look after your friendships as carefully as you look after love — friends are a great resource for you",
        12: "keep a secret source of joy that feeds you, and don't give yourself away without limits",
    },
    "mars": {
        1: "give your body some movement every day, because otherwise the energy turns into irritation",
        2: "set a specific financial goal and walk towards it in steps, not in bursts",
        3: "argue about ideas rather than with people, and reread sharp messages before you send them",
        4: "put your energy into making your home comfortable, and settle family arguments straight away",
        5: "throw yourself into sport or creative work — it's a healthy outlet for your fire",
        6: "alternate intense work with rest, and don't take on more than you can carry",
        7: "agree with your partner on rules for arguing, so a quarrel doesn't turn into a fight",
        8: "point your strength at deep changes rather than at a struggle for control",
        9: "stand up for your beliefs, but ask yourself whether you're ready to hear others out",
        10: "set ambitious professional goals, and be direct with the people above you without being harsh",
        11: "take the initiative in a team, but leave room for other people's ideas",
        12: "let hidden anger out through your body, your breathing or a journal",
    },
    "jupiter": {
        1: "allow yourself to think big, but check the promises you make",
        2: "invest in learning and skills — they come back to you as money",
        3: "teach others and keep learning yourself, because opportunities come to you through conversation",
        4: "open your home to the people close to you — generosity in the family comes back as support",
        5: "share your creative work publicly, and don't play down your talents",
        6: "put meaning into everyday work, but don't take on too much",
        7: "choose partners you grow with, and widen your shared plans",
        8: "trust joint ventures with reliable people — they multiply your resources",
        9: "study, travel, look for teachers — that's where your luck is",
        10: "state your goals openly, because opportunities come through your reputation",
        11: "join communities and networks — new doors open through friends",
        12: "trust your inner faith, and help others quietly, without fuss",
    },
    "saturn": {
        1: "build confidence through small achievements, and don't judge yourself too harshly",
        2: "set up a financial system (a budget, savings) and praise yourself for stability",
        3: "learn systematically and prepare for talks — then the fear of being judged recedes",
        4: "make your own rules at home, and let go of old family duties that are no longer yours",
        5: "allow yourself to play and create without demanding a perfect result",
        6: "set a sensible routine, and don't take responsibility for everything at once",
        7: "choose relationships for the long term, and agree on what each of you is responsible for",
        8: "settle questions of shared money and trust clearly, in writing and in advance",
        9: "build your own view of the world step by step, not through other people's dogmas",
        10: "plan your career for the long term — your success is slow but solid",
        11: "choose a few reliable friends, and take on responsibility in a team",
        12: "give time to inner work (therapy, meditation), so hidden fears lose their power",
    },
    "uranus": {
        1: "keep the right to change, and don't bend yourself to other people's expectations",
        2: "keep a reserve for sudden changes in your finances, and look for unconventional ways to earn",
        3: "make use of unexpected ideas, but see them through",
        4: "agree with the people close to you on personal space, even at home",
        5: "try new hobbies and kinds of creative work when you get bored",
        6: "bring flexibility into your work (remote work, changing hours), so you don't rebel against routine",
        7: "leave room for freedom in your relationship, for both of you",
        8: "be ready for sudden changes in shared resources, and keep a financial cushion",
        9: "seek out unconventional teachings and places that widen your outlook",
        10: "choose a career where originality is valued, and don't be afraid to change course",
        11: "look for like-minded people among unusual people and communities",
        12: "notice sudden insights that come in the quiet, and write them down",
    },
    "neptune": {
        1: "keep your boundaries when you deal with people, so you don't dissolve into their expectations",
        2: "check financial decisions against the facts, and don't lend money out of pity",
        3: "write, draw, daydream — and reread important agreements twice",
        4: "make your home a quiet harbour where you can rest from the world",
        5: "give your imagination an outlet in art, and in love see the person as they really are",
        6: "look after your body gently, and notice how your mood affects your health",
        7: "check whether you see your partner as a real person rather than an ideal image",
        8: "in closeness and joint ventures, keep things clear about money and trust",
        9: "explore spiritual practices, but keep a critical mind",
        10: "look for work with meaning, creativity or helping others in it",
        11: "choose communities where dreams go hand in hand with real work",
        12: "leave time for quiet, music or meditation — that's how you recharge",
    },
    "pluto": {
        1: "notice how strongly you affect people, and use that gently",
        2: "build financial independence, so you don't depend on other people's resources",
        3: "speak deeply and honestly, but remember that words carry great power here",
        4: "work through family stories, so old patterns don't repeat themselves",
        5: "put passion into creative work, and in love don't try to control",
        6: "change your habits gradually and deeply, not by force",
        7: "in relationships, notice any struggle for influence, and choose equality",
        8: "allow yourself to go through crises with support rather than alone",
        9: "revise your beliefs when life shows you they've gone out of date",
        10: "use your influence at work responsibly, and build authority without pressure",
        11: "choose communities whose shared goal really changes something",
        12: "work with what's hidden (therapy, a journal), because that's where your strength is",
    },
}

# «Why this?»
WHY_DIGNITY = "Dignity in the sign: {d}"
DIGNITY_NAME = {"обитель": "own sign", "екзальтація": "exaltation", "вигнання": "detriment", "падіння": "fall"}
RULE = ("the closest major aspect of the point, if the orb is up to 6°; a house the planet rules is found by the sign "
        "on its cusp")
