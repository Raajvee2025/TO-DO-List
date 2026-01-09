from flask import Flask, request, jsonify
import mysql.connector

app = Flask(__name__)

db = mysql.connector.connect(
    host="localhost",
    user="your_user",
    password="your_password",
    database="todo_db"
)

cursor = db.cursor(dictionary=True)

@app.route("/todos", methods=["GET"])
def get_todos():
    cursor.execute("SELECT * FROM todos")
    return jsonify(cursor.fetchall())

@app.route("/todos", methods=["POST"])
def add_todo():
    data = request.json
    cursor.execute(
        "INSERT INTO todos (title, completed) VALUES (%s, %s)",
        (data["title"], False)
    )
    db.commit()
    return jsonify({"message": "Added"})

@app.route("/todos/<int:id>", methods=["PUT"])
def update_todo(id):
    data = request.json
    cursor.execute(
        "UPDATE todos SET completed=%s WHERE id=%s",
        (data["completed"], id)
    )
    db.commit()
    return jsonify({"message": "Updated"})

@app.route("/todos/<int:id>", methods=["DELETE"])
def delete_todo(id):
    cursor.execute("DELETE FROM todos WHERE id=%s", (id,))
    db.commit()
    return jsonify({"message": "Deleted"})

app.run(debug=True)



