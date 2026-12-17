import os
from flask import Flask, request, jsonify
import mysql.connector

app = Flask(__name__)


def get_db_connection():
    return mysql.connector.connect(
        host=os.environ.get("DB_HOST", "db"),
        user=os.environ.get("DB_USER", "taskuser"),
        password=os.environ.get("DB_PASSWORD", "taskpass"),
        database=os.environ.get("DB_NAME", "taskdb"),
    )


def init_db():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id INT AUTO_INCREMENT PRIMARY KEY,
            title VARCHAR(255) NOT NULL
        )
    """)
    conn.commit()
    cursor.close()
    conn.close()


@app.route('/')
def home():
    init_db()
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM tasks")
    count = cursor.fetchone()[0]
    cursor.close()
    conn.close()
    return jsonify({"message": "Task Tracker API is running with MySQL", "total_tasks": count})


@app.route('/tasks', methods=['GET'])
def get_tasks():
    init_db()
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT id, title FROM tasks")
    rows = cursor.fetchall()
    cursor.close()
    conn.close()
    return jsonify({"tasks": rows})


@app.route('/tasks', methods=['POST'])
def add_task():
    data = request.get_json() or {}
    title = data.get("title")
    if not title:
        return jsonify({"error": "Task title is required"}), 400
    init_db()
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO tasks (title) VALUES (%s)", (title,))
    conn.commit()
    new_id = cursor.lastrowid
    cursor.close()
    conn.close()
    return jsonify({"id": new_id, "title": title}), 201


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
