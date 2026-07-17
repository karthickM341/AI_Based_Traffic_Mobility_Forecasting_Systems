from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.dependencies import get_current_active_user

from app.models.user import User
from app.services.optimization_service import OptimizationService

router = APIRouter(
    tags=["Mobility Optimization"]
)

optimization_service = OptimizationService()


# ==========================================================
# Alternative Routes
# ==========================================================

@router.get(
    "/routes",
    status_code=status.HTTP_200_OK,
)
def alternative_routes(
    route_id: str | None = Query(None),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):

    return optimization_service.alternative_routes(
        db=db,
        route_id=route_id,
    )


# ==========================================================
# Best Travel Time
# ==========================================================

@router.get(
    "/travel-time",
    status_code=status.HTTP_200_OK,
)
def best_travel_time(
    route_id: str | None = Query(None),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):

    return optimization_service.best_travel_time(
        db=db,
        route_id=route_id,
    )


# ==========================================================
# Route Load Balancing
# ==========================================================

@router.get(
    "/load-balancing",
    status_code=status.HTTP_200_OK,
)
def load_balancing(
    route_id: str | None = Query(None),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):

    return optimization_service.load_balancing(
        db=db,
        route_id=route_id,
    )


# ==========================================================
# AI Recommendation
# ==========================================================

@router.get(
    "/recommendation",
    status_code=status.HTTP_200_OK,
)
def recommendation(
    route_id: str | None = Query(None),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):

    return optimization_service.recommendation(
        db=db,
        route_id=route_id,
    )


# ==========================================================
# Complete Optimization
# ==========================================================

@router.get(
    "/optimize",
    status_code=status.HTTP_200_OK,
)
def optimize(
    route_id: str | None = Query(None),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):

    return optimization_service.optimize(
        db=db,
        route_id=route_id,
    )