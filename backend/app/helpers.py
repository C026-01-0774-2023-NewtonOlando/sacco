from passlib.context import CryptContext
from os import getenv
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def hash_password(password: str) -> str:
    return pwd_context.hash(password)

def verify_password(plain: str, hashed: str) -> bool:
    return pwd_context.verify(plain, hashed)

def get_admin_secret():
    return getenv("ADMIN_SECRET", "changeme")
