
from fastapi import FastAPI

app = FastAPI(title="Student API")

students = [
    {"id": 1, "name": "Anu", "department": "CSE"},
    {"id": 2, "name": "Ravi", "department": "ECE"},
    {"id": 3, "name": "Priya", "department": "CSE"}
]

@app.get("/")
def home():
    return {"message": "Welcome to Student API"}

@app.get("/students")
def get_students():
    return students

@app.get("/students/{student_id}")
def get_student(student_id: int):
    for student in students:
        if student["id"] == student_id:
            return student
    return {"message": "Student not found"}

@app.post("/students")
def add_student(student: dict):
    students.append(student)
    return {"message": "Student added", "student": student}
