# VD08.API - QuoteSlate Full Stack

Полнофункциональное приложение для работы с вдохновляющими цитатами. Включает современный FastAPI бэкенд и Bootstrap фронтенд. Поддерживает локальное и удалённое развёртывание.

## 🚀 Быстрый старт

### 1. Настройка окружения

**Windows:**
```bash
setup.bat
```

**Linux/Mac:**
```bash
chmod +x setup.sh
./setup.sh
```

**Ручная настройка:**
```bash
# Создание виртуального окружения
python -m venv venv

# Активация (Windows)
venv\Scripts\activate

# Активация (Linux/Mac)
source venv/bin/activate

# Установка зависимостей
pip install -r requirements.txt
```

### 2. Настройка переменных окружения

```bash
# Скопируйте пример конфигурации
cp EnvExample.txt .env

# Отредактируйте .env файл под ваши нужды
```

### 3. Запуск приложения

**Бэкенд (API):**
```bash
# Запуск FastAPI сервера
uvicorn main:app --reload

# Или через Python
python main.py
```

**Фронтенд (Web интерфейс):**
```bash
# Простой способ - запуск HTTP сервера
python frontend_server.py

# Или через batch файл (Windows)
start_frontend.bat

# Или откройте frontend/index.html в браузере
```

**Адреса:**
- 🌐 **Фронтенд**: http://localhost:3000
- 🔗 **API**: http://localhost:8003
- 📚 **Документация**: http://localhost:8003/docs

API будет доступен по адресу: http://localhost:8000

## 🌐 Веб-интерфейс

Современный фронтенд с Bootstrap 5 предоставляет удобный интерфейс для работы с API:

### 🎨 Возможности фронтенда

- **📝 Цитаты** - получение случайных цитат с фильтрацией
- **👥 Авторы** - просмотр всех авторов и количества их цитат  
- **🏷️ Теги** - список категорий с быстрой фильтрацией
- **❤️ Статус** - проверка состояния API
- **📱 Адаптивность** - работает на всех устройствах
- **🎭 Анимации** - плавные переходы и эффекты

### 🚀 Запуск фронтенда

```bash
# Способ 1: HTTP сервер (рекомендуется)
python frontend_server.py

# Способ 2: Batch файл (Windows)
start_frontend.bat

# Способ 3: Прямое открытие в браузере
# Откройте frontend/index.html
```

**Адрес фронтенда**: http://localhost:3000

## 📚 Документация API

### Swagger UI
- **Локально**: http://localhost:8000/docs
- **Альтернативный UI**: http://localhost:8000/redoc

### Просмотр спецификации
```bash
# Запуск локального Swagger UI сервера
python swagger_server.py
```

Откроется: http://localhost:8080

## 🔧 Доступные эндпоинты

### GET /api/quotes/random
Получить случайные цитаты с фильтрацией

**Параметры:**
- `count` (int): количество цитат (1-50, по умолчанию 1)
- `max_length` (int): максимальная длина цитаты
- `min_length` (int): минимальная длина цитаты  
- `tags` (string): теги через запятую (CSV)
- `authors` (string): авторы через запятую (CSV)

**Пример:**
```bash
curl "http://localhost:8000/api/quotes/random?count=3&tags=inspiration,life"
```

### GET /api/authors
Получить список авторов с количеством цитат

**Пример:**
```bash
curl "http://localhost:8000/api/authors"
```

### GET /api/tags
Получить список доступных тегов

**Пример:**
```bash
curl "http://localhost:8000/api/tags"
```

## 🛠️ Разработка

### Структура проекта
```
VD08.API/
├── app/                    # Основное приложение
│   ├── __init__.py        # Инициализация пакета
│   ├── config.py          # Конфигурация и настройки
│   ├── models.py          # Pydantic модели
│   ├── routers.py         # API роутеры
│   ├── services.py        # Бизнес-логика
│   ├── middleware.py      # Middleware компоненты
│   └── database.py        # Работа с базой данных
├── frontend/              # Веб-интерфейс
│   ├── index.html         # Главная страница
│   ├── css/
│   │   └── style.css      # Пользовательские стили
│   ├── js/
│   │   └── app.js         # JavaScript логика
│   └── assets/            # Статические ресурсы
├── tests/                  # Тесты
│   ├── __init__.py
│   ├── test_api.py        # Тесты API
│   └── test_services.py   # Тесты сервисов
├── venv/                  # Виртуальное окружение
├── logs/                  # Логи приложения
├── main.py               # Точка входа FastAPI
├── frontend_server.py    # HTTP сервер для фронтенда
├── start_frontend.bat    # Запуск фронтенда (Windows)
├── requirements.txt      # Зависимости Python
├── EnvExample.txt       # Пример переменных окружения
├── Dockerfile           # Docker образ
├── docker-compose.yml   # Docker Compose для разработки
├── docker-compose.prod.yml # Docker Compose для production
├── nginx.conf           # Nginx конфигурация (dev)
├── nginx.prod.conf      # Nginx конфигурация (prod)
├── Makefile            # Команды управления проектом
├── start.sh            # Скрипт запуска (Linux/Mac)
├── start.bat           # Скрипт запуска (Windows)
├── setup.bat           # Скрипт настройки (Windows)
├── setup.sh            # Скрипт настройки (Linux/Mac)
└── README.md           # Документация
```

