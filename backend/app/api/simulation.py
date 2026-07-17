from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.dependencies import get_current_active_user

from app.models.user import User

from app.schemas.simulation import (
    SimulationRequest,
)

from app.services.simulation_service import SimulationService


router = APIRouter(
    tags=["Traffic Simulation"]
)

simulation_service = SimulationService()


# ==========================================================
# Run Simulation
# ==========================================================

@router.post(
    "/run",
    status_code=status.HTTP_200_OK,
)
def run_simulation(
    request: SimulationRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):

    parameters = {
        "vehicle_increase_percentage": request.vehicle_increase_percentage,
        "rainfall_mm": request.rainfall_mm,
        "closed_lanes": request.closed_lanes,
        "event_name": request.event_name,
    }

    return simulation_service.run_simulation(
        db=db,
        route_id=request.route_id,
        scenario=request.scenario,
        parameters=parameters,
    )


# ==========================================================
# Save Simulation Result
# ==========================================================

@router.post(
    "/save",
    status_code=status.HTTP_201_CREATED,
)
def save_simulation(
    request: SimulationRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):

    parameters = {
        "vehicle_increase_percentage": request.vehicle_increase_percentage,
        "rainfall_mm": request.rainfall_mm,
        "closed_lanes": request.closed_lanes,
        "event_name": request.event_name,
    }

    return simulation_service.save_simulation(
        db=db,
        route_id=request.route_id,
        scenario=request.scenario,
        parameters=parameters,
    )


# ==========================================================
# Compare Scenarios
# ==========================================================

@router.post(
    "/compare",
    status_code=status.HTTP_200_OK,
)
def compare_scenarios(
    route_id: str,
    scenarios: list[str],
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):

    return simulation_service.compare_scenarios(
        db=db,
        route_id=route_id,
        scenarios=scenarios,
    )


# ==========================================================
# Simulation History
# ==========================================================

@router.get(
    "/history",
    status_code=status.HTTP_200_OK,
)
def simulation_history(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):

    return simulation_service.history(
        db=db,
    )