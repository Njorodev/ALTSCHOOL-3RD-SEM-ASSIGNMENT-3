from fastapi import APIRouter, HTTPException
from models import User
from storage.storage import users

user_router = APIRouter(prefix="/users", tags=["Users"])

@user_router.post("/", response_model=User)
def register_user(user: User):
    if user.username in users:
        raise HTTPException(status_code=400, detail="Username already exists")
    users[user.username] = user
    return user
