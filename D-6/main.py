
import sqlite3
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Student Management API")

# Create database and table
def get_connection():
    return sqlite3.connect("students.db")

with get_connection() as conn:
    conn.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            department TEXT NOT NULL,
            marks REAL NOT NULL
        )
    """)

class Student(BaseModel):
    name: str
    department: str
    marks: float

# CREATE - Add student
@app.post("/students")
def add_student(student: Student):
    with get_connection() as conn:
        cursor = conn.execute(
            "INSERT INTO students (name, department, marks) VALUES (?, ?, ?)",
            (student.name, student.department, student.marks)
        )
        student_id = cursor.lastrowid

    return {"message": "Student added", "id": student_id}

# READ - Get all students
@app.get("/students")
def get_students():
    with get_connection() as conn:
        rows = conn.execute(
            "SELECT * FROM students"
        ).fetchall()

    return [
        {
            "id": row[0],
            "name": row[1],
            "department": row[2],
            "marks": row[3]
        }
        for row in rows
    ]

# READ - Get one student
@app.get("/students/{student_id}")
def get_student(student_id: int):
    with get_connection() as conn:
        row = conn.execute(
            "SELECT * FROM students WHERE id = ?",
            (student_id,)
        ).fetchone()

    if row is None:
        return {"message": "Student not found"}

    return {
        "id": row[0],
        "name": row[1],
        "department": row[2],
        "marks": row[3]
    }

# UPDATE - Update student
@app.put("/students/{student_id}")
def update_student(student_id: int, student: Student):
    with get_connection() as conn:
        cursor = conn.execute(
            """UPDATE students
               SET name = ?, department = ?, marks = ?
               WHERE id = ?""",
            (student.name, student.department, student.marks, student_id)
        )

    if cursor.rowcount == 0:
        return {"message": "Student not found"}

    return {"message": "Student updated"}

# DELETE - Delete student
@app.delete("/students/{student_id}")
def delete_student(student_id: int):
    with get_connection() as conn:
        cursor = conn.execute(
            "DELETE FROM students WHERE id = ?",
            (student_id,)
        )

    if cursor.rowcount == 0:
        return {"message": "Student not found"}

    return {"message": "Student deleted"}
