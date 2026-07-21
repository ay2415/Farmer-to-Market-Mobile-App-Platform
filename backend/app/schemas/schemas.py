from pydantic import BaseModel, EmailStr, Field
from datetime import date, datetime
from uuid import UUID
from typing import Optional, List, Any, Dict

# ==========================================
# AUTH SCHEMAS
# ==========================================
class UserRegister(BaseModel):
    email: EmailStr
    password: str = Field(..., min_length=6)
    role: str = Field(..., pattern="^(farmer|consumer|retailer|restaurant|institution|aggregator|supermarket|csa|admin|transport)$")
    name: str
    phone: Optional[str] = None

class UserRegisterResponse(BaseModel):
    id: UUID
    email: str
    message: str

class OTPVerify(BaseModel):
    user_id: UUID
    otp: str

class UserLogin(BaseModel):
    email: str
    password: str

class TokenUser(BaseModel):
    id: UUID
    email: str
    role: str
    name: str
    location_address: Optional[str] = None
    location_lat: Optional[float] = None
    location_lng: Optional[float] = None
    verified: bool

class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user: TokenUser

# ==========================================
# FARM SCHEMAS
# ==========================================
class FarmCreate(BaseModel):
    farm_name: str
    location_address: Optional[str] = None
    location_lat: Optional[float] = None
    location_lng: Optional[float] = None
    size_hectares: Optional[float] = None
    organic_certification_body: Optional[str] = None
    organic_certification_number: Optional[str] = None
    certification_date: Optional[date] = None
    certification_expiry: Optional[date] = None
    farm_type: Optional[str] = None # dairy|produce|mixed
    description: Optional[str] = None
    eircode: Optional[str] = None
    crop_types_grown: Optional[str] = None
    production_history: Optional[str] = None

class FarmResponse(BaseModel):
    id: UUID
    user_id: UUID
    farm_name: str
    location_address: Optional[str]
    location_lat: Optional[float]
    location_lng: Optional[float]
    size_hectares: Optional[float]
    organic_certification_body: Optional[str]
    organic_certification_number: Optional[str]
    certification_date: Optional[date]
    certification_expiry: Optional[date]
    certification_doc_url: Optional[str]
    farm_type: Optional[str]
    description: Optional[str]
    eircode: Optional[str]
    crop_types_grown: Optional[str]
    production_history: Optional[str]
    reputation_score: float
    total_orders_completed: int
    average_quality_score: Optional[float]
    verified: bool
    created_at: datetime

    class Config:
        from_attributes = True

# ==========================================
# CONTRACT SCHEMAS
# ==========================================
class ContractCreate(BaseModel):
    hub_name: str
    contract_name: Optional[str] = None
    product_type: Optional[str] = None
    committed_volume: float
    daily_due_volume: Optional[float] = None
    volume_unit: Optional[str] = "L"
    price_per_unit: float
    collection_schedule: Optional[str] = None
    contract_start_date: Optional[date] = None
    contract_end_date: Optional[date] = None

class ContractResponse(BaseModel):
    id: UUID
    farm_id: UUID
    hub_name: str
    contract_name: Optional[str]
    product_type: Optional[str]
    committed_volume: float
    daily_due_volume: Optional[float]
    volume_unit: Optional[str]
    price_per_unit: float
    collection_schedule: Optional[str]
    contract_status: str
    contract_start_date: Optional[date]
    contract_end_date: Optional[date]
    created_at: datetime

    class Config:
        from_attributes = True

# ==========================================
# PRODUCT SCHEMAS
# ==========================================
class ProductCreate(BaseModel):
    product_type: str
    product_variety: Optional[str] = None
    available_volume: float
    volume_unit: Optional[str] = "kg"
    harvest_date: Optional[date] = None
    available_from: Optional[date] = None
    available_until: Optional[date] = None
    price_per_unit: float
    buyer_types_open_to: Optional[List[str]] = None # ["consumer", "restaurant", ...]
    provides_transport: Optional[bool] = False
    description: Optional[str] = None

