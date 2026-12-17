"""Теми сайту: світла (папір і теракота) й темна (графіт і бурштин) — «Маршрут + Обсерваторія», 24.11.2026.

Як це працює:
- Кольори віджетів Streamlit (поля, кнопки, таблиці, вкладки) — у .streamlit/config.toml, розділи [theme.light]
  і [theme.dark]. Яку з них показати, Streamlit читає під час завантаження сторінки зі сховища браузера
  (ключ `stActiveTheme-<шлях>-v2`), тож перемикання = запис у це сховище + перезавантаження сторінки.
- Вибір теми зберігається в адресі сторінки (?t=dark), а відкрита карта — коротким ідентифікатором (?c=…),
  тож після перезавантаження та сама карта будується знову (і після F5 теж).
- Власні блоки сайту (картки, плитки, портрет, стихії, сумісність, таймлайн) беруть кольори з CSS-змінних
  `--nc-*`; темна тема лише перевизначає їх (DARK_CSS). У PDF змінних немає — там завжди світлі кольори.
"""
import json

import sky

PARAM = "t"
# Обрана тема в браузері, спільна для застосунку й сторінок калькуляторів (seo_assets/zirnyk.js читає її ж)
SHARED_KEY = "ncTheme"
THEMES = {"light": "☀️ Світла", "dark": "🌙 Темна"}
STREAMLIT_NAME = {"light": "Light", "dark": "Dark"}       # як Streamlit зберігає вибір у браузері
LABEL = "Тема сайту"


def choice(query_params):
    value = query_params.get(PARAM, "light")
    return value if value in THEMES else "light"


def sync_script(theme):
    """Якщо в браузері збережена інша тема Streamlit, ніж обрана, — записуємо обрану й перезавантажуємо сторінку
    з ?t=… в адресі. Захист від нескінченного перезавантаження: якщо щойно (до 15 с тому) вже пробували цю саму
    тему, а вона не застосувалася, — більше не перезавантажуємо."""
    want = json.dumps(STREAMLIT_NAME[theme])
    return CURTAIN_SCRIPT + f"""<script>
(function () {{
  try {{
    var here = new URL(window.location.href), saved = window.localStorage.getItem('{SHARED_KEY}');
    // адреса без ?t= (людина прийшла зі сторінки калькулятора чи з закладки) — тема, яку обрали востаннє
    if (!here.searchParams.get('{PARAM}') && (saved === 'light' || saved === 'dark') && saved !== '{theme}') {{
      here.searchParams.set('{PARAM}', saved); window.location.replace(here.toString()); return;
    }}
    window.localStorage.setItem('{SHARED_KEY}', '{theme}');      // ту саму тему беруть сторінки калькуляторів
    var key = 'stActiveTheme-' + window.location.pathname + '-v2', want = {json.dumps(want)};
    if (window.localStorage.getItem(key) === want) return;
    var last = JSON.parse(window.sessionStorage.getItem('ncThemeTry') || 'null');
    if (last && last.want === want && Date.now() - last.at < 15000) return;
    window.sessionStorage.setItem('ncThemeTry', JSON.stringify({{want: want, at: Date.now()}}));
    window.localStorage.setItem(key, want);
    var url = new URL(window.location.href);
    url.searchParams.set('{PARAM}', '{theme}');
    window.location.replace(url.toString());
  }} catch (e) {{}}
}})();
</script>"""


# --- перемикач теми без «стрибків» (25.11.2026) --------------------------------------------------------------
# Раніше клік ішов на сервер: сторінка спершу перемальовувалась у старій темі Streamlit з новими кольорами блоків,
# потім перезавантажувалась — елементи з'являлися по черзі. Тепер перемикач — звичайні кнопки в браузері:
# клік одразу накриває екран завісою в кольорі нової теми, записує тему й перезавантажує сторінку; після
# завантаження завіса тримається, доки Streamlit не домалює сторінку, і плавно зникає.
PAGE_BG = {"light": "#f3ede2", "dark": "#161b22"}
CURTAIN_KEY = "ncCurtain"
# Маленькі «палітри» для карток вибору теми: тло, картка, акцент, текст
SWATCH = {"light": ["#f3ede2", "#fbf8f2", "#8a3f16", "#2a2420"], "dark": ["#161b22", "#1c222b", "#f0b955", "#dfe3e8"]}


