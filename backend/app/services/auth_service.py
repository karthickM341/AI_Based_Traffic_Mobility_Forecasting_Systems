from datetime import timedelta

from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.models.user import User
from app.schemas.auth import (
    UserRegister,
    UserLogin,
    ChangePassword,
)
from app.core.security import (
    hash_password,
    verify_password,
    validate_password,
    create_access_token,
)
from app.core.config import settings


class AuthService:

    # ==========================================================
    # Register User
    # ==========================================================

    @staticmethod
    def register_user(
        db: Session,
        user: UserRegister,
    ):

        existing_user = (
            db.query(User)
            .filter(User.email == user.email)
            .first()
        )

        if existing_user:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Email already registered."
            )

        valid, message = validate_password(user.password)

        if not valid:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=message
            )

        new_user = User(
            full_name=user.full_name,
            email=user.email,
            hashed_password=hash_password(user.password),
            role="analyst",
            is_active=True,
            is_verified=True
        )

        db.add(new_user)
        db.commit()
        db.refresh(new_user)

        return new_user

    # ==========================================================
    # Login User
    # ==========================================================

    @staticmethod
    def login_user(
        db: Session,
        credentials: UserLogin,
    ):

        user = (
            db.query(User)
            .filter(User.email == credentials.email)
            .first()
        )

        if not user:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid email or password."
            )

        if not verify_password(
            credentials.password,
            user.hashed_password
        ):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid email or password."
            )

        access_token = create_access_token(
            data={
                "sub": user.email,
                "role": user.role,
            },
            expires_delta=timedelta(
                minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES
            ),
        )

        return {
            "access_token": access_token,
            "token_type": "bearer",
        }

    # ==========================================================
    # Change Password
    # ==========================================================

    @staticmethod
    def change_password(
        db: Session,
        current_user: User,
        password_data: ChangePassword,
    ):

        if not verify_password(
            password_data.current_password,
            current_user.hashed_password,
        ):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Current password is incorrect."
            )

        valid, message = validate_password(
            password_data.new_password
        )

        if not valid:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=message
            )

        current_user.hashed_password = hash_password(
            password_data.new_password
        )

        db.commit()

        return {
            "message": "Password updated successfully."
        }