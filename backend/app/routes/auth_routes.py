# app/routes/auth_routes.py

from fastapi import APIRouter, HTTPException, status
from pymongo.errors import DuplicateKeyError

from app.database import users_col
from app import schemas
from app.utils.auth import hash_password, verify_password


router = APIRouter(prefix="/auth", tags=["auth"])

# Ensure unique email index
users_col.create_index("email", unique=True)


# ======================
#   REGISTER USER
# ======================
@router.post("/register")
def register_user(data: schemas.RegisterUser):
    user_doc = {
        "name": data.name,
        "email": data.email.lower(),
        "hashed_password": hash_password(data.password),
        "balance": 0.0
    }

    try:
        users_col.insert_one(user_doc)
    except DuplicateKeyError:
        raise HTTPException(
            status_code=400,
            detail="Email already registered"
        )

    return {"message": "Registration successful", "email": data.email}


# ======================
#   LOGIN USER
# ======================
@router.post("/login", response_model=schemas.LoginResponse)
def login_user(data: schemas.LoginUser):
    user = users_col.find_one({"email": data.email.lower()})

    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid credentials"
        )

    if not verify_password(data.password, user["hashed_password"]):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid credentials"
        )

    return {
        "message": "Login successful",
        "email": user["email"]
    }
