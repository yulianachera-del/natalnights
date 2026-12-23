"""English texts for the tightest aspect of the Sun, Moon and Ascendant (texts_big3_pairs.PAIR_DEEP, 21.12.2026).

Same keys: (point, other point) → {"conj" | "soft" | "hard": (paragraph, step for «What helps»)}. A paragraph that
opens by restating the angle («Mars stands at a tense angle to your Sun: …») loses that opening when the bridge has
already said it (en_big3.drop_repeat), so such openings must stay one clause long and end in a colon.
"""

PAIR_DEEP = {
    ("Sun", "Moon"): {
        "conj": ("The Sun and Moon stand together, which means you were born at a New Moon: your will and your "
                 "feelings speak with one voice. You're all of a piece, you know what you want, and you rarely live "
                 "with an inner split. The flip side is that you sometimes struggle to see yourself from the "
                 "outside: whatever you feel, you take to be the truth. This combination shows its strength when"
                 " you check your inner certainty against the view of people you trust.",
                 "before an important decision, ask the opinion of one person who sees the situation differently "
                 "from you."),
        "soft": ("What you want and what you need to feel at peace are in agreement. You rarely go to war with "
                 "yourself, so it's easier for you to recover after hard times and to trust your own decisions. "
                 "Other people notice this inner harmony too: it feels calm around you. To keep it working, on "
                 "difficult days it's important to do what genuinely fills you up, not just what you \"should\".",
                 "in hard times, go back to simple things that both inspire and soothe you — that's your shortest "
                 "route back to balance."),
        "hard": ("The Sun and Moon stand at a tense angle: what you're striving for and what you need for peace of "
                 "mind often pull in different directions. Your work, say, calls you forward while your feelings "
                 "ask for home and quiet — or the other way round. That can bring a sense of being torn, or "
                 "tiredness from constantly having to choose. It turns into a strength when you stop picking one over "
                 "the other and look for a solution with room for both: then the tension becomes an engine that "
                 "keeps you moving.",
                 "when you make a decision, ask yourself two questions — \"What do I want?\" and \"What do I need to "
                 "feel at peace?\" — and look for the option that answers both."),
    },
    ("Sun", "Mercury"): {
        "conj": ("When two points merge, they work as one: who you are and what you think and say are almost "
                 "impossible to tell apart. That's why your voice sounds convincing: there's no gap between your "
                 "words and your convictions. The flip side is that criticism of an idea can easily feel like "
                 "criticism of you, and your own view can seem like the only possible one. This combination shows its strength when"
                 " you use words deliberately: you write, explain and persuade, but leave "
                 "room for another opinion.",
                 "when an idea of yours is criticised, remind yourself that it's the idea under discussion, not "
                 "you; to test yourself, talk through the opposite view with someone."),
    },
    ("Sun", "Venus"): {
        "conj": ("The Sun and Venus merge: love, beauty and a knack for getting along become part of who you are. "
                 "It comes naturally to you to be liked, to have taste and to make the world around you lovelier, "
                 "and people feel it. The flip side is that the wish to be liked can sometimes outweigh your own "
                 "opinion, and you may want to smooth over a conflict at any cost. The strength of this combination "
                 "lies in a charm that never requires you to betray yourself: you're loved most when you're "
                 "sincere.",
                 "in situations where you want to please everyone, first decide what you think, then look for a "
                 "gentle way to say it."),
    },
    ("Sun", "Mars"): {
        "conj": ("The Sun and Mars are fused: your will turns straight into action. You have plenty of energy, "
                 "determination and competitive spirit, and it's hard for you to sit idle. The flip side is haste, "
                 "sharpness and a readiness to argue where you could have reached an agreement. This combination shows its strength when"
                 " your fire has a worthy goal: a project, a sport, a challenge you "
                 "can win, rather than a fight with everyone in turn.",
                 "give your energy a physical outlet every day — sport, a brisk walk, work with your hands — and "
                 "you'll have more patience left for conversations."),
        "soft": ("Mars strengthens your Sun: wishes easily turn into steps. You take the initiative, have stamina "
                 "and can get down to work without long hesitation, and others often follow your lead. This is a "
                 "dependable resource, especially in new ventures and wherever courage is needed. It works best "
                 "when you set yourself goals deliberately rather than just reacting to circumstances.",
                 "set concrete goals with a date — your energy works best when it knows where to run."),
        "hard": ("Mars stands at a tense angle to your Sun: there's plenty of energy, but it easily spills into "
                 "arguments, haste or a fight with circumstances. Perhaps you've noticed that you're easily wound "
                 "up, and after a flare-up you're left feeling tired or sorry. The reason is that your will and "
                 "your way of acting don't always line up: you want one thing, and your hands are already doing "
                 "another. It turns into a strength when you aim this fire at a goal rather than at people: then "
                 "you're capable of great things.",
                 "when you feel a flash of irritation, give yourself ten minutes of movement or quiet before you "
                 "reply."),
    },
    ("Sun", "Jupiter"): {
        "conj": ("The Sun and Jupiter are fused: you have a natural optimism, generosity and faith that things will "
                 "work out. People sense your big-heartedness and come to you for support or inspiration, and doors "
                 "often open precisely because you believe they will. The flip side is a tendency to promise more "
                 "than you can deliver and to underestimate the effort involved. It becomes a strength when your "
                 "big vision is paired with a realistic plan.",
                 "before you agree to a new project, work out how much time it will really take."),
        "soft": ("Jupiter supports your Sun: you have optimism and a generous spirit, and help often arrives just "
                 "when you believe in it. You can see the bigger picture and inspire others. This is one of the "
                 "most generous resources a chart can have: it helps you learn, travel and grow. It works best when "
                 "you don't just wait for luck but take steps to meet it.",
                 "write down the opportunities that come your way, and each month pick one you'll actually use."),
        "hard": ("Jupiter stands at a tense angle to your Sun: you tend to take on too much, dream big and promise "
                 "generously. That can lead to disappointment when reality can't keep up with your plans, or a "
                 "feeling that you \"could have done more\". The reason is that your faith in what's possible runs "
                 "ahead of your sense of your own limits. Its strength grows out of a sense of proportion: when your "
                 "big vision rests on a real plan, it turns into real success.",
                 "break big plans into week-sized steps, and celebrate each finished step, not only the end "
                 "result."),
    },
    ("Sun", "Saturn"): {
        "conj": ("The Sun and Saturn are fused: you're serious, responsible and perhaps grew up early. It's hard "
                 "for you to allow yourself lightness, and your inner critic can be harsher than anyone outside. "
                 "But you also have rare staying power: you build slowly but for the long haul, and over the years "
                 "you become someone others lean on. It becomes a strength when you learn to value yourself not "
                 "only for what you achieve; then age brings the lightness that was missing when you were young.",
                 "every week, mark one thing you did well — out loud or on paper."),
        "soft": ("Saturn supports your Sun: you have staying power, discipline and the ability to see things "
                 "through. You don't look for easy ways, and that's exactly why you get stable results, while "
                 "people trust you with responsible work. This resource only grows stronger with the years. It "
                 "works best when you set long-term goals and give yourself time to reach them.",
                 "set goals one year and five years ahead — the long distance is your strong suit."),
        "hard": ("Saturn stands at a tense angle to your Sun: on the way to expressing yourself you run into "
                 "obstacles, doubts or strict demands — from outside, or from your own inner critic. Perhaps it "
                 "seemed to you that the right to be yourself had to be earned. That can bring tiredness and a "
                 "feeling that success comes harder for you than for others. Yet this is exactly where the strength "
                 "is born: every obstacle you get past adds to your maturity, and over the years you become someone "
                 "people can rely on.",
                 "when you hear an inner voice saying \"not enough\", ask: \"Whose voice is this?\" — and set your "
                 "own, realistic measure."),
    },
    ("Sun", "Uranus"): {
        "conj": ("The Sun and Uranus are fused: you're original, independent and can't live by someone else's "
                 "script. You need freedom, and routine quickly drains your energy; other people see you as someone "
                 "with a fresh outlook who brings change. The flip side is sudden U-turns, when you want to change "
                 "everything at once. It becomes a strength when your rebellion has a direction: you change not "
                 "everything in sight, but what has genuinely outlived its time.",
                 "before a sharp change, give yourself a week to check whether it's a wish for freedom or an escape "
                 "from difficulty."),
        "soft": ("Uranus supports your Sun: it's easy for you to be yourself even when that's unusual. You're open "
                 "to new things, adapt quickly to change and often find unconventional solutions. This resource "
                 "makes you an interesting person to be around and gives you freedom without needless conflict. It "
                 "works best where there's room to experiment.",
                 "once a month, try something new at work or at home — for you it's a way to recharge."),
        "hard": ("Uranus stands at a tense angle to your Sun: the urge for freedom and the need for stable footing "
                 "keep catching on each other. Life may bring sudden changes, or you yourself may abruptly turn your "
                 "plans around when things start to feel too tight. That can bring a sense of instability and "
                 "tiredness from all the twists and turns. It turns into a strength when you deliberately leave room for "
                 "freedom in your life: then you don't have to break out of a tight spot in one violent jerk.",
                 "set up a \"freedom zone\" in your life — a project, a hobby or a time when you do everything your "
                 "own way."),
    },
    ("Sun", "Neptune"): {
        "conj": ("The Sun and Neptune are fused: you have a subtle imagination, sensitivity and a creative nature. "
                 "You easily pick up on other people's moods and see the world a little differently — more "
                 "poetically, more deeply. The flip side is blurred boundaries: sometimes it's hard to tell where "
                 "your wishes end and someone else's begin, and to hold your own course. Its strength comes through in "
                 "creative work, in helping people and in anything that calls for intuition — especially when you "
                 "have a clear plan beside it.",
                 "write your goals down on paper and once a month check that you're moving towards them, not "
                 "towards someone else's dreams."),
        "soft": ("Neptune supports your Sun: a rich imagination, compassion and intuition gently guide you through "
                 "life. You sense what people need and know how to inspire them. This resource is especially strong "
                 "in creative work, art, helping others and spiritual searching. It works best when you give it a "
                 "form: write, draw, make things.",
                 "set aside regular time for creative work with no goal — that's where your intuition speaks "
                 "loudest."),
        "hard": ("Neptune stands at a tense angle to your Sun: dreams and reality sometimes part ways, and your own "
                 "goal is clear one moment and hazy the next. Perhaps you've noticed that you easily idealise people "
                 "or situations and are then disappointed, or that you lose confidence when someone stronger is "
                 "around. The reason is that the boundaries between you and the world are porous. It turns into a strength when"
                 " you combine dreaming with checking: then imagination becomes a creative gift rather "
                 "than a source of illusions.",
                 "before an important decision, check the facts and ask the opinion of someone who sees things "
                 "soberly."),
    },
    ("Sun", "Pluto"): {
        "conj": ("The Sun and Pluto are fused: you have a strong will, depth and a need to get to the heart of "
                 "things. The surface doesn't satisfy you, and life may change your path radically more than once. "
                 "People sense your strength even when you say nothing. The flip side is a wish to be in control and "
                 "difficulty letting go. It becomes a strength when you aim your power at renewal — your own and "
                 "other people's — rather than at a fight.",
                 "notice where you hold on to control out of anxiety, and try letting go of at least the small "
                 "things."),
        "soft": ("Pluto supports your Sun: you have an inner strength that helps you get through crises and come "
                 "back to life. You know how to focus and to see deep changes through to the end. This resource "
                 "makes you resilient and perceptive: you see what's hidden. It works best when you're not afraid "
                 "to take on something difficult.",
                 "take on work that calls for depth and focus — that's where your strength shows best."),
        "hard": ("Pluto stands at a tense angle to your Sun: your wish to be yourself runs up against pressure from "
                 "time to time — from circumstances, from powerful people or from your own urge to control. Life "
                 "may put you through a crisis after which you can't stay the person you were. That can bring a "
                 "feeling of fighting for the right to be yourself. Yet the strength is born from exactly this "
                 "experience: having come through crises, you discover a will in yourself that nothing can break.",
                 "in a conflict, ask yourself what you're fighting for: something that matters to you, or "
                 "control."),
    },
    ("Sun", "Ascendant"): {
        "conj": ("The Sun is close to the Ascendant: who you are shows at once. You don't hide behind roles, and "
                 "people understand from the first meeting who you are — hence your natural charisma and "
                 "leadership. The flip side is that you put yourself into every impression, so criticism of your "
                 "looks or manner can hurt more deeply than it seems. It becomes a strength when you let yourself "
                 "be visible and don't adjust to fit in.",
                 "let yourself take the initiative in new groups — it comes naturally to you."),
        "soft": ("The Sun supports your Ascendant: who you are and how you come across are in harmony. Making a "
                 "good impression comes easily because you aren't playing a part, and people sense your sincerity "
                 "and confidence. This resource helps when meeting people, working with people and speaking in "
                 "public.",
                 "at important meetings, don't prepare an \"image\" — just be yourself, it's your strong suit."),
        "hard": ("The Sun stands at a tense angle to your Ascendant: who you are inside and how people see you "
                 "don't always match. Perhaps you've been told that you're \"not what you seem\". That can bring a "
                 "feeling of being misunderstood, or of having to prove yourself. It turns into a strength when you "
                 "deliberately show the world more of who you really are: then the impression and the inner you "
                 "move closer together.",
                 "when you talk about yourself, talk about what really matters to you, not what people expect to "
                 "hear."),
    },
    ("Sun", "Medium_Coeli"): {
        "conj": ("The Sun is close to the MC, the highest point of the chart: your calling is to be visible in your "
                 "field. You strive for achievement and recognition, and your career is a way of showing who you "
                 "are. The flip side is that your self-esteem depends too much on professional success. It becomes a strength when"
                 " you choose work that's truly close to your heart, not merely prestigious.",
                 "once a year, check whether your work matches who you want to be."),
        "soft": ("The Sun supports your MC: your energy naturally flows towards your calling, and work gives you a "
                 "sense of meaning. It's easier for you than for many people to find work where you can be "
                 "yourself. This resource helps you build a career without a constant struggle, especially when you "
                 "set professional goals deliberately.",
                 "frame your professional goals so that they rest on your strengths, not on other people's "
                 "expectations."),
        "hard": ("The Sun stands at a tense angle to your MC: personal wishes and professional demands often pull "
                 "in different directions. Perhaps you've felt that your career requires you to be someone else, or "
                 "that your personal life is competing with work. That brings inner tension and tiredness. It turns into a strength when"
                 " you look for a professional path where you can stay yourself, and divide "
                 "your time deliberately.",
                 "draw a clear line between work time and personal time, and protect what matters to you outside "
                 "your career."),
    },
    ("Sun", "Mean_North_Lunar_Node"): {
        "conj": ("The Sun sits next to the North Node: by developing yourself you're also following your own path, "
                 "and expressing who you are becomes your direction of growth. Sometimes this feels like a calling "
                 "that won't leave you in peace. It becomes a strength when you don't put yourself off \"until "
                 "later\".",
                 "don't put off plans that feel like your own: take the first step this month."),
        "soft": ("The Sun supports the North Node: your path of growth opens more easily when you simply show who "
                 "you are. Circumstances often line up in your favour when you move towards something new. This "
                 "resource is worth using deliberately.",
                 "notice which new steps come easily — that's a hint about where to grow."),
        "hard": ("The Sun stands at a tense angle to the lunar nodes: tension builds up between your familiar ways "
                 "of expressing yourself and a new direction of growth. Perhaps you've felt that the old paths no "
                 "longer fill you up, while the new ones still feel frightening. It turns into a strength when you dare "
                 "to take unusual steps, even small ones.",
                 "every month, do one thing that's unusual for you and leads in the direction you want."),
    },
    ("Sun", "Chiron"): {
        "conj": ("The Sun and Chiron are fused: your vulnerability is part of who you are. Perhaps as a child you "
                 "lacked recognition or a sense of being accepted just as you were, and that left a mark on your "
                 "self-esteem. This pain may stay quiet for years, but it's exactly what makes you someone who "
                 "deeply understands other people's struggles. It becomes a strength when you stop being ashamed of "
                 "your wound and use your experience to support others.",
                 "share your experience with people it could help — that's how a wound becomes a resource."),
        "soft": ("Chiron supports your Sun: you know how to turn your own pain into understanding. People sense "
                 "your compassion and often come to you for advice in difficult situations. This resource makes you "
                 "a natural mentor or helper.",
                 "take a look at roles that involve supporting people — you have a natural gift for it."),
        "hard": ("Chiron stands at a tense angle to your Sun: your wish to show who you are touches an old sore "
                 "spot. At important moments a doubt may surface — \"do I have the right?\" — and criticism hurts "
                 "more than you expect. The reason lies in an old experience of being misunderstood or not "
                 "accepted. It turns into a strength when you acknowledge this vulnerability and take the step anyway: "
                 "each such step heals and makes you stronger.",
                 "when criticism hurts, separate what's useful for the task from what touches the old pain."),
    },
    ("Sun", "Mean_Lilith"): {
        "conj": ("The Sun and Lilith are fused: you have a strength that people sometimes find \"too much\" — too "
                 "direct, too passionate or too awkward. Perhaps you were taught to hold it back. It becomes a strength when"
                 " you accept this part of yourself and use it deliberately.",
                 "notice where you tone yourself down to be easy to deal with, and in safe situations allow "
                 "yourself a little more boldness."),
        "soft": ("Lilith supports your Sun: you can calmly admit your own desires and aren't afraid to be "
                 "inconvenient when it's needed. That gives you an inner freedom that draws people in.",
                 "trust your desires as hints about what matters to you."),
        "hard": ("Lilith stands at a tense angle to your Sun: tension builds up between who you want to be and "
                 "your hidden desires. Perhaps you're ashamed of some of your longings, or afraid they'll ruin the "
                 "image people have of you. It turns into a strength when you name these desires honestly, if only to "
                 "yourself.",
                 "write down the desires you're ashamed of, and ask yourself what important need each one "
                 "carries."),
    },
}

