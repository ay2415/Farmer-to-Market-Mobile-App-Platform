import os
import uuid
from fastapi import APIRouter, Depends, HTTPException, status, UploadFile, File, Form
from sqlalchemy.orm import Session
from uuid import UUID
from typing import Optional
from app.core.database import get_db
from app.api.deps import get_current_user
from app.models.database_models import User, Product, QualityInspection, Order
from app.schemas.schemas import QualityInspectionResponse
from app.services.cv_service import run_image_inspection, compare_inspections

router = APIRouter()

UPLOAD_DIR = "static/uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

@router.post("/analyze")
def analyze_quality(
    product_id: UUID = Form(...),
    level: str = Form(...), # 'farm' or 'delivery'
    order_id: Optional[UUID] = Form(None),
    image: UploadFile = File(...),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    product = db.query(Product).filter(Product.id == product_id).first()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
        
    # Read image content
    file_bytes = image.file.read()
    file_ext = os.path.splitext(image.filename)[1]
    filename = f"insp_{uuid.uuid4()}{file_ext}"
    file_path = os.path.join(UPLOAD_DIR, filename)
    
    with open(file_path, "wb") as f:
        f.write(file_bytes)
        
    relative_url = f"/static/uploads/{filename}"
    
    # Run YOLOv8 / OpenCV quality inspection matching revised 5-weight formula
    cv_report = run_image_inspection(file_bytes, crop_type=product.product_type)
    
    # Create QualityInspection record
    inspection = QualityInspection(
        product_id=product_id,
        order_id=order_id,
        inspection_level=level,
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
    db.refresh(inspection)
    
    # Update state based on level
    if level == "farm":
        product.quality_score = cv_report["quality_score"]
        product.quality_grade = cv_report["grade"]
        product.quality_inspection_id = inspection.id
        
        # GATE: Listings publish ONLY if quality grade >= B (i.e. A or B)
        if cv_report["grade"] in ["A", "B"]:
            product.status = "listed"
        else:
            product.status = "archived" # Failed quality gate
            
        db.commit()
        
    elif level == "delivery" and order_id:
        order = db.query(Order).filter(Order.id == order_id).first()
        if order:
            order.delivery_inspection_id = inspection.id
            
            # Fetch farm inspection details to run comparison
            farm_insp = db.query(QualityInspection).filter(
                QualityInspection.id == order.farm_inspection_id
            ).first()
            
            if farm_insp:
                comp = compare_inspections(
                    farm_inspection={
                        "quality_score": farm_insp.quality_score,
                        "freshness_score": farm_insp.cv_results.get("freshness", 90.0),
                        "color_score": farm_insp.cv_results.get("color", 85.0),
                        "size_score": farm_insp.cv_results.get("size", 88.0),
                        "grade": farm_insp.quality_grade
                    },
                    retail_inspection={
                        "quality_score": cv_report["quality_score"],
                        "freshness_score": cv_report["freshness_score"],
                        "color_score": cv_report["color_score"],
                        "size_score": cv_report["size_score"],
                        "grade": cv_report["grade"]
                    }
                )
                
                # Update order with variance details
                order.quality_variance_percent = abs(comp["quality_score_variance"])
                order.variance_acceptable = comp["variance_acceptable"]
                
                # Check variance threshold (>15% triggers auto-dispute flag)
                if abs(comp["quality_score_variance"]) > 15.0:
                    order.dispute_flag = True
                    order.dispute_status = "open"
                    order.dispute_reason = f"Automated quality variance of {abs(comp['quality_score_variance'])}% exceeded 15% threshold."
                    order.status = "disputed"
                else:
                    order.status = "delivered"
                    
                db.commit()

    return {
        "inspection_id": inspection.id,
        "score": inspection.quality_score,
        "grade": inspection.quality_grade,
        "cv_results": inspection.cv_results,
        "confidence": inspection.model_confidence,
        "certificate_url": f"/api/quality/{inspection.id}/certificate" # ReportLab pdf hook
    }

@router.get("/{inspection_id}", response_model=QualityInspectionResponse)
def get_inspection(inspection_id: UUID, db: Session = Depends(get_db)):
    inspection = db.query(QualityInspection).filter(QualityInspection.id == inspection_id).first()
    if not inspection:
        raise HTTPException(status_code=404, detail="Inspection report not found")
    return inspection

@router.get("/{inspection_id}/certificate")
def get_inspection_certificate(
    inspection_id: UUID,
    db: Session = Depends(get_db)
):
    inspection = db.query(QualityInspection).filter(QualityInspection.id == inspection_id).first()
    if not inspection:
        raise HTTPException(status_code=404, detail="Inspection report not found")
        
    os.makedirs("static/certificates", exist_ok=True)
    filename = f"cert_{inspection.id}.pdf"
    file_path = os.path.join("static/certificates", filename)
    
    if not os.path.exists(file_path):
        from app.services.pdf_service import generate_quality_certificate
        generate_quality_certificate(inspection, file_path)
        
    from fastapi.responses import FileResponse
    return FileResponse(file_path, media_type="application/pdf", filename=filename)
