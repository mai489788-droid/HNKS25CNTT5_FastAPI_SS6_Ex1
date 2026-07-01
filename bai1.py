from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional

app = FastAPI()

courses = [
    {"id": 1, "code": "PY101", "name": "Python Basic", "duration": 30, "fee": 3000000},
    {"id": 2, "code": "API101", "name": "FastAPI Basic", "duration": 24, "fee": 2500000},
    {"id": 3, "code": "JV101", "name": "Java Basic", "duration": 40, "fee": 4000000}
]

class Course(BaseModel):
    code: str
    name: str
    duration: int
    fee: float

@app.post("/courses")
def create_course(course: Course):
    for c in courses:
        if c["code"] == course.code:
            return {"message": "Code already exists"}
    
    new_course = course.dict()
    new_course["id"] = len(courses) + 1
    courses.append(new_course)
    return new_course

@app.get("/courses")
def get_courses(keyword: Optional[str] = None, min_fee: Optional[float] = None):
    if not keyword and min_fee is None:
        return courses
    
    result = []
    for c in courses:
        if keyword and (keyword.lower() in c["name"].lower()):
            result.append(c)
        elif min_fee and c["fee"] >= min_fee:
            result.append(c)
            
    return result

@app.get("/courses/{course_id}")
def get_course(course_id: int):
    for c in courses:
        if c["id"] == course_id:
            return c
    return {"message": "Course not found"}

@app.put("/courses/{course_id}")
def update_course(course_id: int, course: Course):
    for c in courses:
        if c["id"] == course_id:
            c.update(course.dict())
            return c
    return {"message": "Course not found"}

@app.delete("/courses/{course_id}")
def delete_course(course_id: int):
    for i in range(len(courses)):
        if courses[i]["id"] == course_id:
            return courses.pop(i)
    return {"message": "Course not found"}