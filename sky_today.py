"""«Небо сьогодні» — бічна панель (25.11.2026, замість словника; словник — кнопкою в шапці).

Усі положення рахує бібліотека (Kerykeion): Сонце й Місяць на полудень UTC обраного дня, ретроградність планет.
Тут лише проста різниця довгот Місяця й Сонця для фази (8 фаз по 45°, як у «Основі карти») і дім вашої карти
за куспідами бібліотеки. Короткі пояснення — авторські тексти, не прогноз подій.
"""
import datetime as dt
import re
from functools import lru_cache

from kerykeion import AstrologicalSubjectFactory

import natal_core as nc
import sky_panel
from interpret import SIGN_LOC
from texts_figures import HOUSE_TOPIC
from texts_transits import MONTHS_GEN

PHASES = ["Молодик", "Молодий серп", "Перша чверть", "Місяць росте", "Повня", "Місяць спадає",
          "Остання чверть", "Старий Місяць"]
PHASE_ICON = ["🌑", "🌒", "🌓", "🌔", "🌕", "🌖", "🌗", "🌘"]
# Настрій фази — як пора місячного циклу (авторські тексти)
PHASE_MOOD = [
    "Час тихих намірів: добре задумати нове, ще не поспішаючи його показувати.",
    "Задумане пробивається назовні. Корисно зробити перший маленький крок.",
    "Час рішень і дії: перешкоди підказують, що варто підлаштувати.",
    "Справа набирає сили. Добре вдосконалювати й доводити до ладу.",
    "Усе на виду: результати, почуття, стосунки. Час помітити, що вийшло.",
    "Час ділитися: досвідом, зробленим, вдячністю.",
    "Час переглянути: що лишити, а що відпустити.",
    "Час відпочинку й підсумків перед новим циклом.",
]
# Місяць у знаку — тон дня (авторські тексти, коротко)
MOON_MOOD = {
    "Ari": "більше запалу й нетерпіння; добре починати.",
    "Tau": "хочеться спокою, смачного й надійного.",
    "Gem": "думки й розмови біжать швидше; цікаво все нове.",
    "Can": "тягне додому й до своїх; почуття тонші.",
    "Leo": "хочеться тепла, гри й уваги.",
    "Vir": "добре наводити лад і дбати про дрібниці.",
    "Lib": "важливі гармонія, краса й домовленості.",
    "Sco": "почуття глибші; тягне до правди й усамітнення.",
    "Sag": "хочеться простору, сенсу й мандрів.",
    "Cap": "добре планувати й робити серйозні справи.",
    "Aqu": "тягне до друзів, ідей і незвичного.",
    "Pis": "більше мрійливості й чутливості; добре для творчості й відпочинку.",
}
PLANETS = ["mercury", "venus", "mars", "jupiter", "saturn", "uranus", "neptune", "pluto"]


