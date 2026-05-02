from mock_data import (
    get_order, get_user, get_all_user_orders, get_product,
    validate_promo, cancel_order, log_escalation, USERS
)

TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "track_order",
            "description": "Get real-time status and details of a specific order by order ID.",
            "parameters": {
                "type": "object",
                "properties": {
                    "order_id": {
                        "type": "string",
                        "description": "The order ID, e.g. ORD-1001"
                    }
                },
                "required": ["order_id"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "get_order_history",
            "description": "Retrieve all past and current orders for a user.",
            "parameters": {
                "type": "object",
                "properties": {
                    "user_id": {
                        "type": "string",
                        "description": "The user ID, e.g. USR-001"
                    }
                },
                "required": ["user_id"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "cancel_order",
            "description": "Cancel an order if it is still in processing state. Cannot cancel delivered or out-for-delivery orders.",
            "parameters": {
                "type": "object",
                "properties": {
                    "order_id": {
                        "type": "string",
                        "description": "The order ID to cancel"
                    }
                },
                "required": ["order_id"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "check_product_availability",
            "description": "Check if a product is in stock and get its price and estimated delivery time.",
            "parameters": {
                "type": "object",
                "properties": {
                    "product_name": {
                        "type": "string",
                        "description": "Name or partial name of the product"
                    }
                },
                "required": ["product_name"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "validate_promo_code",
            "description": "Check if a promo/coupon code is valid for a given order total and calculate the discount.",
            "parameters": {
                "type": "object",
                "properties": {
                    "code": {
                        "type": "string",
                        "description": "The promo code to validate"
                    },
                    "order_total": {
                        "type": "number",
                        "description": "The current cart/order total in INR"
                    }
                },
                "required": ["code", "order_total"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "get_account_info",
            "description": "Get user account details including loyalty points, tier, and profile information.",
            "parameters": {
                "type": "object",
                "properties": {
                    "user_id": {
                        "type": "string",
                        "description": "The user ID"
                    }
                },
                "required": ["user_id"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "escalate_to_human",
            "description": "Escalate a complex issue to a human support agent and create a support ticket.",
            "parameters": {
                "type": "object",
                "properties": {
                    "order_id": {
                        "type": "string",
                        "description": "The related order ID (if any)"
                    },
                    "issue_description": {
                        "type": "string",
                        "description": "A clear description of the customer's issue"
                    },
                    "user_id": {
                        "type": "string",
                        "description": "The user ID (if known)"
                    }
                },
                "required": ["issue_description"]
            }
        }
    },
]


def execute_tool(name: str, args: dict) -> str:
    if name == "track_order":
        order = get_order(args["order_id"])
        if not order:
            return f"No order found with ID {args['order_id']}."
        status_map = {
            "processing": "⏳ Being prepared at warehouse",
            "out_for_delivery": "🛵 Out for delivery",
            "delivered": "✅ Delivered",
            "cancelled": "❌ Cancelled",
        }
        items_str = ', '.join(i['name'] + ' x' + str(i['qty']) for i in order['items'])
        result = (
            f"Order {order['id']}:\n"
            f"- Status: {status_map.get(order['status'], order['status'])}\n"
            f"- Items: {items_str}\n"
            f"- Total: \u20b9{order['total']}\n"
            f"- Payment: {order['payment_method']}\n"
            f"- Address: {order['delivery_address']}\n"
        )
        if order["status"] == "out_for_delivery":
            result += f"- ETA: ~{order.get('eta_minutes', '?')} mins\n"
            result += f"- Rider: {order.get('rider_name', 'N/A')} ({order.get('rider_phone', '')})\n"
        if order["status"] == "delivered":
            result += f"- Delivered at: {order.get('delivered_at', 'N/A')}\n"
        if order["status"] == "cancelled":
            result += f"- Refund: ₹{order.get('refund_amount', 0)} — {order.get('refund_status', 'pending')}\n"
        return result

    elif name == "get_order_history":
        orders = get_all_user_orders(args["user_id"])
        if not orders:
            return f"No orders found for user {args['user_id']}."
        lines = [f"Order history for {args['user_id']}:"]
        for o in orders:
            lines.append(f"- {o['id']}: {o['status']} | ₹{o['total']} | {len(o['items'])} item(s)")
        return "\n".join(lines)

    elif name == "cancel_order":
        result = cancel_order(args["order_id"])
        if result["success"]:
            return (
                f"Order {args['order_id']} has been cancelled successfully.\n"
                f"Refund of ₹{result['refund_amount']} will be credited in {result['refund_eta']}."
            )
        return f"Cannot cancel order: {result['reason']}"

    elif name == "check_product_availability":
        product = get_product(args["product_name"])
        if not product:
            return f"Product '{args['product_name']}' not found in our catalog."
        stock_str = "In Stock ✅" if product["in_stock"] else "Out of Stock ❌"
        eta_str = f"Delivery in ~{product['eta_minutes']} mins" if product["in_stock"] else "Currently unavailable"
        return (
            f"{product['name']}:\n"
            f"- Price: ₹{product['price']}\n"
            f"- Category: {product['category']}\n"
            f"- Availability: {stock_str}\n"
            f"- {eta_str}"
        )

    elif name == "validate_promo_code":
        result = validate_promo(args["code"], args["order_total"])
        if result["valid"]:
            return (
                f"Promo code '{args['code']}' is valid! ✅\n"
                f"- Discount: ₹{result['discount']:.0f}\n"
                f"- Description: {result['description']}"
            )
        return f"Promo code '{args['code']}' is invalid: {result['reason']}"

    elif name == "get_account_info":
        user = get_user(args["user_id"])
        if not user:
            return f"No account found for user ID {args['user_id']}."
        return (
            f"Account: {user['name']}\n"
            f"- Email: {user['email']}\n"
            f"- Phone: {user['phone']}\n"
            f"- Tier: {user['tier']} ⭐\n"
            f"- Loyalty Points: {user['loyalty_points']} pts\n"
            f"- Member Since: {user['member_since']}\n"
            f"- Address: {user['address']}"
        )

    elif name == "escalate_to_human":
        ticket = log_escalation(
            order_id=args.get("order_id", "N/A"),
            issue=args["issue_description"],
            user_id=args.get("user_id"),
        )
        return (
            f"Your issue has been escalated to our support team. 🎫\n"
            f"- Ticket ID: {ticket['ticket_id']}\n"
            f"- Status: Open\n"
            f"- A human agent will contact you within 2-4 hours."
        )

    return f"Unknown tool: {name}"
