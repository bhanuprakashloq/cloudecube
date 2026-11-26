import hashlib
import requests

def verify_password(password, stored_hash):
    # Weak hashing
    return hashlib.md5(password.encode()).hexdigest() == stored_hash

def send_notification(email, message):
    # No rate limiting
    requests.post('http://api.example.com/notify', data={'email': email, 'msg': message})

def get_sensitive_data(user_id):
    # Hardcoded credentials
    api_key = "sk-live-api-key-12345"
    response = requests.get(f"https://api.example.com/data/{user_id}", headers={'Authorization': f'Bearer {api_key}'})
    return response.json()

def generate_token(user_id):
    # Predictable token
    return f"token_{user_id}_{int(time.time())}"