# VD08.API - QuoteSlate Backend

## 📋 Описание проекта

Современный FastAPI бэкенд для работы с вдохновляющими цитатами. Проект полностью готов для локального и удалённого развёртывания с поддержкой production окружения.

## ✨ Особенности

- **🚀 FastAPI** - современный веб-фреймворк для Python
- **📊 База данных** - поддержка SQLite, PostgreSQL, MySQL
- **🔄 Кэширование** - Redis для rate limiting и кэширования
- **🛡️ Безопасность** - CORS, rate limiting, заголовки безопасности
- **📝 Документация** - автоматическая генерация OpenAPI/Swagger
- **🐳 Docker** - полная контейнеризация для разработки и production
- **🧪 Тестирование** - комплексные тесты API и сервисов
- **📈 Мониторинг** - логирование, health checks, метрики
- **🌐 Развёртывание** - поддержка Heroku, Railway, DigitalOcean

## 🏗️ Архитектура

```
app/
├── __init__.py        # Инициализация пакета
├── config.py          # Конфигурация и настройки
├── models.py          # Pydantic модели данных
├── routers.py         # API роутеры
├── services.py        # Бизнес-логика
├── middleware.py      # Middleware компоненты
└── database.py        # Работа с базой данных
```

## 🔧 Технологический стек

- **Backend**: FastAPI, Uvicorn, Gunicorn
- **База данных**: SQLAlchemy, Alembic
- **Кэширование**: Redis, aioredis
- **Валидация**: Pydantic, pydantic-settings
- **Тестирование**: pytest, pytest-asyncio
- **Контейнеризация**: Docker, Docker Compose
- **Мониторинг**: Prometheus, Sentry
- **Документация**: OpenAPI 3.0, Swagger UI, ReDoc

## 📊 API Эндпоинты

### Основные эндпоинты
- `GET /api/quotes/random` - получение случайных цитат с фильтрацией
- `GET /api/authors` - список авторов с количеством цитат
- `GET /api/tags` - список доступных тегов
- `GET /health` - проверка состояния API
- `GET /` - информация об API

### Фильтрация цитат
- По длине (min_length, max_length)
- По тегам (tags)
- По авторам (authors)
- По количеству (count)

## 🚀 Быстрый старт

### 1. Локальная разработка
```bash
pip install -r requirements.txt
cp EnvExample.txt .env
uvicorn main:app --reload
```

### 2. Docker
```bash
docker-compose up -d
```

### 3. Тестирование
```bash
pytest tests/ -v
```

## 📚 Документация

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc
- **OpenAPI Schema**: http://localhost:8000/openapi.json

## 🌐 Развёртывание

### Облачные платформы
- **Heroku** - с Procfile и переменными окружения
- **Railway** - автоматическое определение Python приложения
- **DigitalOcean App Platform** - с конфигурацией .do/app.yaml

### Docker Production
- **Multi-stage builds** для оптимизации образа
- **Docker Compose** для оркестрации сервисов
- **Nginx** для проксирования и SSL

## 🔒 Безопасность

- **Rate Limiting** - защита от DDoS атак
- **CORS** - настройка разрешённых доменов
- **Security Headers** - защитные заголовки HTTP
- **Input Validation** - валидация входных данных
- **Error Handling** - безопасная обработка ошибок

## 📈 Производительность

- **Async/Await** - асинхронная обработка запросов
- **Connection Pooling** - пул соединений с БД
- **Caching** - кэширование часто запрашиваемых данных
- **Compression** - сжатие ответов
- **Load Balancing** - балансировка нагрузки

## 🧪 Тестирование

- **Unit Tests** - тесты отдельных компонентов
- **Integration Tests** - тесты API эндпоинтов
- **Async Tests** - тесты асинхронных функций
- **Coverage** - покрытие кода тестами

## 📊 Мониторинг

- **Health Checks** - проверка состояния сервисов
- **Logging** - структурированное логирование
- **Metrics** - метрики производительности
- **Error Tracking** - отслеживание ошибок

## 🔄 CI/CD

- **GitHub Actions** - автоматическое тестирование
- **Docker Registry** - автоматическая сборка образов
- **Deployment** - автоматическое развёртывание

## 📝 Лицензия

MIT License - см. файл LICENSE для деталей.

## 🤝 Вклад в проект

1. Форкните репозиторий
2. Создайте ветку для новой функции
3. Внесите изменения
4. Добавьте тесты
5. Создайте Pull Request

## 📞 Поддержка

Если у вас есть вопросы или проблемы:

- Создайте Issue в репозитории
- Напишите на support@quoteslate.app
- Проверьте документацию API в Swagger UI

## 🎯 Планы развития

- [ ] Аутентификация и авторизация
- [ ] Пользовательские коллекции цитат
- [ ] API для управления цитатами
- [ ] Машинное обучение для рекомендаций
- [ ] Мобильное приложение
- [ ] WebSocket для real-time обновлений
