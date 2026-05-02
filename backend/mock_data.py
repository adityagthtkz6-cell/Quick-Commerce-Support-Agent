from datetime import datetime, timedelta
import random

ORDERS = {
    "ORD-1001": {
        "id": "ORD-1001",
        "user_id": "USR-001",
        "status": "delivered",
        "items": [
            {"name": "Amul Milk 1L", "qty": 2, "price": 62},
            {"name": "Britannia Bread", "qty": 1, "price": 45},
        ],
        "total": 169,
        "placed_at": (datetime.now() - timedelta(hours=3)).isoformat(),
        "delivered_at": (datetime.now() - timedelta(hours=1)).isoformat(),
        "delivery_address": "12, Green Park, New Delhi - 110016",
        "payment_method": "UPI",
        "rider_name": "Rahul K.",
        "rider_phone": "+91-9876543210",
    },
    "ORD-1002": {
        "id": "ORD-1002",
        "user_id": "USR-001",
        "status": "out_for_delivery",
        "items": [
            {"name": "Lay's Classic Salted 26g", "qty": 3, "price": 20},
            {"name": "Coca-Cola 750ml", "qty": 2, "price": 45},
            {"name": "Maggi Noodles 70g", "qty": 4, "price": 14},
        ],
        "total": 206,
        "placed_at": (datetime.now() - timedelta(minutes=18)).isoformat(),
        "eta_minutes": 7,
        "delivery_address": "12, Green Park, New Delhi - 110016",
        "payment_method": "Card",
        "rider_name": "Suresh M.",
        "rider_phone": "+91-9123456789",
    },
    "ORD-1003": {
        "id": "ORD-1003",
        "user_id": "USR-002",
        "status": "cancelled",
        "items": [
            {"name": "Surf Excel 1kg", "qty": 1, "price": 189},
        ],
        "total": 189,
        "placed_at": (datetime.now() - timedelta(hours=5)).isoformat(),
        "cancelled_at": (datetime.now() - timedelta(hours=4)).isoformat(),
        "cancellation_reason": "Customer requested cancellation",
        "refund_status": "processed",
        "refund_amount": 189,
        "delivery_address": "45, Sector 18, Noida - 201301",
        "payment_method": "UPI",
    },
    "ORD-1004": {
        "id": "ORD-1004",
        "user_id": "USR-001",
        "status": "processing",
        "items": [
            {"name": "Dettol Handwash 200ml", "qty": 1, "price": 99},
            {"name": "Colgate Toothpaste 150g", "qty": 2, "price": 85},
        ],
        "total": 269,
        "placed_at": (datetime.now() - timedelta(minutes=5)).isoformat(),
        "eta_minutes": 22,
        "delivery_address": "12, Green Park, New Delhi - 110016",
        "payment_method": "COD",
    },
    "ORD-1005": {
        "id": "ORD-1005",
        "user_id": "USR-003",
        "status": "delivered",
        "items": [
            {"name": "Fresh Tomatoes 500g", "qty": 2, "price": 30},
            {"name": "Onions 1kg", "qty": 1, "price": 40},
        ],
        "total": 100,
        "placed_at": (datetime.now() - timedelta(hours=24)).isoformat(),
        "delivered_at": (datetime.now() - timedelta(hours=22)).isoformat(),
        "delivery_address": "7, MG Road, Bangalore - 560001",
        "payment_method": "UPI",
        "rider_name": "Vikram S.",
        "rider_phone": "+91-9988776655",
    },
}

USERS = {
    "USR-001": {
        "id": "USR-001",
        "name": "Priya Sharma",
        "email": "priya.sharma@example.com",
        "phone": "+91-9012345678",
        "address": "12, Green Park, New Delhi - 110016",
        "loyalty_points": 340,
        "member_since": "2023-06-15",
        "tier": "Gold",
    },
    "USR-002": {
        "id": "USR-002",
        "name": "Arjun Mehta",
        "email": "arjun.mehta@example.com",
        "phone": "+91-9876543210",
        "address": "45, Sector 18, Noida - 201301",
        "loyalty_points": 120,
        "member_since": "2024-01-20",
        "tier": "Silver",
    },
    "USR-003": {
        "id": "USR-003",
        "name": "Sneha Rao",
        "email": "sneha.rao@example.com",
        "phone": "+91-8765432109",
        "address": "7, MG Road, Bangalore - 560001",
        "loyalty_points": 890,
        "member_since": "2022-11-05",
        "tier": "Platinum",
    },
}

