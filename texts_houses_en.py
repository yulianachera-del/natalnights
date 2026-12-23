"""«Houses of your chart» in English (stage 4 of the English version, part 5, 21.12.2026).

The same pieces as the Ukrainian step (houses.house_item, texts_houses_chart, texts_houses_art): what the house is
(HOUSE_ABOUT + the cusp line — «Full» only), the sign on the cusp and what it means in life (HOUSE_LIFE by the
element of the sign: (life, practical step)), intercepted signs, the planets in the house, the ruler and where it
leads (RULER_IN_HOUSE[house][house of the ruler]), and «What helps» — the cusp, each planet, the ruler.
Keys are the Ukrainian ones: houses 1–12, elements «вогонь», «земля», «повітря», «вода».
"""

TITLE = "Houses of your chart"
INTRO = ("The twelve houses are the areas of life, from personality and money to calling and the inner world. A "
         "cusp is where a house begins: the sign on it shows how you enter that area. Planets in a house make the "
         "area more noticeable, and the ruler of the house — the planet that rules the sign on the cusp — shows "
         "which other area it's tied to.")
LEVELS = ("How noticeable a house is depends on the planets in it (the Sun and Moon count for more) and on whether "
          "it's an angular house — the 1st, 4th, 7th or 10th. The strongest house (or several strong ones) has a "
          "larger heading.")
STRONG_ONE = "strongest house"
STRONG_MANY = "strong house"
ITEM_TITLE = "{nth} house — {sign}"

HOUSE_ABOUT = {
    1: "The 1st house is the way you show up in the world: your body, your manner, the first impression you make "
       "and the way you start new things. Its gift is naturalness: when you're not playing a part, people sense it "
       "without words. It also holds a growth area — noticing when you act as comes naturally to you, and when out "
       "of a habit that once helped. Anything that brings you back to your own body and your own pace supports "
       "it.",
    2: "The 2nd house is about what you lean on: money, possessions, physical sensations, skills and your own "
       "values. Its gift is the ability to create stability with your own hands. The growth area here is to "
       "separate your worth from the figure in your account or from other people's opinion, because the feeling "
       "of “I have everything I need” often rests on more than money.",
    3: "The 3rd house is your nearest surroundings: thoughts, words, learning, neighbours, brothers and sisters, "
       "short trips. It holds the gift of curiosity and of connecting people and ideas. The growth area is not to "
       "drown in a stream of information and to hear what you really think; conversation, writing and the habit "
       "of being surprised by everyday things all help.",
    4: "The 4th house is the deepest point of the chart: home, family, roots and a sense of inner shelter. Its "
       "gift is a footing that can hold even when everything outside is shaky. The growth area is to notice which "
       "family habits you carry out of inertia and which you choose yourself. So it's worth looking after a place "
       "where you can be yourself, without any roles.",
    5: "The 5th house is about the joy of expressing yourself: creative work, play, falling in love, children and "
       "everything you do from the heart. Its gift is a vitality that appears when you allow yourself to be seen. "
       "The growth area is to create for the sake of the process, not only for applause. A good hint here is "
       "whatever warms you so much that you forget the time.",
    6: "The 6th house is everyday life: work, looking after your body, routine and small useful tasks. This is "
       "where the gift of skill that grows through repetition is born, along with the ability to be useful. The "
       "growth area is not to turn care into self-criticism, and to leave room for rest. Your body is a good "
       "adviser in this area: it's often the first to hint that the rhythm of your life needs to change.",
    7: "The 7th house is where you meet the Other: partnership, marriage, close agreements, and open disagreements "
       "too. Its gift is the ability to see yourself in the mirror of a relationship and to grow together. That's "
       "why the growth area here is to notice which of your own traits you'd rather see in partners than in "
       "yourself. An honest balance between “I” and “we” helps.",
    8: "The 8th house is about depth: intimacy, trust, shared money, loss and renewal. Its gift is the strength to "
       "go through change and come out more experienced and wiser. The growth area is to allow yourself to trust "
       "without losing yourself, and to let go of what has already ended. You may have noticed that after the "
       "hardest changes you had more strength than before them.",
    9: "The 9th house is about the wide view: your worldview, faith, higher education, travel and the search for "
       "meaning. Its gift is the ability to see the whole and to inspire others with your picture of the world. "
       "The other side of this strength, and so the growth area, is a tendency to mistake your own truth for the "
       "truth, so it helps to keep your beliefs open. Travel, study and conversations with people who think "
       "differently support it.",
    10: "The 10th house is the highest point of the chart: calling, career, reputation and your contribution to "
        "the world. It holds the gift of taking responsibility and building something that will outlast a single "
        "day. The growth area is to look for recognition that fits your own values, not only other people's "
        "expectations. A good guide can be work you'd like to put years into.",
    11: "The 11th house is about community: friends, like-minded people, teams and dreams of the future. Its gift "
        "is the ability to bring people together around an idea, and the sense of being part of something bigger. "
        "The growth area is to stay yourself in a group and to choose dreams that are truly yours. It's worth "
        "valuing the people around whom your future seems closer.",
    12: "The 12th house is the quietest part of the chart: the inner world, dreams, solitude, compassion and what "
        "works unseen. Its gift is sensitivity, imagination and the ability to feel what's left unsaid. The "
        "growth area is to tell your own feelings apart from the ones you've picked up from others, and not to "
        "dissolve in other people's pain. Quiet, creative work and time alone with yourself support it.",
}

