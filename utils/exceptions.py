from fastapi import HTTPException, status

class BaseJWTError(HTTPException):
    def __init__(self, status_code: int = status.HTTP_401_UNAUTHORIZED, detail: str = 'Unauthorized', headers: dict | None = None):
        self.status_code = status_code
        self.detail = detail
        update_headers = {"WWW-Authenticate": "Bearer"}
        if headers:
            headers.update(update_headers)
        super().__init__(status_code=self.status_code, detail=self.detail,headers=headers)

class TokenExpiredException(BaseJWTError):
    def __init__(self, detail: str = 'Token Expired'):
        super().__init__(detail=detail)

class InvalidTokenException(BaseJWTError):
    def __init__(self, detail: str = 'Invalid Token'):
        super().__init__(detail=detail)

class UserNotFoundException(BaseJWTError):
    def __init__(self, detail: str = 'User not found'):
        super().__init__(detail=detail)