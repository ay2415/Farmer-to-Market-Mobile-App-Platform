import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from app.core.config import settings
from app.core.database import engine, Base
from app.api.v1 import (
    auth, farms, contracts, products, quality, 
    orders, payments, disputes, ratings, messages, 
    admin, notifications, demand
)

# Create database tables (SQLite fallback setup)
try:
    Base.metadata.create_all(bind=engine)
except Exception as e:
    import sys
    print("Database connection failed. Falling back to local SQLite database: ", e, file=sys.stderr)
    from sqlalchemy import create_engine
    from app.core.database import SessionLocal
    # Bind to local SQLite file
    fallback_engine = create_engine("sqlite:///./organic_platform.db", connect_args={"check_same_thread": False})
    SessionLocal.configure(bind=fallback_engine)
    Base.metadata.create_all(bind=fallback_engine)

app = FastAPI(
    title=settings.PROJECT_NAME,
    version="1.0.0",
    openapi_url=f"{settings.API_V1_STR}/openapi.json"
)

# Set up CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Ensure static directories exist and mount
os.makedirs("static/uploads", exist_ok=True)
os.makedirs("static/invoices", exist_ok=True)
app.mount("/static", StaticFiles(directory="static"), name="static")

# Include Routers
app.include_router(auth.router, prefix=f"{settings.API_V1_STR}/auth", tags=["Auth"])
app.include_router(farms.router, prefix=f"{settings.API_V1_STR}/farms", tags=["Farms"])
app.include_router(contracts.router, prefix=f"{settings.API_V1_STR}", tags=["Contracts"])
app.include_router(products.router, prefix=f"{settings.API_V1_STR}", tags=["Products"])
app.include_router(quality.router, prefix=f"{settings.API_V1_STR}/quality", tags=["Quality CV"])
app.include_router(orders.router, prefix=f"{settings.API_V1_STR}/orders", tags=["Orders"])
app.include_router(payments.router, prefix=f"{settings.API_V1_STR}", tags=["Payments"])
app.include_router(disputes.router, prefix=f"{settings.API_V1_STR}/admin/disputes", tags=["Admin Disputes"])
app.include_router(ratings.router, prefix=f"{settings.API_V1_STR}/ratings", tags=["Ratings"])
app.include_router(messages.router, prefix=f"{settings.API_V1_STR}/messages", tags=["Messages"])
app.include_router(admin.router, prefix=f"{settings.API_V1_STR}/admin", tags=["Admin Operations"])
app.include_router(notifications.router, prefix=f"{settings.API_V1_STR}/notifications", tags=["Notifications"])
app.include_router(demand.router, prefix=f"{settings.API_V1_STR}", tags=["Demand Indicator"])

@app.get("/")
def read_root():
    return {
        "message": f"Welcome to the {settings.PROJECT_NAME} REST API",
        "docs_url": "/docs",
        "status": "healthy"
    }
