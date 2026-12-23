"""«Balance of elements» in English (stage 4 of the English version, part 3, 21.12.2026).

The same pieces as the Ukrainian section (interpret.balance_items and texts_core): what each element is, which
planets stand in it, and what a lot, a moderate amount or a little of it means; active and receptive elements;
the modalities. The keys are the Ukrainian ones (elements «вогонь»…, modalities «кардинальний»…), so en_balance
uses the same counts and thresholds as the Ukrainian. Labels for the cards (elements_view) are at the end.
"""

TITLE = "Balance of elements"
INTRO = ("Every sign belongs to one of the four elements. How many of your ten planets stand in the signs of each "
         "element shows which kind of energy comes to you naturally and which you have to add on purpose. There's "
         "no such thing as a perfect balance: a strong element gives colour, and a missing one hints at what's worth "
         "feeding.")

ELEMENT_NAME = {"вогонь": "Fire", "земля": "Earth", "повітря": "Air", "вода": "Water"}
ITEM_TITLE = "{E}: {n} of 10"

# What the element is — the first sentence of its item
ELEMENT_ROLE = {
    "вогонь": "Fire is drive and the wish to act: it gives you the courage to start, the joy of movement and the "
              "faith that things will work out.",
    "земля": "Earth is a footing in what's tangible: your body, money, routine and work whose results you can see "
             "and hold in your hands.",
    "повітря": "Air is thought and connection: conversation, learning, swapping ideas and the ability to look at a "
               "situation from the outside.",
    "вода": "Water is feeling: empathy, intuition, the memory of the heart and the need for closeness and emotional "
            "safety.",
}
PLANETS_ONE = "One of your planets stands here: {planets}."
PLANETS_MANY = "Your planets here: {planets}."
NO_PLANETS = "You have no planets in the signs of this element."

# 4 or more planets
ELEMENT_STRONG = {
    "вогонь": "Plenty of fire: enthusiasm, courage and a need to act. You need projects that light you up, and time "
              "to get your strength back.",
    "земля": "Plenty of earth: practicality, stamina and reliance on what's tangible. Work where you can see the "
             "result fills you up most of all.",
    "повітря": "Plenty of air: a quick mind, sociability and a need for ideas. Thoughts take off easily, so it helps "
               "to come back to your body and your feelings now and then.",
    "вода": "Plenty of water: sensitivity, intuition and deep feelings. You need a place and time where your "
            "feelings can flow freely.",
}
STRONG_STEP = {
    "вогонь": "In practice: plan breaks between tasks, and finish at least one idea you've started before you take "
              "on a new one.",
    "земля": "In practice: leave room in your week for something unplanned — a new route, an unexpected meeting, a "
             "game.",
    "повітря": "In practice: do something with your hands or body every day — a walk, cooking, sport — so your "
               "thoughts have somewhere to settle.",
    "вода": "In practice: after crowded places, give yourself time in quiet, and put your feelings into words — "
            "that makes them lighter.",
}
# 2–3 planets
ELEMENT_MID = {
    "вогонь": "You have a moderate amount of fire: enough drive to start things and feel inspired, and it rarely "
              "turns into haste.",
    "земля": "You have a moderate amount of earth: you can take care of practical matters without getting stuck in "
             "routine.",
    "повітря": "You have a moderate amount of air: you swap ideas easily without getting lost in endless "
               "deliberation.",
    "вода": "You have a moderate amount of water: you sense other people's moods and your own feelings without "
            "drowning in them.",
}
# 0–1 planets
ELEMENT_WEAK = {
    "вогонь": "In your chart it's in short supply: drive and self-belief may need support; movement, creative work and people who inspire "
              "you all help.",
    "земля": "In your chart it's in short supply: routine, money and looking after your body may not come by themselves; simple daily "
             "rituals become your footing.",
    "повітря": "In your chart it's in short supply: stepping back to see a situation from the outside can be hard; talking it through or "
               "writing your thoughts down helps to clear it up.",
    "вода": "In your chart it's in short supply: feelings aren't always easy to recognise and name, though they run just as deep; a "
            "pause and attention to your body help.",
}
FEED_LINE = "In practice: this element is fed by {feed}."
ELEMENT_FEED = {
    "вогонь": "movement and sport, new challenges, projects that light you up, and people who make you want to act",
    "земля": "a regular routine, working with your hands, walks in nature, and a simple record of money and tasks",
    "повітря": "conversation, books, writing your thoughts down, learning and looking at a situation from the "
               "outside",
    "вода": "music, water, creative work, quiet, and people you can share your feelings with",
}

