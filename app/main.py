from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI(title="Система учёта заявок", version="0.1.0")


@app.get("/health")
def health():
    """Проверка работоспособности приложения."""
    return {"status": "ok"}


@app.get("/", response_class=HTMLResponse)
def index():
    """Каркас веб-интерфейса (заглушка)."""
    return """
    <!doctype html>
    <html lang="ru">
    <head><meta charset="utf-8"><title>Заявки деканата — каркас</title></head>
    <body>
      <h1>Система учёта заявок — каркас прототипа</h1>
      <ul>
        <li>Создать заявку (заглушка)</li>
        <li>Список заявок (заглушка)</li>
        <li>Назначить исполнителя (заглушка)</li>
        <li>Отмена заявки (заглушка)</li>
      </ul>
    </body>
    </html>
    """
