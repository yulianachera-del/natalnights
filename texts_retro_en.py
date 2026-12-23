"""«Retrograde calendar» in English (22.12.2026): the same names as texts_retro, the same structure and the same
facts. What the public site already says in English (rhythm, «A good time to» / «Be careful with», the shadow) is
taken from texts_seo_en, so the site and the app say the same thing in the same words.
"""
import texts_seo_en as S

TITLE = "Retrograde calendar"
LEAD = ("When a planet is retrograde, it seems from Earth to be moving backward. Here are all the retrogrades for "
        "the 12 months from the chosen date, with the shadow before and after each one, and the houses of your "
        "chart they touch.")
OVERVIEW_LABEL = "12-month calendar"
DAY_LABEL = "From date"
DAY_HELP = "The calendar shows 12 months starting from this day."

NAME = dict(S.RETRO_NAME)
GEN = dict(S.RETRO_NAME)
PRONOUN = {}
RETRO_ADJ = {}

FREQ = dict(S.RETRO_FREQ)

# What's felt most strongly around a station
THEMES = {"Mercury": "conversations, paperwork and plans", "Venus": "relationships, money and tastes",
          "Mars": "energy, desires and arguments", "Jupiter": "study, beliefs and big plans",
          "Saturn": "duties, boundaries and long-term work", "Uranus": "the wish for change and freedom",
          "Neptune": "dreams, inspiration and disappointment", "Pluto": "power, control and deep change"}

GOOD = dict(S.RETRO_GOOD)
CAREFUL = dict(S.RETRO_CAREFUL)
SAME_ADVICE = "What goes well and what to handle with care is the same as in the retrograde from {date}."
GOOD_LABEL = S.RETRO_GOOD_LABEL
CAREFUL_LABEL = S.RETRO_CAREFUL_LABEL

# A station is close (within STATION_SOON days, or today)
SR_TODAY = ("Today {name} stations retrograde. Around a station the planet moves most slowly, so {themes} are "
            "felt most strongly.")
SR_SOON = ("On {date} {name} stations retrograde. Around a station the planet moves most slowly, so {themes} are "
           "felt most strongly.")
SD_TODAY = ("Today {name} stations direct. Around a station, things that were stuck may start to move, but it's "
            "still too early to rush.")
SD_SOON = ("On {date} {name} stations direct. Around a station, things that were stuck may start to move, but "
           "it's still too early to rush.")

# Houses of the chart
HOUSE_ONE = "In your chart this is the {h} house: {topic}."
HOUSE_MANY = "In your chart these are the {houses} houses: {topics}."

# Shadow
PRE = ("The pre-retrograde shadow: {name} is already crossing the degrees it will later travel back over. What comes "
       "up in these weeks will most likely come back, so it's better not to rush final decisions.")
POST = ("The post-retrograde shadow: {name} is moving forward again but is still crossing the same stretch. It's a "
        "time to finish and settle what you've reviewed.")

# Sidebar
NOW_HEAD = "Retrograde now"
UNTIL = "{name} — until {date}."
NONE_NOW = "Right now no planet from Mercury to Saturn is retrograde."
SIDEBAR_SUB = "from Mercury to Saturn"
MORE = ("The other planets, the shadow before and after a retrograde, and the dates for the year are in a separate "
        "step: “Retrograde calendar”.")     # без крапки в лапках — інакше посилання MORE_LINK не знаходиться
MORE_NO_CHART = ("The other planets, the shadow before and after a retrograde, and the dates for the year are in a "
                 "separate calendar. It appears in your steps once you've made your chart.")
MORE_LINK = "“Retrograde calendar”"
NOTE = ("Days are given in your computer's time zone, from the exact moment of the station calculated by the library. "
        "Retrograde motion is apparent: seen from Earth, the planet seems to move backward.")

# Page
TIMELINE_TITLE = "12 months on one strip"
LEGEND = [("pre", "shadow before"), ("retro", "retrograde motion"), ("post", "shadow after")]
TODAY_MARK = "chosen date"
STATIONS = "stations"
CYCLES_TITLE = "Each retrograde in detail"
NOW_TITLE = "On the chosen date"
GO_HINT = "Open the description of this cycle."
NOW_NONE = "On the chosen date no planet is retrograde or in its shadow."
STATE = {"pre": "in the shadow before retrograde (until {date})", "retro": "retrograde (until {date})",
         "post": "in the shadow after retrograde (until {date})"}
STATE_FEM = {}
CYCLE_TITLE = "{name}: {sr} — {sd}"
ROW_PRE = "Shadow begins — {date} · {pos}"
ROW_SR = "Stations retrograde — {date}, {time} · {pos}"
ROW_SD = "Stations direct — {date}, {time} · {pos}"
ROW_POST = "Shadow ends — {date} · {pos}"
SHADOW_ABOUT = S.RETRO_SHADOW_ABOUT
PAGE_NOTE = ("Stations are the exact moments calculated by the library, in your computer's time zone. Shadow dates come "
             "from the library's positions at noon UTC every other day, accurate to the day.")
PAST = "past"
FRAGMENT_TABLES = ["NAME", "GEN", "PRONOUN", "RETRO_ADJ", "THEMES", "GOOD", "CAREFUL", "STATE", "STATE_FEM",
                   "LEGEND"]
