# Middleware — промежуточные обработчики запросов
# Логируем все запросы и обрабатываем ошибки

import time
from datetime import datetime
from flask import request, jsonify


def setup_middleware(app):
    @app.before_request
    def log_request():
        # логируем каждый входящий запрос
        request.start_time = time.time()
        print(f"[{datetime.now().strftime('%H:%M:%S')}] "
              f"{request.method} {request.path}")

    @app.after_request
    def log_response(response):
        # логируем время обработки запроса
        if hasattr(request, 'start_time'):
            ms = round((time.time() - request.start_time) * 1000)
            print(f"  → {response.status_code} ({ms}мс)")
        return response

    @app.errorhandler(404)
    def not_found(e):
        return jsonify({"error": "Не найдено"}), 404

    @app.errorhandler(500)
    def server_error(e):
        return jsonify({"error": "Ошибка сервера"}), 500

    @app.errorhandler(400)
    def bad_request(e):
        return jsonify({"error": "Неверный запрос"}), 400