# backend/app/routes/user_routes.py
from fastapi import APIRouter, HTTPException
from app.database import users_col
from app.schemas import BalanceResponse

router = APIRouter()

@router.get("/balance/{email}", response_model=BalanceResponse)
async def get_balance(email: str):
    user = await users_collection.find_one({"email": email.lower()})
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return {"email": user["email"], "balance": float(user.get("balance", 0.0))}
