from fastapi import FastAPI
from fastapi import HTTPException
app=FastAPI()
students={
    1:"yashu",
    2:"ashu",
    3:"hmn"
}
@app.get("/students/{student_id}")
def get_students(student_id:int):

    if student_id not in students:
        raise HTTPException(
            status_code=404,
            detail="student not found"
        )
    return{
        "id":student_id,
        "name":students[student_id]
    }

