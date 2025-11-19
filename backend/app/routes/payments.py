from fastapi import APIRouter, HTTPException, Request
from app.schemas.payment_schema import ManualPayment
from app.models.payment_model import Payment
from datetime import datetime

router = APIRouter()

# SACCO deposit number — public info
SACCO_PAYBILL_NUMBER = "247247"
SACCO_PHONE_NUMBER = "0792592184"

@router.get("/info")
async def get_payment_info():
    """Returns SACCO number and deposit instructions"""
    return {
        "paybill": SACCO_PAYBILL_NUMBER,
        "phone": SACCO_PHONE_NUMBER,
        "instructions": "Send your contribution to the above number and wait for admin confirmation."
    }

@router.post("/manual")
async def manual_payment(request: Request, payment: ManualPayment):
    """Record a manual deposit — admin will verify"""
    db = request.app.state.db
    data = payment.dict()
    data["status"] = "pending"
    data["created_at"] = datetime.utcnow()
    await db.payments.insert_one(data)
    return {"message": "Payment submitted. Awaiting verification by admin."}
