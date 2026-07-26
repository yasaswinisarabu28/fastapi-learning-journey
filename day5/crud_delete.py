from fastapi import FastAPI,HTTPException
from pydantic import BaseModel

app=FastAPI()

class Student(BaseModel):
        name:str
        branch:str
        rank:int

students = {
    1: Student(name="Rahul", branch="CSE", rank=101),
    2: Student(name="Anjali", branch="ECE", rank=102),
    3: Student(name="Ravi", branch="IT", rank=103)
}

@app.delete("/students/{id}")
def delete_student(id: int):

    if id not in students:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    deleted_student = students.pop(id)

    return {
        "message": "Student deleted successfully",
        "deleted_student": deleted_student
    }