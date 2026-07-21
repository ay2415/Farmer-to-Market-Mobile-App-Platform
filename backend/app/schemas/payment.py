from pydantic import BaseModel
from datetime import datetime
from typing import Optional, List

class PaymentInitiate(BaseModel):
    order_id: int
    amount: float
    currency: Optional[str] = "INR"
    payment_method: str # 'upi', 'bank_transfer', etc.

class PaymentInitiateResponse(BaseModel):
    transaction_id: str
    payment_gateway: str
    payment_link: str
    expires_in: int

class PaymentConfirm(BaseModel):
    transaction_id: str
    payment_gateway_reference_id: str

class PaymentConfirmResponse(BaseModel):
    transaction_id: str
    payment_status: str
    amount: float
    farmer_settlement_amount: float

class DisputeResolve(BaseModel):
    resolution_decision: str # 'favor_farmer', 'favor_retailer', 'partial_refund'
    refund_amount: float
    resolution_notes: str

class RatingReviewCreate(BaseModel):
    order_id: int
    rating: float
    review_text: Optional[str] = None
    quality_rating: Optional[float] = None
    punctuality_rating: Optional[float] = None
    communication_rating: Optional[float] = None
    is_anonymous: Optional[bool] = False
