from fastapi import (
    APIRouter,
    Depends,
    status,
)
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.dependencies import get_current_active_user
from app.models.user import User
from app.schemas.auth import (
    UserRegister,
    UserLogin,
    UserResponse,
    Token,
    ChangePassword,
    MessageResponse,
)
from app.services.auth_service import AuthService


router = APIRouter()


# ==========================================================
# Register User
# ==========================================================

@router.post(
    "/register",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Register a new user",
)
def register(
    user: UserRegister,
    db: Session = Depends(get_db),
):
    """
    Register a new user.

    Roles created by default:
    - Analyst

    Returns:
    - User information
    """

    return AuthService.register_user(db, user)


# ==========================================================
# Login User
# ==========================================================

@router.post(
    "/login",
    response_model=Token,
    summary="User Login",
)
def login(
    credentials: UserLogin,
    db: Session = Depends(get_db),
):
    """
    Authenticate user.

    Returns:

    - JWT Access Token
    """

    return AuthService.login_user(
        db,
        credentials,
    )


# ==========================================================
# Current User Profile
# ==========================================================

@router.get(
    "/profile",
    response_model=UserResponse,
    summary="Current User Profile",
)
def profile(
    current_user: User = Depends(
        get_current_active_user
    ),
):
    """
    Returns authenticated user's profile.
    """

    return current_user


# ==========================================================
# Change Password
# ==========================================================

@router.put(
    "/change-password",
    response_model=MessageResponse,
    summary="Change Password",
)
def change_password(
    password_data: ChangePassword,
    db: Session = Depends(get_db),
    current_user: User = Depends(
        get_current_active_user
    ),
):
    """
    Change current user's password.
    """

    return AuthService.change_password(
        db,
        current_user,
        password_data,
    )