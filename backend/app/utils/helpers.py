import os
from dotenv import load_dotenv

load_dotenv()

# --- Load general environment variables ---
SACCO_PHONE = os.getenv("SACCO_PHONE", "254700123456")  # Default fallback
SACCO_NAME = os.getenv("SACCO_NAME", "Unity SACCO")


def get_sacco_info():
    """Return SACCO information such as phone number and name"""
    return {
        "sacco_name": SACCO_NAME,
        "phone": SACCO_PHONE,
        "description": "We empower members through affordable loans and savings opportunities."
    }


def format_response(success: bool, message: str, data=None):
    """Standard API response format"""
    return {
        "success": success,
        "message": message,
        "data": data or {}
    }
