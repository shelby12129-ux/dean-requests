"""Smoke-тесты каркаса приложения (ЛР-06). FastAPI."""
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_app_created():
    assert app is not None
    assert app.title is not None


def test_openapi_available():
    response = client.get("/openapi.json")
    assert response.status_code == 200


def test_docs_available():
    response = client.get("/docs")
    assert response.status_code == 200
