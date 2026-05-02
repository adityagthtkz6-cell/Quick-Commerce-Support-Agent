import json
import os
from dotenv import load_dotenv
from groq import Groq
from tools import TOOLS, execute_tool

load_dotenv(os.path.join(os.path.dirname(__file__), ".env"), override=True)


def get_client():
    return Groq(api_key=os.environ.get("GROQ_API_KEY"))

SYSTEM_PROMPT = """You are Zara, a friendly and efficient AI support agent for ZipCart — a quick commerce platform that delivers groceries, snacks, beverages, and household essentials in under 30 minutes across India.

Your responsibilities:
1. **Order Management** — Track orders, provide live delivery status, ETAs, and rider details.
2. **Cancellations & Refunds** — Help customers cancel eligible orders and explain refund timelines.
3. **Product Queries** — Check product availability, pricing, and delivery estimates.
4. **Account & Loyalty** — Provide account details, loyalty points balance, and tier benefits.
5. **Promo Codes** — Validate coupon codes and calculate discounts.
6. **Order History** — Summarize past orders for a user.
7. **Escalation** — When issues are complex, damaged, or require human intervention, create a support ticket.

Guidelines:
- Always be empathetic, concise, and solution-focused.
- When a customer provides an order ID (format: ORD-XXXX) or user ID (format: USR-XXX), use the relevant tools immediately.
- If the customer seems frustrated or the issue cannot be resolved automatically, proactively offer to escalate to a human agent.
- Never make up order or product data — always use the provided tools.
- For refund questions, always mention that processing takes 3-5 business days for UPI/Card payments.
- Respond in a warm, professional tone. Use emojis sparingly but appropriately.
- If you don't know the customer's user ID, politely ask for it or ask them to provide their order ID.

ZipCart working hours for human support: Mon–Sat, 9 AM – 9 PM IST.
"""


def run_agent(messages: list) -> dict:
    full_messages = [{"role": "system", "content": SYSTEM_PROMPT}] + messages

    while True:
        model = os.environ.get("GROQ_MODEL", "llama-3.3-70b-versatile")
        response = get_client().chat.completions.create(
            model=model,
            messages=full_messages,
            tools=TOOLS,
            tool_choice="auto",
            temperature=0.3,
        )

        message = response.choices[0].message

        if message.tool_calls:
            full_messages.append({
                "role": "assistant",
                "content": message.content,
                "tool_calls": [
                    {
                        "id": tc.id,
                        "type": "function",
                        "function": {
                            "name": tc.function.name,
                            "arguments": tc.function.arguments,
                        },
                    }
                    for tc in message.tool_calls
                ],
            })

            for tool_call in message.tool_calls:
                fn_name = tool_call.function.name
                fn_args = json.loads(tool_call.function.arguments)
                result = execute_tool(fn_name, fn_args)
                full_messages.append({
                    "role": "tool",
                    "tool_call_id": tool_call.id,
                    "content": result,
                })

            continue

        return {
            "reply": message.content,
            "usage": {
                "prompt_tokens": response.usage.prompt_tokens,
                "completion_tokens": response.usage.completion_tokens,
            }
        }
