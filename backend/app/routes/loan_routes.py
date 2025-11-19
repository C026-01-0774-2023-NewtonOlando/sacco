from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app import models, schemas
from app.database import get_db

router = APIRouter()

@router.post("/loan")
def create_loan(loan: schemas.LoanCreate, db: Session = Depends(get_db)):
    new_loan = models.Loan(amount=loan.amount)
    db.add(new_loan)
    db.commit()
    db.refresh(new_loan)
    return {"message": "Loan request created", "loan_id": new_loan.id}
