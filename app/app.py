from flask import Flask, request, jsonify

app = Flask(__name__)
tasks = []

@app.route('/')
def home():
    return jsonify({"message": "Task Tracker API is running", "total_tasks": len(tasks)})

@app.route('/tasks', methods=['GET'])
def get_tasks():
    return jsonify({"tasks": tasks})

@app.route('/tasks', methods=['POST'])
def add_task():
    data = request.get_json() or {}
    title = data.get("title")
    if not title:
        return jsonify({"error": "Task title is required"}), 400
    task = {"id": len(tasks) + 1, "title": title}
    tasks.append(task)
    return jsonify(task), 201

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
