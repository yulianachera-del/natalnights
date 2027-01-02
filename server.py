"""Увесь сайт однією програмою: сторінки для пошуковиків (папка site/, збирає seo_site.py) на головній адресі,
застосунок карти — у розділі /karta/ того самого домену.

Streamlit 1.67 сам є ASGI-застосунком (st.App), тож його вкладено в Starlette без окремого вебсервера (nginx тощо).
Запуск:  python server.py            → у браузері localhost:8600  (порт — змінна PORT, адреса — HOST)
Сторінки сайту спершу зібрати:  python seo_site.py
Імпорт цього файлу нічого не запускає й не змінює (його читають тести): усе — у main().
"""
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent
APP_PATH = "/karta"                       # розділ застосунку; змінюючи, змінити й seo_site.APP_PATH
SITE_DIR = ROOT / "site"

# Налаштування Streamlit, які раніше стояли в команді `streamlit run` (Dockerfile). Змінних середовища
# STREAMLIT_* Streamlit сам не читає, коли запущено не його командою, тож передаємо їх так само, як `streamlit run`
# передає свої параметри (bootstrap.load_config_options) — поверх .streamlit/config.toml.
STREAMLIT_OPTIONS = {
    "server.headless": True,                 # без вікон і підказок для розробника
    "server.fileWatcherType": "none",        # код на сервері не змінюється
    "server.disconnectedSessionTTL": 120,    # як написано в політиці конфіденційності (legal.py)
    "browser.gatherUsageStats": False,
}
# Застосунок має знати, що поруч є сторінки сайту (посилання в меню й на панелі неба, site_menu.site_home).
SITE_ENV = {"NATAL_SITE_HOME": "/"}


def prepare_env():
    os.chdir(ROOT)                           # .streamlit/config.toml Streamlit шукає в поточній папці
    for name, value in SITE_ENV.items():
        os.environ.setdefault(name, value)


# Текстові файли сайту браузер має перевіряти щоразу (17.12.2026: після оновлення сторінок користувачка бачила старі —
# без Cache-Control браузер сам вирішує, скільки тримати сторінку, і не питав сервер). Перевірка дешева: файл не
# змінився — сервер відповідає «304, без змін» за ETag. Картинки й шрифти кешуються як і раніше.
REVALIDATE = (".html", ".css", ".js", ".json", ".xml", ".txt", ".svg")


def site_files():
    from starlette.staticfiles import StaticFiles

    class SiteFiles(StaticFiles):
        def file_response(self, full_path, stat_result, scope, status_code=200):
            response = super().file_response(full_path, stat_result, scope, status_code)
            if str(full_path).lower().endswith(REVALIDATE):
                response.headers["Cache-Control"] = "no-cache"
            return response

    return SiteFiles(directory=SITE_DIR, html=True)


APP_META_MARK = "<!-- natalnights:meta -->"


# назва й опис застосунку іншими мовами (іспанська — разом з інтерфейсом застосунку, етап 3): {мова: (назва, опис)}
APP_DESC_EN = ("A free birth chart with a careful, gentle reading: your Sun, Moon and Ascendant, the planets in "
               "signs and houses, and the houses of your chart. No sign-up.")
APP_DESC_ES = ("Una carta natal gratis con una lectura cuidadosa: los planetas en signos y casas y las casas de tu "
               "carta. Sin registro.")
APP_DESC_FR = ("Un thème natal gratuit avec une interprétation attentive : les planètes en signes et en maisons, et les "
               "maisons de votre thème. Sans inscription.")


def app_titles():
    import brand
    return {"en": (f"{brand.BRAND_NAME} — your birth chart, explained", APP_DESC_EN),
            "es": (f"{brand.BRAND_NAME} — tu carta natal, explicada", APP_DESC_ES),
            "fr": (f"{brand.BRAND_NAME} — votre thème natal expliqué", APP_DESC_FR)}


