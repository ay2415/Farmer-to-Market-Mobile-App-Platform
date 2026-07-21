# CE6013 — ORGANIC FARMERS MULTI-CHANNEL PLATFORM
## Final Project Blueprint (v2 — Updated)

**Student:** Aashrith Sai Yamsani (25287419)
**Programme:** MEng Computer Vision and AI, University of Limerick
**Supervisors:** Annmarie Ryan, Ciarán
**Timeline:** 20 days build + draft mid-August

---

# 1. PROBLEM STATEMENT

Organic farmers produce variable quantities of milk, vegetables, and fruits. Their hub/aggregator contracts have FIXED capacity. Surplus beyond contract capacity has NO sales channel.

**Example:**
- Farmer contract: 1000L/day to hub at €0.55/L = €550/day
- Today's production: 1100L
- Hub takes: 1000L → Surplus: 100L
- Current outcome: wasted, dumped, or sold as non-organic (loses premium)
- With platform: 100L sold direct at €1.20/L = €120 extra income

**Validation:**
- Joe Kelleher (Teagasc): hub capacity is the real bottleneck, not farmer-processor matching
- Raw milk direct sales are LEGAL in Ireland (registered producers, >30L/week must register with DAFM)
- 70% of organic fruit/veg sold in Ireland is imported (market gap)
- Teagasc 2025 feasibility study recommends digital tools + regional hubs

---

# 2. SOLUTION — ONE PLATFORM, TWO PATHS

```
PATH 1: HUB/AGGREGATOR CONTRACTS (Security — declared, not transacted)
└─ Farmer records existing contracts for coordination & income tracking

PATH 2: DIRECT SURPLUS SALES (Optimization — the core of the platform)
└─ Farmer lists surplus → CV quality verification → buyers discover,
   negotiate, order → quality-gated delivery → payment → ratings
```

---

# 3. USER ROLES

| Role | What they do |
|------|--------------|
| **Farmer** | Declare contracts, list surplus (milk/produce/dairy products), upload quality photos, accept/negotiate orders, get paid, build reputation |
| **Consumer** | Buy small quantities direct (2–5kg, premium price) |
| **Retailer/Shop** | Weekly small-medium volumes |
| **Restaurant** | Fresh, traceable, 2-3x per week |
| **Institution** (school/hospital) | Bulk weekly, documented quality |
| **Aggregator/Manufacturer** | Bulk purchase → pack → resell to supermarkets |
| **Supermarket** | Direct large-volume sourcing |
| **CSA/Co-op** | Box schemes, subscriptions |
| **Admin** | Verify certs, resolve disputes, monitor quality, audit |
| **Transport** (optional MVP) | Pickup/delivery jobs, confirm delivery |

---

# 4. COMPLETE FEATURE LIST

## A. Farmer Registration & Profile
- Farm name, location (lat/lng), hectares, farm type (dairy/produce/mixed)
- Organic certification upload → admin verification gate
- Reputation score, order history, average quality grade (auto-computed)

## B. Contract Declaration (Path 1)
- Hub/aggregator name, product, committed volume, unit, fixed price, schedule
- Status: active / on hold / expired
- Dashboard shows base income from contracts vs surplus income

## C. Surplus Listing (Path 2 — CORE)
- Product type + variety, volume + unit (L/kg/acres/boxes)
- Harvest date, availability window, price per unit (farmer sets)
- Buyer types open to (checkboxes: consumer/retail/restaurant/institution/aggregator/CSA)
- **Quality photo gate:** listing publishes ONLY after CV inspection grades ≥ B
- Status: pending_quality → listed → sold_out → archived

## D. Computer Vision Quality Inspection (CORE — Masters-level)
**Stage 1 — Farm level (at listing + before each delivery):**
- Photo upload → YOLOv8 pipeline:
  - Color analysis (ripeness, vibrancy, uniformity — HSV)
  - Defect detection (bruises, cracks, disease, mold, pest damage)
  - Size uniformity
  - Contamination check
- Output: score 0–100 → Grade A (85+) / B (70–84) / C (50–69) / Reject (<50)
- Confidence %, timestamped certificate PDF

