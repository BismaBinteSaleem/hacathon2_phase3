# backend/src/auth/config.py
import os
from datetime import timedelta
from dotenv import load_dotenv

load_dotenv() # Load from .env file

class AuthConfig:
    SECRET_KEY: str = os.getenv("BETTER_AUTH_SECRET", "super-secret-key") # Use a strong, random key in production
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    REFRESH_TOKEN_EXPIRE_MINUTES: int = 60 * 24 * 7 # 7 days
    AUTH_COOKIE_NAME: str = "better_auth_token"
    # Placeholder for user management (will be implemented in auth_routes)
