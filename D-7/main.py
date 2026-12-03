
import sqlite3
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(title="Student Management API - Day 7")

DB_NAME = "students.db"

def get_connection():
    return sqlite3.connect(DB_NAME)

# Create database table
with get_connection() as conn:
    conn.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            department TEXT NOT NULL,
            marks REAL NOT NULL
        )
    """)

# Input validation
class Student(BaseModel):
    name: str = Field(min_length=2, max_length=50)
    department: str = Field(min_length=2, max_length=30)
    marks: float = Field(ge=0, le=100)

# Add student
@app.post("/students", status_code=201)
def add_student(student: Student):
    with get_connection() as conn:
        cursor = conn.execute(
            "INSERT INTO students (name, department, marks) VALUES (?, ?, ?)",
            (student.name, student.department, student.marks)
        )
        student_id = cursor.lastrowid

    return {"message": "Student added", "id": student_id}

# Get all students
@app.get("/students")
def get_students():
    with get_connection() as conn:
        rows = conn.execute("SELECT * FROM students").fetchall()

    return [
        {"id": r[0], "name": r[1], "department": r[2], "marks": r[3]}
        for r in rows
    ]

# Get one student
@app.get("/students/{student_id}")
def get_student(student_id: int):
    with get_connection() as conn:
        row = conn.execute(
            "SELECT * FROM students WHERE id = ?", (student_id,)
        ).fetchone()

    if row is None:
        raise HTTPException(status_code=404, detail="Student not found")

    return {"id": row[0], "name": row[1], "department": row[2], "marks": row[3]}

# Search by department
@app.get("/search")
def search_students(department: str):
    with get_connection() as conn:
        rows = conn.execute(
            "SELECT * FROM students WHERE department = ?",
            (department,)
        ).fetchall()

    return [
        {"id": r[0], "name": r[1], "department": r[2], "marks": r[3]}
        for r in rows
    ]

# Update student
@app.put("/students/{student_id}")
def update_student(student_id: int, student: Student):
    with get_connection() as conn:
        cursor = conn.execute(
            """UPDATE students
               SET name=?, department=?, marks=?
               WHERE id=?""",
            (student.name, student.department, student.marks, student_id)
        )

    if cursor.rowcount == 0:
        raise HTTPException(status_code=404, detail="Student not found")

    return {"message": "Student updated"}

# Delete student
@app.delete("/students/{student_id}")
def delete_student(student_id: int):
    with get_connection() as conn:
        cursor = conn.execute(
            "DELETE FROM students WHERE id=?", (student_id,)
        )

    if cursor.rowcount == 0:
        raise HTTPException(status_code=404, detail="Student not found")

    return {"message": "Student deleted"}
