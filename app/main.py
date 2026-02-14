from fastapi import FastAPI
from pydantic import BaseModel, EmailStr
from typing import Literal

app = FastAPI(title="Course Enrollment API")

# -------------------
# USERS
# -------------------
users = []
user_id_counter = 1

class User(BaseModel):
    id: int | None = None
    name: str
    email: EmailStr
    role: Literal["student", "admin"]

@app.post("/users")
def create_user(user: User):
    global user_id_counter
    user.id = user_id_counter
    user_id_counter += 1
    users.append(user.dict())
    return user

@app.get("/users")
def get_users():
    return users


# -------------------
# COURSES
# -------------------
courses = []
course_id_counter = 1

class Course(BaseModel):
    id: int | None = None
    title: str
    code: str

@app.post("/courses")
def create_course(course: Course):
    global course_id_counter
    course.id = course_id_counter
    course_id_counter += 1
    courses.append(course.dict())
    return course

@app.get("/courses")
def get_courses():
    return courses

# -------------------
# ENROLLMENTS
# -------------------
enrollments = []
enrollment_id_counter = 1

class Enrollment(BaseModel):
    id: int | None = None
    user_id: int
    course_id: int

@app.post("/enrollments")
def enroll_student(enrollment: Enrollment):
    global enrollment_id_counter

    # check user exists
    user = next((u for u in users if u["id"] == enrollment.user_id), None)
    if not user:
        return {"error": "User not found"}

    # only students can enroll
    if user["role"] != "student":
        return {"error": "Only students can enroll"}

    # check course exists
    course = next((c for c in courses if c["id"] == enrollment.course_id), None)
    if not course:
        return {"error": "Course not found"}

    # prevent duplicate enrollment
    for e in enrollments:
        if e["user_id"] == enrollment.user_id and e["course_id"] == enrollment.course_id:
            return {"error": "Already enrolled"}

    enrollment.id = enrollment_id_counter
    enrollment_id_counter += 1
    enrollments.append(enrollment.dict())
    return enrollment

@app.get("/enrollments")
def get_enrollments():
    return enrollments

# -------------------
# ROOT
# -------------------
@app.get("/")
def root():
    return {"message": "API is running"}
