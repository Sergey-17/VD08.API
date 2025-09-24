# DEPLOYMENT.md - Руководство по развёртыванию

## 🚀 Быстрое развёртывание

### 1. Локальная разработка

```bash
# Клонирование репозитория
git clone <repository-url>
cd VD08.API

# Установка зависимостей
pip install -r requirements.txt

# Настройка переменных окружения
cp EnvExample.txt .env
# Отредактируйте .env файл

# Запуск
uvicorn main:app --reload
```

### 2. Docker (рекомендуется)

```bash
# Разработка
docker-compose up -d

# Production
docker-compose -f docker-compose.prod.yml up -d
```

### 3. Облачные платформы

#### Heroku
1. Создайте приложение на Heroku
2. Подключите GitHub репозиторий
3. Добавьте переменные окружения в настройках
4. Включите автоматическое развёртывание

#### Railway
1. Подключите GitHub репозиторий
2. Настройте переменные окружения
3. Railway автоматически определит Python приложение

#### DigitalOcean App Platform
1. Создайте приложение из GitHub
2. Выберите Python как тип приложения
3. Настройте переменные окружения
4. Укажите команду запуска: `gunicorn main:app --bind 0.0.0.0:$PORT --workers 4`

## 🔧 Конфигурация

### Переменные окружения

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

### База данных

#### PostgreSQL (рекомендуется для production)
```env
DATABASE_URL=postgresql://username:password@localhost:5432/quotesdb
```

#### MySQL
```env
DATABASE_URL=mysql://username:password@localhost:3306/quotesdb
```

#### SQLite (только для разработки)
```env
DATABASE_URL=sqlite:///./quotes.db
```

## 📊 Мониторинг

### Health Check
API предоставляет эндпоинт для проверки состояния:
- `GET /health` - проверка состояния API
- `GET /` - основная информация об API

### Логирование
Логи сохраняются в директории `logs/` и включают:
- Запросы и ответы
- Ошибки приложения
- Производительность

### Метрики
Для production рекомендуется настроить:
- Sentry для отслеживания ошибок
- Prometheus для метрик
- Grafana для визуализации

## 🔒 Безопасность

### Rate Limiting
- По умолчанию: 1000 запросов в минуту
- Настраивается через переменную `RATE_LIMIT_PER_MINUTE`

### CORS
Настройте разрешённые домены через `CORS_ORIGINS`

### SSL/TLS
Для production обязательно используйте HTTPS:
- Настройте SSL сертификаты
- Используйте nginx для проксирования
- Включите HSTS заголовки

## 🐳 Docker Production

### Оптимизация образа
```dockerfile
# Используйте multi-stage build
FROM python:3.11-slim as builder
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

FROM python:3.11-slim
WORKDIR /app
COPY --from=builder /usr/local/lib/python3.11/site-packages /usr/local/lib/python3.11/site-packages
COPY . .
USER app
CMD ["gunicorn", "main:app", "--bind", "0.0.0.0:8000"]
```

### Docker Compose для Production
```yaml
version: '3.8'
services:
  app:
    build: .
    environment:
      - DATABASE_URL=postgresql://user:pass@postgres:5432/db
      - REDIS_URL=redis://redis:6379/0
      - ENVIRONMENT=production
    depends_on:
      - postgres
      - redis
    restart: always
    deploy:
      replicas: 2
      resources:
        limits:
          memory: 512M
```

## 📈 Масштабирование

### Горизонтальное масштабирование
- Используйте load balancer (nginx, HAProxy)
- Настройте несколько экземпляров приложения
- Используйте внешние сервисы для БД и Redis

### Вертикальное масштабирование
- Увеличьте количество workers в Gunicorn
- Настройте memory limits в Docker
- Оптимизируйте запросы к базе данных

## 🔄 CI/CD

### GitHub Actions
```yaml
name: Deploy
on:
  push:
    branches: [main]
jobs:
  deploy:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - name: Deploy to production
        run: |
          # Ваши команды развёртывания
```

### Автоматическое развёртывание
1. Настройте webhook в вашей платформе развёртывания
2. Используйте GitHub Actions для тестирования
3. Автоматически развёртывайте после успешных тестов

## 🆘 Устранение неполадок

### Частые проблемы

1. **Ошибка подключения к БД**
   - Проверьте DATABASE_URL
   - Убедитесь, что БД доступна
   - Проверьте права доступа

2. **CORS ошибки**
   - Настройте CORS_ORIGINS
   - Проверьте домены в запросах

3. **Rate limiting**
   - Проверьте настройки Redis
   - Увеличьте лимиты при необходимости

4. **Медленная работа**
   - Проверьте логи производительности
   - Оптимизируйте запросы к БД
   - Используйте кэширование

### Логи и отладка
```bash
# Просмотр логов Docker
docker-compose logs -f app

# Подключение к контейнеру
docker-compose exec app bash

# Проверка состояния БД
docker-compose exec app python -c "from app.database import db_service; print(db_service.health_check())"
```
