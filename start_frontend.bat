@echo off
echo 🚀 Запуск фронтенда QuoteSlate...
echo.

REM Проверяем наличие Python
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python не найден! Установите Python 3.6+ и добавьте в PATH
    pause
    exit /b 1
)

REM Запускаем сервер фронтенда
echo 📱 Запуск HTTP сервера для фронтенда...
python frontend_server.py

pause
