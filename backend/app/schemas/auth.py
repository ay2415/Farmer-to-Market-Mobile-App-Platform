from pydantic import BaseModel, EmailStr, Field
from typing import Optional

class DeviceInfo(BaseModel):
    device_type: Optional[str] = None
    device_model: Optional[str] = None
    os_version: Optional[str] = None
    app_version: Optional[str] = None

class UserRegister(BaseModel):
    email: EmailStr
    phone: str = Field(..., description="Phone number with country code")
    password: str = Field(..., min_length=6)
    full_name: str
    role: str = Field(..., pattern="^(farmer|retailer|transport|admin)$")

class UserRegisterResponse(BaseModel):
    user_id: int
    email: str
    message: str

class OTPVerify(BaseModel):
    user_id: int
    otp: str

class UserLogin(BaseModel):
    email: str
    password: str
    device_info: Optional[DeviceInfo] = None

class TokenUser(BaseModel):
    user_id: int
    email: str
    role: str
    full_name: str
    profile_complete: bool

class TokenResponse(BaseModel):
    access_token: str
    refresh_token: str
    expires_in: int
    user: TokenUser

class TokenRefreshRequest(BaseModel):
    refresh_token: str

class TokenRefreshResponse(BaseModel):
    access_token: str
    expires_in: int
