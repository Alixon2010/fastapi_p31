from fastapi import APIRouter, Depends, Request

from schemas import UserOutSchema
from security.auth_state import auth_required
from security.jwt import get_current_user

user_router = APIRouter()

@user_router.get("/get_me")
async def get_me(user=Depends(get_current_user), _=Depends(auth_required)):
    payload = {**user.__dict__}
    print(payload)
    return user
