from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Student(BaseModel):
    name: str
    age: int

students = []

@app.post("/students")
async def create_student(student: Student):
    students.append(student)
    return {"message": "Student created successfully", "student": student}

@app.get("/students")
async def get_students():
    return {"students": students}