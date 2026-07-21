from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from datetime import timedelta, datetime
from app.core.config import settings
from app.core.database import get_db
from app.core.security import (
    create_access_token,
    create_refresh_token,
    get_password_hash,
    verify_password
)
from app.models.database_models import User
from app.schemas.schemas import (
    UserRegister,
    UserRegisterResponse,
    OTPVerify,
    UserLogin,
    TokenResponse,
    TokenUser
)
from app.api.deps import get_current_user

router = APIRouter()

@router.post("/register", response_model=UserRegisterResponse, status_code=status.HTTP_201_CREATED)
def register(user_in: UserRegister, db: Session = Depends(get_db)):
    # Check if email exists
    if db.query(User).filter(User.email == user_in.email).first():
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Email already registered"
        )
        
    # Create new user
    hashed_password = get_password_hash(user_in.password)
    user = User(
        email=user_in.email,
        password_hash=hashed_password,
        role=user_in.role,
        name=user_in.name,
        phone=user_in.phone,
        verified=False, # Must verify OTP
        is_active=True
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    
    otp_code = settings.DEFAULT_OTP
    
    return UserRegisterResponse(
        id=user.id,
        email=user.email,
        message=f"Registration successful. Verification OTP code is {otp_code}."
    )

@router.post("/verify-otp", status_code=status.HTTP_200_OK)
def verify_otp(otp_in: OTPVerify, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == otp_in.user_id).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
        
    if otp_in.otp != settings.DEFAULT_OTP:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid or expired OTP"
        )
        
    user.verified = True
    db.commit()
    
    return {
        "message": "OTP verified successfully",
        "next_step": "profile_completion"
    }

@router.post("/login", response_model=TokenResponse)
def login(login_in: UserLogin, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.email == login_in.email).first()
    if not user or not verify_password(login_in.password, user.password_hash):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password"
        )
        
    if not user.verified:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Account not verified. Please verify OTP first."
        )

    # Generate tokens
    access_token = create_access_token(subject=user.id)
    
    return TokenResponse(
        access_token=access_token,
        token_type="bearer",
        user=TokenUser(
            id=user.id,
            email=user.email,
            role=user.role,
            name=user.name,
            location_address=user.location_address,
            location_lat=user.location_lat,
            location_lng=user.location_lng,
            verified=user.verified
        )
    )

@router.get("/me", response_model=TokenUser)
def get_me(current_user: User = Depends(get_current_user)):
    return TokenUser(
        id=current_user.id,
        email=current_user.email,
        role=current_user.role,
        name=current_user.name,
        location_address=current_user.location_address,
        location_lat=current_user.location_lat,
        location_lng=current_user.location_lng,
        verified=current_user.verified
    )
