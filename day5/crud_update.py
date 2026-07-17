from fastapi import FastAPI,HTTPException
from pydantic import BaseModel
app=FastAPI()

class Student(BaseModel):
  name:str
  branch:str
  rank:int

students={}

@app.post("/students")
def sending_details(student:Student):
    id=len(students)+1
    students[id]=student
    return{
        "message":"succesfully created",
        "id":id
    }

@app.put("/students/{id}")
def updations(id:int ,student:Student):
    if id not in students:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )
    students[id]=student

    return{
        "message":"successfully updated",
        "student":students[id]
    }


@app.get("/studentslist")
def get_all_students():
    return students

@app.get("/student/{id}")
def studentsbylist(id:int):
   
      if id not in students:
          raise HTTPException(
              status_code=404,
              detail="student not found"
          )
      return students[id]
      
      
   

