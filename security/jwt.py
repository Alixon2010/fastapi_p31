from datetime import timezone, datetime, timedelta
from typing import Type

from fastapi import HTTPException
from fastapi.params import Depends
from jose import jwt, ExpiredSignatureError, JWTError
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.sql.annotation import Annotated
from starlette import status

from core.config import settings
from database import User
from database.base_model import db, get_async_session
from utils.exceptions import TokenExpiredException, InvalidTokenException, UserNotFoundException

bearer_schema = HTTPBearer(auto_error=False)

def get_utc():
    return datetime.now(timezone.utc)

def create_access_token(data: dict, expire_minutes: int | None = None) -> str:
    now = get_utc()
    exp = now + timedelta(minutes=expire_minutes or settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    data = data.copy()

    to_encode = {
        **data,
        'iat': int(now.timestamp()),
        'exp': int(exp.timestamp()),
    }
    access_token = jwt.encode(to_encode, settings.SECRET_KEY, algorithm=settings.JWT_ALGORITHM)
    return access_token

def decode_token(token: str):
    try:
        payload = jwt.decode(token, settings.SECRET_KEY, algorithms=[settings.JWT_ALGORITHM])
    except ExpiredSignatureError:
        raise TokenExpiredException()
    except JWTError:
        raise InvalidTokenException()

    return payload

async def get_current_user(creds: Annotated[HTTPAuthorizationCredentials,
                     Depends(bearer_schema)],
                     async_session: Annotated[AsyncSession,
                     Depends(get_async_session)]) -> User:
    if not creds or creds.scheme.lower() != "bearer":
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Credentials were not provided")

    token = creds.credentials
    payload = decode_token(token)
    sub = payload.get("sub")

    try:
        user_id = int(sub)
    except ValueError, TypeError:
        raise InvalidTokenException('Bad subject')

    user = await async_session.get(User, user_id)
    if not user:
        raise UserNotFoundException()

    return user


if __name__ == '__main__':
    access_token = create_access_token({"sub": str(1)})
    print(access_token)
    print(decode_token(access_token))