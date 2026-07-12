from fastapi import FastAPI
from pydantic import BaseModel
app=FastAPI()
class Student(BaseModel):
    name:str
    age:int
    branch:str
class book(BaseModel):
    book_name:str
    book_author:str
    book_cost:int
books={}
students={}
@app.post("/students")
def create_student(student:Student):
    student_id=len(students)+1
    students[student_id]=student
    return{
        "message":"student created successfully",
        "student_id":student_id,
        "student":student
    }
@app.post("/books")
def create_bookies(book_details:book):
    book_id=len(books)+1
    books[book_id]=book_details
    return{
        
        "message":"successfully entered the details",
        "book_id":book_id,
        "book_data":book_details
    }