"""Назва сайту, логотип, фіксована шапка й рамка навколо вмісту (лише оформлення).

Назву й підзаголовок змінювати тут — вони підставляються в шапку, заголовок вкладки браузера й привітання.
BRAND_NAME — єдина назва сервісу і для застосунку, і для сторінок сайту (texts_seo.SITE_NAME, seo_site.py):
змінили — перезібрати сторінки (python seo_site.py). Назву обрано 17.12.2026 — «NatalNights» (латиницею, разом, з s у кінці). У текстах назва стоїть лише в називному відмінку, у лапках або в заголовку — відмінювати її не доведеться.
"""
import base64
import html

from site_theme import var

BRAND_NAME = "NatalNights"
BRAND_TAGLINE = "тлумачення карти народження"
HERO_TITLE = "Карта неба в мить вашого народження"

# Логотип «приладу» (як у макеті «Обсерваторія»): коло, поділка вгорі й точка в центрі.
# Колір — акцент теми: бурштин у темній, теракота у світлій.
LOGO_COLORS = {"light": "#9a4a1c", "dark": "#f0b955"}
LOGO_SVG = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">
<circle cx="32" cy="32" r="27" fill="none" stroke="{c}" stroke-width="3"/>
<circle cx="32" cy="32" r="19" fill="none" stroke="{c}" stroke-width="1.2" stroke-opacity=".55" stroke-dasharray="2 5"/>
<line x1="32" y1="5" x2="32" y2="17" stroke="{c}" stroke-width="3" stroke-linecap="round"/>
<circle cx="32" cy="32" r="5.5" fill="{c}"/>
</svg>"""


def logo_img(size=34, theme="light"):
    svg = LOGO_SVG.replace("{c}", LOGO_COLORS.get(theme, LOGO_COLORS["light"]))
    data = base64.b64encode(svg.encode("utf-8")).decode("ascii")
    return (f'<img class="nc-logo" src="data:image/svg+xml;base64,{data}" width="{size}" height="{size}" '
            f'alt="{html.escape(BRAND_NAME)}">')


HOME_HINT = "На головну сторінку"
HOME_BUTTON = "На головну"       # прихована кнопка; натискає її HOME_SCRIPT


def brand_html(theme="light"):
    """Ліва частина шапки: логотип, назва й підзаголовок. Клік (і Enter) — головна сторінка (HOME_SCRIPT)."""
    return (f'<div class="nc-brand" data-nc-home role="link" tabindex="0" title="{html.escape(HOME_HINT)}" '
            f'aria-label="{html.escape(BRAND_NAME)} — {html.escape(HOME_HINT.lower())}">{logo_img(theme=theme)}'
            f'<div class="nc-brand-text">'
            f'<div class="nc-brand-name">{html.escape(BRAND_NAME)}</div>'
            f'<div class="nc-brand-tagline">{html.escape(BRAND_TAGLINE)}</div></div></div>')


MONO = "'IBM Plex Mono', ui-monospace, Consolas, monospace"

HEADER_CSS = f"""<style>
/* Стандартна смуга Streamlit угорі — прозора й не перехоплює кліків (лишається лише стрілка » «Неба сьогодні») */
header[data-testid="stHeader"] {{ background: transparent !important; pointer-events: none; }}
header[data-testid="stHeader"] * {{ pointer-events: auto; }}
/* панель інструментів Streamlit праворуч лежить поверх нашої шапки — кліки мають проходити до перемикачів */
header[data-testid="stHeader"] [data-testid="stToolbar"],
header[data-testid="stHeader"] [data-testid="stToolbar"] * {{ pointer-events: none !important; }}
/* …але стрілка » (відкрити бічну панель «Небо сьогодні») має натискатися */
header[data-testid="stHeader"] [data-testid="stToolbar"] [data-testid="stExpandSidebarButton"],
header[data-testid="stHeader"] [data-testid="stToolbar"] [data-testid="stExpandSidebarButton"] *,
header[data-testid="stHeader"] [data-testid="stSidebarCollapsedControl"],
header[data-testid="stHeader"] [data-testid="stSidebarCollapsedControl"] * {{ pointer-events: auto !important; }}
/* Фіксована шапка «приладу»: суцільна смуга з тонкою лінією знизу */
.st-key-nc_topbar {{ position: fixed !important; top: 0; left: 0; right: 0; height: 3.5rem; z-index: 999989;
  padding: 0 1.4rem 0 3.8rem; align-items: center; flex-wrap: nowrap;
  background: {var("bar")}; backdrop-filter: blur(10px); -webkit-backdrop-filter: blur(10px);
  border-bottom: 1px solid {var("line")}; }}