# Active (fire + air) and receptive (earth + water)
POLARITY_TITLE = "Active and receptive elements"
POLARITY_LINE = ("Active elements (fire and air): {active} of 10; receptive elements (earth and water): "
                 "{receptive} of 10.")
POLARITY_TEXT = {
    "active": "The active side leads: it comes naturally to you to act, speak up and go out to meet people and "
              "events. Balance comes from time in quiet, rest, and attention to what your body is feeling.",
    "receptive": "The receptive side leads: you feel things deeply, gather experience and act once you sense solid "
                 "ground underfoot. Balance comes from small brave steps and the ability to speak up for yourself "
                 "in good time.",
    "equal": "The active and receptive sides are balanced: you can act, and you can also stop to feel what's going "
             "on. It helps to notice which of the two you're short of right now.",
}

# Modalities (in Ukrainian — «хрести», crosses)
MODALITY_TITLE = "Modalities: how you act"
MODALITY_NAME = {"кардинальний": "cardinal", "фіксований": "fixed", "мутабельний": "mutable"}
MODALITY_LINE = "By modality: cardinal {кардинальний}, fixed {фіксований}, mutable {мутабельний}."
MODALITY_ROLE = ("A modality describes how you act: cardinal signs start things, fixed signs hold on and see them "
                 "through, mutable signs adapt and change.")
MODALITY_TEXT = {
    "кардинальний": "Cardinal signs lead: starting and taking the initiative come easily to you; it's worth noticing "
                    "what helps you see things through to the end.",
    "фіксований": "Fixed signs lead: you're steady and loyal to what you've chosen; it helps to check now and then "
                  "whether the old ways still serve you.",
    "мутабельний": "Mutable signs lead: you're flexible and adapt easily; it helps to have a few things that never "
                   "change, so you don't spread yourself too thin.",
}
MODALITY_MID = {
    "кардинальний": "You have slightly more planets in cardinal signs: starting comes easier to you than waiting.",
    "фіксований": "You have slightly more planets in fixed signs: stability matters to you, and you value what has already "
                  "been built.",
    "мутабельний": "You have slightly more planets in mutable signs: you adapt to change easily and see different options.",
}
MODALITY_EVEN = ("The modalities are spread almost evenly: you can start things, stay the course and change the "
                 "plan.")
MODALITY_WEAK = {
    "кардинальний": "You have few planets in cardinal signs, so the first step may come harder; clear deadlines help, and so "
                    "do people who love starting things.",
    "фіксований": "You have few planets in fixed signs, so finishing things and keeping habits can be harder; small daily "
                  "rituals help.",
    "мутабельний": "You have few planets in mutable signs, so a change of plan can throw you off; it helps to have a backup "
                   "option ready in advance.",
}

# «Why this?»
WHY_ACTIVE = "Fire and air (active)"
WHY_RECEPTIVE = "Earth and water (receptive)"
WHY_MODALITY = "{M} signs"
RULE_ELEMENTS = "we count the 10 planets by the element of their sign; strong means 4 or more, weak means 1 or none"
RULE_MODALITY = "we count the 10 planets by the modality of their sign; a modality leads with 5 or more"

# Cards above the text (elements_view.elements_html with labels=CARDS)
CARDS = {
    "name": ELEMENT_NAME,
    "keys": {"вогонь": "action, inspiration, self-belief", "земля": "body, practicality, results",
             "повітря": "thoughts, words, connections", "вода": "feelings, intuition, closeness"},
    "of": "of 10",
    "leading": "leading",
    "quietest": "quietest",
    "none": "no planets",
    "active": "Active elements",
    "receptive": "Receptive",
    "polarity_note": "fire and air — action and movement outwards; earth and water — feeling and gathering",
    "modality": {"кардинальний": "Cardinal", "фіксований": "Fixed", "мутабельний": "Mutable"},
    "modality_short": {"кардинальний": "starting", "фіксований": "holding on", "мутабельний": "adapting"},
    "planet": {"Sun": "Sun", "Moon": "Moon", "Mercury": "Mercury", "Venus": "Venus", "Mars": "Mars",
               "Jupiter": "Jupiter", "Saturn": "Saturn", "Uranus": "Uranus", "Neptune": "Neptune", "Pluto": "Pluto"},
}

# The note in «Chart foundations» (texts_base_art.ELEMENT_BALANCE_NOTE)
BALANCE_NOTE = "There's more on this in the “Balance of elements” step."
BALANCE_QUOTED = "“Balance of elements”"
