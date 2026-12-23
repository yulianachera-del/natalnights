"""English «Planet in a house» pages (seo_library; Ukrainian — texts_library_houses.py). 20.12.2026.

PH[planet][house] = (essence, [life], mature, [helps]) — the same shape as in texts_library_houses.
A page is built only for what is written here (the user's decision: English only where translated).
"""

FRAGMENT_TABLES = []


def prep(planet_name, n):
    return "in the"


PH_TITLE = "{planet} in the {nth} House: Meaning in the Birth Chart"
PH_H1 = "{planet} in the {nth} house"
PH_DESC = "{planet} in the {nth} house of the birth chart: {essence_short} How it shows up in life, at its best, and what helps."
PH_LIFE = "How it shows up in life"
PH_MATURE = "At its best — and the trap"
PH_HELP = "What helps"
PH_ABOUT_PLANET = "About the planet"
PH_ABOUT_HOUSE = "About the house"
PH_OTHER_HOUSES = "{planet} in the other houses"
PH_OTHER_PLANETS = "Other planets in the {nth} house"
PH_MORE = "Read more: {planet} in the {nth} house"
PH_PAGER = "{planet} in the houses"
SLOW_NOTE = ("{planet} stays in one sign for years, so what makes this placement personal is the house rather than "
             "the sign.")


def _ph(rows):
    """12 tuples (essence, [life], mature, [helps]) for houses 1..12 → {1: (...), …}"""
    assert len(rows) == 12
    return dict(enumerate(rows, start=1))


PH = {}

PH["Sun"] = _ph([
    ("The Sun in the 1st house puts the personality front and center. This person stands out from the first "
     "meeting, and their will shows directly: in their manner, voice and body.",
     ["They take the initiative easily and don't wait for someone else to start.",
      "Others quickly remember their face, voice or the way they carry themselves.",
      "Their physical energy depends directly on whether they live by their own choices."],
     "At its best, it's natural leadership that inspires others to act. The trap is seeing the world only "
     "through oneself and taking offense when attention moves to someone else.",
     ["Leave room for other people's initiative.",
      "Look after the body as the main source of strength.",
      "Before starting something new, ask what they themselves actually want."]),
    ("The Sun in the 2nd house ties self-worth to what a person has and can do. Their own resources are how they "
     "feel themselves.",
     ["They take pride in what they've earned and made with their own hands.",
      "Money isn't just money to them but proof of what they're capable of.",
      "They build up what's theirs slowly but surely: skills, belongings, savings."],
     "At its best, this person knows what they can do and calmly relies on it. The trap is measuring their own "
     "worth by a bank balance and possessions.",
     ["Write down the skills that bring income or joy.",
      "Keep self-worth separate from financial wins and losses.",
      "Invest in what truly matters rather than in status."]),
    ("The Sun in the 3rd house makes thinking, words and learning the main stage. This person comes into their "
     "own when explaining, writing and trading ideas.",
     ["They talk and read a lot and gladly share what they've learned.",
      "Siblings, neighbors or old acquaintances noticeably shape their path.",
      "Short trips and new routes give them energy."],
     "At its best, it's clear thinking and the ability to get it across to others. The trap is scattering "
     "themselves over dozens of topics and never going deep into any.",
     ["Pick one subject and study it for longer than feels comfortable.",
      "Write thoughts down to see how they develop.",
      "Listen to the other person as closely as they speak."]),
    ("The Sun in the 4th house turns its light inward: toward home, family and roots. This person's strength "
     "grows from the feeling of having a refuge of their own.",
     ["They put a lot of energy into the home and family relationships.",
      "Family history and important adults from childhood strongly shape their character.",
      "They open up fully among their own people and can be reserved in public."],
     "At its best, it's a dependable inner foundation they build themselves. The trap is living up to the "
     "family's expectations and being afraid to step outside the familiar.",
     ["Create a spot at home that belongs to them alone.",
      "Keep their own goals separate from family patterns.",
      "Go out into the world, even when home feels cozier."]),
    ("The Sun in the 5th house is the joy of creating and being seen. This person shines when they play, create "
     "and fall in love.",
     ["Hobbies, creative work or the stage give them more energy than duties do.",
      "In love they're generous and vivid, and they love grand gestures.",
      "Around children or young people they feel alive and light."],
     "At its best, this person creates out of joy and shares it with others. The trap is depending on applause "
     "and getting bored wherever there's no attention.",
     ["Keep something just for the soul, done without being judged.",
      "Notice joy on ordinary days, not just on holidays.",
      "Give others attention as generously as they'd like to receive it."]),
    ("The Sun in the 6th house unfolds through daily work and being useful. This person feels like themselves "
     "when they do a job well.",
     ["They love order, clear tasks and visible results.",
      "Colleagues often rely on them as the one who'll see things through.",
      "How they feel depends a lot on sleep, food and exercise."],
     "At its best, it's dignity in everyday work, even unseen work. The trap is perfectionism and working without "
     "a break.",
     ["Plan rest as carefully as work.",
      "Notice their own achievements, not only the flaws.",
      "Choose work where their contribution is visible and valued."]),
    ("The Sun in the 7th house discovers itself through partnership. This person understands who they are best "
     "in the mirror of another person.",
     ["Acting as part of a pair comes naturally: in a relationship, a joint venture, a contract.",
      "They often choose bright, strong partners.",
      "Being alone is harder for them than compromise."],
     "At its best, it's an equal partnership where both shine. The trap is handing their will over to a partner "
     "and waiting for that person to decide their path.",
     ["Have goals of their own that don't depend on the couple.",
      "Talk decisions through instead of passing them to the other person.",
      "Notice which of a partner's traits they haven't yet recognized in themselves."]),
    ("The Sun in the 8th house leads into the depths: shared resources, trust and hidden motives. This person "
     "grows through crises and recovery.",
     ["They're drawn to what lies beneath the surface: psychology, secrets, why people do what they do.",
      "Shared money, loans or an inheritance may play a noticeable role in their life.",
      "After hard times they come back stronger each time."],
     "At its best, it's the courage to look into the depths and help others through change. The trap is keeping "
     "everything under control and trusting no one.",
     ["Have someone they can talk to honestly about the hardest things.",
      "Make clear agreements about shared money and duties.",
      "Let go of what has run its course without dragging it out."]),
    ("The Sun in the 9th house looks for meaning and a wide horizon. This person comes into their own through "
     "travel, learning and a worldview of their own.",
     ["They're drawn to faraway countries, languages and cultures.",
      "They love to learn and to teach, especially philosophy, law or history.",
      "It matters to them to hold beliefs that explain what it's all for."],
     "At its best, it's wisdom tested by their own experience. The trap is lecturing others and treating their "
     "own view as the only right one.",
     ["Keep discovering something new: a book, a city, a course.",
      "Test beliefs against practice.",
      "Listen to people with different views without trying to convert them."]),
    ("The Sun in the 10th house seeks recognition and a visible place in the world. Calling and career become "
     "the main stage of life.",
     ["They set ambitious goals and are ready to work toward them for a long time.",
      "People often see them as a leader or a role model.",
      "Reputation matters to them as much as their private life."],
     "At its best, it's work to be proud of and a readiness to take responsibility for it. The trap is "
     "identifying with a job title and living only for status.",
     ["Set goals that match their own values rather than others' expectations.",
      "Celebrate milestones reached, not just the next summit.",
      "Have a life outside work that also fulfills them."]),
    ("The Sun in the 11th house shines among people, in teams and communities. This person feels most themselves "
     "when working toward a shared dream.",
     ["They easily gather like-minded people around them.",
      "Friends and acquaintances often open up new opportunities.",
      "They're drawn to forward-looking projects."],
     "At its best, it's leadership in a team of equals. The trap is dissolving into the group and forgetting "
     "their own wishes.",
     ["Keep personal goals alongside the shared ones.",
      "Maintain a few close friendships, not just a wide circle.",
      "Write dreams down and check which ones are truly theirs."]),
    ("The Sun in the 12th house shines quietly, as if from behind the scenes. This person's strength lies in "
     "their inner world, imagination and compassion.",
     ["They need time alone to recover.",
      "They often help others unnoticed, without needing recognition.",
      "Intuition tells them more than logical arguments do."],
     "At its best, it's quiet help, depth and creativity that change other people. The trap is hiding from the "
     "world and underrating themselves.",
     ["Have quiet time every day, without the phone.",
      "Allow themselves to show the results of their work.",
      "Express what they've been through in creative work or writing."]),
])

