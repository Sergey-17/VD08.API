@echo off
REM Скрипт для активации виртуального окружения и установки зависимостей
REM Запуск: setup.bat

echo 🚀 Настройка проекта VD08.API...

REM Проверяем наличие Python
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python не найден! Установите Python 3.8+ и добавьте в PATH
    pause
    exit /b 1
)

REM Активируем виртуальное окружение
echo 📦 Активация виртуального окружения...
call venv\Scripts\activate.bat

REM Обновляем pip
echo 🔄 Обновление pip...
python -m pip install --upgrade pip

REM Устанавливаем зависимости
echo 📥 Установка зависимостей из requirements.txt...
pip install -r requirements.txt

REM Проверяем установку
echo ✅ Проверка установки...
python -c "import fastapi, uvicorn, pydantic; print('✅ Основные библиотеки установлены успешно!')"

echo.
echo 🎉 Настройка завершена!
echo.
echo 📋 Доступные команды:
echo   - Активация venv: venv\Scripts\activate.bat
echo   - Запуск Swagger UI: python swagger_server.py
echo   - Запуск FastAPI сервера: uvicorn main:app --reload
echo   - Тестирование: pytest
echo.
echo 💡 Не забудьте скопировать EnvExample.txt в .env и заполнить переменные!
echo.
pause