PAIR_DEEP.update({
    ("Moon", "Mercury"): {
        "conj": ("The Moon and Mercury are fused: your feelings and thoughts are closely intertwined. You start to "
                 "feel something the moment you talk about it, and you talk about what you feel, so in "
                 "conversation you're both sensitive and convincing. The flip side is that your mood easily colours "
                 "your thinking: on an anxious day, your conclusions are anxious too. This combination shows its strength when"
                 " you give your feelings words but check important decisions at a calm "
                 "moment.",
                 "put off important decisions until your mood has levelled out, and write your feelings down "
                 "first."),
        "soft": ("Mercury supports your Moon: it's easy for you to name what you feel and explain it to others. You "
                 "can talk about feelings without drama and listen in a way that makes people want to open up. "
                 "This resource helps both in close relationships and in work with people. It works best when "
                 "you're not shy about talking about your own needs, not just other people's.",
                 "when something is bothering you, put it into words within a day — it comes more easily to you "
                 "than you think."),
        "hard": ("Mercury stands at a tense angle to your Moon: your head and your feelings often say different "
                 "things. Your mind says \"everything's fine\" while inside you feel uneasy — or feelings sweep over "
                 "you and you can't find the words for them. That can lead to misunderstandings, with other people "
                 "and with yourself. It turns into a strength when you learn to notice a feeling first and then find "
                 "words for it: then your mind and heart start working together.",
                 "when your mind and feelings argue, write down both voices on paper, in two columns."),
    },
    ("Moon", "Venus"): {
        "conj": ("The Moon and Venus are fused: you're tender, warm and have a fine sense of beauty. You need "
                 "harmony, comfort and love, and you give them generously to others, so people enjoy being around "
                 "you. The flip side is that rudeness hurts you easily, and you may avoid conflict even when it's "
                 "worth going through. It becomes a strength when your gentleness goes hand in hand with the "
                 "ability to say \"no\".",
                 "surround yourself with beauty and comfort — for you it's not a whim but a way to recharge."),
        "soft": ("Venus supports your Moon: your feelings and your capacity to love are in harmony. It's easy for "
                 "you to build warm relationships and to give and receive care, and beauty — music, nature, lovely "
                 "things — quickly brings back your calm. This resource makes you pleasant company and helps in "
                 "anything that calls for tact.",
                 "when things are hard, turn to whatever you find beautiful — that's your simplest route back to "
                 "balance."),
        "hard": ("Venus stands at a tense angle to your Moon: what you need to feel calm and what you want in love "
                 "don't always match. Perhaps you're drawn to people or situations it's hard to feel calm with, or "
                 "you give more in relationships than you get back. It turns into a strength when you deliberately look "
                 "for relationships with room for both tenderness and safety.",
                 "in relationships, ask yourself not only \"does this excite me?\" but also \"do I feel at peace "
                 "with this?\""),
    },
    ("Moon", "Mars"): {
        "conj": ("The Moon and Mars are fused: your feelings are hot and fast, and your reactions instant. You "
                 "defend the people close to you fiercely and can't stand injustice, so people feel safe around "
                 "you. The flip side is that anger flares before you have time to think. It becomes a strength when "
                 "this passion has a healthy outlet: movement, a task, an honest conversation.",
                 "when your emotions are boiling over, let them out through your body first — a brisk walk, sport — "
                 "and talk afterwards."),
        "soft": ("Mars supports your Moon: feelings easily turn into action. You don't get stuck in what you're "
                 "going through but do something to make things better, and you know how to stand up for yourself "
                 "and the people close to you. This resource gives you emotional courage and strength.",
                 "when you're upset, take one concrete step to change the situation — action calms you."),
        "hard": ("Mars stands at a tense angle to your Moon: the need for calm and the urge to act collide. "
                 "Perhaps you've noticed that you get irritable when you're tired, or that arguments flare up just "
                 "when you wanted warmth. The reason is that your feelings and your anger live very close together. "
                 "It turns into a strength when you learn to recognise anger early and name the need behind it before "
                 "it explodes.",
                 "as soon as you feel irritation, tell yourself what need is behind it: rest, attention, space."),
    },
    ("Moon", "Jupiter"): {
        "conj": ("The Moon and Jupiter are fused: you have a generous heart, optimism and faith that things will "
                 "sort themselves out. You easily cheer others up, and people are drawn to your warmth. The flip "
                 "side is a tendency to overdo things — both joy and worry — and to give too much. It becomes a strength when"
                 " your generosity goes together with looking after yourself.",
                 "give others as much as you can without it costing you, and notice when enough is enough."),
        "soft": ("Jupiter supports your Moon: you have an inner optimism that helps you through hard times. You "
                 "bounce back quickly after setbacks, and people feel lighter around you. This is a generous "
                 "resource, especially in times of change.",
                 "on hard days, remind yourself of times when everything worked out — your faith in good things "
                 "has grounds."),
        "hard": ("Jupiter stands at a tense angle to your Moon: your feelings easily grow out of proportion. Joy "
                 "turns into excess, worry into big fears, and generosity into promises that are hard to keep. It turns into a strength when"
                 " you learn to notice the right measure: then your emotional breadth becomes "
                 "a real gift to the people around you.",
                 "before you promise something in the heat of the moment, sleep on it."),
    },
    ("Moon", "Saturn"): {
        "conj": ("The Moon and Saturn are fused: you're reserved about your feelings and used to relying on "
                 "yourself. Perhaps as a child you had to grow up early, or there wasn't enough warmth, and your "
                 "feelings learned to hide behind responsibility. You're reliable and can be counted on, but asking "
                 "for support is hard for you. It becomes a strength when you allow yourself not always to be the "
                 "strong one: over the years, this very restraint turns into deep emotional maturity.",
                 "once a week, let yourself ask for help at least once — with something small, to practise the "
                 "skill."),
        "soft": ("Saturn supports your Moon: you're emotionally steady and can keep yourself together in difficult "
                 "situations. People trust you because you don't throw words or feelings around lightly. This "
                 "resource gives you staying power and a sense of solid ground, especially when things around you "
                 "are unsettled.",
                 "in a crisis, take on the role of the calm one others can lean on — it comes naturally to you."),
        "hard": ("Saturn stands at a tense angle to your Moon: the need for warmth collides with an inner \"must\" "
                 "and \"mustn't\". Perhaps you feel guilty when you rest, or ashamed of your feelings as if they "
                 "were a weakness. The reason often lies in early experiences where there was no room for feelings. "
                 "It turns into a strength when you learn to look after yourself as responsibly as you look after your "
                 "duties.",
                 "put self-care in your schedule as a non-negotiable task — otherwise it will always give way to "
                 "everything else."),
    },
    ("Moon", "Uranus"): {
        "conj": ("The Moon and Uranus are fused: your feelings are changeable and surprising, and your need for "
                 "freedom is very strong. You struggle in relationships that feel cramped and do well where "
                 "there's room to be yourself. The flip side is sudden mood swings and an urge to drop everything "
                 "when you start to feel stifled. It becomes a strength when you speak honestly about your need for "
                 "space instead of running away.",
                 "agree with the people close to you on time and space just for yourself — then you won't have to "
                 "break free."),
        "soft": ("Uranus supports your Moon: you adapt easily to change and aren't afraid of the new. Your feelings "
                 "are lively and open, and friendship often matters to you as much as family. This resource gives "
                 "you emotional freedom and originality.",
                 "when you're stuck in a mood, change something in your usual routine — novelty brings your "
                 "lightness back."),
        "hard": ("Uranus stands at a tense angle to your Moon: the need for calm and the need for freedom collide. "
                 "Your mood may change suddenly, and relationships may swing between closeness and distance. The "
                 "reason is that closeness sometimes feels like a threat to your independence. It turns into a strength when"
                 " you build relationships that have both warmth and space.",
                 "when you suddenly want to change everything, wait three days and check whether the wish is still "
                 "there."),
    },
    ("Moon", "Neptune"): {
        "conj": ("The Moon and Neptune are fused: you're very sensitive, you soak up the moods of the people around "
                 "you and feel more than you can explain. You have a rich imagination, compassion and a creative "
                 "gift. The flip side is that it's easy to dissolve in other people's feelings and lose your own "
                 "boundaries. Its strength comes through in creative work, in helping others and in quiet, when you look "
                 "after yourself.",
                 "after intense meetings, give yourself time alone to separate your feelings from other people's."),
        "soft": ("Neptune supports your Moon: you have fine intuition, compassion and a creative imagination. You "
                 "sense people and know how to support them without words. This resource is especially strong in "
                 "art, music and helping people.",
                 "trust your first impression of people and situations — your intuition is rarely wrong."),
        "hard": ("Neptune stands at a tense angle to your Moon: your feelings can be hazy and your boundaries "
                 "porous. Perhaps you take on other people's worries, idealise the people close to you, or escape "
                 "from difficult emotions into daydreams. It turns into a strength when you learn to tell what's yours "
                 "from what's someone else's: then your sensitivity becomes a gift rather than a burden.",
                 "when your mood suddenly shifts, ask yourself whether the feeling is yours or one you've picked up "
                 "from someone else — and give yourself an honest answer."),
    },
    ("Moon", "Pluto"): {
        "conj": ("The Moon and Pluto are fused: your feelings are deep, strong and often hidden. You feel "
                 "everything to the full and form long attachments, and the losses and betrayals you've lived "
                 "through leave a noticeable mark. The flip side is an urge to control the people close to you so "
                 "as not to get hurt again. It becomes a strength when you allow yourself to let go: the depth of "
                 "your feelings can heal both you and others.",
                 "notice where anxiety pushes you to control the people close to you, and try talking about the "
                 "fear instead."),
        "soft": ("Pluto supports your Moon: you have deep emotional strength and the ability to recover from the "
                 "hardest experiences. You aren't afraid of difficult feelings and can stay beside people in a "
                 "crisis. This resource makes you a solid support in the darkest times.",
                 "in difficult situations, don't avoid deep conversations — you can handle them better than most."),
        "hard": ("Pluto stands at a tense angle to your Moon: your feelings can be very intense, and relationships "
                 "may involve power struggles, jealousy or a fear of loss. The reason often lies in early "
                 "experiences where feelings were tied up with pressure or loss. It turns into a strength when you "
                 "learn to live through strong feelings without trying to manage them or hide them: then your depth "
                 "becomes a source of renewal.",
                 "when feelings sweep over you, name them on paper and only then decide what to do."),
    },
    ("Moon", "Ascendant"): {
        "conj": ("The Moon is close to the Ascendant: your feelings show at once, on your face and in how you "
                 "behave. You're caring and open, and people quickly sense your warmth. The flip side is that it's "
                 "hard for you to hide your mood, and your surroundings affect you strongly. It becomes a strength when"
                 " you choose surroundings where you feel good.",
                 "pay attention to the places and people that leave you feeling lighter — and spend more time "
                 "with them."),
        "soft": ("The Moon supports your Ascendant: your feelings and the way you carry yourself are in harmony. "
                 "People sense warmth and sincerity in you, and it's easy for you to connect. This resource helps in "
                 "work with people and when meeting someone new.",
                 "when you meet new people, let yourself show a little warmth — it's your natural advantage."),
        "hard": ("The Moon stands at a tense angle to your Ascendant: what you feel and how you come across are "
                 "often different. Perhaps you seem calm when there's a storm inside, or the other way round. It turns into a strength when"
                 " you find people with whom you don't have to keep up appearances.",
                 "have at least one person you can be with without a \"mask\", and from time to time tell them "
                 "what you're feeling."),
    },
    ("Moon", "Medium_Coeli"): {
        "conj": ("The Moon is close to the MC: your feelings and your calling are closely linked. Your career often "
                 "involves people, care or bringing people up, and public life has a noticeable effect on your "
                 "mood. It becomes a strength when you choose work that fills you up emotionally.",
                 "look for tasks at work where you can see that your care is helping someone."),
        "soft": ("The Moon supports your MC — an \"open door\" between your feelings and your career. Your mood "
                 "responds sensitively to recognition at work, and your intuition often points you to the right "
                 "professional moves. It's easier for you than for many people to combine work and personal life. "
                 "A harmonious angle offers a possibility, but it doesn't act on its own: it switches on when you "
                 "deliberately listen to this hint.",
                 "treat your mood as a professional compass: tiredness and irritation at work are a hint, not a "
                 "weakness; set work goals that fill you up emotionally."),
        "hard": ("The Moon stands at a tense angle to your MC: home and work compete for your time and energy. "
                 "Perhaps you feel guilty towards your family one moment and towards your work the next. It turns into a strength when"
                 " you deliberately build a balance rather than waiting for it to happen on "
                 "its own.",
                 "keep work time and home time clearly apart — at least a few evenings a week with no work."),
    },
    ("Moon", "Mean_North_Lunar_Node"): {
        "conj": ("The Moon sits next to the North Node: your growth is bound up with feelings and care. You grow "
                 "when you let yourself feel and look after others, not only act. It becomes a strength when you "
                 "trust your emotional instinct.",
                 "trust your feelings as signposts along the way: they lead you in the right direction."),
        "soft": ("The Moon supports the North Node: your feelings help you move in the direction of growth. You "
                 "sense where it's worth growing, and changes come more easily when you listen to yourself.",
                 "notice which new things give you a warm feeling inside — it's a sign you're on your path."),
        "hard": ("The Moon stands at a tense angle to the lunar nodes: familiar emotional habits pull you back, "
                 "while growth asks for something new. Perhaps you feel more comfortable in familiar roles, even "
                 "when they no longer fill you up. It turns into a strength when you step out of your comfort zone "
                 "little by little.",
                 "every month, do one thing that's emotionally unusual for you — say what you'd normally keep "
                 "quiet about."),
    },
    ("Moon", "Chiron"): {
        "conj": ("The Moon and Chiron are fused: your feelings carry an old pain — perhaps as a child you lacked "
                 "warmth, care or safety. You're very sensitive to rejection and sometimes afraid to need anyone. "
                 "At the same time, this very experience makes you someone who senses other people's pain finely "
                 "and knows how to support them. It becomes a strength when you look after yourself the way you'd "
                 "like to be looked after.",
                 "every day, do one small caring thing for yourself — the way you would for someone dear to you."),
        "soft": ("Chiron supports your Moon: you know how to sympathise with and understand other people's pain, "
                 "because you know it from your own experience. People feel safe with you and come to you for "
                 "support.",
                 "don't be afraid of being the one who supports others, but remember your own need for care too."),
        "hard": ("Chiron stands at a tense angle to your Moon: an old pain touches your feelings. Perhaps moments "
                 "of closeness bring anxiety or a fear of being rejected, and asking to be looked after doesn't come "
                 "easily. It turns into a strength when you acknowledge this pain and allow yourself to receive "
                 "support.",
                 "when the fear of rejection comes up, remind yourself that it's an old feeling, and check it "
                 "against today's reality."),
    },
    ("Moon", "Mean_Lilith"): {
        "conj": ("The Moon and Lilith are fused: there's a strength and passion in your feelings that sometimes "
                 "seem \"too much\". Perhaps you were taught to hide strong emotions or desires. It becomes a strength when"
                 " you accept the whole range of your feelings.",
                 "let yourself feel strong emotions without shame, and look for safe ways to express them."),
        "soft": ("Lilith supports your Moon: you're honest about your feelings and desires and aren't afraid of "
                 "depth. That gives you an inner freedom.",
                 "trust your real desires: they show you what you need."),
        "hard": ("Lilith stands at a tense angle to your Moon: the need for calm collides with hidden desires. "
                 "Perhaps you're ashamed of some of your feelings. It turns into a strength when you honestly "
                 "acknowledge them, if only to yourself.",
                 "keep a journal of the feelings you're ashamed to show — once something is named, it loses its "
                 "power."),
    },
})

