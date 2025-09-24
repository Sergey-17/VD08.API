#!/usr/bin/env python3
"""
Простой HTTP сервер для фронтенда QuoteSlate
Запускает статический сервер для разработки
"""

import http.server
import socketserver
import webbrowser
import os
import sys
from pathlib import Path

def main():
    # Порт для фронтенда
    PORT = 3000
    
    # Директория фронтенда
    frontend_dir = Path(__file__).parent / "frontend"
    
    if not frontend_dir.exists():
        print(f"❌ Директория фронтенда не найдена: {frontend_dir}")
        print("Убедитесь, что вы запускаете скрипт из корневой папки проекта")
        sys.exit(1)
    
    # Переходим в директорию фронтенда
    os.chdir(frontend_dir)
    
    # Создаем HTTP сервер
    Handler = http.server.SimpleHTTPRequestHandler
    
    try:
        with socketserver.TCPServer(("", PORT), Handler) as httpd:
            print(f"🚀 Фронтенд QuoteSlate запущен!")
            print(f"📱 Адрес: http://localhost:{PORT}")
            print(f"📁 Директория: {frontend_dir}")
            print(f"🔗 API должен быть доступен по адресу: http://localhost:8003")
            print(f"\n💡 Советы:")
            print(f"   - Убедитесь, что API запущен на порту 8003")
            print(f"   - Откройте браузер и перейдите по адресу выше")
            print(f"   - Нажмите Ctrl+C для остановки сервера")
            print(f"\n⏳ Запуск сервера...")
            
            # Автоматически открываем браузер
            try:
                webbrowser.open(f"http://localhost:{PORT}")
                print(f"🌐 Браузер открыт автоматически")
            except Exception as e:
                print(f"⚠️  Не удалось открыть браузер автоматически: {e}")
            
            httpd.serve_forever()
            
    except KeyboardInterrupt:
        print(f"\n👋 Сервер остановлен")
    except OSError as e:
        if e.errno == 10048:  # Port already in use
            print(f"❌ Порт {PORT} уже используется")
            print(f"💡 Попробуйте другой порт или остановите другой сервер")
        else:
            print(f"❌ Ошибка запуска сервера: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
