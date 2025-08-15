from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)  # allow frontend to call backend

students = []  # store students in memory

@app.route('/add', methods=['POST'])
def add_student():
    data = request.json
    name = data.get("name")
    idno = data.get("idno")
    if not name or not idno:
        return jsonify({"error": "Missing name or idno"}), 400
    students.append({"name": name, "idno": idno})
    return jsonify({"message": "Student added successfully"}), 201

@app.route('/students', methods=['GET'])
def get_students():
    return jsonify(students), 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)

