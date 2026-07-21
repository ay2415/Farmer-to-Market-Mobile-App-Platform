import os
from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.responses import FileResponse
from sqlalchemy.orm import Session
from uuid import UUID
from typing import List
from app.core.database import get_db
from app.api.deps import get_current_user
from app.models.database_models import User, Order, Payment, QualityInspection, AuditLog
from app.schemas.schemas import PaymentResponse, PaymentMarkPaid
from app.services.pdf_service import generate_invoice

router = APIRouter()

INVOICE_DIR = "static/invoices"
os.makedirs(INVOICE_DIR, exist_ok=True)

@router.post("/orders/{order_id}/invoice")
def create_invoice_pdf(
    order_id: UUID,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    order = db.query(Order).filter(Order.id == order_id).first()
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
        
    if current_user.id not in [order.farmer_id, order.buyer_id] and current_user.role != "admin":
        raise HTTPException(status_code=403, detail="Not authorized to access invoice")
        
    farm_insp = db.query(QualityInspection).filter(QualityInspection.id == order.farm_inspection_id).first()
    delivery_insp = db.query(QualityInspection).filter(QualityInspection.id == order.delivery_inspection_id).first()
    
    filename = f"inv_{order.id}.pdf"
    file_path = os.path.join(INVOICE_DIR, filename)
    
    # Generate PDF
    generate_invoice(order, farm_insp, delivery_insp, file_path)
    
    # Check if payment row exists, otherwise create it
    payment = db.query(Payment).filter(Payment.order_id == order_id).first()
    if not payment:
        payment = Payment(
            order_id=order_id,
            farmer_id=order.farmer_id,
            buyer_id=order.buyer_id,
            amount=order.total_price or 0.0,
            currency="EUR",
            status="pending",
            invoice_url=f"/static/invoices/{filename}"
        )
        db.add(payment)
        db.commit()
    else:
        payment.invoice_url = f"/static/invoices/{filename}"
        db.commit()
        
    return {
        "message": "Invoice PDF generated successfully",
        "invoice_url": payment.invoice_url
    }

@router.get("/users/{user_id}/payments", response_model=List[PaymentResponse])
def get_user_payments(
    user_id: UUID,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    if current_user.id != user_id and current_user.role != "admin":
        raise HTTPException(status_code=403, detail="Not authorized to check these payment accounts")
        
    payments = db.query(Payment).filter(
        (Payment.farmer_id == user_id) | (Payment.buyer_id == user_id)
    ).all()
    return payments

@router.put("/payments/{id}/mark-paid", response_model=PaymentResponse)
def mark_payment_paid(
    id: UUID,
    pay_in: PaymentMarkPaid,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    payment = db.query(Payment).filter(Payment.id == id).first()
    if not payment:
        raise HTTPException(status_code=404, detail="Payment record not found")
        
    if current_user.id not in [payment.farmer_id, payment.buyer_id] and current_user.role != "admin":
        raise HTTPException(status_code=403, detail="Not authorized to update payment details")
        
    payment.status = "paid"
    payment.paid_date = date.today()
    payment.payment_method = pay_in.payment_method
    payment.reference_number = pay_in.reference_number
    
    # Update order state to completed
    order = db.query(Order).filter(Order.id == payment.order_id).first()
    if order:
        order.status = "completed"
        
    db.commit()
    db.refresh(payment)
    
    # Audit log
    audit = AuditLog(
        order_id=payment.order_id,
        action="payment_settled",
        actor_id=current_user.id,
        actor_role=current_user.role,
        details={"payment_method": pay_in.payment_method, "ref": pay_in.reference_number}
    )
    db.add(audit)
    db.commit()
    
    return payment

from datetime import date
