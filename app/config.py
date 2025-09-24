"""
Конфигурация приложения
Управление переменными окружения и настройками
"""

import os
from typing import List, Optional
from dotenv import load_dotenv

# Загружаем переменные окружения
load_dotenv()


class Settings:
    """Настройки приложения"""
    
    def __init__(self):
        # Основные настройки API
        self.api_title = os.getenv("API_TITLE", "QuoteSlate API")
        self.api_version = os.getenv("API_VERSION", "1.0.0")
        self.api_description = os.getenv("API_DESCRIPTION", "API for fetching inspirational quotes")
        
        # Серверы
        self.production_url = os.getenv("PRODUCTION_URL", "https://quoteslate.vercel.app")
        self.staging_url = os.getenv("STAGING_URL", "https://staging.quoteslate.vercel.app")
        self.local_url = os.getenv("LOCAL_URL", "http://localhost:8000")
        
        # Настройки разработки
        self.debug = os.getenv("DEBUG", "True").lower() == "true"
        self.log_level = os.getenv("LOG_LEVEL", "INFO")
        self.environment = os.getenv("ENVIRONMENT", "development")
        
        # Rate Limiting
        self.rate_limit_per_minute = int(os.getenv("RATE_LIMIT_PER_MINUTE", "1000"))
        self.rate_limit_burst = int(os.getenv("RATE_LIMIT_BURST", "100"))
        
        # База данных
        self.database_url = os.getenv("DATABASE_URL", "sqlite:///./quotes.db")
        self.test_database_url = os.getenv("TEST_DATABASE_URL", "sqlite:///./test_quotes.db")
        
        # Redis
        self.redis_url = os.getenv("REDIS_URL", "redis://localhost:6379/0")
        self.test_redis_url = os.getenv("TEST_REDIS_URL", "redis://localhost:6379/1")
        
        # Безопасность
        self.secret_key = os.getenv("SECRET_KEY", "your_secret_key_here")
        self.jwt_secret_key = os.getenv("JWT_SECRET_KEY", "your_jwt_secret_here")
        self.jwt_algorithm = os.getenv("JWT_ALGORITHM", "HS256")
        self.jwt_expire_minutes = int(os.getenv("JWT_EXPIRE_MINUTES", "30"))
        
        # CORS настройки
        cors_origins_str = os.getenv("CORS_ORIGINS", "http://localhost:3000,http://localhost:8080")
        self.cors_origins = [origin.strip() for origin in cors_origins_str.split(",")]
        
        cors_methods_str = os.getenv("CORS_METHODS", "GET,POST,PUT,DELETE,OPTIONS")
        self.cors_methods = [method.strip() for method in cors_methods_str.split(",")]
        
        cors_headers_str = os.getenv("CORS_HEADERS", "*")
        self.cors_headers = [header.strip() for header in cors_headers_str.split(",")]
        
        # Логирование
        self.log_file = os.getenv("LOG_FILE", "logs/api.log")
        self.log_max_size = os.getenv("LOG_MAX_SIZE", "10MB")
        self.log_backup_count = int(os.getenv("LOG_BACKUP_COUNT", "5"))
        
        # Мониторинг
        self.sentry_dsn = os.getenv("SENTRY_DSN")
        self.prometheus_enabled = os.getenv("PROMETHEUS_ENABLED", "True").lower() == "true"
        self.metrics_port = int(os.getenv("METRICS_PORT", "9090"))
        
        # Кэширование
        self.cache_ttl = int(os.getenv("CACHE_TTL", "3600"))
        self.cache_max_size = int(os.getenv("CACHE_MAX_SIZE", "1000"))


# Создаём глобальный экземпляр настроек
settings = Settings()


def get_settings() -> Settings:
    """Получить настройки приложения"""
    return settings
