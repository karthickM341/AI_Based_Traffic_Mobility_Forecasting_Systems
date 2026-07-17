from pydantic import BaseModel, EmailStr, Field, ConfigDict
from datetime import datetime
from typing import Optional


# ==========================================================
# User Registration
# ==========================================================

class UserRegister(BaseModel):
    full_name: str = Field(..., min_length=3, max_length=100)
    email: EmailStr
    password: str = Field(..., min_length=8)


# ==========================================================
# User Login
# ==========================================================

class UserLogin(BaseModel):
    email: EmailStr
    password: str


# ==========================================================
# User Response
# ==========================================================

class UserResponse(BaseModel):
    id: int
    full_name: str
    email: EmailStr
    role: str
    is_active: bool
    is_verified: bool
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


# ==========================================================
# JWT Token Response
# ==========================================================

class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"


# ==========================================================
# Token Payload
# ==========================================================

class TokenPayload(BaseModel):
    sub: Optional[str] = None
    exp: Optional[int] = None


# ==========================================================
# Change Password
# ==========================================================

class ChangePassword(BaseModel):
    current_password: str
    new_password: str = Field(..., min_length=8)


# ==========================================================
# Update Profile
# ==========================================================

class UpdateProfile(BaseModel):
    full_name: Optional[str] = Field(None, min_length=3, max_length=100)


# ==========================================================
# Generic API Message
# ==========================================================

class MessageResponse(BaseModel):
    message: str