from datetime import datetime
from typing import Optional

from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
)


# ==========================================================
# Model Training Request
# ==========================================================

class ModelTrainingRequest(BaseModel):
    model_name: str = Field(
        ...,
        description="Prophet, ARIMA, LSTM, Regression"
    )

    forecast_type: str = Field(
        ...,
        description="hourly, daily, route, peak_hour"
    )

    route_id: Optional[str] = None

    retrain: bool = False


# ==========================================================
# Training Status
# ==========================================================

class TrainingStatusResponse(BaseModel):
    job_id: str

    model_name: str

    status: str

    started_at: datetime

    completed_at: Optional[datetime] = None

    message: str


# ==========================================================
# Forecast Request
# ==========================================================

class ForecastRequest(BaseModel):
    route_id: Optional[str] = None

    forecast_type: str = Field(
        default="hourly"
    )

    prediction_hours: int = Field(
        default=24,
        ge=1,
        le=168
    )

    prediction_days: int = Field(
        default=7,
        ge=1,
        le=30
    )


# ==========================================================
# Forecast Result
# ==========================================================

class ForecastResult(BaseModel):
    prediction_time: datetime

    predicted_vehicle_count: int

    predicted_average_speed: float

    predicted_congestion_level: float

    confidence_score: Optional[float] = None


# ==========================================================
# Forecast Response
# ==========================================================

class ForecastResponse(BaseModel):
    id: int

    traffic_id: int

    forecast_type: str

    model_used: str

    status: str

    predictions: list[ForecastResult]

    created_at: datetime

    model_config = ConfigDict(
        from_attributes=True
    )


# ==========================================================
# Forecast Accuracy
# ==========================================================

class ForecastAccuracy(BaseModel):
    model_name: str

    mae: float

    mse: float

    rmse: float

    mape: float

    accuracy: float


# ==========================================================
# Peak Hour Forecast
# ==========================================================

class PeakHourForecast(BaseModel):
    route_id: str

    peak_start: datetime

    peak_end: datetime

    predicted_vehicle_count: int

    predicted_congestion_level: float


# ==========================================================
# Generic Message
# ==========================================================

class MessageResponse(BaseModel):
    message: str