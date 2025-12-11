from fastapi import APIRouter, Depends
from app.core.auth import auth_dependency

router = APIRouter(prefix="/invoices", tags=["Invoices"])

@router.get("/")
def list_invoices(user = Depends(auth_dependency)):
    return [
        {"id": 1, "amount": 1000, "currency": "KES", "user_id": user["sub"]},
        {"id": 2, "amount": 2500, "currency": "KES", "user_id": user["sub"]},
    ]