def _curtain_js(color_expr):
    return (f"var c=document.getElementById('nc-curtain');if(!c){{c=document.createElement('div');c.id='nc-curtain';"
            f"c.style.cssText='position:fixed;inset:0;z-index:2147483647;transition:opacity .25s ease;opacity:1;"
            f"display:flex;align-items:center;justify-content:center;font-size:28px;';"
            f"var st=document.createElement('span');st.textContent='\u2726';st.style.opacity='.55';c.appendChild(st);"
            f"document.body.appendChild(c);}}"
            f"c.style.background={color_expr};c.style.color=({color_expr}==='{PAGE_BG['dark']}')?'#f0b955':'#8a3f16';")


CURTAIN_SCRIPT = """<script>
(function () {
  try {
    var target = window.sessionStorage.getItem('%(key)s');
    if (!target || document.getElementById('nc-curtain-watch')) return;
    window.sessionStorage.removeItem('%(key)s');
    var bg = %(bg)s[target] || '%(light)s';
    %(make)s
    var mark = document.createElement('i'); mark.id = 'nc-curtain-watch'; mark.hidden = true; document.body.appendChild(mark);
    var started = Date.now(), quiet = 0, lastChange = Date.now();
    // сторінка «готова», коли Streamlit перестав її змінювати (немає нових елементів ~0,5 с)
    new MutationObserver(function () { lastChange = Date.now(); }).observe(document.body, {childList: true, subtree: true});
    var timer = setInterval(function () {
      var running = document.querySelector('[data-testid="stStatusWidget"] *');
      quiet = running ? 0 : quiet + 1;
      // відкрита карта (?c= в адресі) — чекаємо ліву панель і заголовок кроку
      var wantChart = new URL(window.location.href).searchParams.get('c');
      var ready = !wantChart || (document.querySelector('.st-key-nc_rail') && document.querySelector('.nc-step-title'));
      var still = Date.now() - lastChange > 500;
      if ((quiet >= 4 && ready && still && Date.now() - started > 500) || Date.now() - started > 10000) {
        clearInterval(timer); c.style.opacity = '0';
        setTimeout(function () { c.remove(); mark.remove(); }, 300);
      }
    }, 120);
  } catch (e) {}
})();
</script>""" % {"key": CURTAIN_KEY, "bg": json.dumps(PAGE_BG), "light": PAGE_BG["light"], "make": _curtain_js("bg")}

SWITCH_SCRIPT = """<script>
(function () {
  // клік ловимо на всій сторінці (кнопки Streamlit домальовує вже після запуску скрипту), один раз
  if (window.__ncThemeSwitch) return; window.__ncThemeSwitch = true;
  var bgs = %(bg)s, names = %(names)s;
  document.addEventListener('click', function (ev) {
      var b = ev.target.closest && ev.target.closest('[data-nc-theme]');
      if (!b) return;
      var t = b.getAttribute('data-nc-theme');
      if (b.getAttribute('aria-pressed') === 'true') return;
      try {
        var bg = bgs[t];
        %(make)s
        window.sessionStorage.setItem('%(key)s', t);
        window.sessionStorage.removeItem('ncThemeTry');
        window.localStorage.setItem('%(shared)s', t);
        window.localStorage.setItem('stActiveTheme-' + window.location.pathname + '-v2', JSON.stringify(names[t]));
        var url = new URL(window.location.href); url.searchParams.set('%(param)s', t);
        setTimeout(function () { window.location.replace(url.toString()); }, 30);
      } catch (e) {}
  });
})();
</script>""" % {"bg": json.dumps(PAGE_BG), "names": json.dumps(STREAMLIT_NAME), "make": _curtain_js("bg"),
                 "key": CURTAIN_KEY, "param": PARAM, "shared": SHARED_KEY}


def switch_html(current, big=False):
    """Перемикач теми: у шапці — дві маленькі кнопки; на сторінці налаштувань (big) — картки з палітрою."""
    buttons = []
    for key, label in THEMES.items():
        on = key == current
        bg, card, accent, text = SWATCH[key]
        swatch = (f'<span class="nc-preview" style="background:{bg}" aria-hidden="true">'
                  f'<span class="nc-pv-rail" style="background:{card}"></span>'
                  f'<span class="nc-pv-card" style="background:{card}"><b style="background:{accent}"></b>'
                  f'<u style="background:{text}"></u><u style="background:{text}"></u></span></span>') if big else ""
        icon, word = label.split(" ", 1)
        buttons.append(f'<button type="button" class="nc-theme-btn{" nc-on" if on else ""}" data-nc-theme="{key}" '
                       f'aria-pressed="{"true" if on else "false"}" title="{word} тема">{swatch}'
                       f'<span class="nc-theme-icon">{icon}</span><span class="nc-theme-word">{word}</span></button>')
    cls = "nc-theme-switch nc-theme-big" if big else "nc-theme-switch"
    return f'<div class="{cls}" role="group" aria-label="{LABEL}">{"".join(buttons)}</div>' + SWITCH_SCRIPT


