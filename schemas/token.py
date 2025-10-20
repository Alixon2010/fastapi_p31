from pydantic import BaseModel

class TokenSchema(BaseModel):
    access_token: str

if __name__ == '__main__':
    pass
