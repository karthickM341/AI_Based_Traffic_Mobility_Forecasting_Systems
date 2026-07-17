from datetime import datetime

from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.dependencies import get_current_active_user

from app.models.user import User
from app.models.report import Report
from app.services.analytics_service import AnalyticsService
from app.services.forecasting_service import ForecastingService
from app.services.anomaly_service import AnomalyService


router = APIRouter(
    tags=["Reports"]
)

analytics_service = AnalyticsService()
forecast_service = ForecastingService()
anomaly_service = AnomalyService()


# ==========================================================
# Dashboard Report
# ==========================================================

@router.get(
    "/dashboard",
    status_code=status.HTTP_200_OK,
)
def dashboard_report(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):
    """
    Dashboard report for analytics.
    """

    return {
        "generated_at": datetime.utcnow(),
        "dashboard": analytics_service.dashboard(db),
    }


# ==========================================================
# Forecast Report
# ==========================================================

@router.get(
    "/forecast",
    status_code=status.HTTP_200_OK,
)
def forecast_report(
    model_name: str = "prophet",
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):
    """
    Traffic forecasting report.
    """

    forecast = forecast_service.forecast(
        db=db,
        model_name=model_name,
        forecast_type="daily",
    )

    return {
        "generated_at": datetime.utcnow(),
        "model": model_name,
        "forecast": forecast,
    }


# ==========================================================
# Anomaly Report
# ==========================================================

@router.get(
    "/anomaly",
    status_code=status.HTTP_200_OK,
)
def anomaly_report(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):
    """
    Traffic anomaly report.
    """

    return {
        "generated_at": datetime.utcnow(),
        "summary": anomaly_service.summary(db),
        "history": anomaly_service.history(db),
    }

@router.get("/history")
def report_history(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):
    return db.query(Report).all()