"""Тесты модуля валидации."""

import pytest
from datetime import date, timedelta

from app.validators import (
    is_valid_email,
    is_valid_group,
    is_valid_request_date,
    is_valid_description,
)


def test_valid_email():
    assert is_valid_email("student@example.com") is True
    assert is_valid_email("invalid-email") is False
    assert is_valid_email("") is False


def test_valid_group():
    assert is_valid_group("PI-211") is True
    assert is_valid_group("PI211") is False
    assert is_valid_group("") is False


def test_valid_request_date():
    today = date.today()
    assert is_valid_request_date(today) is True
    assert is_valid_request_date(today - timedelta(days=1)) is True
    assert is_valid_request_date(today + timedelta(days=1)) is False
    assert is_valid_request_date(today - timedelta(days=400)) is False


def test_valid_description():
    assert is_valid_description("Нужна справка") is True
    assert is_valid_description("") is False
    assert is_valid_description("   ") is False
    assert is_valid_description("а" * 501) is False
