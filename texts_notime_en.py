"""English texts for a chart without a birth time (stage 4, part 10, 21.12.2026). The same keys as texts_notime."""

BANNER = ("Your exact birth time is unknown, so you'll see only what stays the same at any hour {span}. Degrees and "
          "orbs in the position lines are for {mid}.")
SPAN_RANGE = "on {date} between {start} and {end}"
SPAN_DAY = "on {date}"
SPAN_BEFORE = "on {date} before {time}"
SPAN_AFTER = "on {date} after {time}"
MID_NOON = "noon"

PLANETS_TITLE = "Planets in signs"
PLANETS_NOTE = "Without a birth time the houses are unknown, so you'll find only signs and the aspects that last all day."

# --- in place of the Ascendant
ASC_TITLE = "Ascendant: a birth time is needed"
ASC_TEXT = ("The Ascendant is the sign that was rising in the east at the moment of birth. It shows how you step out "
            "to meet the world. The houses are counted from it too, so without it there's no seeing which areas of "
            "life each planet works in. In one day all twelve signs rise in the east, on average one every two hours. "
            "That's why the Ascendant can't be found without a birth time, and any guess here would be made up rather "
            "than your chart.")
ASC_STEP_LABEL = "Birth time"
ASC_STEP = ("look for it on your birth certificate or in hospital records, or ask older relatives. Even “early in the "
            "morning” or “after lunch” will help. Once you have the time, enter it under “✏️”, and the Ascendant and "
            "houses will appear in your reading.")

# --- a planet that changed sign that day
TWO_TITLE = "{name} {sign1} or {sign2}"
TWO_TEXT = ("That day {the_name} moved from {from_sign} into {to_sign} at {time} local time. If you were born before "
            "then, your {name} is {sign1}; if after, it's {sign2}. So both descriptions are below. You may recognise "
            "yourself more in one of them, and that's a clue too.")
IF_SIGN = "If your {name} is {sign}."
WHY_TWO = "{name}: the sign changes from {from_sign} to {to_sign} at {time}"
RULE_TWO = ("the planet's sign differs between the start and the end of the day; the moment of the change comes from "
            "the library's positions, to the nearest minute")
RULE_ASC = "the Ascendant and houses are worked out from the local time of birth; without it there are none"

# a slow planet: the usual note sends the reader to its house, which there is none of here
GENERATIONAL_NOTE = ("This planet stays in one sign for a long time, so the sign describes your generation more than "
                     "you.")

# --- in place of the houses
HOUSES_TITLE = "Houses: a birth time is needed"
HOUSES_TEXT = ("Houses show which areas of life each planet works in: work, home, relationships, money, health. They "
               "are counted from the Ascendant, which travels through all twelve signs in a day. So without a birth "
               "time the houses can't be found. The planets' signs, the elements and the aspects hardly depend on the "
               "time: you'll find them in the steps “Planets in signs” and “The closest aspects”.")
PLANETS_QUOTED = "“Planets in signs”"
ASPECTS_QUOTED = "“The closest aspects”"
RULE_HOUSES = "the houses are counted from the Ascendant, and it depends on the time of birth"

# --- «Chart foundations»
BASE_NOTE = ("Without a birth time you won't find here the features that depend on the houses and angles of the chart: "
             "planets on the angles, the chart ruler, stelliums in houses and hemispheres.")
BASE_PHASE = ("The Moon phase couldn't be settled either, because it changed at {time} that day: before then it was "
              "the {before}, after it the {after}.")
PHASE_SHORT = ["new Moon", "young crescent", "first quarter", "gibbous Moon", "full Moon", "Moon after full",
               "last quarter", "balsamic Moon"]

# --- «Balance of elements», when a planet's sign depends on the hour
BALANCE_NOTE = ("That day {name} changed sign, so the elements depend on the hour too. You'll find only the "
                "conclusions that hold for both signs; the element cards aren't shown, because they would mean "
                "picking one sign.")

# --- «Chart portrait»: the form of the chart wheel
CHART_LEAD = "The chart wheel and tables: where the planets are and the aspects between them. Without a birth time there are no houses."
