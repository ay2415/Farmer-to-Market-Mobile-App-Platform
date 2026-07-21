# Farmer-to-Market Mobile App Platform
## Complete Project Blueprint & Documentation

**Project Title:** Smart Farmer-to-Market Ecosystem  
**Platform:** Mobile App (iOS + Android)  
**Technology:** React Native, FastAPI, PostgreSQL  
**Status:** Masters Project - CE6013  
**Timeline:** [Your Submission Date]

---

## Table of Contents

1. [Executive Summary](#executive-summary)
2. [Problem Statement](#problem-statement)
3. [Solution Overview](#solution-overview)
4. [System Architecture](#system-architecture)
5. [Technology Stack](#technology-stack)
6. [Database Design](#database-design)
7. [API Documentation](#api-documentation)
8. [Mobile App Screens & Flows](#mobile-app-screens--flows)
9. [CV/AI Quality Inspection Pipeline](#cvai-quality-inspection-pipeline)
10. [Feature Specifications](#feature-specifications)
11. [Security & Authentication](#security--authentication)
12. [Deployment Strategy](#deployment-strategy)
13. [Testing Plan](#testing-plan)
14. [Future Enhancements](#future-enhancements)

---

## 1. Executive Summary

### Project Overview

The **Smart Farmer-to-Market Platform** is a mobile-first application that establishes a seamless digital ecosystem connecting farmers directly with retail markets and wholesalers. The platform eliminates intermediaries, ensures product quality through AI-powered computer vision inspections, provides transparent pricing, and enables efficient logistics and secure digital payments.

### Key Objectives

- ✅ Reduce dependency on agricultural intermediaries
- ✅ Ensure product quality through dual AI inspections (farm & retail level)
- ✅ Enable transparent pricing and direct farmer-to-retailer transactions
- ✅ Provide efficient logistics matching and real-time tracking
- ✅ Create accessible interface for farmers with limited digital literacy
- ✅ Maintain audit trail for all transactions

### Target Users

| User Type | Role | Responsibilities |
|-----------|------|------------------|
| **Farmers** | Product Sellers | Register crops, submit to inspection, arrange transport, receive payments |
| **Retailers/Wholesalers** | Product Buyers | Browse products, verify quality, accept/reject orders, process payments |
| **Transport Partners** | Logistics Providers | Accept delivery jobs, track shipments, confirm delivery |
| **Admin** | Platform Managers | Monitor transactions, resolve disputes, analytics, user management |

### Business Value Proposition

| For Farmers | For Retailers | For Transport |
|------------|--------------|---|
| Direct market access | Guaranteed quality | Steady income |
| Better pricing | Transparent sourcing | Efficient routing |
| Real-time payments | Reduced waste | Flexible scheduling |
| Reduced losses | Trust building | Performance ratings |

---

## 2. Problem Statement

### Current Agricultural Supply Chain Issues

1. **Information Asymmetry**
   - Farmers lack visibility into retail market demands
   - Retailers have limited visibility into farm-level quality

2. **Quality Disputes**
   - No standardized quality assessment at farm level
   - Post-delivery disputes cause payment delays
   - Manual inspections prone to subjective judgments

3. **Logistics Bottlenecks**
   - Transportation access limited for small farmers
   - Inefficient pickup scheduling and routing
   - No real-time tracking capabilities

4. **Payment & Trust Issues**
   - Delayed payments to farmers
   - No secure digital payment mechanisms
   - Difficulty establishing trust between parties

5. **Accessibility Challenges**
   - Complex digital interfaces for farmers with low literacy
   - Language barriers in rural areas
   - High smartphone cost barriers

### Research Validation

- **Industry Interview:** Joe Kelleher (Organic Specialist, Teagasc)
  - Confirmed logistics & quality verification as critical bottlenecks
  - Validated demand for digital coordination platform
  - Identified potential scalability in broader agriculture sector

### Connection to Digital Futures Lab

- Previous DFL project focused on organic dairy coordination
- Insights from organic dairy domain research applied to general agriculture
- Expanded addressable market: fruits, vegetables → multiple retailers/wholesalers
- Maintained core workflow logic; scaled to broader ecosystem

---

## 3. Solution Overview

### Platform Architecture at a Glance

```
MOBILE APP (React Native)
    ↓ (REST API + WebSocket)
BACKEND SERVER (FastAPI)
    ↓ (CV Processing + Business Logic)
CV/AI PIPELINE (YOLOv8 + Python)
    ↓ (Data Persistence)
DATABASE (PostgreSQL)
```

### Workflow: 11-Step End-to-End Process

```
1. Farmer Registration & Profile Setup
   ↓
2. Product Listing Creation
   ├─ Crop type, quantity, harvest date
   ├─ Farm location, expected price
   └─ Estimated pickup date
   ↓
3. Transportation Availability Check
   ├─ YES: Farmer has own transport
   └─ NO: Request platform/retailer transport
   ↓
4. AI Quality Inspection (Farm Level)
   ├─ Capture product images via mobile camera
   ├─ CV model analyzes: freshness, color, size, defects
   └─ Quality score & grade generated
   ↓
5. Product Dispatch
   ├─ Direct transport (if farmer has)
   ├─ Platform transport (nearest partner)
   └─ Retailer transport (direct pickup)
   ↓
6. Real-Time Shipment Tracking
   ├─ GPS location updates
   ├─ Push notifications to all parties
   └─ ETA calculation
   ↓
7. Delivery to Retail Location
   ↓
8. AI Quality Inspection (Retail Level)
   ├─ Retailer captures images at delivery
   ├─ CV model analyzes same metrics
   └─ Quality score & grade generated
   ↓
9. Automated Inspection Comparison
   ├─ Farm vs. Retail inspection reports compared
   ├─ Discrepancies flagged (automated dispute detection)
   └─ Quality verification status determined
   ↓
10. Payment Processing
    ├─ Retailer confirms product acceptance
    ├─ Digital transaction record created
    └─ Secure payment transferred to farmer
    ↓
11. Transaction Completion & Ratings
    ├─ Digital invoices generated
    ├─ Audit trail recorded
    └─ Farmer & retailer ratings updated
```

### Key Features

#### Core Features

1. **Farmer Product Registration**
   - Mobile form for crop details
   - Photo upload capability
   - Harvest date & estimated pickup scheduling

2. **Dual AI Quality Inspection**
   - Computer vision-powered image analysis
   - Automated quality scoring (0-100)
   - Grading system (A, B, C, Reject)
   - Defect detection & classification

3. **Transportation Options**
   - Farmer-owned transport
   - Platform-managed transport (matching algorithm)
   - Retailer-managed transport (direct pickup)

4. **Real-Time Tracking**
   - GPS-based shipment tracking
   - Live ETA updates
   - Push notifications for status changes

5. **Inspection Comparison Engine**
   - Automated comparison of farm vs. retail inspections
   - Variance analysis & flagging
   - Dispute detection & resolution workflow

6. **Secure Payment Processing**
   - Digital payment transactions
   - Invoice generation
   - Transaction history & receipts

7. **User Ratings & Reviews**
   - Farmer reputation scores
   - Retailer reliability scores
   - Transport partner ratings

#### Advanced Features

1. **AI-Powered Voice Assistant** (Future)
   - Voice commands for product registration
   - Multi-language support
   - Query answering & status updates

2. **Logistics Optimization** (Future)
   - Route optimization algorithms
   - Demand forecasting
   - Dynamic pricing

3. **Analytics Dashboard** (Future)
   - Market insights for farmers
   - Buyer behavior patterns
   - Seasonal trends

---

## 4. System Architecture

### High-Level Architecture Diagram

```
┌────────────────────────────────────────────────────────────────┐
│                    MOBILE APPLICATION                          │
│              (React Native - iOS & Android)                    │
├────────────────┬──────────────┬────────────┬────────────────┤
│  Farmer        │  Retailer    │  Transport │  Admin         │
│  Dashboard     │  Dashboard   │  Dashboard │  Dashboard     │
│  & Screens     │  & Screens   │  & Screens │  & Screens     │
└────────────────┴──────────────┴────────────┴────────────────┘
           ↓ (REST API + WebSocket)
┌────────────────────────────────────────────────────────────────┐
│                    BACKEND SERVICES                            │
│                   (FastAPI - Python)                           │
├────────────────────────────────────────────────────────────────┤
│  Auth Service              Payment Service                     │
│  ├─ JWT Token Management   ├─ Transaction Processing         │
│  ├─ OTP Verification       ├─ Invoice Generation             │
│  └─ Session Management     └─ Audit Logging                  │
│                                                                │
│  Product Service           Inspection Service                 │
│  ├─ Product CRUD           ├─ Image Upload & Storage         │
│  ├─ Listing Management     ├─ CV Model Integration           │
│  └─ Inventory Tracking     └─ Report Generation              │
│                                                                │
│  Transport Service         Order Service                      │
│  ├─ Job Matching           ├─ Order Creation & Tracking      │
│  ├─ GPS Tracking           ├─ Status Management              │
│  └─ Route Optimization     └─ Notification Service           │
│                                                                │
│  Admin Service             Analytics Service                  │
│  ├─ User Management        ├─ Dashboard Metrics              │
│  ├─ Dispute Resolution     ├─ Transaction Analytics          │
│  └─ Content Moderation     └─ User Behavior Analysis         │
└────────────────────────────────────────────────────────────────┘
           ↓ (Async Jobs + File Storage)
┌────────────────────────────────────────────────────────────────┐
│                  SUPPORT SERVICES                              │
├────────────────────────────────────────────────────────────────┤
│  CV/AI Pipeline            Message Queue              Storage  │
│  ├─ YOLOv8 Model          ├─ Job Scheduling          ├─ AWS S3│
│  ├─ Image Processing      ├─ Async Processing        ├─ Images│
│  └─ Quality Scoring       └─ Retry Logic             └─ Files │
│                                                                │
│  Cache Layer              Notification System                 │
│  ├─ Redis                 ├─ Firebase Cloud Messaging        │
│  ├─ Session Cache         ├─ Email Service                   │
│  └─ Query Cache           └─ SMS Gateway                      │
└────────────────────────────────────────────────────────────────┘
           ↓ (SQL Queries)
┌────────────────────────────────────────────────────────────────┐
│                    DATABASE LAYER                              │
│                   (PostgreSQL)                                 │
├────────────────────────────────────────────────────────────────┤
│  Users & Auth      Products        Transactions                │
│  Farmers           Listings        Inspections                 │
│  Retailers         Images          Comparisons                 │
│  Transport         History         Payments                    │
│  Admins            Ratings         Disputes                    │
└────────────────────────────────────────────────────────────────┘
```

### Data Flow Architecture

#### Product Registration Flow
```
User Input (Mobile)
    ↓
Form Validation (Client-side)
    ↓
API Request (POST /products)
    ↓
Backend Validation
    ↓
Database Insert (products table)
    ↓
Notification to Nearby Retailers
    ↓
Response to User (Product ID)
```

#### Quality Inspection Flow
```
User Captures Image (Camera)
    ↓
Image Validation & Preprocessing
    ↓
Upload to AWS S3
    ↓
API Request (POST /inspection/process-image)
    ↓
Async Job Queue (Celery/RQ)
    ↓
CV Model Inference (YOLOv8)
    ↓
Quality Scoring Algorithm
    ↓
Store Results in Database
    ↓
Return Results to Mobile App
    ↓
Display Quality Report to User
```

#### Order Fulfillment Flow
```
Retailer Selects Product
    ↓
Create Order (POST /orders)
    ↓
Farmer Notified
    ↓
Farmer Confirms Availability
    ↓
Farm-Level Inspection Conducted
    ↓
Transport Arranged
    ↓
Real-Time GPS Tracking
    ↓
Delivery to Retail Location
    ↓
Retail-Level Inspection
    ↓
Inspection Comparison
    ↓
Quality Verification Result
    ↓
If Approved:
  - Payment Transferred
  - Invoices Generated
  - Ratings Updated
  
If Disputed:
  - Dispute Resolution Flow
  - Admin Review
```

---

## 5. Technology Stack

### Frontend (Mobile)

| Component | Technology | Version | Justification |
|-----------|-----------|---------|---|
| Framework | React Native | 0.72+ | Cross-platform iOS/Android, large community |
| Navigation | React Navigation | 6.x | Flexible navigation patterns |
| State Management | Redux Toolkit | 1.9+ | Centralized state, offline support |
| HTTP Client | Axios | 1.4+ | Promise-based, request interceptors |
| Local Database | SQLite | 4.x | Offline-first architecture |
| Camera | react-native-camera | 4.2+ | Native camera access for inspections |
| Maps & Location | react-native-maps | 1.3+ | GPS tracking, location services |
| Push Notifications | Firebase Cloud Messaging | Latest | Cross-platform notifications |
| Image Caching | react-native-fast-image | 8.x | Optimized image loading |
| UI Components | React Native Paper | 5.x | Material Design components |
| Forms | React Hook Form | 7.x | Efficient form state management |
| Date/Time | date-fns | 2.x | Date formatting & calculations |

### Backend (Server)

| Component | Technology | Version | Justification |
|-----------|-----------|---------|---|
| Framework | FastAPI | 0.100+ | Fast, async, built-in validation |
| Web Server | Uvicorn | 0.23+ | ASGI server, async support |
| Reverse Proxy | Nginx | 1.24+ | Load balancing, static files |
| Database | PostgreSQL | 14+ | Relational, geospatial support (PostGIS) |
| ORM | SQLAlchemy | 2.0+ | SQL toolkit & ORM |
| Authentication | JWT (PyJWT) | 2.8+ | Stateless authentication |
| Async Tasks | Celery | 5.3+ | Distributed task queue |
| Message Broker | Redis | 7.x | Celery broker, caching |
| Email | SendGrid/SMTP | Latest | Email notifications |
| SMS | Twilio | 8.x | SMS OTP verification |
| File Storage | boto3 (AWS S3) | 1.26+ | Image & document storage |

### AI/ML (CV Pipeline)

| Component | Technology | Version | Purpose |
|-----------|-----------|---------|---|
| CV Framework | OpenCV | 4.8+ | Image processing, preprocessing |
| Object Detection | YOLOv8 | 8.0+ | Real-time object detection |
| PyTorch | PyTorch | 2.0+ | Deep learning framework |
| Image Processing | Pillow | 10.x | Image manipulation |
| Numerical | NumPy | 1.24+ | Array operations |
| Data Processing | Pandas | 2.0+ | Data analysis |
| Visualization | Matplotlib | 3.7+ | Debugging & visualization |

### DevOps & Infrastructure

| Component | Technology | Details |
|-----------|-----------|---|
| Containerization | Docker | Containerized FastAPI, PostgreSQL |
| Orchestration | Docker Compose (Dev) / Kubernetes (Prod) | Service management |
| Cloud Provider | AWS / DigitalOcean | Compute, storage, database |
| CI/CD | GitHub Actions / GitLab CI | Automated testing & deployment |
| Database Hosting | AWS RDS | Managed PostgreSQL |
| File Storage | AWS S3 | Image & document storage |
| Monitoring | Prometheus + Grafana | Performance monitoring |
| Logging | ELK Stack / CloudWatch | Centralized logging |

---

## 6. Database Design

### Entity-Relationship Diagram

```
┌─────────────────────────────────────────────────────────────┐
│                       USERS (Base)                          │
├─────────────────────────────────────────────────────────────┤
│ user_id (PK)                                                │
│ email (UNIQUE)                                              │
│ phone (UNIQUE)                                              │
│ password_hash                                               │
│ role (farmer, retailer, transport, admin)                   │
│ full_name                                                   │
│ profile_photo_url                                           │
│ is_verified                                                 │
│ is_active                                                   │
│ created_at                                                  │
│ updated_at                                                  │
└─────────────────────────────────────────────────────────────┘
       ↓              ↓              ↓              ↓
    Farmers      Retailers    Transport        Admins
```

### Complete SQL Schema

```sql
-- ============================================
-- USERS & AUTHENTICATION
-- ============================================

CREATE TABLE users (
  user_id SERIAL PRIMARY KEY,
  email VARCHAR(255) UNIQUE NOT NULL,
  phone VARCHAR(20) UNIQUE NOT NULL,
  password_hash VARCHAR(255) NOT NULL,
  role VARCHAR(50) NOT NULL 
    CHECK (role IN ('farmer', 'retailer', 'transport', 'admin')),
  full_name VARCHAR(255) NOT NULL,
  profile_photo_url VARCHAR(500),
  is_verified BOOLEAN DEFAULT FALSE,
  is_active BOOLEAN DEFAULT TRUE,
  last_login TIMESTAMP,
  created_at TIMESTAMP DEFAULT NOW(),
  updated_at TIMESTAMP DEFAULT NOW()
);

CREATE INDEX idx_users_email ON users(email);
CREATE INDEX idx_users_phone ON users(phone);
CREATE INDEX idx_users_role ON users(role);

-- ============================================
-- FARMER PROFILE
-- ============================================

CREATE TABLE farmers (
  farmer_id SERIAL PRIMARY KEY,
  user_id INT UNIQUE NOT NULL REFERENCES users(user_id) ON DELETE CASCADE,
  farm_name VARCHAR(255) NOT NULL,
  farm_location GEOGRAPHY(POINT, 4326), -- PostGIS geospatial type
  state_district VARCHAR(255),
  soil_type VARCHAR(100),
  farm_area_hectares FLOAT,
  has_own_transport BOOLEAN DEFAULT FALSE,
  transport_vehicle_type VARCHAR(100),
  total_products_listed INT DEFAULT 0,
  total_transactions INT DEFAULT 0,
  avg_rating FLOAT DEFAULT 0,
  total_reviews INT DEFAULT 0,
  bank_account_number VARCHAR(50),
  ifsc_code VARCHAR(20),
  aadhar_number VARCHAR(20),
  kyc_verified BOOLEAN DEFAULT FALSE,
  created_at TIMESTAMP DEFAULT NOW(),
  updated_at TIMESTAMP DEFAULT NOW()
);

CREATE INDEX idx_farmers_location ON farmers USING GIST(farm_location);
CREATE INDEX idx_farmers_user_id ON farmers(user_id);

-- ============================================
-- RETAILER/WHOLESALER PROFILE
-- ============================================

CREATE TABLE retailers (
  retailer_id SERIAL PRIMARY KEY,
  user_id INT UNIQUE NOT NULL REFERENCES users(user_id) ON DELETE CASCADE,
  store_name VARCHAR(255) NOT NULL,
  store_location GEOGRAPHY(POINT, 4326),
  store_type VARCHAR(50) NOT NULL 
    CHECK (store_type IN ('retail', 'wholesale')),
  city VARCHAR(100),
  state_district VARCHAR(100),
  business_registration_number VARCHAR(100),
  gst_number VARCHAR(20),
  store_contact_person VARCHAR(255),
  store_contact_phone VARCHAR(20),
  operating_hours_start TIME,
  operating_hours_end TIME,
  total_orders INT DEFAULT 0,
  avg_rating FLOAT DEFAULT 0,
  total_reviews INT DEFAULT 0,
  bank_account_number VARCHAR(50),
  ifsc_code VARCHAR(20),
  kyc_verified BOOLEAN DEFAULT FALSE,
  created_at TIMESTAMP DEFAULT NOW(),
  updated_at TIMESTAMP DEFAULT NOW()
);

CREATE INDEX idx_retailers_location ON retailers USING GIST(store_location);
CREATE INDEX idx_retailers_store_type ON retailers(store_type);
CREATE INDEX idx_retailers_user_id ON retailers(user_id);

-- ============================================
-- TRANSPORT PARTNERS
-- ============================================

CREATE TABLE transport_partners (
  transport_id SERIAL PRIMARY KEY,
  user_id INT UNIQUE NOT NULL REFERENCES users(user_id) ON DELETE CASCADE,
  vehicle_type VARCHAR(100) NOT NULL, -- Auto, Van, Truck, etc.
  vehicle_registration VARCHAR(50) UNIQUE,
  vehicle_capacity_kg FLOAT,
  current_location GEOGRAPHY(POINT, 4326),
  is_available BOOLEAN DEFAULT TRUE,
  is_online BOOLEAN DEFAULT FALSE,
  last_location_update TIMESTAMP,
  total_deliveries INT DEFAULT 0,
  avg_rating FLOAT DEFAULT 0,
  total_reviews INT DEFAULT 0,
  bank_account_number VARCHAR(50),
  ifsc_code VARCHAR(20),
  insurance_policy_number VARCHAR(100),
  insurance_valid_till DATE,
  kyc_verified BOOLEAN DEFAULT FALSE,
  created_at TIMESTAMP DEFAULT NOW(),
  updated_at TIMESTAMP DEFAULT NOW()
);

CREATE INDEX idx_transport_location ON transport_partners USING GIST(current_location);
CREATE INDEX idx_transport_available ON transport_partners(is_available);
CREATE INDEX idx_transport_user_id ON transport_partners(user_id);

-- ============================================
-- PRODUCTS (Farmer Listings)
-- ============================================

CREATE TABLE products (
  product_id SERIAL PRIMARY KEY,
  farmer_id INT NOT NULL REFERENCES farmers(farmer_id) ON DELETE CASCADE,
  crop_type VARCHAR(100) NOT NULL, -- Tomato, Lettuce, Onion, etc.
  quantity FLOAT NOT NULL,
  unit VARCHAR(50) NOT NULL, -- kg, tonnes, pieces
  harvest_date DATE NOT NULL,
  farm_location GEOGRAPHY(POINT, 4326),
  expected_price_per_unit FLOAT,
  estimated_pickup_date DATE,
  quality_grade_expected VARCHAR(10), -- A, B, C
  crop_variety VARCHAR(100),
  status VARCHAR(50) NOT NULL DEFAULT 'active'
    CHECK (status IN ('active', 'sold', 'cancelled', 'expired')),
  is_organic BOOLEAN DEFAULT FALSE,
  storage_conditions VARCHAR(200),
  created_at TIMESTAMP DEFAULT NOW(),
  updated_at TIMESTAMP DEFAULT NOW()
);

CREATE INDEX idx_products_farmer_id ON products(farmer_id);
CREATE INDEX idx_products_status ON products(status);
CREATE INDEX idx_products_crop_type ON products(crop_type);
CREATE INDEX idx_products_created_at ON products(created_at DESC);

-- ============================================
-- PRODUCT IMAGES
-- ============================================

CREATE TABLE product_images (
  image_id SERIAL PRIMARY KEY,
  product_id INT NOT NULL REFERENCES products(product_id) ON DELETE CASCADE,
  image_url VARCHAR(500) NOT NULL,
  image_key VARCHAR(500), -- S3 key for reference
  uploaded_by INT NOT NULL REFERENCES users(user_id),
  upload_timestamp TIMESTAMP DEFAULT NOW()
);

CREATE INDEX idx_product_images_product_id ON product_images(product_id);

-- ============================================
-- FARM-LEVEL QUALITY INSPECTIONS
-- ============================================

CREATE TABLE farm_inspections (
  inspection_id SERIAL PRIMARY KEY,
  product_id INT NOT NULL REFERENCES products(product_id) ON DELETE CASCADE,
  inspector_id INT REFERENCES users(user_id),
  inspection_image_url VARCHAR(500) NOT NULL,
  inspection_image_key VARCHAR(500),
  
  -- Quality Metrics
  quality_score FLOAT CHECK (quality_score BETWEEN 0 AND 100),
  freshness_score FLOAT CHECK (freshness_score BETWEEN 0 AND 100),
  color_consistency_score FLOAT,
  size_uniformity_score FLOAT,
  
  -- Defect Analysis
  defects_detected JSONB, -- {type: "bruise", count: 2, severity: "medium"}
  defect_percentage FLOAT,
  disease_detected BOOLEAN DEFAULT FALSE,
  disease_type VARCHAR(200),
  pest_symptoms BOOLEAN DEFAULT FALSE,
  pest_type VARCHAR(200),
  
  -- Overall Assessment
  overall_grade VARCHAR(10) CHECK (overall_grade IN ('A', 'B', 'C', 'Reject')),
  inspection_notes TEXT,
  model_confidence FLOAT, -- CV model confidence score
  
  -- Metadata
  inspection_timestamp TIMESTAMP DEFAULT NOW(),
  inspection_location GEOGRAPHY(POINT, 4326),
  temperature FLOAT, -- Optional: ambient temperature during inspection
  humidity FLOAT     -- Optional: humidity level
);

CREATE INDEX idx_farm_inspections_product_id ON farm_inspections(product_id);
CREATE INDEX idx_farm_inspections_timestamp ON farm_inspections(inspection_timestamp);

-- ============================================
-- RETAIL-LEVEL QUALITY INSPECTIONS
-- ============================================

CREATE TABLE retail_inspections (
  inspection_id SERIAL PRIMARY KEY,
  product_id INT NOT NULL REFERENCES products(product_id) ON DELETE CASCADE,
  order_id INT REFERENCES orders(order_id),
  retailer_id INT NOT NULL REFERENCES retailers(retailer_id),
  inspection_image_url VARCHAR(500) NOT NULL,
  inspection_image_key VARCHAR(500),
  
  -- Quality Metrics (same structure as farm inspection)
  quality_score FLOAT CHECK (quality_score BETWEEN 0 AND 100),
  freshness_score FLOAT,
  color_consistency_score FLOAT,
  size_uniformity_score FLOAT,
  
  -- Defect Analysis
  defects_detected JSONB,
  defect_percentage FLOAT,
  disease_detected BOOLEAN DEFAULT FALSE,
  disease_type VARCHAR(200),
  pest_symptoms BOOLEAN DEFAULT FALSE,
  pest_type VARCHAR(200),
  
  -- Overall Assessment
  overall_grade VARCHAR(10) CHECK (overall_grade IN ('A', 'B', 'C', 'Reject')),
  inspection_notes TEXT,
  model_confidence FLOAT,
  
  -- Acceptance Status
  accepted BOOLEAN,
  rejection_reason TEXT,
  
  -- Metadata
  inspection_timestamp TIMESTAMP DEFAULT NOW(),
  store_location GEOGRAPHY(POINT, 4326)
);

CREATE INDEX idx_retail_inspections_retailer_id ON retail_inspections(retailer_id);
CREATE INDEX idx_retail_inspections_order_id ON retail_inspections(order_id);
CREATE INDEX idx_retail_inspections_timestamp ON retail_inspections(inspection_timestamp);

-- ============================================
-- INSPECTION COMPARISONS
-- ============================================

CREATE TABLE inspection_comparisons (
  comparison_id SERIAL PRIMARY KEY,
  product_id INT NOT NULL REFERENCES products(product_id),
  farm_inspection_id INT NOT NULL REFERENCES farm_inspections(inspection_id),
  retail_inspection_id INT NOT NULL REFERENCES retail_inspections(inspection_id),
  
  -- Variance Analysis
  quality_score_variance FLOAT,
  freshness_score_variance FLOAT,
  color_consistency_variance FLOAT,
  size_uniformity_variance FLOAT,
  
  -- Overall Comparison Result
  grades_match BOOLEAN,
  variance_acceptable BOOLEAN, -- Within threshold (e.g., ±5%)
  discrepancy_detected BOOLEAN,
  discrepancy_type VARCHAR(200), -- quality_drop, damage, etc.
  discrepancy_severity VARCHAR(50), -- low, medium, high
  
  -- Resolution
  comparison_status VARCHAR(50) DEFAULT 'pending'
    CHECK (comparison_status IN ('pending', 'approved', 'disputed', 'resolved')),
  comparison_notes TEXT,
  
  -- Timestamps
  comparison_timestamp TIMESTAMP DEFAULT NOW()
);

CREATE INDEX idx_comparisons_product_id ON inspection_comparisons(product_id);
CREATE INDEX idx_comparisons_status ON inspection_comparisons(comparison_status);

-- ============================================
-- ORDERS (Farmer-to-Retailer Transactions)
-- ============================================

CREATE TABLE orders (
  order_id SERIAL PRIMARY KEY,
  product_id INT NOT NULL REFERENCES products(product_id),
  farmer_id INT NOT NULL REFERENCES farmers(farmer_id),
  retailer_id INT NOT NULL REFERENCES retailers(retailer_id),
  
  -- Order Details
  quantity_ordered FLOAT NOT NULL,
  quantity_unit VARCHAR(50),
  agreed_price_per_unit FLOAT NOT NULL,
  total_order_value FLOAT GENERATED ALWAYS AS 
    (quantity_ordered * agreed_price_per_unit) STORED,
  
  -- Transportation
  requires_transport BOOLEAN,
  transport_partner_id INT REFERENCES transport_partners(transport_id),
  transportation_cost FLOAT DEFAULT 0,
  pickup_location GEOGRAPHY(POINT, 4326),
  delivery_location GEOGRAPHY(POINT, 4326),
  scheduled_pickup_datetime TIMESTAMP,
  actual_pickup_datetime TIMESTAMP,
  scheduled_delivery_datetime TIMESTAMP,
  actual_delivery_datetime TIMESTAMP,
  
  -- Status Tracking
  order_status VARCHAR(50) NOT NULL DEFAULT 'created'
    CHECK (order_status IN (
      'created', 
      'confirmed', 
      'inspection_pending_farm',
      'farm_inspection_complete',
      'in_transit',
      'inspection_pending_retail',
      'retail_inspection_complete',
      'quality_approved',
      'payment_pending',
      'payment_complete',
      'delivered',
      'disputed',
      'cancelled'
    )),
  
  -- Timestamps
  order_created_at TIMESTAMP DEFAULT NOW(),
  order_updated_at TIMESTAMP DEFAULT NOW()
);

CREATE INDEX idx_orders_farmer_id ON orders(farmer_id);
CREATE INDEX idx_orders_retailer_id ON orders(retailer_id);
CREATE INDEX idx_orders_transport_partner_id ON orders(transport_partner_id);
CREATE INDEX idx_orders_status ON orders(order_status);
CREATE INDEX idx_orders_product_id ON orders(product_id);

-- ============================================
-- PAYMENTS & TRANSACTIONS
-- ============================================

CREATE TABLE transactions (
  transaction_id SERIAL PRIMARY KEY,
  order_id INT NOT NULL REFERENCES orders(order_id),
  farmer_id INT NOT NULL REFERENCES farmers(farmer_id),
  retailer_id INT NOT NULL REFERENCES retailers(retailer_id),
  
  -- Payment Details
  amount FLOAT NOT NULL,
  currency VARCHAR(10) DEFAULT 'INR',
  payment_method VARCHAR(50) -- UPI, Bank Transfer, Cash, etc.
    CHECK (payment_method IN ('upi', 'bank_transfer', 'card', 'wallet', 'cash')),
  
  -- Payment Gateway
  payment_gateway VARCHAR(100), -- Razorpay, PayPal, Stripe, etc.
  transaction_reference_id VARCHAR(100) UNIQUE,
  payment_gateway_response JSONB,
  
  -- Status
  payment_status VARCHAR(50) NOT NULL DEFAULT 'pending'
    CHECK (payment_status IN ('pending', 'processing', 'completed', 'failed', 'refunded')),
  
  -- Timestamps
  payment_initiated_at TIMESTAMP DEFAULT NOW(),
  payment_completed_at TIMESTAMP,
  
  -- Settlement (for platform commission)
  platform_commission_percent FLOAT DEFAULT 5,
  platform_commission_amount FLOAT GENERATED ALWAYS AS 
    (amount * platform_commission_percent / 100) STORED,
  farmer_settlement_amount FLOAT GENERATED ALWAYS AS 
    (amount - (amount * platform_commission_percent / 100)) STORED,
  settlement_status VARCHAR(50) DEFAULT 'pending'
    CHECK (settlement_status IN ('pending', 'settled', 'failed')),
  settlement_date TIMESTAMP
);

CREATE INDEX idx_transactions_order_id ON transactions(order_id);
CREATE INDEX idx_transactions_farmer_id ON transactions(farmer_id);
CREATE INDEX idx_transactions_retailer_id ON transactions(retailer_id);
CREATE INDEX idx_transactions_payment_status ON transactions(payment_status);
CREATE INDEX idx_transactions_settlement_status ON transactions(settlement_status);

-- ============================================
-- DIGITAL INVOICES & RECEIPTS
-- ============================================

CREATE TABLE invoices (
  invoice_id SERIAL PRIMARY KEY,
  transaction_id INT NOT NULL REFERENCES transactions(transaction_id),
  order_id INT NOT NULL REFERENCES orders(order_id),
  
  -- Invoice Details
  invoice_number VARCHAR(50) UNIQUE,
  invoice_date DATE,
  invoice_pdf_url VARCHAR(500),
  
  -- Content
  item_description TEXT,
  quantity FLOAT,
  unit_price FLOAT,
  subtotal FLOAT,
  tax_amount FLOAT DEFAULT 0,
  total_amount FLOAT,
  
  -- Status
  invoice_status VARCHAR(50) DEFAULT 'generated'
    CHECK (invoice_status IN ('generated', 'sent', 'viewed', 'paid')),
  
  created_at TIMESTAMP DEFAULT NOW()
);

CREATE INDEX idx_invoices_transaction_id ON invoices(transaction_id);
CREATE INDEX idx_invoices_order_id ON invoices(order_id);

-- ============================================
-- TRANSPORT JOB MANAGEMENT
-- ============================================

CREATE TABLE transport_jobs (
  job_id SERIAL PRIMARY KEY,
  order_id INT REFERENCES orders(order_id),
  
  -- Job Assignment
  transport_partner_id INT REFERENCES transport_partners(transport_id),
  assigned_at TIMESTAMP DEFAULT NOW(),
  
  -- Locations
  pickup_location GEOGRAPHY(POINT, 4326),
  delivery_location GEOGRAPHY(POINT, 4326),
  pickup_address TEXT,
  delivery_address TEXT,
  
  -- Scheduling
  scheduled_pickup_time TIMESTAMP,
  scheduled_delivery_time TIMESTAMP,
  actual_pickup_time TIMESTAMP,
  actual_delivery_time TIMESTAMP,
  
  -- Status
  job_status VARCHAR(50) NOT NULL DEFAULT 'pending'
    CHECK (job_status IN (
      'pending',
      'accepted',
      'in_transit',
      'arrived_at_pickup',
      'picked_up',
      'on_delivery_route',
      'arrived_at_delivery',
      'delivered',
      'cancelled'
    )),
  
  -- GPS Tracking
  current_location GEOGRAPHY(POINT, 4326),
  last_location_update TIMESTAMP,
  
  -- Estimated Distance & Time
  estimated_distance_km FLOAT,
  estimated_duration_minutes INT,
  actual_distance_km FLOAT,
  
  -- Payment
  job_fare FLOAT,
  payment_status VARCHAR(50) DEFAULT 'pending',
  
  created_at TIMESTAMP DEFAULT NOW(),
  updated_at TIMESTAMP DEFAULT NOW()
);

CREATE INDEX idx_transport_jobs_transport_id ON transport_jobs(transport_partner_id);
CREATE INDEX idx_transport_jobs_order_id ON transport_jobs(order_id);
CREATE INDEX idx_transport_jobs_status ON transport_jobs(job_status);

-- ============================================
-- GPS LOCATION HISTORY (For tracking)
-- ============================================

CREATE TABLE gps_tracking_history (
  tracking_id BIGSERIAL PRIMARY KEY,
  job_id INT NOT NULL REFERENCES transport_jobs(job_id),
  transport_partner_id INT NOT NULL REFERENCES transport_partners(transport_id),
  
  -- Location Data
  latitude FLOAT NOT NULL,
  longitude FLOAT NOT NULL,
  location GEOGRAPHY(POINT, 4326),
  
  -- Accuracy Metrics
  accuracy_meters FLOAT,
  speed_kmph FLOAT,
  bearing FLOAT,
  
  -- Timestamp
  recorded_at TIMESTAMP DEFAULT NOW()
);

CREATE INDEX idx_gps_tracking_job_id ON gps_tracking_history(job_id);
CREATE INDEX idx_gps_tracking_recorded_at ON gps_tracking_history(recorded_at DESC);

-- ============================================
-- RATINGS & REVIEWS
-- ============================================

CREATE TABLE ratings_reviews (
  review_id SERIAL PRIMARY KEY,
  order_id INT NOT NULL REFERENCES orders(order_id),
  
  -- Reviewer Information
  reviewer_type VARCHAR(50) -- farmer, retailer, transport
    CHECK (reviewer_type IN ('farmer', 'retailer', 'transport')),
  reviewer_id INT NOT NULL REFERENCES users(user_id),
  
  -- Reviewee Information
  reviewee_type VARCHAR(50)
    CHECK (reviewee_type IN ('farmer', 'retailer', 'transport')),
  reviewee_id INT NOT NULL REFERENCES users(user_id),
  
  -- Rating & Review
  rating FLOAT CHECK (rating BETWEEN 1 AND 5),
  review_text TEXT,
  
  -- Categories (for detailed feedback)
  quality_rating FLOAT,
  punctuality_rating FLOAT,
  communication_rating FLOAT,
  
  -- Review Status
  is_anonymous BOOLEAN DEFAULT FALSE,
  review_status VARCHAR(50) DEFAULT 'published'
    CHECK (review_status IN ('published', 'flagged', 'removed')),
  
  created_at TIMESTAMP DEFAULT NOW(),
  updated_at TIMESTAMP DEFAULT NOW()
);

CREATE INDEX idx_ratings_order_id ON ratings_reviews(order_id);
CREATE INDEX idx_ratings_reviewer_id ON ratings_reviews(reviewer_id);
CREATE INDEX idx_ratings_reviewee_id ON ratings_reviews(reviewee_id);

-- ============================================
-- DISPUTES & RESOLUTION
-- ============================================

CREATE TABLE disputes (
  dispute_id SERIAL PRIMARY KEY,
  order_id INT NOT NULL REFERENCES orders(order_id),
  product_id INT REFERENCES products(product_id),
  
  -- Dispute Initiation
  raised_by INT NOT NULL REFERENCES users(user_id), -- farmer or retailer
  raised_against INT NOT NULL REFERENCES users(user_id),
  
  -- Dispute Details
  dispute_type VARCHAR(100) -- quality_issue, payment_issue, delivery_delay, etc.
    CHECK (dispute_type IN (
      'quality_issue',
      'payment_issue',
      'delivery_delay',
      'damaged_product',
      'quantity_mismatch',
      'other'
    )),
  dispute_description TEXT,
  supporting_image_urls VARCHAR(500)[], -- Array of URLs
  
  -- Status & Resolution
  dispute_status VARCHAR(50) NOT NULL DEFAULT 'open'
    CHECK (dispute_status IN (
      'open',
      'under_review',
      'resolved',
      'closed',
      'escalated'
    )),
  
  -- Admin Resolution
  assigned_admin_id INT REFERENCES users(user_id),
  resolution_notes TEXT,
  resolution_decision VARCHAR(100), -- favor_farmer, favor_retailer, partial_refund, etc.
  refund_amount FLOAT,
  
  -- Timestamps
  raised_at TIMESTAMP DEFAULT NOW(),
  resolved_at TIMESTAMP
);

CREATE INDEX idx_disputes_order_id ON disputes(order_id);
CREATE INDEX idx_disputes_raised_by ON disputes(raised_by);
CREATE INDEX idx_disputes_status ON disputes(dispute_status);

-- ============================================
-- ADMIN AUDIT LOG
-- ============================================

CREATE TABLE audit_log (
  log_id BIGSERIAL PRIMARY KEY,
  
  -- Actor Information
  admin_id INT REFERENCES users(user_id),
  action_type VARCHAR(100), -- user_created, order_cancelled, dispute_resolved, etc.
  
  -- Subject Information
  subject_type VARCHAR(100), -- user, order, product, dispute, etc.
  subject_id INT,
  
  -- Action Details
  action_description TEXT,
  changes_json JSONB, -- before & after values
  
  -- Metadata
  ip_address VARCHAR(50),
  user_agent TEXT,
  
  created_at TIMESTAMP DEFAULT NOW()
);

CREATE INDEX idx_audit_log_admin_id ON audit_log(admin_id);
CREATE INDEX idx_audit_log_action_type ON audit_log(action_type);
CREATE INDEX idx_audit_log_created_at ON audit_log(created_at DESC);

-- ============================================
-- NOTIFICATIONS
-- ============================================

CREATE TABLE notifications (
  notification_id BIGSERIAL PRIMARY KEY,
  
  -- Recipient
  recipient_id INT NOT NULL REFERENCES users(user_id),
  
  -- Content
  notification_type VARCHAR(100), -- order_created, payment_received, delivery_arrived, etc.
  title VARCHAR(200),
  message TEXT,
  
  -- Targeting
  related_order_id INT REFERENCES orders(order_id),
  related_product_id INT REFERENCES products(product_id),
  
  -- Status
  is_read BOOLEAN DEFAULT FALSE,
  read_at TIMESTAMP,
  
  -- Delivery
  push_sent BOOLEAN DEFAULT FALSE,
  email_sent BOOLEAN DEFAULT FALSE,
  sms_sent BOOLEAN DEFAULT FALSE,
  
  created_at TIMESTAMP DEFAULT NOW()
);

CREATE INDEX idx_notifications_recipient_id ON notifications(recipient_id);
CREATE INDEX idx_notifications_is_read ON notifications(is_read);

-- ============================================
-- SESSION MANAGEMENT
-- ============================================

CREATE TABLE user_sessions (
  session_id SERIAL PRIMARY KEY,
  user_id INT NOT NULL REFERENCES users(user_id),
  
  -- Device Information
  device_type VARCHAR(50), -- mobile, web, tablet
  device_model VARCHAR(100),
  os_version VARCHAR(100),
  app_version VARCHAR(20),
  
  -- Session Details
  jwt_token_hash VARCHAR(255),
  refresh_token_hash VARCHAR(255),
  
  -- Metadata
  ip_address VARCHAR(50),
  user_agent TEXT,
  
  -- Timestamps
  login_at TIMESTAMP DEFAULT NOW(),
  last_activity_at TIMESTAMP DEFAULT NOW(),
  logout_at TIMESTAMP,
  expires_at TIMESTAMP
);

CREATE INDEX idx_sessions_user_id ON user_sessions(user_id);
CREATE INDEX idx_sessions_expires_at ON user_sessions(expires_at);
```

---

## 7. API Documentation

### Authentication Endpoints

#### 1. User Registration
```
POST /api/v1/auth/register

Request Body:
{
  "email": "farmer@example.com",
  "phone": "+919876543210",
  "password": "SecurePassword@123",
  "full_name": "John Doe",
  "role": "farmer"  // farmer, retailer, transport, admin
}

Response (201):
{
  "user_id": 1,
  "email": "farmer@example.com",
  "message": "Registration successful. OTP sent to phone."
}

Error Responses:
400: {
  "error": "Invalid email format",
  "code": "INVALID_EMAIL"
}
409: {
  "error": "Email already exists",
  "code": "EMAIL_EXISTS"
}
```

#### 2. OTP Verification
```
POST /api/v1/auth/verify-otp

Request Body:
{
  "user_id": 1,
  "otp": "123456"
}

Response (200):
{
  "message": "OTP verified successfully",
  "next_step": "profile_completion"
}

Error Response:
400: {
  "error": "Invalid or expired OTP",
  "code": "INVALID_OTP"
}
```

#### 3. Login
```
POST /api/v1/auth/login

Request Body:
{
  "email": "farmer@example.com",
  "password": "SecurePassword@123",
  "device_info": {
    "device_type": "mobile",
    "device_model": "iPhone 12",
    "os_version": "15.0",
    "app_version": "1.0.0"
  }
}

Response (200):
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "refresh_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "expires_in": 3600,
  "user": {
    "user_id": 1,
    "email": "farmer@example.com",
    "role": "farmer",
    "full_name": "John Doe",
    "profile_complete": true
  }
}

Error Response:
401: {
  "error": "Invalid email or password",
  "code": "INVALID_CREDENTIALS"
}
```

#### 4. Refresh Token
```
POST /api/v1/auth/refresh-token

Request Body:
{
  "refresh_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
}

Response (200):
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "expires_in": 3600
}
```

#### 5. Logout
```
POST /api/v1/auth/logout

Headers:
Authorization: Bearer {access_token}

Response (200):
{
  "message": "Logged out successfully"
}
```

---

### Farmer Endpoints

#### 1. Complete Farmer Profile
```
POST /api/v1/farmer/profile

Headers:
Authorization: Bearer {access_token}

Request Body:
{
  "farm_name": "Green Valley Farm",
  "farm_location": {
    "latitude": 28.7041,
    "longitude": 77.1025
  },
  "state_district": "Delhi",
  "soil_type": "Loamy",
  "farm_area_hectares": 5.5,
  "has_own_transport": true,
  "transport_vehicle_type": "Truck",
  "bank_account_number": "1234567890",
  "ifsc_code": "SBIN0001234",
  "aadhar_number": "123456789012"
}

Response (201):
{
  "farmer_id": 1,
  "message": "Profile completed successfully"
}
```

#### 2. Register Product (Create Listing)
```
POST /api/v1/farmer/products

Headers:
Authorization: Bearer {access_token}

Request Body:
{
  "crop_type": "Tomato",
  "quantity": 100,
  "unit": "kg",
  "harvest_date": "2024-08-15",
  "farm_location": {
    "latitude": 28.7041,
    "longitude": 77.1025
  },
  "expected_price_per_unit": 30,
  "estimated_pickup_date": "2024-08-16",
  "quality_grade_expected": "A",
  "crop_variety": "Heirloom",
  "is_organic": true,
  "storage_conditions": "Room temperature"
}

Response (201):
{
  "product_id": 101,
  "message": "Product listed successfully"
}
```

#### 3. Upload Product Images
```
POST /api/v1/farmer/products/{product_id}/upload-images

Headers:
Authorization: Bearer {access_token}
Content-Type: multipart/form-data

Request:
- image[]: [file1.jpg, file2.jpg, file3.jpg]

Response (200):
{
  "product_id": 101,
  "images": [
    {
      "image_id": 1,
      "image_url": "https://s3.amazonaws.com/farmer-market/..."
    }
  ]
}
```

#### 4. Initiate Quality Inspection (Farm Level)
```
POST /api/v1/farmer/inspection/farm-level

Headers:
Authorization: Bearer {access_token}
Content-Type: multipart/form-data

Request:
- product_id: 101
- inspection_image: [file.jpg]

Response (202): // 202 Accepted (Async processing)
{
  "inspection_id": "INSP_20240815_001",
  "message": "Image received. CV processing started.",
  "status_check_url": "/api/v1/farmer/inspection/INSP_20240815_001/status"
}
```

#### 5. Get Inspection Results
```
GET /api/v1/farmer/inspection/{inspection_id}

Headers:
Authorization: Bearer {access_token}

Response (200):
{
  "inspection_id": "INSP_20240815_001",
  "product_id": 101,
  "quality_score": 85,
  "freshness_score": 90,
  "color_consistency_score": 82,
  "size_uniformity_score": 88,
  "overall_grade": "A",
  "defects_detected": [
    {
      "type": "bruise",
      "count": 2,
      "severity": "minor"
    }
  ],
  "disease_detected": false,
  "pest_symptoms": false,
  "model_confidence": 0.94,
  "inspection_timestamp": "2024-08-15T10:30:00Z",
  "inspection_status": "completed"
}
```

#### 6. Get Farmer Orders
```
GET /api/v1/farmer/orders?status=all&page=1&limit=10

Headers:
Authorization: Bearer {access_token}

Response (200):
{
  "total_orders": 25,
  "page": 1,
  "limit": 10,
  "orders": [
    {
      "order_id": 501,
      "product_id": 101,
      "crop_type": "Tomato",
      "quantity_ordered": 50,
      "retailer_name": "ABC Retail",
      "agreed_price_per_unit": 32,
      "total_value": 1600,
      "order_status": "payment_complete",
      "order_created_at": "2024-08-15T09:00:00Z",
      "payment_received_at": "2024-08-15T14:30:00Z"
    }
  ]
}
```

#### 7. Get Farmer Earnings
```
GET /api/v1/farmer/earnings?period=monthly&month=08&year=2024

Headers:
Authorization: Bearer {access_token}

Response (200):
{
  "period": "August 2024",
  "total_earnings": 45000,
  "transaction_count": 12,
  "average_transaction_value": 3750,
  "platform_commission": 2250,
  "net_settlement": 42750,
  "settlements": [
    {
      "settlement_date": "2024-08-20",
      "amount": 10000,
      "status": "settled"
    }
  ]
}
```

---

### Retailer Endpoints

#### 1. Complete Retailer Profile
```
POST /api/v1/retailer/profile

Headers:
Authorization: Bearer {access_token}

Request Body:
{
  "store_name": "Fresh Market Retail",
  "store_location": {
    "latitude": 28.6139,
    "longitude": 77.2090
  },
  "store_type": "retail",
  "city": "Delhi",
  "state_district": "Delhi",
  "business_registration_number": "REG123456",
  "gst_number": "18AABCT1234A1Z5",
  "store_contact_person": "Manager Name",
  "store_contact_phone": "+919876543210",
  "operating_hours_start": "08:00",
  "operating_hours_end": "22:00"
}

Response (201):
{
  "retailer_id": 10,
  "message": "Retailer profile completed"
}
```

#### 2. Discover Available Products
```
GET /api/v1/retailer/products/available?crop_type=Tomato&radius=15&sort=distance

Headers:
Authorization: Bearer {access_token}

Response (200):
{
  "total_products": 25,
  "filters_applied": {
    "crop_type": "Tomato",
    "radius_km": 15
  },
  "products": [
    {
      "product_id": 101,
      "farmer_id": 1,
      "farmer_name": "John Doe",
      "farmer_rating": 4.8,
      "crop_type": "Tomato",
      "quantity": 100,
      "unit": "kg",
      "harvest_date": "2024-08-15",
      "expected_price_per_unit": 30,
      "distance_km": 5.2,
      "quality_grade_expected": "A",
      "is_organic": true,
      "estimated_pickup_date": "2024-08-16",
      "farmer_photo_url": "https://s3.amazonaws.com/...",
      "product_images": [
        "https://s3.amazonaws.com/..."
      ]
    }
  ]
}
```

#### 3. Create Order
```
POST /api/v1/retailer/orders

Headers:
Authorization: Bearer {access_token}

Request Body:
{
  "product_id": 101,
  "farmer_id": 1,
  "quantity_ordered": 50,
  "agreed_price_per_unit": 32,
  "requires_transport": true,
  "delivery_location": {
    "latitude": 28.6139,
    "longitude": 77.2090
  },
  "scheduled_delivery_datetime": "2024-08-16T14:00:00Z"
}

Response (201):
{
  "order_id": 501,
  "message": "Order created. Farmer notification sent."
}
```

#### 4. Initiate Quality Inspection (Retail Level)
```
POST /api/v1/retailer/inspection/retail-level

Headers:
Authorization: Bearer {access_token}
Content-Type: multipart/form-data

Request:
- order_id: 501
- inspection_image: [file.jpg]

Response (202):
{
  "inspection_id": "INSP_RET_20240816_001",
  "message": "Image received. CV processing started.",
  "status_check_url": "/api/v1/retailer/inspection/INSP_RET_20240816_001/status"
}
```

#### 5. Get Inspection Comparison
```
GET /api/v1/retailer/inspection/compare/{product_id}

Headers:
Authorization: Bearer {access_token}

Response (200):
{
  "product_id": 101,
  "comparison_status": "approved",
  "farm_inspection": {
    "quality_score": 85,
    "freshness_score": 90,
    "overall_grade": "A",
    "inspection_timestamp": "2024-08-15T10:30:00Z"
  },
  "retail_inspection": {
    "quality_score": 83,
    "freshness_score": 88,
    "overall_grade": "A",
    "inspection_timestamp": "2024-08-16T14:15:00Z"
  },
  "comparison_result": {
    "grades_match": true,
    "variance_acceptable": true,
    "quality_score_variance": -2,
    "freshness_score_variance": -2,
    "discrepancy_detected": false
  }
}
```

#### 6. Confirm Order & Accept Products
```
POST /api/v1/retailer/orders/{order_id}/accept

Headers:
Authorization: Bearer {access_token}

Request Body:
{
  "inspection_status": "approved",
  "quantity_received": 50,
  "acceptance_notes": "Products in good condition"
}

Response (200):
{
  "order_id": 501,
  "message": "Order accepted. Proceeding to payment.",
  "next_step": "payment_processing"
}
```

---

### Transport Partner Endpoints

#### 1. Complete Transport Profile
```
POST /api/v1/transport/profile

Headers:
Authorization: Bearer {access_token}

Request Body:
{
  "vehicle_type": "Van",
  "vehicle_registration": "DL01AB1234",
  "vehicle_capacity_kg": 1000,
  "insurance_policy_number": "POL123456789",
  "insurance_valid_till": "2025-12-31",
  "bank_account_number": "1234567890",
  "ifsc_code": "HDFC0001234"
}

Response (201):
{
  "transport_id": 50,
  "message": "Transport profile completed"
}
```

#### 2. Get Available Jobs
```
GET /api/v1/transport/jobs/available?limit=10

Headers:
Authorization: Bearer {access_token}

Response (200):
{
  "available_jobs": 5,
  "jobs": [
    {
      "job_id": 1001,
      "order_id": 501,
      "pickup_address": "Green Valley Farm, Delhi",
      "delivery_address": "Fresh Market Retail, Delhi",
      "pickup_location": {
        "latitude": 28.7041,
        "longitude": 77.1025
      },
      "delivery_location": {
        "latitude": 28.6139,
        "longitude": 77.2090
      },
      "scheduled_pickup_time": "2024-08-16T10:00:00Z",
      "scheduled_delivery_time": "2024-08-16T14:00:00Z",
      "estimated_distance_km": 12.5,
      "estimated_duration_minutes": 45,
      "job_fare": 500,
      "cargo_details": {
        "crop_type": "Tomato",
        "quantity": 50,
        "unit": "kg"
      }
    }
  ]
}
```

#### 3. Accept Job
```
POST /api/v1/transport/jobs/{job_id}/accept

Headers:
Authorization: Bearer {access_token}

Response (200):
{
  "job_id": 1001,
  "message": "Job accepted",
  "status": "accepted"
}
```

#### 4. Update Current Location (GPS)
```
POST /api/v1/transport/location/update

Headers:
Authorization: Bearer {access_token}

Request Body:
{
  "job_id": 1001,
  "latitude": 28.7500,
  "longitude": 77.1500,
  "accuracy_meters": 5.2,
  "speed_kmph": 45.3,
  "bearing": 270
}

Response (200):
{
  "message": "Location updated",
  "timestamp": "2024-08-16T10:15:00Z"
}
```

#### 5. Complete Delivery
```
POST /api/v1/transport/jobs/{job_id}/complete

Headers:
Authorization: Bearer {access_token}
Content-Type: multipart/form-data

Request:
- delivery_image: [file.jpg]
- delivery_notes: "Delivered on time"

Response (200):
{
  "job_id": 1001,
  "message": "Delivery marked complete",
  "fare_earned": 500,
  "payment_status": "completed"
}
```

---

### Payment Endpoints

#### 1. Initiate Payment
```
POST /api/v1/payment/initiate

Headers:
Authorization: Bearer {access_token}

Request Body:
{
  "order_id": 501,
  "amount": 1600,
  "currency": "INR",
  "payment_method": "upi"
}

Response (200):
{
  "transaction_id": "TXN20240816001",
  "payment_gateway": "razorpay",
  "payment_link": "https://rzp.io/l/xxxxx",
  "expires_in": 600
}
```

#### 2. Confirm Payment
```
POST /api/v1/payment/confirm

Headers:
Authorization: Bearer {access_token}

Request Body:
{
  "transaction_id": "TXN20240816001",
  "payment_gateway_reference_id": "pay_xxxxx"
}

Response (200):
{
  "transaction_id": "TXN20240816001",
  "payment_status": "completed",
  "amount": 1600,
  "farmer_settlement_amount": 1520
}
```

#### 3. Get Payment History
```
GET /api/v1/payment/history?page=1&limit=20

Headers:
Authorization: Bearer {access_token}

Response (200):
{
  "total_transactions": 45,
  "page": 1,
  "limit": 20,
  "transactions": [
    {
      "transaction_id": "TXN20240816001",
      "order_id": 501,
      "amount": 1600,
      "payment_status": "completed",
      "payment_method": "upi",
      "payment_timestamp": "2024-08-16T14:35:00Z",
      "settlement_date": "2024-08-17"
    }
  ]
}
```

---

### Admin Endpoints

#### 1. Get Platform Analytics
```
GET /api/v1/admin/analytics?period=monthly&month=08&year=2024

Headers:
Authorization: Bearer {access_token}

Response (200):
{
  "period": "August 2024",
  "key_metrics": {
    "total_transactions": 125,
    "total_transaction_value": 500000,
    "active_farmers": 45,
    "active_retailers": 30,
    "active_transport_partners": 20,
    "average_order_value": 4000,
    "completion_rate": 98.5,
    "dispute_rate": 1.5
  },
  "daily_breakdown": [
    {
      "date": "2024-08-15",
      "transactions": 8,
      "value": 35000,
      "orders_completed": 8,
      "disputes": 0
    }
  ]
}
```

#### 2. Get User Management
```
GET /api/v1/admin/users?role=farmer&status=active&page=1

Headers:
Authorization: Bearer {access_token}

Response (200):
{
  "total_users": 45,
  "page": 1,
  "users": [
    {
      "user_id": 1,
      "full_name": "John Doe",
      "email": "john@example.com",
      "phone": "+919876543210",
      "role": "farmer",
      "is_verified": true,
      "is_active": true,
      "kyc_status": "verified",
      "total_transactions": 12,
      "avg_rating": 4.8,
      "joined_date": "2024-07-01"
    }
  ]
}
```

#### 3. Get Disputes
```
GET /api/v1/admin/disputes?status=open&page=1

Headers:
Authorization: Bearer {access_token}

Response (200):
{
  "total_disputes": 3,
  "open_disputes": 2,
  "disputes": [
    {
      "dispute_id": 101,
      "order_id": 501,
      "raised_by_name": "Retailer ABC",
      "raised_against_name": "Farmer XYZ",
      "dispute_type": "quality_issue",
      "description": "Tomatoes received in poor condition",
      "dispute_status": "open",
      "raised_at": "2024-08-16T15:00:00Z",
      "severity": "high"
    }
  ]
}
```

#### 4. Resolve Dispute
```
POST /api/v1/admin/disputes/{dispute_id}/resolve

Headers:
Authorization: Bearer {access_token}

Request Body:
{
  "resolution_decision": "favor_retailer",
  "refund_amount": 800,
  "resolution_notes": "Quality issues confirmed. Full refund authorized."
}

Response (200):
{
  "dispute_id": 101,
  "message": "Dispute resolved",
  "resolution_applied": "Refund of ₹800 initiated to retailer"
}
```

---

## 8. Mobile App Screens & Flows

### Farmer Module Screens

#### 1. Farmer Dashboard (Home Screen)
```
┌─────────────────────────────────────────┐
│ Welcome, John! 👋                       │
├─────────────────────────────────────────┤
│                                         │
│ ┌─────────────────┐  ┌──────────────┐  │
│ │ Active Products │  │  Earnings    │  │
│ │        5        │  │  ₹45,000     │  │
│ └─────────────────┘  └──────────────┘  │
│                                         │
│ ┌─────────────────┐  ┌──────────────┐  │
│ │ Orders Today    │  │ Rating       │  │
│ │        2        │  │ ⭐ 4.8/5.0  │  │
│ └─────────────────┘  └──────────────┘  │
│                                         │
│ ── Recent Activity ──────────────────── │
│                                         │
│ 📦 Order #501 - Accepted                │
│    Fresh Market Retail                  │
│    50 kg Tomato • ₹1,600               │
│    Status: In Transit                  │
│                                         │
│ ✓ Order #500 - Completed               │
│    ABC Wholesale                        │
│    75 kg Lettuce • ₹2,250               │
│    Received: ₹2,137.50                 │
│                                         │
│ [+ NEW PRODUCT]  [ORDERS]  [EARNINGS]  │
└─────────────────────────────────────────┘
```

#### 2. Product Registration Screen
```
┌─────────────────────────────────────────┐
│ ◄ Register Product                      │
├─────────────────────────────────────────┤
│                                         │
│ Crop Type *                             │
│ [Tomato                              ▼] │
│                                         │
│ Quantity *                              │
│ [100.0]              Unit: [kg        ▼]│
│                                         │
│ Harvest Date *                          │
│ [15-Aug-2024]                           │
│                                         │
│ Expected Price per Unit                 │
│ [30]                    ₹ /kg           │
│                                         │
│ Estimated Pickup Date                   │
│ [16-Aug-2024]                           │
│                                         │
│ Quality Grade Expected                  │
│ ☑ A   ☐ B   ☐ C                        │
│                                         │
│ Is Organic?                             │
│ ☑ Yes  ☐ No                            │
│                                         │
│ [+ ADD PHOTOS]                          │
│  📷 📷 📷                                │
│                                         │
│ [REGISTER PRODUCT]                      │
│                                         │
└─────────────────────────────────────────┘
```

#### 3. Quality Inspection (Farmer) Screen
```
┌─────────────────────────────────────────┐
│ ◄ Quality Inspection                    │
├─────────────────────────────────────────┤
│                                         │
│ Before sending to market                │
│ Ensure quality for verification         │
│                                         │
│ ┌─────────────────────────────────────┐ │
│ │  [📷 OPEN CAMERA]                   │ │
│ │  Capture clear product images       │ │
│ └─────────────────────────────────────┘ │
│                                         │
│ Processing... ⏳                        │
│ (AI analyzing images)                   │
│                                         │
│ ── Quality Report ─────────────────── │
│                                         │
│ Quality Score:  85/100                  │
│ ████████░░ (85%)                       │
│                                         │
│ Freshness:      90%                     │
│ ░░░░░░░░░░░░░░░░░░░░ ✓                 │
│                                         │
│ Color Consistency:  82%                 │
│ ░░░░░░░░░░░░░░░░░░  ✓                  │
│                                         │
│ Size Uniformity:    88%                 │
│ ░░░░░░░░░░░░░░░░░░░░ ✓                 │
│                                         │
│ Overall Grade:  A  ✅                   │
│ Status: Ready for Dispatch              │
│                                         │
│ Defects Detected:                       │
│ • Bruise (2 instances, minor)          │
│                                         │
│ [CONFIRM & PROCEED]                     │
│                                         │
└─────────────────────────────────────────┘
```

#### 4. Transportation Selection Screen
```
┌─────────────────────────────────────────┐
│ ◄ Transportation                        │
├─────────────────────────────────────────┤
│                                         │
│ How will you deliver?                   │
│                                         │
│ ☑ I have my own transport               │
│   └─ Vehicle: Truck                    │
│      Ready to dispatch immediately     │
│                                         │
│ ☐ Request Platform Transport            │
│   └─ Nearest partner will pickup      │
│      Cost: ₹300 (estimate)             │
│      Pickup within 2 hours              │
│                                         │
│ ☐ Request Retailer Transport            │
│   └─ They'll arrange pickup            │
│      Coordinated directly               │
│      Flexible timing                    │
│                                         │
│ [CONFIRM SELECTION]                     │
│                                         │
└─────────────────────────────────────────┘
```

#### 5. Order Tracking (Live GPS) Screen
```
┌─────────────────────────────────────────┐
│ ◄ Order Tracking                        │
├─────────────────────────────────────────┤
│                                         │
│ Order #501 - Tomato (50 kg)            │
│                                         │
│ ┌───────────────────────────────────┐  │
│ │                                   │  │
│ │        [MAP VIEW - LIVE GPS]       │  │
│ │                                   │  │
│ │         🚚 Driver: Raj Kumar       │  │
│ │         📍 Current: 12.4 km away   │  │
│ │         ⏱  ETA: 38 mins           │  │
│ │                                   │  │
│ │    Pickup ● ► ► ► ◉ Delivery     │  │
│ │                                   │  │
│ └───────────────────────────────────┘  │
│                                         │
│ Status Timeline:                        │
│                                         │
│ ✓ Picked up (10:05 AM)                 │
│   Green Valley Farm                     │
│                                         │
│ → In Transit (Currently)                │
│   Heading to Fresh Market               │
│                                         │
│ ⏳ Awaiting Delivery                    │
│   ETA: 10:45 AM                        │
│                                         │
│ [CALL DRIVER: +919876543210]           │
│ [CHAT WITH RETAILER]  [CANCEL ORDER]  │
│                                         │
└─────────────────────────────────────────┘
```

#### 6. Payment Confirmation Screen
```
┌─────────────────────────────────────────┐
│ ◄ Order Completion                      │
├─────────────────────────────────────────┤
│                                         │
│      ✅ PAYMENT RECEIVED                │
│                                         │
│ ┌───────────────────────────────────┐  │
│ │ Order #501                        │  │
│ │ Fresh Market Retail               │  │
│ │                                   │  │
│ │ Tomatoes (50 kg) @ ₹32/kg        │  │
│ │                                   │  │
│ │ Subtotal:        ₹1,600          │  │
│ │ Retail Inspector Grade: A         │  │
│ │ ────────────────────────────       │  │
│ │ Amount Received:  ₹1,600          │  │
│ │ Platform Fee (5%): -₹80           │  │
│ │ ════════════════════════════       │  │
│ │ Net Received:     ₹1,520          │  │
│ │                                   │  │
│ └───────────────────────────────────┘  │
│                                         │
│ Payment Method: UPI                     │
│ Transaction ID: TXN20240816001          │
│ Timestamp: 16-Aug-2024, 2:35 PM        │
│                                         │
│ ┌───────────────────────────────────┐  │
│ │ [📥 DOWNLOAD INVOICE]             │  │
│ │ [⭐ RATE RETAILER]                │  │
│ │ [➕ LIST ANOTHER PRODUCT]        │  │
│ └───────────────────────────────────┘  │
│                                         │
└─────────────────────────────────────────┘
```

---

### Retailer Module Screens

#### 1. Product Discovery Screen
```
┌─────────────────────────────────────────┐
│ 🔍 Search Available Products            │
├─────────────────────────────────────────┤
│                                         │
│ [Search Tomato]              [Filters] │
│                                         │
│ Showing: All • Distance: 15 km          │
│                                         │
│ ┌─────────────────────────────────────┐ │
│ │ 🔴 Fresh Tomatoes (Heirloom)       │ │
│ │ Farm: Green Valley Farm             │ │
│ │ ⭐ 4.8/5.0 (24 reviews)             │ │
│ │                                     │ │
│ │ Qty: 100 kg | Harvest: 15-Aug     │ │
│ │ Price: ₹30/kg | Distance: 5.2 km  │ │
│ │ Quality Grade: A (Expected)         │ │
│ │ Organic: Yes                        │ │
│ │                                     │ │
│ │ [VIEW DETAILS]  [BUY NOW]          │ │
│ └─────────────────────────────────────┘ │
│                                         │
│ ┌─────────────────────────────────────┐ │
│ │ 🟢 Organic Lettuce                  │ │
│ │ Farm: ABC Organic Farm              │ │
│ │ ⭐ 4.9/5.0 (18 reviews)             │ │
│ │                                     │ │
│ │ Qty: 50 kg | Harvest: 16-Aug      │ │
│ │ Price: ₹45/kg | Distance: 8.1 km  │ │
│ │ Quality Grade: A (Expected)         │ │
│ │ Organic: Yes                        │ │
│ │                                     │ │
│ │ [VIEW DETAILS]  [BUY NOW]          │ │
│ └─────────────────────────────────────┘ │
│                                         │
│ [MAP VIEW]  [BROWSE ALL]                │
│                                         │
└─────────────────────────────────────────┘
```

#### 2. Quality Inspection (Retailer) Screen
```
┌─────────────────────────────────────────┐
│ ◄ Upon Delivery - Quality Check         │
├─────────────────────────────────────────┤
│                                         │
│ Order #501 • Tomato (50 kg)            │
│ From: Green Valley Farm                 │
│                                         │
│ ┌─────────────────────────────────────┐ │
│ │  [📷 TAKE QUALITY PHOTOS]           │ │
│ │  Capture images from multiple       │ │
│ │  angles for verification            │ │
│ └─────────────────────────────────────┘ │
│                                         │
│ Processing... ⏳                        │
│ (AI analyzing delivered products)      │
│                                         │
│ ── Comparison Results ────────────────  │
│                                         │
│ Farm Inspection Score:   85/100         │
│ Your Inspection Score:   83/100         │
│ Variance:                -2% ✓ OK       │
│                                         │
│ ┌─────────────────────────────────────┐ │
│ │ Farm Report           Retail Report │ │
│ │ ─────────────────────────────────── │ │
│ │ Grade: A              Grade: A       │ │
│ │ Freshness: 90%        Freshness: 88% │ │
│ │ Defects: None         Defects: None  │ │
│ │ Status: ✓ OK          Status: ✓ OK  │ │
│ └─────────────────────────────────────┘ │
│                                         │
│ ✅ QUALITY VERIFIED                    │
│                                         │
│ [✓ ACCEPT ORDER]  [✗ REJECT]           │
│                                         │
└─────────────────────────────────────────┘
```

#### 3. Inspection Comparison Screen
```
┌─────────────────────────────────────────┐
│ ◄ Inspection Comparison                 │
├─────────────────────────────────────────┤
│                                         │
│ Order #501 - Tomato                    │
│                                         │
│ Farm Inspection: 15-Aug-2024, 10:30 AM │
│ Retail Inspection: 16-Aug-2024, 2:15 PM│
│                                         │
│ ┌─ QUALITY METRICS ─────────────────┐  │
│ │                                   │  │
│ │ Quality Score                     │  │
│ │ Farm:   ████████░░ 85             │  │
│ │ Retail: ████████░░ 83             │  │
│ │ Variance: -2% (Acceptable)        │  │
│ │                                   │  │
│ │ Freshness                         │  │
│ │ Farm:   █████████░ 90%            │  │
│ │ Retail: ████████░░ 88%            │  │
│ │ Variance: -2%                     │  │
│ │                                   │  │
│ │ Size Uniformity                   │  │
│ │ Farm:   ████████░░ 88%            │  │
│ │ Retail: ████████░░ 88%            │  │
│ │ Variance: 0%                      │  │
│ │                                   │  │
│ │ Overall Grade                     │  │
│ │ Farm:   A                         │  │
│ │ Retail: A                         │  │
│ │ Match:  ✓ YES                     │  │
│ │                                   │  │
│ └───────────────────────────────────┘  │
│                                         │
│ ✅ QUALITY VERIFICATION PASSED          │
│                                         │
│ No discrepancies detected.              │
│ Safe to proceed with payment.           │
│                                         │
│ [PROCESS PAYMENT]                       │
│                                         │
└─────────────────────────────────────────┘
```

---

### Transport Partner Module Screens

#### 1. Transport Dashboard (Jobs)
```
┌─────────────────────────────────────────┐
│ Welcome, Raj! 🚚                        │
├─────────────────────────────────────────┤
│                                         │
│ Status: Online 🟢                       │
│ Vehicle: Toyota Van                     │
│                                         │
│ ┌─────────────────┐  ┌──────────────┐  │
│ │ Today's Earnings│  │ Trips Today  │  │
│ │    ₹1,200       │  │      5       │  │
│ └─────────────────┘  └──────────────┘  │
│                                         │
│ ┌─────────────────┐  ┌──────────────┐  │
│ │ Rating          │  │ Completed    │  │
│ │ ⭐ 4.7/5.0     │  │  This Month  │  │
│ │                 │  │      42      │  │
│ └─────────────────┘  └──────────────┘  │
│                                         │
│ ── Available Jobs ─────────────────── │
│                                         │
│ 📦 Fresh Market Route                   │
│    Farm XYZ → Retailer ABC              │
│    Tomatoes (50 kg)                     │
│    Pickup: 10:00 AM | Fare: ₹300       │
│    Distance: 12.5 km (45 mins)          │
│    [ACCEPT] [SKIP]                      │
│                                         │
│ 📦 Wholesale Delivery                   │
│    Farm PQR → Wholesaler DEF            │
│    Lettuce (75 kg)                      │
│    Pickup: 11:00 AM | Fare: ₹400       │
│    Distance: 18 km (55 mins)            │
│    [ACCEPT] [SKIP]                      │
│                                         │
│ [HISTORY]  [EARNINGS]  [PROFILE]        │
│                                         │
└─────────────────────────────────────────┘
```

#### 2. Live Delivery Navigation Screen
```
┌─────────────────────────────────────────┐
│ ◄ Active Delivery #1                    │
├─────────────────────────────────────────┤
│                                         │
│ 📦 Heading to Farm (Pickup)             │
│ Green Valley Farm                       │
│                                         │
│ ┌───────────────────────────────────┐  │
│ │                                   │  │
│ │        [LIVE MAP VIEW]             │  │
│ │        (GPS Navigation Active)     │  │
│ │                                   │  │
│ │         🚚 You                     │  │
│ │         📍 Farm XYZ (5 km away)   │  │
│ │         ⏱  12 mins via Highway    │  │
│ │                                   │  │
│ └───────────────────────────────────┘  │
│                                         │
│ ┌───────────────────────────────────┐  │
│ │ Job Details                       │  │
│ │                                   │  │
│ │ Cargo: Tomatoes (50 kg)           │  │
│ │ Pickup: Green Valley Farm         │  │
│ │ └─ 📞 +919876543210               │  │
│ │ Delivery: Fresh Market Retail     │  │
│ │ └─ 📞 +918765432109               │  │
│ │                                   │  │
│ │ Scheduled Pickup: 10:00 AM        │  │
│ │ Estimated Delivery: 10:50 AM      │  │
│ │                                   │  │
│ └───────────────────────────────────┘  │
│                                         │
│ [CALL FARMER] [CALL RETAILER] [ARRIVE] │
│                                         │
└─────────────────────────────────────────┘
```

#### 3. Delivery Confirmation Screen
```
┌─────────────────────────────────────────┐
│ ◄ Delivery Confirmation                 │
├─────────────────────────────────────────┤
│                                         │
│ ✓ Arrived at Fresh Market Retail       │
│                                         │
│ Product: Tomatoes (50 kg)              │
│ Farmer: Green Valley Farm              │
│ Retailer: Fresh Market Retail          │
│ Job Fare: ₹300                         │
│                                         │
│ ┌───────────────────────────────────┐  │
│ │ [📷 TAKE DELIVERY PHOTO]          │  │
│ │ Proof of delivery at location     │  │
│ └───────────────────────────────────┘  │
│                                         │
│ Delivery Time: 10:50 AM                │
│ Completion Time: 12 mins ahead of ETA  │
│                                         │
│ Bonus Earned: ₹50 (Punctuality)        │
│                                         │
│ ┌───────────────────────────────────┐  │
│ │ [✓ MARK DELIVERED]                │  │
│ └───────────────────────────────────┘  │
│                                         │
│ Next Job Available:                    │
│ Wholesale Delivery • ₹400               │
│ [ACCEPT NEXT] [VIEW MORE JOBS]          │
│                                         │
│ [RATE RETAILER]  [END SHIFT]            │
│                                         │
└─────────────────────────────────────────┘
```

---

## 9. CV/AI Quality Inspection Pipeline

### Overview

The Quality Inspection Pipeline is the technical heart of the platform. It uses computer vision (YOLOv8) to automatically analyze product images and generate standardized quality reports.

### Architecture

```
┌─────────────────┐
│  User captures  │
│  image via      │
│  mobile camera  │
└────────┬────────┘
         │
         ▼
┌─────────────────────────────────────┐
│ Image Upload & Validation           │
│ - Size check (< 10MB)               │
│ - Format validation (JPEG, PNG)     │
│ - Resolution check (≥ 1080p)        │
└────────┬────────────────────────────┘
         │
         ▼
┌─────────────────────────────────────┐
│ AWS S3 Image Storage                │
│ - Secure storage                    │
│ - Versioning                        │
│ - Backup                            │
└────────┬────────────────────────────┘
         │
         ▼
┌─────────────────────────────────────┐
│ Async Job Queue (Celery + Redis)    │
│ - Queue inspection request          │
│ - Priority-based processing         │
│ - Retry on failure                  │
└────────┬────────────────────────────┘
         │
         ▼
┌─────────────────────────────────────┐
│ Image Preprocessing (OpenCV)        │
│ - Resize (640x640 for YOLOv8)       │
│ - Color space conversion (BGR→RGB)  │
│ - Normalization                     │
│ - Augmentation (if needed)          │
└────────┬────────────────────────────┘
         │
         ▼
┌─────────────────────────────────────┐
│ YOLOv8 Object Detection             │
│ - Detect individual produce items   │
│ - Identify defects/damage           │
│ - Calculate bounding boxes          │
│ - Generate confidence scores        │
└────────┬────────────────────────────┘
         │
         ▼
┌─────────────────────────────────────┐
│ Quality Metrics Calculation         │
│ - Freshness scoring                 │
│ - Color analysis                    │
│ - Size uniformity                   │
│ - Defect classification             │
└────────┬────────────────────────────┘
         │
         ▼
┌─────────────────────────────────────┐
│ Grading Logic                       │
│ - Weighted scoring                  │
│ - Threshold-based grading (A/B/C)   │
│ - Confidence scoring                │
└────────┬────────────────────────────┘
         │
         ▼
┌─────────────────────────────────────┐
│ Database Storage                    │
│ - Inspection record                 │
│ - Quality scores                    │
│ - Defect details                    │
│ - Metadata                          │
└────────┬────────────────────────────┘
         │
         ▼
┌─────────────────────────────────────┐
│ Mobile App Notification             │
│ - Push notification sent            │
│ - Results displayed in UI           │
│ - User can download report          │
└─────────────────────────────────────┘
```

### Quality Scoring Algorithm

```python
# Pseudo-code for quality scoring

def calculate_quality_score(detection_results):
    
    # 1. Freshness Score (30% weight)
    freshness = calculate_freshness(
        color_vibrancy,
        texture_smoothness,
        absence_of_browning
    )
    
    # 2. Color Consistency Score (25% weight)
    color_score = calculate_color_uniformity(
        color_distribution,
        saturation_levels,
        hue_consistency
    )
    
    # 3. Size Uniformity Score (20% weight)
    size_score = calculate_size_uniformity(
        detected_sizes,
        size_variance,
        std_deviation
    )
    
    # 4. Defect Penalty (15% weight)
    defects = detect_defects(
        bruises,
        cuts,
        discoloration,
        pest_damage,
        disease_symptoms
    )
    defect_penalty = calculate_defect_severity(defects)
    
    # 5. Overall Calculation
    quality_score = (
        (freshness * 0.30) +
        (color_score * 0.25) +
        (size_score * 0.20) +
        ((100 - defect_penalty) * 0.25)
    )
    
    # 6. Grading
    if quality_score >= 85:
        grade = "A"
    elif quality_score >= 70:
        grade = "B"
    elif quality_score >= 50:
        grade = "C"
    else:
        grade = "Reject"
    
    return {
        "quality_score": quality_score,
        "grade": grade,
        "freshness_score": freshness,
        "color_score": color_score,
        "size_score": size_score,
        "defects_detected": defects
    }
```

### Defect Detection Classes

The YOLOv8 model is trained to detect:

1. **Physical Damage**
   - Bruises
   - Cuts/Wounds
   - Cracks
   - Dents

2. **Quality Issues**
   - Discoloration
   - Overripeness
   - Underripeness
   - Wilting

3. **Disease/Pest Symptoms**
   - Fungal spots
   - Insect damage
   - Leaf curl
   - Blight symptoms

4. **Environmental Damage**
   - Sun scald
   - Frost damage
   - Water crack

### Training Data Strategy

Since agricultural domain data can be limited, the approach includes:

1. **Public Datasets**
   - Plant Village dataset (42,000+ images)
   - Kaggle agricultural datasets
   - UC Davis plant sciences database

2. **Synthetic Data Generation**
   - Generate variations of real images
   - Apply defects synthetically
   - Augmentation techniques

3. **Transfer Learning**
   - Use pre-trained YOLOv8 (ImageNet weights)
   - Fine-tune on agricultural data
   - Freeze early layers, train later layers

### Model Specifications

```
Model: YOLOv8m (Medium)
Input Size: 640x640
Output Classes: 15+ defect types
Inference Speed: ~50-100ms per image
Model Size: ~50MB
GPU Memory Required: 2-4GB
CPU Inference: ~300-500ms per image
```

### Comparison Logic (Farm vs. Retail)

```python
def compare_inspections(farm_inspection, retail_inspection):
    
    # Calculate variances
    quality_variance = retail_inspection['quality_score'] - \
                      farm_inspection['quality_score']
    
    freshness_variance = retail_inspection['freshness_score'] - \
                        farm_inspection['freshness_score']
    
    color_variance = retail_inspection['color_score'] - \
                    farm_inspection['color_score']
    
    # Define acceptance thresholds
    QUALITY_VARIANCE_THRESHOLD = 5  # ±5% acceptable
    GRADE_MATCH_TOLERANCE = True    # Both must be same grade
    
    # Perform comparison
    grades_match = (farm_inspection['grade'] == 
                   retail_inspection['grade'])
    
    variance_acceptable = (abs(quality_variance) <= 
                          QUALITY_VARIANCE_THRESHOLD)
    
    discrepancy_detected = (not grades_match or 
                           not variance_acceptable)
    
    # Determine comparison result
    if not discrepancy_detected:
        comparison_status = "APPROVED"
        proceed_to_payment = True
    else:
        if abs(quality_variance) > 10:
            severity = "HIGH"
        else:
            severity = "MEDIUM"
        
        comparison_status = "DISPUTED"
        proceed_to_payment = False
        flag_for_admin_review = True
    
    return {
        "comparison_status": comparison_status,
        "quality_variance": quality_variance,
        "freshness_variance": freshness_variance,
        "color_variance": color_variance,
        "grades_match": grades_match,
        "variance_acceptable": variance_acceptable,
        "discrepancy_detected": discrepancy_detected,
        "proceed_to_payment": proceed_to_payment
    }
```

---

## 10. Feature Specifications

### Core Features

#### 1. User Authentication & Authorization

**Signup Flow:**
- Email & phone verification (OTP)
- Role-based account creation
- KYC (Know Your Customer) for farmers & retailers
- Profile completion

**Login:**
- Email/phone + password authentication
- JWT token-based sessions
- Device tracking
- Session management

**Security:**
- Password hashing (bcrypt)
- Rate limiting on auth endpoints
- CORS protection
- HTTPS only

---

#### 2. Product Registration & Listing

**Farmer Perspective:**
- Fill product details (crop type, quantity, harvest date)
- Set expected price
- Upload product images (5-10 images)
- Specify harvest date & estimated pickup date
- Mark as organic if applicable
- View active products

**Discovery Mechanism:**
- Retailers can search by crop type, radius, harvest date
- Filters: organic, quality grade, distance
- Sorting: distance, price, rating
- Map-based browsing

---

#### 3. Dual-Level Quality Inspection

**Farm-Level Inspection:**
- Farmer captures product images via mobile camera
- Async CV processing
- Generates quality report
- Produces grading (A/B/C)
- Stores in database

**Retail-Level Inspection:**
- Retailer captures images upon delivery
- Same CV processing pipeline
- Generates quality report
- Automatic comparison with farm inspection

**Comparison Engine:**
- Variance analysis
- Automated dispute detection
- Confidence scoring
- Flag discrepancies for admin review

---

#### 4. Order Management

**Order Creation:**
- Retailer selects product
- Confirms quantity & delivery date
- Specifies transportation needs
- Payment authorized

**Order Status Tracking:**
- Real-time status updates
- Push notifications at each stage
- Timeline view
- Historical records

**Order Statuses:**
```
created → confirmed → inspection_pending_farm → 
farm_inspection_complete → in_transit → 
inspection_pending_retail → retail_inspection_complete → 
quality_approved → payment_pending → payment_complete → delivered
```

---

#### 5. Transportation Management

**For Farmers without Transport:**
- Option 1: Request platform transport (auto-matching)
- Option 2: Request retailer transport (direct coordination)

**For Transport Partners:**
- Browse available jobs
- Accept jobs
- Live GPS tracking
- Real-time navigation
- Delivery confirmation
- Earnings tracking

**Transport Matching Algorithm:**
```python
def match_transport_partner(farm_location, delivery_location, urgency):
    
    # Find available partners
    available_partners = query_available_transport()
    
    # Calculate distance & ETA
    candidates = []
    for partner in available_partners:
        distance_km = calculate_distance(
            partner.current_location,
            farm_location
        )
        eta_minutes = estimate_time(distance_km)
        
        if distance_km <= 20 and eta_minutes <= 60:  # Filters
            score = calculate_matching_score(
                distance=distance_km,
                rating=partner.avg_rating,
                capacity=partner.vehicle_capacity_kg,
                availability=partner.is_available
            )
            candidates.append((partner, score))
    
    # Select best match
    best_partner = max(candidates, key=lambda x: x[1])
    
    return best_partner
```

---

#### 6. Payment Processing

**Payment Flow:**
- Retailer initiates payment after quality approval
- Secure payment gateway integration (Razorpay/Stripe)
- Multiple payment methods (UPI, Card, Bank Transfer)
- Real-time confirmation

**Settlement:**
- Platform commission deducted (5%)
- Farmer receives net amount
- Automatic bank transfer
- Settlement date: T+1 or T+2

**Reconciliation:**
- Transaction records
- Invoice generation
- Audit trail
- Dispute tracking

---

#### 7. Ratings & Reviews

**Post-Transaction Ratings:**
- Farmer rates retailer
- Retailer rates farmer
- Transport partner rates both
- 5-point scale + optional text review

**Impact:**
- Affects user reputation
- Influences order acceptance
- Impacts transport matching

---

#### 8. Dispute Resolution

**Dispute Initiation:**
- Farmer or retailer can raise dispute
- Specify dispute type (quality, payment, delivery)
- Provide supporting images

**Dispute Workflow:**
1. Open → Under Review (admin assigned)
2. Review evidence
3. Make decision (favor farmer, favor retailer, partial refund)
4. Apply resolution
5. Close dispute

---

### Advanced Features (Future)

#### 1. AI Voice Assistant
- Voice commands in local languages
- Product registration via voice
- Status query capabilities
- Communication between parties

#### 2. Logistics Optimization
- Route optimization for multi-pickup routes
- Demand forecasting
- Dynamic pricing
- Inventory management

#### 3. Analytics Dashboard
- Market insights for farmers
- Price trends
- Demand patterns
- Buyer preferences

#### 4. Integration with Agricultural Extension Services
- Weather data integration
- Pest alerts
- Farming guidance
- Certification support

---

## 11. Security & Authentication

### Authentication Strategy

```
┌──────────────────────────────────────────────┐
│ Mobile App (React Native)                    │
├──────────────────────────────────────────────┤
│ 1. User enters credentials                   │
│ 2. Credentials sent to Backend (HTTPS)       │
│ 3. Backend validates credentials             │
│ 4. JWT token generated                       │
│ 5. Refresh token stored in secure storage    │
└───────────────┬──────────────────────────────┘
                ▼
┌──────────────────────────────────────────────┐
│ Backend (FastAPI)                            │
├──────────────────────────────────────────────┤
│ - Hash password with bcrypt                  │
│ - Generate JWT (access + refresh)            │
│ - Store refresh token in DB                  │
│ - Return tokens to app                       │
└──────────────────────────────────────────────┘
                ▼
┌──────────────────────────────────────────────┐
│ Mobile App (Subsequent Requests)             │
├──────────────────────────────────────────────┤
│ 1. Include JWT in Authorization header       │
│ 2. Backend validates JWT signature           │
│ 3. Extract user info from JWT payload        │
│ 4. Process request                           │
│ 5. Return response                           │
└──────────────────────────────────────────────┘
```

### JWT Token Structure

```
Access Token (Expires in 1 hour):
{
  "sub": "user_id",
  "email": "farmer@example.com",
  "role": "farmer",
  "iat": 1692180000,
  "exp": 1692183600,
  "type": "access"
}

Refresh Token (Expires in 30 days):
{
  "sub": "user_id",
  "type": "refresh",
  "iat": 1692180000,
  "exp": 1694772000
}
```

### Data Security

1. **At Rest:**
   - Database encryption (PostgreSQL native)
   - S3 encryption (AES-256)
   - Secure password hashing (bcrypt, salt rounds: 12)

2. **In Transit:**
   - HTTPS/TLS 1.2+
   - Certificate pinning in mobile app
   - Secure WebSocket (WSS)

3. **Access Control:**
   - Role-based access control (RBAC)
   - Farmer can only access own products
   - Retailer can only view discovered products
   - Admin has full access

---

## 12. Deployment Strategy

### Development Environment

```
Local Machine:
├── Docker Compose
│   ├── FastAPI service
│   ├── PostgreSQL DB
│   ├── Redis cache
│   └── Celery worker
└── React Native Development Server
```

### Staging Environment

```
AWS EC2 (t3.small):
├── FastAPI app (Gunicorn + Nginx)
├── RDS PostgreSQL
├── ElastiCache Redis
├── S3 for image storage
└── CloudFront CDN
```

### Production Environment

```
AWS Infrastructure:
├── Load Balancer (ALB)
├── Auto Scaling Group
│   └── EC2 instances (t3.medium, min: 2, max: 10)
├── RDS PostgreSQL (Multi-AZ)
├── ElastiCache Redis
├── S3 with CloudFront
├── CloudWatch Monitoring
├── SNS/SQS for notifications
└── Route 53 DNS
```

### CI/CD Pipeline

```
GitHub → GitHub Actions → Tests → Build → Push to AWS ECR → 
Deploy to ECS/EC2 → Smoke Tests → Production
```

### Database Backup Strategy

- Automated daily backups (AWS RDS)
- Point-in-time recovery (35 days retention)
- Cross-region replication
- Monthly full backups to S3

---

## 13. Testing Plan

### Unit Tests

**Backend:**
- API endpoint tests
- Business logic tests
- Database queries
- Payment processing

**Frontend:**
- Component rendering
- User interactions
- Navigation flows
- State management

### Integration Tests

- API-Database interaction
- Payment gateway integration
- Email/SMS notifications
- Third-party services

### End-to-End Tests

- Complete user workflows
- Order fulfillment process
- Quality inspection flow
- Payment & settlement

### Performance Tests

- Load testing (1000+ concurrent users)
- API response time benchmarks
- Database query optimization
- Image processing speed

### Security Tests

- SQL injection testing
- XSS prevention
- CSRF protection
- Authorization testing

---

## 14. Future Enhancements

### Phase 2 Features

1. **AI Voice Agent**
   - Multi-language support
   - Natural language processing
   - Contextual responses

2. **Advanced Analytics**
   - Farmer dashboard: market insights, price trends
   - Retailer dashboard: demand forecasting
   - Admin dashboard: platform metrics

3. **Logistics Optimization**
   - Route optimization algorithms
   - Multi-pickup consolidation
   - Dynamic pricing

4. **Weather Integration**
   - Real-time weather alerts
   - Crop-specific recommendations
   - Harvest timing optimization

### Phase 3 Features

1. **Blockchain Integration**
   - Immutable transaction records
   - Smart contracts for automated settlements
   - Supply chain traceability

2. **IoT Integration**
   - Temperature/humidity monitoring
   - Real-time shipment conditions
   - Automated quality sensing

3. **AI Recommendations**
   - Crop recommendations for farmers
   - Personalized product suggestions for retailers
   - Dynamic pricing recommendations

---

## Conclusion

The **Smart Farmer-to-Market Platform** represents a comprehensive solution to agricultural supply chain inefficiencies. By leveraging computer vision for quality verification, real-time tracking for logistics, and secure digital payments, the platform creates a transparent, efficient, and trustworthy ecosystem for farmers, retailers, and transport partners.

The mobile-first approach ensures accessibility for farmers in rural areas, while the dual-inspection mechanism eliminates quality disputes and builds confidence among all parties. This platform has the potential to transform agricultural commerce at scale.

---

**Document Version:** 1.0  
**Last Updated:** August 2024  
**Author:** Aashrith Sai Yamsani  
**Status:** Draft for Review
