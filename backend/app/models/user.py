from sqlalchemy import Column, Integer, String, Boolean, DateTime
from sqlalchemy.sql import func

from app.core.database import Base


class User(Base):
    """
    User Model
    """

    __tablename__ = "users"

    # ==========================================================
    # Primary Key
    # ==========================================================
    id = Column(Integer, primary_key=True, index=True)

    # ==========================================================
    # User Information
    # ==========================================================
    full_name = Column(String(100), nullable=False)

    email = Column(String(150), unique=True, index=True, nullable=False)

    hashed_password = Column(String(255), nullable=False)

    # ==========================================================
    # Role Management
    # ==========================================================
    role = Column(
        String(30),
        default="analyst",
        nullable=False
    )
    # Roles:
    # admin
    # analyst
    # viewer

    # ==========================================================
    # Account Status
    # ==========================================================
    is_active = Column(
        Boolean,
        default=True
    )

    is_verified = Column(
        Boolean,
        default=False
    )

    # ==========================================================
    # Audit Fields
    # ==========================================================
    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )

    updated_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now()
    )

    # ==========================================================
    # String Representation
    # ==========================================================
    def __repr__(self):
        return f"<User(id={self.id}, email='{self.email}', role='{self.role}')>"