# Змінні кольорів власних блоків («Маршрут + Обсерваторія», 24.11.2026): світла — папір і теракота, темна —
# графіт і бурштин. Світлі значення — і запасні для PDF.
LIGHT_VARS = {
    "accent": "#8a3f16", "ink": "#2a2420", "text": "#3f352c", "muted": "#65584a", "line": "#ddd0bb",
    "card": "#fbf8f2", "soft": "#f1e5d3", "soft2": "#f7f0e5", "soft-line": "#dcc6a6", "image": "#8a3f16",
    "sidebar": "#ebe3d4", "lock-line": "#d2b48c", "lock-bg": "#f8f1e4", "lock-text": "#4a3f35",
    "tip-bg": "#2a2420", "tip-text": "#fbf8f2", "faint": "#8c7d6b", "muted2": "#5a4e42", "line2": "#e4d9c6",
    "cell": "#f8f3ea", "cell-empty": "#faf6ef", "track": "#e2d6c1", "head": "#efe4d2",
    "page": "#f3ede2", "frame": "rgba(138,63,22,.22)", "bar": "rgba(243,237,226,.88)",
    "rail": "#ebe3d4", "drop": "#f8f3fb", "current": "#f8f2e7", "on": "#9a4a1c", "on-text": "#fbf8f2",
}
DARK_VARS = {     # 25.11.2026: світліший графіт і м'якший текст — білий на майже чорному втомлював очі
    "accent": "#f0b955", "ink": "#dfe3e8", "text": "#c8ced6", "muted": "#9ba5b2", "line": "#303845",
    "card": "#1c222b", "soft": "#252c37", "soft2": "#1f252e", "soft-line": "#3d4654", "image": "#f0b955",
    "sidebar": "#12161c", "lock-line": "#5f4f30", "lock-bg": "#20262f", "lock-text": "#c3cad4",
    "tip-bg": "#dfe3e8", "tip-text": "#14181e", "faint": "#737d8b", "muted2": "#b5bdc8", "line2": "#2b333f",
    "cell": "#1f252e", "cell-empty": "#1c222b", "track": "#2b333f", "head": "#252c37",
    "page": "#161b22", "frame": "rgba(240,185,85,.22)", "bar": "rgba(22,27,34,.9)",
    "rail": "#12161c", "drop": "#161d2e", "current": "#262e3b", "on": "#f0b955", "on-text": "#14181e",
}


def css_vars(values):
    return ":root { " + " ".join(f"--nc-{k}: {v};" for k, v in values.items()) + " }"


def var(name):
    """var(--nc-name, світле значення): у PDF (без змінних) лишається світлий колір."""
    return f"var(--nc-{name}, {LIGHT_VARS[name]})"


# «Скло» (11.12.2026, правка користувачки: «фон блоків з текстом ледь помітний, майже прозорий — через нього має
# бути видно фон сайту»): лише на сайті змінні тла блоків стають напівпрозорими, а великі панелі злегка розмивають
# небо під собою (текст не губиться на зорях). У PDF змінних немає — там лишаються звичайні непрозорі кольори.
GLASS = {
    "light": {"page": "rgba(252,248,253,.30)", "card": "rgba(255,255,255,.34)", "rail": "rgba(252,248,253,.36)",
              "soft2": "rgba(255,255,255,.30)", "current": "rgba(255,255,255,.55)", "cell": "rgba(255,255,255,.34)",
              "cell-empty": "rgba(255,255,255,.18)", "head": "rgba(255,255,255,.45)",
              "lock-bg": "rgba(255,250,240,.45)", "sidebar": "rgba(246,240,250,.45)"},
    "dark": {"page": "rgba(10,15,32,.30)", "card": "rgba(26,32,48,.34)", "rail": "rgba(10,15,32,.40)",
             "soft2": "rgba(31,37,52,.34)", "current": "rgba(38,46,62,.62)", "cell": "rgba(31,37,52,.36)",
             "cell-empty": "rgba(28,34,48,.2)", "head": "rgba(37,44,58,.5)",
             "lock-bg": "rgba(32,38,50,.5)", "sidebar": "rgba(8,12,26,.5)"},
}
GLASS_BLUR = "blur(3px) saturate(1.15)"


