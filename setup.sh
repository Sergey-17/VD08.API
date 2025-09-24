#!/bin/bash
# Скрипт для активации виртуального окружения и установки зависимостей
# Запуск: ./setup.sh

echo "🚀 Настройка проекта VD08.API..."

# Проверяем наличие Python
if ! command -v python3 &> /dev/null; then
    echo "❌ Python3 не найден! Установите Python 3.8+"
    exit 1
fi

# Активируем виртуальное окружение
echo "📦 Активация виртуального окружения..."
source venv/bin/activate

# Обновляем pip
echo "🔄 Обновление pip..."
python -m pip install --upgrade pip

# Устанавливаем зависимости
echo "📥 Установка зависимостей из requirements.txt..."
pip install -r requirements.txt

# Проверяем установку
echo "✅ Проверка установки..."
python -c "import fastapi, uvicorn, pydantic; print('✅ Основные библиотеки установлены успешно!')"

echo ""
echo "🎉 Настройка завершена!"
echo ""
echo "📋 Доступные команды:"
echo "  - Активация venv: source venv/bin/activate"
echo "  - Запуск Swagger UI: python swagger_server.py"
echo "  - Запуск FastAPI сервера: uvicorn main:app --reload"
echo "  - Тестирование: pytest"
echo ""
echo "💡 Не забудьте скопировать EnvExample.txt в .env и заполнить переменные!"
