from datetime import datetime
from typing import Optional

from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
)


# ==========================================================
# Congestion Prediction Request
# ==========================================================

class CongestionPredictionRequest(BaseModel):
    route_id: Optional[str] = None

    prediction_date: Optional[datetime] = None


# ==========================================================
# Congestion Prediction Response
# ==========================================================

class CongestionPredictionResponse(BaseModel):
    route_id: str

    location: str

    prediction_time: datetime

    congestion_level: float

    congestion_status: str

    predicted_vehicle_count: int

    predicted_average_speed: float

    risk_score: float

    model_config = ConfigDict(
        from_attributes=True
    )


# ==========================================================
# High Risk Route
# ==========================================================

class HighRiskRoute(BaseModel):
    route_id: str

    location: str

    congestion_level: float

    risk_level: str

    expected_delay_minutes: float


# ==========================================================
# Peak Traffic Period
# ==========================================================

class PeakTrafficPeriod(BaseModel):
    route_id: str

    start_time: datetime

    end_time: datetime

    predicted_vehicle_count: int

    congestion_level: float


# ==========================================================
# Congestion Alert
# ==========================================================

class CongestionAlert(BaseModel):
    alert_id: str

    route_id: str

    location: str

    severity: str

    alert_message: str

    generated_at: datetime


# ==========================================================
# Dashboard Summary
# ==========================================================

class CongestionSummary(BaseModel):
    total_routes: int

    low_congestion: int

    medium_congestion: int

    high_congestion: int

    critical_congestion: int


# ==========================================================
# Generic Message
# ==========================================================

class MessageResponse(BaseModel):
    message: str