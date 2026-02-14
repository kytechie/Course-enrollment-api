from fastapi import APIRouter, HTTPException
from app.models import Course
from app.data import courses, course_id_counter

router = APIRouter()

@router.get("/courses")
def get_courses():
    return courses

@router.get("/courses/{course_id}")
def get_course(course_id: int):
    for course in courses:
        if course["id"] == course_id:
            return course
    raise HTTPException(status_code=404, detail="Course not found")

@router.post("/courses")
def create_course(course: Course):
    global course_id_counter
    # check unique code
    for c in courses:
        if c["code"] == course.code:
            raise HTTPException(status_code=400, detail="Course code must be unique")
    course.id = course_id_counter
    course_id_counter += 1
    courses.append(course.dict())
    return course
