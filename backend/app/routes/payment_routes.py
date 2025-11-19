from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app import models, schemas

router = APIRouter(prefix="/payments", tags=["Payments"])


@router.post("/")
def make_payment(data: schemas.PaymentModel, db: Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.id == data.user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    loan = db.query(models.Loan).filter(models.Loan.id == data.loan_id).first()
    if not loan:
        raise HTTPException(status_code=404, detail="Loan not found")

    new_payment = models.Payment(
        user_id=data.user_id,
        loan_id=data.loan_id,
        amount_paid=data.amount_paid,
        payment_date=data.payment_date
    )
    db.add(new_payment)
    db.commit()
    db.refresh(new_payment)

    return {"message": "Payment successful", "payment": new_payment}
