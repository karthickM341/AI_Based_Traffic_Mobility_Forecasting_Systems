from datetime import datetime
from typing import Optional

from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
)


# ==========================================================
# Base Traffic Schema
# ==========================================================

class TrafficBase(BaseModel):
    route_id: str = Field(..., max_length=50)
    location: str = Field(..., max_length=100)

    timestamp: datetime

    vehicle_count: int = Field(..., ge=0)

    average_speed: float = Field(..., ge=0)

    congestion_level: float = Field(..., ge=0)

    weather: Optional[str] = None

    remarks: Optional[str] = None


# ==========================================================
# Create Traffic Record
# ==========================================================

class TrafficCreate(TrafficBase):
    pass


# ==========================================================
# Update Traffic Record
# ==========================================================

class TrafficUpdate(BaseModel):
    route_id: Optional[str] = None

    location: Optional[str] = None

    timestamp: Optional[datetime] = None

    vehicle_count: Optional[int] = Field(None, ge=0)

    average_speed: Optional[float] = Field(None, ge=0)

    congestion_level: Optional[float] = Field(None, ge=0)

    weather: Optional[str] = None

    remarks: Optional[str] = None


# ==========================================================
# Traffic Response
# ==========================================================

class TrafficResponse(TrafficBase):
    id: int

    created_at: datetime

    updated_at: datetime

    model_config = ConfigDict(
        from_attributes=True
    )


# ==========================================================
# Dataset Upload Response
# ==========================================================

class DatasetUploadResponse(BaseModel):
    filename: str

    total_records: int

    uploaded_records: int

    skipped_records: int

    message: str


# ==========================================================
# Dataset Summary
# ==========================================================

class DatasetSummary(BaseModel):
    total_routes: int

    total_records: int

    start_date: datetime

    end_date: datetime

    average_vehicle_count: float

    average_speed: float

    average_congestion: float


# ==========================================================
# Traffic Filter
# ==========================================================

class TrafficFilter(BaseModel):
    route_id: Optional[str] = None

    location: Optional[str] = None

    start_date: Optional[datetime] = None

    end_date: Optional[datetime] = None


# ==========================================================
# Generic Message
# ==========================================================

class MessageResponse(BaseModel):
    message: str