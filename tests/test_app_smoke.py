"""Smoke-тесты каркаса приложения (ЛР-06)."""
from app.main import app


def test_index_returns_200():
    client = app.test_client()
    response = client.get("/")
    assert response.status_code == 200


def test_index_contains_title():
    client = app.test_client()
    response = client.get("/")
    assert "Заявки деканата" in response.get_data(as_text=True)
