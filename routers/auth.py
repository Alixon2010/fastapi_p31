from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.ext.asyncio.session import AsyncSession
from starlette import status

from database import User
from database.base_model import db, get_async_session
from schemas import UserOutSchema, UserCreateSchema, UserLoginSchema, TokenSchema
from security import password_hash, verify_password, create_access_token

auth_router = APIRouter()

@auth_router.post('/register')
async def register(data: UserCreateSchema, async_session: AsyncSession = Depends(get_async_session)) -> UserOutSchema:
    db_data = UserCreateSchema.model_validate(data)
    query = select(User).where(User.email == db_data.email)
    exists = (await async_session.execute(query)).first()

    if exists:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail={'message': 'user already exists'})

    payload_user = {
        "username": db_data.username,
        "first_name": db_data.first_name,
        "last_name": db_data.last_name,
        "email": db_data.email,
        "password": password_hash(db_data.password),
    }


    user = User(**payload_user)
    async_session.add(user)
    await async_session.commit()
    await async_session.refresh(user)


    return UserOutSchema.model_validate(user.__dict__)

@auth_router.post('/login')
async def login(data: UserLoginSchema, async_session: AsyncSession = Depends(get_async_session)) -> TokenSchema:
    login_data = UserLoginSchema.model_validate(data)

    query = select(User).where(User.email == login_data.email)

    exists = (await async_session.execute(query)).scalar_one_or_none()

    if not exists or not verify_password(login_data.password, exists.password):
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail={'message': 'incorrect login or password'})

    access_token = create_access_token({"sub": exists.id})

    token_payload = {"access_token": access_token}

    return TokenSchema.model_validate(token_payload)