def glass_css(theme):
    return f"""{css_vars(GLASS[theme])}
[data-testid="stColumn"]:has(.st-key-nc_stepbar), .st-key-nc_rail, [class*="st-key-nc_set_"],
.st-key-nc_start_form, [data-testid="stSidebar"] {{
  -webkit-backdrop-filter: {GLASS_BLUR}; backdrop-filter: {GLASS_BLUR}; }}
[data-testid="stColumn"]:has(.st-key-nc_stepbar) {{ box-shadow: 0 10px 40px rgba(0,0,0,.12) !important; }}
[data-testid="stSidebar"], [data-testid="stSidebar"] > div {{ background: var(--nc-sidebar) !important; }}"""


LIGHT_CSS = f"<style>{css_vars(LIGHT_VARS)}{glass_css('light')}{sky.sky_css('light')}</style>"

# Темна тема: змінні + блоки, у яких кольори стихій чи свої відтінки (картки стихій, сумісність, колесо).
DARK_CSS = f"""<style>
{css_vars(DARK_VARS)}
{glass_css('dark')}
{sky.sky_css('dark')}
.nc-wheel img {{ background: #f6f1e8; }}
.nc-el {{ background: linear-gradient(180deg, color-mix(in srgb, var(--dark) 32%, #1c222b) 0%, #1c222b 75%);
  border-color: color-mix(in srgb, var(--dark) 45%, #1c222b); }}
.nc-el-name, .nc-el-count b {{ color: color-mix(in srgb, var(--dark) 55%, #ffffff); }}
.nc-el-chip {{ background: #1f252e; border-color: color-mix(in srgb, var(--dark) 45%, #1c222b);
  color: color-mix(in srgb, var(--dark) 50%, #ffffff); }}
.nc-el-badge {{ color: #ffffff; }}
.nc-el-badge-quiet {{ background: #1c222b; color: color-mix(in srgb, var(--dark) 55%, #ffffff); }}
.nc-mod-text b, .nc-mod-n {{ color: color-mix(in srgb, var(--c) 55%, #ffffff); }}
.nc-el-icon, .nc-mod-icon {{ filter: drop-shadow(0 0 1px rgba(255,255,255,.35)); }}
.nc-sy-big {{ background: linear-gradient(180deg, color-mix(in srgb, var(--dark) 32%, #1c222b), #1c222b 75%);
  border-color: color-mix(in srgb, var(--dark) 45%, #1c222b); }}
.nc-sy-big-glyph, .nc-sy-big-sign, .nc-sy-el-name, .nc-sy-bar b {{ color: color-mix(in srgb, var(--dark) 55%, #ffffff); }}
.nc-sy-levels span.nc-sy-on {{ background: #c8922f; border-color: #c8922f; }}
/* шкала, коло домів і значок композиту — картинки, намальовані для світлого тла: у темній темі інвертуємо
   світлоту (відтінки лишаються ті самі, світле стає темним і навпаки) */
.nc-sy-gauge, .nc-sy-wheel, .nc-sy-merge {{ filter: invert(.86) hue-rotate(180deg) saturate(1.3); }}
.nc-sym-pic, .nc-image-pic {{ background: #efe4d2 !important; }}
</style>"""

# Таймлайн малюється в окремій рамці (своя сторінка) — кольори SVG задано атрибутами, CSS їх перекриває.
TIMELINE_DARK_CSS = f"""<style>
{css_vars(DARK_VARS)}
svg text[fill="#2b2f3a"] {{ fill: #dfe3e8; }}
svg text[fill="#6b7080"] {{ fill: #9aa4b2; }}
svg rect[fill="#f7f5fa"] {{ fill: #1f252e; }}
svg line[stroke="#e4e1ea"] {{ stroke: #303845; }}
svg line[stroke="#2b2f3a"] {{ stroke: #dfe3e8; }}
svg circle[fill="#fff"] {{ fill: #1c222b; }}
svg circle[stroke="#2b2f3a"] {{ stroke: #dfe3e8; }}
</style>"""
