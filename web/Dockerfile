# Увесь сайт: готові сторінки й застосунок /karta/. Запуск із цієї папки (web):
#   docker build --build-arg ZIRNYK_SITE_URL=https://ваш-домен -t natalnights .
#   docker run -p 8501:8501 natalnights      → http://localhost:8501/
FROM node:22-bookworm-slim AS build
WORKDIR /app
COPY package.json package-lock.json ./
RUN npm ci
COPY . .
# Без справжньої адреси сайту (canonical, sitemap.xml) збірка зупиняється.
ARG ZIRNYK_SITE_URL
# Реклама AdSense: без номера видавця її немає. З ним сторінки отримують код і ads.txt, а політика конфіденційності — розділ «Реклама».
ARG ZIRNYK_ADSENSE_CLIENT=""
ARG ZIRNYK_ADSENSE_SLOT=""
RUN test -n "$ZIRNYK_SITE_URL" || { echo "Задайте адресу сайту: --build-arg ZIRNYK_SITE_URL=https://…"; exit 1; }
RUN npm run build && npm prune --omit=dev

FROM node:22-bookworm-slim
# Chromium друкує PDF; шрифти — для астрологічних знаків.
RUN apt-get update \
    && apt-get install -y --no-install-recommends chromium fonts-dejavu-core fonts-noto-core fonts-noto-color-emoji \
    && rm -rf /var/lib/apt/lists/*
WORKDIR /app
COPY --from=build /app/package.json ./
COPY --from=build /app/node_modules ./node_modules
COPY --from=build /app/dist ./dist
# NATAL_NO_SANDBOX: у контейнері браузерові бракує прав на власну пісочницю, а відкриває він лише сторінки, які склав сервер.
# PORT задає хостинг (Render, Railway, Fly.io тощо); без нього — 8501.
ENV NODE_ENV=production HOST=0.0.0.0 PORT=8501 NATAL_NO_SANDBOX=1
USER node
EXPOSE 8501
CMD ["node", "dist/server/entry.mjs"]