PAIR_DEEP.update({
    ("Mercury", "Ascendant"): {
        "conj": ("Mercury is close to your Ascendant: people remember you for what you say and how you think. You're "
                 "lively and curious, you strike up conversations easily and often come across as someone quick and "
                 "clever. The flip side is nervousness and a habit of talking to fill a silence. It becomes a strength when"
                 " you make your words your calling card on purpose.",
                 "when you meet people, ask questions and listen to the answers — that's your best way to make an "
                 "impression."),
        "soft": ("Mercury supports your Ascendant: talking to people and finding common ground come easily to you. "
                 "You're persuasive, quick to find your feet in a conversation, and able to explain complicated "
                 "things simply.",
                 "make use of your gift for explaining: give talks, teach, write."),
        "hard": ("Mercury stands at a tense angle to your Ascendant: what you think and how people see you don't "
                 "always match. Perhaps your words are sometimes understood differently from how you meant them. "
                 "It turns into a strength when you learn to check how you've been heard.",
                 "in important conversations, ask how you were understood, and clarify if needed."),
    },
    ("Venus", "Ascendant"): {
        "conj": ("Venus is close to your Ascendant: you have charm, taste and a pleasant manner. People are drawn to "
                 "you because things feel lovelier and easier around you. The flip side is that the wish to be liked "
                 "can drown out your own opinion. It becomes a strength when your appeal goes hand in hand with "
                 "sincerity.",
                 "in situations where you want to be liked, check that you're saying what you actually think."),
        "soft": ("Venus supports your Ascendant: you easily make a pleasant impression and know how to get along "
                 "with people. You have a tact and taste that open doors in relationships and at work.",
                 "use your diplomacy in negotiations — it's your strong suit."),
        "hard": ("Venus stands at a tense angle to your Ascendant: tension builds up between wanting to be liked and "
                 "wanting to be yourself. Perhaps you adapt to other people more than you'd like. It turns into a strength when"
                 " you allow yourself to be attractive in your own genuine way.",
                 "notice when you change how you behave in order to be liked, and ask yourself whether you want "
                 "to."),
    },
    ("Mars", "Ascendant"): {
        "conj": ("Mars is close to your Ascendant: you come across as energetic and decisive. Acting comes naturally "
                 "to you, and hesitating is hard. The flip side is sharpness and haste that others may read as "
                 "aggression. It becomes a strength when your energy is aimed at a goal.",
                 "before you react in a tense situation, breathe in and out — it helps your energy hit the mark."),
        "soft": ("Mars supports your Ascendant: you're confident, active and not afraid to take the initiative. "
                 "People see you as someone who gets things done and can be counted on.",
                 "take the initiative in new ventures — it comes naturally to you."),
        "hard": ("Mars stands at a tense angle to your Ascendant: your energy and the way you carry yourself clash. "
                 "Perhaps you seem harsher to others than you are, or you hold your anger in until it breaks out. "
                 "It turns into a strength when you learn to voice disagreement calmly and in good time.",
                 "say when you disagree, straight away and calmly, without waiting for irritation to build up."),
    },
    ("Jupiter", "Ascendant"): {
        "conj": ("Jupiter is close to your Ascendant: you come across as open, optimistic and generous. Around you "
                 "the world seems wider, and people readily trust you. The flip side is a tendency to take on too "
                 "much. It becomes a strength when your optimism has real ground to stand on.",
                 "before you promise something, check that you really have the time for it."),
        "soft": ("Jupiter supports your Ascendant: people take to you easily, and circumstances often work out in "
                 "your favour. Your optimism attracts opportunities.",
                 "share your optimism with the people you work with — it inspires them."),
        "hard": ("Jupiter stands at a tense angle to your Ascendant: your big vision and what's actually possible "
                 "don't always match. Perhaps you promise more than you can manage or overestimate your strength. "
                 "Its strength grows out of a sense of proportion.",
                 "break big plans into small steps and promise only the first one."),
    },
    ("Saturn", "Ascendant"): {
        "conj": ("Saturn is close to your Ascendant: you come across as serious, reserved and trustworthy. Perhaps "
                 "you had to become responsible early on as a child. The flip side is that people may see you as "
                 "colder than you are. Its strength grows with the years: maturity becomes your calling card.",
                 "let yourself smile more often: there's warmth behind your seriousness, and people will be glad "
                 "to see it."),
        "soft": ("Saturn supports your Ascendant: you come across as reliable and mature, someone who can be "
                 "counted on. That opens doors at work and in anything that involves responsibility.",
                 "take on responsible roles — there's a good reason you're trusted with them."),
        "hard": ("Saturn stands at a tense angle to your Ascendant: tension builds up between the wish to show "
                 "yourself and your inner limits. Perhaps you doubt yourself when you have to be in the spotlight. "
                 "It turns into a strength when you acknowledge that doubt and take the step anyway.",
                 "when you're doubting yourself, recall one time you coped — and act from that experience."),
    },
    ("Uranus", "Ascendant"): {
        "conj": ("Uranus is close to your Ascendant: you come across as original and independent. You're hard to "
                 "predict, and that's exactly what makes you interesting. The flip side is that others may not keep "
                 "up with your changes. It becomes a strength when being different becomes a gift to others.",
                 "don't explain how you're different, but make sure the people close to you understand your "
                 "changes."),
        "soft": ("Uranus supports your Ascendant: it's easy for you to be yourself, even in unusual ways. People "
                 "value your fresh outlook and readiness for change.",
                 "suggest unconventional solutions — it comes naturally to you."),
        "hard": ("Uranus stands at a tense angle to your Ascendant: the need for freedom clashes with the way you "
                 "present yourself. Perhaps you change your plans or your manner abruptly. It turns into a strength when "
                 "you deliberately leave room for freedom.",
                 "plan time when you can be independent — then you won't have to break free in one violent jerk."),
    },
    ("Neptune", "Ascendant"): {
        "conj": ("Neptune is close to your Ascendant: you come across as gentle, dreamy and a little mysterious. "
                 "People easily project their dreams onto you. The flip side is that it's sometimes hard for you to "
                 "make yourself understood and to hold your boundaries. Its strength comes through in creative work and "
                 "compassion.",
                 "say clearly what you want — there'll be fewer misunderstandings."),
        "soft": ("Neptune supports your Ascendant: you're sensitive, you sense people finely and know how to create "
                 "an atmosphere. This is especially valuable in art and in helping people.",
                 "use your intuition when dealing with people: you sense them better than you think."),
        "hard": ("Neptune stands at a tense angle to your Ascendant: the boundaries between you and the world are "
                 "blurred. Perhaps people see you as someone you're not, or you easily lose yourself in other "
                 "people's expectations. It turns into a strength when you protect your boundaries.",
                 "before an important meeting, remind yourself what you yourself want."),
    },
    ("Pluto", "Ascendant"): {
        "conj": ("Pluto is close to your Ascendant: you come across as strong and deep, with a magnetic gaze. People "
                 "sense your strength before you say a word. The flip side is that you may be seen as closed off or "
                 "even intimidating. It becomes a strength when you use this power to help others change.",
                 "when you meet new people, show a little warmth — it's easier to trust strength when it comes "
                 "with gentleness."),
        "soft": ("Pluto supports your Ascendant: you come across as someone who knows what they want and is capable "
                 "of deep change. People trust you in a crisis.",
                 "take on roles that call for resilience in difficult situations."),
        "hard": ("Pluto stands at a tense angle to your Ascendant: tension builds up between your manner and your "
                 "deeper strength. Perhaps you struggle for control in relationships, or feel pressure from others. "
                 "It turns into a strength when you learn to let go of control.",
                 "in a conflict, ask yourself whether you really need to win, or whether being heard is enough."),
    },
    ("Ascendant", "Medium_Coeli"): {
        "conj": ("The Ascendant and the MC stand together: the way you present yourself and your calling are almost "
                 "one. People notice you first of all through your work, and your personality becomes part of your "
                 "professional image: they remember you, not your job title. The flip side is that work can take "
                 "too much of you, and the line between \"me\" and \"my role\" fades. It becomes a strength when you "
                 "deliberately build your career around your natural manner rather than adjusting to other "
                 "people's expectations.",
                 "treat your personality as a professional asset, but keep time and space for yourself where you "
                 "aren't playing a role."),
        "soft": ("The way you deal with people naturally helps your career. Your manner — both the first impression "
                 "you make and your style of communicating — opens professional doors: people are glad to bring you "
                 "into projects, recommend you, invite you where your presence in particular is needed. There's no "
                 "gulf between your private and public sides, so you don't have to play someone else at work. This "
                 "resource works best when you deliberately choose work where your natural manner fits and is "
                 "valued.",
                 "when looking for work or new projects, rely on contacts and face-to-face meetings — in person "
                 "you're at your most convincing."),
        "hard": ("Your personal manner and your professional role don't always match. Perhaps at work you have to be "
                 "more reserved, bolder or more formal than comes naturally, and at home it's as if you take off a "
                 "costume. That can bring tiredness from constantly switching and a feeling that people only see "
                 "one side of you. It turns into a strength when you look for a profession where you can stay yourself, "
                 "and gradually fill your role with your own traits.",
                 "notice where you're playing a role at work, and each week add to it one trait that's genuinely "
                 "yours."),
    },
    ("Ascendant", "Mean_North_Lunar_Node"): {
        "conj": ("The North Node is close to your Ascendant: your growth is bound up with how you show yourself. You "
                 "grow when you allow yourself to be visible and to act in your own name.",
                 "every month, take on one initiative where you're in charge."),
        "soft": ("The North Node is in harmony with your Ascendant: growth comes more easily when you simply show "
                 "who you are. New people and opportunities often come through the people you meet.",
                 "get to know new people — your opportunities often come through them."),
        "hard": ("The lunar nodes stand at a tense angle to your Ascendant: your habitual ways of behaving and a new "
                 "direction of growth are at odds. It turns into a strength when you try out new roles.",
                 "in new groups, try behaving a little differently from how you usually do."),
    },
    ("Ascendant", "Chiron"): {
        "conj": ("Chiron is close to your Ascendant: your vulnerability lies in how you show yourself. Perhaps as a "
                 "child you were criticised for your looks or your manner, and it left a mark. That's exactly why "
                 "you sense so finely when others feel uncomfortable. It becomes a strength when being honest about "
                 "your weak spots brings you closer to people.",
                 "in a safe circle, let yourself show that you sometimes feel uncomfortable — it brings people "
                 "closer."),
        "soft": ("Chiron supports your Ascendant: people sense understanding in you and often come to you for "
                 "support. Your experience of vulnerability makes you attentive to others.",
                 "don't turn down the role of the one who supports others — you have a gift for it."),
        "hard": ("A tense angle means that this vulnerability and your \"front door\" keep catching on each other. "
                 "As soon as a situation touches on Chiron's sensitive theme, the defences in your manner kick in "
                 "harder: you become closed off, sharp, or overly watchful of how you're being judged. To others "
                 "this may look like strength or composure, but inside it's a way of not letting anyone touch the "
                 "old sore spot. This is exactly where your opportunity lies. When you notice the moment your "
                 "defences switch on and honestly ask yourself, \"Am I really being attacked — or has something old "
                 "just been touched?\", the reaction becomes a choice. And your experience of this pain, lived "
                 "through consciously, makes you someone who can gently support others exactly where they're "
                 "ashamed to be seen.",
                 "when you feel a sharp urge to close up or hit back, pause and name to yourself which old feeling "
                 "has been touched."),
    },
    ("Ascendant", "Mean_Lilith"): {
        "conj": ("Lilith is close to your Ascendant: you come across as someone with a special, slightly "
                 "inconvenient kind of strength. People sense independence and passion in you.",
                 "accept your strength as part of who you are, and don't try to be \"easy to handle\"."),
        "soft": ("Lilith is in harmony with your Ascendant: you know how to show your strength naturally, without "
                 "conflict.",
                 "trust your desires when it comes to how you present yourself."),
        "hard": ("Lilith stands at a tense angle to your Ascendant: tension builds up between hidden desires and the "
                 "way you behave. Perhaps you're afraid people will see you as \"too much\". It turns into a strength when"
                 " you accept this part of yourself.",
                 "in a safe circle, allow yourself to show more of your strength."),
    },
})