# «In your chart the sign on the cusp is {sign}, so you usually enter {HOUSE_ENTRY} {SIGN_STYLE}.»
HOUSE_ENTRY = {
    1: "every new beginning",
    2: "matters of money and values",
    3: "learning and conversation",
    4: "home and family life",
    5: "creative work and love",
    6: "daily work and looking after yourself",
    7: "partnership",
    8: "intimacy and deep change",
    9: "the search for meaning and faraway travel",
    10: "your career and public life",
    11: "friendship and shared projects",
    12: "quiet and your inner life",
}
CUSP_LINE = "In your chart the sign on the cusp is {sign}, so you usually enter {entry} {style}."
CUSP = "{sign} on the cusp: {life}"
CUSP_DOT = "{sign} is on the cusp. {life}"        # when the text already has a colon

# The sign on the cusp by its element: (what it looks like in life, a practical step)
HOUSE_LIFE = {
    1: {
        "вогонь": ("You get going fast: the first impression you make is energetic, decisions get made on the move, "
                   "and boredom wears you out more than tiredness does.",
                   "start your day with movement or a short task you can finish straight away — that gives your "
                   "energy a direction."),
        "земля": ("You go into new things carefully: first you take a good look, then you act reliably and see it "
                  "through; people often see you as calm and composed.",
                  "give yourself time to get used to a new place or new people, and don't compare your pace with "
                  "anyone else's."),
        "повітря": ("You make friends easily, through a conversation or a joke, and the first impression you make is "
                    "of a lively, sociable person.",
                    "when you need to make a decision about yourself, talk it through with someone or write it down "
                    "— in words you see more clearly what you want."),
        "вода": ("You sense the atmosphere first and only then show yourself; the mood of the people around you "
                 "passes to you quickly.",
                 "before an important meeting or a new beginning, give yourself a few minutes of quiet to tell your "
                 "own mood apart from other people's."),
    },
    2: {
        "вогонь": ("Money comes through initiative: a project of your own, a bold offer, something you started "
                   "first; but it goes just as fast, on a whim.",
                   "before a big purchase, wait a day, and to earn, look for work where the result depends on your "
                   "own energy."),
        "земля": ("Money grows slowly but surely: through steady work, a craft, things you can hold in your hands.",
                  "keep a simple record of your spending and a small reserve for a rainy day — it calms you better "
                  "than any promises."),
        "повітря": ("Your income is often tied to words, contacts and ideas: consulting, teaching, acting as a "
                    "go-between, several sources of income at once.",
                    "write down every agreement about money, and now and then check how many of your sources of "
                    "income are really working."),
        "вода": ("Your attitude to money is closely tied to your feelings: you spend more when you're anxious or "
                 "sad, and you save when you feel safe.",
                 "notice what mood you're in when you shop, and buy things that really make you feel at home."),
    },
    3: {
        "вогонь": ("You speak with fire and conviction, get carried away by new subjects, and dull details soon tire "
                   "you.",
                   "before an important conversation, jot down your three main points, so your enthusiasm doesn't "
                   "push the substance aside."),
        "земля": ("You think practically: you learn better from examples and your own experience than from theory, "
                  "and you speak to the point.",
                  "lock in new knowledge with action — try out straight away what you've read or heard."),
        "повітря": ("Thoughts and words are your natural element: you keep a conversation going easily, learn fast "
                    "and love swapping news.",
                    "have at least one source you read carefully and to the end, and now and then take a break from "
                    "the stream of messages."),
        "вода": ("You remember the mood of a conversation more than the words, and you sense well when someone "
                 "isn't saying everything.",
                 "for important conversations, choose a calm place and a person you trust, and write difficult "
                 "feelings down first."),
    },
    4: {
        "вогонь": ("For you, home is a place of movement and warmth: guests, celebrations together, repairs or "
                   "moving the furniture around; your family values sincerity and enthusiasm.",
                   "set up a corner at home for a hobby or for moving, and talk family disagreements over once "
                   "emotions have died down."),
        "земля": ("A home of your own, order and a reliable household matter to you; your family often passes on "
                  "practical skills and a sense of duty.",
                  "invest in your home gradually and sensibly — in things you use every day and in whatever gives "
                  "you a sense of stability."),
        "повітря": ("Home is a place of conversations, books and people; you need a space where you can think, and a "
                    "family you can talk to about anything.",
                    "make a place at home for reading or talking, and now and then ask your family about its "
                    "history."),
        "вода": ("Home is first of all an emotional shelter: you sense the mood of your family finely, and childhood "
                 "memories stay with you for a long time.",
                 "make sure there's a place at home where nobody disturbs you, and notice when old family feelings "
                 "come alive in the present."),
    },
    5: {
        "вогонь": ("Joy comes through play, excitement and a stage: you like being seen, falling in love "
                   "brightly and trying new things.",
                   "find something where you can show yourself — sport, the stage, public speaking — and don't "
                   "wait for the “perfect moment” to create."),
        "земля": ("You create with your hands and your body: cooking, gardening, crafts, dance; in love you value "
                  "reliability and touch more than grand words.",
                  "set aside regular time for a hobby with a tangible result, and allow yourself pleasure without "
                  "guilt."),
        "повітря": ("Joy comes from ideas, conversations and light flirting; your creative work is often tied to "
                    "words, music or photography.",
                    "share your creative work with people — posts, a club, a joint project — because feedback "
                    "inspires you most of all."),
        "вода": ("Creative work and love take hold of you deeply: music, images and stories move you to tears, and "
                 "falling in love touches your whole soul.",
                 "give your feelings a form — a drawing, a song, a journal — and in love, don't rush to give "
                 "everything at once."),
    },
    6: {
        "вогонь": ("At work you need pace and tasks with a challenge: routine soon gets boring, and how your body "
                   "feels depends on movement.",
                   "break dull tasks into short bursts of 20–30 minutes, and give your body some physical exercise "
                   "every day."),
        "земля": ("You work well to a plan and like a job done properly; your body is sensitive to your sleep and "
                  "eating habits.",
                  "keep a steady routine, but plan your rest as seriously as your work."),
        "повітря": ("Your working day is full of conversations, emails and switching between tasks; your nerves get "
                    "tired faster than your muscles.",
                    "put your tasks on a list to free up your head, and take breaks without your phone."),
        "вода": ("The atmosphere at work matters to you: in a friendly team you work with devotion, and tension "
                 "around you soon shows in how you feel.",
                 "notice how your body reacts to conflict, and don't take on other people's tasks out of pity "
                 "alone."),
    },
    7: {
        "вогонь": ("You're drawn to bold, vivid partners, and relationships develop fast and passionately; "
                   "arguments can be heated but short.",
                   "in a quarrel, pause before you answer, and don't forget to tell your partner out loud that you "
                   "value them."),
        "земля": ("In a partnership you value reliability, shared plans and things you do together; you take a long "
                  "look first, but then build a relationship for years.",
                  "agree on concrete things — money, household matters, time together — and don't put off a "
                  "conversation about what doesn't suit you."),
        "повітря": ("You need a partner you can talk to: shared interests, equality and respect for personal space "
                    "matter a great deal.",
                    "in your relationship, talk not only about ideas but about feelings too, and say honestly how "
                    "much freedom you need."),
        "вода": ("For you, a relationship is about emotional closeness: you sense your partner deeply and look for "
                 "someone you feel safe with.",
                 "say plainly what you need instead of waiting for it to be guessed, and notice when caring for "
                 "your partner crowds out caring for yourself."),
    },
    8: {
        "вогонь": ("You go through crises actively: you act the moment something breaks and quickly start again; in "
                   "intimacy you value passion and openness.",
                   "in hard moments, first let your emotions out through movement, and only then make decisions "
                   "about shared money or relationships."),
        "земля": ("Shared money, loans, inheritance and insurance call for clarity and order from you; trust in "
                  "intimacy grows out of reliable actions.",
                  "put shared finances in writing, and review them every few months."),
        "повітря": ("Change is easier for you to live through when you can talk over what happened and find an "
                    "explanation; you agree on money and intimacy in words.",
                    "in a crisis, talk to someone you trust, and remember that understanding something isn't the "
                    "same as feeling it and letting it go."),
        "вода": ("Deep change affects you strongly: losses and partings stay with you for a long time, but intimacy "
                 "for you is almost a merging.",
                 "give yourself time to grieve after endings, and keep money and personal space of your own even in "
                 "your closest relationships."),
    },
    9: {
        "вогонь": ("You look for meaning through adventure: trips, new teachers, bold ideas you want to share.",
                   "plan at least one trip or one new course of study a year, and test your beliefs in practice."),
        "земля": ("Your worldview is practical: you trust what's been tested by experience, and you value study "
                  "when it gives you a profession or a skill.",
                  "choose courses with a concrete result, and now and then read something outside your usual "
                  "views."),
        "повітря": ("You're inspired by ideas, books, languages and conversations with people from other countries; "
                    "your worldview takes shape through swapping thoughts.",
                    "learn a language or a culture that interests you, and discuss what you read with someone who "
                    "thinks differently."),
        "вода": ("You feel meaning with your heart: faith, a spiritual search, and the music and art of other "
                 "peoples touch you more deeply than theories.",
                 "on trips, leave time simply to be in a new place, and test your beliefs against your own "
                 "experience rather than only other people's words."),
    },
    10: {
        "вогонь": ("In your career you need a goal you can see from afar and the freedom to act; you naturally take "
                   "the initiative and lead others.",
                   "set yourself professional goals with a clear deadline, and choose work where you can see the "
                   "result of your own decisions."),
        "земля": ("Your career is built step by step: you value status earned through work, and stability rather "
                  "than a quick rise.",
                  "make a plan for several years ahead, and celebrate every stage you complete, not only the final "
                  "goal."),
        "повітря": ("Your profession is often tied to people, information and ideas: negotiation, media, teaching, "
                    "consulting; your reputation grows through your connections.",
                    "build your professional contacts, and be able to explain briefly what exactly you're useful "
                    "for."),
        "вода": ("It matters to you that your work has emotional meaning: helping, caring, creating; your "
                 "reputation rests on people's trust.",
                 "look for work that speaks to your heart, and protect your boundaries so work doesn't take all "
                 "your strength."),
    },
    11: {
        "вогонь": ("For you, friends are a team you can start something with: sport, projects, trips; you often "
                   "become the one who inspires the group.",
                   "join shared projects where you can take the lead, and listen carefully to other people's "
                   "ideas."),
        "земля": ("Your friendships are few and long-lasting: you value people you can rely on, and communities with "
                  "a concrete goal.",
                  "put your time into a few tried-and-true connections, and break your dreams of the future into "
                  "real steps."),
        "повітря": ("You have many acquaintances and interest groups: clubs, online communities, like-minded people "
                    "from different fields.",
                    "now and then check which communities really support you, and leave the ones that only take up "
                    "your time."),
        "вода": ("You look for closeness of heart in friends: a group is almost family to you, and it matters that "
                 "it feels warm.",
                 "choose a circle where you can show your vulnerable side, and notice when you take on other "
                 "people's problems out of a sense of duty alone."),
    },
    12: {
        "вогонь": ("Your inner world holds many wishes you don't always show; your strength is best restored by "
                   "walks alone, sport on your own or quiet creative work.",
                   "every week, plan time just for yourself, when you can move and don't have to explain anything "
                   "to anyone."),
        "земля": ("You recover through your body and through quiet: sleep, nature, simple handiwork with no one "
                  "watching.",
                  "look after regular sleep and time in nature, and write your worries down — on paper they become "
                  "more concrete and smaller."),
        "повітря": ("In the quiet your thoughts don't fall silent: you reflect a lot on your own, and your best ideas "
                    "often come before sleep.",
                    "keep a notebook by your bed, and now and then give yourself days without news or social "
                    "media."),
        "вода": ("You're very sensitive to the unseen: dreams, intuition, other people's moods; for you solitude is "
                 "a way to recover, not an escape.",
                 "after crowded places, give yourself time to recover — a shower, music, quiet — and learn to tell "
                 "which feelings are yours and which you've picked up from others."),
    },
}