PH["Moon"] = _ph([
    ("The Moon in the 1st house brings feelings to the surface. This person's emotions show at once: in their "
     "face, voice and reactions.",
     ["Their mood changes quickly and visibly affects how they act.",
      "They respond sensitively to the atmosphere of a new place.",
      "People often trust them from the very first meeting."],
     "At its best, it's sincerity and warmth that bring this person close to others. The trap is acting under "
     "the sway of a passing mood.",
     ["Pause before reacting.",
      "Notice how the body responds to emotions.",
      "Keep familiar rituals that bring calm."]),
    ("The Moon in the 2nd house looks for security in material things. This person feels calmer with money "
     "put aside and familiar things nearby.",
     ["Income and spending can rise and fall with their mood.",
      "They grow attached to things that carry memories.",
      "A sense of stability matters more to them than luxury."],
     "At its best, it's a gift for creating comfort and a reliable cushion. The trap is soothing anxiety with "
     "shopping or food.",
     ["Keep a small reserve for unexpected expenses.",
      "Notice when a purchase is just a way to calm down.",
      "Value skills and warmth that money can't buy."]),
    ("The Moon in the 3rd house thinks with the heart. This person talks about feelings, and everyday "
     "conversations keep them balanced.",
     ["They talk a lot with relatives, neighbors and old acquaintances.",
      "Their mood noticeably affects how they learn and write.",
      "A new place or a short trip quickly changes how they feel."],
     "At its best, it's the ability to talk about feelings simply and warmly. The trap is anxiously going over "
     "thoughts again and again and jumping from topic to topic.",
     ["Write thoughts down when there are too many.",
      "Have someone close for everyday conversations.",
      "Go for a short walk to sort out their mood."]),
    ("The Moon in the 4th house is drawn to home, family and roots. This is where this person feels most "
     "protected.",
     ["They put a lot into coziness and family traditions.",
      "The bond with their mother or another close person from childhood stays strong.",
      "After a hard day, home is where they recover best."],
     "At its best, it's a home where everyone who lives there feels good. The trap is shutting themselves away in "
     "the past and fearing change.",
     ["Keep up the family rituals that genuinely bring joy.",
      "Refresh the space at home from time to time.",
      "Build their own traditions, not just repeat the old ones."]),
    ("The Moon in the 5th house looks for joy, play and creativity. This person's feelings open up in love, "
     "hobbies and time with children.",
     ["They fall in love sincerely and emotionally.",
      "Creative work is their way of living through a mood.",
      "Around children they easily become warm and playful."],
     "At its best, it's a generous heart and the ability to enjoy simple things. The trap is needing constant "
     "excitement to feel alive.",
     ["Have a hobby that lets them express feelings.",
      "Plan small pleasures every week.",
      "Notice when the wish for attention gets in the way of closeness."]),
    ("The Moon in the 6th house ties mood to daily tasks and the body. This person feels good when life has a "
     "rhythm.",
     ["They care for others through practical help.",
      "Order and routine calm them better than words.",
      "Worry often shows up in the body: in sleep or appetite."],
     "At its best, it's care that makes other people's lives easier. The trap is anxiously controlling every "
     "detail and forgetting about themselves.",
     ["Keep a steady routine of sleep and meals.",
      "Share duties instead of taking everything on.",
      "Notice how the body reacts to stress."]),
    ("The Moon in the 7th house looks for emotional support in partnership. It matters to this person to feel "
     "needed by someone beside them.",
     ["They pick up on a partner's mood with great sensitivity.",
      "They feel loneliness more keenly than most.",
      "They're often drawn to caring partners — or to people they want to look after."],
     "At its best, it's warm, attentive relationships. The trap is depending on a partner's mood and losing "
     "their own.",
     ["Speak about their needs directly.",
      "Have support outside the couple: friends, work, hobbies.",
      "Notice where their own feelings end and someone else's begin."]),
    ("The Moon in the 8th house feels everything deeply. This person looks for complete trust and keenly senses "
     "what's hidden.",
     ["They show their feelings to few people but give themselves to them completely.",
      "Shared money or depending on someone can make them anxious.",
      "They intuitively sense what others are feeling."],
     "At its best, it's emotional courage and the ability to recover after loss. The trap is jealousy and a wish "
     "to control.",
     ["Share feelings with a few trusted people.",
      "Have clear agreements about shared property.",
      "Turn to professional support when things get hard."]),
    ("The Moon in the 9th house looks for emotional meaning. This person feels at peace when they understand "
     "what they're living for.",
     ["Travel and new cultures calm and inspire them.",
      "They become emotionally attached to their beliefs.",
      "Learning or faith becomes a second home."],
     "At its best, it's a warm, open worldview. The trap is running from everyday feelings into faraway dreams.",
     ["Get away to new places, at least now and then.",
      "Discuss beliefs with people they trust.",
      "Balance big ideas with simple daily tasks."]),
    ("The Moon in the 10th house ties feelings to calling and reputation. It matters to this person that work "
     "has emotional meaning, not just status.",
     ["They're drawn to work that involves caring for others: teaching, mentoring, leading a team.",
      "Their mood depends noticeably on successes and setbacks at work.",
      "Sometimes they hide in work to avoid touching personal feelings."],
     "At its best, it's leadership with care: this person senses the mood of a group and knows how to support "
     "it. The trap is merging with the role and no longer resting, because their own worth seems to depend on "
     "recognition.",
     ["Have a personal life that doesn't depend on the career: friends, hobbies, quiet walks.",
      "Ask from time to time whose success this is — their own or the one their parents expected.",
      "Don't put their own feelings off until the end of the working day."]),
    ("The Moon in the 11th house looks for its own people among friends and communities. Belonging to a circle "
     "of kindred spirits matters to this person.",
     ["Friends are almost family to them.",
      "They sense the mood of a group and often help keep it up.",
      "Their dreams for the future change along with their mood."],
     "At its best, it's caring for the community and a gift for bringing people together. The trap is bending "
     "to fit the group so as not to be left out.",
     ["Keep up a few deep friendships.",
      "Check whether the shared goals match their own.",
      "Take part in causes they genuinely care about."]),
    ("The Moon in the 12th house hides feelings deep inside. This person feels more than they show.",
     ["They need solitude to understand their own mood.",
      "They easily soak up other people's emotions.",
      "Dreams often tell them the truth about their own feelings."],
     "At its best, it's a fine sense of other people's pain that becomes creative work or help. The trap is "
     "suppressing feelings and letting fatigue pile up.",
     ["Have quiet time alone every day.",
      "Keep a journal of dreams and moods.",
      "Talk about feelings with someone they trust, or with a therapist."]),
])

