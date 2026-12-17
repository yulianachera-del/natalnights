@echo off
chcp 65001 >nul
title Натальна карта
cd /d "%~dp0"
if not exist "%USERPROFILE%\natal-venv\Scripts\python.exe" echo Не знайдено бібліотеки застосунку. Попросіть Claude встановити їх знову. & pause & exit /b 1
echo Оновлюю сторінки сайту (кілька секунд)...
"%USERPROFILE%\natal-venv\Scripts\python.exe" seo_site.py >nul 2>&1
if errorlevel 1 echo Сторінки сайту оновити не вдалося, відкриваю ті, що вже є.
echo Запускаю застосунок. Через кілька секунд відкриється браузер.
echo Щоб зупинити застосунок, просто закрийте це вікно.
start "" /min cmd /c "timeout /t 6 >nul & start http://localhost:8501/karta/"
set PORT=8501
"%USERPROFILE%\natal-venv\Scripts\python.exe" server.py
pause
