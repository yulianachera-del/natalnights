# Увесь сайт на сервері (server.py): сторінки для пошуковиків на головній адресі й застосунок у розділі /karta/.
# Python + Chromium (для PDF і картинок) + шрифти з кирилицею й астрологічними значками.
# Збірка:   docker build --build-arg ZIRNYK_SITE_URL=https://ваш-домен -t site .
# Запуск:   docker run -p 8501:8501 site      → http://localhost:8501/  (застосунок — http://localhost:8501/karta/)
FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    NATAL_SERVER=1 \
    HOST=0.0.0.0

RUN apt-get update \
    && apt-get install -y --no-install-recommends chromium fonts-dejavu-core fonts-noto-core fonts-noto-color-emoji \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .
# Не збирати сайт із заглушками власника й пошти в політиці конфіденційності (legal.py)
RUN python -c "import legal; legal.check()"
# Сторінки для пошуковиків рахує бібліотека під час збирання (кілька хвилин). Без справжньої адреси сайту
# (canonical, sitemap.xml) збірка зупиняється: seo_site.py --check.
ARG ZIRNYK_SITE_URL
# Реклама AdSense (ads.py): без номера видавця реклами немає. Задано — сторінки отримують код і ads.txt, а політика
# конфіденційності в застосунку й на сайті — розділ «Реклама» (тому ENV: його читає й сервер).
#   docker build --build-arg ZIRNYK_ADSENSE_CLIENT=ca-pub-… [--build-arg ZIRNYK_ADSENSE_SLOT=…] …
ARG ZIRNYK_ADSENSE_CLIENT=""
ARG ZIRNYK_ADSENSE_SLOT=""
ENV ZIRNYK_ADSENSE_CLIENT=$ZIRNYK_ADSENSE_CLIENT \
    ZIRNYK_ADSENSE_SLOT=$ZIRNYK_ADSENSE_SLOT
# Статистика відвідувань (stats.py, Plausible без cookie): без адреси скрипта її немає. Задано — сторінки сайту
# отримують скрипт, а політика конфіденційності — розділ «Статистика відвідувань» (тому ENV, як у реклами).
#   docker build --build-arg ZIRNYK_STATS_SRC=https://… --build-arg ZIRNYK_STATS_DOMAIN=… …
ARG ZIRNYK_STATS_SRC=""
ARG ZIRNYK_STATS_DOMAIN=""
ENV ZIRNYK_STATS_SRC=$ZIRNYK_STATS_SRC \
    ZIRNYK_STATS_DOMAIN=$ZIRNYK_STATS_DOMAIN
RUN ZIRNYK_SITE_URL="$ZIRNYK_SITE_URL" python seo_site.py --check
RUN useradd --create-home zirnyk && chown -R zirnyk /app
USER zirnyk

EXPOSE 8501
# PORT задає хостинг (Render, Railway, Fly.io тощо); без нього — 8501. Налаштування Streamlit (без статистики,
# сесія ще 120 с після закриття вкладки, без стеження за файлами) — у server.STREAMLIT_OPTIONS.
CMD ["sh", "-c", "PORT=${PORT:-8501} exec python server.py"]