# Intercepted signs: a whole sign inside the house, with no cusp of its own
INTERCEPTED_LINE = ("One more sign lies entirely inside this house — {sign}. It's called intercepted because no cusp "
                    "falls on it, so in this area it takes experience to learn to act {style}. The ruler of this "
                    "sign, {planet} ({sign_loc}, {nth} house), affects this house too.")
INTERCEPTED_TWO = ("Two more signs lie entirely inside this house — {sign1} and {sign2}. They're called intercepted "
                   "because no cusps fall on them: their qualities open up in this area not at once but with "
                   "experience. The rulers of these signs, {planet1} ({sign_loc1}, {nth1} house) and {planet2} "
                   "({sign_loc2}, {nth2} house), affect this house too.")

# Planets in the house
PLANETS_ONE = "{Planet} {loc} stands here and brings {gift} into this area."
PLANETS_TWO = "There are two planets here."
PLANETS_TWO_SAME = "There are two planets here, both {loc}."
PLANETS_MANY = ("{Count} planets have gathered here: this is one of the busiest areas of your chart, and a lot of "
                "your strength flows into it.")
PLANETS_MANY_SAME = "All of them are {loc}."
COUNT = {3: "Three", 4: "Four", 5: "Five", 6: "Six", 7: "Seven", 8: "Eight", 9: "Nine", 10: "Ten"}
ADDS_FIRST = "{Planet}{loc} brings {gift}"
ADDS_NEXT = "{planet}{loc} {gift}"

