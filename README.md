# ZipCart Quick Commerce Support Agent

A full-stack AI-powered customer support agent for a quick commerce platform, built with React + FastAPI + OpenAI GPT-4o.

---

## Features

| Category | Capabilities |
|---|---|
| Order Management | Track orders, live delivery status, ETA, rider info |
| Cancellations | Cancel eligible orders with instant confirmation |
| Refunds | Refund status and timeline information |
| Product Queries | Stock availability, pricing, delivery estimates |
| Account & Loyalty | Profile info, loyalty points, tier status |
| Promo Codes | Validate coupons, calculate discounts |
| Order History | View all past orders for a user |
| Escalation | Create support tickets, escalate to human agents |

---

## Tech Stack

- **Frontend**: React 18, Vite, TailwindCSS, Lucide Icons
- **Backend**: Python FastAPI, OpenAI GPT-4o (function calling)
- **Agent**: Tool-use / function-calling architecture with 7 tools

---

## Setup

### 1. Backend

```bash
cd backend
pip install -r requirements.txt
cp .env.example .env
# Edit .env and add your OPENAI_API_KEY
uvicorn main:app --reload --port 8000
```

### 2. Frontend

```bash
cd frontend
npm install
npm run dev
```

The frontend runs at **http://localhost:3000** and proxies API calls to the backend at **http://localhost:8000**.

---

## Demo Data

### Users
| ID | Name | Tier |
|---|---|---|
| USR-001 | Priya Sharma | Gold |
| USR-002 | Arjun Mehta | Silver |
| USR-003 | Sneha Rao | Platinum |

### Orders
| ID | Status | User |
|---|---|---|
| ORD-1001 | Delivered | USR-001 |
| ORD-1002 | Out for Delivery | USR-001 |
| ORD-1003 | Cancelled (refunded) | USR-002 |
| ORD-1004 | Processing (cancellable) | USR-001 |
| ORD-1005 | Delivered | USR-003 |

### Promo Codes
| Code | Offer | Min Order |
|---|---|---|
| FIRST10 | 10% off (max ₹50) | ₹100 |
| SAVE20 | 20% off (max ₹100) | ₹200 |
| GOLD15 | 15% off (max ₹150) | ₹300 |
| FLASH50 | ₹50 off — **EXPIRED** | ₹150 |

---

## Example Queries

- *"Track my order ORD-1002"*
- *"Cancel order ORD-1004"*
- *"What is the refund status for ORD-1003?"*
- *"Is Amul Milk 1L available?"*
- *"Check if SAVE20 is valid for a ₹250 order"*
- *"Show my account for USR-001"*
- *"I received a damaged product in ORD-1001, please escalate"*
