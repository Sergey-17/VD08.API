"""
Модели данных для API
Определение схем Pydantic для валидации и сериализации
"""

from typing import List, Optional, Dict, Any
from pydantic import BaseModel, Field


class Quote(BaseModel):
    """Модель цитаты"""
    id: int = Field(
        ..., 
        description="Unique identifier for the quote", 
        json_schema_extra={"example": 123}, 
        ge=1
    )
    quote: str = Field(
        ..., 
        description="The inspirational quote text", 
        json_schema_extra={"example": "Be yourself; everyone else is already taken."}, 
        min_length=1, 
        max_length=1000
    )
    author: str = Field(
        ..., 
        description="The author of the quote", 
        json_schema_extra={"example": "Oscar Wilde"}, 
        min_length=1, 
        max_length=100
    )
    length: int = Field(
        ..., 
        description="Character count of the quote", 
        json_schema_extra={"example": 56}, 
        ge=1, 
        le=1000
    )
    tags: List[str] = Field(
        ..., 
        description="Categories associated with the quote", 
        json_schema_extra={"example": ["inspiration", "life"]},
        max_length=10
    )


class Error(BaseModel):
    """Модель ошибки"""
    code: str = Field(
        ..., 
        description="Machine-readable error code", 
        json_schema_extra={"example": "INVALID_PARAMETER"}
    )
    message: str = Field(
        ..., 
        description="Human-readable error message", 
        json_schema_extra={"example": "Parameter 'count' must be between 1 and 50."}, 
        min_length=1, 
        max_length=500
    )
    details: Optional[Dict[str, Any]] = Field(
        None, 
        description="Additional error context and debugging information"
    )


class HealthResponse(BaseModel):
    """Модель ответа для health check"""
    status: str = Field(..., description="Service status", json_schema_extra={"example": "healthy"})
    version: str = Field(..., description="API version", json_schema_extra={"example": "1.0.0"})
    environment: str = Field(..., description="Current environment", json_schema_extra={"example": "development"})


class QuoteFilters(BaseModel):
    """Модель фильтров для цитат"""
    max_length: Optional[int] = Field(None, ge=1, le=1000, description="Maximum quote length")
    min_length: Optional[int] = Field(None, ge=1, le=1000, description="Minimum quote length")
    tags: Optional[List[str]] = Field(None, description="Filter by tags")
    authors: Optional[List[str]] = Field(None, description="Filter by authors")
    count: int = Field(1, ge=1, le=50, description="Number of quotes to return")


class AuthorInfo(BaseModel):
    """Модель информации об авторе"""
    name: str = Field(..., description="Author name", json_schema_extra={"example": "Oscar Wilde"})
    quote_count: int = Field(..., description="Number of quotes by this author", json_schema_extra={"example": 15})


class TagInfo(BaseModel):
    """Модель информации о теге"""
    name: str = Field(..., description="Tag name", json_schema_extra={"example": "inspiration"})
    usage_count: int = Field(..., description="Number of quotes with this tag", json_schema_extra={"example": 25})
