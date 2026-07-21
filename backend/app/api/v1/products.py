from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from uuid import UUID
from typing import List, Optional
from datetime import date
from app.core.database import get_db
from app.api.deps import get_current_user
from app.models.database_models import User, Farm, Product
from app.schemas.schemas import ProductCreate, ProductResponse
from app.services.match_service import haversine_distance

router = APIRouter()

@router.post("/farms/{farm_id}/products", response_model=ProductResponse, status_code=status.HTTP_201_CREATED)
def create_product(
    farm_id: UUID,
    product_in: ProductCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    farm = db.query(Farm).filter(Farm.id == farm_id).first()
    if not farm:
        raise HTTPException(status_code=404, detail="Farm not found")
        
    if farm.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized to list products on this farm")
        
    product = Product(
        farm_id=farm_id,
        product_type=product_in.product_type,
        product_variety=product_in.product_variety,
        available_volume=product_in.available_volume,
        volume_unit=product_in.volume_unit,
        harvest_date=product_in.harvest_date,
        available_from=product_in.available_from,
        available_until=product_in.available_until,
        price_per_unit=product_in.price_per_unit,
        buyer_types_open_to=product_in.buyer_types_open_to,
        provides_transport=product_in.provides_transport,
        description=product_in.description,
        status="pending_quality" # List publishes ONLY after quality check >= B
    )
    db.add(product)
    
    # Increment listing count
    farm.total_products_listed = getattr(farm, 'total_products_listed', 0) + 1
    
    db.commit()
    db.refresh(product)
    return product

@router.get("/products/search")
def search_products(
    product_type: Optional[str] = None,
    lat: Optional[float] = None,
    lng: Optional[float] = None,
    radius_km: Optional[float] = 30.0,
    grade: Optional[str] = None,
    price_min: Optional[float] = None,
    price_max: Optional[float] = None,
    buyer_type: Optional[str] = None,
    db: Session = Depends(get_db)
):
    # Retrieve all listed (active) surplus products
    query = db.query(Product).filter(Product.status == "listed")
    
    if product_type:
        query = query.filter(Product.product_type.ilike(f"%{product_type}%"))
    if grade:
        query = query.filter(Product.quality_grade == grade)
    if price_min is not None:
        query = query.filter(Product.price_per_unit >= price_min)
    if price_max is not None:
        query = query.filter(Product.price_per_unit <= price_max)
        
    products = query.all()
    results = []
    
    for p in products:
        farm = p.farm
        if not farm:
            continue
            
        # Check buyer type availability
        if buyer_type and p.buyer_types_open_to:
            if buyer_type not in p.buyer_types_open_to:
                continue
                
        # Calculate distance
        dist = None
        if lat is not None and lng is not None and farm.location_lat is not None and farm.location_lng is not None:
            dist = haversine_distance(lat, lng, farm.location_lat, farm.location_lng)
            if dist > radius_km:
                continue
                
        results.append({
            "id": p.id,
            "farm_id": p.farm_id,
            "farm_name": farm.farm_name,
            "farmer_rating": farm.reputation_score,
            "product_type": p.product_type,
            "product_variety": p.product_variety,
            "available_volume": p.available_volume,
            "volume_unit": p.volume_unit,
            "harvest_date": p.harvest_date,
            "price_per_unit": p.price_per_unit,
            "quality_grade": p.quality_grade,
            "quality_score": p.quality_score,
            "distance_km": round(dist, 1) if dist is not None else None,
            "description": p.description,
            "is_organic": True # Always organic in this platform
        })
        
    # Sort closest first if coords are supplied
    if lat is not None and lng is not None:
        results.sort(key=lambda x: x["distance_km"] if x["distance_km"] is not None else 9999)
        
    return results

@router.get("/products/{id}", response_model=ProductResponse)
def get_product(id: UUID, db: Session = Depends(get_db)):
    product = db.query(Product).filter(Product.id == id).first()
    if not product:
        raise HTTPException(status_code=404, detail="Product listing not found")
    return product

@router.put("/products/{id}", response_model=ProductResponse)
def update_product(
    id: UUID,
    product_in: ProductCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    product = db.query(Product).filter(Product.id == id).first()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
        
    farm = product.farm
    if not farm or farm.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized to edit this listing")
        
    for var, value in vars(product_in).items():
        if value is not None:
            setattr(product, var, value)
            
    db.commit()
    db.refresh(product)
    return product

@router.delete("/products/{id}", status_code=status.HTTP_200_OK)
def delete_product(
    id: UUID,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    product = db.query(Product).filter(Product.id == id).first()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
        
    farm = product.farm
    if not farm or farm.user_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized to delete this listing")
        
    db.delete(product)
    db.commit()
    return {"message": "Product listing deleted successfully"}
