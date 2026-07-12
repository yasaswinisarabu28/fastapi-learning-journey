from fastapi import FastAPI,HTTPException
from pydantic import BaseModel
app=FastAPI()
class Student(BaseModel):
    name:str
    age:int
    branch:str
students={
    1: Student(name="Rahul", age=20, branch="CSE"),
    2: Student(name="Anjali", age=21, branch="ECE"),
    3: Student(name="Ravi", age=22, branch="IT")
}
@app.get("/students")
def read_students():
    return students

@app.get("/students/{id}")
def read_by_id(id:int):
    if id not in students:
        raise HTTPException(
            status_code=404,
            detail="student not found")
    return students[id]