# An empty house — briefly; the variants go in turn among the empty houses of the chart
EMPTY = (
    "There are no planets here: this area lives more quietly, and its story is told by the ruler.",
    "There are no planets here: this area opens up gradually, with experience, and the ruler gives the hint.",
    "This house is empty — an ordinary thing in any chart: its theme is revealed by the ruler.",
    "Without planets, this area rarely becomes the centre of events; where its energy flows can be seen from the "
    "ruler.",
)

RULER = "The ruler is {planet} {sign_loc}, in the {nth} house. {text}"
RULER_SAME = "The ruler is {planet}, right here in the {nth} house. {text}"
RULER_TRAD = "The traditional ruler is {planet} {sign_loc}, in the {nth} house. {text}"
RULER_TRAD_SAME = ("The traditional ruler is {planet} {sign_loc}, also in the {nth} house, so the tie between these "
                   "areas is especially strong.")
RULER_FALLBACK = "The energy of this house is directed towards {area}."

# The ruler of house X stands in house Y: RULER_IN_HOUSE[X][Y]
RULER_IN_HOUSE = {
    1: {
        1: "Your energy comes back to you: your personality, your body and your own path are one of the main themes "
           "of your life. It gives you a strong sense of yourself; it's just worth noticing now and then where "
           "independence turns into loneliness.",
        2: "You most likely assert yourself through what you create and own: your skills, money, things. Your "
           "self-respect grows stronger when you rely on your own resources, and it helps to notice that your "
           "worth doesn't equal your wealth.",
        3: "You often find yourself through words, learning and ties with the people around you. A conversation, a "
           "piece of writing or a new skill becomes your way of telling the world who you are.",
        4: "Your personality grows from your roots: home, family and an inner shelter noticeably affect how you "
           "feel in the world. You may have noticed that your strength appears when everything at home is in its "
           "place.",
        5: "You open up most fully through creative work, play and love. When you do something from the heart, "
           "you're most like yourself, so joy can be a real guide for you.",
        6: "You can show yourself well through your work, your skill and being useful. Work and your daily rhythm "
           "shape your personality, and it's worth making sure that rhythm has room for looking after yourself.",
        7: "You get to know yourself through others: partnership and close agreements seem to play a big part in "
           "your life. Your resource is the ability to reach agreement; your growth area is not to hand others "
           "the right to decide who you should be.",
        8: "Your path runs through depth: crises, intimacy and renewal can make you stronger and wiser. It helps to "
           "notice that every ending frees up room for a new stage of life.",
        9: "You grow through the search for meaning, through study and travel. You need a wide horizon, and the "
           "broader your picture of the world becomes, the more confident you feel in it.",
        10: "Your personality is directed towards a calling and a visible role in the world. Achievements matter to "
            "you, and the ones that please you most are those in which you recognise yourself, not only other "
            "people's expectations.",
        11: "You find yourself easily among like-minded people and in dreams of the future. Friendship and shared "
            "projects make you stronger, and the growth area is to keep your own voice even in the closest team.",
        12: "Part of your strength may be hidden: a lot of what matters happens in your inner world, in quiet and "
            "imagination. It's worth giving yourself time alone, because that's often where the answer to who you "
            "are appears.",
    },
    2: {
        1: "Your resources are closely tied to you: money and values often come through your personal initiative "
           "and talents. It helps to notice that you earn best when you act in your own way.",
        2: "The theme of resources is self-sufficient: you know how to create your own stability and look after "
           "what you've built. That's a great support; it's just worth not mistaking security for a reluctance to "
           "change anything.",
        3: "Resources can come through words, knowledge and connections: teaching, writing, trade, acting as a "
           "go-between. Your thoughts and your ability to explain have real value, and it's worth recognising it.",
        4: "Your sense of your own worth is tied to home and family: property, a family business or simply a cosy "
           "place of your own. You may have noticed that a reliable home matters more to you than any sum of "
           "money.",
        5: "Money and values are intertwined with creative work and joy: what you love doing can become a source "
           "of income. The growth area is to tell generosity from the heart apart from risk for the thrill of it.",
        6: "Resources mostly come through daily work and skill. You know how to earn through conscientiousness, and "
           "it's worth remembering that health and rest are part of your capital too.",
        7: "Your resources are tied to partners: joint ventures, clients or marriage can noticeably affect your "
           "wellbeing. It helps to make sure your own values don't get lost in financial agreements.",
        8: "Your own money often turns into shared money: loans, inheritance, a partner's money or trust in "
           "business. Your resource is the ability to work with other people's resources; the growth area is to "
           "keep clear boundaries between what's yours and what's shared.",
        9: "Your values are closely tied to your worldview, study and faraway horizons: education, ties abroad or "
           "teaching can bring an income. Your sense of having enough is often measured in meaning rather than in "
           "money.",
        10: "Resources most often come through your career and professional reputation. You can earn well through "
            "your work, and the income that satisfies you most is the one that matches your values.",
        11: "Resources are tied to friends, communities and plans for the future: a team or a circle of "
            "acquaintances can support your wellbeing. It's worth investing in what brings your dreams closer.",
        12: "Your attitude to money and values has a quiet, inner side: resources can come through creative work, "
            "helping others or work that goes unseen. It helps to notice when generosity turns into self-denial.",
    },
    3: {
        1: "Your mind and your words are part of your image: people often know you by the way you talk and think. "
           "It's a gift for persuasion; it's just worth leaving room to listen to others.",
        2: "Your thoughts and knowledge want to be put to practical use: you know how to turn ideas into a "
           "resource. It helps to notice which of your knowledge is already worth more than you're used to "
           "thinking.",
        3: "The theme of communication and learning is strengthened: you're most likely a born conversationalist, "
           "student and messenger. The gift is a lively curiosity; the growth area is to finish what you've started "
           "before you get carried away by something new.",
        4: "Your thoughts and conversations are closely tied to home and family: many important conversations "
           "happen among your family. You may have noticed that you think best where you feel at home.",
        5: "Words and the mind become a way to create: you know how to tell a story, play with words and capture "
           "attention. It's worth giving your ideas a stage — writing, teaching or simply stories for the people "
           "close to you.",
        6: "Your mind is directed towards practical matters: analysis, organising, daily work with information. "
           "That's a gift for being useful; the growth area is not to turn small worries over and over in your "
           "head.",
        7: "You seem to think best in dialogue: partners and people you talk to sharpen your ideas. Your resource "
           "is the ability to reach agreement in words; it helps to notice when you agree just to keep the peace.",
        8: "Your mind reaches for depth: secrets, psychology, difficult conversations. You can talk about what "
           "others keep quiet about, and the people around you feel that they're truly heard.",
        9: "Everyday thoughts lead to big questions: from conversation and reading you move on to a worldview and "
           "philosophy. The gift is the ability to explain complicated things; it's worth checking your "
           "conclusions against other views.",
        10: "Words and knowledge work for your career: communication, writing, teaching or the media can become a "
            "professional support. Your voice carries weight when your own convictions stand behind it.",
        11: "Your thoughts and conversations are tied to friends and communities: you easily find like-minded "
            "people and swap ideas in a circle. It helps to notice which conversations bring you closer to your "
            "own future.",
        12: "A large part of your thinking happens inside: imagination, dreams, quiet reflection. Words come from "
            "deep down, and writing or a journal can help you hear yourself.",
    },
    4: {
        1: "Family and roots show in your personality: you seem to carry home with you, and people often sense it "
           "in your manner. It helps to notice which family traits you choose consciously and which you live out "
           "of habit.",
        2: "Home and family are closely tied to your resources: property, family support or a home of your own "
           "give you a sense of stability. It's worth investing in a place where you feel truly at peace.",
        3: "Home life is intertwined with conversation, learning and the people nearest to you: brothers and "
           "sisters, neighbours and relatives play a noticeable part. Your home may well be a place that's always "
           "full of conversations, books and guests.",
        4: "The theme of home is self-sufficient and strong: your roots give you a deep footing. It's worth looking "
           "after your shelter, because that's where you draw strength for everything else.",
        5: "Home can be a place of joy, creative work and children for you. Your strength comes most of all when "
           "at home you can play, create and love, not only carry out your duties.",
        6: "Home life is tied to daily work and care: your home can be both a workplace and a space for caring "
           "habits. It helps to notice when caring for everyone leaves little room for caring for yourself.",
        7: "Your sense of home is tied to partnership: a person close to you often becomes your shelter. Your "
           "resource is the ability to create a shared cosiness; the growth area is not to look to a partner for "
           "all your support.",
        8: "Your roots may have a deep, difficult history: family secrets, inheritance or losses you've been "
           "through affect your sense of home. Working with that past can become a source of great strength.",
        9: "Your sense of home is tied to faraway horizons: another country, another culture or your own worldview "
           "can become a real shelter. It helps to notice where you feel at home even far from where you were "
           "born.",
        10: "Home and career are closely woven together: your family may influence your choice of calling, and "
            "professional achievements your sense of a footing. It's worth finding a balance, so one area doesn't "
            "take all the strength from the other.",
        11: "Friends and like-minded people can become a second family for you. Home for you is where you share "
            "values and dreams, and that circle is worth valuing.",
        12: "Your roots have a quiet, hidden side: family feelings and stories that aren't always talked about. "
            "Time alone, memory and inner work help you find a deep, steady footing.",
    },
    5: {
        1: "Creative work and joy are part of your personality: people notice your liveliness and your wish to "
           "play. You open up best when you allow yourself to be seen, and you don't have to wait for a special "
           "occasion for that.",
        2: "Creative work and pleasure can become a resource: a hobby that brings an income, or the ability to "
           "enjoy simple things. It helps to notice when spending on pleasure really fills you up and when it only "
           "distracts you.",
        3: "Joy often comes through words, learning and conversation: stories, letters, games of the mind. Your "
           "creativity may come out most easily in writing or in conversations with the people close to you.",
        4: "Creative work and joy are closely tied to home: children, family celebrations or a cosy workshop at "
           "home. It seems easiest for you to create where you feel safe.",
        5: "Creative work and joy take an especially noticeable place in your life: you need room for play, love "
           "and self-expression. This gift is worth feeding regularly, not only when there's time left over.",
        6: "Your creativity wants to become a craft: you can turn inspiration into everyday skill. The growth area "
           "is not to turn what you love into one more duty, and to leave room for play in it.",
        7: "Joy and creative work blossom in a relationship: love, joint projects or a creative partnership can inspire "
           "you most of all. It helps to notice where you create for yourself and where you create to please your "
           "partner.",
        8: "Your creative work and love have depth and power: you can put your whole heart into them. Your "
           "passions can be intense, and that passion becomes a resource when it leaves room for trust and "
           "lightness.",
        9: "Joy is tied to wide horizons: travel, study, new cultures and ideas inspire you to create. You may have "
           "noticed that you fall in love with whatever widens your picture of the world.",
        10: "Creative work can become part of your calling: what you do from the heart can win recognition. It's "
            "worth keeping in your professional work the joy that once led you to it.",
        11: "Joy comes through friends and communities: creative work, games and celebrations with like-minded "
            "people. Friends can become the audience and co-authors of your plans, and that circle is worth "
            "valuing.",
        12: "Your creativity has a quiet, inner side: imagination, dreams and hours alone often give birth to your "
            "best ideas. It helps to give yourself time to create without an audience, just for yourself.",
    },
    6: {
        1: "Daily work and looking after your body show in your image: people may see you as a doer. How you feel "
           "is closely tied to the rhythm of your day, so it's worth shaping that rhythm to suit you.",
        2: "Work and resources are closely tied: you can earn through conscientiousness and skill. It helps to "
           "remember that health is a resource too, and to invest no less in it than in your work.",
        3: "Your daily work is tied to words and connections: correspondence, learning, trips, exchanging "
           "information. You may work best when your routine has room for movement and new conversations.",
        4: "Work and home are closely intertwined: remote work, a family business or caring for relatives. The "
           "growth area is to separate work time from home time, so home stays a place to rest.",
        5: "Everyday tasks go best when there's joy and creativity in them. You need work where you can play and "
           "invent, not only carry out instructions.",
        6: "The theme of work and looking after yourself is strengthened: you know how to build useful habits. This "
           "gift supports you when your routine leaves room for rest, not only for duties.",
        7: "Your work is often tied to other people: partners, colleagues, clients. You can work well in a pair, "
           "and it helps to notice when helping a partner takes strength away from your own tasks.",
        8: "Daily work can touch deep themes: psychology, finance, working with crises. Your body may feel stress "
           "sharply, so it's worth taking recovery as seriously as work.",
        9: "Your work seeks meaning and a wide horizon: study, teaching, ties abroad. It matters to you to "
           "understand why you do what you do, and that understanding gives you strength for everyday life.",
        10: "Daily work leads to a career: your conscientiousness and skill can become visible. It's just worth "
            "making sure ambition doesn't take away your body's time to rest.",
        11: "Your work is tied to teams and communities: joint projects, volunteering, like-minded colleagues. It "
            "helps to look for a circle where daily work brings a shared dream closer.",
        12: "Your work often has a quiet side: working behind the scenes, in supporting roles or where compassion "
            "is needed. It's worth listening to your body, because it may quietly hint when you need a pause.",
    },
    7: {
        1: "Partnership is closely tied to your personality: relationships noticeably shape how you show yourself. "
           "You can bring a lot of your own initiative into a couple, and it helps to leave room for your "
           "partner's voice.",
        2: "Relationships are tied to resources and values: shared money, mutual support, similar views on what "
           "matters. You may feel most secure with a partner who shares your values.",
        3: "Your partnerships live through conversation: it matters to you that the person close to you is "
           "interesting to talk and think with. A partner may turn up among your neighbours, at school or college, "
           "or on a trip.",
        4: "Relationships are closely tied to home and family: a partner often becomes part of your roots. You can "
           "create a real shelter as a couple, and it's worth noticing which family patterns you bring into a "
           "relationship.",
        5: "Partnership blossoms when there's joy, play and romance in it. It matters to you that a relationship "
           "doesn't lose its lightness and creative spark over the years.",
        6: "Relationships are tied to everyday life and working together: a partner can also be a colleague, and "
           "care can be the everyday language of love. It helps to notice when helping turns into a duty that "
           "isn't returned.",
        7: "The theme of partnership is self-sufficient and strong: relationships take a noticeable place in your "
           "life. You can be a caring partner, and the growth area is to keep your own voice in any couple.",
        8: "Partnership reaches for depth: relationships can change you, and they touch on trust, shared resources "
           "and intimacy. This depth becomes a resource when both of you have the right to your own boundaries.",
        9: "Relationships are tied to faraway horizons: a partner may come from another culture or country, or "
           "share your search for meaning. It matters to you to grow together and to see the world as wider with "
           "the person close to you.",
        10: "Partnership is tied to your career and public life: relationships can affect your reputation, and "
            "business partnerships can go especially well. It's worth making sure the couple still has room for "
            "private life.",
        11: "Relationships often grow out of friendship: a partner becomes your closest friend, and the couple "
            "part of a wider circle. Freedom and shared dreams matter to you, and that's a good basis for a "
            "partnership.",
        12: "Partnership has a quiet, hidden side: a lot in a relationship happens without words, at the level of "
            "feeling. You can feel deep compassion for a partner, and it helps to notice where compassion turns "
            "into self-denial.",
    },
    8: {
        1: "Depth and the power of renewal show in your personality: people may sense intensity and insight in "
           "you. The changes you've been through seem to shape you more visibly than they do many others.",
        2: "Shared resources are tied to your own: a partner's money, inheritance or loans can affect your "
           "wellbeing. You can work skilfully with resources, and it helps to keep clear boundaries between "
           "what's yours and what's shared.",
        3: "Deep themes come alive in words: you can talk and write about what others avoid. You may be drawn to "
           "psychology, research or conversations after which something in life changes.",
        4: "The theme of depth is tied to family and roots: inheritance, family secrets or an experience of loss "
           "may be part of your story. Working with that past can give you a deep inner footing.",
        5: "Passion and depth show in creative work and love: you can give yourself to your passions completely. "
           "It helps to notice when intensity inspires you and when it starts to wear you out.",
        6: "Deep themes touch your daily work: research, finance, psychology, working with crises. Your body often "
           "responds sensitively to inner changes, so it's worth looking after gentle recovery.",
        7: "Depth and trust are lived through partnership: close relationships become the main space for your "
           "changes. Your resource is a capacity for real intimacy; the growth area is to keep yourself while "
           "trusting another.",
        8: "The theme of depth is focused on itself: you can go through crises and renew yourself. This gift works "
           "best when you allow yourself not only to endure change but also to rest after it.",
        9: "Deep experiences lead to the search for meaning: crises can push you towards a new worldview. You're "
           "drawn to philosophy, spiritual practices or faraway journeys that change the way you see things.",
        10: "Depth is tied to your calling: working with crises, finance, psychology or power can become part of "
            "your career. You can take responsibility in difficult moments, and that strength is worth "
            "recognising.",
        11: "The theme of depth touches friendship and communities: a team's shared resources or deep ties with "
            "like-minded people. It helps to notice which friends support you through change, and to value them.",
        12: "Depth has a quiet side: a lot of change happens inside, with no one watching. Time alone, dreams and "
            "inner work can help you live through losses and renew yourself.",
    },
    9: {
        1: "The search for meaning shows in your personality: people may sense openness, faith and a thirst for "
           "the new in you. You can inspire others with your vision, and it helps to leave room for other "
           "people's truth.",
        2: "Your worldview is tied to values and resources: education, teaching or ties abroad can bring an "
           "income. You may have noticed that money matters most when it opens up new horizons.",
        3: "Big ideas come through everyday conversation, reading and short trips. You can explain complicated "
           "things in simple words, and that ability is worth developing.",
        4: "Your worldview is closely tied to your family: the values, faith or traditions of your home seem to "
           "have strongly shaped how you see the world. It helps to notice which beliefs you took from your family "
           "and which you found yourself.",
        5: "The search for meaning shows in creative work, play and love: you can be inspired by new cultures and "
           "ideas. Your greatest joy may come from travel and study that grip you like a game.",
        6: "Your worldview wants to be put into practice: you can turn ideas into everyday work. It matters to you "
           "that work has meaning and that study has practical use.",
        7: "You often find meaning through partnership: a partner may be your teacher, your travelling companion "
           "or someone from another culture. It helps to notice where a shared view of the world brings you "
           "together and where it's worth keeping your own.",
        8: "Your worldview reaches for depth: secrets, psychology, spiritual practices. You can find meaning even "
           "in a crisis, and crises may be exactly what has changed your view of the world most.",
        9: "The theme of meaning is strengthened: study, travel and a philosophy of your own take a noticeable "
           "place in your life. This gift blossoms when you keep your beliefs open to new experience.",
        10: "Your worldview leads to a calling: teaching, science, law, publishing or international work can "
            "become a career. A professional role fulfils you most when it has a deeper meaning.",
        11: "The search for meaning is tied to friends and communities: like-minded people share your views and "
            "dreams. You can bring people together around an idea, and a circle where you're free to think is "
            "worth valuing.",
        12: "Your worldview has a quiet, inner side: a spiritual search, meditation, dreams and reflection on your "
            "own. Your most important answers may come not in arguments but in quiet.",
    },
    10: {
        1: "Your calling is closely tied to your personality: the way you show yourself can in itself become your "
           "work. You can lead others, and it helps to notice where your professional role takes the place of "
           "you yourself — your feelings, wishes and rest.",
        2: "Your career is tied to resources and values: finance, practical work or your own skills can become the "
           "support of your profession. It matters to you that work gives stability and matches your values.",
        3: "Your calling is tied to words and connections: communication, teaching, writing, the media or trade. "
           "Your voice can become a professional tool, and it's worth developing.",
        4: "Career and home are closely intertwined: a family business, working from home, or a profession tied to "
           "property and care. It helps to look for a balance in which achievements don't take away your "
           "shelter.",
        5: "Your calling is tied to creative work, play and joy: art, working with children, entertainment or "
           "anything done from the heart. The greatest recognition will most likely come from what you do with "
           "pleasure.",
        6: "Your career is built through everyday skill and usefulness: you can grow in your profession through "
           "conscientiousness. It's worth remembering that health is the basis of any achievement.",
        7: "Your calling is tied to other people: partnership, consulting, working with clients. A career in "
           "partnership often goes best for you, and it helps to notice which goals are yours and which are your "
           "partner's.",
        8: "Your career touches deep themes: finance, psychology, research, working with crises or with other "
           "people's resources. You can take responsibility where others find it hard, and that strength can "
           "become a professional support.",
        9: "Your calling is tied to wide horizons: education, science, law, travel or international ties. It "
           "matters to you that your professional path has meaning and widens your picture of the world.",
        10: "The theme of calling is self-sufficient and strong: your career and your place in the world take a "
            "noticeable place in your life. You can build for the long term, and the growth area is to remember "
            "that your worth isn't reduced to your job title.",
        11: "Your career is tied to teams, communities and the future: public work, networks, new ideas. Friends "
            "and like-minded people can open professional doors for you, and that circle is worth valuing.",
        12: "Your calling has a quiet side: working behind the scenes, in supporting, creative or spiritual "
            "professions. Your greatest contribution to the world may be invisible from outside, and that doesn't "
            "make it any less valuable.",
    },
    11: {
        1: "Friendship and dreams of the future show in your personality: people may see you as someone of "
           "community and new ideas. You find like-minded people easily, and it helps to keep your own path among "
           "them.",
        2: "Your dreams are tied to resources: friends and communities can support your wellbeing, and money can "
           "bring the future you want closer. It's worth investing in what matches your true values.",
        3: "Your friendships live through conversation: friends often turn up among neighbours, classmates or "
           "fellow students. You can bring people together with words, and shared ideas are born in a lively "
           "exchange of thoughts.",
        4: "Friends and family can intertwine: relatives become friends, and friends become part of home. It helps "
           "to notice how your dreams are tied to the wish for a reliable shelter.",
        5: "Friendship is tied to joy, play and creative work: celebrations, hobbies and creative projects "
           "together. It may be among friends that you most easily allow yourself to be seen.",
        6: "Friends often come through work and shared tasks: colleagues can become like-minded people. You can "
           "bring your dreams closer through daily work, and it's worth keeping time in everyday life for simple "
           "company.",
        7: "Friendship and partnership are closely tied: a partner can be your closest friend, and friends can "
           "lead you to important partnerships. It helps to make sure the couple leaves room for a circle of your "
           "own.",
        8: "Friendship reaches for depth: you value a few real friends you can go through change with. Such ties "
           "can become a support in hard times.",
        9: "Your friends are tied to wide horizons: like-minded people from other countries, communities built on "
           "shared views or a circle of fellow students. You find your people where they share your search for "
           "meaning.",
        10: "Dreams and friendship work for your calling: ties with a community can open up professional "
            "opportunities. Your career seems to fulfil you most when it serves a shared goal.",
        11: "Friendship and dreams of the future matter a great deal to you: communities and like-minded people "
            "take a noticeable place in your life. You can bring people together, and the growth area is to stay "
            "yourself even in your closest circle.",
        12: "Your dreams and friendships have a quiet side: some important ties may be invisible to others, and "
            "your dreams may be private. It helps to notice which wishes you keep to yourself, and little by "
            "little to give them room in your life.",
    },
    12: {
        1: "Your inner world noticeably affects your personality: people may sense sensitivity and depth in you "
           "even when you're silent. You can pick up other people's moods finely, and it's worth protecting your "
           "own boundaries.",
        2: "Your inner world is tied to resources: creative work, helping others or spiritual work can bring not "
           "only meaning but an income too. It helps to notice when generosity becomes excessive.",
        3: "Your inner life comes out in thoughts and words: imagination, writing, a journal or poetry. It may be "
           "easier for you to say what matters most on paper than out loud.",
        4: "Your inner world is closely tied to home and family: home can be your place of quiet and recovery. It "
           "helps to notice the family feelings and stories that affect you without words.",
        5: "A quiet depth shows in your creative work: imagination and inspiration can seem to come out of "
           "nowhere. You can create with deep feeling, and it's worth giving yourself room for that kind of "
           "creativity.",
        6: "Your inner world is tied to daily work: service, helping others, work that calls for compassion. Your "
           "body often responds sensitively to tiredness, so pauses and rest are especially important for you.",
        7: "Your inner world opens up most in partnership: a lot happens in a relationship without words. You can "
           "feel deep compassion for the person close to you, and the growth area is not to dissolve in your "
           "partner.",
        8: "Quiet and depth come together: you may be drawn to psychology, secrets and work with the unconscious. "
           "Dreams and intuition seem to tell you more than it appears.",
        9: "Your inner world leads to the search for meaning: spiritual practices, journeys to special places or "
           "philosophy. You may find your deepest answers when you allow yourself to be alone with the big "
           "questions.",
        10: "Your inner world is tied to your calling: creative, supporting or spiritual professions can become "
            "your work. You can bring subtlety and compassion into the world, and that's a great strength.",
        11: "Quiet is tied to communities: charity, support groups or a circle of friends you can be silent with. "
            "It helps to value the people around whom your inner world feels safe.",
        12: "The theme of the inner world is focused on itself: solitude, imagination and compassion take a "
            "noticeable place in your life. This gift supports you when you take time for quiet and don't forget "
            "to come back to the world.",
    },
}

