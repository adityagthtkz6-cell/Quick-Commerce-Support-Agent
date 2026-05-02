from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
import os
from dotenv import load_dotenv

load_dotenv(os.path.join(os.path.dirname(__file__), ".env"))

from agent import run_agent
from mock_data import get_order, get_user, get_all_user_orders, PRODUCTS, PROMO_CODES

app = FastAPI(title="ZipCart Support Agent API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class Message(BaseModel):
    role: str
    content: str


class ChatRequest(BaseModel):
    messages: List[Message]
    session_id: Optional[str] = None


class ChatResponse(BaseModel):
    reply: str
    usage: Optional[dict] = None


@app.get("/")
def root():
    return {"status": "ok", "service": "ZipCart Support Agent"}


@app.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    if not os.environ.get("GROQ_API_KEY"):
        raise HTTPException(status_code=500, detail="GROQ_API_KEY not configured")
    messages = [{"role": m.role, "content": m.content} for m in request.messages]
    result = run_agent(messages)
    return ChatResponse(reply=result["reply"], usage=result.get("usage"))


@app.get("/orders/{order_id}")
def get_order_endpoint(order_id: str):
    order = get_order(order_id)
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    return order


@app.get("/users/{user_id}")
def get_user_endpoint(user_id: str):
    user = get_user(user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user


@app.get("/users/{user_id}/orders")
def get_user_orders(user_id: str):
    orders = get_all_user_orders(user_id)
    return orders


@app.get("/products")
def list_products():
    return [{"name": k, **v} for k, v in PRODUCTS.items()]


@app.get("/health")
def health():
    return {"status": "healthy"}
