from typing import List, Optional

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


class Student(BaseModel):
    name: str
    age: int
    id: int
    city: str


students: List[Student] = [
    Student(name="Sarthak", age=19, id=1, city="Mumbai"),
    Student(name="Siddhesh", age=20, id=2, city="Virar"),
    Student(name="Gaurav", age=20, id=3, city="Mumbai"),
    Student(name="Rohit", age=20, id=4, city="Delhi"),
    Student(name="Zahir", age=21, id=5, city="Pune"),
]


@app.get("/")
async def root():
    return {"message": "running"}


@app.post("/students")
async def create_student(student: Student):
    students.append(student)
    return {"message": "Student created successfully", "student": student}


@app.get("/students")
async def get_students(city: Optional[str] = None, age: Optional[int] = None):
    if city is None and age is None:
        return {"students": students}

    filtered = [
        student
        for student in students
        if (city is None or student.city == city)
        and (age is None or student.age == age)
    ]
    return {"students": filtered}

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