class ProductResponse(BaseModel):
    id: UUID
    farm_id: UUID
    product_type: str
    product_variety: Optional[str]
    available_volume: float
    volume_unit: Optional[str]
    harvest_date: Optional[date]
    available_from: Optional[date]
    available_until: Optional[date]
    price_per_unit: float
    buyer_types_open_to: Optional[List[str]]
    quality_grade: Optional[str]
    quality_score: Optional[float]
    quality_inspection_id: Optional[UUID]
    status: str
    provides_transport: Optional[bool]
    description: Optional[str]
    created_at: datetime

    class Config:
        from_attributes = True

# ==========================================
# QUALITY SCHEMAS
# ==========================================
class QualityInspectionResponse(BaseModel):
    id: UUID
    product_id: Optional[UUID]
    order_id: Optional[UUID]
    inspection_level: str # farm|delivery
    image_url: str
    cv_results: Optional[Dict[str, Any]]
    quality_score: float
    quality_grade: Optional[str]
    defects_detected: Optional[List[Any]]
    model_confidence: Optional[float]
    inspector_id: Optional[UUID]
    created_at: datetime

    class Config:
        from_attributes = True

# ==========================================
# ORDER SCHEMAS
# ==========================================
class OrderCreate(BaseModel):
    product_id: UUID
    ordered_volume: float
    price_per_unit: float
    delivery_date: Optional[date] = None
    delivery_location_address: Optional[str] = None
    special_requests: Optional[str] = None

class OrderNegotiate(BaseModel):
    counter_volume: float
    counter_price: float
    counter_date: Optional[date] = None

class OrderReject(BaseModel):
    reason: str

class OrderResponse(BaseModel):
    id: UUID
    product_id: UUID
    farmer_id: UUID
    buyer_id: UUID
    ordered_volume: float
    volume_unit: Optional[str]
    price_per_unit: float
    total_price: Optional[float]
    delivery_date: Optional[date]
    delivery_location_address: Optional[str]
    special_requests: Optional[str]
    status: str
    negotiation_history: List[Dict[str, Any]]
    farm_inspection_id: Optional[UUID]
    delivery_inspection_id: Optional[UUID]
    quality_variance_percent: Optional[float]
    variance_acceptable: Optional[bool]
    dispute_flag: bool
    dispute_reason: Optional[str]
    dispute_status: Optional[str]
    created_at: datetime

    class Config:
        from_attributes = True

# ==========================================
# PAYMENT SCHEMAS
# ==========================================
class PaymentMarkPaid(BaseModel):
    reference_number: str
    payment_method: str # bank_transfer|platform_mock

class PaymentResponse(BaseModel):
    id: UUID
    order_id: UUID
    farmer_id: UUID
    buyer_id: UUID
    amount: float
    currency: str
    payment_method: Optional[str]
    paid_date: Optional[date]
    status: str
    invoice_url: Optional[str]
    reference_number: Optional[str]
    created_at: datetime

    class Config:
        from_attributes = True

# ==========================================
# DISPUTE SCHEMAS
# ==========================================
class DisputeResolve(BaseModel):
    resolution_decision: str # full_payment|partial_payment|refund_buyer
    refund_amount: float # parsed or extracted
    resolution_notes: str # rationale

# ==========================================
# RATING SCHEMAS
# ==========================================
class RatingReviewCreate(BaseModel):
    order_id: UUID
    ratee_id: UUID
    rating_stars: int
    quality_consistency: Optional[int] = None
    timeliness: Optional[int] = None
    communication: Optional[int] = None
    reliability: Optional[int] = None
    packaging_care: Optional[int] = None
    review_text: Optional[str] = None

# ==========================================
# MESSAGE SCHEMAS
# ==========================================
class MessageCreate(BaseModel):
    recipient_id: UUID
    order_id: Optional[UUID] = None
    product_id: Optional[UUID] = None
    message_text: str

class MessageResponse(BaseModel):
    id: UUID
    sender_id: UUID
    recipient_id: UUID
    order_id: Optional[UUID]
    product_id: Optional[UUID]
    message_text: str
    attachment_url: Optional[str]
    created_at: datetime

    class Config:
        from_attributes = True
