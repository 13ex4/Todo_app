from flask import Flask, request, jsonify
from db import SessionLocal, engine
from models import Base, Todo

app = Flask(__name__)

# создаем таблицы
Base.metadata.create_all(bind=engine)

@app.route("/todos", methods=["GET"])
def get_todos():
    db = SessionLocal()
    todos = db.query(Todo).all()
    return jsonify([{"id": t.id, "title": t.title} for t in todos])

@app.route("/todos", methods=["POST"])
def create_todo():
    db = SessionLocal()
    data = request.json
    todo = Todo(title=data["title"])
    db.add(todo)
    db.commit()
    return jsonify({"status": "created"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)