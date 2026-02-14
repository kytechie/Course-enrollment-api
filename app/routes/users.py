from fastapi import APIRouter, HTTPException
from app.models import User
from app.data import users, user_id_counter

router = APIRouter()

@router.post("/users")
def create_user(user: User):
    global user_id_counter
    user.id = user_id_counter
    user_id_counter += 1
    users.append(user.dict())
    return user

@router.get("/users")
def get_users():
    return users

@router.get("/users/{user_id}")
def get_user(user_id: int):
    for user in users:
        if user["id"] == user_id:
            return user
    raise HTTPException(status_code=404, detail="User not found")
