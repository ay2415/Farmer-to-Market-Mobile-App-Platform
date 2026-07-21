from pydantic import BaseModel, Field
from datetime import date, datetime
from typing import Optional, List, Dict, Any

class FarmerProfileCreate(BaseModel):
    farm_name: str
    latitude: float
    longitude: float
    state_district: Optional[str] = None
    soil_type: Optional[str] = None
    farm_area_hectares: Optional[float] = None
    has_own_transport: Optional[bool] = False
    transport_vehicle_type: Optional[str] = None
    bank_account_number: Optional[str] = None
    ifsc_code: Optional[str] = None
    aadhar_number: Optional[str] = None

class ProductCreate(BaseModel):
    crop_type: str
    quantity: float
    unit: str
    harvest_date: date
    latitude: float
    longitude: float
    expected_price_per_unit: float
    estimated_pickup_date: date
    quality_grade_expected: Optional[str] = "A"
    crop_variety: Optional[str] = None
    is_organic: Optional[bool] = False
    storage_conditions: Optional[str] = None

class ProductImageResponse(BaseModel):
    image_id: int
    image_url: str

class ProductResponse(BaseModel):
    product_id: int
    farmer_id: int
    crop_type: str
    quantity: float
    unit: str
    harvest_date: date
    latitude: Optional[float]
    longitude: Optional[float]
    expected_price_per_unit: Optional[float]
    estimated_pickup_date: Optional[date]
    quality_grade_expected: Optional[str]
    crop_variety: Optional[str]
    is_organic: bool
    status: str
    created_at: datetime
    images: List[ProductImageResponse] = []

    class Config:
        from_attributes = True

class FarmInspectionTrigger(BaseModel):
    product_id: int

class FarmInspectionTriggerResponse(BaseModel):
    inspection_id: int
    message: str
    status_check_url: str

class DefectDetail(BaseModel):
    type: str
    count: int
    severity: str

class InspectionResponse(BaseModel):
    inspection_id: int
    product_id: int
    quality_score: float
    freshness_score: float
    color_consistency_score: float
    size_uniformity_score: float
    overall_grade: str
    defects_detected: Optional[List[DefectDetail]] = None
    disease_detected: bool
    pest_symptoms: bool
    model_confidence: float
    inspection_timestamp: datetime
    inspection_status: str = "completed"

    class Config:
        from_attributes = True
