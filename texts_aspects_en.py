"""«The closest aspects» in English (stage 4 of the English version, part 6, 21.12.2026).

The same pieces as the Ukrainian step (interpret.aspects_reading / aspect_details, texts_aspects, texts_figures):
the text of the pair (PAIRS — keys and variants as texts_aspects.ASPECT_PAIRS: «conj», «soft», «hard», «all»), how
each point acts in its sign (texts_base_en.ACT / SIGN_STYLE), how the aspect works and in which areas of life (the
houses), the orb when it adds something, and a practical step without repeats in the section.
"""

TITLE = "The closest aspects"
INTRO = ("Aspects show how different parts of you come to terms with each other. Harmonious aspects are "
         "resources; tense ones are places to grow. Here are up to {n} of the closest.")
LABEL = {"conjunction": "conjunction", "trine": "trine", "sextile": "sextile", "square": "square",
         "opposition": "opposition"}
ITEM_TITLE = "{p1} — {label} — {p2} (orb {orb}°)"
# Where there's no text of its own for the pair
THEMES_LINE = "Themes: “{a}” and “{b}”. {general}"

PAIRS = {
    ("Sun", "Moon"): {
        "conj": "Your will and your feelings are at one: you're whole and you know what you want. It helps now and "
                "then to look at yourself from the outside, because inner agreement can be so strong that other "
                "views aren't noticed at once.",
        "soft": "What you want and what you feel are in agreement; that gives you an inner calm and confidence you "
                "can lean on in hard times.",
        "hard": "What you want and what you need for peace of mind sometimes part ways. Balance comes when you give "
                "a voice to both: to your will and to your feelings.",
    },
    ("Sun", "Mercury"): {
        "conj": "You think and speak from yourself, so your words sound convincing. It helps now and then to notice "
                "where your opinion is only one of several possible ones.",
    },
    ("Sun", "Venus"): {
        "conj": "You have charm and taste; love and beauty are part of who you are, and you know how to make the "
                "world around you more pleasant.",
    },
    ("Sun", "Mars"): {
        "conj": "You have a lot of energy and determination, and you act quickly and forcefully. It helps to have "
                "something to do that can hold this fire, and time to recover.",
        "soft": "Your will turns easily into action: you show initiative and stamina. It's a reliable resource in "
                "anything you do.",
        "hard": "Your energy sometimes overflows into arguments or haste. When you point it at a goal rather than "
                "at a fight, it becomes a great strength.",
    },
    ("Sun", "Jupiter"): {
        "conj": "You're optimistic and big-hearted, and your belief in yourself opens doors. It just helps to weigh "
                "your strength, so big plans become real.",
        "soft": "You have optimism and generosity of spirit; support often comes exactly when you believe in it.",
        "hard": "You tend to take on a lot and promise generously. A sense of proportion turns your sweep into real "
                "success.",
    },
    ("Sun", "Saturn"): {
        "conj": "You're serious and responsible, and may have grown up early. Success comes slowly but lasts, and "
                "over the years a lightness arrives that you lacked before.",
        "soft": "You have endurance and discipline: you know how to set distant goals and work towards them "
                "steadily.",
        "hard": "Believing in yourself can sometimes be hard, and obstacles slow you down. It's by getting past "
                "them that you build a confidence that won't go away, and gentleness with yourself helps a lot "
                "here.",
    },
    ("Sun", "Uranus"): {
        "conj": "You're vividly individual and can't stand being boxed in; you need the freedom to be yourself, and "
                "being different is a gift.",
        "soft": "You're original and take to the new easily; unexpected ideas and changes often work in your "
                "favour.",
        "hard": "Your longing for freedom sometimes runs up against circumstances. Sharp turns teach you to combine "
                "independence and stability without sacrificing either.",
    },
    ("Sun", "Neptune"): {
        "conj": "You're sensitive, dreamy and creatively gifted. Clear boundaries help you not to dissolve into "
                "other people's expectations and to stay on your own path.",
        "soft": "You have a strong imagination and intuition; inspiration and compassion help you in creative work "
                "and in caring for others.",
        "hard": "Dreams and reality sometimes part ways. It helps to check the facts and see people as they are: "
                "then a dream becomes a guide rather than a trap.",
    },
    ("Sun", "Pluto"): {
        "conj": "You have a powerful will and inner strength; life invites you to deep change more than once, and "
                "you know how to grow from it.",
        "soft": "You know how to focus and to change deeply; in hard times your endurance shows.",
        "hard": "You may come up against questions of power and control. Your strength grows when you let go of "
                "the need to steer everything and trust the process.",
    },
    ("Sun", "Ascendant"): {
        "conj": "You show yourself vividly: who you are can be seen at first glance.",
        "soft": "Your personality comes through to the outside harmoniously, and people easily take you as you "
                "are.",
        "hard": "Who you are and the impression you make don't always match; you often get to know yourself "
                "better through other people.",
    },
    ("Sun", "Medium_Coeli"): {
        "conj": "You strive for a visible role in the world, and your calling is closely tied to your personality.",
        "soft": "Your strengths easily find a use in your work, and recognition comes naturally.",
        "hard": "Personal wishes and the demands of career or family sometimes pull in different directions; you "
                "look for work in which you can be yourself.",
    },
    ("Moon", "Mercury"): {
        "conj": "You think with your feelings and remember emotional details well; you speak sincerely, and people "
                "sense that sincerity.",
        "soft": "You express feelings easily and understand others; your head and heart come to terms.",
        "hard": "Your head and heart sometimes argue. It helps to give a voice to both: write down what you think "
                "and, separately, what you feel.",
    },
    ("Moon", "Venus"): {
        "conj": "You're tender and gentle, you know how to make a place feel like home, and you give love through "
                "care.",
        "soft": "It's easy for you to love and be loved; you're friendly and create harmony around you.",
        "hard": "The need for security and the wish for pleasure sometimes part ways. It helps to notice when "
                "you're looking for comfort outside and when it needs care from within.",
    },
    ("Moon", "Mars"): {
        "conj": "Your feelings flare up fast and strongly, and you defend the people close to you fiercely. It "
                "helps to have safe ways to let off steam.",
        "soft": "You're active and emotionally brave; your feelings give you energy rather than draining it.",
        "hard": "Emotions easily turn into irritation. A pause before you react, and movement, help this strength "
                "serve you rather than hurt.",
    },
    ("Moon", "Jupiter"): {
        "conj": "You're generous, warm and optimistic, and your kindness draws people. Moderation in emotions and "
                "pleasures keeps this generosity from wearing you out.",
        "soft": "You have emotional generosity and a faith in the good; support often comes when it's needed most.",
        "hard": "You tend towards emotional extremes. Balance comes from being able to stop in time and ask "
                "yourself what you really want.",
    },
    ("Moon", "Saturn"): {
        "conj": "You're reserved with your feelings and learned early to rely on yourself. Tenderness towards "
                "yourself is what, over the years, becomes your greatest support.",
        "soft": "You're emotionally steady and reliable; people can count on you, and your feelings are deep and "
                "loyal.",
        "hard": "Showing your feelings or asking for support can be hard. Every time you allow yourself to be weak, "
                "your inner strength only grows.",
    },
    ("Moon", "Uranus"): {
        "conj": "Your mood is changeable and your feelings unusual; you need emotional freedom and personal space.",
        "soft": "You adapt easily to change and value independence in relationships; novelty inspires you.",
        "hard": "Your feelings change unexpectedly, and the need for freedom argues with the need for closeness. "
                "Your own rhythm is the key to calm.",
    },
    ("Moon", "Neptune"): {
        "conj": "You're unusually sensitive and compassionate and easily soak up other people's moods; quiet and "
                "boundaries of your own help you recover.",
        "soft": "You have a fine intuition and a rich imagination; you sense people and know how to put feelings "
                "into creative work.",
        "hard": "Feelings can be unclear, and idealising leads to disappointment. It helps to learn to tell your "
                "own emotions apart from other people's.",
    },
    ("Moon", "Pluto"): {
        "conj": "Your feelings are deep and intense; trust is a big thing for you, and once it's there, it's "
                "almost unshakeable.",
        "soft": "You have emotional strength and know how to come back to life after pain; deep feelings don't "
                "frighten you.",
        "hard": "Strong emotions or a need for control can be heavy. Honesty with yourself and the support of "
                "people you trust turn this depth into strength.",
    },
    ("Moon", "Ascendant"): {
        "conj": "Your feelings show at once; you come across as warm, sensitive and open.",
        "soft": "You're friendly and attentive to people, and it feels cosy to be around you.",
        "hard": "Your inner mood and how you behave in public often differ, and the people close to you strongly "
                "affect how you feel; it helps to notice what you yourself need.",
    },
    ("Moon", "Medium_Coeli"): {
        "conj": "Your calling is tied to people and care, and public life strongly affects your mood.",
        "soft": "It's easy for you to combine family and career; your feelings point to the right professional "
                "path.",
        "hard": "Home and work compete for your time and strength, so balancing them is an important skill for "
                "you.",
    },
    ("Mercury", "Venus"): {
        "conj": "You speak gently and beautifully, you have a feel for words, and you find it easy to reach "
                "agreement.",
        "soft": "Your speech is friendly and diplomatic; you know how to say something unpleasant without hurting.",
    },
    ("Mercury", "Mars"): {
        "conj": "You think fast and speak sharply; you're strong in debate, and a pause before you answer makes you "
                "even more convincing.",
        "soft": "Your mind is active and decisive: you quickly turn thoughts into actions.",
        "hard": "You tend towards arguments and sharp words. A sharp mind works best when you listen first and "
                "answer second.",
    },
    ("Mercury", "Jupiter"): {
        "conj": "You think broadly and love to learn; you talk easily about big ideas, and attention to detail "
                "gives them weight.",
        "soft": "You have a gift for learning, teaching and words; explaining and inspiring come easily to you.",
        "hard": "You tend to take on many thoughts at once. Precision turns your breadth into wisdom.",
    },
    ("Mercury", "Saturn"): {
        "conj": "You think seriously and consistently; your conclusions are well founded, and your trust in your "
                "own opinion grows over the years.",
        "soft": "You have a disciplined, practical mind; you plan well and carry a thought through to the end.",
        "hard": "It can be hard to speak up or to believe in your own ideas. Preparation and experience gradually "
                "give you confidence.",
    },
    ("Mercury", "Uranus"): {
        "conj": "You think lightning-fast and unconventionally; unexpected ideas seem to come out of nowhere.",
        "soft": "You have an inventive mind and a feel for the new; you easily master technology and bold ideas.",
        "hard": "Your thoughts jump around, and impatience gets in the way of finishing things. Your originality "
                "blossoms when it's given focus.",
    },
    ("Mercury", "Neptune"): {
        "conj": "You think in images and have a poetic gift and strong intuition; checking the facts makes this "
                "gift reliable.",
        "soft": "Imagination and intuition suggest solutions to you; you're good at creative work, music and a "
                "fine understanding of people.",
        "hard": "Your thoughts can be vague and your words imprecise. Write down what matters and check what you "
                "heard: that's how intuition becomes clear.",
    },
    ("Mercury", "Pluto"): {
        "conj": "You have a penetrating mind and the power to persuade; you see the heart of things and rarely "
                "settle for the surface.",
        "soft": "You know how to research in depth and speak persuasively; you're good at analysis and "
                "psychology.",
        "hard": "Your thoughts sometimes fix too much on one thing, and your words sound sharper than you meant. "
                "The strength of your mind grows when you don't need to win.",
    },
    ("Mercury", "Ascendant"): {
        "conj": "You come across as a quick-witted, sociable person, and your mind is your calling card.",
        "soft": "You find common ground with people easily and express yourself clearly.",
        "hard": "What you think and how you're understood sometimes differ; clear words help you avoid "
                "misunderstandings.",
    },
    ("Mercury", "Medium_Coeli"): {
        "conj": "Your calling is tied to words, knowledge or communication.",
        "soft": "Knowledge and the ability to speak help your work.",
        "hard": "It can be hard to find how to apply your knowledge in your profession; a clear plan and patience "
                "help.",
    },
    ("Venus", "Mars"): {
        "conj": "You're passionate and attractive; in love you need both tenderness and fire.",
        "soft": "You combine tenderness and passion in harmony; it's easy for you to show feelings and have them "
                "returned.",
        "hard": "Desire and feeling don't always match; there are sparks in your relationships, and an honest "
                "conversation helps you find harmony.",
    },
    ("Venus", "Jupiter"): {
        "conj": "You're generous and welcoming, you love the pleasures of life, and you're lucky in love and "
                "friendship.",
        "soft": "You have goodwill and generosity; people answer you with warmth.",
        "hard": "You tend towards excess in spending or pleasure and may idealise love; moderation makes joy last.",
    },
    ("Venus", "Saturn"): {
        "conj": "You're serious and loyal in love; you open up your feelings slowly, but for a long time.",
        "soft": "You're reliable and devoted in relationships; you build love on trust and value quality over "
                "quantity.",
        "hard": "It can be hard to believe you're loved just as you are. Experience and maturity gradually melt "
                "this caution, and love becomes calm and reliable.",
    },
    ("Venus", "Uranus"): {
        "conj": "You're drawn to unusual people and relationships; you value freedom even in love.",
        "soft": "You combine attachment and independence; love comes unexpectedly and brings freshness.",
        "hard": "You long for closeness and at the same time fear losing your freedom. Relationships with room for "
                "both needs are the best ones for you.",
    },
    ("Venus", "Neptune"): {
        "conj": "You're romantic and dreamy, with a fine artistic taste; looking without rose-tinted glasses "
                "protects your feelings.",
        "soft": "You're tender, compassionate and creative; you have a feel for beauty, music and art.",
        "hard": "You tend to idealise love. An honest look at the person beside you protects your feelings and "
                "makes love deeper.",
    },
    ("Venus", "Pluto"): {
        "conj": "You love deeply and passionately, and relationships change you at the root.",
        "soft": "Your feelings are strong and deep; love lets you renew yourself.",
        "hard": "Love can bring jealousy or dependence. The strength of your feelings becomes healing when you let "
                "go of control and choose trust.",
    },
    ("Venus", "Ascendant"): {
        "conj": "You're charming and friendly and know how to be liked; beauty and taste are part of your image.",
        "soft": "You make a pleasant impression and find common ground easily.",
        "hard": "Being liked matters to you; it helps to remember that you're valuable even when you don't adjust "
                "yourself to others.",
    },
    ("Venus", "Medium_Coeli"): {
        "conj": "Your calling may be tied to beauty, art or working with people, and your charm helps your career.",
        "soft": "Your friendliness and taste help in your profession, and relationships with colleagues go well.",
        "hard": "Personal life and career sometimes compete; you look for a way to combine love and work.",
    },
    ("Mars", "Jupiter"): {
        "conj": "You have plenty of energy and enthusiasm; you take on big things, and a plan helps you see them "
                "through.",
        "soft": "You're energetic, bold and lucky in action, and your enthusiasm is catching.",
        "hard": "You tend towards haste and risk. Your sweep brings success when you plan ahead.",
    },
    ("Mars", "Saturn"): {
        "conj": "You're persistent and tough, though fear or duty sometimes hold your energy back; step by step "
                "you achieve a great deal.",
        "soft": "You can work long and with focus; discipline makes your energy remarkably effective.",
        "hard": "You seem to press the accelerator and the brake at the same time. When you act gradually and to a "
                "plan, the irritation and tiredness pass.",
    },
    ("Mars", "Uranus"): {
        "conj": "You act boldly and unexpectedly; you need freedom of action.",
        "soft": "You're inventive in action and react quickly to change; bold decisions work well for you.",
        "hard": "You tend towards impulsive actions. Care with speed, risk and machinery protects your courage.",
    },
    ("Mars", "Neptune"): {
        "conj": "Your energy is fed by inspiration; you act best for the sake of a dream or to help others.",
        "soft": "You know how to act intuitively and creatively; your energy is well spent on art, dance or "
                "service.",
        "hard": "Your energy can be unsteady and your goals blurred. A clear goal and rest help you not to scatter "
                "your strength.",
    },
    ("Mars", "Pluto"): {
        "conj": "You have enormous willpower and endurance; you don't back down, and you're capable of deep "
                "change.",
        "soft": "You're persistent and strong, and in difficult situations you know how to pull yourself "
                "together.",
        "hard": "You may come up against fierce rivalry or your own anger. Your strength becomes creative when you "
                "direct it consciously.",
    },
    ("Mars", "Ascendant"): {
        "conj": "You come across as an energetic, decisive person; you act directly and don't like waiting.",
        "soft": "You show initiative and energy, and people see strength and confidence in you.",
        "hard": "Your strength sometimes comes out sharply or through arguments with others; calm makes it more "
                "convincing.",
    },
    ("Mars", "Medium_Coeli"): {
        "conj": "You're ambitious and persistent in your career; you need work where you can act and lead.",
        "soft": "Your energy easily finds a use in your profession, and you know how to reach your goals.",
        "hard": "Career ambitions may clash with authorities or family matters; you learn to stand your ground "
                "wisely.",
    },
    ("Jupiter", "Saturn"): {
        "conj": "You combine optimism and caution; you carry out big plans slowly, but for real.",
        "soft": "You know how to combine faith and common sense, and your growth is steady and well judged.",
        "hard": "The wish to grow and the fear of risk pull in different directions; balance comes through trust "
                "in gradual steps.",
    },
    ("Jupiter", "Uranus"): {
        "conj": "You long for freedom and unexpected opportunities, and luck often comes suddenly.",
        "soft": "You're lucky with the new and unusual; bold ideas open doors for you.",
        "hard": "You tend towards abrupt decisions; unexpected opportunities are worth weighing first.",
    },
    ("Jupiter", "Neptune"): {
        "conj": "You're idealistic, generous and spiritual; faith and dreams inspire both you and others.",
        "soft": "You have compassion and a creative imagination, and you know how to inspire people.",
        "hard": "You tend towards illusions and too much optimism; a sober view protects your dreams.",
    },
    ("Jupiter", "Pluto"): {
        "conj": "You strive for great achievements and influence, and you have the power to change circumstances.",
        "soft": "You know how to use opportunities for deep change and growth.",
        "hard": "The drive for success can push you to extremes; your strength grows when it serves good ends.",
    },
    ("Jupiter", "Ascendant"): {
        "conj": "You come across as an optimistic, generous person, and you're often lucky.",
        "soft": "You're friendly and open, so people are glad to help you.",
        "hard": "You tend to promise a lot and expect a lot from others; moderation makes your generosity "
                "convincing.",
    },
    ("Jupiter", "Medium_Coeli"): {
        "conj": "You're lucky in your career; you can win authority and recognition.",
        "soft": "Your profession is tied to growth and opportunity, and you move ahead easily.",
        "hard": "You set high career goals; going step by step brings real success.",
    },
    ("Saturn", "Uranus"): {
        "conj": "You combine a love of order and a love of the new; you know how to turn bold ideas into real "
                "work.",
        "soft": "You know how to renew the old without destroying it; discipline and originality work together.",
        "hard": "The need for stability and the wish for change argue; you learn to change gradually.",
    },
    ("Saturn", "Neptune"): {
        "conj": "You know how to give dreams a shape; ideals come true through patience and work.",
        "soft": "You combine realism and imagination and are good at carrying out creative or spiritual plans.",
        "hard": "Dreams collide with reality, and fears can be vague; clear boundaries and a plan help.",
    },
    ("Saturn", "Pluto"): {
        "conj": "You have enormous endurance; you can live through hard times and rebuild.",
        "soft": "You can work long and deep, and your strength lies in persistence.",
        "hard": "You may feel the pressure of circumstances; once lived through, it toughens you and makes you "
                "stronger.",
    },
    ("Saturn", "Ascendant"): {
        "conj": "You come across as a serious, reserved person, and people see you as reliable.",
        "soft": "You look composed and responsible, so people trust you.",
        "hard": "It can be hard for you to relax around others; ease in relationships comes with years and "
                "experience.",
    },
    ("Saturn", "Medium_Coeli"): {
        "conj": "You're ambitious and responsible; your career is built slowly but solidly.",
        "soft": "You build your career persistently and consistently, and authority comes deservedly.",
        "hard": "The road to recognition calls for patience; obstacles in your career teach you resilience.",
    },
    ("Uranus", "Neptune"): {
        "all": "This aspect lasts for years and describes a whole generation: the wish to bring together freedom, "
               "new technology and a spiritual search.",
    },
    ("Uranus", "Pluto"): {
        "all": "This aspect lasts for years and describes a whole generation: a time of sharp change, when the old "
               "goes to make room for the new.",
    },
    ("Neptune", "Pluto"): {
        "all": "This aspect lasts for decades and describes several generations: a quiet, deep renewal of values "
               "and faith.",
    },
    ("Uranus", "Ascendant"): {
        "conj": "You come across as an independent, unusual person; you need the freedom to be yourself.",
        "soft": "You're original and adapt to change easily.",
        "hard": "Your behaviour can be unpredictable and your relationships changeable; you need people who accept "
                "your freedom.",
    },
    ("Uranus", "Medium_Coeli"): {
        "conj": "Your career is unconventional and changeable; you need freedom in your profession.",
        "soft": "You can be an innovator in your profession, and change brings you success.",
        "hard": "Sharp turns in your career or at home teach you flexibility.",
    },
    ("Neptune", "Ascendant"): {
        "conj": "You come across as gentle, mysterious and sensitive, and you easily soak up other people's moods.",
        "soft": "You attract people with your gentleness and creativity; they sense your compassion.",
        "hard": "People may see in you something other than who you are, and you in them; it matters to mark your "
                "boundaries clearly.",
    },
    ("Neptune", "Medium_Coeli"): {
        "conj": "You're drawn to a creative or spiritual calling, or to serving people.",
        "soft": "Your imagination and compassion find a use in your profession.",
        "hard": "Your professional path may be unclear; a clear goal helps you not to lose your way.",
    },
    ("Pluto", "Ascendant"): {
        "conj": "You come across as a strong, magnetic person who's hard not to notice.",
        "soft": "You have inner strength and influence over people.",
        "hard": "Relationships can involve a struggle for influence; your strength shows best through "
                "self-control.",
    },
    ("Pluto", "Medium_Coeli"): {
        "conj": "You strive for influence and are capable of great achievements in your career.",
        "soft": "You know how to transform your work and bring about deep change.",
        "hard": "Your career goes through crises and struggles for influence; they make you stronger.",
    },
    ("Sun", "Chiron"): {
        "conj": "Your sore spot is tied to self-esteem and the right to be yourself; having lived through this "
                "pain, you know how to help others believe in themselves.",
        "soft": "You know how to turn your own pain into wisdom; people sense support and understanding in you.",
        "hard": "Doubt about your own worth sometimes comes back. By accepting your vulnerability you become not "
                "weaker but stronger.",
    },
    ("Moon", "Chiron"): {
        "conj": "Your feelings are easily hurt, and old emotional wounds make themselves felt for a long time; but "
                "you feel deep compassion for others.",
        "soft": "You're sensitive to other people's pain and know how to comfort; your own experiences become a "
                "source of compassion.",
        "hard": "The need for care and the fear of being rejected can hurt. Healing comes when you learn to care "
                "for yourself the way you care for others.",
    },
    ("Mercury", "Chiron"): {
        "conj": "Speaking up or learning may have been hard for you, but that's exactly why you know how to explain "
                "complicated things and to listen to others.",
        "soft": "Your words can heal; you're good at advice, counselling and support through conversation.",
        "hard": "You take criticism of your thoughts and words painfully; confidence comes when you allow yourself "
                "to make mistakes.",
    },
    ("Venus", "Chiron"): {
        "conj": "In love you're vulnerable and afraid of not being accepted; having gone through that pain, you "
                "learn to love deeply and sincerely.",
        "soft": "You know how to love with understanding and accept people along with their wounds; your "
                "relationships can heal.",
        "hard": "Old disappointments in love or doubt about your own attractiveness can hurt; loving yourself "
                "becomes the key to closeness.",
    },
    ("Mars", "Chiron"): {
        "conj": "Standing up for yourself or showing your strength can be hard for you; once you learn it, you "
                "protect those who find it harder.",
        "soft": "You know how to act where others are hurting, and your courage helps people get through "
                "difficulties.",
        "hard": "Anger and helplessness may take turns; calm, steady action heals better than fighting.",
    },
    ("Jupiter", "Chiron"): {
        "conj": "You look for meaning in the pain you've been through and know how to inspire others to heal.",
        "soft": "Faith and optimism help you heal your wounds; you can be a good teacher or mentor.",
        "hard": "You may doubt your own faith or knowledge; wisdom comes when you accept that not everything has "
                "an answer.",
    },
    ("Saturn", "Chiron"): {
        "conj": "Wounds tied to limits and strictness become, over time, your support and your professional "
                "strength.",
        "soft": "You work patiently with your weaknesses and help others do the same.",
        "hard": "Fear of failure and a feeling that you're not good enough can hold you back; patience with "
                "yourself gradually lifts this pressure.",
    },
    ("Uranus", "Chiron"): {
        "conj": "Your vulnerability is tied to a feeling that you're not like everyone else; once you accept it, "
                "you help others be themselves.",
        "soft": "Unconventional approaches help you heal yourself and support others.",
        "hard": "Sudden changes can hurt; flexibility and accepting the unexpected make you more resilient.",
    },
    ("Neptune", "Chiron"): {
        "conj": "You're deeply compassionate and feel other people's pain as your own; it matters to protect your "
                "own boundaries.",
        "soft": "Creative work, music or spiritual practice help heal wounds, both yours and other people's.",
        "hard": "You tend to rescue others at your own expense; healing comes when you see the line between "
                "helping and sacrificing yourself.",
    },
    ("Pluto", "Chiron"): {
        "conj": "You've been through deep pain and can support others in the hardest crises.",
        "soft": "You know how to turn wounds into strength, and your healing can be deep and lasting.",
        "hard": "Old wounds may come back in a crisis, and each time you come out of it renewed.",
    },
    ("Ascendant", "Chiron"): {
        "conj": "You're vulnerable in the way you show yourself; it's your honesty about your weaknesses that "
                "brings people close to you.",
        "soft": "People sense understanding in you and come to you for support.",
        "hard": "You take painfully how others see you, and old wounds come alive in relationships; accepting "
                "yourself gradually heals.",
    },
    ("Medium_Coeli", "Chiron"): {
        "conj": "Your calling may be tied to helping, healing or mentoring.",
        "soft": "Your own experience of overcoming difficulties becomes your professional strength.",
        "hard": "Doubts about your place in your profession or in your family can hurt; the way is found through "
                "work that helps others.",
    },
    ("Sun", "Mean_Lilith"): {
        "conj": "You carry a defiance and a strength in you that the people around you don't always accept; being "
                "yourself without permission matters to you.",
        "soft": "You know how to show your awkward, rebellious side creatively and without destruction.",
        "hard": "Hidden desires clash with how you “should” be; honesty with yourself releases the inner tension.",
    },
    ("Moon", "Mean_Lilith"): {
        "conj": "Your feelings are strong and untamed; you don't like being told what to feel.",
        "soft": "You accept your shadow emotions and can speak honestly about what's hidden.",
        "hard": "You may be ashamed of your own needs or feelings; accepting yourself makes you freer.",
    },
    ("Mercury", "Mean_Lilith"): {
        "conj": "You say what others don't dare to; your thoughts can be provocative and awkward.",
        "soft": "You know how to talk about taboo subjects with depth and tact.",
        "hard": "The thoughts you hide press from within; it's worth finding safe ways to express them.",
    },
    ("Venus", "Mean_Lilith"): {
        "conj": "In love you're drawn to the forbidden and the unusual; you value the freedom of desire.",
        "soft": "You know how to combine tenderness and sensuality without being ashamed of your desires.",
        "hard": "Desire and what's acceptable may clash; in love it matters to choose what feeds you, not what "
                "drains you.",
    },
    ("Mars", "Mean_Lilith"): {
        "conj": "You have a strong, untamed energy and passion; you can't stand limits.",
        "soft": "You know how to channel passion and anger into bold, creative action.",
        "hard": "Suppressed anger can break out unexpectedly; movement, sport and honest conversations help.",
    },
    ("Jupiter", "Mean_Lilith"): {
        "conj": "You long for freedom of thought and don't take other people's rules on trust.",
        "soft": "You know how to push the limits of what's allowed in ways that benefit you and others.",
        "hard": "You tend towards extremes in the search for freedom or pleasure; moderation protects you.",
    },
    ("Saturn", "Mean_Lilith"): {
        "conj": "You hold back your own desires too strictly; allowing yourself to want is an important step for "
                "you.",
        "soft": "You know how to work with your shadow sides in a disciplined way and turn them into strength.",
        "hard": "Rules and prohibitions press on your desires; maturity comes when you choose your own limits.",
    },
    ("Uranus", "Mean_Lilith"): {
        "conj": "Rebellion is in your nature: you long to break free of any frame.",
        "soft": "Your independence helps you show what's hidden boldly.",
        "hard": "Bursts towards freedom can be destructive; it matters not to tear everything apart at once.",
    },
    ("Neptune", "Mean_Lilith"): {
        "conj": "Your secret desires are wrapped in dreams; it matters to tell fantasy from reality.",
        "soft": "You know how to express what's hidden through art, images and symbols.",
        "hard": "You may deceive yourself about your own desires; clarity protects you from dependencies.",
    },
    ("Pluto", "Mean_Lilith"): {
        "conj": "You have a deep shadow strength and intense desires; they need conscious handling.",
        "soft": "You're not afraid of the dark sides of the psyche and know how to transform them.",
        "hard": "Passions and the drive for control can be destructive; strength comes through awareness.",
    },
    ("Ascendant", "Mean_Lilith"): {
        "conj": "You come across as a mysterious, unusual person who doesn't fit into any frame.",
        "soft": "Your unusualness and inner freedom attract people.",
        "hard": "You may hide your real self in public or attract difficult partners; sincerity makes "
                "relationships easier.",
    },
    ("Medium_Coeli", "Mean_Lilith"): {
        "conj": "You strive for a profession where you can break the rules and go your own way.",
        "soft": "Your independence helps your career; you're not afraid of unconventional decisions.",
        "hard": "Career and hidden desires may clash; it matters not to sacrifice yourself for other people's "
                "expectations.",
    },
    ("Sun", "Mean_North_Lunar_Node"): {
        "conj": "Your path of growth coincides with self-expression: the more fully you're yourself, the better "
                "you move forward.",
        "soft": "Your strengths support your development; you move along your path naturally.",
        "hard": "Personal wishes and the direction of growth sometimes part ways; it's worth looking for a way to "
                "combine them.",
    },
    ("Moon", "Mean_North_Lunar_Node"): {
        "conj": "Your development is tied to feelings and care; intuition shows you the right way.",
        "soft": "Your feelings support your path; you sense where to go.",
        "hard": "Habits and emotional needs pull you back; growth calls for gently stepping out of your comfort "
                "zone.",
    },
    ("Mercury", "Mean_North_Lunar_Node"): {
        "conj": "Your development is tied to learning, words and communication.",
        "soft": "Knowledge and the ability to speak help you follow your path.",
        "hard": "Familiar ways of thinking can slow your growth; new knowledge opens the way.",
    },
    ("Venus", "Mean_North_Lunar_Node"): {
        "conj": "Love, beauty and relationships are an important part of your path of growth.",
        "soft": "Relationships and values support your development.",
        "hard": "Familiar preferences in relationships can pull you back; growth comes through new values.",
    },
    ("Mars", "Mean_North_Lunar_Node"): {
        "conj": "Your path calls for courage and decisive action.",
        "soft": "Your energy and courage easily work for your development.",
        "hard": "Old ways of fighting get in the way of growth; it's worth looking for new ways to act.",
    },
    ("Jupiter", "Mean_North_Lunar_Node"): {
        "conj": "Growth and new opportunities are your path; luck comes when you move forward.",
        "soft": "Luck and people's support help you along your path of development.",
        "hard": "Too much optimism or looking for the easy way can throw you off course.",
    },
    ("Saturn", "Mean_North_Lunar_Node"): {
        "conj": "Your development calls for maturity and responsibility; the fruits come with time.",
        "soft": "Discipline helps you move confidently along your path.",
        "hard": "Limits and fears slow your development; patience helps you get past them.",
    },
    ("Uranus", "Mean_North_Lunar_Node"): {
        "conj": "Your path is tied to the new, to freedom and to unexpected change.",
        "soft": "Change and new ideas help you develop.",
        "hard": "Sudden changes can throw you off course; it matters not to lose your direction.",
    },
    ("Neptune", "Mean_North_Lunar_Node"): {
        "conj": "Your path is tied to spirituality, creative work or compassion.",
        "soft": "Intuition and inspiration show you where to go next.",
        "hard": "Illusions can lead you off the path; clarity helps you not to get lost.",
    },
    ("Pluto", "Mean_North_Lunar_Node"): {
        "conj": "Your path runs through deep transformation.",
        "soft": "Crises become points of growth and renewal for you.",
        "hard": "A struggle for control can distract you from developing; the ability to let go opens the way.",
    },
    ("Ascendant", "Mean_North_Lunar_Node"): {
        "conj": "Your development is tied to the way you show yourself in the world.",
        "soft": "People and new acquaintances help you move forward.",
        "hard": "Your image and your direction of growth part ways; it's worth listening to yourself rather than "
                "to other people's expectations.",
    },
    ("Medium_Coeli", "Mean_North_Lunar_Node"): {
        "conj": "Your path is tied to your calling and your place in the world.",
        "soft": "Career and calling naturally support your development.",
        "hard": "Career and family pull in different directions; your path of growth runs between them.",
    },
    ("Mean_North_Lunar_Node", "Chiron"): {
        "conj": "Healing your own wounds is an important part of your path of growth.",
        "soft": "The experience of getting through pain helps you move forward.",
        "hard": "Old wounds can slow your growth; by working with them you open the way.",
    },
    ("Mean_North_Lunar_Node", "Mean_Lilith"): {
        "conj": "Accepting your hidden desires is part of your development.",
        "soft": "Your unusualness helps you follow your own path.",
        "hard": "Hidden desires can distract you from your path; awareness helps you make a choice.",
    },
    ("Chiron", "Mean_Lilith"): {
        "conj": "Your vulnerability and your hidden desires are closely tied; the gentler you are with both, the "
                "less they hurt.",
        "soft": "You know how to talk about what's painful and forbidden with understanding.",
        "hard": "Hidden desires and old wounds feed each other; honesty with yourself breaks the circle.",
    },
}

