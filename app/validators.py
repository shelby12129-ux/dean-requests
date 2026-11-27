"""Модуль валидации данных.

Содержит функции проверки корректности данных, вводимых пользователем.
Используется в модулях авторизации и работы с заявками.
"""

from datetime import date


def is_valid_email(email: str) -> bool:
    """Проверяет корректность email-адреса."""
    if not email or "@" not in email:
        return False
    local, domain = email.rsplit("@", 1)
    if not local or "." not in domain:
        return False
    return True


def is_valid_group(group: str) -> bool:
    """Проверяет формат группы (XX-XXX)."""
    if not group or len(group) != 6:
        return False
    parts = group.split("-")
    if len(parts) != 2:
        return False
    return parts[0].isalpha() and parts[1].isdigit()


def is_valid_request_date(request_date: date) -> bool:
    """Проверяет, что дата заявки не в будущем и не слишком старая."""
    today = date.today()
    if request_date > today:
        return False
    # Заявки старше 1 года считаются недействительными
    if (today - request_date).days > 365:
        return False
    return True


def is_valid_description(description: str) -> bool:
    """Проверяет описание заявки (не пустое, до 500 символов)."""
    if not description or not description.strip():
        return False
    if len(description) > 500:
        return False
    return True