PH["Mercury"] = _ph([
    ("Mercury in the 1st house makes the mind a visible trait. This person talks fast, thinks out loud and is "
     "curious about everything around them.",
     ["They're easy to recognize by their lively speech and gestures.",
      "They ask lots of questions and reach conclusions quickly.",
      "The first impression is of someone quick and on the move."],
     "At its best, it's clear thinking and the ability to explain complex things. The trap is speaking before "
     "thinking.",
     ["Pause before an important answer.",
      "Learn to hear people out to the end.",
      "Have an activity where the mind works deeply, not just quickly."]),
    ("Mercury in the 2nd house links the mind to money. This person earns through words, knowledge or trade.",
     ["They count carefully and compare prices.",
      "They often turn ideas into ways of earning.",
      "They value practical knowledge they can put to use."],
     "At its best, it's a sensible approach to resources and a head for business. The trap is thinking about "
     "money all the time and worrying about it.",
     ["Keep a simple record of income and spending.",
      "Invest in learning that raises their value on the job market.",
      "Keep thoughts about money separate from thoughts about themselves."]),
    ("Mercury in the 3rd house feels right at home. This person learns fast, talks a lot and loves words.",
     ["They pick up languages, facts and news with ease.",
      "Messages, conversations and trips fill a big part of their day.",
      "Siblings or neighbors often become their conversation partners."],
     "At its best, it's the ability to explain and to connect different kinds of knowledge. The trap is grabbing "
     "at everything at once and getting worn out by information noise.",
     ["Limit the flow of news.",
      "Write or teach to put knowledge in order.",
      "Now and then dive into a single subject for several weeks."]),
    ("Mercury in the 4th house turns thoughts toward home and the past. This person reflects a lot on family and "
     "their roots.",
     ["They often work, read or study at home.",
      "Family conversations and stories strongly shaped how they think.",
      "They remember small details from childhood."],
     "At its best, it's a deep understanding of family and of themselves. The trap is going back in their mind, "
     "again and again, to old family quarrels.",
     ["Set up a quiet spot at home for thinking.",
      "Write down family stories.",
      "Talk openly with relatives, not just in their head."]),
    ("Mercury in the 5th house turns thinking into play and creativity. This person loves words, jokes and "
     "interesting ideas.",
     ["They write, make things up and tell stories.",
      "In love they're drawn to intelligence and wit.",
      "Games, puzzles and activities with children are very much to their taste."],
     "At its best, it's creative thinking that inspires others. The trap is toying with ideas and never turning "
     "them into anything.",
     ["Have a creative project with words or ideas.",
      "Finish what they start, even in small steps.",
      "Share knowledge with younger people."]),
    ("Mercury in the 6th house directs the mind at practical work. This person thinks about how to do things "
     "better and more precisely.",
     ["They pay attention to details, lists and procedures.",
      "They do well at analysis, editing or planning.",
      "Worry can drain them through mental fatigue."],
     "At its best, it's precision and usefulness. The trap is excessive criticism and worrying over trifles.",
     ["Plan the day with time to spare.",
      "Praise themselves for what's done, not just fix what's wrong.",
      "Take breaks so the mind can rest."]),
    ("Mercury in the 7th house thinks in dialogue. This person puts ideas into words best when discussing them "
     "with someone.",
     ["It matters to them to have plenty to talk about with a partner.",
      "They know how to negotiate and make deals.",
      "Someone else's opinion often helps them decide."],
     "At its best, it's skill at negotiating and hearing the other side. The trap is being unable to decide on "
     "their own.",
     ["Talk plans through, but keep the final word.",
      "Write agreements down.",
      "Look for partners it's interesting to think with."]),
    ("Mercury in the 8th house looks for hidden causes. This person thinks deeply and loves mysteries.",
     ["They're drawn to psychology, research and investigation.",
      "They know how to keep other people's secrets.",
      "They're good with finances, loans or taxes."],
     "At its best, it's a mind that sees the core of things and isn't afraid of difficult subjects. The trap is "
     "seeing a hidden motive where there isn't one.",
     ["Check suspicions against the facts.",
      "Discuss hard subjects with people they trust.",
      "Put their analytical gift to work."]),
    ("Mercury in the 9th house is drawn to big ideas. This person learns all their life and loves to think about "
     "meaning.",
     ["They're drawn to philosophy, languages, law or travel.",
      "They're happy to teach or write.",
      "People from other cultures make the most interesting company for them."],
     "At its best, it's a broad view and the ability to explain complex things. The trap is playing with "
     "theories and neglecting practice.",
     ["Combine study with practical work.",
      "Write about their discoveries.",
      "Test big ideas on concrete examples."]),
    ("Mercury in the 10th house makes the mind part of the career. This person is known for their words, "
     "knowledge or skill at negotiation.",
     ["Their profession is often linked to writing, teaching or negotiating.",
      "They plan their career moves carefully.",
      "Managers and colleagues value their opinion."],
     "At its best, it's competence and authority in their field. The trap is thinking about work all the time "
     "and never switching off.",
     ["Keep evenings free of work messages.",
      "Develop public speaking skills.",
      "Share knowledge with fellow professionals."]),
    ("Mercury in the 11th house thinks together with like-minded people. This person lives on ideas, networks "
     "and group conversations.",
     ["They message a lot and have a wide circle of acquaintances.",
      "They're interested in new technology and the future.",
      "Friends often bring them new ideas."],
     "At its best, it's a gift for uniting people around ideas. The trap is spreading themselves across dozens of "
     "chats and acquaintances.",
     ["Choose a few communities that are truly interesting.",
      "Put at least one of the group's ideas into practice.",
      "Make time for deep one-on-one conversations."]),
    ("Mercury in the 12th house thinks quietly and in images. This person mulls things over alone a lot and "
     "doesn't say everything out loud.",
     ["Ideas often come to them in silence, before sleep or on a walk.",
      "Writing comes easier to them than speaking.",
      "They sense what's left unsaid in a conversation."],
     "At its best, it's thinking that draws on feelings and images. The trap is carrying worries inside and "
     "telling no one.",
     ["Keep a notebook for thoughts that come in the quiet.",
      "Share ideas even when they seem imperfect.",
      "Leave time every day for unhurried reflection."]),
])

