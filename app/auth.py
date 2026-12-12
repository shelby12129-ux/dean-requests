"""Модуль авторизации пользователей."""

import hashlib
import secrets
from dataclasses import dataclass
from typing import Optional

from app.validators import validate_non_empty


def _hash_password(password: str) -> str:
    """Возвращает SHA-256 хеш пароля."""
    return hashlib.sha256(password.encode("utf-8")).hexdigest()


@dataclass
class User:
    """Пользователь системы."""

    username: str
    role: str


_USERS = {
    "student1": {"password_hash": _hash_password("pass123"), "role": "student"},
    "employee1": {"password_hash": _hash_password("pass456"), "role": "employee"},
    "admin1": {"password_hash": _hash_password("admin789"), "role": "admin"},
}

_ACTIVE_SESSIONS: dict[str, User] = {}


def authenticate(username: str, password: str) -> Optional[User]:
    """Проверяет учётные данные."""
    if not username or not password:
        return None

    try:
        validate_non_empty(username, "username")
        validate_non_empty(password, "password")
    except ValueError:
        return None

    record = _USERS.get(username)
    if record is None or record["password_hash"] != _hash_password(password):
        return None
    return User(username=username, role=record["role"])


def create_session(user: User) -> str:
    """Создаёт криптостойкий токен сессии для пользователя."""
    token = secrets.token_hex(16)
    _ACTIVE_SESSIONS[token] = user
    return token


def get_user_by_token(token: Optional[str]) -> Optional[User]:
    """Возвращает пользователя по токену сессии или None."""
    if not token:
        return None
    return _ACTIVE_SESSIONS.get(token)


def has_access(user: User, resource: str) -> bool:
    """Проверяет доступ пользователя к ресурсу."""
    access_rules = {
        "student": ["view_own_requests", "create_request"],
        "employee": ["view_all_requests", "assign_executor", "close_request"],
        "admin": ["manage_users", "manage_dictionaries"],
    }
    return resource in access_rules.get(user.role, [])
