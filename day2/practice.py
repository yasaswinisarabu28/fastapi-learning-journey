from fastapi import FastAPI
from pydantic import BaseModel

app=FastAPI()

class Employee(BaseModel):
    name:str
    core:str
    experience:int

@app.post("/employee")

def create_employee(employee:Employee):
    return{
        "message":"successful",
        "data":employee
    }