# How the aspect works and in which areas of life (the houses of the two points)
HOW = {
    "conjunction": "A conjunction fuses them into one: they act together and strengthen each other, so they're hard "
                   "to tell apart, even for you.",
    "trine": "A trine is natural support: these needs help each other without effort. That's exactly why such a "
             "resource is easy to overlook and not to use to the full.",
    "sextile": "A sextile is an opportunity: these needs work well together, but only switch on when you combine "
               "them consciously.",
    "square": "A square is inner friction: these needs get in each other's way, and it's that very discomfort that "
              "pushes you to act and change.",
    "opposition": "An opposition is a see-saw: these needs pull in opposite directions, and you often notice one of "
                  "them in other people — partners, colleagues, family.",
}
PLACES = {
    "square": [
        "A square is friction that pushes you to act. You feel it {s1} ({p1}), and it echoes {s2} ({p2}): a "
        "decision in one area touches the other.",
        "In a square, needs get in each other's way, and in life you can see it concretely: {s1} ({p1}) you want "
        "one thing, and {s2} ({p2}) another. A compromise has to be invented here, and that's exactly how you "
        "grow.",
        "The tension of this square has an address: what happens {s2} ({p2}) keeps touching your life {s1} ({p1}). "
        "Such clashes aren't a fault but the place where you learn fastest.",
    ],
    "opposition": [
        "An opposition works like a see-saw between two areas: {s1} ({p1}) and {s2} ({p2}). When you put yourself "
        "into one, the other reminds you it's there.",
        "In an opposition you often see one side in other people: {s2} ({p2}) someone seems to embody what really "
        "belongs to you too, while {s1} ({p1}) you hold your own side. Balance comes when you accept both as "
        "yours.",
        "Here two areas of life pull in different directions: {s1} ({p1}) and {s2} ({p2}). You don't have to "
        "choose one: the mature way is to take turns between them consciously and build a bridge.",
    ],
    "trine": [
        "A trine is natural support: what goes well {s1} ({p1}) easily helps {s2} ({p2}) too. A resource like this "
        "is easy to take for granted.",
        "Ease flows between these areas: {s1} ({p1}) and {s2} ({p2}) you're often lucky without much effort. A "
        "trine gives a talent, not a guarantee: it opens up when it's used.",
        "A trine joins two areas, {s1} ({p1}) and {s2} ({p2}), and they support each other like two hands used to "
        "working together.",
    ],
    "sextile": [
        "A sextile is an open door you have to walk through yourself: opportunities arise where two areas meet, "
        "{s1} ({p1}) and {s2} ({p2}).",
        "A sextile gives a chance, not a gift: when you combine two areas consciously, {s1} ({p1}) and {s2} ({p2}), "
        "things go noticeably more easily.",
        "A sextile is a quiet helper: it doesn't catch the eye, but {s1} ({p1}) and {s2} ({p2}) it suggests "
        "solutions if you remember it's there.",
    ],
    "conjunction": [
        "A conjunction fuses these forces into one, though they stand on the border of two houses, so they act "
        "both {s1} ({p1}) and {s2} ({p2}).",
    ],
}
SAME_HOUSE = "Both points are in the {nth} house, so all this unfolds first of all {s}."
CONJ_SAME_HOUSE = [
    "A conjunction fuses these two forces into one, and it shows most clearly {s} ({nth} house).",
    "These points act as one whole, and it's most visible {s} ({nth} house): there they can't be told apart, even "
    "by you.",
    "Fused together, these forces act first of all {s} ({nth} house).",
]
POINT_LABEL = "{n}, {nth} house"
ANGLE_LABEL = "{n}, the start of the {nth} house"
GENERATION_NOTE = ("Everyone born in the same years as you has this aspect of the slow planets; it's the houses it "
                   "falls in that make it personal.")
