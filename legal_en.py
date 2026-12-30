"""English privacy policy and terms of use for the /en/ pages (19.12.2026). Зміст той самий, що в legal.py (там же —
що саме перевірено в коді); якщо змінюєте legal.py, змініть і цей файл. Розділ про рекламу з'являється так само
лише тоді, коли реклама справді ввімкнена (ads.enabled()).
"""
import ads
import brand
import legal
import stats

PLACEHOLDER = "⟨to be filled in before launch⟩"
OPERATOR = f"The author of {brand.BRAND_NAME} {PLACEHOLDER}"
CONTACT_EMAIL = legal.CONTACT_EMAIL
HOSTING = "the hosting provider the site runs on"
UPDATED = "December 11, 2026"
PRIVACY_UPDATED = "December 23, 2026"   # privacy policy: the visitor statistics section (23.12.2026)
ADS_UPDATED = "December 17, 2026"
MIN_AGE = legal.MIN_AGE

PRIVACY_TITLE = "Privacy Policy"
TERMS_TITLE = "Terms of Use"
PRIVACY_SLUG = "en/privacy"
TERMS_SLUG = "en/terms"
DESCRIPTIONS = {
    PRIVACY_TITLE: "What data is needed to calculate a birth chart, what stays only in your browser, how to delete "
                   "everything, and who runs the site.",
    TERMS_TITLE: "The terms the site works on: how to approach the readings, how accurate the calculations are, "
                 "other people's data, cost and open source.",
}


def page_description(title):
    return DESCRIPTIONS[title]


def placeholders():
    return ["OPERATOR (legal_en.py)"] if PLACEHOLDER in OPERATOR else []


def contact_md():
    return f"**Contact.** {OPERATOR}. Email: {CONTACT_EMAIL}."


def ads_md():
    return """**Advertising**

The site is free and is funded by Google AdSense ads. They appear only on the calculator, calendar and library pages.
There are no ads where you build and read your own chart.

- On pages with ads, Google and its partners use cookies and similar technologies to show ads (including ads based on
  your visits to this and other sites), count impressions and prevent fraud. To do this they receive your IP address,
  information about your browser and the address of the page.
- The dates, times and cities you enter into the calculators are processed by your browser. They aren't sent
  anywhere — not to us and not to advertising services.
- If you visit from the European Union, the United Kingdom or Switzerland, the site first asks for your consent to
  these cookies. You can change your choice at any time in the privacy settings the site shows.
- You can turn off personalized ads in [Google's ad settings](https://adssettings.google.com).
  How Google uses data from sites that show its ads is explained [here](https://policies.google.com/technologies/partner-sites)."""


def stats_md():
    """The «Visitor statistics» section — only when it's switched on (stats.enabled())."""
    return f"""**Visitor statistics**

To see which pages of the site are read most, we use {stats.NAME}, a statistics tool that doesn't track people. It sets
no cookies, doesn't store IP addresses and builds no profiles of visitors. It records only that a page was opened: its
address, the number of views, the approximate country, the device and browser type, and the site you came from. Only we
see the summary figures. The statistics cover the pages of the site, not the chart app: the details you enter there are
never sent to it."""


