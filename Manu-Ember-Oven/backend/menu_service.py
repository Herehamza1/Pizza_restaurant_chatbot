import json
import os
from typing import Dict, Any, Optional

MENU_PATH = os.path.join(os.path.dirname(__file__), "../kb/menu.json")

def load_menu() -> Dict[str, Any]:
    with open(MENU_PATH, "r") as f:
        return json.load(f)

# Load menu into memory
MENU = load_menu()

def get_menu():
    return MENU

def find_item(item_id: str):
    for category in MENU["categories"]:
        for item in category["items"]:
            if item["id"] == item_id:
                return item
    return None

def calculate_price(item_id: str, size: Optional[str] = None) -> float:
    item = find_item(item_id)
    if not item:
        return 0.0
    
    if "price" in item:
        if isinstance(item["price"], dict):
            # Price depends on size
            if size and size in item["price"]:
                return item["price"][size]
            # Default to smallest size or handle error? 
            # For now return 0 if size required but not provided or invalid
            return 0.0
        else:
            return item["price"]
    return 0.0
