#!/bin/bash
# Скрипт для запуска в production с Gunicorn

# Активация виртуального окружения (если используется)
# source venv/bin/activate

# Запуск с Gunicorn для production
exec gunicorn main:app \
    --workers 4 \
    --worker-class uvicorn.workers.UvicornWorker \
    --bind 0.0.0.0:8000 \
    --timeout 30 \
    --keep-alive 2 \
    --max-requests 1000 \
    --max-requests-jitter 100 \
    --preload \
    --log-level info \
    --access-logfile - \
    --error-logfile -
