from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class TransportProfileCreate(BaseModel):
    vehicle_type: str # 'Auto', 'Van', 'Truck', etc.
    vehicle_registration: Optional[str] = None
    vehicle_capacity_kg: Optional[float] = None
    insurance_policy_number: Optional[str] = None
    insurance_valid_till: Optional[str] = None # YYYY-MM-DD
    bank_account_number: Optional[str] = None
    ifsc_code: Optional[str] = None

class GPSLocationUpdate(BaseModel):
    job_id: int
    latitude: float
    longitude: float
    accuracy_meters: Optional[float] = None
    speed_kmph: Optional[float] = None
    bearing: Optional[float] = None

class JobResponse(BaseModel):
    job_id: int
    order_id: int
    pickup_address: Optional[str]
    delivery_address: Optional[str]
    pickup_latitude: Optional[float]
    pickup_longitude: Optional[float]
    delivery_latitude: Optional[float]
    delivery_longitude: Optional[float]
    scheduled_pickup_time: Optional[datetime]
    scheduled_delivery_time: Optional[datetime]
    estimated_distance_km: Optional[float]
    estimated_duration_minutes: Optional[int]
    job_fare: Optional[float]
    job_status: str

    class Config:
        from_attributes = True