**Stage 2 — Delivery level:**
- Buyer uploads photo at delivery → same pipeline
- **Quality comparison:** farm score vs delivery score
  - Variance < 5% → quality maintained ✅
  - Variance 5–15% → minor loss, noted
  - Variance > 15% → auto-flag dispute, payment held ⚠️

## E. Buyer Discovery & Search
- Search + filters: product, distance radius, volume, grade, price, farmer rating
- Farm profile pages: certification, reputation, reviews, quality history
- Smart recommendations (farmer side): matching buyers notified on new listing

## F. Order Management
- Buyer places order (volume, delivery date/location, special requests)
- Farmer: Accept / Reject (with reason) / Negotiate (counter volume/price/date)
- Status flow: pending → accepted/negotiating → confirmed → quality_verified → in_transit → delivered → paid → completed
- **Quality gate:** farm photo REQUIRED before delivery scheduling

## G. Messaging
- Direct farmer ↔ buyer chat, attachable photos/reports
- Linked to orders/products, timestamped, preserved in audit trail

## H. Payment & Invoicing (MOCK — no real gateway)
- Auto-generated invoice PDF on delivery: order details + BOTH quality reports + variance
- Payment methods recorded: bank transfer (reference) / "platform" (simulated)
- **Stripe integration CUT from MVP** — "Mark as Paid" flow simulates settlement
- Farmer dashboard: pending / paid this month / history

## I. Dispute Resolution
- Auto-flagged when variance > 15% → payment held
- Admin reviews side-by-side photos + CV results
- Decisions: full payment / partial (%) / refund buyer — with rationale
- Recorded immutably; affects reputations

## J. Ratings & Reputation
- Post-completion ratings (1–5 stars): quality consistency, timeliness, communication, reliability, packaging
- Farmer reputation = CV grade history + ratings + payment record + dispute record
- Buyer reputation = payment timeliness + fair disputes + repeat orders

## K. Admin Dashboard
- Farmer certification verification queue
- Quality monitoring (platform averages, defect patterns per farm/crop)
- Dispute queue + resolution interface
- Platform metrics: active users, orders, order value, dispute rate
- Settings: commission %, min listing grade, variance threshold, payment terms

## L. Audit Trail (Immutable)
- Every action logged: order created → quality verified → approved → transport → delivered → inspected → invoiced → paid → rated
- Insert-only, timestamped, searchable, exportable CSV/PDF

## M. Notifications
- New order, order accepted/rejected, quality verified, delivery confirmed, payment due, dispute flagged, new message

## N. Transport (SIMPLE — optional if time allows)
- Job created on order confirmation (pickup → delivery, volume, dates)
- Driver accepts, confirms pickup + delivery
- NO route optimization (deliberately out of scope)

---

# 5. TECH STACK

| Layer | Choice |
|-------|--------|
| Frontend | React (single web app, role-based views) |
| Backend | FastAPI (Python) |
| Database | PostgreSQL |
| CV | YOLOv8 (Ultralytics) + OpenCV color/size analysis |
| Auth | JWT |
| Storage | Local uploads folder (MVP) → S3-ready structure |
| PDF | ReportLab (certificates + invoices) |
| Payments | MOCKED (mark-as-paid flow) |
| Deployment | Docker + docker-compose |

---

# 6. DATABASE SCHEMA (11 TABLES)

