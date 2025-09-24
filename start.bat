@echo off
REM Скрипт для запуска в production с Gunicorn (Windows)

REM Активация виртуального окружения (если используется)
REM call venv\Scripts\activate

REM Запуск с Gunicorn для production
gunicorn main:app ^
    --workers 4 ^
    --worker-class uvicorn.workers.UvicornWorker ^
    --bind 0.0.0.0:8000 ^
    --timeout 30 ^
    --keep-alive 2 ^
    --max-requests 1000 ^
    --max-requests-jitter 100 ^
    --preload ^
    --log-level info ^
    --access-logfile - ^
    --error-logfile -
