from flask import Flask, jsonify, request
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

todos = [
    {"id": 1, "title": "Buy groceries", "completed": False},
    {"id": 2, "title": "Do laundry", "completed": True}
]

@app.route("/api/todos", methods=["GET"])
def fetch_all_todos():
    return jsonify(todos)

@app.route("/api/todos", methods=["POST"])
def add_todo():
    req = request.get_json()

    if not req or "title" not in req:
        return jsonify({"error": "Title er påkrævet"}), 400

    new_todo = {
        "id": len(todos) + 1,
        "title": req["title"],
        "completed": False
    }

    todos.append(new_todo)
    return jsonify(new_todo), 201

@app.route("/api/todos/<int:id>", methods=["GET"])
def specific_todo(id):
    for todo in todos:
        if todo["id"] == id:
            return jsonify(todo), 200
    return jsonify({"error":"Todo ikke fundet"}), 404
    
@app.route("/api/todos/<int:id>", methods=["PUT"])
def update_todo(id):
    req = request.get_json()

    if not req or "title" not in req:
        return jsonify({"error": "Title er påkrævet"}), 400
    
    for todo in todos:
        if todo["id"] == id:
            todo["title"] = req["title"]
            todo["completed"] = req["completed"]
            return jsonify(todo), 200
      
    return jsonify({"error":"Todo findes ikke"}), 404

@app.route("/api/todos/<int:id>", methods=["DELETE"])
def delete_todo(id):
    for todo in todos:
        if todo["id"] == id:
            todos.remove(todo)
            return jsonify({"message": "Todo slettet"}), 200
    return jsonify({"error":"Fejl"}), 404


if __name__ == "__main__":
    app.run(debug=True, port=3000, host="0.0.0.0")