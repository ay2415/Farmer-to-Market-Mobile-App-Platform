from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from uuid import UUID
from typing import List
from app.core.database import get_db
from app.api.deps import get_current_user
from app.models.database_models import User, Order, Payment, AuditLog, Farm
from app.schemas.schemas import DisputeResolve, OrderResponse

router = APIRouter()

@router.put("/{order_id}/resolve", response_model=OrderResponse)
def resolve_dispute(
    order_id: UUID,
    resolution_in: DisputeResolve,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    if current_user.role != "admin":
        raise HTTPException(status_code=403, detail="Only administrators can resolve disputes")
        
    order = db.query(Order).filter(Order.id == order_id).first()
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
        
    if not order.dispute_flag:
        raise HTTPException(status_code=400, detail="Order is not in dispute status")
        
    # Apply admin resolution decision
    order.dispute_status = "resolved"
    order.dispute_resolution = resolution_in.resolution_decision
    order.dispute_rationale = resolution_in.resolution_notes
    order.status = "completed"
    
    # Update payment status accordingly
    payment = db.query(Payment).filter(Payment.order_id == order_id).first()
    if payment:
        if resolution_in.resolution_decision == "full_payment":
            payment.status = "paid"
        elif resolution_in.resolution_decision == "refund_buyer":
            payment.status = "refunded"
        else: # partial_payment
            payment.status = "partial"
            
    # Penalize/adjust farmer reputation based on dispute outcome
    farm = db.query(Farm).filter(Farm.user_id == order.farmer_id).first()
    if farm:
        if resolution_in.resolution_decision == "refund_buyer":
            farm.reputation_score = max(0.0, farm.reputation_score - 1.0)
        elif resolution_in.resolution_decision == "partial_payment":
            farm.reputation_score = max(0.0, farm.reputation_score - 0.5)
            
    db.commit()
    db.refresh(order)
    
    # Audit log
    audit = AuditLog(
        order_id=order.id,
        action="dispute_resolved",
        actor_id=current_user.id,
        actor_role=current_user.role,
        details={
            "resolution": resolution_in.resolution_decision,
            "rationale": resolution_in.resolution_notes
        }
    )
    db.add(audit)
    db.commit()
    
    return order
