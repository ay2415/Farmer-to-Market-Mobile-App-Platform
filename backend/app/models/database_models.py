import uuid
from datetime import datetime, date
from sqlalchemy import Column, Integer, String, Float, Boolean, DateTime, Date, ForeignKey, Text, JSON, Uuid
from sqlalchemy.orm import relationship
from app.core.database import Base

class User(Base):
    __tablename__ = "users"
    
    id = Column(Uuid, primary_key=True, default=uuid.uuid4)
    email = Column(String(255), unique=True, index=True, nullable=False)
    password_hash = Column(String(255), nullable=False)
    role = Column(String(50), nullable=False) # 'farmer', 'consumer', 'retailer', 'restaurant', 'institution', 'aggregator', 'supermarket', 'csa', 'admin', 'transport'
    name = Column(String(255), nullable=False)
    phone = Column(String(20), nullable=True)
    location_address = Column(Text, nullable=True)
    location_lat = Column(Float, nullable=True)
    location_lng = Column(Float, nullable=True)
    verified = Column(Boolean, default=False)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    # Relationships
    farm = relationship("Farm", uselist=False, back_populates="user", cascade="all, delete-orphan")
    sent_messages = relationship("Message", foreign_keys="[Message.sender_id]", back_populates="sender")
    received_messages = relationship("Message", foreign_keys="[Message.recipient_id]", back_populates="recipient")

class Farm(Base):
    __tablename__ = "farms"
    
    id = Column(Uuid, primary_key=True, default=uuid.uuid4)
    user_id = Column(Uuid, ForeignKey("users.id", ondelete="CASCADE"), unique=True, nullable=False)
    farm_name = Column(String(255), nullable=False)
    location_address = Column(Text, nullable=True)
    location_lat = Column(Float, nullable=True)
    location_lng = Column(Float, nullable=True)
    size_hectares = Column(Float, nullable=True)
    organic_certification_body = Column(String(255), nullable=True)
    organic_certification_number = Column(String(255), nullable=True)
    certification_date = Column(Date, nullable=True)
    certification_expiry = Column(Date, nullable=True)
    certification_doc_url = Column(String(500), nullable=True)
    farm_type = Column(String(100), nullable=True) # 'dairy', 'produce', 'mixed'
    description = Column(Text, nullable=True)
    eircode = Column(String(20), nullable=True)
    crop_types_grown = Column(Text, nullable=True)
    production_history = Column(Text, nullable=True)
    reputation_score = Column(Float, default=0.0)
    total_orders_completed = Column(Integer, default=0)
    average_quality_score = Column(Float, nullable=True)
    verified = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.utcnow)

    # Relationships
    user = relationship("User", back_populates="farm")
    contracts = relationship("HubContract", back_populates="farm", cascade="all, delete-orphan")
    products = relationship("Product", back_populates="farm", cascade="all, delete-orphan")

