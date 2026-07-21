from pydantic import BaseModel
from datetime import datetime
from typing import Optional, List

class RetailerProfileCreate(BaseModel):
    store_name: str
    latitude: float
    longitude: float
    store_type: str # 'retail' or 'wholesale'
    city: Optional[str] = None
    state_district: Optional[str] = None
    business_registration_number: Optional[str] = None
    gst_number: Optional[str] = None
    store_contact_person: Optional[str] = None
    store_contact_phone: Optional[str] = None
    operating_hours_start: Optional[str] = "08:00"
    operating_hours_end: Optional[str] = "22:00"

class OrderCreate(BaseModel):
    product_id: int
    farmer_id: int
    quantity_ordered: float
    agreed_price_per_unit: float
    requires_transport: bool
    delivery_latitude: float
    delivery_longitude: float
    scheduled_delivery_datetime: datetime

class OrderResponse(BaseModel):
    order_id: int
    product_id: int
    farmer_id: int
    retailer_id: int
    quantity_ordered: float
    quantity_unit: Optional[str]
    agreed_price_per_unit: float
    total_order_value: float
    order_status: str
    order_created_at: datetime

    class Config:
        from_attributes = True

class InspectionComparisonResult(BaseModel):
    grades_match: bool
    variance_acceptable: bool
    quality_score_variance: float
    freshness_score_variance: float
    discrepancy_detected: bool

class InspectionComparisonResponse(BaseModel):
    product_id: int
    comparison_status: str
    farm_inspection: dict
    retail_inspection: dict
    comparison_result: InspectionComparisonResult

class OrderAcceptRequest(BaseModel):
    inspection_status: str # 'approved', 'disputed'
    quantity_received: float
    acceptance_notes: Optional[str] = None
