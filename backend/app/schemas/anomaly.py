from datetime import datetime
from typing import Optional

from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
)


# ==========================================================
# Anomaly Detection Request
# ==========================================================

class AnomalyDetectionRequest(BaseModel):
    route_id: Optional[str] = None

    start_date: Optional[datetime] = None

    end_date: Optional[datetime] = None

    detection_method: str = Field(
        default="Isolation Forest",
        description="Isolation Forest | Z-Score | Statistical Threshold"
    )


# ==========================================================
# Anomaly Record
# ==========================================================

class AnomalyRecord(BaseModel):
    anomaly_id: int

    traffic_id: int

    route_id: str

    location: str

    anomaly_type: str

    severity: str

    anomaly_score: float

    detection_method: str

    description: Optional[str] = None

    detected_at: datetime


# ==========================================================
# Anomaly Detection Response
# ==========================================================

class AnomalyDetectionResponse(BaseModel):
    total_anomalies: int

    anomalies: list[AnomalyRecord]

    model_config = ConfigDict(
        from_attributes=True
    )


# ==========================================================
# Anomaly Summary
# ==========================================================

class AnomalySummary(BaseModel):
    total_anomalies: int

    traffic_spikes: int

    low_traffic: int

    sensor_failures: int

    event_surges: int

    abnormal_speed: int


# ==========================================================
# Severity Summary
# ==========================================================

class SeveritySummary(BaseModel):
    low: int

    medium: int

    high: int

    critical: int


# ==========================================================
# Historical Anomalies
# ==========================================================

class AnomalyHistoryResponse(BaseModel):
    route_id: str

    total_records: int

    anomalies: list[AnomalyRecord]

    severity_summary: SeveritySummary


# ==========================================================
# Generic Message
# ==========================================================

class MessageResponse(BaseModel):
    message: str