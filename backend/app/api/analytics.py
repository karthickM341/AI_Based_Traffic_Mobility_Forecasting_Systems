from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.dependencies import get_current_active_user

from app.models.user import User

from app.services.analytics_service import AnalyticsService


router = APIRouter(
    tags=["Analytics Dashboard"]
)

analytics_service = AnalyticsService()


# ==========================================================
# Dashboard Overview
# ==========================================================

@router.get(
    "/dashboard",
    status_code=status.HTTP_200_OK,
)
def dashboard(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):
    """
    Complete dashboard analytics.
    """

    return analytics_service.dashboard(db)


# ==========================================================
# Dashboard Summary
# ==========================================================

@router.get(
    "/summary",
    status_code=status.HTTP_200_OK,
)
def summary(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):
    """
    Dashboard KPI summary.
    """

    return analytics_service.dashboard_summary(db)


# ==========================================================
# Traffic Trends
# ==========================================================

@router.get(
    "/traffic-trends",
    status_code=status.HTTP_200_OK,
)
def traffic_trends(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):
    """
    Historical traffic trends.
    """

    return analytics_service.traffic_trends(db)


# ==========================================================
# Route Comparison
# ==========================================================

@router.get(
    "/route-comparison",
    status_code=status.HTTP_200_OK,
)
def route_comparison(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):
    """
    Compare all traffic routes.
    """

    return analytics_service.route_comparison(db)