/* порожні місця шапки пропускають клік (зліва під нею — стрілка » бічного меню) */
.st-key-nc_topbar {{ pointer-events: none; }}
.st-key-nc_topbar > * {{ pointer-events: auto; }}
.nc-brand {{ display: flex; align-items: center; gap: .65rem; min-width: 0; cursor: pointer;
  margin: -.35rem -.6rem; padding: .35rem .6rem; border-radius: 12px; transition: background .2s; }}
.nc-brand:hover {{ background: color-mix(in srgb, {var("accent")} 9%, transparent); }}
.nc-brand:focus-visible {{ outline: 2px solid {var("accent")}; outline-offset: 2px; }}
/* прихована кнопка «На головну» — її натискає клік на назву сайту */
.st-key-nc_home, [data-testid="stLayoutWrapper"]:has(> .st-key-nc_home) {{ display: none !important; }}
.nc-logo {{ flex: 0 0 auto; }}
.nc-brand-text {{ min-width: 0; line-height: 1.2; }}
.nc-brand-name {{ font-family: {MONO}; font-weight: 500; font-size: .95rem; letter-spacing: .16em;
  text-transform: uppercase; color: {var("ink")}; white-space: nowrap; }}
.nc-brand-tagline {{ font-family: {MONO}; font-size: .68rem; color: {var("muted")}; letter-spacing: .1em;
  text-transform: uppercase; white-space: nowrap; }}
/* Вміст сторінки — без декоративної рамки: рівне поле, як у макеті */
[data-testid="stMainBlockContainer"] {{ max-width: 1320px; margin: 4.1rem auto 2rem !important;
  padding: 1.2rem 2rem 2.4rem !important; position: relative; }}
/* невидимі службові елементи (скрипти, місце шапки в потоці) не залишають порожніх проміжків угорі */
[data-testid="stElementContainer"]:has(> [data-testid="stHtml"] > script:only-child) {{ display: none; }}
[data-testid="stLayoutWrapper"]:has(> .st-key-nc_topbar) {{ margin-bottom: -1rem; }}
/* Бічна панель «Небо сьогодні» не закриває назву сайту (01.12.2026): шапка починається там, де закінчується панель
   (--nc-side ставить SIDE_SCRIPT, бо ширину панелі можна змінити мишкою). */
.st-key-nc_topbar {{ left: var(--nc-side, 0px) !important; right: 0; width: auto !important;
  container: nc-top / inline-size; }}
.nc-side-open .st-key-nc_topbar {{ padding-left: 1.4rem; }}
/* праворуч у шапці — лише кнопка «☰ Меню» (site_menu); місця мало — зменшується назва, але не ховається */
@container nc-top (max-width: 540px) {{
  .nc-brand-tagline {{ font-size: .54rem; letter-spacing: .02em; text-transform: none; white-space: normal;
    line-height: 1.15; }}
  .nc-brand-name {{ font-size: .76rem; letter-spacing: .05em; }}
  .nc-logo {{ width: 26px; height: 26px; }}
}}
/* телефон і вузький планшет: панель лягає поверх сторінки, тож відкривається під шапкою. Саме 767.98: на 768 px
   Streamlit ще зсуває вміст, а не накриває його (інакше над панеллю лишався б порожній куток) */