def privacy_md():
    with_ads = ads.enabled()
    with_stats = stats.enabled()
    updated = PRIVACY_UPDATED
    # Without statistics the policy says so outright; with them it points to its own section.
    no_stats = "" if with_stats else " The site keeps no visitor statistics."
    if with_ads:
        no_third = ("We don't sell your data or share it with anyone." + no_stats + " There's no artificial intelligence "
                    "here, and fonts load from the site itself. For ads on the calculator and library pages, see "
                    "\"Advertising\" below.")
        only_this = ("The site doesn't store anything else there. Ad cookies on the calculator and library pages are "
                     "set by Google — see \"Advertising\".")
    else:
        no_third = ("We don't sell your data or share it with anyone." + no_stats + " There are no ads, no tracking "
                    "cookies and no artificial intelligence here, and fonts load from the site itself rather than "
                    "from third-party services.")
        only_this = "The site doesn't store anything else there."
    stats_part = f"\n\n{stats_md()}" if with_stats else ""
    ads_part = f"\n\n{ads_md()}" if with_ads else ""
    # With ads, the ads section already says this (same as legal.py).
    calc_part = "" if with_ads else ("- The calculators on these pages work entirely in your browser: the dates, times and "
                                     "cities you enter there aren't sent anywhere.\n")
    return f"""Last updated: {updated}.

In short: your birth details are needed only to calculate your chart. The server doesn't save them to disk, your
charts live in your browser — and only you decide when to delete them.

**Who runs the site**

{OPERATOR}. If you have questions about your data, write to {CONTACT_EMAIL}.

**What you enter**

- Your date, time and place of birth (or coordinates). A name is optional — you can leave it as "No name".
- For compatibility, the same details for another person.
- Your site settings and "Favorites".

The site never asks for an account, a password, an email address or a phone number.

**What happens to this data**

- To calculate a chart, transits or a solar return, your details go to the server for a moment. It does all the
  work in memory and doesn't write anything to disk. After you close the tab, the server remembers it for a few more
  minutes (in case the connection dropped by accident), then erases everything.
- To keep the site fast, the server holds the last few transit, solar return and year calculations in memory —
  without names, only the moment and place of birth. New calculations push out old ones, and a server restart clears
  the memory completely.
- A PDF or a chart image is created on the server as a temporary file and deleted as soon as it has been sent to you.
- Your charts, calculations, "Favorites" and settings are kept in your browser (localStorage) on this device. They
  aren't visible on other devices or in other browsers.
{calc_part}- {no_third}

**Technical logs**

{HOSTING[0].upper() + HOSTING[1:]} may automatically record technical details of requests (IP address, time, browser
type) to protect the site from attacks and track down the causes of errors. Your birth details aren't in these logs.

**What the site remembers in your browser**

When you build a chart, run a calculation, change a setting or add something to "Favorites", your browser remembers
it, so everything is there next time. {only_this} The site also works in private browsing mode — it simply forgets
everything when you close the tab.

**How to delete your data**

- One chart or all of them at once — in Settings ("Saved charts", "Saved calculations").
- Absolutely everything — clear this site's data in your browser settings.

There's nothing to delete on the server: your data isn't there.{stats_part}{ads_part}

**Your data is in your hands**

Everything you enter is stored only in your browser, so you can view, change or delete your charts right on the
site. You don't have to give a name, or you can make one up — it has no effect on the calculation. If anything is
unclear or you'd like to ask about something, write to {CONTACT_EMAIL}.

**Age**

The site is intended for people aged {MIN_AGE} and over.

**If anything changes**

If the site ever starts handling data differently (for example, if payments or accounts appear), we'll update this
page and the date at the top before the changes take effect.
"""


def terms_md():
    paid = (" Its running costs are covered by ads on the calculator, calendar and library pages."
            if ads.enabled() else "")
    return f"""Last updated: {UPDATED}.

**What this site is**

{brand.BRAND_NAME} calculates astrological positions from a date, time and place of birth and describes them in
original texts in the spirit of psychological astrology. It's a place to take a closer look at yourself and reflect a
little.

**How to approach it**

Astrology is not a science, and these readings aren't a forecast of your fate — they're an invitation to pause and
look at yourself more closely. Take what resonates and feel free to set the rest aside. Decisions about your health,
money, work or relationships are still yours, and for difficult questions it's better to lean on a professional. And
if things are hard right now, don't face it alone: talk to someone close to you or to a therapist.

**Accuracy**

Planet and house positions are calculated by the Kerykeion library, based on the Swiss Ephemeris — the same one
astrologers use all over the world. The result depends most on the time of birth: a few minutes can change the
Ascendant and the houses, so if your time is approximate, hold those parts more lightly. We check the library's
calculations carefully, but occasional inaccuracies are still possible — if something looks odd, let us know.

**Other people's data**

You can look up the chart of someone close to you, for compatibility or out of curiosity. It's best if they don't
mind; if you're not sure, you can make up a name or leave it out — the calculation only needs a date, time and place
of birth. This data stays only in your browser either way.

**Cost**

The site is free: every section is open to everyone.{paid} If paid sections ever appear, we'll say what's in them and
how much they cost.

**Open source**

The site's code and texts are open to everyone under the GNU AGPL-3.0 license: you can study, use and modify them on
the terms of that license.

**Being honest about limits**

The site is provided "as is". We build it with love and work to keep it running well, but sometimes something may
break or the site may be briefly unavailable. The readings are only food for thought, so the decisions you make
remain yours, and we can't take responsibility for them (to the extent the law allows).

**Governing law**

The site is operated from Ukraine, so these terms are governed by the laws of Ukraine.

{contact_md()}
"""
