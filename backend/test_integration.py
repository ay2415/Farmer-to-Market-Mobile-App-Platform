import os
import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.main import app
from app.core.database import Base, get_db
from app.models.database_models import User, Farm, HubContract, Product, Order
from app.core.config import settings

# Test Database configuration (SQLite file for clean tests)
SQLALCHEMY_DATABASE_URL = "sqlite:///./test.db"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def override_get_db():
    try:
        db = TestingSessionLocal()
        yield db
    finally:
        db.close()

app.dependency_overrides[get_db] = override_get_db

@pytest.fixture(autouse=True)
def run_around_tests():
    # Setup: create tables
    Base.metadata.create_all(bind=engine)
    yield
    # Teardown: drop tables
    Base.metadata.drop_all(bind=engine)
    # Remove test file
    if os.path.exists("./test.db"):
        try:
            os.remove("./test.db")
        except Exception:
            pass

client = TestClient(app)

def test_read_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"

def test_complete_platform_workflow():
    # 1. Register a Farmer
    farmer_payload = {
        "email": "farmer_test@gmail.com",
        "password": "testpassword123",
        "role": "farmer",
        "name": "John Farmer",
        "phone": "+353899999999"
    }
    register_res = client.post("/api/auth/register", json=farmer_payload)
    assert register_res.status_code == 201
    reg_data = register_res.json()
    farmer_id = reg_data["id"]
    
    # 2. Verify OTP
    otp_payload = {
        "user_id": farmer_id,
        "otp": settings.DEFAULT_OTP
    }
    otp_res = client.post("/api/auth/verify-otp", json=otp_payload)
    assert otp_res.status_code == 200
    
    # 3. Register a Buyer (Retailer)
    buyer_payload = {
        "email": "retailer_test@gmail.com",
        "password": "buyerpassword123",
        "role": "retailer",
        "name": "Supermarket Dublin",
        "phone": "+353877777777"
    }
    buyer_reg_res = client.post("/api/auth/register", json=buyer_payload)
    assert buyer_reg_res.status_code == 201
    buyer_id = buyer_reg_res.json()["id"]
    
    # Verify Buyer OTP
    client.post("/api/auth/verify-otp", json={"user_id": buyer_id, "otp": settings.DEFAULT_OTP})
    
    # 4. Login Farmer to get Token
    login_res = client.post("/api/auth/login", json={
        "email": "farmer_test@gmail.com",
        "password": "testpassword123"
    })
    assert login_res.status_code == 200
    farmer_token = login_res.json()["access_token"]
    farmer_headers = {"Authorization": f"Bearer {farmer_token}"}
    
    # 5. Create Farm Profile
    farm_payload = {
        "farm_name": "Killarney Organic Farm",
        "location_address": "Killarney, Kerry",
        "location_lat": 52.0599,
        "location_lng": -9.5044,
        "size_hectares": 24.5,
        "organic_certification_body": "IOFGA",
        "organic_certification_number": "IE-ORG-02",
        "farm_type": "produce",
        "description": "Premium organic vegetables"
    }
    farm_res = client.post("/api/farms", json=farm_payload, headers=farmer_headers)
    assert farm_res.status_code == 201
    farm_id = farm_res.json()["id"]
    
    # 6. Path 1: Create Hub/Aggregator Contract
    contract_payload = {
        "hub_name": "Teagasc Regional Aggregator",
        "product_type": "Vegetables",
        "committed_volume": 1000.0,
        "volume_unit": "kg",
        "price_per_unit": 0.85
    }
    contract_res = client.post(f"/api/farms/{farm_id}/contracts", json=contract_payload, headers=farmer_headers)
    assert contract_res.status_code == 201
    
    # 7. Path 2: Create Surplus Product Listing (initial status: pending_quality)
    product_payload = {
        "product_type": "Tomato",
        "product_variety": "Plum",
        "available_volume": 150.0,
        "volume_unit": "kg",
        "price_per_unit": 2.50,
        "buyer_types_open_to": ["retailer", "restaurant"]
    }
    product_res = client.post(f"/api/farms/{farm_id}/products", json=product_payload, headers=farmer_headers)
    assert product_res.status_code == 201
    product_id = product_res.json()["id"]
    
    # Verify the product is initially pending quality check
    assert product_res.json()["status"] == "pending_quality"
    
    # 8. Run CV analyze on product (farm level) -> passes grade A and publishes listing
    # We will simulate the analysis by uploading a mock image
    import io
    file_data = io.BytesIO(b"dummy image data")
    analyze_res = client.post(
        "/api/quality/analyze",
        data={"product_id": str(product_id), "level": "farm"},
        files={"image": ("tomato.jpg", file_data, "image/jpeg")},
        headers=farmer_headers
    )
    assert analyze_res.status_code == 200
    assert analyze_res.json()["grade"] in ["A", "B", "C", "Reject"]
    
    # If the mock CV analyzer returns A or B, the product status should automatically change to "listed"
    prod_check = client.get(f"/api/products/{product_id}")
    assert prod_check.status_code == 200
    assert prod_check.json()["status"] == "listed"
    
    # 9. Buyer Login to get Token
    buyer_login_res = client.post("/api/auth/login", json={
        "email": "retailer_test@gmail.com",
        "password": "buyerpassword123"
    })
    buyer_token = buyer_login_res.json()["access_token"]
    buyer_headers = {"Authorization": f"Bearer {buyer_token}"}
    
    # 10. Place Order
    order_payload = {
        "product_id": str(product_id),
        "ordered_volume": 50.0,
        "price_per_unit": 2.50,
        "delivery_location_address": "Dublin City Store"
    }
    order_res = client.post("/api/orders", json=order_payload, headers=buyer_headers)
    assert order_res.status_code == 201
    order_id = order_res.json()["id"]
    
    # 11. Negotiate order (Buyer counters volume and price)
    negotiate_payload = {
        "counter_volume": 40.0,
        "counter_price": 2.20
    }
    negotiate_res = client.put(f"/api/orders/{order_id}/negotiate", json=negotiate_payload, headers=buyer_headers)
    assert negotiate_res.status_code == 200
    assert negotiate_res.json()["status"] == "negotiating"
    assert negotiate_res.json()["ordered_volume"] == 40.0
    assert negotiate_res.json()["price_per_unit"] == 2.20
    
    # 12. Confirm counter negotiation (Farmer confirms)
    confirm_res = client.put(f"/api/orders/{order_id}/confirm", headers=farmer_headers)
    assert confirm_res.status_code == 200
    assert confirm_res.json()["status"] == "confirmed"