@media (max-width: 767.98px) {{
  [data-testid="stSidebar"] {{ top: 3.5rem !important; height: calc(100% - 3.5rem) !important;
    clip-path: inset(0 -2rem 0 0); }}      /* тінь панелі — лише праворуч, а не на шапку */
}}
@media (max-width: 640px) {{
  [data-testid="stSidebar"] {{ top: 3.3rem !important; height: calc(100% - 3.3rem) !important; }}
  .st-key-nc_topbar {{ height: 3.3rem; padding: 0 .6rem 0 3.1rem; }}
  .nc-brand-tagline {{ font-size: .54rem; letter-spacing: .02em; text-transform: none; white-space: normal; line-height: 1.15; }}
  .nc-brand-name {{ font-size: .76rem; letter-spacing: .05em; }}
  .nc-logo {{ width: 26px; height: 26px; }}
  .nc-brand-name {{ max-width: 42vw; overflow: hidden; text-overflow: ellipsis; }}
  [data-testid="stMainBlockContainer"] {{ margin: 3.8rem 0 1.2rem !important; padding: .8rem .8rem 1.6rem !important; }}
}}
/* вузький телефон (регрешн 17.12.2026): текст назви не стискається вужче за саму назву — інакше підзаголовок
   ламався по літері в рядок; назва трохи дрібніша, щоб уміститися повністю (кнопки праворуч — site_menu.CSS) */
@media (max-width: 480px) {{
  .nc-brand {{ gap: .4rem; }}
  .nc-brand-text {{ min-width: 4.9rem; }}
  .nc-brand-name {{ font-size: .7rem; letter-spacing: .02em; max-width: none; }}
  .nc-logo {{ width: 24px; height: 24px; }}
  /* підзаголовок читабельний (18.12.2026): було .54rem ≈ 8,6 px */
  .nc-brand-tagline {{ font-size: .66rem; line-height: 1.15; letter-spacing: 0; }}
}}
</style>"""

# Лівий край шапки = лівий край вмісту сторінки: Streamlit зсуває вміст, коли панель відкривають, закривають чи
# розтягують. На телефоні вміст не зсувається (панель поверх нього), тож відступ там 0.
# Ще — ширина самого вмісту (02.12.2026): nc-narrow (до 970 px: вужче обрізається дата у стартовій формі) — панель із кроками над текстом, nc-tight
# (до 640 px) — поля одне під одним (стилі — кінець cards.ROUTE_CSS). Обидва класи не змінюють ширину stMain,
# тож вигляд не «блимає» на межі.
NARROW, TIGHT = 970, 640
SIDE_SCRIPT = """<script>
(function () {
  if (window.__ncSide) return; window.__ncSide = true;
  var root = document.documentElement, seen = null, watch = new ResizeObserver(place);
  function place() {
    if (!seen) return;
    var box = seen.getBoundingClientRect(), left = Math.max(0, Math.round(box.left));
    root.style.setProperty('--nc-side', left + 'px');
    root.classList.toggle('nc-side-open', left !== 0);
    root.classList.toggle('nc-narrow', NARROW >= box.width);
    root.classList.toggle('nc-tight', TIGHT >= box.width);
  }
  function attach() {
    var main = document.querySelector('[data-testid="stMain"]');
    if (main && main !== seen) { watch.disconnect(); seen = main; watch.observe(main); }
    place();
  }
  attach(); setInterval(attach, 700);
  window.addEventListener('resize', place);
})();
</script>""".replace("NARROW", str(NARROW)).replace("TIGHT", str(TIGHT))


# Клік на назву сайту чи навколо неї (логотип, підзаголовок) — головна сторінка: скрипт натискає приховану кнопку
# go_home. Без HTML-тегів у тексті скрипту (інакше Streamlit його не запустить).
HOME_SCRIPT = """<script>
(function () {
  if (window.__ncHome) return; window.__ncHome = true;
  function home() {
    var b = document.querySelector('.st-key-home_link button');
    if (b) b.click();
    if (window.ncMenuClose) window.ncMenuClose();
    try { window.scrollTo({top: 0}); } catch (e) {}
  }
  document.addEventListener('click', function (e) {
    if (e.target && e.target.closest && e.target.closest('[data-nc-home]')) { e.preventDefault(); home(); }
  });
  document.addEventListener('keydown', function (e) {
    if ((e.key === 'Enter' || e.key === ' ') && e.target && e.target.closest && e.target.closest('[data-nc-home]')) {
      e.preventDefault(); home();
    }
  });
})();
</script>"""
