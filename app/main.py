from fastapi import FastAPI

app = FastAPI(title="Система учёта заявок", version="0.1.0")


@app.get("/health")
def health():
    """Проверка работоспособности приложения."""
    return {"status": "ok"}
