import os
from pydantic_settings import BaseSettings
from dotenv import load_dotenv

load_dotenv()

class Settings(BaseSettings):
    PROJECT_NAME: str = "Smart Farmer-to-Market Platform"
    API_V1_STR: str = "/api"
    
    SECRET_KEY: str = os.getenv("SECRET_KEY", "96be76e01235123d4e7890abcde8910f11121314151617181920212223242526")
    ALGORITHM: str = os.getenv("ALGORITHM", "HS256")
    ACCESS_TOKEN_EXPIRE_MINUTES: int = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", "60"))
    REFRESH_TOKEN_EXPIRE_DAYS: int = int(os.getenv("REFRESH_TOKEN_EXPIRE_DAYS", "30"))
    
    DATABASE_URL: str = os.getenv("DATABASE_URL", "sqlite:///./farmer_market.db")
    DEFAULT_OTP: str = os.getenv("DEFAULT_OTP", "123456")

    class Config:
        case_sensitive = True

settings = Settings()
