"""
VD08.API - QuoteSlate Backend
Современный FastAPI бэкенд для работы с цитатами
"""

import logging
from contextlib import asynccontextmanager
from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse

from app.config import get_settings
from app.middleware import setup_middleware
from app.routers import quotes_router, authors_router, tags_router, health_router
from app.database import init_database, db_service

# Настройка логирования
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)

# Получаем настройки
settings = get_settings()


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Управление жизненным циклом приложения"""
    # Startup
    logger.info("Starting up QuoteSlate API...")
    
    # Инициализация базы данных
    init_database()
    await db_service.init_sample_data()
    
    logger.info("API startup completed")
    
    yield
    
    # Shutdown
    logger.info("Shutting down QuoteSlate API...")


# Создаём FastAPI приложение
app = FastAPI(
    title=settings.api_title,
    version=settings.api_version,
    description=settings.api_description,
    terms_of_service="https://quoteslate.vercel.app/terms",
    contact={
        "name": "API Support",
        "email": "support@quoteslate.app",
        "url": "https://quoteslate.vercel.app/support"
    },
    license_info={
        "name": "MIT",
        "url": "https://opensource.org/licenses/MIT"
    },
    servers=[
        {"url": settings.production_url, "description": "Production server"},
        {"url": settings.staging_url, "description": "Staging server"},
        {"url": settings.local_url, "description": "Local development server"}
    ],
    lifespan=lifespan
)

# Настройка middleware
setup_middleware(app)

# Подключение роутеров
app.include_router(quotes_router)
app.include_router(authors_router)
app.include_router(tags_router)
app.include_router(health_router)

# Обработчик ошибок
@app.exception_handler(HTTPException)
async def http_exception_handler(request, exc):
    return JSONResponse(
        status_code=exc.status_code,
        content=exc.detail
    )


if __name__ == "__main__":
    import uvicorn
    
    # Запуск сервера
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=settings.debug,
        log_level=settings.log_level.lower()
    )
