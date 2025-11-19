# app/schemas.py

from pydantic import BaseModel, EmailStr
from typing import Optional


# --------------------------
# USER REGISTRATION + LOGIN
# --------------------------

class RegisterUser(BaseModel):
    name: str
    email: EmailStr
    password: str


class LoginUser(BaseModel):
    email: EmailStr
    password: str


class LoginResponse(BaseModel):
    message: str
    email: EmailStr


# --------------------------
# BALANCE (USER SIDE)
# --------------------------

class BalanceResponse(BaseModel):
    email: EmailStr
    balance: float


# --------------------------
# ADMIN
# --------------------------

class AdminLoginIn(BaseModel):
    email: EmailStr
    password: str


class AdminUpdateBalance(BaseModel):
    email: EmailStr
    balance: float


class AdminUserOut(BaseModel):
    name: Optional[str]
    email: EmailStr
    balance: float


# --------------------------
# GENERIC MESSAGE
# --------------------------

class MessageResponse(BaseModel):
    message: str
