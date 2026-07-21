from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy import func
from uuid import UUID
from typing import List, Optional
from datetime import date
from app.core.database import get_db
from app.api.deps import get_current_user
from app.models.database_models import User, Farm, Order, AuditLog
from app.schemas.schemas import FarmResponse, OrderResponse

router = APIRouter()

@router.get("/farmers", response_model=List[FarmResponse])
def get_farmers_verification_queue(
    verified: bool = False,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    if current_user.role != "admin":
        raise HTTPException(status_code=403, detail="Only admins can access verification queues")
        
    farms = db.query(Farm).filter(Farm.verified == verified).all()
    return farms

@router.put("/farmers/{farm_id}/verify")
def verify_farm(
    farm_id: UUID,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    if current_user.role != "admin":
        raise HTTPException(status_code=403, detail="Only admins can verify farms")
        
    farm = db.query(Farm).filter(Farm.id == farm_id).first()
    if not farm:
        raise HTTPException(status_code=404, detail="Farm profile not found")
        
    farm.verified = True
    
    # Update associated user verified status too
    user = db.query(User).filter(User.id == farm.user_id).first()
    if user:
        user.verified = True
        
    db.commit()
    return {"message": "Farm profile verified successfully"}

@router.get("/disputes", response_model=List[OrderResponse])
def list_active_disputes(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    if current_user.role != "admin":
        raise HTTPException(status_code=403, detail="Only admins can list active disputes")
        
    disputes = db.query(Order).filter(Order.dispute_flag == True).all()
    return disputes

@router.get("/metrics")
def get_platform_metrics(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    if current_user.role != "admin":
        raise HTTPException(status_code=403, detail="Only admins can view metrics")
        
    user_count = db.query(func.count(User.id)).scalar()
    order_count = db.query(func.count(Order.id)).scalar()
    total_val = db.query(func.sum(Order.total_price)).scalar() or 0.0
    dispute_count = db.query(func.count(Order.id)).filter(Order.dispute_flag == True).scalar()
    
    dispute_rate = (dispute_count / order_count * 100) if order_count > 0 else 0.0
    
    return {
        "active_users": user_count,
        "total_orders": order_count,
        "total_volume_eur": total_val,
        "dispute_rate_percent": round(dispute_rate, 2)
    }

@router.get("/audit-logs")
def search_audit_logs(
    order_id: Optional[UUID] = None,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    if current_user.role != "admin":
        raise HTTPException(status_code=403, detail="Only admins can view immutable audit logs")
        
    query = db.query(AuditLog)
    if order_id:
        query = query.filter(AuditLog.order_id == order_id)
        
    logs = query.order_by(AuditLog.created_at.desc()).all()
    return logs
