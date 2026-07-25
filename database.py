from fastapi import FastAPI
from pydantic import BaseModel


model=FastAPI(title="Student Management System")



class Student(BaseModel):
    id:int
    name:str
    branch:str
    email:str
    mobile:int

@model.get("/")
def Home():
    return {"msg":"Welcome to the UNIVERSITY"}

s=[{"id":501,"name":"naveen","branch":"CSE","email":"aaaasdf@gmail.com","mobile":12345678},
   {"id":502,"name":"kamal","branch":"CSE","email":"shnmxz@gmail.com","mobile":23456778},
   {"id":503,"name":"srikesh","branch":"CSE","email":"ahiskjxzm@gmail.com","mobile":8764323},
   {"id":438,"name":"madhu","branch":"ECE","email":"posahasn@gmail.com","mobile":243567},
   {"id":329,"name":"barath","branch":"CSM","email":"pobaj@gmail.com","mobile":8934835},
   {"id":650,"name":"ananth","branch":"CIVIL","email":"fyahjs@gmail.com","mobile":257367892},
   {"id":230,"name":"Shyam","branch":"IT","email":"edfagvbm@gmail.com","mobile":36849022},
   {"id":231,"name":"vinay","branch":"IT","email":"tayhjnmz@gmail.com","mobile":1627829320},
   {"id":504,"name":"pavan","branch":"CSE","email":"hgfcvnz@gmail.com","mobile":53627892}]

@model.get("/s")
def students_data():
    return s

@model.get("/s/{st_id}")
def get_Student_data_by_id(st_id:int):
    for i in s:
        if i["id"]==st_id:
            return i
    return {"msg":"Student Not Found"}

@model.post("/s")
def add_student(student:Student):
    for st in s:
        if st["id"]==student.id:
            return {
                "message":"Student Already Exists"
            }

    s.append(student.dict())
    return {
        "message":"Student Added Successfully",
        "student":student
    }
@model.put("/s/{st_id}")
def update_student(st_id: int,updated_student:Student):
    for i, st in enumerate(s):
        if st["id"]==st_id:
            s[i]=updated_student.dict()
            return {
                "message":"Student Updated Successfully",
                "student":updated_student
            }
    return{"message":"Student Not Found"}

@model.delete("/s/{st_id}")
def delete_student(st_id: int):
    for i,std in enumerate(s):
        if std["id"]==st_id:
            deleted_student=s.pop(i)
            return {
                "message":"Student Deleted Successfully",
                "student":deleted_student
            }
    return {"message":"Student Not Found"}


