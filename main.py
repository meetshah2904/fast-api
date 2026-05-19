from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# routing
@app.get("/")
def read_root():
    return {"Message": "Hello Meet"}

@app.get("/greet")
def greet():
    return {"Message": "Hello Meet, Welcome to FastAPI"}

@app.get("/greet/{name}")
def greet_name(name: str, age: int):
    return {"Message": f"Hello {name}, you are {age} years old!"}

class Student(BaseModel):
    name: str
    age: int
    grade: str

@app.post("/create_student")
def create_student(student: Student):
    return {
        "Name":student.name,
        "Age":student.age,
        "Grade":student.grade
    }