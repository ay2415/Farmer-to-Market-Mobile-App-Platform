import os
import uuid
from fastapi import APIRouter, Depends, HTTPException, status, UploadFile, File, Form
from sqlalchemy.orm import Session
from datetime import date
from uuid import UUID
from app.core.database import get_db
from app.api.deps import get_current_user
from app.models.database_models import User, Farm, HubContract
from app.schemas.schemas import FarmCreate, FarmResponse

router = APIRouter()

UPLOAD_DIR = "static/uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

@router.post("", response_model=FarmResponse, status_code=status.HTTP_201_CREATED)
def create_farm(
    farm_in: FarmCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    if current_user.role != "farmer":
        raise HTTPException(status_code=403, detail="Only farmers can create a farm profile")
        
    existing = db.query(Farm).filter(Farm.user_id == current_user.id).first()
    if existing:
        raise HTTPException(status_code=400, detail="Farm profile already exists")
        
    lat = farm_in.location_lat
    lng = farm_in.location_lng
    
    # Auto-geocode if coordinates are not provided
    if lat is None or lng is None:
        from app.services.match_service import geocode_eircode, extract_and_geocode_address
        if farm_in.eircode:
            lat, lng = geocode_eircode(farm_in.eircode)
        elif farm_in.location_address:
            lat, lng = extract_and_geocode_address(farm_in.location_address)
            
    farm = Farm(
        user_id=current_user.id,
        farm_name=farm_in.farm_name,
        location_address=farm_in.location_address,
        location_lat=lat,
        location_lng=lng,
        size_hectares=farm_in.size_hectares,
        organic_certification_body=farm_in.organic_certification_body,
        organic_certification_number=farm_in.organic_certification_number,
        certification_date=farm_in.certification_date,
        certification_expiry=farm_in.certification_expiry,
        farm_type=farm_in.farm_type,
        description=farm_in.description,
        eircode=farm_in.eircode,
        crop_types_grown=farm_in.crop_types_grown,
        production_history=farm_in.production_history,
        verified=False # Admin verifies this later
    )
    db.add(farm)
    db.commit()
    db.refresh(farm)
    return farm

@router.get("/{id}", response_model=FarmResponse)
def get_farm(id: UUID, db: Session = Depends(get_db)):
    farm = db.query(Farm).filter(Farm.id == id).first()
    if not farm:
        raise HTTPException(status_code=404, detail="Farm not found")
    return farm

@router.put("/{id}", response_model=FarmResponse)
def update_farm(
    id: UUID,
    farm_in: FarmCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    farm = db.query(Farm).filter(Farm.id == id).first()
    if not farm:
        raise HTTPException(status_code=404, detail="Farm not found")
        
    if farm.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized to edit this farm")
        
    for var, value in vars(farm_in).items():
        if value is not None:
            setattr(farm, var, value)
            
    # Auto-geocode if coordinates were not explicitly provided in the update, but Eircode/Address are present
    if (farm_in.location_lat is None or farm_in.location_lng is None) and (farm.eircode or farm.location_address):
        from app.services.match_service import geocode_eircode, extract_and_geocode_address
        lat, lng = None, None
        if farm.eircode:
            lat, lng = geocode_eircode(farm.eircode)
        elif farm.location_address:
            lat, lng = extract_and_geocode_address(farm.location_address)
            
        if lat is not None and lng is not None:
            farm.location_lat = lat
            farm.location_lng = lng
            
    db.commit()
    db.refresh(farm)
    return farm

@router.post("/{id}/certification")
def upload_certification(
    id: UUID,
    certification_body: str = Form(...),
    certification_number: str = Form(...),
    expiry_date: str = Form(...),
    file: UploadFile = File(...),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    farm = db.query(Farm).filter(Farm.id == id).first()
    if not farm:
        raise HTTPException(status_code=404, detail="Farm not found")
        
    if farm.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized to update this farm cert")
        
    # Save cert document locally
    file_ext = os.path.splitext(file.filename)[1]
    filename = f"cert_{uuid.uuid4()}{file_ext}"
    file_path = os.path.join(UPLOAD_DIR, filename)
    
    with open(file_path, "wb") as f:
        f.write(file.file.read())
        
    relative_url = f"/static/uploads/{filename}"
    
    farm.organic_certification_body = certification_body
    farm.organic_certification_number = certification_number
    try:
        farm.certification_expiry = date.fromisoformat(expiry_date)
    except ValueError:
        pass
    farm.certification_doc_url = relative_url
    farm.verified = False # Reset verification state for admin audit
    
    db.commit()
    return {"message": "Certification uploaded successfully. Awaiting admin approval."}

@router.get("/me/nearest-stores")
def get_nearest_stores(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    if current_user.role != "farmer":
        raise HTTPException(status_code=403, detail="Only farmers can view nearest stores")
        
    farm = db.query(Farm).filter(Farm.user_id == current_user.id).first()
    if not farm:
        raise HTTPException(status_code=404, detail="Farm profile not found")
        
    if farm.location_lat is None or farm.location_lng is None:
        return []
        
    # Query all store/buyer users that have location coordinates set
    store_roles = ['retailer', 'restaurant', 'supermarket', 'csa', 'institution']
    stores = db.query(User).filter(
        User.role.in_(store_roles),
        User.location_lat.isnot(None),
        User.location_lng.isnot(None)
    ).all()
    
    from app.services.match_service import haversine_distance
    
    results = []
    for s in stores:
        dist = haversine_distance(
            farm.location_lat, farm.location_lng,
            s.location_lat, s.location_lng
        )
        results.append({
            "id": s.id,
            "name": s.name,
            "email": s.email,
            "role": s.role,
            "location_address": s.location_address,
            "location_lat": s.location_lat,
            "location_lng": s.location_lng,
            "distance_km": round(dist, 1)
        })
        
    # Sort stores by closest distance
    results.sort(key=lambda x: x["distance_km"])
    return results
