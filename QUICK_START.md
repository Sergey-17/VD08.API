# QUICK_START.md - Быстрый старт

## 🚀 Запуск API

### 1. Локальная разработка

```bash
# Установка зависимостей
pip install -r requirements.txt

# Настройка переменных окружения
cp EnvExample.txt .env

# Запуск в режиме разработки
uvicorn main:app --reload --host 0.0.0.0 --port 8000

# Или через Python
python main.py
```

### 2. Docker

```bash
# Разработка
docker-compose up -d

# Production
docker-compose -f docker-compose.prod.yml up -d
```

### 3. Тестирование

```bash
# Запуск тестов
pytest tests/ -v

# Проверка API
curl http://localhost:8000/health
curl http://localhost:8000/api/quotes/random
curl http://localhost:8000/api/authors
curl http://localhost:8000/api/tags
```

## 📚 Документация

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc
- **OpenAPI Schema**: http://localhost:8000/openapi.json

## 🔧 Основные эндпоинты

### GET /api/quotes/random
Получить случайные цитаты с фильтрацией

**Параметры:**
- `count` (int): количество цитат (1-50, по умолчанию 1)
- `max_length` (int): максимальная длина цитаты
- `min_length` (int): минимальная длина цитаты  
- `tags` (string): теги через запятую (CSV)
- `authors` (string): авторы через запятую (CSV)

**Примеры:**
```bash
# Получить одну случайную цитату
curl http://localhost:8000/api/quotes/random

# Получить 3 цитаты с тегом "inspiration"
curl "http://localhost:8000/api/quotes/random?count=3&tags=inspiration"

# Получить цитаты определённой длины
curl "http://localhost:8000/api/quotes/random?min_length=50&max_length=100"

# Получить цитаты от конкретных авторов
curl "http://localhost:8000/api/quotes/random?authors=Oscar Wilde,Steve Jobs"
```

### GET /api/authors
Получить список авторов с количеством цитат

```bash
curl http://localhost:8000/api/authors
```

### GET /api/tags
Получить список доступных тегов

```bash
curl http://localhost:8000/api/tags
```

### GET /health
Проверка состояния API

```bash
curl http://localhost:8000/health
```

## 🌐 Развёртывание

### Heroku
```bash
# Создание Procfile
echo "web: gunicorn main:app --bind 0.0.0.0:\$PORT --workers 4" > Procfile

# Развёртывание
git push heroku main
```

### Railway
```bash
# Подключение GitHub репозитория
# Railway автоматически определит Python приложение
```

### DigitalOcean App Platform
```yaml
# .do/app.yaml
name: quoteslate-api
services:
- name: api
  source_dir: /
  github:
    repo: your-username/quoteslate-api
    branch: main
  run_command: gunicorn main:app --bind 0.0.0.0:$PORT --workers 4
  environment_slug: python
  instance_count: 1
  instance_size_slug: basic-xxs
  health_check:
    http_path: /health
```

## 🔒 Переменные окружения

Основные переменные для production:

```env
# Основные настройки
API_TITLE=QuoteSlate API
API_VERSION=1.0.0
ENVIRONMENT=production
DEBUG=False

# База данных
DATABASE_URL=postgresql://user:password@host:port/database

# Redis
REDIS_URL=redis://host:port/0

# Безопасность
SECRET_KEY=your-secret-key-here
JWT_SECRET_KEY=your-jwt-secret-here

# CORS
CORS_ORIGINS=https://yourdomain.com,https://www.yourdomain.com
```

## 📊 Мониторинг

- **Health Check**: `GET /health`
- **Логи**: директория `logs/`
- **Метрики**: Prometheus (опционально)
- **Ошибки**: Sentry (опционально)

## 🆘 Устранение неполадок

### Частые проблемы

1. **Ошибка подключения к БД**
   - Проверьте DATABASE_URL
   - Убедитесь, что БД доступна

2. **CORS ошибки**
   - Настройте CORS_ORIGINS
   - Проверьте домены в запросах

3. **Rate limiting**
   - Проверьте настройки Redis
   - Увеличьте лимиты при необходимости

### Логи и отладка
```bash
# Просмотр логов Docker
docker-compose logs -f app

# Подключение к контейнеру
docker-compose exec app bash

# Проверка состояния БД
python -c "from app.database import db_service; print(db_service.health_check())"
```
