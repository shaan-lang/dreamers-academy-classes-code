from fastapi import FASTAPI
from pydantic import BaseModel

app = FASTAPI()
students = [
{
  "ID":1,
  "Name":"Shaan",
  "Age":23,
  "Course":"CSE",
},
  {
    "ID":2,
     "Name":"Rahim",
     "Age":24,
     "Course":"CSE"
  },
  {"ID":3,
    "Name":"Karim",
    "Age":25,
    "Course":"Fine Arts"
  }
  
]
class Item(BaseModel):
  ID:str
  Name:str
  Age:int
  Course:str



@app.get("/")
def read_root():
   return {"Hello":"World"}


@app.get("/studentinfo")
def get_student():
   return students


@app.get("/studentinfo/{student_id}")
def get_student(student_id:int):
   for student in students:
      if student["ID"]==student_id:
         return student



@app.post("/addstudent")
def add_student(student:Item):
   students.append(student.model_dump())
   return  students




@app.get('/studentinfo')
def get_student_by_course(course:str):
   for student in students:
      if student["Course"]==course:
         return student





