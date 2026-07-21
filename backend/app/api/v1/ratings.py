from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from uuid import UUID
from typing import List
from app.core.database import get_db
from app.api.deps import get_current_user
from app.models.database_models import User, RatingReview, Order, Farm
from app.schemas.schemas import RatingReviewCreate

router = APIRouter()

@router.post("", status_code=status.HTTP_201_CREATED)
def submit_rating(
    rating_in: RatingReviewCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    order = db.query(Order).filter(Order.id == rating_in.order_id).first()
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
        
    if current_user.id not in [order.farmer_id, order.buyer_id]:
        raise HTTPException(status_code=403, detail="Not authorized to rate this order")
        
    review = RatingReview(
        order_id=rating_in.order_id,
        rater_id=current_user.id,
        ratee_id=rating_in.ratee_id,
        rating_stars=rating_in.rating_stars,
        quality_consistency=rating_in.quality_consistency,
        timeliness=rating_in.timeliness,
        communication=rating_in.communication,
        reliability=rating_in.reliability,
        packaging_care=rating_in.packaging_care,
        review_text=rating_in.review_text
    )
    db.add(review)
    db.commit()
    
    # Recalculate average reputation score for the ratee farm
    farm = db.query(Farm).filter(Farm.user_id == rating_in.ratee_id).first()
    if farm:
        ratings = db.query(RatingReview).filter(RatingReview.ratee_id == rating_in.ratee_id).all()
        avg_stars = sum(r.rating_stars for r in ratings) / len(ratings)
        farm.reputation_score = round(avg_stars, 2)
        db.commit()
        
    return {"message": "Rating review submitted successfully"}

@router.get("/farms/{farm_id}", response_model=List[RatingReviewCreate])
def get_farm_ratings(farm_id: UUID, db: Session = Depends(get_db)):
    farm = db.query(Farm).filter(Farm.id == farm_id).first()
    if not farm:
        raise HTTPException(status_code=404, detail="Farm not found")
        
    ratings = db.query(RatingReview).filter(RatingReview.ratee_id == farm.user_id).all()
    
    # Convert database models to matching schemas response array
    results = []
    for r in ratings:
        results.append(RatingReviewCreate(
            order_id=r.order_id,
            ratee_id=r.ratee_id,
            rating_stars=r.rating_stars,
            quality_consistency=r.quality_consistency,
            timeliness=r.timeliness,
            communication=r.communication,
            reliability=r.reliability,
            packaging_care=r.packaging_care,
            review_text=r.review_text
        ))
    return results