ORB_EXACT = [
    "The orb is only {orb}°: this is one of the leitmotifs of your chart, and you feel it all the time, not now "
    "and then.",
    "The aspect is almost exact (orb {orb}°), so its effect shows in your life all the time.",
    "With an orb of {orb}°, this aspect works without a break, like a background melody.",
]
ORB_WIDE = "The orb of {orb}° is fairly wide: the aspect switches on rather in particular situations."

# A practical step: for a tense aspect — the step of the heavier point; for a harmonious one — of the more personal
STEP_HARD = {
    "Sun": "choose in favour of your own path, at least in small things, and don't wait for everyone to agree",
    "Moon": "before you react, give yourself a minute and ask what you're feeling right now and what you need",
    "Mercury": "talk conflicting thoughts through out loud or on paper, and you'll see where the real conflict is "
               "and where it's only words",
    "Venus": "say what you want directly, without waiting for it to be guessed, and don't buy peace at the cost of "
             "yourself",
    "Mars": "turn irritation into action (movement, sport, a concrete task) rather than into an argument",
    "Jupiter": "before a new promise or purchase, ask yourself whether you'll have the time and strength for it",
    "Saturn": "break whatever frightens you into small steps, and praise yourself for each one",
    "Uranus": "set aside room for freedom in advance, so you don't have to tear it free with a sudden break",
    "Neptune": "check the facts and put agreements in writing, especially where you badly want to believe",
    "Pluto": "notice where you're trying to control everything, and let go of at least one thing",
    "Ascendant": "allow yourself to be seen as you are, without adjusting to expectations",
    "Medium_Coeli": "separate your worth from ratings and job titles, and set goals that are truly yours",
    "Mean_North_Lunar_Node": "take one step in a direction that's unusual for you, even if an old habit pulls you "
                             "back",
    "Chiron": "talk about what hurts with people you trust, instead of putting up with it in silence",
    "Mean_Lilith": "notice the desires you're ashamed of, and ask yourself what real need they carry",
}
STEP_SOFT = {
    "Sun": "take on things where you can be yourself, because here support comes to you easily",
    "Moon": "trust your feelings when you choose people and places, because here they rarely let you down",
    "Mercury": "use words (write, explain, negotiate), because here people hear you well",
    "Venus": "lean on your charm and taste, because something nicely presented goes more easily",
    "Mars": "take the initiative first, because here energy goes into the work without needless friction",
    "Jupiter": "set bolder goals than you're used to, because here faith and support come more easily",
    "Saturn": "plan for the long term, because here patience gives a reliable and visible result",
    "Uranus": "try unconventional solutions, because here unexpected moves often work",
    "Neptune": "leave room for creativity and intuition, because here inspiration comes on its own",
    "Pluto": "take on deep changes, because here you have the strength to see them through",
    "Ascendant": "show this quality straight away, at first meetings, because it works for the impression you make",
    "Medium_Coeli": "build this ease into your work, because others notice it and it strengthens your reputation",
    "Mean_North_Lunar_Node": "move in a direction that's unusual for you, because here that path is easier than "
                             "it seems",
    "Chiron": "share your own experience of getting through, because here it helps others best too",
    "Mean_Lilith": "allow yourself to be disobedient where it's safe, because here your real strength is accepted "
                   "more easily",
}
STEP_SPARE_HARD = [
    "when this tension switches on, name both needs to yourself and look for a step that takes each into account, "
    "even a little",
    "notice in which situations this conflict repeats, and decide in advance how you'll act next time",
    "talk this over with someone you trust: from the outside you can often see a solution that isn't visible from "
    "within",
]
STEP_SPARE_SOFT = [
    "remember when this ease has already helped you out, and lean on it consciously in new things",
    "combine these two areas on purpose, not only when it happens by itself",
    "share this skill with others, because that way you see its value better yourself",
]
STEP_LEAD_HARD = ["What helps: ", "In practice: ", "Try this: "]
STEP_LEAD_SOFT = ["How to use it: ", "To make the resource work: ", "In practice: "]

# «Why this?»
RULE = "the {n} major aspects with the smallest orb (the library's orbs), without the Descendant, the IC and the " \
       "Ascendant — MC pair"