```sql
-- USERS: all roles in one table
CREATE TABLE users (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    email VARCHAR(255) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    role VARCHAR(50) NOT NULL, -- farmer|consumer|retailer|restaurant|institution|aggregator|supermarket|csa|admin|transport
    name VARCHAR(255) NOT NULL,
    phone VARCHAR(20),
    verified BOOLEAN DEFAULT FALSE,
    is_active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- FARMS: one per farmer
CREATE TABLE farms (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    farm_name VARCHAR(255) NOT NULL,
    location_address TEXT,
    location_lat FLOAT, location_lng FLOAT,
    size_hectares FLOAT,
    organic_certification_body VARCHAR(255),
    organic_certification_number VARCHAR(255),
    certification_date DATE, certification_expiry DATE,
    certification_doc_url VARCHAR(500),
    farm_type VARCHAR(100), -- dairy|produce|mixed
    description TEXT,
    reputation_score FLOAT DEFAULT 0,
    total_orders_completed INT DEFAULT 0,
    average_quality_score FLOAT,
    verified BOOLEAN DEFAULT FALSE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- HUB CONTRACTS: Path 1 declarations
CREATE TABLE hub_contracts (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    farm_id UUID NOT NULL REFERENCES farms(id) ON DELETE CASCADE,
    hub_name VARCHAR(255) NOT NULL,
    product_type VARCHAR(50),
    committed_volume FLOAT NOT NULL,
    volume_unit VARCHAR(20),
    price_per_unit FLOAT NOT NULL,
    collection_schedule VARCHAR(255),
    contract_status VARCHAR(50) DEFAULT 'active',
    contract_start_date DATE, contract_end_date DATE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- PRODUCTS: Path 2 surplus listings
CREATE TABLE products (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    farm_id UUID NOT NULL REFERENCES farms(id) ON DELETE CASCADE,
    product_type VARCHAR(100) NOT NULL,
    product_variety VARCHAR(255),
    available_volume FLOAT NOT NULL,
    volume_unit VARCHAR(20),
    harvest_date DATE,
    available_from DATE, available_until DATE,
    price_per_unit FLOAT NOT NULL,
    buyer_types_open_to JSONB, -- ["consumer","restaurant",...]
    quality_grade VARCHAR(1),
    quality_score FLOAT,
    quality_inspection_id UUID,
    status VARCHAR(50) DEFAULT 'pending_quality', -- pending_quality|listed|sold_out|archived
    description TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- QUALITY INSPECTIONS: CV results (farm + delivery)
CREATE TABLE quality_inspections (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    product_id UUID REFERENCES products(id) ON DELETE SET NULL,
    order_id UUID,
    inspection_level VARCHAR(50), -- farm|delivery
    image_url VARCHAR(500) NOT NULL,
    cv_results JSONB, -- {color, defects, ripeness, size, contamination}
    quality_score FLOAT NOT NULL,
    quality_grade VARCHAR(1),
    defects_detected JSONB,
    model_confidence FLOAT,
    model_version VARCHAR(50) DEFAULT 'yolov8',
    inspector_id UUID REFERENCES users(id),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- ORDERS
CREATE TABLE orders (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    product_id UUID NOT NULL REFERENCES products(id),
    farmer_id UUID NOT NULL REFERENCES users(id),
    buyer_id UUID NOT NULL REFERENCES users(id),
    ordered_volume FLOAT NOT NULL,
    volume_unit VARCHAR(20),
    price_per_unit FLOAT NOT NULL,
    total_price FLOAT,
    delivery_date DATE,
    delivery_location_address TEXT,
    special_requests TEXT,
    status VARCHAR(50) DEFAULT 'pending',
    -- pending|accepted|negotiating|confirmed|quality_verified|in_transit|delivered|paid|completed|rejected
    negotiation_history JSONB DEFAULT '[]',
    farm_inspection_id UUID REFERENCES quality_inspections(id),
    delivery_inspection_id UUID REFERENCES quality_inspections(id),
    quality_variance_percent FLOAT,
    variance_acceptable BOOLEAN,
    dispute_flag BOOLEAN DEFAULT FALSE,
    dispute_reason TEXT,
    dispute_status VARCHAR(50),
    dispute_resolution VARCHAR(50), -- full_payment|partial_payment|refund_buyer
    dispute_rationale TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- PAYMENTS (mocked settlement)
CREATE TABLE payments (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    order_id UUID NOT NULL REFERENCES orders(id),
    farmer_id UUID NOT NULL REFERENCES users(id),
    buyer_id UUID NOT NULL REFERENCES users(id),
    amount FLOAT NOT NULL,
    currency VARCHAR(10) DEFAULT 'EUR',
    payment_method VARCHAR(50), -- bank_transfer|platform_mock
    due_date DATE,
    paid_date DATE,
    status VARCHAR(50) DEFAULT 'pending', -- pending|paid|held|refunded|partial
    invoice_url VARCHAR(500),
    reference_number VARCHAR(255),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- RATINGS
CREATE TABLE ratings_reviews (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    order_id UUID NOT NULL REFERENCES orders(id),
    rater_id UUID NOT NULL REFERENCES users(id),
    ratee_id UUID NOT NULL REFERENCES users(id),
    rating_stars INT CHECK (rating_stars BETWEEN 1 AND 5),
    quality_consistency INT, timeliness INT,
    communication INT, reliability INT, packaging_care INT,
    review_text TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- MESSAGES
CREATE TABLE messages (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    sender_id UUID NOT NULL REFERENCES users(id),
    recipient_id UUID NOT NULL REFERENCES users(id),
    order_id UUID REFERENCES orders(id),
    product_id UUID REFERENCES products(id),
    message_text TEXT NOT NULL,
    attachment_url VARCHAR(500),
    read_at TIMESTAMP,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- NOTIFICATIONS
CREATE TABLE notifications (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    notification_type VARCHAR(100),
    message TEXT NOT NULL,
    action_url VARCHAR(500),
    read_at TIMESTAMP,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- AUDIT LOGS (insert-only)
CREATE TABLE audit_logs (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    order_id UUID,
    action VARCHAR(100) NOT NULL,
    actor_id UUID, actor_role VARCHAR(50),
    details JSONB,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- TRANSPORT JOBS (optional)
CREATE TABLE transport_jobs (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    order_id UUID NOT NULL REFERENCES orders(id),
    pickup_address TEXT, delivery_address TEXT,
    volume FLOAT, volume_unit VARCHAR(20),
    pickup_date DATE, delivery_date DATE,
    status VARCHAR(50) DEFAULT 'available', -- available|assigned|in_transit|delivered
    driver_id UUID REFERENCES users(id),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

---

# 7. API ENDPOINTS

```
AUTH
POST   /api/auth/register            {email, password, role, name, phone}
POST   /api/auth/login               → {token, role}
GET    /api/auth/me

