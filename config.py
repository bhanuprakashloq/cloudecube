import os

API_KEY = os.environ.get("API_KEY", "")
DATABASE_PASSWORD = os.environ.get("DATABASE_PASSWORD", "")
SECRET_KEY = os.environ.get("SECRET_KEY", os.urandom(32).hex())

DEBUG = False

ALLOWED_HOSTS = ["localhost", "127.0.0.1"]

SECURE_SSL_REDIRECT = True
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True