def app_meta(lang="uk"):
    """Заголовок, опис і картинка прев'ю для сторінки застосунку — ті самі, що в головної сторінки сайту
    (site/index.html, збирає seo_site.py). У Streamlit в <head> лише «Streamlit», без опису й картинки, тож
    посилання на /karta/ у Telegram чи Facebook виглядало як «Streamlit». Немає сторінок — нічого не додаємо.
    Англійською (/karta/?lang=en, 21.12.2026) — з англійської головної site/en/index.html: інакше вкладка й прев'ю
    англомовного відвідувача були українськими."""
    import re
    tail = APP_PATH + "/" + (f"?lang={lang}" if lang != "uk" else "")
    try:
        doc = (SITE_DIR / (f"{lang}/index.html" if lang != "uk" else "index.html")).read_text(encoding="utf-8")
    except OSError:
        return "", ""
    head = doc.split("</head>", 1)[0]
    title = re.search(r"<title>(.*?)</title>", head, re.S)
    tags = re.findall(r'<meta (?:name="description"|property="og:[^"]+"|name="twitter:[^"]+")[^>]*>', head)
    # адреса сторінки — адреса головної з розділом застосунку в кінці (…/karta/)
    tags = [re.sub(r'(property="og:url" content="[^"]*?)(?:/' + lang + r')?/?"', r"\1" + tail + "\"", t, count=1)
            if 'og:url' in t else t for t in tags]
    title = title.group(1) if title else ""
    if lang in app_titles():   # головна іншої мови — сторінка калькуляторів; для застосунку — свої назва й опис
        title, desc = app_titles()[lang]
        texts = {'name="description"': desc, 'property="og:description"': desc,
                 'property="og:title"': title, 'property="og:image:alt"': title}
        tags = [next((re.sub(r'content="[^"]*"', lambda _m, v=v: f'content="{v}"', t, count=1)
                      for k, v in texts.items() if k in t), t) for t in tags]
    return title, APP_META_MARK + "".join(tags)


class AppMeta:
    """ASGI-обгортка застосунку: у відповідь на саму сторінку /karta/ (HTML) підставляє назву сайту замість
    «Streamlit» і розмітку прев'ю. Решту запитів (скрипти, з'єднання застосунку) пропускає як є."""

    def __init__(self, app):
        self.app = app
        import i18n
        self.meta = {lang: app_meta(lang) for lang in i18n.APP_LANGS}

    async def __call__(self, scope, receive, send):
        page_paths = ("/", "/index.html", APP_PATH + "/", APP_PATH + "/index.html")
        query = scope.get("query_string") or b""
        asked = [p[5:].decode("ascii", "replace") for p in query.split(b"&") if p.startswith(b"lang=")]
        title, tags = self.meta.get(asked[0] if asked else "uk", self.meta["uk"])
        if scope["type"] != "http" or scope.get("method") != "GET" or scope.get("path") not in page_paths \
                or not tags:
            await self.app(scope, receive, send)
            return
        # без стиснення: вставляти в стиснену відповідь не можна
        scope = dict(scope, headers=[(k, v) for k, v in scope["headers"] if k.lower() != b"accept-encoding"])
        start, chunks = {}, []

        async def wrapped(message):
            if message["type"] == "http.response.start":
                start.update(message)
                return
            chunks.append(message.get("body", b""))
            if message.get("more_body"):
                return
            body = b"".join(chunks)
            headers = [(k, v) for k, v in start.get("headers", []) if k.lower() != b"content-length"]
            html_type = any(k.lower() == b"content-type" and b"text/html" in v.lower() for k, v in headers)
            if html_type and start.get("status") == 200:
                text = body.decode("utf-8")
                if APP_META_MARK not in text:
                    if title:
                        text = text.replace("<title>Streamlit</title>", f"<title>{title}</title>", 1)
                    text = text.replace("</head>", tags + "</head>", 1)
                body = text.encode("utf-8")
            headers.append((b"content-length", str(len(body)).encode()))
            await send(dict(start, headers=headers))
            await send({"type": "http.response.body", "body": body})

        await self.app(scope, receive, wrapped)


def create():
    """Starlette: /karta → /karta/, /karta/… — застосунок, решта — сторінки сайту.
    Невідома адреса — site/404.html з кодом 404: так StaticFiles(html=True) робить сам."""
    from starlette.applications import Starlette
    from starlette.responses import RedirectResponse
    from starlette.routing import Mount, Route
    import streamlit as st
    from streamlit.web import bootstrap

    def to_app(request):
        # без скісної риски відносні адреси картинок неба й шрифтів (app/static/…) вели б не туди
        query = request.url.query
        return RedirectResponse(APP_PATH + "/" + ("?" + query if query else ""), status_code=308)

    if not (SITE_DIR / "index.html").is_file():
        raise SystemExit(f"Немає сторінок у {SITE_DIR}: спершу зберіть їх — python seo_site.py")
    bootstrap.load_config_options(STREAMLIT_OPTIONS)
    karta = st.App(str(ROOT / "app.py"))
    return Starlette(
        routes=[Route(APP_PATH, to_app), Mount(APP_PATH, app=AppMeta(karta)), Mount("/", app=site_files())],
        lifespan=karta.lifespan(),
    )


def main():
    import uvicorn
    import quiet_logs
    quiet_logs.install()                     # без відомого шуму в журналі (обірвані з'єднання на Windows тощо)
    prepare_env()
    # proxy_headers: хостинг стоїть перед нами зі своїм HTTPS — адреси й схема мають бути його, а не внутрішні
    uvicorn.run(create(), host=os.environ.get("HOST", "127.0.0.1"), port=int(os.environ.get("PORT", "8600")),
                log_level="warning", proxy_headers=True, forwarded_allow_ips="*")


if __name__ == "__main__":
    main()