def test_nearest_stores_and_phase3_fields():
    # 1. Register a Farmer
    farmer_payload = {
        "email": "farmer_phase3@gmail.com",
        "password": "testpassword123",
        "role": "farmer",
        "name": "Phase3 Farmer",
        "phone": "+353899999990"
    }
    register_res = client.post("/api/auth/register", json=farmer_payload)
    assert register_res.status_code == 201
    farmer_data = register_res.json()
    farmer_id = farmer_data["id"]

    # Verify OTP
    client.post("/api/auth/verify-otp", json={"user_id": farmer_id, "otp": settings.DEFAULT_OTP})

    # Log in
    login_res = client.post("/api/auth/login", json={"email": "farmer_phase3@gmail.com", "password": "testpassword123"})
    farmer_token = login_res.json()["access_token"]
    farmer_headers = {"Authorization": f"Bearer {farmer_token}"}

    # Register a Retailer Store
    retailer_payload = {
        "email": "retailer_phase3@gmail.com",
        "password": "testpassword123",
        "role": "retailer",
        "name": "Phase3 Retailer Store",
        "phone": "+353899999991"
    }
    retailer_reg = client.post("/api/auth/register", json=retailer_payload)
    assert retailer_reg.status_code == 201
    retailer_data = retailer_reg.json()
    retailer_id = retailer_data["id"]

    # Verify Retailer OTP
    client.post("/api/auth/verify-otp", json={"user_id": retailer_id, "otp": settings.DEFAULT_OTP})

    # Log in Retailer to update their profile location coordinates
    ret_login = client.post("/api/auth/login", json={"email": "retailer_phase3@gmail.com", "password": "testpassword123"})
    # Let's update retailer's location coordinates in the DB session directly
    # Wait, we can also simulate it or verify via SQLite connection
    # Actually, we can fetch the user database object directly from Session
    db = next(override_get_db())
    import uuid
    ret_user = db.query(User).filter(User.id == uuid.UUID(retailer_id)).first()
    ret_user.location_address = "Limerick City Centre"
    ret_user.location_lat = 52.668
    ret_user.location_lng = -8.625
    db.commit()

    # Create Farm Profile with Phase 3 location, eircode, and crops
    farm_payload = {
        "farm_name": "Phase3 Kerry Farms",
        "location_address": "Killarney, Kerry",
        "location_lat": 52.060,
        "location_lng": -9.506,
        "size_hectares": 12.5,
        "organic_certification_body": "IOFGA",
        "organic_certification_number": "Organic-999",
        "eircode": "V92 X123",
        "crop_types_grown": "Tomato, Spinach, Potatoes",
        "production_history": "2025: 8,000 kg"
    }
    farm_res = client.post("/api/farms", json=farm_payload, headers=farmer_headers)
    assert farm_res.status_code == 201
    farm_data = farm_res.json()
    farm_id = farm_data["id"]
    assert farm_data["eircode"] == "V92 X123"
    assert farm_data["crop_types_grown"] == "Tomato, Spinach, Potatoes"

    # Create Contract with contract_name and daily_due_volume
    contract_payload = {
        "hub_name": "Limerick Hub Ltd",
        "contract_name": "Organic Tomato Supply Contract",
        "product_type": "Tomato",
        "committed_volume": 1200.0,
        "daily_due_volume": 950.0,
        "price_per_unit": 1.15,
        "collection_schedule": "daily"
    }
    contract_res = client.post(f"/api/farms/{farm_id}/contracts", json=contract_payload, headers=farmer_headers)
    assert contract_res.status_code == 201
    contract_data = contract_res.json()
    assert contract_data["contract_name"] == "Organic Tomato Supply Contract"
    assert contract_data["daily_due_volume"] == 950.0

    # Create Product listing with provides_transport
    product_payload = {
        "product_type": "Tomato",
        "product_variety": "Plum",
        "available_volume": 200.0,
        "price_per_unit": 1.35,
        "provides_transport": True,
        "description": "Premium organic plum tomatoes"
    }
    product_res = client.post(f"/api/farms/{farm_id}/products", json=product_payload, headers=farmer_headers)
    assert product_res.status_code == 201
    product_data = product_res.json()
    assert product_data["provides_transport"] is True

    # Call Nearest Stores API
    nearest_res = client.get("/api/farms/me/nearest-stores", headers=farmer_headers)
    assert nearest_res.status_code == 200
    nearest_data = nearest_res.json()
    assert len(nearest_data) > 0
    assert nearest_data[0]["name"] == "Phase3 Retailer Store"
    assert nearest_data[0]["distance_km"] > 0

