import uuid
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from datetime import datetime, date
from typing import List, Optional
from app.core.database import get_db
from app.api.deps import get_current_active_user
from app.models.database_models import User, Order, Transaction, Invoice, RatingReview, Dispute, Farmer, Retailer, TransportPartner
from app.schemas.payment import (
    PaymentInitiate,
    PaymentInitiateResponse,
    PaymentConfirm,
    PaymentConfirmResponse,
    RatingReviewCreate,
    DisputeResolve
)

router = APIRouter()

@router.post("/initiate", response_model=PaymentInitiateResponse)
def initiate_payment(
    pay_in: PaymentInitiate,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    order = db.query(Order).filter(Order.order_id == pay_in.order_id).first()
    if not order:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Order not found")
        
    # Create mock transaction reference
    txn_ref = f"TXN_{uuid.uuid4().hex[:12].upper()}"
    
    # Platform commission calculation (5%)
    commission = pay_in.amount * 0.05
    settlement = pay_in.amount - commission
    
    txn = Transaction(
        order_id=pay_in.order_id,
        farmer_id=order.farmer_id,
        retailer_id=order.retailer_id,
        amount=pay_in.amount,
        currency=pay_in.currency,
        payment_method=pay_in.payment_method,
        payment_gateway="razorpay_mock",
        transaction_reference_id=txn_ref,
        payment_status="pending",
        platform_commission_percent=5.0,
        platform_commission_amount=commission,
        farmer_settlement_amount=settlement,
        settlement_status="pending"
    )
    db.add(txn)
    db.commit()
    db.refresh(txn)
    
    return PaymentInitiateResponse(
        transaction_id=str(txn.transaction_id),
        payment_gateway="razorpay_mock",
        payment_link=f"https://checkout.razorpay.com/mock_pay?txn={txn.transaction_id}",
        expires_in=600
    )

@router.post("/confirm", response_model=PaymentConfirmResponse)
def confirm_payment(
    confirm_in: PaymentConfirm,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    txn = db.query(Transaction).filter(Transaction.transaction_id == int(confirm_in.transaction_id)).first()
    if not txn:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Transaction not found")
        
    txn.payment_status = "completed"
    txn.payment_completed_at = datetime.utcnow()
    txn.settlement_status = "settled"
    txn.settlement_date = datetime.utcnow()
    
    # Update order status to payment_complete
    order = txn.order
    if order:
        order.order_status = "payment_complete"
        
    # Generate digital Invoice
    inv_number = f"INV-{txn.transaction_id}-{datetime.utcnow().strftime('%Y%m%d')}"
    invoice = Invoice(
        transaction_id=txn.transaction_id,
        order_id=txn.order_id,
        invoice_number=inv_number,
        invoice_date=date.today(),
        invoice_pdf_url=f"/static/invoices/{inv_number}.pdf",
        item_description=f"Direct trade crop settlement for Order #{txn.order_id}",
        quantity=order.quantity_ordered if order else 1.0,
        unit_price=order.agreed_price_per_unit if order else txn.amount,
        subtotal=txn.amount,
        tax_amount=0.0,
        total_amount=txn.amount,
        invoice_status="paid"
    )
    db.add(invoice)
    db.commit()
    
    return PaymentConfirmResponse(
        transaction_id=str(txn.transaction_id),
        payment_status="completed",
        amount=txn.amount,
        farmer_settlement_amount=txn.farmer_settlement_amount
    )

@router.get("/history")
def get_payment_history(
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    # Retrieve based on role
    if current_user.role == "farmer":
        farmer = db.query(Farmer).filter(Farmer.user_id == current_user.user_id).first()
        if not farmer:
            return {"transactions": []}
        txs = db.query(Transaction).filter(Transaction.farmer_id == farmer.farmer_id).all()
    elif current_user.role == "retailer":
        retailer = db.query(Retailer).filter(Retailer.user_id == current_user.user_id).first()
        if not retailer:
            return {"transactions": []}
        txs = db.query(Transaction).filter(Transaction.retailer_id == retailer.retailer_id).all()
    else:
        # Admins or generic user sees all
        txs = db.query(Transaction).all()
        
    result = []
    for t in txs:
        result.append({
            "transaction_id": t.transaction_id,
            "order_id": t.order_id,
            "amount": t.amount,
            "payment_status": t.payment_status,
            "payment_method": t.payment_method,
            "payment_timestamp": t.payment_completed_at,
            "settlement_date": t.settlement_date
        })
        
    return {"total_transactions": len(result), "transactions": result}

@router.post("/rate", status_code=status.HTTP_201_CREATED)
def leave_rating(
    rate_in: RatingReviewCreate,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    order = db.query(Order).filter(Order.order_id == rate_in.order_id).first()
    if not order:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Order not found")
        
    # Determine who is reviewee
    reviewee_id = None
    reviewee_role = None
    
    if current_user.role == "farmer":
        # Farmer rating the Retailer
        retailer = db.query(Retailer).filter(Retailer.retailer_id == order.retailer_id).first()
        reviewee_id = retailer.user_id if retailer else None
        reviewee_role = "retailer"
    elif current_user.role == "retailer":
        # Retailer rating the Farmer
        farmer = db.query(Farmer).filter(Farmer.farmer_id == order.farmer_id).first()
        reviewee_id = farmer.user_id if farmer else None
        reviewee_role = "farmer"
        
    if not reviewee_id:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Unable to resolve reviewee user")
        
    review = RatingReview(
        order_id=rate_in.order_id,
        reviewer_type=current_user.role,
        reviewer_id=current_user.user_id,
        reviewee_type=reviewee_role,
        reviewee_id=reviewee_id,
        rating=rate_in.rating,
        review_text=rate_in.review_text,
        quality_rating=rate_in.quality_rating,
        punctuality_rating=rate_in.punctuality_rating,
        communication_rating=rate_in.communication_rating
    )
    db.add(review)
    db.commit()
    
    # Recalculate average rating for reviewee
    if reviewee_role == "farmer":
        farmer = db.query(Farmer).filter(Farmer.user_id == reviewee_id).first()
        reviews = db.query(RatingReview).filter(RatingReview.reviewee_id == reviewee_id).all()
        farmer.total_reviews = len(reviews)
        farmer.avg_rating = sum(r.rating for r in reviews) / len(reviews)
    elif reviewee_role == "retailer":
        retailer = db.query(Retailer).filter(Retailer.user_id == reviewee_id).first()
        reviews = db.query(RatingReview).filter(RatingReview.reviewee_id == reviewee_id).all()
        retailer.total_reviews = len(reviews)
        retailer.avg_rating = sum(r.rating for r in reviews) / len(reviews)
        
    db.commit()
    return {"message": "Rating submitted successfully"}

@router.post("/dispute", status_code=status.HTTP_201_CREATED)
def raise_dispute(
    order_id: int,
    dispute_type: str,
    description: str,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    order = db.query(Order).filter(Order.order_id == order_id).first()
    if not order:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Order not found")
        
    # Determine raised against
    raised_against_id = order.retailer_id if current_user.role == "farmer" else order.farmer_id
    # Get user_id of raised against
    if current_user.role == "farmer":
        ret = db.query(Retailer).filter(Retailer.retailer_id == order.retailer_id).first()
        against_user_id = ret.user_id if ret else None
    else:
        far = db.query(Farmer).filter(Farmer.farmer_id == order.farmer_id).first()
        against_user_id = far.user_id if far else None
        
    if not against_user_id:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Unable to resolve disputed user")
        
    dispute = Dispute(
        order_id=order_id,
        product_id=order.product_id,
        raised_by=current_user.user_id,
        raised_against=against_user_id,
        dispute_type=dispute_type,
        dispute_description=description,
        dispute_status="open"
    )
    db.add(dispute)
    
    # Update order state
    order.order_status = "disputed"
    
    db.commit()
    return {"message": "Dispute filed successfully", "dispute_id": dispute.dispute_id}
