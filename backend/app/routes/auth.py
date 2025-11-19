# app/routes/auth_routes.py
from fastapi import APIRouter, HTTPException, status
from app import schemas
from app.database import users_col
from app.utils.auth import hash_password, verify_password
from pymongo.errors import DuplicateKeyError

router = APIRouter(prefix="/auth", tags=["auth"])

# ensure unique index on email (run once, safe to call every start)
users_col.create_index("email", unique=True)

@router.post("/register")
def register(data: schemas.RegisterUser):
    user_doc = {
        "name": data.name,
        "email": data.email.lower(),
        "hashed_password": hash_password(data.password),
        "balance": 0.0
    }
    try:
        res = users_col.insert_one(user_doc)
    except DuplicateKeyError:
        raise HTTPException(status_code=400, detail="Email already registered")
    return {"message": "Registration successful", "email": data.email}

@router.post("/login", response_model=schemas.LoginResponse)
def login(data: schemas.LoginUser):
    user = users_col.find_one({"email": data.email.lower()})
    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")
    if not verify_password(data.password, user["hashed_password"]):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")
    return {"message": "Login successful", "email": user["email"]}
