import requests
from langchain_core.tools import tool

BASE_URL = "https://69de4cf0410caa3d47bafa1d.mockapi.io/api/vo/user"
def get_user(user_id):
    try:
        res = requests.get(BASE_URL)
        data = res.json()

        if isinstance(data, list):
            for user in data:
                if str(user["id"]) == str(user_id):
                    return user

        elif isinstance(data, dict):
            if str(data["id"]) == str(user_id):
                return data

    except Exception as e:
        print("API Error:", e)

    return None


@tool
def check_billing(user_id: str):
    """Check user billing information"""
    user = get_user(user_id)
    if not user:
        return "User not found ❌"

    billing = user.get("billing", {})
    return f"Amount: {billing.get('amount')} PKR | Status: {billing.get('status')}"


@tool
def refund(user_id: str):
    """Process refund for user"""
    user = get_user(user_id)
    if not user:
        return "User not found ❌"

    if user["billing"]["status"] == "paid":
        user["billing"]["status"] = "refunded"
        res = requests.put(f"{BASE_URL}/{user_id}", json=user)
        return f"Refund done ✅ ({res.status_code})"

    return "No payment to refund ❌"