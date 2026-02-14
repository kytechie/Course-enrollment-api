from pydantic import BaseModel, EmailStr
from typing import Literal

# User
class User(BaseModel):
    id: int | None = None
    name: str
    email: EmailStr
    role: Literal["student", "admin"]

# Course
class Course(BaseModel):
    id: int | None = None
    title: str
    code: str

# Enrollment
class Enrollment(BaseModel):
    id: int | None = None
    user_id: int
    course_id: int
