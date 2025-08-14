import os

class Config:
    # Generate a secure random key or set from environment
    SECRET_KEY = os.environ.get("SECRET_KEY") or os.urandom(24)
