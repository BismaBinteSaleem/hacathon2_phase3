# backend/src/auth/routes.py
from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.responses import JSONResponse
from better_auth import Auth, AuthUser, AuthProvider, AuthConfig as BAAuthConfig
from better_auth.errors import AuthError, AuthUserNotFound, AuthCredentialsError
from sqlmodel import Session, select
from typing import Optional
from uuid import UUID

from backend.src.database import get_session
from backend.src.models.user import User, UserBase # Use UserBase for registration input
from backend.src.auth.config import AuthConfig as CustomAuthConfig # Our custom config
from backend.src.utils.auth_password import hash_password, verify_password

# Override default Better Auth config if needed (or just use our custom config)
class MyBAAuthConfig(BAAuthConfig):
    SECRET_KEY = CustomAuthConfig.SECRET_KEY
    ALGORITHM = CustomAuthConfig.ALGORITHM
    ACCESS_TOKEN_EXPIRE_MINUTES = CustomAuthConfig.ACCESS_TOKEN_EXPIRE_MINUTES
    REFRESH_TOKEN_EXPIRE_MINUTES = CustomAuthConfig.REFRESH_TOKEN_EXPIRE_MINUTES
    AUTH_COOKIE_NAME = CustomAuthConfig.AUTH_COOKIE_NAME

router = APIRouter(prefix="/auth", tags=["Auth"])

# Implement the AuthProvider interface for Better Auth to interact with our User model
class DatabaseAuthProvider(AuthProvider):
    def __init__(self, session: Session):
        self.session = session

    async def get_user_by_id(self, user_id: UUID) -> Optional[AuthUser]:
        user = self.session.get(User, user_id)
        if user:
            return AuthUser(id=user.id, email=user.email, username=user.username)
        return None

    async def get_user_by_username(self, username: str) -> Optional[AuthUser]:
        user = self.session.exec(select(User).where(User.username == username)).first()
        if user:
            return AuthUser(id=user.id, email=user.email, username=user.username)
        return None

    async def get_user_by_email(self, email: str) -> Optional[AuthUser]:
        user = self.session.exec(select(User).where(User.email == email)).first()
        if user:
            return AuthUser(id=user.id, email=user.email, username=user.username)
        return None

    async def verify_password(self, user: AuthUser, password: str) -> bool:
        db_user = self.session.get(User, user.id)
        if db_user:
            return verify_password(password, db_user.hashed_password)
        return False

# Initialize Better Auth
auth = Auth(provider=DatabaseAuthProvider, config=MyBAAuthConfig())

# Dependency to get the current authenticated user
get_current_active_user = auth.get_current_user

# --- Authentication Endpoints ---

@router.post("/register", summary="Register a new user")
async def register_user(
    user_data: UserBase,
    session: Session = Depends(get_session)
):
    try:
        # Check if username or email already exists
        existing_user = session.exec(
            select(User).where((User.username == user_data.username) | (User.email == user_data.email))
        ).first()
        if existing_user:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Username or email already registered"
            )

        hashed_password = hash_password(user_data.hashed_password) # Use hashed_password field for raw password input
        new_user = User(
            username=user_data.username,
            email=user_data.email,
            hashed_password=hashed_password
        )
        session.add(new_user)
        session.commit()
        session.refresh(new_user)

        return {"message": "User registered successfully", "user_id": new_user.id}
    except HTTPException as e:
        raise e
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Registration failed: {e}"
        )

@router.post("/login", summary="Login user and get access token")
async def login_user(
    response: JSONResponse, # To set httpOnly cookie
    username: str, # Assuming login by username for now
    password: str,
    session: Session = Depends(get_session)
):
    try:
        provider = DatabaseAuthProvider(session)
        auth_response = await auth.authenticate(
            username=username, password=password, response=response, provider=provider
        )
        return auth_response
    except AuthUserNotFound:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password"
        )
    except AuthCredentialsError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password"
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Login failed: {e}"
        )

@router.post("/logout", summary="Logout user and clear session")
async def logout_user(response: JSONResponse):
    try:
        auth.logout(response)
        return {"message": "Logged out successfully"}
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Logout failed: {e}"
        )

@router.get("/me", summary="Get current authenticated user information")
async def read_current_user(current_user: AuthUser = Depends(get_current_active_user)):
    return current_user
