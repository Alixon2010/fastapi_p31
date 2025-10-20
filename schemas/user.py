from datetime import datetime

from pydantic import BaseModel, EmailStr

class UserLoginSchema(BaseModel):
    email: EmailStr
    password: str

class BaseUserSchema(BaseModel):
    username: str
    first_name: str
    last_name: str
    email: EmailStr

class UserOutSchema(BaseUserSchema):
    id: int

    created_at: datetime
    updated_at: datetime

    model_config = {
        "from_attributes": True  # вместо orm_mode
    }

class UserCreateSchema(BaseUserSchema):
    password: str

if __name__ == '__main__':
    pass
