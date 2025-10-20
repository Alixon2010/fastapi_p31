from typing import Annotated
from fastapi import Request, Depends, HTTPException
from starlette import status

from database import User
from security.jwt import get_current_user


async def auth_required(request: Request, user: Annotated[User, Depends(get_current_user)]):
    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="UnAuthorized")

    request.state.user = user

if __name__ == '__main__':
    pass
