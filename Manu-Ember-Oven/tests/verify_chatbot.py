
import sys
import os

# Add project root to path so we can import backend
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from backend.chat_service import get_ai_response

def test_chat():
    print("Testing Chatbot...")
    response = get_ai_response("Hi, I want to order a pizza.")
    print(f"Response: {response}")

if __name__ == "__main__":
    test_chat()
