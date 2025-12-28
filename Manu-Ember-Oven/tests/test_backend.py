from fastapi.testclient import TestClient
from backend.main import app
import pytest

client = TestClient(app)

def test_get_menu():
    response = client.get("/menu")
    assert response.status_code == 200
    data = response.json()
    assert data["restaurant"] == "The Ember Oven"
    assert len(data["categories"]) == 3

def test_chat_response():
    response = client.post("/chat", json={"message": "Hello menu"})
    assert response.status_code == 200
    assert "menu" in response.json()["response"].lower()

def create_order_helper():
    payload = {
        "customer_name": "Hamza",
        "items": [
             {"id": "p001", "size": "medium", "quantity": 1},
             {"id": "d001", "quantity": 2}
        ]
    }
    # p001 medium is 1100
    # d001 is 200 * 2 = 400
    # total = 1500
    
    response = client.post("/orders", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["customer_name"] == "Hamza"
    assert data["total_price"] == 1500.0
    assert data["status"] == "pending"
    return data["id"]

def test_create_order():
    create_order_helper()

def test_get_order():
    # First create an order to ensure it exists
    order_id = create_order_helper()
    
    response = client.get(f"/orders/{order_id}")
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == order_id

def test_cancel_order():
    order_id = create_order_helper()
    
    response = client.patch(f"/orders/{order_id}/cancel")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "cancelled"

def test_invalid_item_order():
    payload = {
        "customer_name": "Hamza",
        "items": [{"id": "xyz999", "quantity": 1}]
    }
    response = client.post("/orders", json=payload)
    assert response.status_code == 400

def test_invalid_size_order():
    payload = {
        "customer_name": "Hamza",
        "items": [{"id": "p001", "size": "mega", "quantity": 1}]
    }
    response = client.post("/orders", json=payload)
    assert response.status_code == 400