PH["Venus"] = _ph([
    ("Venus in the 1st house makes charm visible. This person attracts others with their manner, taste and "
     "friendliness.",
     ["They take care of their appearance and style.",
      "People easily like them from the very first meeting.",
      "They prefer to smooth over conflicts with a smile."],
     "At its best, it's a natural harmony that delights others. The trap is depending too much on how they're "
     "perceived.",
     ["Voice disagreement instead of only agreeing.",
      "Look after themselves for their own pleasure, not for approval.",
      "Value the qualities that have nothing to do with looks."]),
    ("Venus in the 2nd house loves beauty, comfort and plenty. This person knows how to attract resources and "
     "values quality things.",
     ["They have good taste in things, food and clothes.",
      "Their income may be linked to beauty, art or working with people.",
      "Money is a way for them to make life more pleasant."],
     "At its best, it's a balanced attitude to money and to themselves. The trap is spending in order to feel "
     "worth something.",
     ["Plan pleasant purchases instead of impulsive ones.",
      "Appreciate what they already have.",
      "Turn their taste into a skill or a source of income."]),
    ("Venus in the 3rd house makes words gentle and pleasant. This person speaks in a way people want to listen "
     "to.",
     ["They have warm relationships with siblings or neighbors.",
      "Letters, conversations and learning bring them pleasure.",
      "They love good books, music and short trips."],
     "At its best, it's diplomacy and the ability to reconcile people with words. The trap is saying what "
     "people want to hear rather than what they think.",
     ["Speak honestly while keeping the warmth.",
      "Write, or study art.",
      "Stay in touch with loved ones through real conversations."]),
    ("Venus in the 4th house brings beauty and harmony into the home. This person loves coziness and treasures "
     "family warmth.",
     ["They furnish their home with love.",
      "Family relationships matter to them, and they try to protect them.",
      "They're happy to have guests over."],
     "At its best, it's a home people want to come back to. The trap is avoiding family conflicts at any cost.",
     ["Talk disagreements through at home instead of keeping quiet.",
      "Create a beautiful corner at home just for themselves.",
      "Keep up the family traditions that bring joy."]),
    ("Venus in the 5th house is a love of joy, creativity and romance. This person knows how to enjoy life and "
     "make every day a celebration for others.",
     ["They fall in love easily and beautifully.",
      "Art, music or dance become their way to relax.",
      "With children they're tender and playful."],
     "At its best, it's creativity and love that inspire. The trap is seeking only what's pleasant and running "
     "from anything serious.",
     ["Have a creative pastime just for the soul.",
      "Combine romance with responsibility.",
      "Don't put joy off until later."]),
    ("Venus in the 6th house brings harmony into work and everyday life. It matters to this person that work is "
     "pleasant.",
     ["They make their workplace cozy.",
      "They're friendly and tactful with colleagues.",
      "How they feel depends noticeably on harmony in their relationships."],
     "At its best, it's joy in useful work. The trap is putting up with unpleasant work for the sake of peace.",
     ["Brighten daily tasks with small pleasant touches.",
      "Agree on duties honestly.",
      "Take care of the body with love rather than out of obligation."]),
    ("Venus in the 7th house brings love and a sense of beauty into partnership. It's in one-on-one "
     "relationships that this person best understands what they value.",
     ["They feel most alive when building something together with someone: as a couple, in a joint venture, in a "
     "deal.",
     "They're often drawn to people with qualities they haven't yet recognized in themselves: confidence, ease, "
     "taste.",
     "In an argument they're the first to look for a compromise, and they know how to make both sides feel heard."],
     "At its best, it's a partnership of two whole people, each with tastes of their own. The trap is giving in "
     "too often and keeping quiet about their needs for the sake of peace. Then their sense of worth starts to "
     "depend on having a partner by their side.",
     ["Keep interests and tastes of their own outside the couple.",
      "Raise disagreement early and specifically, before it builds up.",
      "See time alone as a chance to get to know themselves, not as a failure."]),
    ("Venus in the 8th house looks for deep intimacy. This person loves passionately and wants complete trust.",
     ["They're drawn to strong feelings rather than light flirting.",
      "Shared money and gifts can be a noticeable topic in the couple.",
      "They can rebuild a relationship after a crisis."],
     "At its best, it's deep devotion and honesty. The trap is wanting to possess the other person completely.",
     ["Talk openly about fears in the relationship.",
      "Make clear agreements about the couple's shared finances.",
      "Leave room for a partner's freedom."]),
    ("Venus in the 9th house loves the faraway and the unfamiliar. This person is drawn to other cultures, ideas "
     "and travel.",
     ["They fall in love with people who see the world differently or come from another country.",
      "Travel brings them joy and inspiration.",
      "Art, philosophy and foreign languages are close to their heart."],
     "At its best, it's the ability to love what's different and unfamiliar. The trap is idealizing what's far "
     "away and undervaluing what's close.",
     ["Travel, at least now and then.",
      "Learn a language or culture that interests them.",
      "Look for beauty in the familiar things around them, too."]),
    ("Venus in the 10th house brings charm into the career. This person succeeds thanks to their ability to get "
     "along with people.",
     ["They often work in art, beauty or communication.",
      "Bosses and the public look on them favorably.",
      "Having a good reputation matters to them."],
     "At its best, it's harmonious leadership and work they love. The trap is caring more about image than "
     "substance.",
     ["Choose work they enjoy.",
      "Develop professional knowledge, not just style.",
      "Build business relationships on trust."]),
    ("Venus in the 11th house loves friendship and communities. This person attracts kindred spirits and knows "
     "how to bring people together.",
     ["They have lots of friends and make new acquaintances easily.",
      "Friends often become their partners or lovers.",
      "They're drawn to charity and joint projects."],
     "At its best, it's warm friendship and support within the circle. The trap is shallow ties and wanting "
     "everyone to like them.",
     ["Nurture a few close friendships.",
      "Join causes that match their values.",
      "Say no when something doesn't feel right."]),
    ("Venus in the 12th house loves quietly and selflessly. This person often keeps their feelings secret.",
     ["They may have hidden feelings or secret attractions.",
      "Compassion and a readiness to help come naturally to them.",
      "Art and solitude bring them deep joy."],
     "At its best, it's love that asks for nothing in return, and creativity. The trap is self-sacrifice and "
     "relationships in which they go unseen.",
     ["Show feelings openly when it's safe to do so.",
      "Have a creative pastime that feeds the soul.",
      "Notice when helping others is hurting them."]),
])

PH["Mars"] = _ph([
    ("Mars in the 1st house makes a person energetic and direct. They act fast and aren't afraid to go first.",
     ["They're decisive and love sport and movement.",
      "Arguments don't scare them, and sometimes even recharge them.",
      "The first impression is of courage and strength."],
     "At its best, it's the ability to take on something hard first and lead others. The trap is flaring up and "
     "deciding without thinking.",
     ["Get regular physical exercise.",
      "Count to ten before a sharp reply.",
      "Channel energy into a concrete goal."]),
    ("Mars in the 2nd house directs energy into earning. This person actively gathers resources and defends "
     "what's theirs.",
     ["They work hard for financial independence.",
      "Money comes to them fast and goes just as fast.",
      "They stand up firmly for their property and values."],
     "At its best, it's initiative in business and honest work for what's theirs. The trap is buying on impulse "
     "and fighting over money.",
     ["Plan big purchases in advance.",
      "Have a financial goal that motivates them.",
      "Develop skills that bring income."]),
    ("Mars in the 3rd house sharpens thoughts and words. This person loves a debate and reacts quickly.",
     ["They speak bluntly and often argue.",
      "They're always on the move — driving, running errands, dashing around.",
      "Relationships with siblings or neighbors can be lively and argumentative."],
     "At its best, it's bold words and a quick mind. The trap is sharpness and haste, especially on the road.",
     ["Stay alert behind the wheel and when in a hurry.",
      "Learn to argue without hurting anyone.",
      "Channel energy into learning or writing."]),
    ("Mars in the 4th house brings energy and tension into the home. This person puts a lot of effort into "
     "family and their living space.",
     ["They love renovating and fixing up the house.",
      "There may be arguments or struggles for the upper hand at home.",
      "They defend their family fiercely."],
     "At its best, it's the strength to build a solid home. The trap is irritation and conflicts with family.",
     ["Stay physically active so as not to take tension out at home.",
      "Discuss family problems calmly.",
      "Put energy into improving the home."]),
    ("Mars in the 5th house adds passion to fun, love and creativity. This person loves competition and "
     "excitement.",
     ["They fall in love passionately and actively seek attention.",
      "Sport, games and creative challenges inspire them.",
      "With children they're active and happy to join in the play."],
     "At its best, it's the courage to create and to love. The trap is risk for the sake of the adrenaline.",
     ["Take up sport or creative work with a challenge in it.",
      "Weigh the risks before a gamble.",
      "Let others win at games sometimes."]),
    ("Mars in the 6th house makes this person hardworking and energetic in daily tasks. They like to act rather "
     "than wait.",
     ["They get tasks done quickly and can't stand slowness.",
      "Arguments with colleagues can arise over how things should be done.",
      "Physical exercise helps them stay in shape."],
     "At its best, it's work done fast and all the way through. The trap is working themselves to exhaustion and "
     "getting irritated with slower people.",
     ["Take breaks between tasks.",
      "Hand some of the work to others instead of doing it all alone.",
      "Exercise regularly."]),
    ("Mars in the 7th house brings energy into partnership. This person looks for strong partners and lively "
     "relationships.",
     ["They're drawn to decisive, bold partners.",
      "Their relationships have both arguments and passion.",
      "In a joint venture they act energetically and expect the same of others."],
     "At its best, it's a partnership of two strong people. The trap is power struggles and constant conflict.",
     ["Voice dissatisfaction right away instead of letting it build up.",
      "Learn to compromise.",
      "Share the initiative with a partner."]),
    ("Mars in the 8th house acts deeply and passionately. This person has a strong will and isn't afraid of "
     "crises.",
     ["They get through hard times with determination.",
      "Shared money or an inheritance can become a reason for arguments.",
      "They're drawn to strong feelings and deep intimacy."],
     "At its best, it's the courage to change and to help others through crises. The trap is pressuring loved "
     "ones so that everything goes their way.",
     ["Make clear agreements about shared finances with family and partners.",
      "Have an outlet for strong emotions: sport or creative work.",
      "Ask for support when things get hard."]),
    ("Mars in the 9th house stands up for its convictions. This person actively searches for the truth and "
     "loves adventure.",
     ["They defend their views firmly.",
      "Travel and new experiences inspire them.",
      "Learning is a challenge for them, not a duty."],
     "At its best, it's the courage to discover new things. The trap is fanaticism and intolerance of other "
     "views.",
     ["Travel and try new things.",
      "Hear the other view out before arguing.",
      "Channel their fire into learning."]),
    ("Mars in the 10th house directs energy into the career. This person is ambitious and ready to fight for "
     "success.",
     ["They want leadership and independence at work.",
      "Competition motivates them.",
      "They may clash with their bosses."],
     "At its best, it's bold goals and achievements others can see. The trap is treating every boss as a rival.",
     ["Set clear career goals.",
      "Learn to work with bosses rather than against them.",
      "Rest between projects."]),
    ("Mars in the 11th house gives energy for shared causes. This person is active in groups and civic "
     "movements.",
     ["They start joint projects.",
      "Among friends they often take the lead.",
      "Arguments can break out in the group over differing views."],
     "At its best, it's energy that drives a shared cause forward. The trap is deciding for the whole group "
     "single-handedly.",
     ["Share leadership within the group.",
      "Choose shared goals that inspire.",
      "Tell friends directly when they disagree, without hurt feelings."]),
    ("Mars in the 12th house acts behind the scenes. This person holds back anger and energy, and they build up "
     "inside.",
     ["They rarely show dissatisfaction openly.",
      "They find it easier to act behind the scenes than in plain view.",
      "Fatigue can hit them unexpectedly."],
     "At its best, it's quiet strength and helping others. The trap is swallowing dissatisfaction until it "
     "starts to harm their affairs.",
     ["Move regularly so tension doesn't build up.",
      "Voice dissatisfaction in good time.",
      "Find work where their energy serves something good."]),
])

