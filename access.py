"""Рівні доступу (етап 2): безкоштовна версія й повний звіт.

Безкоштовно (рішення користувачки 24.11.2026): карта народження з таблицями й **усе тлумачення** карти.
Транзити — тизер: коло, графіки року й плитки підсумку відкриті; у розділах видно, що відбувається й коли
(назва аспекту, дати, дім), а що це означає й що робити — лише перший аспект розділу «Небо на обрану дату»
як зразок; решта тлумачень — у повному звіті. Соляр і сумісність — лише в повному звіті.

Важливо: закритого тексту в безкоштовній версії немає взагалі (ні в HTML сторінки, ні в PDF), а не просто
сховано стилями — інакше його легко побачити.
"""
import emphasis
import texts_access as T

FREE, FULL = "free", "full"
TRANSIT_SAMPLES = 1          # скільки тлумачень «Неба на обрану дату» відкрито як зразок
PAID_TABS = ("solar", "synastry")
# Що лишається в тизері. Саме перелік дозволеного: нове поле пункту (як «steps» 29.11.2026) типово закрите.
TEASER_KEYS = ("title", "planet", "point", "aspect", "nature", "orb", "house", "period", "key")


def free_reading(reading):
    """Тлумачення для безкоштовної версії: позначка free — для кінця PDF. Відкрите все, крім тлумачень квінтилів і
    напівсекстилів (рішення користувачки 02.12.2026): лишаються їхні назви з орбісом, без тексту й порад."""
    sections = [{**s, "minor": locked_minor(s["minor"])} if s.get("minor") else s for s in reading["sections"]]
    return {**reading, "sections": sections, "free": True}


def locked_minor(minor):
    """Підрозділ мінорних аспектів у безкоштовній версії: назви аспектів і картка замка; тексту немає в HTML і PDF."""
    if not minor["items"]:
        return minor                             # «аспектів немає» — це не тлумачення, пояснення лишається
    items = [{"title": i["title"], "text": ""} for i in minor["items"]]
    return {"title": minor["title"], "intro": T.MINOR_TEASER, "items": items,
            "locked_more": T.LOCK_MINOR.format(n=T.meanings_word(len(items)))}


def first_sentence(text):
    return emphasis.sentences(text)[0].strip()


def teaser_item(item):
    """Що відбувається й коли — без тлумачення: назва, дати й орбіс (position) або перше речення-факт."""
    out = {k: v for k, v in item.items() if k in TEASER_KEYS}
    if item.get("fact_in_title"):          # «Марс у Діві — ваш 10-й дім»: факт уже в заголовку, далі — тлумачення
        out["text"] = ""
    else:
        out["text"] = item.get("position") or first_sentence(item["text"])
    return out


def free_transits(tr):
    """Транзити для безкоштовної версії (новий словник; повний результат не змінюється)."""
    if tr is None:
        return None
    sections = []
    for n, sec in enumerate(tr["sections"]):
        keep = TRANSIT_SAMPLES if n == 0 else 0
        items = sec["items"][:keep] + [teaser_item(i) for i in sec["items"][keep:]]
        hidden = len(sec["items"]) - keep
        out = {**sec, "items": items}
        if hidden:
            out["locked_more"] = T.LOCK_TRANSITS_MORE.format(n=T.meanings_word(hidden))
        sections.append(out)
    return {**tr, "sections": sections, "free": True}


def for_level(reading, level):
    return free_reading(reading) if level == FREE else reading


def transits_for_level(tr, level):
    return free_transits(tr) if level == FREE else tr


# «Рік по місяцях» (06.12.2026): безкоштовно — по місяцях лише дати й назви подій, поточний місяць повністю як зразок
# (його складено без речень про соляр: соляр у безкоштовній версії закритий). Перелік дозволених полів місяця:
YEAR_MONTH_KEYS = ("title", "events", "start", "end", "past", "now", "key", "headline")
YEAR_KEYS = ("title", "period_text", "place", "date", "start", "end")


def free_year(yr):
    if yr is None:
        return None
    import texts_year as TY
    if yr.get("en"):                                  # англійською (22.12.2026) — англійські тексти замка
        import texts_year_en as TY
    elif yr.get("lang") == "es":                      # іспанською (28.12.2026) — іспанські
        import texts_year_es as TY
    elif yr.get("lang") == "fr":                      # французькою (02.01.2027)
        import texts_year_fr as TY
    out = {k: v for k, v in yr.items() if k in YEAR_KEYS}
    if yr.get("en"):
        out["en"] = True              # позначка мови лише в англійського й іспанського огляду
    if yr.get("lang"):
        out["lang"] = yr["lang"]
    out.update({"free": True, "intro": TY.INTRO, "lock": TY.LOCK, "sample": yr["sample"],
                "months": [{k: v for k, v in m.items() if k in YEAR_MONTH_KEYS} for m in yr["months"]]})
    return out


def year_for_level(yr, level):
    return free_year(yr) if level == FREE else yr