FARMS
POST   /api/farms                    create farm profile
GET    /api/farms/{id}               profile + contracts + listings + reputation
PUT    /api/farms/{id}
POST   /api/farms/{id}/certification upload cert doc (admin verifies)

CONTRACTS (Path 1)
POST   /api/farms/{id}/contracts
GET    /api/farms/{id}/contracts
PUT    /api/contracts/{id}
DELETE /api/contracts/{id}

PRODUCTS (Path 2)
POST   /api/farms/{id}/products      create listing (status: pending_quality)
GET    /api/products/search          ?type&lat&lng&radius_km&grade&price_min&price_max&buyer_type
GET    /api/products/{id}
PUT    /api/products/{id}
DELETE /api/products/{id}

QUALITY (CV)
POST   /api/quality/analyze          multipart image + product_id + level(farm|delivery)
                                     → {score, grade, cv_results, confidence, certificate_url}
GET    /api/quality/{inspection_id}

ORDERS
POST   /api/orders                   place order
GET    /api/orders/{id}
PUT    /api/orders/{id}/accept
PUT    /api/orders/{id}/reject       {reason}
PUT    /api/orders/{id}/negotiate    {counter_volume, counter_price, counter_date}
PUT    /api/orders/{id}/confirm
POST   /api/orders/{id}/farm-photo   quality gate before delivery
POST   /api/orders/{id}/delivery-photo → auto variance calc → dispute flag if >15%
GET    /api/orders?role=farmer|buyer&status=

PAYMENTS (mock)
POST   /api/orders/{id}/invoice      generate PDF invoice
PUT    /api/payments/{id}/mark-paid  {reference_number, method}
GET    /api/users/{id}/payments

DISPUTES
GET    /api/admin/disputes
PUT    /api/admin/disputes/{order_id}/resolve  {resolution, rationale}

RATINGS
POST   /api/ratings
GET    /api/farms/{id}/ratings
GET    /api/farms/{id}/reputation

