# Makefile для управления проектом

.PHONY: help install dev test lint format clean docker-build docker-run docker-stop

# Переменные
PYTHON := python
PIP := pip
DOCKER := docker
DOCKER_COMPOSE := docker-compose

help: ## Показать справку
	@echo "Доступные команды:"
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | sort | awk 'BEGIN {FS = ":.*?## "}; {printf "\033[36m%-20s\033[0m %s\n", $$1, $$2}'

install: ## Установить зависимости
	$(PIP) install -r requirements.txt

dev: ## Запустить в режиме разработки
	uvicorn main:app --reload --host 0.0.0.0 --port 8000

test: ## Запустить тесты
	pytest tests/ -v --cov=app

lint: ## Проверить код линтерами
	flake8 app/ main.py
	mypy app/ main.py

format: ## Форматировать код
	black app/ main.py
	isort app/ main.py

clean: ## Очистить временные файлы
	find . -type f -name "*.pyc" -delete
	find . -type d -name "__pycache__" -delete
	find . -type d -name "*.egg-info" -exec rm -rf {} +
	rm -rf .pytest_cache
	rm -rf .coverage
	rm -rf htmlcov

docker-build: ## Собрать Docker образ
	$(DOCKER) build -t quoteslate-api .

docker-run: ## Запустить с Docker Compose
	$(DOCKER_COMPOSE) up -d

docker-stop: ## Остановить Docker Compose
	$(DOCKER_COMPOSE) down

docker-prod: ## Запустить production версию
	$(DOCKER_COMPOSE) -f docker-compose.prod.yml up -d

logs: ## Показать логи
	$(DOCKER_COMPOSE) logs -f app

shell: ## Открыть shell в контейнере
	$(DOCKER_COMPOSE) exec app bash

db-migrate: ## Выполнить миграции БД
	$(DOCKER_COMPOSE) exec app alembic upgrade head

db-init: ## Инициализировать БД
	$(DOCKER_COMPOSE) exec app python -c "from app.database import init_database; init_database()"