PRODUCTS = {
    "Amul Milk 1L": {"price": 62, "in_stock": True, "category": "Dairy", "eta_minutes": 10},
    "Britannia Bread": {"price": 45, "in_stock": True, "category": "Bakery", "eta_minutes": 12},
    "Lay's Classic Salted 26g": {"price": 20, "in_stock": True, "category": "Snacks", "eta_minutes": 10},
    "Coca-Cola 750ml": {"price": 45, "in_stock": False, "category": "Beverages", "eta_minutes": None},
    "Maggi Noodles 70g": {"price": 14, "in_stock": True, "category": "Instant Food", "eta_minutes": 10},
    "Surf Excel 1kg": {"price": 189, "in_stock": True, "category": "Household", "eta_minutes": 15},
    "Dettol Handwash 200ml": {"price": 99, "in_stock": True, "category": "Personal Care", "eta_minutes": 10},
    "Colgate Toothpaste 150g": {"price": 85, "in_stock": True, "category": "Personal Care", "eta_minutes": 10},
    "Fresh Tomatoes 500g": {"price": 30, "in_stock": True, "category": "Vegetables", "eta_minutes": 12},
    "Onions 1kg": {"price": 40, "in_stock": True, "category": "Vegetables", "eta_minutes": 12},
    "Tata Salt 1kg": {"price": 22, "in_stock": True, "category": "Staples", "eta_minutes": 10},
    "Aashirvaad Atta 5kg": {"price": 275, "in_stock": False, "category": "Staples", "eta_minutes": None},
}

PROMO_CODES = {
    "FIRST10": {"discount_pct": 10, "max_discount": 50, "min_order": 100, "valid": True, "description": "10% off on your first order"},
    "SAVE20": {"discount_pct": 20, "max_discount": 100, "min_order": 200, "valid": True, "description": "20% off on orders above ₹200"},
    "FLASH50": {"discount_pct": 0, "flat_discount": 50, "min_order": 150, "valid": False, "description": "₹50 off — expired"},
    "GOLD15": {"discount_pct": 15, "max_discount": 150, "min_order": 300, "valid": True, "description": "15% off for Gold & Platinum members"},
}

SUPPORT_ESCALATION_LOG = []


def get_order(order_id: str):
    return ORDERS.get(order_id.upper())


def get_user(user_id: str):
    return USERS.get(user_id.upper())


def get_all_user_orders(user_id: str):
    return [o for o in ORDERS.values() if o["user_id"] == user_id.upper()]


def get_product(name: str):
    for k, v in PRODUCTS.items():
        if name.lower() in k.lower():
            return {"name": k, **v}
    return None


def validate_promo(code: str, order_total: float):
    promo = PROMO_CODES.get(code.upper())
    if not promo:
        return {"valid": False, "reason": "Promo code not found"}
    if not promo["valid"]:
        return {"valid": False, "reason": "Promo code has expired"}
    if order_total < promo["min_order"]:
        return {"valid": False, "reason": f"Minimum order value ₹{promo['min_order']} required"}
    if "flat_discount" in promo:
        discount = promo["flat_discount"]
    else:
        discount = min(order_total * promo["discount_pct"] / 100, promo["max_discount"])
    return {"valid": True, "discount": discount, "description": promo["description"]}


def cancel_order(order_id: str):
    order = ORDERS.get(order_id.upper())
    if not order:
        return {"success": False, "reason": "Order not found"}
    if order["status"] in ("delivered", "cancelled"):
        return {"success": False, "reason": f"Order cannot be cancelled — it is already {order['status']}"}
    if order["status"] == "out_for_delivery":
        return {"success": False, "reason": "Order is already out for delivery and cannot be cancelled"}
    ORDERS[order_id.upper()]["status"] = "cancelled"
    ORDERS[order_id.upper()]["cancellation_reason"] = "Customer requested cancellation"
    ORDERS[order_id.upper()]["refund_status"] = "initiated"
    ORDERS[order_id.upper()]["refund_amount"] = order["total"]
    return {"success": True, "refund_amount": order["total"], "refund_eta": "3-5 business days"}


def log_escalation(order_id: str, issue: str, user_id: str = None):
    entry = {
        "ticket_id": f"TKT-{random.randint(10000,99999)}",
        "order_id": order_id,
        "user_id": user_id,
        "issue": issue,
        "created_at": datetime.now().isoformat(),
        "status": "open",
    }
    SUPPORT_ESCALATION_LOG.append(entry)
    return entry
