from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from typing import List

from .database import engine, Base, get_db
from .models import Order, OrderCreate, OrderResponse, ChatRequest
from .menu_service import get_menu, calculate_price, find_item
from .chat_service import get_ai_response

# Create DB tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="The Ember Oven Backend")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/menu")
def read_menu():
    return get_menu()

@app.post("/chat")
def chat(request: ChatRequest):
    response = get_ai_response(request.message)
    return {"response": response}

@app.post("/orders", response_model=OrderResponse)
def create_order(order: OrderCreate, db: Session = Depends(get_db)):
    total_price = 0.0
    valid_items = []
    
    for item in order.items:
        # item is expected to be a dict e.g. {"id": "p001", "size": "medium", "quantity": 1}
        item_id = item.get("id")
        quantity = item.get("quantity", 1)
        size = item.get("size")
        
        calculated_item_price = calculate_price(item_id, size)
        if calculated_item_price == 0.0:
            # Check if it was a valid item but with 0 price (unlikely for food) 
            # or invalid item/size. 
            # For simplicity, if price is 0 and item exists, we assume error in size or something.
            # But let's check if item exists first.
            menu_item = find_item(item_id)
            if not menu_item:
                raise HTTPException(status_code=400, detail=f"Item {item_id} not found")
            # If item exists but price is 0, it might be invalid size for that item
            if "price" in menu_item and isinstance(menu_item["price"], dict) and size not in menu_item["price"]:
                 raise HTTPException(status_code=400, detail=f"Invalid size {size} for item {item_id}")
        
        total_price += calculated_item_price * quantity
        valid_items.append(item)

    new_order = Order(
        customer_name=order.customer_name,
        items=valid_items,
        total_price=total_price,
        status="pending"
    )
    db.add(new_order)
    db.commit()
    db.refresh(new_order)
    return new_order

@app.get("/orders/{order_id}", response_model=OrderResponse)
def read_order(order_id: int, db: Session = Depends(get_db)):
    order = db.query(Order).filter(Order.id == order_id).first()
    if order is None:
        raise HTTPException(status_code=404, detail="Order not found")
    return order

@app.patch("/orders/{order_id}/cancel", response_model=OrderResponse)
def cancel_order(order_id: int, db: Session = Depends(get_db)):
    order = db.query(Order).filter(Order.id == order_id).first()
    if order is None:
        raise HTTPException(status_code=404, detail="Order not found")
    
    if order.status == "cancelled":
         raise HTTPException(status_code=400, detail="Order already cancelled")

    order.status = "cancelled"
    db.commit()
    db.refresh(order)
    return order