PH["Jupiter"] = _ph([
    ("Jupiter in the 1st house makes a person optimistic and generous. They radiate confidence and faith that "
     "things will turn out well.",
     ["They easily find common ground with others.",
      "Luck tends to find them when they act boldly.",
      "They love space, travel and new opportunities."],
     "At its best, it's a faith in the good that inspires the people around them. The trap is overrating their "
     "strength and not knowing when to stop.",
     ["Weigh the risks, not just the opportunities.",
      "Look after the body without overdoing it.",
      "Share their optimism with those who are struggling."]),
    ("Jupiter in the 2nd house expands resources. This person knows how to attract money and opportunities.",
     ["Their income often grows thanks to their optimism.",
      "They're generous and love to share.",
      "They may spend more than they planned."],
     "At its best, it's abundance they know how to share. The trap is spending freely and believing money will "
     "simply turn up.",
     ["Keep a budget, even in good times.",
      "Invest in growth, not just in pleasure.",
      "Share wisely."]),
    ("Jupiter in the 3rd house broadens the mind and communication. This person loves to learn, read and share "
     "what they know.",
     ["They have a wide circle of acquaintances.",
      "Learning comes easily to them.",
      "Short trips often bring them luck."],
     "At its best, it's wise words and generosity with knowledge. The trap is talking too much and staying on "
     "the surface.",
     ["Help those who are learning.",
      "Check facts before passing them on.",
      "Choose depth over quantity."]),
    ("Jupiter in the 4th house brings generosity into the home and family. This person values space and "
     "comfort.",
     ["They dream of a big house or a spacious home.",
      "Family is often a source of support for them.",
      "They love having guests over."],
     "At its best, it's a welcoming home and solid roots. The trap is overspending on the home.",
     ["Make room at home for growth.",
      "Keep up the family tradition of hospitality.",
      "Plan spending on the home."]),
    ("Jupiter in the 5th house expands joy and creativity. This person loves life, celebrations and romance.",
     ["They're generous in love and love giving gifts.",
      "Creative work and hobbies bring them success.",
      "With children they're warm and supportive."],
     "At its best, it's joyful creativity and a generous heart. The trap is excess in fun and in taking risks.",
     ["Have a creative project.",
      "Have fun without going overboard.",
      "Share joy with others."]),
    ("Jupiter in the 6th house brings luck to work and everyday life. This person loves useful work and helps "
     "others.",
     ["Colleagues often value and support them.",
      "They find meaning in everyday work.",
      "They may take on more than they can handle."],
     "At its best, it's joy in useful work. The trap is taking on more than can be done.",
     ["Assess their strength realistically.",
      "Look after their health through moderation.",
      "Notice whom their daily work actually helps."]),
    ("Jupiter in the 7th house brings luck to partnership. This person meets generous and wise partners.",
     ["Partners often help them grow.",
      "They're generous and fair in relationships.",
      "Contracts often work out in their favor."],
     "At its best, it's a partnership that helps both people grow. The trap is expecting too much of a "
     "partner.",
     ["Talk about expectations openly.",
      "Share successes with a partner.",
      "Read contracts carefully, even when all is going well."]),
    ("Jupiter in the 8th house brings luck with shared resources and recovery. This person grows through crises "
     "and depth.",
     ["Shared money, an inheritance or loans may work out well for them.",
      "They get through change with relative ease.",
      "They're interested in psychology and the mysteries of existence."],
     "At its best, it's wisdom in a crisis and generosity in intimacy. The trap is risky financial decisions.",
     ["Check financial offers carefully.",
      "Support those going through a crisis.",
      "Study psychology or spiritual practices."]),
    ("Jupiter in the 9th house feels right at home. This person looks for meaning and loves travel and "
     "learning.",
     ["They keep learning all their life.",
      "Travel brings them luck and new opportunities.",
      "They're happy to teach and share wisdom."],
     "At its best, it's a broad worldview and a readiness to share knowledge. The trap is believing their own "
     "picture of the world is the only right one.",
     ["Travel and learn.",
      "Share knowledge without lecturing.",
      "Check beliefs against experience."]),
    ("Jupiter in the 10th house brings luck to the career. This person earns recognition through generosity and "
     "confidence.",
     ["They have a good reputation.",
      "Bosses often support them.",
      "They may hold senior positions."],
     "At its best, it's leadership with responsibility and generosity. The trap is arrogance and runaway "
     "ambition.",
     ["Set goals that match their values.",
      "Share success with the team.",
      "Stay open to criticism."]),
    ("Jupiter in the 11th house brings luck in friendship and communities. This person has many friends and big "
     "dreams.",
     ["Friends often help them out.",
      "They love joint projects and charity work.",
      "Their dreams are big and inspire others."],
     "At its best, it's generosity in friendship and service to the community. The trap is making too many "
     "promises.",
     ["Promise only what they can deliver.",
      "Support friends the way friends support them.",
      "Make dreams real in small steps."]),
    ("Jupiter in the 12th house brings quiet luck and inner faith. This person feels protected by something "
     "greater.",
     ["In the hardest moments, help often comes to them unexpectedly.",
      "They're generous and compassionate.",
      "Spiritual searching brings them peace."],
     "At its best, it's deep faith and service. The trap is running from problems and too much self-sacrifice.",
     ["Make time for silence and reflection.",
      "Help others without harming themselves.",
      "Trust intuition, but check the facts."]),
])

