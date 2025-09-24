"""
Сервисы для бизнес-логики
Обработка данных и бизнес-правил
"""

import random
from typing import List, Optional, Dict
from app.models import Quote


class QuoteService:
    """Сервис для работы с цитатами"""
    
    def __init__(self):
        # Примеры данных (в реальном приложении это будет база данных)
        self.sample_quotes = [
            Quote(id=1, quote="Be yourself; everyone else is already taken.", author="Oscar Wilde", length=56, tags=["inspiration", "life"]),
            Quote(id=2, quote="The only way to do great work is to love what you do.", author="Steve Jobs", length=60, tags=["work", "passion"]),
            Quote(id=3, quote="Life is what happens to you while you're busy making other plans.", author="John Lennon", length=73, tags=["life", "wisdom"]),
            Quote(id=4, quote="The future belongs to those who believe in the beauty of their dreams.", author="Eleanor Roosevelt", length=85, tags=["inspiration", "dreams"]),
            Quote(id=5, quote="It is during our darkest moments that we must focus to see the light.", author="Aristotle", length=75, tags=["inspiration", "motivation"]),
            Quote(id=6, quote="Success is not final, failure is not fatal: it is the courage to continue that counts.", author="Winston Churchill", length=95, tags=["success", "motivation"]),
            Quote(id=7, quote="The way to get started is to quit talking and begin doing.", author="Walt Disney", length=65, tags=["action", "motivation"]),
            Quote(id=8, quote="Don't be afraid to give up the good to go for the great.", author="John D. Rockefeller", length=65, tags=["success", "courage"]),
            Quote(id=9, quote="The only impossible journey is the one you never begin.", author="Tony Robbins", length=67, tags=["motivation", "wisdom"]),
            Quote(id=10, quote="In the middle of difficulty lies opportunity.", author="Albert Einstein", length=55, tags=["wisdom", "motivation"]),
            Quote(id=11, quote="The way to get started is to quit talking and begin doing.", author="Walt Disney", length=65, tags=["action", "motivation"]),
            Quote(id=12, quote="Never let the fear of striking out keep you from playing the game.", author="Babe Ruth", length=73, tags=["wisdom", "courage"]),
            Quote(id=13, quote="The future belongs to those who believe in the beauty of their dreams.", author="Eleanor Roosevelt", length=85, tags=["inspiration", "dreams"]),
            Quote(id=14, quote="It is during our darkest moments that we must focus to see the light.", author="Aristotle", length=75, tags=["inspiration", "motivation"]),
            Quote(id=15, quote="Success is not final, failure is not fatal: it is the courage to continue that counts.", author="Winston Churchill", length=95, tags=["success", "motivation"]),
        ]
        
        self.sample_authors = {
            "Oscar Wilde": 15,
            "Steve Jobs": 12,
            "John Lennon": 8,
            "Eleanor Roosevelt": 20,
            "Aristotle": 18,
            "Winston Churchill": 10,
            "Walt Disney": 7,
            "John D. Rockefeller": 5,
            "Tony Robbins": 12,
            "Albert Einstein": 15,
            "Babe Ruth": 8
        }
        
        self.sample_tags = [
            "inspiration", "life", "work", "passion", "success", 
            "motivation", "wisdom", "humor", "love", "friendship",
            "dreams", "action", "courage"
        ]
    
    async def get_random_quotes(
        self,
        max_length: Optional[int] = None,
        min_length: Optional[int] = None,
        tags: Optional[str] = None,
        authors: Optional[str] = None,
        count: int = 1
    ) -> List[Quote]:
        """Получить случайные цитаты с фильтрацией"""
        
        # Фильтруем цитаты
        filtered_quotes = self.sample_quotes.copy()
        
        if max_length:
            filtered_quotes = [q for q in filtered_quotes if q.length <= max_length]
        
        if min_length:
            filtered_quotes = [q for q in filtered_quotes if q.length >= min_length]
        
        if tags:
            tag_list = [t.strip().lower() for t in tags.split(",")]
            filtered_quotes = [q for q in filtered_quotes if any(tag in [t.lower() for t in q.tags] for tag in tag_list)]
        
        if authors:
            author_list = [a.strip() for a in authors.split(",")]
            filtered_quotes = [q for q in filtered_quotes if q.author in author_list]
        
        # Выбираем случайные цитаты
        if not filtered_quotes:
            return []
        
        selected_quotes = random.sample(filtered_quotes, min(count, len(filtered_quotes)))
        return selected_quotes
    
    async def get_authors(self) -> Dict[str, int]:
        """Получить список авторов с количеством цитат"""
        return self.sample_authors
    
    async def get_tags(self) -> List[str]:
        """Получить список доступных тегов"""
        return self.sample_tags
    
    async def get_quote_by_id(self, quote_id: int) -> Optional[Quote]:
        """Получить цитату по ID"""
        for quote in self.sample_quotes:
            if quote.id == quote_id:
                return quote
        return None


class RateLimitService:
    """Сервис для rate limiting"""
    
    def __init__(self):
        # Простая реализация rate limiting в памяти
        # В реальном приложении используйте Redis
        self.request_counts = {}
    
    async def check_rate_limit(self) -> bool:
        """Проверить rate limit"""
        # В реальном приложении здесь будет проверка через Redis
        # Пока возвращаем True для простоты
        return True
    
    async def increment_request_count(self, client_ip: str) -> None:
        """Увеличить счётчик запросов для клиента"""
        # В реальном приложении здесь будет обновление в Redis
        pass
