"""Точка входа веб-приложения «Заявки деканата»."""

from flask import Flask, jsonify, request

from app.auth import authenticate, create_session, get_user_by_token, has_access
from app.requests import RequestService

app = Flask(__name__)
service = RequestService()

@app.route("/")
def index():
    """Главная страница приложения."""
    return "<h1>Система учёта заявок работает!</h1>"

@app.route("/login", methods=["POST"])
def login():
    """Авторизация пользователя и выдача токена сессии."""
    data = request.get_json(silent=True) or {}
    user = authenticate(data.get("username", ""), data.get("password", ""))
    if user is None:
        return jsonify({"error": "Неверный логин или пароль"}), 401
    token = create_session(user)
    return jsonify({"token": token, "role": user.role})

@app.route("/requests")
def list_requests():
    """Возвращает список заявок только авторизованному пользователю."""
    token = request.headers.get("Authorization", "").replace("Bearer ", "")
    user = get_user_by_token(token)
    if user is None or not has_access(user, "view_all_requests"):
        return jsonify({"error": "Доступ запрещён: требуется авторизация"}), 401

    items = [{"id": r.request_id, "student": r.student_name} for r in service.get_all()]
    return jsonify(items)

if __name__ == "__main__":
    app.run(debug=False)
