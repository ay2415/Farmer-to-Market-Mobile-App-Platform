from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func
from datetime import datetime, timedelta

from app.core.database import get_db
from app.api.deps import get_current_user
from app.models.database_models import (
    User, Order, Product, BuyerSearch, SeasonalDemand
)

router = APIRouter()

# Minimum number of real data points before we trust real signals over seasonal fallback
REAL_DATA_THRESHOLD = 5


@router.get("/demand")
def get_demand_index(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Hybrid demand indicator endpoint.
    
    Logic:
    1. Count real buyer activity (orders + searches) per product type in the last 30 days.
    2. If real activity >= REAL_DATA_THRESHOLD, compute demand from real data.
    3. Otherwise, fall back to seasonal baseline for the current month (labelled "seasonal estimate").
    4. Return a sorted list of product types with demand percentages and source labels.
    """
    now = datetime.utcnow()
    current_month = now.month
    thirty_days_ago = now - timedelta(days=30)
    
    # Gather all product types we know about (from listings + seasonal table)
    product_types_from_listings = db.query(Product.product_type).distinct().all()
    product_types_from_seasonal = db.query(SeasonalDemand.product_type).filter(
        SeasonalDemand.month == current_month
    ).distinct().all()
    
    all_types = set()
    for (pt,) in product_types_from_listings:
        all_types.add(pt)
    for (pt,) in product_types_from_seasonal:
        all_types.add(pt)
        
    if not all_types:
        # Provide sensible defaults if database is completely empty
        all_types = {"Tomato", "Onion", "Potato", "Carrot", "Lettuce", "Milk"}
    
    results = []
    
    for product_type in all_types:
        # Count real buyer signals in last 30 days
        order_count = db.query(func.count(Order.id)).join(Product).filter(
            Product.product_type == product_type,
            Order.created_at >= thirty_days_ago
        ).scalar() or 0
        
        search_count = db.query(func.count(BuyerSearch.id)).filter(
            BuyerSearch.product_type == product_type,
            BuyerSearch.created_at >= thirty_days_ago
        ).scalar() or 0
        
        real_activity = order_count + search_count
        
        if real_activity >= REAL_DATA_THRESHOLD:
            # Compute demand from real data
            # Normalize: cap at 100%, scale relative to most active product
            # Each order = 5 points, each search = 1 point
            raw_score = (order_count * 5) + (search_count * 1)
            demand_pct = min(100.0, round(raw_score * 2.0, 1))  # Scale factor
            source = "live"
            label = f"Based on {real_activity} buyer activities (last 30 days)"
        else:
            # Fall back to seasonal baseline
            seasonal = db.query(SeasonalDemand).filter(
                SeasonalDemand.product_type == product_type,
                SeasonalDemand.month == current_month
            ).first()
            
            if seasonal:
                demand_pct = seasonal.demand_percent
                source = "seasonal"
                label = seasonal.source_label or "Bord Bia Seasonal Estimate"
            else:
                # No seasonal data either — use a neutral 50%
                demand_pct = 50.0
                source = "default"
                label = "Insufficient data — neutral estimate"
        
        # Determine demand level label
        if demand_pct >= 75:
            level = "High Demand"
        elif demand_pct >= 50:
            level = "Moderate"
        elif demand_pct >= 25:
            level = "Low Demand"
        else:
            level = "Very Low"
        
        results.append({
            "product_type": product_type,
            "demand_percent": demand_pct,
            "level": level,
            "source": source,
            "label": label,
            "real_orders_30d": order_count,
            "real_searches_30d": search_count
        })
    
    # Sort by demand descending
    results.sort(key=lambda x: x["demand_percent"], reverse=True)
    
    return results


@router.post("/demand/track-search")
def track_buyer_search(
    product_type: str,
    query: str = "",
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Record a buyer's search/browse activity for demand tracking.
    Called automatically when buyers search or view product listings.
    """
    search = BuyerSearch(
        buyer_id=current_user.id,
        product_type=product_type,
        search_query=query
    )
    db.add(search)
    db.commit()
    return {"status": "tracked"}