class HubContract(Base):
    __tablename__ = "hub_contracts"
    
    id = Column(Uuid, primary_key=True, default=uuid.uuid4)
    farm_id = Column(Uuid, ForeignKey("farms.id", ondelete="CASCADE"), nullable=False)
    hub_name = Column(String(255), nullable=False)
    contract_name = Column(String(255), nullable=True)
    product_type = Column(String(50), nullable=True) # 'milk', 'veg', etc.
    committed_volume = Column(Float, nullable=False)
    daily_due_volume = Column(Float, nullable=True)
    volume_unit = Column(String(20), nullable=True)
    price_per_unit = Column(Float, nullable=False)
    collection_schedule = Column(String(255), nullable=True)
    contract_status = Column(String(50), default="active") # 'active', 'on hold', 'expired'
    contract_start_date = Column(Date, nullable=True)
    contract_end_date = Column(Date, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    farm = relationship("Farm", back_populates="contracts")

class Product(Base):
    __tablename__ = "products"
    
    id = Column(Uuid, primary_key=True, default=uuid.uuid4)
    farm_id = Column(Uuid, ForeignKey("farms.id", ondelete="CASCADE"), nullable=False)
    product_type = Column(String(100), nullable=False) # 'milk', 'produce', etc.
    product_variety = Column(String(255), nullable=True)
    available_volume = Column(Float, nullable=False)
    volume_unit = Column(String(20), nullable=True)
    harvest_date = Column(Date, nullable=True)
    available_from = Column(Date, nullable=True)
    available_until = Column(Date, nullable=True)
    price_per_unit = Column(Float, nullable=False)
    buyer_types_open_to = Column(JSON, nullable=True) # ["consumer", "restaurant", ...]
    quality_grade = Column(String(1), nullable=True) # 'A', 'B', 'C', 'R'
    quality_score = Column(Float, nullable=True)
    quality_inspection_id = Column(Uuid, nullable=True)
    status = Column(String(50), default="pending_quality") # 'pending_quality', 'listed', 'sold_out', 'archived'
    provides_transport = Column(Boolean, default=False)
    description = Column(Text, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    # Relationships
    farm = relationship("Farm", back_populates="products")
    orders = relationship("Order", back_populates="product", cascade="all, delete")

class QualityInspection(Base):
    __tablename__ = "quality_inspections"
    
    id = Column(Uuid, primary_key=True, default=uuid.uuid4)
    product_id = Column(Uuid, ForeignKey("products.id", ondelete="SET NULL"), nullable=True)
    order_id = Column(Uuid, nullable=True)
    inspection_level = Column(String(50), nullable=False) # 'farm' or 'delivery'
    image_url = Column(String(500), nullable=False)
    cv_results = Column(JSON, nullable=True) # {color, defects, ripeness, size, contamination}
    quality_score = Column(Float, nullable=False)
    quality_grade = Column(String(1), nullable=True)
    defects_detected = Column(JSON, nullable=True)
    model_confidence = Column(Float, nullable=True)
    model_version = Column(String(50), default="yolov8")
    inspector_id = Column(Uuid, ForeignKey("users.id"), nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)

class Order(Base):
    __tablename__ = "orders"
    
    id = Column(Uuid, primary_key=True, default=uuid.uuid4)
    product_id = Column(Uuid, ForeignKey("products.id"), nullable=False)
    farmer_id = Column(Uuid, ForeignKey("users.id"), nullable=False)
    buyer_id = Column(Uuid, ForeignKey("users.id"), nullable=False)
    
    ordered_volume = Column(Float, nullable=False)
    volume_unit = Column(String(20), nullable=True)
    price_per_unit = Column(Float, nullable=False)
    total_price = Column(Float, nullable=True)
    delivery_date = Column(Date, nullable=True)
    delivery_location_address = Column(Text, nullable=True)
    special_requests = Column(Text, nullable=True)
    
    status = Column(String(50), default="pending")
    # 'pending', 'accepted', 'negotiating', 'confirmed', 'quality_verified', 
    # 'in_transit', 'delivered', 'paid', 'completed', 'rejected'
    
    negotiation_history = Column(JSON, default=list) # [{volume, price, date, proposed_by}]
    
    farm_inspection_id = Column(Uuid, ForeignKey("quality_inspections.id"), nullable=True)
    delivery_inspection_id = Column(Uuid, ForeignKey("quality_inspections.id"), nullable=True)
    
    quality_variance_percent = Column(Float, nullable=True)
    variance_acceptable = Column(Boolean, nullable=True)
    
    dispute_flag = Column(Boolean, default=False)
    dispute_reason = Column(Text, nullable=True)
    dispute_status = Column(String(50), nullable=True) # 'open', 'resolved', 'closed'
    dispute_resolution = Column(String(50), nullable=True) # 'full_payment', 'partial_payment', 'refund_buyer'
    dispute_rationale = Column(Text, nullable=True)
    
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    product = relationship("Product", back_populates="orders")
    payments = relationship("Payment", back_populates="order", cascade="all, delete-orphan")
    reviews = relationship("RatingReview", back_populates="order", cascade="all, delete-orphan")

class Payment(Base):
    __tablename__ = "payments"
    
    id = Column(Uuid, primary_key=True, default=uuid.uuid4)
    order_id = Column(Uuid, ForeignKey("orders.id"), nullable=False)
    farmer_id = Column(Uuid, ForeignKey("users.id"), nullable=False)
    buyer_id = Column(Uuid, ForeignKey("users.id"), nullable=False)
    amount = Column(Float, nullable=False)
    currency = Column(String(10), default="EUR")
    payment_method = Column(String(50), nullable=True) # 'bank_transfer', 'platform_mock'
    due_date = Column(Date, nullable=True)
    paid_date = Column(Date, nullable=True)
    status = Column(String(50), default="pending") # 'pending', 'paid', 'held', 'refunded', 'partial'
    invoice_url = Column(String(500), nullable=True)
    reference_number = Column(String(255), nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    order = relationship("Order", back_populates="payments")

class RatingReview(Base):
    __tablename__ = "ratings_reviews"
    
    id = Column(Uuid, primary_key=True, default=uuid.uuid4)
    order_id = Column(Uuid, ForeignKey("orders.id"), nullable=False)
    rater_id = Column(Uuid, ForeignKey("users.id"), nullable=False)
    ratee_id = Column(Uuid, ForeignKey("users.id"), nullable=False)
    rating_stars = Column(Integer, nullable=False)
    quality_consistency = Column(Integer, nullable=True)
    timeliness = Column(Integer, nullable=True)
    communication = Column(Integer, nullable=True)
    reliability = Column(Integer, nullable=True)
    packaging_care = Column(Integer, nullable=True)
    review_text = Column(Text, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    order = relationship("Order", back_populates="reviews")

class Message(Base):
    __tablename__ = "messages"
    
    id = Column(Uuid, primary_key=True, default=uuid.uuid4)
    sender_id = Column(Uuid, ForeignKey("users.id"), nullable=False)
    recipient_id = Column(Uuid, ForeignKey("users.id"), nullable=False)
    order_id = Column(Uuid, ForeignKey("orders.id"), nullable=True)
    product_id = Column(Uuid, ForeignKey("products.id"), nullable=True)
    message_text = Column(Text, nullable=False)
    attachment_url = Column(String(500), nullable=True)
    read_at = Column(DateTime, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    sender = relationship("User", foreign_keys=[sender_id], back_populates="sent_messages")
    recipient = relationship("User", foreign_keys=[recipient_id], back_populates="received_messages")

class Notification(Base):
    __tablename__ = "notifications"
    
    id = Column(Uuid, primary_key=True, default=uuid.uuid4)
    user_id = Column(Uuid, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    notification_type = Column(String(100), nullable=True)
    message = Column(Text, nullable=False)
    action_url = Column(String(500), nullable=True)
    read_at = Column(DateTime, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)

class AuditLog(Base):
    __tablename__ = "audit_logs"
    
    id = Column(Uuid, primary_key=True, default=uuid.uuid4)
    order_id = Column(Uuid, nullable=True)
    action = Column(String(100), nullable=False)
    actor_id = Column(Uuid, nullable=True)
    actor_role = Column(String(50), nullable=True)
    details = Column(JSON, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)

class TransportJob(Base):
    __tablename__ = "transport_jobs"
    
    id = Column(Uuid, primary_key=True, default=uuid.uuid4)
    order_id = Column(Uuid, ForeignKey("orders.id"), nullable=False)
    pickup_address = Column(Text, nullable=True)
    delivery_address = Column(Text, nullable=True)
    volume = Column(Float, nullable=True)
    volume_unit = Column(String(20), nullable=True)
    pickup_date = Column(Date, nullable=True)
    delivery_date = Column(Date, nullable=True)
    status = Column(String(50), default="available") # 'available', 'assigned', 'in_transit', 'delivered'
    driver_id = Column(Uuid, ForeignKey("users.id"), nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)

class SeasonalDemand(Base):
    """
    Baseline seasonal demand percentages per product type per month.
    Used as a fallback when insufficient real buyer activity data exists (cold-start).
    Labelled 'seasonal estimate' in the UI when active.
    """
    __tablename__ = "seasonal_demand"
    
    id = Column(Uuid, primary_key=True, default=uuid.uuid4)
    product_type = Column(String(100), nullable=False)  # e.g. 'Tomato', 'Onion', 'Potato'
    month = Column(Integer, nullable=False)  # 1-12
    demand_percent = Column(Float, nullable=False)  # 0-100
    source_label = Column(String(100), default="Bord Bia Seasonal Estimate")
    
class BuyerSearch(Base):
    """
    Tracks buyer search/browse activity per product type.
    Used to compute real demand signals when enough data exists.
    """
    __tablename__ = "buyer_searches"
    
    id = Column(Uuid, primary_key=True, default=uuid.uuid4)
    buyer_id = Column(Uuid, ForeignKey("users.id"), nullable=True)
    product_type = Column(String(100), nullable=False)
    search_query = Column(String(255), nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)

