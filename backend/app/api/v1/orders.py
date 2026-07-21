import os
import uuid
from fastapi import APIRouter, Depends, HTTPException, status, Form, UploadFile, File
from sqlalchemy.orm import Session
from uuid import UUID
from typing import List, Optional
from datetime import date
from app.core.database import get_db
from app.api.deps import get_current_user
from app.models.database_models import User, Product, Order, QualityInspection, Farm, AuditLog
from app.schemas.schemas import OrderCreate, OrderNegotiate, OrderReject, OrderResponse
from app.services.cv_service import run_image_inspection, compare_inspections

router = APIRouter()

UPLOAD_DIR = "static/uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

@router.post("", response_model=OrderResponse, status_code=status.HTTP_201_CREATED)
def place_order(
    order_in: OrderCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    product = db.query(Product).filter(Product.id == order_in.product_id).first()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
        
    if product.status != "listed":
        raise HTTPException(status_code=400, detail="Product listing is not active")
        
    # Check surplus volume available
    if order_in.ordered_volume > product.available_volume:
        raise HTTPException(status_code=400, detail="Ordered volume exceeds available surplus volume")

    # Set up basic pricing
    total_val = order_in.ordered_volume * order_in.price_per_unit
    
    order = Order(
        product_id=order_in.product_id,
        farmer_id=product.farm.user_id,
        buyer_id=current_user.id,
        ordered_volume=order_in.ordered_volume,
        volume_unit=product.volume_unit,
        price_per_unit=order_in.price_per_unit,
        total_price=total_val,
        delivery_date=order_in.delivery_date,
        delivery_location_address=order_in.delivery_location_address,
        special_requests=order_in.special_requests,
        status="pending",
        negotiation_history=[]
    )
    db.add(order)
    db.commit()
    db.refresh(order)
    
    # Audit log
    audit = AuditLog(
        order_id=order.id,
        action="order_created",
        actor_id=current_user.id,
        actor_role=current_user.role,
        details={"volume": order.ordered_volume, "price": order.price_per_unit}
    )
    db.add(audit)
    db.commit()
    
    return order

@router.get("/{id}", response_model=OrderResponse)
def get_order(id: UUID, db: Session = Depends(get_db)):
    order = db.query(Order).filter(Order.id == id).first()
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    return order

@router.put("/{id}/accept", response_model=OrderResponse)
def accept_order(
    id: UUID,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    order = db.query(Order).filter(Order.id == id).first()
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
        
    if order.farmer_id != current_user.id:
        raise HTTPException(status_code=403, detail="Only the farmer can accept this order")
        
    order.status = "accepted"
    db.commit()
    
    # Audit log
    audit = AuditLog(
        order_id=order.id,
        action="order_accepted",
        actor_id=current_user.id,
        actor_role=current_user.role,
        details={}
    )
    db.add(audit)
    db.commit()
    
    return order

@router.put("/{id}/reject", response_model=OrderResponse)
def reject_order(
    id: UUID,
    reject_in: OrderReject,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    order = db.query(Order).filter(Order.id == id).first()
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
        
    if current_user.id not in [order.farmer_id, order.buyer_id]:
        raise HTTPException(status_code=403, detail="Not authorized to reject this order")
        
    order.status = "rejected"
    order.dispute_reason = reject_in.reason
    db.commit()
    
    # Audit log
    audit = AuditLog(
        order_id=order.id,
        action="order_rejected",
        actor_id=current_user.id,
        actor_role=current_user.role,
        details={"reason": reject_in.reason}
    )
    db.add(audit)
    db.commit()
    
    return order

@router.put("/{id}/negotiate", response_model=OrderResponse)
def negotiate_order(
    id: UUID,
    neg_in: OrderNegotiate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    order = db.query(Order).filter(Order.id == id).first()
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
        
    if current_user.id not in [order.farmer_id, order.buyer_id]:
        raise HTTPException(status_code=403, detail="Not authorized to negotiate this order")
        
    # Append to negotiation history JSON list
    history = list(order.negotiation_history or [])
    proposal = {
        "volume": neg_in.counter_volume,
        "price": neg_in.counter_price,
        "date": str(neg_in.counter_date) if neg_in.counter_date else None,
        "proposed_by": current_user.role,
        "proposed_by_id": str(current_user.id)
    }
    history.append(proposal)
    
    order.negotiation_history = history
    order.ordered_volume = neg_in.counter_volume
    order.price_per_unit = neg_in.counter_price
    order.total_price = neg_in.counter_volume * neg_in.counter_price
    if neg_in.counter_date:
        order.delivery_date = neg_in.counter_date
        
    order.status = "negotiating"
    db.commit()
    
    # Audit log
    audit = AuditLog(
        order_id=order.id,
        action="order_negotiated",
        actor_id=current_user.id,
        actor_role=current_user.role,
        details=proposal
    )
    db.add(audit)
    db.commit()
    
    return order

@router.put("/{id}/confirm", response_model=OrderResponse)
def confirm_order(
    id: UUID,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    order = db.query(Order).filter(Order.id == id).first()
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
        
    # Anyone in contract can accept the proposed counter-offer
    if current_user.id not in [order.farmer_id, order.buyer_id]:
        raise HTTPException(status_code=403, detail="Not authorized to confirm this order")
        
    order.status = "confirmed"
    db.commit()
    
    # Audit log
    audit = AuditLog(
        order_id=order.id,
        action="order_confirmed",
        actor_id=current_user.id,
        actor_role=current_user.role,
        details={}
    )
    db.add(audit)
    db.commit()
    
    return order

@router.post("/{id}/farm-photo")
def upload_farm_photo(
    id: UUID,
    file: UploadFile = File(...),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    order = db.query(Order).filter(Order.id == id).first()
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
        
    if order.farmer_id != current_user.id:
        raise HTTPException(status_code=403, detail="Only the farmer can upload farm-dispatch photo")
        
    file_bytes = file.file.read()
    file_ext = os.path.splitext(file.filename)[1]
    filename = f"farm_disp_{uuid.uuid4()}{file_ext}"
    file_path = os.path.join(UPLOAD_DIR, filename)
    
    with open(file_path, "wb") as f:
        f.write(file_bytes)
        
    relative_url = f"/static/uploads/{filename}"
    
    # Run CV grading checks on farm-level dispatch
    cv_report = run_image_inspection(file_bytes, crop_type=order.product.product_type)
    
    inspection = QualityInspection(
        product_id=order.product_id,
        order_id=order.id,
        inspection_level="farm",
        image_url=relative_url,
        quality_score=cv_report["quality_score"],
        quality_grade=cv_report["grade"],
        defects_detected=cv_report["defects_detected"],
        model_confidence=cv_report["model_confidence"],
        cv_results={
            "freshness": cv_report["freshness_score"],
            "color": cv_report["color_score"],
            "size": cv_report["size_score"],
            "ripeness": cv_report.get("ripeness_score", 80.0),
            "contamination": cv_report.get("contamination_score", 95.0)
        },
        inspector_id=current_user.id
    )
    db.add(inspection)
    db.commit()
    
    order.farm_inspection_id = inspection.id
    order.status = "quality_verified"
    db.commit()
    
    # Audit log
    audit = AuditLog(
        order_id=order.id,
        action="farm_quality_verified",
        actor_id=current_user.id,
        actor_role=current_user.role,
        details={"score": cv_report["quality_score"], "grade": cv_report["grade"]}
    )
    db.add(audit)
    db.commit()
    
    return {
        "message": "Farm quality verified successfully",
        "inspection_id": inspection.id,
        "score": inspection.quality_score,
        "grade": inspection.quality_grade
    }

@router.post("/{id}/delivery-photo")
def upload_delivery_photo(
    id: UUID,
    file: UploadFile = File(...),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    order = db.query(Order).filter(Order.id == id).first()
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
        
    if order.buyer_id != current_user.id:
        raise HTTPException(status_code=403, detail="Only the buyer can verify arrival delivery quality")
        
    file_bytes = file.file.read()
    file_ext = os.path.splitext(file.filename)[1]
    filename = f"deliv_arrv_{uuid.uuid4()}{file_ext}"
    file_path = os.path.join(UPLOAD_DIR, filename)
    
    with open(file_path, "wb") as f:
        f.write(file_bytes)
        
    relative_url = f"/static/uploads/{filename}"
    
    # Run arrival quality check
    cv_report = run_image_inspection(file_bytes, crop_type=order.product.product_type)
    
    inspection = QualityInspection(
        product_id=order.product_id,
        order_id=order.id,
        inspection_level="delivery",
        image_url=relative_url,
        quality_score=cv_report["quality_score"],
        quality_grade=cv_report["grade"],
        defects_detected=cv_report["defects_detected"],
        model_confidence=cv_report["model_confidence"],
        cv_results={
            "freshness": cv_report["freshness_score"],
            "color": cv_report["color_score"],
            "size": cv_report["size_score"],
            "ripeness": cv_report.get("ripeness_score", 80.0),
            "contamination": cv_report.get("contamination_score", 95.0)
        },
        inspector_id=current_user.id
    )
    db.add(inspection)
    db.commit()
    
    order.delivery_inspection_id = inspection.id
    
    # Fetch farm level report for variance calculations
    farm_insp = db.query(QualityInspection).filter(QualityInspection.id == order.farm_inspection_id).first()
    variance_percent = 0.0
    if farm_insp:
        variance_percent = abs(cv_report["quality_score"] - farm_insp.quality_score) / farm_insp.quality_score * 100
        order.quality_variance_percent = variance_percent
        
    if variance_percent > 15.0:
        order.dispute_flag = True
        order.dispute_status = "open"
        order.dispute_reason = f"Transit decay alarm: quality degraded by {round(variance_percent, 1)}% (exceeded 15% limit)."
        order.variance_acceptable = False
        order.status = "disputed"
    else:
        order.variance_acceptable = True
        order.status = "delivered"
        
    db.commit()
    
    # Audit log
    audit = AuditLog(
        order_id=order.id,
        action="delivery_quality_inspected",
        actor_id=current_user.id,
        actor_role=current_user.role,
        details={
            "score": cv_report["quality_score"],
            "variance": variance_percent,
            "acceptable": order.variance_acceptable
        }
    )
    db.add(audit)
    db.commit()
    
    return {
        "message": "Delivery inspection complete",
        "inspection_id": inspection.id,
        "score": inspection.quality_score,
        "variance_percent": variance_percent,
        "dispute_flagged": order.dispute_flag
    }

@router.get("", response_model=List[OrderResponse])
def list_orders(
    role: str,
    status: Optional[str] = None,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    if role == "farmer":
        query = db.query(Order).filter(Order.farmer_id == current_user.id)
    elif role == "buyer":
        query = db.query(Order).filter(Order.buyer_id == current_user.id)
    else:
        query = db.query(Order)
        
    if status:
        query = query.filter(Order.status == status)
        
    return query.all()
