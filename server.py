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
        routes=[Route(APP_PATH, to_app), Mount(APP_PATH, app=karta), Mount("/", app=site_files())],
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
