from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from jose import JWTError
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.security import verify_access_token
from app.models.user import User


# ==========================================================
# OAuth2 Configuration
# ==========================================================

oauth2_scheme = OAuth2PasswordBearer(
    tokenUrl="/api/auth/login"
)


# ==========================================================
# Get Current User
# ==========================================================

def get_current_user(
    token: str = Depends(oauth2_scheme),
    db: Session = Depends(get_db),
):
    print("TOKEN RECEIVED:", token)

    payload = verify_access_token(token)
    print("PAYLOAD:", payload)

    if payload is None:
        raise HTTPException(
            status_code=401,
            detail="Invalid or expired authentication token."
        )

    email = payload.get("sub")
    print("EMAIL:", email)

    user = db.query(User).filter(User.email == email).first()
    print("USER:", user)

    if user is None:
        raise HTTPException(
            status_code=401,
            detail="User not found."
        )

    return user
# ==========================================================
# Get Active User
# ==========================================================

def get_current_active_user(
    current_user: User = Depends(get_current_user),
):
    """
    Ensures the authenticated user is active.
    """

    if not current_user.is_active:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Inactive user."
        )

    return current_user


# ==========================================================
# Get Admin User
# ==========================================================

def get_admin_user(
    current_user: User = Depends(get_current_active_user),
):
    """
    Restricts access to administrators.
    """

    if current_user.role.lower() != "admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Administrator privileges required."
        )

    return current_user