### Тестирование
```bash
# Запуск тестов
pytest

# Запуск с покрытием
pytest --cov=main

# Запуск конкретного теста
pytest tests/test_quotes.py -v
```

### Форматирование кода
```bash
# Форматирование с Black
black .

# Сортировка импортов
isort .

# Проверка стиля
flake8 .
```

### Типизация
```bash
# Проверка типов с MyPy
mypy main.py
```

## 📦 Основные зависимости

- **FastAPI**: современный веб-фреймворк для Python
- **Uvicorn**: ASGI сервер для FastAPI
- **Pydantic**: валидация данных и сериализация
- **python-dotenv**: работа с переменными окружения
- **httpx**: HTTP клиент для тестирования
- **pytest**: фреймворк для тестирования

## 🔍 OpenAPI спецификация

Проект включает улучшенную OpenAPI 3.0.3 спецификацию с:

- ✅ Полными метаданными API
- ✅ Группировкой операций по тегам
- ✅ Детальными примерами запросов/ответов
- ✅ Схемами ошибок
- ✅ Rate limiting заголовками
- ✅ Валидацией параметров
- ✅ Переиспользуемыми компонентами

## 🌐 Развёртывание

### Локальная разработка
```bash
# Установка зависимостей
pip install -r requirements.txt

# Запуск в режиме разработки
uvicorn main:app --reload --host 0.0.0.0 --port 8000

# Или через Makefile
make dev
```

### Docker (рекомендуется)
```bash
# Разработка
docker-compose up -d

# Production
docker-compose -f docker-compose.prod.yml up -d

# Или через Makefile
make docker-run
make docker-prod
```

### Production развёртывание
```bash
# С Gunicorn (Linux/Mac)
./start.sh

# С Gunicorn (Windows)
start.bat

# Или через Makefile
make docker-prod
```

### Облачные платформы

#### Heroku
```bash
# Создание Procfile
echo "web: gunicorn main:app --bind 0.0.0.0:\$PORT --workers 4" > Procfile

# Развёртывание
git push heroku main
```

#### Railway
```bash
# Создание railway.json
{
  "build": {
    "builder": "NIXPACKS"
  },
  "deploy": {
    "startCommand": "gunicorn main:app --bind 0.0.0.0:$PORT --workers 4",
    "healthcheckPath": "/health"
  }
}
```

#### DigitalOcean App Platform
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

## 📝 Полезные команды

### Разработка
```bash
# Установка зависимостей
make install

# Запуск в режиме разработки
make dev

# Тестирование
make test

# Проверка кода
make lint

# Форматирование кода
make format

# Очистка временных файлов
make clean
```

### Docker
```bash
# Сборка образа
make docker-build

# Запуск контейнеров
make docker-run

# Остановка контейнеров
make docker-stop

# Просмотр логов
make logs

# Подключение к контейнеру
make shell
```

### База данных
```bash
# Инициализация БД
make db-init

# Миграции
make db-migrate
```

### Ручные команды
```bash
# Активация виртуального окружения
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# Деактивация
deactivate

# Обновление зависимостей
pip install -r requirements.txt --upgrade

# Экспорт зависимостей
pip freeze > requirements.txt
```

## 🤝 Вклад в проект

1. Форкните репозиторий
2. Создайте ветку для новой функции
3. Внесите изменения
4. Добавьте тесты
5. Создайте Pull Request

## 📄 Лицензия

MIT License - см. файл LICENSE для деталей.

## 🆘 Поддержка

Если у вас есть вопросы или проблемы:

- Создайте Issue в репозитории
- Напишите на support@quoteslate.app
- Проверьте документацию API в Swagger UI
