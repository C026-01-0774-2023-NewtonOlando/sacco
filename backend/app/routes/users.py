from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app import models, schemas

router = APIRouter(prefix="/user", tags=["user"])

@router.get("/dashboard/{email}", response_model=schemas.MemberDashboard)
def dashboard(email: str, db: Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.email == email).first()
    if not user:
        raise HTTPException(404, "User not found")
    total_savings = sum(s.amount for s in user.savings) if user.savings else 0.0
    total_loans = sum(l.balance for l in user.loans) if user.loans else 0.0
    total_dividends = sum(d.amount for d in user.dividends) if user.dividends else 0.0
    # notifications intended for the user OR broadcast (user_id is None)
    notifications = db.query(models.Notification).filter(
        (models.Notification.user_id == None) | (models.Notification.user_id == user.id)
    ).order_by(models.Notification.date.desc()).all()
    notifs = [{"title": n.title, "message": n.message, "date": n.date.isoformat()} for n in notifications]
    return {
        "total_savings": total_savings,
        "total_loans": total_loans,
        "total_dividends": total_dividends,
        "notifications": notifs
    }
