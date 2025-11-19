# backend/app/main.py
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes import auth_routes, user_routes, admin_routes

app = FastAPI(title="Sacco Mongo API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # in production restrict this to your frontend origin
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_routes.router, prefix="/auth", tags=["auth"])
app.include_router(user_routes.router, prefix="/user", tags=["user"])
app.include_router(admin_routes.router, prefix="/admin", tags=["admin"])

@app.get("/")
async def root():
    return {"message": "Sacco Mongo API running"}