MESSAGES
POST   /api/messages
GET    /api/messages/conversations
GET    /api/messages/thread/{user_id}

ADMIN
GET    /api/admin/farmers?verified=false
PUT    /api/admin/farmers/{id}/verify
GET    /api/admin/metrics
GET    /api/admin/audit-logs?order_id&date_from&date_to
PUT    /api/admin/settings           {commission, min_grade, variance_threshold}

NOTIFICATIONS
GET    /api/notifications
PUT    /api/notifications/{id}/read
```

---

# 8. CV PIPELINE (SCORING LOGIC)

```
INPUT: photo + product_type

1. Preprocess: resize 640x640, normalize
2. Color analysis (OpenCV HSV):
   - saturation mean → vibrancy
   - value mean → brightness
   - hue std → uniformity
3. Defect detection (YOLOv8):
   - classes: bruise, crack, disease, mold, pest_damage
   - severity by bbox coverage: minor <5% | moderate 5-10% | severe >10%
4. Ripeness (fruits): color-stage classification
5. Size uniformity: object detection → dimension variance
6. Contamination: brightness variance threshold

WEIGHTED SCORE:
  defects 40% + color 25% + ripeness 20% + size 10% + contamination 5%

GRADE:  A ≥85 | B 70-84 | C 50-69 | Reject <50
GATE:   listing publishes only if grade ≥ B
COMPARE: |farm_score - delivery_score| / farm_score × 100
  <5% OK | 5-15% noted | >15% dispute + payment hold
```

**Datasets for training/testing (free):**
- Kaggle: Fruits-360, Fruit Quality Dataset (fresh/rotten)
- Roboflow: fruit defect detection datasets
- Use pre-trained YOLOv8n/s + fine-tune on fresh/rotten classification

---

# 9. FRONTEND PAGES

```
/login, /register
/farmer/dashboard        stats, contracts, listings, pending orders, payments
/farmer/listings/new     form → quality photo → CV results → publish
/farmer/orders/{id}      accept/reject/negotiate, upload farm photo
/browse                  search + filters + product cards (all buyer roles)
/product/{id}            listing detail + farm profile + order form
/buyer/dashboard         orders, invoices, messages
/orders/{id}             status timeline, quality panels, delivery photo upload,
                         invoice, rating form