@lru_cache(maxsize=8)
def sky(day):
    """Положення на полудень UTC: знак Сонця й Місяця, фаза. Ретроградні планети — за точними розворотами
    бібліотеки (retro_now, з 07.12.2026; раніше — прапорець на полудень UTC), як у «Календарі ретроградності»."""
    subject = AstrologicalSubjectFactory.from_birth_data(
        name="Сьогодні", year=day.year, month=day.month, day=day.day, hour=12, minute=0, lat=0.0, lng=0.0,
        tz_str="Etc/UTC", city="UTC", nation="XX", online=False)
    angle = (subject.moon.abs_pos - subject.sun.abs_pos) % 360
    index = int(angle // 45)
    retro = [nc.PLANET_UK[getattr(subject, p).name] for p in PLANETS if retro_now(day, p)]
    return {"day": day, "sun": subject.sun.sign, "moon": subject.moon.sign, "moon_lon": subject.moon.abs_pos,
            "sun_lon": subject.sun.abs_pos,
            "phase": index, "retro": retro}


def panel_markdown(day=None, natal=None, show_date=True):
    """Текст бічної панелі. natal — карта народження (якщо вже побудована): дім, яким іде Місяць.
    show_date=False — без дати (у панелі її вже показує арка)."""
    import chart_base
    day = day or dt.date.today()
    s = sky(day)
    lines = [f"**{day.strftime('%d.%m.%Y')}**"] if show_date else []
    lines += [f"{PHASE_ICON[s['phase']]} **{PHASES[s['phase']]}.** {PHASE_MOOD[s['phase']]}",
             f"☽︎ **Місяць {SIGN_LOC[s['moon']]}:** {MOON_MOOD[s['moon']]}"]
    if natal is not None:
        house = chart_base.house_of_longitude(natal, s["moon_lon"])
        if house:                       # без часу народження домів немає (notime.py)
            lines.append(f"У вашій карті Місяць сьогодні проходить **{house}-й дім**: {HOUSE_TOPIC[house]}.")
    lines.append(f"☉︎ **Сонце {SIGN_LOC[s['sun']]}.**")
    if s["retro"]:
        lines.append("℞ **Ретроградні:** " + ", ".join(s["retro"]) + ". Їхні теми корисно переглядати й "
                     "доводити до ладу, а не починати з нуля.")
    else:
        lines.append("℞ Ретроградних планет сьогодні немає.")
    return "\n\n".join(lines)


# --- календарі на рік уперед, «Ваш день», думка дня (25.11.2026) ------------------------------------------
# Небо на кожен день (полудень UTC) рахує бібліотека: EphemerisDataFactory. Моменти фаз між двома сусідніми
# днями оцінюються лінійно (проста різниця готових довгот), тому дата — з точністю до доби.

CAL_POINTS = ["Sun", "Moon", "Mercury", "Venus", "Mars", "Jupiter", "Saturn"]
MOON_EVENTS = [(0, "🌑", "Молодик"), (90, "🌓", "Перша чверть"), (180, "🌕", "Повня"), (270, "🌗", "Остання чверть")]
RETRO_PLANETS = ["mercury", "venus", "mars", "jupiter", "saturn"]
RETRO_THEME = {
    "mercury": "переглядати домовленості, листи й плани",
    "venus": "переглядати стосунки, смаки й цінності",
    "mars": "переглядати сили, наміри й те, за що ви боретеся",
    "jupiter": "переглядати віру, навчання й плани розвитку",
    "saturn": "переглядати обов'язки, межі й довгі справи",
}
PLANET_GEN = {"mercury": "Меркурія", "venus": "Венери", "mars": "Марса", "jupiter": "Юпітера", "saturn": "Сатурна"}


@lru_cache(maxsize=4)
def _year(day):
    """Небо на полудень UTC кожного дня від day на рік уперед (366 знімків, ≈0,4 с)."""
    import logging
    from kerykeion.ephemeris_data.factory import EphemerisDataFactory
    start = dt.datetime(day.year, day.month, day.day, 12, 0)
    logging.disable(logging.WARNING)
    try:
        return EphemerisDataFactory(start, start + dt.timedelta(days=365), step_type="days", step=1, lat=0.0,
                                    lng=0.0, tz_str="Etc/UTC", active_points=CAL_POINTS, max_days=None,
                                    ).get_ephemeris_data_as_astrological_subjects()
    finally:
        logging.disable(logging.NOTSET)


def moon_calendar(day=None, natal=None, count=4, horizon=45):
    """Найближчі молодики, чверті й повні: дата, знак Місяця, дім вашої карти (якщо карта є)."""
    import chart_base
    day = day or dt.date.today()
    year = _year(day)[:horizon + 1]
    out = []
    for i in range(len(year) - 1):
        a, b = year[i], year[i + 1]
        ang_a = (a.moon.abs_pos - a.sun.abs_pos) % 360
        ang_b = (b.moon.abs_pos - b.sun.abs_pos) % 360
        for target, icon, name in MOON_EVENTS:
            x, y = (ang_a - target) % 360, (ang_b - target) % 360
            if x > 300 and y < 60:                      # кут перейшов через ціль між двома полуднями
                frac = (360 - x) / ((y + 360 - x) or 1)
                lon = (a.moon.abs_pos + frac * ((b.moon.abs_pos - a.moon.abs_pos) % 360)) % 360
                when = day + dt.timedelta(days=i) + dt.timedelta(hours=12 + 24 * frac)
                event = {"date": when, "icon": icon,
                         "name": name, "lon": lon, "sign": list(nc.SIGNS_UK)[int(lon // 30)]}
                if natal is not None:
                    event["house"] = chart_base.house_of_longitude(natal, lon)
                out.append(event)
    out.sort(key=lambda e: e["date"])
    return out[:count]


RETRO_LOOKBACK = 400        # днів назад: останній розворот до сьогодні (найдовший прямий рух — Сатурна, ≈ 8 місяців)


@lru_cache(maxsize=4)
def _stations(day):
    """Точні розвороти Меркурія…Плутона з бібліотеки (RetrogradeStationFactory, як у «Році по місяцях»):
    [(день за часом комп'ютера, планета, 'SR'|'SD')] від day − RETRO_LOOKBACK до day + 365 (07.12.2026)."""
    import logging
    import transits as tr
    from kerykeion.retrograde_stations.factory import RetrogradeStationFactory
    first = dt.datetime(day.year, day.month, day.day) - dt.timedelta(days=RETRO_LOOKBACK)
    last = dt.datetime(day.year, day.month, day.day) + dt.timedelta(days=367)
    logging.disable(logging.WARNING)
    try:
        found = RetrogradeStationFactory.from_iso_range(first.isoformat(), last.isoformat()).stations
    finally:
        logging.disable(logging.NOTSET)
    out = []
    for s in found:
        moment = dt.datetime.fromisoformat(s.iso_utc.replace("Z", "+00:00"))
        out.append((tr._local_day(moment), s.planet.lower(), s.station_type))
    return sorted(out)


def retro_now(day, planet):
    """Чи планета ретроградна в день day: останній точний розворот до цього дня включно — SR (розворот сьогодні
    вже враховано). Той самий розрахунок для картки «Небо сьогодні» й «Календаря ретроградності»."""
    past = [kind for d, p, kind in _stations(day) if p == planet and d <= day]
    return bool(past) and past[-1] == "SR"


def retro_calendar(day=None):
    """Для Меркурія…Сатурна: ретроградний зараз (до якої дати) або коли розвернеться в найближчий рік.
    День розвороту — за точним моментом бібліотеки (раніше — зміна прапорця retrograde на полудень UTC);
    розворот сьогодні вже враховано в «зараз»."""
    day = day or dt.date.today()
    horizon = day + dt.timedelta(days=365)
    stations = _stations(day)
    rows = []
    for p in RETRO_PLANETS:
        own = [(d, kind) for d, planet, kind in stations if planet == p]
        now = retro_now(day, p)
        changes = [d for d, _ in own if day < d <= horizon]
        name = nc.PLANET_UK[p.capitalize()]
        when = lambda d: d.strftime("%d.%m.%Y")      # noqa: E731
        if now:
            text = f"ретроградний зараз, прямий рух — {when(changes[0])}" if changes else                 "ретроградний увесь найближчий рік"
        elif changes:
            end = f" до {when(changes[1])}" if len(changes) > 1 else ""
            text = f"ретроградний з {when(changes[0])}{end}"
        else:
            text = "без ретроградності найближчий рік"
        rows.append({"planet": p, "name": name, "now": now, "text": text, "days": changes})
    return rows


def your_day(natal, day=None, en=False):
    """Найточніший сьогодні аспект повільної планети неба (Марс…Плутон) до вашої карти — з авторським текстом
    транзиту. Аспекти рахує бібліотека (як у кроці «Ваш рік · транзити»). en — англійські назва й текст
    (en_transits, 22.12.2026), аспект той самий."""
    import transits as tr
    day = day or dt.date.today()
    found = tr.today_aspects(natal, tr.sky_on(natal, day))
    if not found:
        return None
    best = min(found, key=lambda a: abs(a.orbit))
    if en == "es":                     # іспанською (28.12.2026, етап 6) — es_transits, аспект той самий
        import es_transits as et
        return {"title": et.title_of(best.p1_name, best.p2_name, best.aspect), "orb": et.fmt_orb(abs(best.orbit)),
                "text": et.transit_text(best.p1_name, best.p2_name, tr.NATURE[best.aspect])}
    if en == "fr":                     # французькою (02.01.2027, етап 6)
        import fr_transits as et
        return {"title": et.title_of(best.p1_name, best.p2_name, best.aspect), "orb": et.fmt_orb(abs(best.orbit)),
                "text": et.transit_text(best.p1_name, best.p2_name, tr.NATURE[best.aspect])}
    if en:
        import en_transits as et
        return {"title": et.title_of(best.p1_name, best.p2_name, best.aspect), "orb": f"{abs(best.orbit):.1f}",
                "text": et.transit_text(best.p1_name, best.p2_name, tr.NATURE[best.aspect])}
    return {"title": tr.title_of(best.p1_name, best.p2_name, best.aspect), "orb": tr.fmt_orb(abs(best.orbit)),
            "text": tr.transit_text(best.p1_name, best.p2_name, tr.NATURE[best.aspect])}


# Думка дня — авторські рядки (тон: опора й м'яке запрошення до самоспостереження, без запитань і завдань)
THOUGHTS = [
    "Карта неба — не вирок, а мапа: вона показує місцевість, а дорогу обираєте ви.",
    "Кожна планета у вашій карті — частина вас, і жодна не зайва: навіть найважча згодом стає опорою.",
    "Напружений аспект — не поломка, а двигун: саме там збирається сила для росту.",
    "Місяць щомісяця проходить усе коло знаків — і настрої так само мають право змінюватися.",
    "Корисно помічати, що наповнює, а що виснажує: це найточніший щоденний гороскоп.",
    "Ретроградний період — час не для страху, а для повернення до незавершеного.",
    "Сатурн нагадує: те, що будується повільно, стоїть довго.",
    "Юпітер нагадує: щедрість до себе — теж форма мудрості.",
    "Порожній дім у карті не означає порожнечі в житті — там просто тихіше.",
    "Молодик — добрий час для тихих намірів, а повня — щоб помітити, що вже виросло.",
    "Асцендент — двері, через які ви входите у світ; за ними значно більше кімнат.",
    "Стихія, якої мало в карті, — не вада, а місце, куди варто інколи заглядати.",
    "Венера — про те, що ми цінуємо; варто помічати, куди йдуть ваша увага й ніжність.",
    "Марс — не лише гнів, а й чесне «я хочу». Йому корисно давати рух.",
    "Меркурій нагадує: слова мають вагу, і пауза перед ними — теж слово.",
    "Хірон показує рану, яка вміє лікувати інших, коли її бережуть.",
    "Нептун розмиває межі — тож поруч із мрією варто тримати щось тверде.",
    "Уран приносить несподіване, щоб звільнити місце для живого.",
    "Плутон — про глибокі зміни: те, що відпускаєш, звільняє силу.",
    "Сонце не порівнює себе з іншими зорями — воно просто світить.",
    "Транзити — як погода: її не обирають, але можна вдягнутися за сезоном.",
    "Найкраще тлумачення — те, у якому ви впізнаєте себе й відчуваєте опору.",
    "Опозиція в карті — два береги однієї річки; міст між ними будується роками.",
    "Тригон дає легкість, яку варто помічати й не сприймати як належне.",
    "Будь-яка фаза Місяця минає — і будь-який важкий день теж.",
    "Карта народження одна, а прочитань — безліч: з роками ви бачите в ній нове.",
    "Варто дякувати своїм сильним сторонам так само уважно, як працювати над зонами росту.",
    "Небо щодня інше, а ваша карта — постійна точка відліку.",
    "Повільні планети рухаються роками: великі зміни не мусять ставатися за один день.",
    "Астрологія — мова символів, а не наука; її цінність у тому, що вона допомагає помітити.",
    "Відпочинок — теж частина циклу: навіть Сонце щовечора заходить.",
]


def thought_of_day(day=None):
    day = day or dt.date.today()
    return THOUGHTS[day.toordinal() % len(THOUGHTS)]


# --- оформлення для бічної панелі й зірки (markdown / HTML) ----------------------------------------------

def your_day_markdown(natal, day=None, en=False):
    """en: False — українською, True — англійською, "es" — іспанською, "fr" — французькою."""
    if en in ("es", "fr"):
        words = YOUR_DAY_ES if en == "es" else YOUR_DAY_FR
        if natal is None:
            return words["none"]
        found = your_day(natal, day, en)
        if found is None:
            return words["quiet"]
        return f"**{found['title']}** (orbe {found['orb']}°)\n\n{found['text']}"
    if natal is None:
        return (YOUR_DAY_EN["none"] if en else "Побудуйте карту — і тут з'явиться найточніший сьогодні транзит до неї.")
    found = your_day(natal, day, en)
    if found is None:
        return (YOUR_DAY_EN["quiet"] if en else
                "Сьогодні повільні планети неба (Марс…Плутон) не утворюють тісних аспектів до вашої карти — "
                "тихий день без яскравих транзитів.")
    if en:
        return f"**{found['title']}** (orb {found['orb']}°)\n\n{found['text']}"
    return f"**{found['title']}** (орбіс {found['orb']}°)\n\n{found['text']}"


YOUR_DAY_ES = {"none": "Crea tu carta, y aquí aparecerá el tránsito más exacto del día a ella.",
               "quiet": "Hoy los planetas lentos (de Marte a Plutón) no forman aspectos cercanos a tu carta: un día "
                        "tranquilo, sin tránsitos marcados."}
YOUR_DAY_FR = {"none": "Calculez votre thème, et le transit le plus exact du jour apparaîtra ici.",
               "quiet": "Aujourd’hui, les planètes lentes (de Mars à Pluton) ne forment pas d’aspect serré à votre thème : "
                        "une journée calme, sans transit marqué."}
YOUR_DAY_EN = {"none": "Make your chart, and the closest transit of the day to it will appear here.",
               "quiet": "Today the slow planets (Mars to Pluto) form no close aspects to your chart: a quiet day "
                        "without vivid transits."}


def moon_calendar_markdown(day=None, natal=None):
    lines = []
    for e in moon_calendar(day, natal):
        house = f" · ваш {e['house']}-й дім" if e.get("house") else ""
        lines.append(f"{e['icon']} **{e['name']}** — {e['date'].strftime('%d.%m')}, Місяць {SIGN_LOC[e['sign']]}"
                     f"{house}")
    return "\n\n".join(lines)


def retro_calendar_markdown(day=None):
    lines = []
    for r in retro_calendar(day):
        mark = "℞ " if r["now"] else ""
        lines.append(f"{mark}**{r['name']}** — {r['text']}. Час {RETRO_THEME[r['planet']]}.")
    return "\n\n".join(lines)


MOON_NOTE = "Дати — за всесвітнім часом, з точністю до доби."
RETRO_NOTE = "Дні — за часом цього комп'ютера, за точним моментом розвороту, який рахує бібліотека."
SKY_NOTE = ("Положення рахує бібліотека Swiss Ephemeris (полудень за всесвітнім часом). Як небо торкається "
            "вашої карти докладно — у кроці «Ваш рік · транзити».")
SKY_NOTE_LINK = {"text": "«Ваш рік · транзити»", "step": "Ваш рік · транзити", "key": None}   # app.TIME_STEPS


def md_html(text):
    """Мінімальний markdown наших блоків → HTML: абзаци через порожній рядок, рядки абзацу — <br>, **жирне**."""
    import html
    paragraphs = []
    for chunk in text.split("\n\n"):
        chunk = html.escape(chunk.strip())
        chunk = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", chunk).replace("\n", "<br>")   # рядки одного абзацу
        if chunk:
            paragraphs.append(f"<p>{chunk}</p>")
    return "".join(paragraphs)


def hero(day=None):
    """Арка вгорі панелі: Місяць у сьогоднішній фазі, кільце зодіаку, дата (малює sky_panel)."""
    day = day or dt.date.today()
    s = sky(day)
    return sky_panel.hero_html(s, sky_panel.WEEKDAYS[day.weekday()], f"{day.day} {MONTHS_GEN[day.month - 1]}",
                               PHASES[s["phase"]], SIGN_LOC[s["moon"]], SIGN_LOC[s["sun"]])


def moon_teaser(day=None):
    """Підпис картки «Календар Місяця» — найближча подія: «Молодик — 09.12»."""
    event = moon_calendar(day, count=1)[0]
    return f"{event['name']} — {event['date'].strftime('%d.%m')}"


def sidebar_html(blocks, top=""):
    """blocks — (вид, назва, підпис, вміст, примітка); вид задає значок (sky_panel.ICONS). top — арка вгорі.

    Бічне меню: кожен блок — окрема картка-вкладка (<details name="nc-sky">). Атрибут name робить з них
    акордеон: відкриєте іншу — попередня закриється сама. Перша відкрита щоразу, коли малюється панель."""
    import html
    out = []
    for i, (kind, title, sub, body, note) in enumerate(blocks):
        note_html = f'<p class="nc-sky-note">{html.escape(note)}</p>' if note else ""
        out.append(f'<details class="nc-sky-block" name="nc-sky"{" open" if i == 0 else ""}>'
                   f'<summary><span class="nc-sky-ico nc-ico-{kind}"></span><span class="nc-sky-head">'
                   f'{html.escape(title)}<span class="nc-sky-sub">{html.escape(sub)}</span></span></summary>'
                   f'<div class="nc-sky-body nc-sky-{kind}">{body}{note_html}</div></details>')
    return top + '<div class="nc-sky-panel">' + "".join(out) + '<div class="nc-sky-end">✦</div></div>'


def thought_html(day=None, spin=False):
    """Плаваюча зірка вгорі сайту: натиснули — з'являється хмаринка з думкою дня (звичайний <details>, без скриптів).
    spin — один оберт при відкритті сайту (далі, при переходах між сторінками, не крутиться)."""
    import html
    cls = "nc-thought nc-thought-spin" if spin else "nc-thought"
    return (f'<details class="{cls}"><summary title="Думка дня" aria-label="Думка дня">'
            f'<span class="nc-star-wrap"><span class="nc-star-halo"></span>'
            f'<span class="nc-star"><span class="nc-star-glyph">✦</span></span>'
            f'<span class="nc-star-orbit"><i></i><i></i><i></i></span>'
            f'<span class="nc-star-sparks"><i></i><i></i><i></i><i></i></span></span>'
            f'<span class="nc-star-label">думка дня</span></summary>'
            f'<div class="nc-thought-bubble"><b>Думка дня</b><p>{html.escape(thought_of_day(day))}</p></div></details>')
