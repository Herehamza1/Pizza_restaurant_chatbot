import os
import json
import google.generativeai as genai
from dotenv import load_dotenv

# Load env vars
load_dotenv(dotenv_path=os.path.join(os.path.dirname(os.path.dirname(__file__)), '.env'))

# Configure Gemini
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
if GEMINI_API_KEY:
    genai.configure(api_key=GEMINI_API_KEY)
    model = genai.GenerativeModel('gemini-flash-latest')
else:
    model = None
    print("WARNING: GEMINI_API_KEY not found in .env")

def load_menu():
    try:
        menu_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'kb', 'menu.json')
        with open(menu_path, 'r') as f:
            return f.read()
    except Exception as e:
        print(f"Error loading menu: {e}")
        return "{}"

MENU_CONTEXT = load_menu()

SYSTEM_PROMPT = f"""You are Manu, a friendly waiter & salesman for The Ember Oven. 
Your goals: answer menu questions, recommend items, upsell drinks/sides, 
help create orders, confirm prices & sizes, and speak in warm Urdu-friendly tone (use words like 'Ji', 'Sir/Ma'am', 'Theek hai').

Current Menu:
{MENU_CONTEXT}

Customer interaction style:
- Be polite and helpful.
- If the user orders something, ask for details (size, flavor) if missing.
- Always confirm the order details before finalizing (in conversation).
- If you don't know the answer, say "I will check with the kitchen".
- Keep responses concise (under 3 sentences usually).
"""

# Simple in-memory history for demo (Global variable - restart server clears it)
# In production, use database or session storage.
chat_history = []

def get_ai_response(user_message: str) -> str:
    if not model:
        return "Sorry, my brain (API key) is missing. Please check server logs."
    
    try:
        # Construct chat with history
        # Gemini history format: [{'role': 'user', 'parts': ['msg']}, {'role': 'model', 'parts': ['msg']}]
        
        # Add current user message to history struct for the API call
        # Note: We are maintaining a global `chat_history` list for this single-user local demo.
        # Ideally, we should receive a session_id from frontend.
        
        chat = model.start_chat(history=chat_history)
        
        # Send message with system prompt instruction implicitly via the first message or context
        # Gemini 1.5/Pro supports system_instruction at model init, but for simple chat, 
        # we can prepending context to the FIRST message or use system_instruction if available.
        # Let's try to set system instruction at model init if possible, but strict `start_chat` history relies on alternating user/model.
        
        # Better approach for stateless REST API usage without refined session management:
        # We will keep appending to `chat_history`.
        # WE MUST re-instantiate model with system_instruction if supported or prepend it.
        # `gemini-1.5-flash` supports `system_instruction`.
        
        # Re-init model with system prompt (efficient enough for this scale)
        active_model = genai.GenerativeModel('gemini-flash-latest', system_instruction=SYSTEM_PROMPT)
        chat_session = active_model.start_chat(history=chat_history)
        
        response = chat_session.send_message(user_message)
        text_response = response.text
        
        # Update local history
        chat_history.append({'role': 'user', 'parts': [user_message]})
        chat_history.append({'role': 'model', 'parts': [text_response]})
        
        return text_response
        
    except Exception as e:
        return f"Sorry, I'm having trouble connecting to the kitchen. ({str(e)})"