PH["Saturn"] = _ph([
    ("Saturn in the 1st house makes a person serious and responsible. They grow up early and carry themselves "
     "with reserve.",
     ["The first impression they give is of composure and restraint.",
      "They conserve their energy and act deliberately.",
      "Over the years they become more confident and freer."],
     "At its best, it's the calm strength of someone who has weathered a lot. The trap is never allowing "
     "themselves a mistake and hiding any weakness.",
     ["Allow themselves to make mistakes.",
      "Look after the body regularly and calmly.",
      "Notice their own achievements."]),
    ("Saturn in the 2nd house teaches a person to build a foundation of their own, slowly and reliably. Money, "
     "belongings and self-worth become a matter of discipline here.",
     ["They count, plan and save, even when there's no shortage.",
      "For them, the question of money often gets tangled up with the question of their own worth.",
      "Earning money themselves comes easier than asking for help or accepting a gift. They choose cautious "
      "investments that grow slowly but surely."],
     "At its best, it's stability built from small things: skills, savings, a clear sense of what matters to "
     "them. The trap is living as if in a shortage that no longer really exists, and denying themselves rest "
     "and joy.",
     ["From time to time, check money worries against the real numbers.",
      "Notice and value the skills they already have.",
      "Plan not only savings but also spending on pleasure."]),
    ("Saturn in the 3rd house makes thinking careful and thorough. This person speaks deliberately and learns "
     "with persistence.",
     ["Learning may not come easily, but what they learn goes deep.",
      "They choose their words carefully.",
      "Relationships with siblings or neighbors can be cool."],
     "At its best, it's precise thinking and a word that can be relied on. The trap is doubting their own "
     "abilities and being afraid to speak up.",
     ["Learn gradually, without rushing.",
      "Speak their mind, even when the thought isn't perfect.",
      "Value knowledge gained through their own effort."]),
    ("Saturn in the 4th house brings responsibility into the home and family. This person learns early to take "
     "care of themselves and others.",
     ["Their childhood may have been strict or demanding.",
      "They take housing and family duties seriously.",
      "They build their sense of security by their own efforts."],
     "At its best, it's a solid home built with their own hands. The trap is coldness and fear of showing "
     "feelings at home.",
     ["Create warmth at home, not just order.",
      "Allow themselves to rest at home.",
      "Revisit family rules that no longer fit."]),
    ("Saturn in the 5th house turns joy and creativity into a matter of effort. This person learns to allow "
     "themselves to play.",
     ["They take love and creativity seriously.",
      "They can find it hard to relax and simply have fun.",
      "They develop creative skills persistently, over a long time."],
     "At its best, it's mastery in creative work and responsibility in love. The trap is fear of looking silly "
     "and giving up on joy.",
     ["Play with no goal, even for a few minutes a day.",
      "Develop a hobby step by step.",
      "Celebrate small wins."]),
    ("Saturn in the 6th house makes this person disciplined at work. They're responsible and thorough.",
     ["They take their duties seriously.",
      "Work can be hard, but it's steady.",
      "The body needs regular, calm care."],
     "At its best, it's work that can be relied on for years. The trap is working without limits and "
     "constantly scolding themselves.",
     ["Put rest into the schedule, just like work.",
      "Keep simple, steady habits of caring for their health.",
      "Celebrate finished tasks, not just the unfinished ones."]),
    ("Saturn in the 7th house makes partnership a serious matter. This person looks for reliable, mature "
     "partners.",
     ["They're in no hurry to enter a relationship.",
      "They're drawn to older or responsible partners.",
      "Relationships take work but can become very strong."],
     "At its best, it's a long union in which both people grow up. The trap is keeping their distance even from "
     "those closest to them.",
     ["Talk openly about expectations in the couple.",
      "Give relationships time.",
      "Don't confuse responsibility with control."]),
    ("Saturn in the 8th house teaches caution in intimacy and shared resources. This person is slow to trust.",
     ["They're careful with shared finances.",
      "Intimacy comes to them gradually.",
      "Crises teach them endurance."],
     "At its best, it's deep trust built over years. The trap is letting no one close so as never to lose "
     "anything.",
     ["Trust gradually — but do trust.",
      "Put agreements about shared property in writing.",
      "Don't face a crisis alone."]),
    ("Saturn in the 9th house makes the worldview serious. This person builds their beliefs slowly and "
     "thoroughly.",
     ["They're skeptical of ready-made answers.",
      "Their education may take a long time, but it gives deep knowledge.",
      "They plan their travels carefully."],
     "At its best, it's wisdom tested by time. The trap is clinging to familiar views and rejecting anything "
     "unfamiliar.",
     ["Open up to new ideas gradually.",
      "Choose learning that has meaning for them.",
      "Travel, even when it feels a little scary."]),
    ("Saturn in the 10th house makes the career the main test. This person reaches the top through hard work.",
     ["They feel responsible for their future early on.",
      "Success comes slowly but surely.",
      "They respect hierarchy and rules."],
     "At its best, it's achievements earned through their own work and the respect they bring. The trap is "
     "working without rest and fearing they won't cope.",
     ["Set goals for years, not weeks.",
      "Have interests that have nothing to do with work.",
      "Look back at how far they've come."]),
    ("Saturn in the 11th house makes friendship selective. This person has few friends, but reliable ones.",
     ["They're cautious about joining groups.",
      "Their friends are often older or very serious.",
      "They make their dreams real slowly and methodically."],
     "At its best, it's loyal friendship and a readiness to lend a shoulder to their own people. The trap is "
     "keeping to the sidelines so that no one can push them away first.",
     ["Cherish a few reliable friendships.",
      "Set realistic goals for the future.",
      "Choose communities that share their values."]),
    ("Saturn in the 12th house brings quiet inner work. This person often holds back their fears and doesn't "
     "talk about them.",
     ["They carry duties that others don't see.",
      "Solitude is both rest and a test for them.",
      "They may feel guilty for no obvious reason."],
     "At its best, it's deep self-discipline and helping others. The trap is shutting themselves off from people "
     "and keeping quiet about what frightens them.",
     ["Talk about fears with someone they trust, or with a therapist.",
      "Keep some order and routine even in time spent alone.",
      "Let go of guilt for things that were out of their hands."]),
])

