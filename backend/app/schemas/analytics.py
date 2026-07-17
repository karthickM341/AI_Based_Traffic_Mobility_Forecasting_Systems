from datetime import datetime
from typing import List

from pydantic import (
    BaseModel,
    ConfigDict,
)


# ==========================================================
# KPI Card
# ==========================================================

class KPICard(BaseModel):
    title: str
    value: float
    unit: str
    trend: str
    percentage_change: float


# ==========================================================
# Traffic Trend
# ==========================================================

class TrafficTrend(BaseModel):
    timestamp: datetime
    vehicle_count: int
    average_speed: float
    congestion_level: float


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
# Route Analytics
# ==========================================================

class RouteAnalytics(BaseModel):
    route_id: str

    location: str

    average_vehicle_count: float

    average_speed: float

    average_congestion: float

    peak_hour: str


# ==========================================================
# Congestion Analytics
# ==========================================================

class CongestionAnalytics(BaseModel):
    low: int

    medium: int

    high: int

    critical: int


# ==========================================================
# Anomaly Analytics
# ==========================================================

class AnomalyAnalytics(BaseModel):
    total_anomalies: int

    traffic_spikes: int

    low_traffic: int

    sensor_failures: int

    event_surges: int


# ==========================================================
# Dashboard Summary
# ==========================================================

class DashboardSummary(BaseModel):
    total_routes: int

    total_records: int

    total_forecasts: int

    total_anomalies: int

    average_congestion: float

    average_speed: float

    forecast_accuracy: float


# ==========================================================
# Dashboard Response
# ==========================================================

class DashboardResponse(BaseModel):
    generated_at: datetime

    kpis: List[KPICard]

    traffic_trends: List[TrafficTrend]

    route_analytics: List[RouteAnalytics]

    congestion: CongestionAnalytics

    anomalies: AnomalyAnalytics

    dashboard_summary: DashboardSummary

    forecast_accuracy: List[ForecastAccuracy]

    model_config = ConfigDict(
        from_attributes=True
    )


# ==========================================================
# Generic Message
# ==========================================================

class MessageResponse(BaseModel):
    message: str