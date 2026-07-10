from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


class Student(BaseModel):
    name: str
    age: int
    id: int


students = []


@app.get("/")
async def root():
    return {"message": "running"}


@app.post("/students")
async def create_student(student: Student):
    students.append(student)
    return {"message": "Student created successfully", "student": student}


@app.get("/students")
async def get_students():
    return {"students": students}

@app.get("/students/{student_id}")
async def get_student(student_id: int):
    for student in students:
        if student.id == student_id:
            return {"student": student}
    return {"message": "Student not found"}

@app.put("/students/{student_id}")
async def update_student(student_id: int, updated_student: Student):
    for i, student in enumerate(students):
        if student.id == student_id:
            students[i] = updated_student
            return {"message": "Student updated successfully", "student": updated_student}
    return {"message": "Student not found"}

@app.delete("/students/{student_id}")
async def delete_student(student_id: int):
    for i, student in enumerate(students):
        if student.id == student_id:
            students.pop(i)
            return {"message": "Student deleted successfully"}
    return {"message": "Student not found"}