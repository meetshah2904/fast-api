from fastapi import FastAPI, status
from fastapi.exceptions import HTTPException
from pydantic import BaseModel

students = [
    {
        "id":1,
        "name":"ABC",
        "grade":"A+"
    },
    {
        "id":2,
        "name":"DEF",
        "grade":"B+"
    },
    {
        "id":3,
        "name":"GHI",
        "grade":"C+"
    },

]

app = FastAPI()

@app.get("/student")
def getstudent():
    return students

@app.get("/student/{id}")
def getstudentbyid(id:int):
    for student in students:
        if student["id"] == id:
            return student
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Student not found")

class student(BaseModel):
    id:int
    name:str
    grade:str

#Create
@app.post("/student")
def create_student(student:student):
    new_student = student.model_dump()
    students.append(new_student)
    return new_student

# Update
class update_student(BaseModel):
    name:str
    grade:str

@app.put("/student/{id}")
def update_student(id:int, student:update_student):
    for s in students:
        if s["id"] == id:
            s["name"] = student.name
            s["grade"] = student.grade
            return s
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Student not found")

# Delete
@app.delete("/student/{id}")
def delete_student(id:int):
    for s in students:
        if s["id"] == id:
            students.remove(s)
            return {"message":"Student deleted successfully"}
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Student not found")