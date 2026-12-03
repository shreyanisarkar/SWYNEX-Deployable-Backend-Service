
from flask import Flask, request, jsonify
from flask_cors import CORS
import sqlite3

app = Flask(__name__)
CORS(app)

DATABASE = "students.db"


# Connect to database
def get_db_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


# Create database and sample data
def initialize_database():
    conn = get_db_connection()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            course TEXT NOT NULL,
            year INTEGER NOT NULL
        )
    """)

    # Insert sample data only if the table is empty
    count = conn.execute(
        "SELECT COUNT(*) FROM students"
    ).fetchone()[0]

    if count == 0:
        sample_students = [
            ("Rahul Sharma", "rahul@gmail.com", "CSE", 3),
            ("Priya Das", "priya@gmail.com", "IT", 2),
            ("Amit Roy", "amit@gmail.com", "ECE", 4)
        ]

        conn.executemany("""
            INSERT INTO students (name, email, course, year)
            VALUES (?, ?, ?, ?)
        """, sample_students)

    conn.commit()
    conn.close()


# Home route
@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "message": "Welcome to SWYNEX Student Management API",
        "status": "Running"
    })


# Health check API
@app.route("/api/health", methods=["GET"])
def health():
    return jsonify({
        "status": "healthy",
        "message": "Backend service is running"
    })


# Get all students
@app.route("/api/students", methods=["GET"])
def get_students():
    conn = get_db_connection()

    students = conn.execute(
        "SELECT * FROM students"
    ).fetchall()

    conn.close()

    return jsonify([dict(student) for student in students]), 200


# Add a new student
@app.route("/api/students", methods=["POST"])
def add_student():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "Valid JSON object required"}), 400

    required_fields = ["name", "email", "course", "year"]

    for field in required_fields:
        if field not in data or data[field] in (None, ""):
            return jsonify({
                "error": f"{field} is required"
            }), 400

    if not isinstance(data["year"], int) or isinstance(data["year"], bool) or data["year"] < 1:
        return jsonify({"error": "Year must be a positive integer"}), 400

    try:
        conn = get_db_connection()

        cursor = conn.execute("""
            INSERT INTO students (name, email, course, year)
            VALUES (?, ?, ?, ?)
        """, (
            data["name"].strip(),
            data["email"].strip(),
            data["course"].strip(),
            data["year"]
        ))

        conn.commit()
        student_id = cursor.lastrowid
        conn.close()

        return jsonify({
            "message": "Student added successfully",
            "student_id": student_id
        }), 201

    except sqlite3.IntegrityError:
        return jsonify({"error": "Email already exists"}), 409


# Get student by ID
@app.route("/api/students/<int:student_id>", methods=["GET"])
def get_student(student_id):
    conn = get_db_connection()

    student = conn.execute(
        "SELECT * FROM students WHERE id = ?",
        (student_id,)
    ).fetchone()

    conn.close()

    if student is None:
        return jsonify({"error": "Student not found"}), 404

    return jsonify(dict(student)), 200


# Update student details
@app.route("/api/students/<int:student_id>", methods=["PUT"])
def update_student(student_id):
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "Valid JSON object required"}), 400

    required_fields = ["name", "email", "course", "year"]

    for field in required_fields:
        if field not in data or data[field] in (None, ""):
            return jsonify({
                "error": f"{field} is required"
            }), 400

    if not isinstance(data["year"], int) or isinstance(data["year"], bool) or data["year"] < 1:
        return jsonify({"error": "Year must be a positive integer"}), 400

    conn = get_db_connection()

    try:
        cursor = conn.execute("""
            UPDATE students
            SET name = ?, email = ?, course = ?, year = ?
            WHERE id = ?
        """, (
            data["name"].strip(),
            data["email"].strip(),
            data["course"].strip(),
            data["year"],
            student_id
        ))

        conn.commit()

        if cursor.rowcount == 0:
            conn.close()
            return jsonify({"error": "Student not found"}), 404

        conn.close()

        return jsonify({
            "message": "Student updated successfully"
        }), 200

    except sqlite3.IntegrityError:
        conn.close()
        return jsonify({"error": "Email already exists"}), 409


# Delete student
@app.route("/api/students/<int:student_id>", methods=["DELETE"])
def delete_student(student_id):
    conn = get_db_connection()

    cursor = conn.execute(
        "DELETE FROM students WHERE id = ?",
        (student_id,)
    )

    conn.commit()
    conn.close()

    if cursor.rowcount == 0:
        return jsonify({"error": "Student not found"}), 404

    return jsonify({
        "message": "Student deleted successfully"
    }), 200


# Initialize database and start server
if __name__ == "__main__":
    initialize_database()

    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )
