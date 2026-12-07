from flask import Flask, jsonify
from app.requests import RequestService
from app.auth import authenticate

app = Flask(__name__)
service = RequestService()

@app.route("/")
def index():
    return "<h1>Система учёта заявок работает!</h1>"

@app.route("/requests")
def list_requests():
    items = [{"id": r.request_id, "student": r.student_name} for r in service.get_all()]
    return jsonify(items)

if __name__ == "__main__":
    app.run(debug=True)
