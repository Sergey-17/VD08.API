"""
Тесты для сервисов
"""

import pytest
from app.services import QuoteService, RateLimitService


@pytest.fixture
def quote_service():
    return QuoteService()


@pytest.fixture
def rate_limit_service():
    return RateLimitService()


@pytest.mark.asyncio
async def test_get_random_quotes(quote_service):
    """Тест получения случайных цитат через сервис"""
    quotes = await quote_service.get_random_quotes(count=3)
    assert len(quotes) <= 3
    assert all(hasattr(quote, 'id') for quote in quotes)


@pytest.mark.asyncio
async def test_get_quotes_with_filters(quote_service):
    """Тест фильтрации цитат"""
    quotes = await quote_service.get_random_quotes(
        max_length=100,
        tags="inspiration",
        count=5
    )
    assert len(quotes) <= 5
    for quote in quotes:
        assert quote.length <= 100
        assert "inspiration" in [tag.lower() for tag in quote.tags]


@pytest.mark.asyncio
async def test_get_authors(quote_service):
    """Тест получения авторов"""
    authors = await quote_service.get_authors()
    assert isinstance(authors, dict)
    assert len(authors) > 0


@pytest.mark.asyncio
async def test_get_tags(quote_service):
    """Тест получения тегов"""
    tags = await quote_service.get_tags()
    assert isinstance(tags, list)
    assert len(tags) > 0


@pytest.mark.asyncio
async def test_rate_limit_check(rate_limit_service):
    """Тест проверки rate limit"""
    result = await rate_limit_service.check_rate_limit()
    assert isinstance(result, bool)


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
