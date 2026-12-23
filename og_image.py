"""Картинки для поширення посилань у соцмережах (18.12.2026): Telegram, Facebook, Viber показують їх у прев'ю.

Одна картинка для всього сайту й окрема для кожного калькулятора. Розмір 1200×630 — той, що всі ці сервіси
показують без обрізання. Малюнки (лук, арка) — з картинок, які надала користувачка (`seo_assets/og/`); назву,
підписи й логотип накладає код, тож на картинці завжди та сама назва, що й на сайті (brand.BRAND_NAME).

Малює той самий Edge/Chrome, що й PDF та «Портрет карти» (share_card.html_to_png), з тими самими шрифтами IBM Plex.
Готові картинки зберігаються в `.og_cache/` за відбитком (текст + малюнок): повторна збірка сайту не перемальовує їх.
Головна сторінка й застосунок мають фото користувачки (`seo_assets/og/home.jpg`: полароїд і картка, назву на
них замінено з «Зоряна опора» на NatalNights 18.12.2026; оригінали — у «Natal project\\Картинки_для_соцмереж_2026-12-18»).
Немає браузера — немає картинок: сторінки збираються без og:image (як було до цього), збірка не падає.
"""
import base64
import hashlib
import html
import io
import shutil
from pathlib import Path

import brand
import share_card

ROOT = Path(__file__).resolve().parent
ART_DIR = ROOT / "seo_assets" / "og"
CACHE = ROOT / ".og_cache"
SIZE = (1200, 630)
ALT_SITE = "натальна карта з тлумаченням українською"
SITE_LINE = "Побудуйте свою карту — безкоштовно й без реєстрації"
CALC_KICKER = "Калькулятор"
CALC_LINE = "Дізнайтеся за хвилину — і побудуйте повну карту"
VERSION = "1"       # змінити, якщо змінився вигляд, — картинки перемалюються


def _data_uri(path, mime):
    return f"data:{mime};base64," + base64.b64encode(Path(path).read_bytes()).decode("ascii")


