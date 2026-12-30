"""«Hoy para ti» іспанською (етап 4, частина 9, 27.12.2026): дзеркало en_today (а той — today_card).

Ті самі дані й той самий вибір текстів (найточніший транзит Марса…Плутона дня, дім або знак Місяця неба, ретроградні
Меркурій, Венера й Марс); іспанські лише слова (texts_today_es). Посилання на «Tu mes» — коли цей крок перекладуть
(етап 5); доти card_html його не показує.
"""
import datetime as dt
import html

import chart_base as cb
import es_base as EB
import sky_today as sk
import texts_base_es as TB
import texts_library_es as L
import texts_today_es as T
import today_card as UK
import transits as tr

MONTHS = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre",
          "noviembre", "diciembre"]


def title_of(planet, point, aspect):
    return f"{EB.short(planet)} → {EB.short(point)}: {TB.ASPECT_NAME[aspect]}"


def build(natal, day=None):
    """The same shape as today_card.build."""
    day = day or dt.date.today()
    found = tr.today_aspects(natal, tr.sky_on(natal, day))
    why = []
    if found:
        best = min(found, key=lambda a: abs(a.orbit))
        main = T.MAIN[best.p2_name][UK.tone(best.p1_name, best.aspect)]
        why.append(T.WHY_MAIN.format(title=title_of(best.p1_name, best.p2_name, best.aspect),
                                     orb=EB.deg(abs(best.orbit))))
    else:
        main = T.QUIET
        why.append(T.WHY_QUIET)
    sky = sk.sky(day)
    house = cb.house_of_longitude(natal, sky["moon_lon"])
    if house:
        mood = T.MOOD_HOUSE[house]
        why.append(T.WHY_MOON_HOUSE.format(nth=EB.nth(house), sign=L.SIGN_LOC[sky["moon"]]))
    else:
        mood = T.MOOD_SIGN[sky["moon"]]
        why.append(T.WHY_MOON_SIGN.format(sign=L.SIGN_LOC[sky["moon"]]))
    retro = [p for p in UK.PERSONAL_RETRO if sk.retro_now(day, p.lower())]
    pace = " ".join(T.PACE[p] for p in retro) if retro else T.PACE_NONE
    every = [EB.short(p.capitalize()) for p in sk.PLANETS if sk.retro_now(day, p)]
    if every:
        why.append(T.WHY_RETRO.format(names=", ".join(every)))
    if not retro:
        why.append(T.WHY_RETRO_NONE)
    return {"day": day, "main": main, "mood": mood, "pace": pace, "why": why}


def card_html(data, month_step=None):
    """The card: three rows, the link to «Tu mes» (month_step — the step's Spanish title; None — no link yet) and
    «¿Por qué?»."""
    import cards
    d = data["day"]
    text, tip = data["main"]
    rows = [(T.MAIN_LABEL, f"{html.escape(text)} <b>{html.escape(tip)}</b>"),
            (T.MOOD_LABEL, html.escape(data["mood"])),
            (T.PACE_LABEL, html.escape(data["pace"]))]
    body = "".join(f'<div class="nc-today-row"><span class="nc-today-label">{html.escape(label)}</span>'
                   f'<p>{value}</p></div>' for label, value in rows)
    more = ("" if month_step is None else '<p class="nc-today-more">' + cards.links_html(
        html.escape(T.MORE, quote=False), [{"text": T.MORE_LINK, "step": month_step, "key": None}]) + "</p>")
    return (f'<section class="nc-today"><h3 class="nc-today-title">☀︎ {html.escape(T.TITLE)} '
            f'<span>· {d.day} de {MONTHS[d.month - 1]}</span></h3>{body}{more}{cards.why_html(data["why"])}</section>')
