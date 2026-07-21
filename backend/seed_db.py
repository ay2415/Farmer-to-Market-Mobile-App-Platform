import sys
import os
import uuid

sys.path.insert(0, ".")

from app.core.database import SessionLocal, Base, engine
from app.core.security import get_password_hash
from app.models.database_models import User, Farm, HubContract, SeasonalDemand, BuyerSearch

def seed():
    print("[*] Seeding database with players, stores, and eircodes...")
    db = SessionLocal()
    
    # 1. Clear database and tables to start clean
    print("[*] Recreating database tables...")
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)
    
    # Hashed password for all users
    pwd_hash = get_password_hash("password")
    
    # 2. Seed Stores / Buyers (Retailers, CSAs, Supermarkets, Restaurants)
    stores_data = [
        {
            "name": "SuperValu Dublin Abbey St",
            "email": "supervalu@gmail.com",
            "role": "supermarket",
            "location_address": "Abbey Street Upper, Dublin 1",
            "location_lat": 53.3498,
            "location_lng": -6.2603,
            "phone": "+35318721234"
        },
        {
            "name": "Organic Earth CSA Ranelagh",
            "email": "csa@gmail.com",
            "role": "csa",
            "location_address": "Ranelagh, Dublin 6",
            "location_lat": 53.3150,
            "location_lng": -6.2201,
            "phone": "+35314971234"
        },
        {
            "name": "Fallon & Byrne Dublin 2",
            "email": "fallon@gmail.com",
            "role": "retailer",
            "location_address": "Exchequer St, Dublin 2",
            "location_lat": 53.3425,
            "location_lng": -6.2642,
            "phone": "+35316701234"
        },
        {
            "name": "The Greenhouse Restaurant",
            "email": "greenhouse@gmail.com",
            "role": "restaurant",
            "location_address": "Dawson St, Dublin 2",
            "location_lat": 53.3411,
            "location_lng": -6.2588,
            "phone": "+35316771234"
        }
    ]
    
    for s in stores_data:
        user = User(
            id=uuid.uuid4(),
            email=s["email"],
            password_hash=pwd_hash,
            role=s["role"],
            name=s["name"],
            phone=s["phone"],
            location_address=s["location_address"],
            location_lat=s["location_lat"],
            location_lng=s["location_lng"],
            verified=True
        )
        db.add(user)
        print(f"  [+] Seeding store: {s['name']} ({s['role']})")
        
    # 3. Seed Farmer
    farmer_user = User(
        id=uuid.uuid4(),
        email="panda@gmail.com",
        password_hash=pwd_hash,
        role="farmer",
        name="Panda Farmer",
        phone="+353871234567",
        location_address="Swords, Co. Dublin",
        location_lat=53.4500,
        location_lng=-6.2200,
        verified=True
    )
    db.add(farmer_user)
    db.flush()
    print("  [+] Seeding farmer: Panda Farmer (panda@gmail.com)")
    
    # 4. Create Farm profile for the farmer
    farm = Farm(
        id=uuid.uuid4(),
        user_id=farmer_user.id,
        farm_name="Swords Green Hills Organic Farm",
        location_address="Swords, Co. Dublin",
        location_lat=53.4500,
        location_lng=-6.2200,
        size_hectares=18.5,
        organic_certification_body="Irish Organic Association",
        organic_certification_number="IE-ORG-03",
        farm_type="produce",
        description="Premium organic tomatoes, onions, and root vegetables",
        eircode="K67 T6X0",
        crop_types_grown="Tomato, Onion, Potato, Carrot",
        production_history="2025: 14,000 kg yield, 2024: 11,200 kg yield",
        reputation_score=4.9,
        total_orders_completed=15
    )
    db.add(farm)
    db.flush()
    print(f"  [+] Seeding farm profile: {farm.farm_name} (Eircode: {farm.eircode})")
    
    # 5. Seed some Hub contracts for this farm
    contract = HubContract(
        id=uuid.uuid4(),
        farm_id=farm.id,
        hub_name="Teagasc Regional Hub",
        contract_name="Co. Dublin Tomato Supply Agreement",
        product_type="Tomatoes",
        committed_volume=1200.0,
        daily_due_volume=100.0,
        volume_unit="kg",
        price_per_unit=1.10,
        contract_status="active"
    )
    db.add(contract)
    print("  [+] Seeding Hub Contract: Co. Dublin Tomato Supply Agreement")
    
    # 6. Seed Seasonal Demand Baselines (Irish growing patterns, Bord Bia estimates)
    # Format: product_type -> [Jan, Feb, Mar, Apr, May, Jun, Jul, Aug, Sep, Oct, Nov, Dec]
    seasonal_data = {
        "Tomato":  [30, 28, 35, 45, 60, 78, 92, 95, 88, 72, 48, 32],
        "Onion":   [55, 52, 50, 48, 55, 62, 70, 75, 78, 72, 65, 58],
        "Potato":  [60, 58, 55, 50, 52, 58, 65, 72, 80, 85, 78, 68],
        "Carrot":  [50, 48, 45, 42, 48, 55, 68, 75, 80, 82, 72, 58],
        "Lettuce": [25, 28, 35, 48, 62, 75, 82, 80, 70, 55, 35, 22],
        "Milk":    [65, 62, 58, 55, 60, 72, 78, 80, 75, 68, 62, 60],
    }
    
    for product, monthly_values in seasonal_data.items():
        for month_idx, demand_pct in enumerate(monthly_values, start=1):
            entry = SeasonalDemand(
                id=uuid.uuid4(),
                product_type=product,
                month=month_idx,
                demand_percent=float(demand_pct),
                source_label="Bord Bia Seasonal Estimate"
            )
            db.add(entry)
    print("  [+] Seeded seasonal demand baselines for 6 produce types × 12 months (72 rows)")
    
    db.commit()
    db.close()
    print("[+] Database seeding complete! You can now log in online.")

if __name__ == "__main__":
    seed()