def card_html(title, line, art, kicker="", host="", button="Побудувати карту →", tagline=None, lang="uk"):
    """HTML картинки 1200×630: ліворуч назва сайту, заголовок і підпис, праворуч малюнок в арці."""
    e = html.escape
    sky = ROOT / "static" / "sky"
    art_uri = _data_uri(ART_DIR / f"{art}.jpg", "image/jpeg")
    kicker_html = f'<div class="k">{e(kicker)}</div>' if kicker else ""
    host_html = f'<div class="host">{e(host)}</div>' if host else ""
    size = 60 if len(title) <= 22 else 52 if len(title) <= 30 else 46
    return f"""<!DOCTYPE html><html lang="{lang}"><head><meta charset="utf-8"><style>
{share_card.fonts_css()}
html,body{{margin:0;width:{SIZE[0]}px;height:{SIZE[1]}px;overflow:hidden}}
body{{position:relative;font-family:'IBM Plex Sans','Segoe UI',Arial,sans-serif;color:#f4efe6;
  background:#0d1117 url('{(sky / "sky-dark.webp").as_uri()}') center/cover}}
body::before{{content:"";position:absolute;inset:0;background:url('{(sky / "stars-dark.png").as_uri()}') 0 0/720px;
  opacity:.75}}
body::after{{content:"";position:absolute;inset:0;background:radial-gradient(70% 90% at 0% 100%,rgba(240,185,85,.16),
  transparent 60%),linear-gradient(90deg,rgba(9,12,18,.72) 0%,rgba(9,12,18,.35) 55%,transparent 75%)}}
.l{{position:absolute;z-index:1;left:72px;top:60px;width:560px;height:510px;display:flex;flex-direction:column}}
.b{{display:flex;align-items:center;gap:16px}}
.b img{{width:48px;height:48px}}
.bn{{font-family:'IBM Plex Mono',Consolas,monospace;font-size:25px;letter-spacing:.3em;color:#f2b84b}}
.bt{{font-size:16px;letter-spacing:.14em;text-transform:uppercase;color:#aeb7c4;margin-top:3px}}
.mid{{margin:auto 0}}
.k{{font-family:'IBM Plex Mono',Consolas,monospace;font-size:18px;letter-spacing:.3em;text-transform:uppercase;
  color:#f2b84b;margin-bottom:14px}}
h1{{font-size:{size}px;line-height:1.08;font-weight:700;margin:0;letter-spacing:-.01em;text-wrap:balance;
  text-shadow:0 2px 18px rgba(0,0,0,.5)}}
.line{{font-size:25px;line-height:1.35;color:#d6dbe2;margin-top:18px;text-wrap:balance}}
.foot{{display:flex;align-items:center;gap:22px}}
.btn{{font-size:21px;font-weight:600;color:#14181e;background:#f2b84b;border-radius:999px;padding:12px 26px}}
.host{{font-family:'IBM Plex Mono',Consolas,monospace;font-size:19px;letter-spacing:.06em;color:#aeb7c4}}
.arch{{position:absolute;z-index:1;right:72px;top:48px;width:420px;height:534px;overflow:hidden;
  border-radius:210px 210px 18px 18px;border:2px solid #c79a55;outline:1.5px solid rgba(199,154,85,.45);
  outline-offset:7px;box-shadow:0 18px 50px rgba(0,0,0,.55)}}
.arch img{{width:100%;height:100%;object-fit:cover;display:block}}
</style></head><body>
<div class="l"><div class="b">{brand.logo_img(48, theme="dark")}<div><div class="bn">{e(brand.BRAND_NAME)}</div>
<div class="bt">{e(brand.BRAND_TAGLINE if tagline is None else tagline)}</div></div></div>
<div class="mid">{kicker_html}<h1>{e(title)}</h1><div class="line">{e(line)}</div></div>
<div class="foot"><div class="btn">{e(button)}</div>{host_html}</div></div>
<div class="arch"><img src="{art_uri}" alt=""></div>
</body></html>"""


def render(page_html):
    """PNG від браузера → JPEG (у 5–6 разів менший файл, прев'ю вантажиться швидше)."""
    from PIL import Image
    share_card.FORMATS.setdefault("og", SIZE)
    png = share_card.html_to_png(page_html, "og")
    buf = io.BytesIO()
    Image.open(io.BytesIO(png)).convert("RGB").save(buf, "JPEG", quality=88, optimize=True, progressive=True)
    return buf.getvalue()


HOME_PHOTO = "home.jpg"
HOME_ALT = "Полароїд із сузір'ям-луком і картка NatalNights на столі"


def photo(key, out_dir):
    """Готове фото (вже 1200×630) як картинка прев'ю — без малювання."""
    out_dir.mkdir(parents=True, exist_ok=True)
    shutil.copy2(ART_DIR / HOME_PHOTO, out_dir / f"{key}.jpg")
    return f"{key}.jpg"


def make(key, title, line, art, out_dir, kicker="", host="", **words):
    """Картинка `key.jpg` у out_dir; з кешу, якщо така вже була. Повертає ім'я файлу або None (немає браузера)."""
    page_html = card_html(title, line, art, kicker, host, **words)
    digest = hashlib.sha1((VERSION + page_html).encode("utf-8")).hexdigest()[:16]
    cached = CACHE / f"{key}-{digest}.jpg"
    if not cached.is_file():
        try:
            data = render(page_html)
        except share_card.ShareError:
            return None
        CACHE.mkdir(exist_ok=True)
        for old in CACHE.glob(f"{key}-*.jpg"):          # стара версія цієї картинки більше не потрібна
            old.unlink(missing_ok=True)
        cached.write_bytes(data)
    out_dir.mkdir(parents=True, exist_ok=True)
    shutil.copy2(cached, out_dir / f"{key}.jpg")
    return f"{key}.jpg"
