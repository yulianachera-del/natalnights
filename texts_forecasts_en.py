"""«Forecasts» in English (22.12.2026): the same keys as texts_forecasts.py. The step «Where to start» lists the six
forecasts with a line on what each one answers; the step names are the English ones from the route."""
import texts_month_en as TME
import texts_year_en as TYE

TITLE = "Forecasts"
OVERVIEW = "Where to start"
LEAD = "Six ways to look ahead. They all calculate the sky for your chart, but each one answers a different question."
START = (f"If you're here for the first time, start with “{TME.TITLE}”: the next 30 days, day by day. "
         f"“{TYE.TITLE}” gives you the big picture of the year. The other forecasts add to these two when you want "
         "to go deeper.")
START_KIND = "month"
PICK_LABEL = "Forecast"
PICK_HINT = "Choose a forecast"
PICK_HELP = "Choose a forecast: its first step will open, and its parts will appear below."
OPEN = "Open"

TAGLINE = {
    "transits": "which long influences of the slow planets are at work now, and when they're strongest",
    "month": "what the next 30 days hold, day by day",
    "retro": "when planets are retrograde, and what's better reviewed than started at those times",
    "solar": "the tone of the year from one birthday to the next",
    "year": "the main thing in each month of the year, briefly and without extra detail",
    "progressions": "how your feelings and needs slowly change over the years of your life",
}
LOCKED = "in the full report"
NO_TIME = "not available without a birth time"

FRAGMENT_TABLES = ("TITLE", "OVERVIEW", "PICK_LABEL", "PICK_HINT", "OPEN", "TAGLINE", "LOCKED", "NO_TIME")

TOC_LABEL = "In this step"
ORDER = ["month", "transits", "retro", "solar", "year", "progressions"]     # as in the English route
