from fastapi import FastAPI
from fastapi import status
from pydantic import BaseModel
app=FastAPI()

class Student(BaseModel):
    name:str
    branch:str
    age:int

class StudentResponse(BaseModel):
    name: str
    branch: str

@app.post("/students",
          response_model=StudentResponse,
          status_code=status.HTTP_201_CREATED)
def create_student(student:Student):
    return student


