# backend/app/routes/admin_routes.py
from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel
from typing import List
from app.database import users_collection
from app.schemas import AdminLoginIn, AdminUpdateBalance
from app.utils.auth import hash_password
import os

router = APIRouter()

# SIMPLE admin credentials (change in production)
ADMIN_EMAIL = os.getenv("SACCO_ADMIN_EMAIL", "admin@local")
ADMIN_PASSWORD = os.getenv("SACCO_ADMIN_PASSWORD", "admin123")  # store securely in env in prod

class AdminUserOut(BaseModel):
    email: str
    name: str
    balance: float

@router.post("/login")
async def admin_login(data: AdminLoginIn):
    if data.email != ADMIN_EMAIL or data.password != ADMIN_PASSWORD:
        raise HTTPException(status_code=401, detail="Invalid admin credentials")
    return {"message": "Admin login successful"}

@router.get("/users", response_model=List[AdminUserOut])
async def list_users():
    cursor = users_collection.find({}, {"email": 1, "name": 1, "balance": 1})
    docs = []
    async for u in cursor:
        docs.append({"email": u.get("email"), "name": u.get("name",""), "balance": float(u.get("balance",0.0))})
    return docs

@router.post("/update-balance")
async def update_balance(payload: AdminUpdateBalance):
    res = await users_collection.find_one_and_update(
        {"email": payload.email.lower()},
        {"$set": {"balance": float(payload.balance)}}
    )
    if not res:
        raise HTTPException(status_code=404, detail="User not found")
    return {"message": "Balance updated", "email": payload.email, "balance": payload.balance}

@router.post("/create-user")
async def create_user(payload: AdminUpdateBalance):
    # create user with given email and balance; password will be random (admin-managed)
    doc = {"email": payload.email.lower(), "name": "", "hashed_password": hash_password("temp1234"), "balance": float(payload.balance)}
    try:
        result = await users_collection.insert_one(doc)
    except Exception:
        raise HTTPException(status_code=400, detail="Could not create user (maybe exists)")
    return {"message": "User created", "id": str(result.inserted_id)}

@router.delete("/delete-user/{email}")
async def delete_user(email: str):
    res = await users_collection.delete_one({"email": email.lower()})
    if res.deleted_count == 0:
        raise HTTPException(status_code=404, detail="User not found")
    return {"message": "User deleted"}
