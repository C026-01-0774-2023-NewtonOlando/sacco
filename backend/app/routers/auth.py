from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Dict

router = APIRouter()

# Simulate a database
users_db: Dict[str, dict] = {}

class RegisterRequest(BaseModel):
    name: str
    email: str
    password: str

class LoginRequest(BaseModel):
    email: strs
    password: str

@router.post("/register")
def register_user(data: RegisterRequest):
    if data.email in users_db:
        raise HTTPException(status_code=400, detail="Email already registered")
    users_db[data.email] = {
        "name": data.name,
        "email": data.email,
        "password": data.password,
        "balance": 0
    }
    return {"message": "User registered successfully", "user": data.email}

@router.post("/login")
def login_user(data: LoginRequest):
    user = users_db.get(data.email)
    if not user or user["password"] != data.password:
        raise HTTPException(status_code=401, detail="Invalid email or password")
    return {"message": "Login successful", "user": user}
