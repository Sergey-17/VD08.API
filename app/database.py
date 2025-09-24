"""
Модуль для работы с базой данных
Поддержка SQLite, PostgreSQL, MySQL
"""

import os
from typing import Optional
from sqlalchemy import create_engine, Column, Integer, String, Text, DateTime
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, Session
from sqlalchemy.sql import func
from contextlib import asynccontextmanager

from app.config import get_settings

# Базовый класс для моделей
Base = declarative_base()

# Глобальные переменные для подключения к БД
engine = None
SessionLocal = None


class QuoteDB(Base):
    """Модель цитаты для базы данных"""
    __tablename__ = "quotes"
    
    id = Column(Integer, primary_key=True, index=True)
    quote = Column(Text, nullable=False)
    author = Column(String(100), nullable=False)
    length = Column(Integer, nullable=False)
    tags = Column(Text, nullable=False)  # JSON строка
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())


class AuthorDB(Base):
    """Модель автора для базы данных"""
    __tablename__ = "authors"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), unique=True, nullable=False)
    quote_count = Column(Integer, default=0)
    created_at = Column(DateTime(timezone=True), server_default=func.now())


class TagDB(Base):
    """Модель тега для базы данных"""
    __tablename__ = "tags"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(50), unique=True, nullable=False)
    usage_count = Column(Integer, default=0)
    created_at = Column(DateTime(timezone=True), server_default=func.now())


def init_database():
    """Инициализация подключения к базе данных"""
    global engine, SessionLocal
    
    settings = get_settings()
    
    # Создаём engine
    engine = create_engine(
        settings.database_url,
        echo=settings.debug,  # Логирование SQL запросов в debug режиме
        pool_pre_ping=True,   # Проверка соединения перед использованием
    )
    
    # Создаём фабрику сессий
    SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    
    # Создаём таблицы
    Base.metadata.create_all(bind=engine)


def get_db() -> Session:
    """Получить сессию базы данных"""
    if SessionLocal is None:
        init_database()
    
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@asynccontextmanager
async def get_db_session():
    """Асинхронный контекстный менеджер для работы с БД"""
    if SessionLocal is None:
        init_database()
    
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


class DatabaseService:
    """Сервис для работы с базой данных"""
    
    def __init__(self):
        if SessionLocal is None:
            init_database()
    
    def get_session(self) -> Session:
        """Получить новую сессию БД"""
        return SessionLocal()
    
    async def init_sample_data(self):
        """Инициализация примерами данных"""
        db = self.get_session()
        try:
            # Проверяем, есть ли уже данные
            if db.query(QuoteDB).count() > 0:
                return
            
            # Добавляем примеры цитат
            sample_quotes = [
                QuoteDB(
                    quote="Be yourself; everyone else is already taken.",
                    author="Oscar Wilde",
                    length=56,
                    tags='["inspiration", "life"]'
                ),
                QuoteDB(
                    quote="The only way to do great work is to love what you do.",
                    author="Steve Jobs",
                    length=60,
                    tags='["work", "passion"]'
                ),
                QuoteDB(
                    quote="Life is what happens to you while you're busy making other plans.",
                    author="John Lennon",
                    length=73,
                    tags='["life", "wisdom"]'
                ),
                QuoteDB(
                    quote="The future belongs to those who believe in the beauty of their dreams.",
                    author="Eleanor Roosevelt",
                    length=85,
                    tags='["inspiration", "dreams"]'
                ),
                QuoteDB(
                    quote="It is during our darkest moments that we must focus to see the light.",
                    author="Aristotle",
                    length=75,
                    tags='["inspiration", "motivation"]'
                ),
            ]
            
            for quote in sample_quotes:
                db.add(quote)
            
            db.commit()
            
        except Exception as e:
            db.rollback()
            raise e
        finally:
            db.close()
    
    async def health_check(self) -> bool:
        """Проверка состояния базы данных"""
        try:
            db = self.get_session()
            db.execute("SELECT 1")
            db.close()
            return True
        except Exception:
            return False


# Глобальный экземпляр сервиса БД
db_service = DatabaseService()
