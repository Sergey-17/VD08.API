"""
Роутеры для API эндпоинтов
Разделение эндпоинтов по функциональности
"""

from typing import List, Optional, Dict
from fastapi import APIRouter, HTTPException, Query, Depends
from fastapi.responses import JSONResponse

from app.models import Quote, Error, HealthResponse, AuthorInfo, TagInfo
from app.services import QuoteService, RateLimitService
from app.config import get_settings

# Создаём роутеры
quotes_router = APIRouter(prefix="/api/quotes", tags=["Quotes"])
authors_router = APIRouter(prefix="/api/authors", tags=["Authors"])
tags_router = APIRouter(prefix="/api/tags", tags=["Tags"])
health_router = APIRouter(prefix="", tags=["Health"])


# Зависимости
def get_quote_service() -> QuoteService:
    """Получить сервис для работы с цитатами"""
    return QuoteService()


def get_rate_limit_service() -> RateLimitService:
    """Получить сервис для rate limiting"""
    return RateLimitService()


@quotes_router.get(
    "/random",
    response_model=List[Quote],
    summary="Retrieve random quotes",
    description="Fetches one or more random inspirational quotes with optional filtering by length, tags, and authors.",
    responses={
        200: {"description": "Successfully retrieved quotes"},
        404: {"description": "No quotes found matching criteria", "model": Error},
        429: {"description": "Rate limit exceeded", "model": Error}
    }
)
async def get_random_quotes(
    maxLength: Optional[int] = Query(None, ge=1, le=1000, description="Upper bound on the quote length (in characters)", alias="max_length", example=120),
    minLength: Optional[int] = Query(None, ge=1, le=1000, description="Lower bound on the quote length (in characters)", alias="min_length", example=40),
    tags: Optional[str] = Query(None, description="Comma-separated list of tags to filter by (CSV format)", example="life,inspiration"),
    authors: Optional[str] = Query(None, description="Comma-separated list of authors to filter by (CSV format)", example="Mark Twain,Oscar Wilde"),
    count: int = Query(1, ge=1, le=50, description="Number of quotes to return (default: 1)", example=5),
    quote_service: QuoteService = Depends(get_quote_service),
    rate_limit: RateLimitService = Depends(get_rate_limit_service)
):
    """Получить случайные цитаты с фильтрацией"""
    
    # Проверяем rate limit
    if not await rate_limit.check_rate_limit():
        raise HTTPException(
            status_code=429,
            detail={
                "code": "RATE_LIMIT_EXCEEDED",
                "message": "Rate limit exceeded. Please try again later.",
                "details": {"retryAfter": 60, "limit": 1000}
            }
        )
    
    # Получаем цитаты с фильтрацией
    quotes = await quote_service.get_random_quotes(
        max_length=maxLength,
        min_length=minLength,
        tags=tags,
        authors=authors,
        count=count
    )
    
    if not quotes:
        raise HTTPException(
            status_code=404,
            detail={
                "code": "NO_QUOTES_FOUND",
                "message": "No quotes found matching the specified criteria.",
                "details": {"filters": {"tags": tags, "authors": authors}}
            }
        )
    
    return quotes


@authors_router.get(
    "",
    response_model=Dict[str, int],
    summary="List available authors",
    description="Retrieves a mapping of all available authors to their quote counts.",
    responses={
        200: {"description": "Successfully retrieved authors list"}
    }
)
async def list_authors(
    quote_service: QuoteService = Depends(get_quote_service)
):
    """Получить список авторов с количеством цитат"""
    return await quote_service.get_authors()


@tags_router.get(
    "",
    response_model=List[str],
    summary="List available tags",
    description="Retrieves all available tags used for categorizing quotes.",
    responses={
        200: {"description": "Successfully retrieved tags list"}
    }
)
async def list_tags(
    quote_service: QuoteService = Depends(get_quote_service)
):
    """Получить список доступных тегов"""
    return await quote_service.get_tags()


@health_router.get(
    "/health",
    response_model=HealthResponse,
    summary="Health check",
    description="Check the health status of the API service.",
    responses={
        200: {"description": "Service is healthy"}
    }
)
async def health_check():
    """Проверка состояния API"""
    settings = get_settings()
    return HealthResponse(
        status="healthy",
        version=settings.api_version,
        environment=settings.environment
    )


@health_router.get(
    "/",
    response_model=Dict[str, str],
    summary="API root",
    description="Get basic information about the API.",
    responses={
        200: {"description": "API information"}
    }
)
async def root():
    """Корневой эндпоинт API"""
    settings = get_settings()
    return {
        "message": "Welcome to QuoteSlate API",
        "version": settings.api_version,
        "docs": "/docs",
        "redoc": "/redoc"
    }
