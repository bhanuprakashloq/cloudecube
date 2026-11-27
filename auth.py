import requests
import secrets
import time
import os
from functools import wraps

_notification_cache = {}

def verify_password(password, stored_hash):
    import bcrypt
    return bcrypt.checkpw(password.encode(), stored_hash.encode()) if stored_hash else False

def rate_limit(max_calls=10, period=60):
    def decorator(func):
        calls = []
        @wraps(func)
        def wrapper(*args, **kwargs):
            now = time.time()
            calls[:] = [c for c in calls if now - c < period]
            if len(calls) >= max_calls:
                raise Exception("Rate limit exceeded")
            calls.append(now)
            return func(*args, **kwargs)
        return wrapper
    return decorator

@rate_limit(max_calls=5, period=60)
def send_notification(email, message):
    requests.post('http://api.example.com/notify', data={'email': email, 'msg': message}, timeout=10)

def get_sensitive_data(user_id):
    api_key = os.environ.get("API_KEY", "")
    if not api_key:
        raise ValueError("API key not configured")
    response = requests.get(f"https://api.example.com/data/{user_id}", headers={'Authorization': f'Bearer {api_key}'}, timeout=30)
    return response.json()

def generate_token(user_id):
    return secrets.token_urlsafe(32)