PH["Uranus"] = _ph([
    ("Uranus in the 1st house makes a person original and independent. They stand out from the crowd and "
     "don't like being boxed in.",
     ["Their style and actions often take others by surprise.",
      "They find restrictions and other people's rules hard to bear.",
      "Sudden changes in life don't scare them, and sometimes even appeal to them."],
     "At its best, it's the courage to be themselves and inspire others to try something new. The trap is "
     "rebellion for its own sake.",
     ["Choose change deliberately rather than out of defiance.",
      "Respect other people's freedom as much as their own.",
      "Look for unusual but useful ways of doing things."]),
    ("Uranus in the 2nd house brings surprises to money. This person earns in unusual ways and has values of "
     "their own.",
     ["Their income can rise or fall sharply.",
      "They're happy to earn from new technology or unconventional ideas.",
      "Their values differ from the generally accepted ones."],
     "At its best, it's inventiveness with resources. The trap is instability and risky spending.",
     ["Keep a few months' worth of money in reserve.",
      "Turn original ideas into income.",
      "Avoid drastic financial moves made on impulse."]),
    ("Uranus in the 3rd house makes thinking fast and unusual. This person sees unconventional solutions.",
     ["Ideas come to them in flashes.",
      "They love technology and new ways of communicating.",
      "They may jump from topic to topic mid-conversation."],
     "At its best, it's original thinking that shows others something new. The trap is scattered attention and "
     "sharp words.",
     ["Write ideas down right away, while they're fresh.",
      "Finish one thought before moving on to the next.",
      "Share unusual ideas calmly, without pressure."]),
    ("Uranus in the 4th house brings change into the home and family. This person looks for freedom even at "
     "home.",
     ["They may have moved a lot as a child.",
      "Their family may have been unusual or unsettled.",
      "Even among family, they need a space of their own to stay independent."],
     "At its best, it's a home where everyone is free to be themselves. The trap is constant uncertainty and "
     "drifting away from family.",
     ["Have a room or corner at home where they can be alone.",
      "Prepare for moves in advance.",
      "Look for stability within themselves, not only in a place."]),
    ("Uranus in the 5th house makes creativity and love unpredictable. This person loves the original and "
     "values freedom.",
     ["Their love stories often begin suddenly.",
      "Their creative work takes unusual forms.",
      "With children they're more of a friend than a strict mentor."],
     "At its best, it's the courage to create in new ways. The trap is instability in love.",
     ["Experiment in creative work.",
      "Combine freedom with responsibility.",
      "Talk to a partner about the need for space."]),
    ("Uranus in the 6th house shakes up daily life and work. This person doesn't handle routine well.",
     ["They look for flexible hours or remote work.",
      "They're keen to bring in fresh ways of working and new technology.",
      "Their body reacts sensitively to nervous strain."],
     "At its best, it's the courage to change outdated ways of working. The trap is chaos in their affairs and "
     "nervous exhaustion.",
     ["Keep a routine that's flexible but steady.",
      "Introduce changes gradually.",
      "Look after the nervous system: sleep, walks, quiet."]),
    ("Uranus in the 7th house brings freedom and surprises into partnership. This person needs equal, free "
     "relationships.",
     ["They're drawn to unusual personalities.",
      "Relationships can both begin and end suddenly.",
      "Personal freedom within the couple matters to them."],
     "At its best, it's a partnership of two free people. The trap is fear of commitment.",
     ["Speak directly about the need for space.",
      "Build relationships with flexible rules.",
      "Don't run from a relationship at the first difficulty."]),
    ("Uranus in the 8th house brings sudden changes to shared resources and intimacy. This person goes through "
     "unexpected crises but recovers quickly.",
     ["Shared finances can change dramatically.",
      "They're interested in unconventional views on psychology and human nature.",
      "In intimacy they need freedom."],
     "At its best, it's adapting quickly to change. The trap is instability and detachment.",
     ["Keep a financial cushion in case shared affairs change.",
      "Talk openly about intimacy.",
      "See unexpected changes as an opportunity."]),
    ("Uranus in the 9th house makes the worldview free and unusual. This person looks for their own truth.",
     ["They reject ready-made answers.",
      "Their trips are often spur-of-the-moment.",
      "They choose unconventional education."],
     "At its best, it's original wisdom. The trap is rebelling against every tradition.",
     ["Study different views before rejecting them.",
      "Travel spontaneously, but safely.",
      "Share ideas without imposing them."]),
    ("Uranus in the 10th house brings surprises to the career. This person looks for independent work.",
     ["Their career can suddenly change direction.",
      "They don't get along well with authoritarian bosses.",
      "They're drawn to technology, innovation or a business of their own."],
     "At its best, it's a professional path entirely their own. The trap is constantly changing jobs and "
     "clashing with authority.",
     ["Look for work that offers freedom.",
      "Build a career on their own ideas.",
      "Don't quit at the first disagreement."]),
    ("Uranus in the 11th house feels right at home. This person looks for kindred spirits and dreams of a "
     "better future.",
     ["Their friends include many unusual people.",
      "They join progressive movements and communities.",
      "They dream of big changes that benefit many people."],
     "At its best, it's innovation within a community. The trap is distancing themselves from loved ones for "
     "the sake of ideas.",
     ["Find communities of like-minded people.",
      "Make dreams real with concrete steps.",
      "Keep friendships warm, not just based on shared ideas."]),
    ("Uranus in the 12th house brings a hidden need for freedom. This person changes on the inside, quietly.",
     ["Their decisions often ripen unnoticed and then appear suddenly.",
      "They may keep a wish for change to themselves for a long time.",
      "Their intuition kicks in unexpectedly — and accurately."],
     "At its best, it's a calm independence from other people's opinions and a fine intuition. The trap is "
     "suppressed impulses and nervous tension.",
     ["Leave time for unhurried reflection alone.",
      "Voice the wish for change instead of bottling it up.",
      "Write down sudden hunches so they can check them later."]),
])

PH["Neptune"] = _ph([
    ("Neptune in the 1st house makes a person gentle and mysterious. They're finely attuned to others and "
     "change their image easily.",
     ["Their image keeps shifting, and others can find them hard to read.",
      "They easily absorb the mood around them.",
      "Others often see their own dreams in them."],
     "At its best, it's a feel for people and a gift for turning impressions into images. The trap is adapting "
     "to everyone and losing themselves.",
     ["Keep clear personal boundaries.",
      "Look after sleep and physical rest.",
      "Express their sensitivity through creative work."]),
    ("Neptune in the 2nd house blurs the relationship with money and values. This person cares more about the "
     "spiritual than the material.",
     ["Keeping track of money can be hard for them.",
      "They may earn through creative work or helping others.",
      "Their generosity sometimes hurts them."],
     "At its best, it's harmony between the material and the spiritual. The trap is financial muddle.",
     ["Write down income and spending at least once a week.",
      "Check financial offers with an adviser they trust.",
      "Look for income in creative work."]),
    ("Neptune in the 3rd house makes thinking imaginative. This person thinks in pictures and feelings.",
     ["They write, draw or tell stories with imagination.",
      "They may skip over details and facts.",
      "Intuition tells them more than logic does."],
     "At its best, it's creative language and intuitive understanding. The trap is confusion in agreements.",
     ["Check facts before important decisions.",
      "Keep a notebook for images and plans.",
      "Double-check that they've understood an agreement correctly."]),
    ("Neptune in the 4th house makes the home a place of dreams. This person looks for an ideal refuge.",
     ["They may idealize their family or see it as tangled.",
      "They create a peaceful atmosphere at home.",
      "There may be unspoken things in the family's history."],
     "At its best, it's a home that's a refuge for the soul. The trap is illusions about family.",
     ["See relatives as they really are.",
      "Have a quiet corner at home for peace.",
      "Talk about unspoken family matters when they feel ready."]),
    ("Neptune in the 5th house makes love and creativity romantic. This person loves to dream.",
     ["They fall in love with an ideal.",
      "Creative work is their main source of joy.",
      "With children they're tender and attentive."],
     "At its best, it's inspired creativity. The trap is disappointment in love.",
     ["Create regularly, not only when the mood strikes.",
      "See the person they love without embellishment.",
      "Combine dreams with real steps."]),
    ("Neptune in the 6th house turns work into service. This person wants to help.",
     ["They choose work where they can help others or create.",
      "They can be absent-minded about routine.",
      "Their body reacts sensitively to fatigue and stress."],
     "At its best, it's work with their heart in it. The trap is fatigue and duties without clear limits.",
     ["Keep a clear schedule of tasks.",
      "Watch over sleep and meals.",
      "Agree clearly on what they're responsible for at work."]),
    ("Neptune in the 7th house idealizes partnership. This person looks for a kindred soul.",
     ["They may idealize a partner.",
      "They're drawn to creative or sensitive people.",
      "They're ready to sacrifice a great deal for a relationship."],
     "At its best, it's deep emotional closeness. The trap is giving themselves without limits and later "
     "waking up to a bitter truth.",
     ["See a partner realistically.",
      "Protect their boundaries in the couple.",
      "Say what they expect rather than waiting for it to be guessed."]),
    ("Neptune in the 8th house makes intimacy deep and mysterious. This person senses the invisible.",
     ["They're drawn to mysteries and spirituality.",
      "Shared finances can get tangled.",
      "To them, intimacy is a merging of souls."],
     "At its best, it's deep intuition and compassion. The trap is financial muddle and a loss of boundaries.",
     ["Keep shared money transparent for both people.",
      "Don't dissolve completely into a loved one.",
      "Study spiritual practices from reliable sources."]),
    ("Neptune in the 9th house looks for spiritual meaning. This person dreams of an ideal worldview.",
     ["They're drawn to spiritual teachings.",
      "Travel can be a pilgrimage for them.",
      "They tend to idealize teachers."],
     "At its best, it's a faith that gives strength and meaning. The trap is accepting other people's teachings "
     "without testing them.",
     ["Test teachings against their own experience.",
      "Travel with intention, with a purpose.",
      "Hold convictions of their own, not just borrowed ones."]),
    ("Neptune in the 10th house turns the career into a calling. This person looks for meaningful work.",
     ["They're drawn to art, helping others or spiritual professions.",
      "Their career path may be unclear.",
      "People may see an idealized image in them."],
     "At its best, it's a calling that inspires. The trap is vague goals.",
     ["Set concrete goals.",
      "Choose work that has meaning.",
      "Build a reputation on real deeds."]),
    ("Neptune in the 11th house makes friendship idealistic. This person dreams of a better society.",
     ["Their friends are often creative or spiritually minded.",
      "They idealize communities.",
      "Their dreams for the future are big and hazy."],
     "At its best, it's working for the common good. The trap is expecting friends to be perfect.",
     ["See friends without embellishment.",
      "Turn dreams into a plan.",
      "Choose communities with clear goals."]),
    ("Neptune in the 12th house feels right at home. This person has a deep inner world and strong intuition.",
     ["They need time alone.",
      "Dreams and intuition are important clues for them.",
      "They easily feel compassion for other people's pain."],
     "At its best, it's spiritual depth and creativity. The trap is escaping from reality.",
     ["Have a few minutes of silence every day.",
      "Note down the dreams they remember.",
      "Stay in touch with reality: tasks, people, the body."]),
])

