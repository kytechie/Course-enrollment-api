from fastapi import APIRouter, HTTPException
from app.models import Enrollment
from app.data import enrollments, users, courses, enrollment_id_counter

router = APIRouter()

@router.post("/enrollments")
def enroll_student(enrollment: Enrollment):
    global enrollment_id_counter
    # Check user exists
    student = next((u for u in users if u["id"] == enrollment.user_id), None)
    if not student or student["role"] != "student":
        raise HTTPException(status_code=400, detail="Invalid student")
    # Check course exists
    course = next((c for c in courses if c["id"] == enrollment.course_id), None)
    if not course:
        raise HTTPException(status_code=400, detail="Invalid course")
    # Prevent duplicate enrollment
    for e in enrollments:
        if e["user_id"] == enrollment.user_id and e["course_id"] == enrollment.course_id:
            raise HTTPException(status_code=400, detail="Already enrolled")
    enrollment.id = enrollment_id_counter
    enrollment_id_counter += 1
    enrollments.append(enrollment.dict())
    return enrollment

@router.get("/enrollments/{user_id}")
def get_enrollments(user_id: int):
    user_enrollments = [e for e in enrollments if e["user_id"] == user_id]
    return user_enrollments
