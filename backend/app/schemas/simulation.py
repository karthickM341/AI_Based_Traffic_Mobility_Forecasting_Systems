from datetime import datetime
from typing import Optional

from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
)


# ==========================================================
# Simulation Request
# ==========================================================

class SimulationRequest(BaseModel):
    route_id: str = Field(..., max_length=50)

    scenario: str = Field(
        ...,
        description="road_closure | heavy_rain | festival | accident | increased_vehicle_load"
    )

    simulation_time: datetime

    vehicle_increase_percentage: Optional[float] = 0.0

    rainfall_mm: Optional[float] = 0.0

    closed_lanes: Optional[int] = 0

    event_name: Optional[str] = None


# ==========================================================
# Simulation Result
# ==========================================================

class SimulationResult(BaseModel):
    estimated_congestion: float

    estimated_delay_minutes: float

    estimated_travel_time: float

    predicted_average_speed: float

    traffic_volume_change: float

    recommendation: str


# ==========================================================
# Simulation Response
# ==========================================================

class SimulationResponse(BaseModel):
    simulation_id: int

    route_id: str

    scenario: str

    status: str

    generated_at: datetime

    result: SimulationResult

    model_config = ConfigDict(
        from_attributes=True
    )


# ==========================================================
# Scenario Comparison
# ==========================================================

class ScenarioComparison(BaseModel):
    scenario: str

    estimated_delay_minutes: float

    estimated_congestion: float

    estimated_travel_time: float

    recommendation: str


# ==========================================================
# Scenario Comparison Response
# ==========================================================

class ScenarioComparisonResponse(BaseModel):
    route_id: str

    compared_at: datetime

    scenarios: list[ScenarioComparison]


# ==========================================================
# Simulation History
# ==========================================================

class SimulationHistory(BaseModel):
    simulation_id: int

    route_id: str

    scenario: str

    simulation_time: datetime

    status: str


# ==========================================================
# Generic Message
# ==========================================================

class MessageResponse(BaseModel):
    message: str