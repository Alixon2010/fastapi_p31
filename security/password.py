from passlib.context import CryptContext

hasher = CryptContext(schemes=["bcrypt"], deprecated="auto")

def password_hash(password: str) -> str:
    return hasher.hash(password)

def verify_password(password: str, hashed_password: str) -> bool:
    return hasher.verify(password, hashed_password)

if __name__ == '__main__':
    pw = "Alixon2010"
    hashed = password_hash(pw)
    print("Hashed:", hashed)
    print("Verify:", verify_password(pw, hashed))
