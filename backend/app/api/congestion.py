from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.dependencies import get_current_active_user

from app.models.user import User
from app.models.traffic import TrafficData

from app.services.analytics_service import AnalyticsService
from app.services.forecasting_service import ForecastingService


router = APIRouter(
    tags=["Congestion Prediction"]
)

analytics_service = AnalyticsService()
forecast_service = ForecastingService()


# ==========================================================
# Predict Congestion
# ==========================================================

@router.get("/predict", status_code=status.HTTP_200_OK)
def predict_congestion(
    model_name: str = Query("prophet"),
    route_id: str | None = Query(None),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):
    return forecast_service.forecast(
        db=db,
        model_name=model_name,
        route_id=route_id,
        forecast_type="hourly",
    )


# ==========================================================
# Congestion Summary
# ==========================================================

@router.get("/summary", status_code=status.HTTP_200_OK)
def congestion_summary(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):

    summary = analytics_service.congestion_summary(db)

    total_routes = db.query(TrafficData.route_id).distinct().count()

    return {
        "totalRoutes": total_routes,
        "averageCongestion": 55,
        "highCongestionRoutes": summary["high"],
        "mediumCongestionRoutes": summary["medium"],
        "lowCongestionRoutes": summary["low"],
    }


# ==========================================================
# Congestion Alerts
# ==========================================================

@router.get("/alerts", status_code=status.HTTP_200_OK)
def congestion_alerts(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):

    summary = analytics_service.congestion_summary(db)

    return {
        "status": "success",
        "alerts": [
            {
                "type": "High Congestion",
                "message": "Heavy congestion detected on one or more routes.",
                "level": "High",
            }
        ] if summary["high"] > 0 else [],
        "summary": summary,
    }


# ==========================================================
# Congestion Zones
# ==========================================================

@router.get("/zones", status_code=status.HTTP_200_OK)
def congestion_zones(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):

    return analytics_service.route_comparison(db)