/messages                conversations
/admin                   verification queue, disputes, metrics, audit logs, settings
```

---

# 10. REVISED 20-DAY TIMELINE (CV FIRST — DE-RISKED)

| Days | Work | Why this order |
|------|------|----------------|
| **0** | Send supervisor emails. Repo + FastAPI + React + PostgreSQL + JWT skeleton | Zero-risk foundation |
| **1–3** | **CV PIPELINE FIRST**: YOLOv8 setup, test on Kaggle fruit datasets, scoring algorithm, grade output, certificate PDF | Biggest unknown — fail fast |
| **4–5** | Farmer registration, farm profile, certification upload, contract declaration | Core farmer path |
| **6–7** | Surplus listing CRUD + quality photo gate (wire CV into listing flow) | Core feature complete |
| **8–9** | Buyer registration (all types), search + filters, product cards, farm profiles | Discovery |
| **10–12** | Order flow: place → accept/reject/negotiate → confirm → farm photo gate → delivery photo → variance calc | The full transaction |
| **13–14** | Mock payments: invoice PDF w/ quality reports, mark-as-paid, payment dashboard | Simulated settlement |
| **15** | Dispute flow: auto-flag >15%, admin resolve interface | Differentiator |
| **16** | Ratings + reputation calc + notifications | Trust layer |
| **17** | Admin dashboard: verification, metrics, audit log viewer | Oversight |
| **18** | Messaging (basic thread per order) | Communication |
| **19–20** | Seed demo data, end-to-end walkthrough, bug fixes, demo script, screenshots for report | Deliverable |

**CUT FROM MVP (say "future work" in report):**
- ❌ Stripe/real payments → mocked
- ❌ Route optimization → simple job assignment only
- ❌ Mobile app → responsive web only
- ❌ Real-time websockets → polling is fine
- ❌ S3 → local file storage

---

# 11. THESIS FRAMING

**Title suggestion:** "A Quality-Verified Multi-Channel Marketplace for Organic Farm Surplus: Combining Computer Vision Grading with Supply Chain Coordination"

**Research contributions:**
1. Dual-path supply model (contract security + surplus optimization)
2. CV-based standardized quality grading for direct farm sales
3. Dual-inspection variance protocol for automated dispute detection
4. Applied validation: built on industry feedback (Teagasc), Irish organic sector data

**Evaluation chapter:**
- CV accuracy: test grading against labeled fruit-quality dataset (report precision/recall per defect class)
- Variance protocol: simulate degradation scenarios
- Platform: end-to-end walkthrough of all 6 workflows
- Limitations: phone camera variability, lighting, dataset gaps → future work

---

# 12. WORKFLOWS (6 DEMO SCENARIOS)

1. **Farmer lists surplus** → photo → CV grades A → publishes → buyers notified
2. **Restaurant orders** → farmer negotiates 20L→15L → confirmed
3. **Quality gate** → farm photo Grade A → buyer approves → delivery scheduled
4. **Delivery inspection** → buyer photo → 4% variance ✅ → invoice generated
5. **Payment + rating** → marked paid → 5-star rating → reputation updates
6. **Dispute** → 16% variance → payment held → admin awards 70% partial → audit logged

---

# 13. DEPLOYMENT

```yaml
# docker-compose.yml
services:
  postgres:
    image: postgres:15
    environment:
      POSTGRES_DB: organic_platform
      POSTGRES_USER: app
      POSTGRES_PASSWORD: dev_password
    ports: ["5432:5432"]
    volumes: [pgdata:/var/lib/postgresql/data]

  backend:
    build: ./backend
    ports: ["8000:8000"]
    environment:
      DATABASE_URL: postgresql://app:dev_password@postgres:5432/organic_platform
      JWT_SECRET: change_me
    depends_on: [postgres]
    volumes: ["./backend:/app", "./uploads:/app/uploads"]

  frontend:
    build: ./frontend
    ports: ["3000:3000"]
    environment:
      REACT_APP_API_URL: http://localhost:8000

volumes:
  pgdata:
```

```
# backend/requirements.txt
fastapi==0.104.1
uvicorn==0.24.0
sqlalchemy==2.0.23
psycopg2-binary==2.9.9
pydantic==2.5.0
python-jose[cryptography]==3.3.0
passlib[bcrypt]==1.7.4
python-multipart==0.0.6
opencv-python==4.8.1.78
ultralytics==8.0.206
pillow==10.1.0
reportlab==4.0.7
```

```
# Repo structure
organic-platform/
├── backend/
│   ├── main.py
│   ├── models/          # SQLAlchemy models (11 tables)
│   ├── routes/          # auth, farms, contracts, products, quality,
│   │                    # orders, payments, disputes, ratings, messages, admin
│   ├── cv_service/      # quality_inspector.py (YOLOv8 pipeline)
│   ├── services/        # invoice_generator.py, reputation.py, audit.py
│   └── uploads/
├── frontend/
│   └── src/
│       ├── pages/       # dashboards, browse, order detail, admin
│       ├── components/  # ProductCard, QualityPanel, OrderTimeline, ...
│       └── api/         # axios client
├── docker-compose.yml
└── README.md
```

---

# 14. DAY 0 CHECKLIST (DO TODAY)

- [ ] Send email to Annmarie (attach this blueprint)
- [ ] Send email to Ciarán (attach this blueprint)
- [ ] Create GitHub repo `organic-platform`
- [ ] `docker-compose up postgres` working
- [ ] FastAPI hello-world + JWT auth running
- [ ] React scaffold (`npx create-react-app` or Vite)
- [ ] `pip install ultralytics` + run YOLOv8n on 5 sample fruit images
- [ ] Download Kaggle fresh/rotten fruit dataset

**If CV test works on Day 0–1 → project is de-risked. Everything else is standard web dev you've done before in IOMS.**
