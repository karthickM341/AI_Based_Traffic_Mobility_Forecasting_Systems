from datetime import datetime
from typing import Optional

from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
)


# ==========================================================
# Optimization Request
# ==========================================================

class OptimizationRequest(BaseModel):
    route_id: str = Field(..., max_length=50)

    source: str = Field(..., max_length=100)

    destination: str = Field(..., max_length=100)

    travel_time: datetime

    vehicle_type: Optional[str] = "Car"

    priority: Optional[str] = "Fastest"
    # Fastest
    # Shortest
    # Least Congested


# ==========================================================
# Alternative Route
# ==========================================================

class AlternativeRoute(BaseModel):
    route_id: str

    route_name: str

    estimated_distance_km: float

    estimated_travel_time_min: float

    congestion_level: float

    average_speed: float

    recommendation_score: float


# ==========================================================
# Best Travel Time
# ==========================================================

class BestTravelTime(BaseModel):
    recommended_departure: datetime

    estimated_time_saved_min: float

    congestion_level: float


# ==========================================================
# Load Balancing Recommendation
# ==========================================================

class LoadBalancingRecommendation(BaseModel):
    current_route: str

    suggested_route: str

    expected_congestion_reduction: float

    expected_delay_reduction: float


# ==========================================================
# AI Recommendation
# ==========================================================

class AIRecommendation(BaseModel):
    recommendation: str

    expected_travel_time_min: float

    estimated_time_saved_min: float

    confidence_score: float


# ==========================================================
# Optimization Response
# ==========================================================

class OptimizationResponse(BaseModel):
    route_id: str

    source: str

    destination: str

    generated_at: datetime

    alternative_routes: list[AlternativeRoute]

    best_travel_time: BestTravelTime

    load_balancing: LoadBalancingRecommendation

    ai_recommendation: AIRecommendation

    model_config = ConfigDict(
        from_attributes=True
    )


# ==========================================================
# Generic Message
# ==========================================================

class MessageResponse(BaseModel):
    message: str