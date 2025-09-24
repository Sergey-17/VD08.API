#!/usr/bin/env python3
"""
Простой HTTP сервер для просмотра Swagger UI
Запуск: python swagger_server.py
"""

import http.server
import socketserver
import webbrowser
import json
import os
from urllib.parse import urlparse, parse_qs

class SwaggerHandler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        # Если запрашивается корневая страница, показываем Swagger UI
        if self.path == '/' or self.path == '/index.html':
            self.send_response(200)
            self.send_header('Content-type', 'text/html; charset=utf-8')
            self.end_headers()
            
            # Читаем HTML файл
            try:
                with open('swagger-ui.html', 'r', encoding='utf-8') as f:
                    html_content = f.read()
                self.wfile.write(html_content.encode('utf-8'))
            except FileNotFoundError:
                self.wfile.write('<h1>Файл swagger-ui.html не найден!</h1>'.encode('utf-8'))
        else:
            # Для остальных запросов используем стандартный обработчик
            super().do_GET()

def main():
    PORT = 8080
    
    # Проверяем наличие необходимых файлов
    if not os.path.exists('openapi.json'):
        print("❌ Файл openapi.json не найден!")
        return
    
    if not os.path.exists('swagger-ui.html'):
        print("❌ Файл swagger-ui.html не найден!")
        return
    
    # Запускаем сервер
    with socketserver.TCPServer(("", PORT), SwaggerHandler) as httpd:
        print(f"🚀 Swagger UI сервер запущен на http://localhost:{PORT}")
        print("📖 Откройте браузер и перейдите по ссылке выше")
        print("🛑 Для остановки нажмите Ctrl+C")
        
        # Автоматически открываем браузер
        try:
            webbrowser.open(f'http://localhost:{PORT}')
        except:
            pass
        
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\n👋 Сервер остановлен")

if __name__ == "__main__":
    main()
