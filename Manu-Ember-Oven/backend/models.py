from sqlalchemy import Column, Integer, String, JSON, Float
from pydantic import BaseModel
from typing import List, Dict, Optional, Any
from .database import Base

# SQLAlchemy Models
class Order(Base):
    __tablename__ = "orders"

    id = Column(Integer, primary_key=True, index=True)
    customer_name = Column(String, index=True)
    items = Column(JSON) # List of items in the order
    total_price = Column(Float)
    status = Column(String, default="pending") # pending, completed, cancelled

# Pydantic Models
class OrderItem(BaseModel):
    item_id: str
    quantity: int
    size: Optional[str] = None

class OrderCreate(BaseModel):
    customer_name: str
    items: List[Dict[str, Any]] # e.g., [{"id": "p001", "size": "medium", "quantity": 1}]

class OrderResponse(BaseModel):
    id: int
    customer_name: str
    items: List[Dict[str, Any]]
    total_price: float
    status: str

    class Config:
        from_attributes = True

class ChatRequest(BaseModel):
    message: str
