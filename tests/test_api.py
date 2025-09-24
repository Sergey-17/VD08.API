"""
Тесты для QuoteSlate API
"""

import pytest
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def test_root():
    """Тест корневого эндпоинта"""
    response = client.get("/")
    assert response.status_code == 200
    data = response.json()
    assert "message" in data
    assert "version" in data


def test_health_check():
    """Тест health check"""
    response = client.get("/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "healthy"
    assert "version" in data


def test_get_random_quotes():
    """Тест получения случайных цитат"""
    response = client.get("/api/quotes/random")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) == 1  # По умолчанию возвращается 1 цитата


def test_get_multiple_quotes():
    """Тест получения нескольких цитат"""
    response = client.get("/api/quotes/random?count=3")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) <= 3


def test_get_quotes_with_filters():
    """Тест получения цитат с фильтрами"""
    response = client.get("/api/quotes/random?tags=inspiration&count=5")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)


def test_get_authors():
    """Тест получения списка авторов"""
    response = client.get("/api/authors")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, dict)


def test_get_tags():
    """Тест получения списка тегов"""
    response = client.get("/api/tags")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)


def test_invalid_count():
    """Тест с невалидным количеством цитат"""
    response = client.get("/api/quotes/random?count=100")
    assert response.status_code == 422  # Validation error


def test_invalid_length():
    """Тест с невалидной длиной"""
    response = client.get("/api/quotes/random?max_length=0")
    assert response.status_code == 422  # Validation error


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