PH["Pluto"] = _ph([
    ("Pluto in the 1st house makes a person strong and magnetic. They leave a deep impression.",
     ["People feel their presence immediately.",
      "They have been through deep changes of personality.",
      "Others may see them as closed off or overly intense."],
     "At its best, it's inner strength and the capacity for renewal. The trap is keeping everything under "
     "control and letting no one in.",
     ["Trust people gradually.",
      "Use their influence for good.",
      "Let go of the need to control everything."]),
    ("Pluto in the 2nd house brings deep changes to money and values. This person may travel the road from "
     "scarcity to plenty.",
     ["For them, money is tied to a sense of power.",
      "They may have a gift for finance.",
      "Their values change profoundly over time."],
     "At its best, it's strength in resources and self-worth. The trap is an obsession with money.",
     ["Keep self-worth separate from money.",
      "Learn about finance deliberately, without rushing.",
      "Let go of things they no longer need."]),
    ("Pluto in the 3rd house makes thinking deep and penetrating. This person sees to the heart of things.",
     ["They say little, but to the point.",
      "They're drawn to mysteries and research.",
      "Their words can carry great power."],
     "At its best, it's a penetrating mind. The trap is using words to manipulate.",
     ["Use words in the service of truth.",
      "Explore deep subjects.",
      "Listen without suspicion."]),
    ("Pluto in the 4th house brings deep change to family, home and inner foundations. This person senses that "
     "their roots are more complicated than they look from outside.",
     ["They notice hidden currents in the family that others don't see.",
      "Their reactions to relatives are sometimes stronger than the situation calls for: an old story is "
      "playing out in them.",
      "They treat home on an all-or-nothing basis: one moment they want to leave it all behind, the next they "
      "hold on to the old for too long."],
     "At its best, it's honesty and depth: this person re-examines family habits and decides for themselves "
     "what to take with them. The trap is repeating old family patterns of control, or confusing loyalty to "
     "the family with duty.",
     ["Change the space at home gradually, in small steps.",
      "Notice when a reaction is bigger than the present situation.",
      "Have a steady way to talk things out: a journal, someone close, or a therapist."]),
    ("Pluto in the 5th house makes love and creativity passionate. This person experiences them deeply.",
     ["Their love is intense and changes them.",
      "Their creative work is deep and powerful.",
      "Their relationships with children are deep and important."],
     "At its best, it's creativity that changes both the creator and the audience. The trap is keeping a loved "
     "one or children under control.",
     ["Express passion in creative work.",
      "Give freedom in love.",
      "Don't over-control children."]),
    ("Pluto in the 6th house makes work a place of change. This person strives to improve everything.",
     ["They throw themselves deeply into their work.",
      "They're keen to change working methods for the better.",
      "Their body tells them when it's time to change their way of life."],
     "At its best, it's the ability to transform a way of working from the ground up. The trap is living only "
     "for work.",
     ["Keep a balance between work and rest.",
      "Listen to the body's signals.",
      "Change work habits gradually."]),
    ("Pluto in the 7th house makes partnership a place of deep change. This person attracts strong partners.",
     ["Relationships change them profoundly.",
      "There may be a power struggle in the couple.",
      "Their partnerships are very intense."],
     "At its best, it's a deep partnership that makes both people stronger. The trap is control and jealousy.",
     ["Build equal relationships.",
      "Talk to a partner about their fears.",
      "Give up trying to control a partner."]),
    ("Pluto in the 8th house feels right at home. This person has a deep power of recovery.",
     ["They go through crises and are reborn.",
      "They're drawn to the mysteries of existence.",
      "Shared resources may play a big part in their life."],
     "At its best, it's a strength that heals themselves and others. The trap is an obsession with control.",
     ["Trust the process of change.",
      "Stand by others in their crises.",
      "Keep clear agreements about what's shared."]),
    ("Pluto in the 9th house makes the worldview deep. This person pursues the truth to the very end.",
     ["Their beliefs can change radically.",
      "They study philosophy or spirituality in depth.",
      "Travel can change them."],
     "At its best, it's deep wisdom. The trap is demanding that others believe the same way.",
     ["Open up to other points of view.",
      "Study the subjects that interest them thoroughly.",
      "Share their truth without pressure."]),
    ("Pluto in the 10th house makes the career a place of power. This person seeks influence.",
     ["They can achieve great influence.",
      "Their career can change from the ground up.",
      "Relationships with authority figures can be difficult."],
     "At its best, it's power that changes society for the better. The trap is a thirst for power.",
     ["Use influence responsibly.",
      "Build a career on their values.",
      "Share power with the team."]),
    ("Pluto in the 11th house makes friendship deep. This person wants to change their community.",
     ["Friends have a strong influence on them.",
      "They may lead groups.",
      "Their friendships can be intense."],
     "At its best, it's a strength that brings people together. The trap is control within the group.",
     ["Build friendships between equals.",
      "Direct their influence in the group toward the common good.",
      "Choose communities wisely."]),
    ("Pluto in the 12th house hides a deep strength. This person goes through change on the inside.",
     ["Some of their fears are buried so deep that even they don't notice them at first.",
      "Their intuition runs very deep.",
      "They may help others behind the scenes."],
     "At its best, it's deep healing. The trap is keeping what frightens them inside instead of talking "
     "about it.",
     ["Work through deep fears with a professional.",
      "Pay attention to recurring dreams.",
      "Trust their inner sense."]),
])