# «What helps»
STEP_CUSP = "{sign} on the cusp"
STEP_PLANET = "{Planet} in the {nth} house"
STEP_RULER = "Ruler in the {nth} house"
# By the house the ruler stands in: how to support this area through the one the ruler leads to
RULER_STEP = {
    1: "develop this area through your own initiative: take it on yourself, without waiting for someone to "
       "suggest it.",
    2: "support this area with a financial footing: earnings and skills that bring an income are its best allies "
       "here.",
    3: "develop this area through learning and conversation: courses, books, swapping thoughts with the people "
       "close to you.",
    4: "support this area through home and family: what matters here is often settled among your family.",
    5: "live this area through creative work and joy: the more play there is, the more easily it opens up.",
    6: "build this area with daily habits: small regular steps achieve the most here.",
    7: "develop this area in partnership: look for an ally you can do it with.",
    8: "deepen this area through trust and honest conversations: psychology and a readiness for change help "
       "here.",
    9: "widen this area through study and travel: new knowledge opens up new opportunities here.",
    10: "develop this area through your profession and reputation: invest in your professional growth.",
    11: "develop this area through friends and communities: like-minded people open doors here.",
    12: "support this area with quiet and inner work: a journal, dreams, time alone.",
}

# «Why this?»
WHY_INTERCEPTED = "Intercepted sign (lying wholly inside the house): {sign}"
WHY_EMPTY = "This house holds none of the 10 planets"
RULE = ("a house runs from its cusp to the cusp of the next one; the sign on the cusp sets the tone, and the ruler "
        "of that sign shows where the area leads")
