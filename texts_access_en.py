"""English texts of the free version (22.12.2026): the lock cards and what the full report adds.
The app keeps writing texts_access (Ukrainian); i18n translates these strings at display time and in the English PDF,
as it does with texts_app_en.UI. Keys — the Ukrainian strings themselves; {n} — the number of hidden readings (the
English text doesn't repeat it: «1 readings» / «1 reading» would need a plural the Ukrainian form doesn't give).
"""
import texts_access as T

_PERIODS = ("The full report explains what each of these periods means for you and what to do about it, with "
            "practical steps.")
_ASPECTS = "The full report explains what each of these aspects means for you and what to do about it, with tips."

UI = {
    T.TRANSITS_TEASER: ("You can see which planets touch your chart and when: the year's graphs, the dates and the "
                        "exact days. What each period means, with tips on how to use it, is in the full report. The "
                        "first aspect in «The sky on the chosen date» is open in full as an example."),
    T.LOCK_TAB["transits"][0]: "Transits — the full reading",
    T.LOCK_TAB["transits"][1]: ("What the sky brings to your chart on the chosen date and over the next 12 months: "
                                "what each period means, which house it touches, the rhythm of the passes and "
                                "practical steps."),
    T.LOCK_TAB["solar"][0]: "Solar return — in the full report",
    T.LOCK_TAB["solar"][1]: ("The chart of your year, from one birthday to the next: the tone of the year, the main "
                             "areas, the emotional focus and how the year links to your birth chart."),
    T.LOCK_TAB["synastry"][0]: "Compatibility — in the full report",
    T.LOCK_TAB["synastry"][1]: ("Two charts side by side: the strength of the bond, how you complement each other, "
                                "the links between your planets, each other's houses and the composite — the chart "
                                "of you two as a couple."),
    T.MINOR_TEASER: "You can see which quintiles and semi-sextiles are in your chart.",
    T.FREE_PDF_TITLE: "What the full report adds",
    T.FREE_PDF_TEXT: ("The reading of your chart in this report is almost complete. The full report adds what your "
                      "quintiles and semi-sextiles mean, transits, the solar return and compatibility with another "
                      "person."),
}
for _word in ("тлумачення", "тлумачень"):
    UI[T.LOCK_TRANSITS_MORE.replace("{n}", "{n} " + _word)] = _PERIODS
    UI[T.LOCK_MINOR.replace("{n}", "{n} " + _word)] = _ASPECTS
