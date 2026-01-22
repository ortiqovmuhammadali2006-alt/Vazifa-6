from fastapi import FastAPI,Path,Body
from typing import Annotated
from pydantic import Field
import uvicorn
import json


app = FastAPI(title="Aboute Students")

@app.get("/",summary="Bosh sahifa")
def homepage() -> dict:
    return {"message" : "Hush kelibsiz"}

#================================SEE========================================

@app.get("/students/",summary="Barcha studentlar ro'yhati")
def all_students() -> list:
    with open("students.json",mode="r",encoding="utf-8") as file:
        data = json.load(file)

        return data
    
#==============================SEARCH=======================================

@app.get("/students/{student_id}",summary="Bir Studentni id si orqali qidirish")
def search_student(student_id: Annotated[int, Path(ge=1,le=30)]):
    with open("students.json", mode="r", encoding="utf-8") as file:
        data = json.load(file)

    for student in data:
        if student.get("id") == student_id:
            return student
        

@app.get("/students/manzil/{viloyat_name}",summary="Talabalani manzili boyicha qidirish")
def search_viloyat(viloyat_name:Annotated[str,Field(max_length=100)]) -> dict:
    with open("students.json",mode="r",encoding="utf-8") as file:
        data = json.load(file)

    for student in data:
        if student.get("viloyat") == viloyat_name:
            return student        


        
#=============================ADD======================================
@app.post("/students/",summary="Yangi bir student qo'shish")
def add_student(
    name : Annotated[str,Field(max_length=50)],
    age : Annotated[int,Field(ge=18,le=40)],
    faculty : Annotated[str,Field(max_length=150)],
    course : Annotated[int,Field(ge=1,le=6)],
    gpa : Annotated[float,Field(ge=0.0,le=5.0)],
    viloyat : Annotated[str,Field(max_length=100)]) :
    with open("students.json",mode="r",encoding="utf-8") as file:
        data = json.load(file) 

    data.append(
        {
            "id" : len(data) + 1,
            "name" : name.capitalize(),
            "age" : age,
            "faculty" : faculty.capitalize(),
            "course" : course,
            "gpa" : gpa,
            "viloyat" : viloyat.capitalize()
        }
    )

    with open("students.json",mode="w",encoding="utf-8") as file:
        json.dump(data,file,indent=4)

    return {"message" : "Student successfully joins students"}

#==========================DELETE==========================================
@app.delete("/students/{student_id}",summary="Bir studentni id si orqali o'chirish")
def delete_student(student_id : Annotated[int,Path(gt=1,le=30)]):
    with open("students.json",mode="r",encoding="utf-8") as file:
        data = json.load(file)


    for student in data:
        if student.get("id") == student_id:
            data.remove(student)

            return {"message" : "The student was removed from the list of successful students"}


if __name__ == "__main__":
    uvicorn.run(app,port=8000)