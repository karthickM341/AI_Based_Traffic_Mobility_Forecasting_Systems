from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.dependencies import get_current_active_user

from app.models.user import User

from app.schemas.forecast import (
    ModelTrainingRequest,
    ForecastRequest,
)

from app.services.forecasting_service import ForecastingService


router = APIRouter(
    tags=["Traffic Forecasting"]
)

forecast_service = ForecastingService()


# ==========================================================
# Train Forecasting Model
# ==========================================================

@router.post(
    "/train",
    status_code=status.HTTP_200_OK,
)
def train_model(
    request: ModelTrainingRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):

    return forecast_service.train_model(
        db=db,
        model_name=request.model_name,
        route_id=request.route_id,
    )


# ==========================================================
# Generate Forecast
# ==========================================================

@router.post(
    "/predict",
    status_code=status.HTTP_200_OK,
)
def generate_forecast(
    request: ForecastRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):

    return forecast_service.forecast(
        db=db,
        model_name=request.model_name,
        route_id=request.route_id,
        forecast_type=request.forecast_type,
    )


# ==========================================================
# Next 24 Hours Forecast
# ==========================================================

@router.get(
    "/hourly",
    status_code=status.HTTP_200_OK,
)
def hourly_forecast(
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
# Next 7 Days Forecast
# ==========================================================

@router.get(
    "/daily",
    status_code=status.HTTP_200_OK,
)
def daily_forecast(
    model_name: str = Query("prophet"),
    route_id: str | None = Query(None),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):

    return forecast_service.daily_forecast(
        db=db,
        model_name=model_name,
        route_id=route_id,
    )


# ==========================================================
# Peak Hour Forecast
# ==========================================================

@router.get(
    "/peak-hour",
    status_code=status.HTTP_200_OK,
)
def peak_hour_forecast(
    model_name: str = Query("prophet"),
    route_id: str | None = Query(None),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):

    return forecast_service.peak_hour_forecast(
        db=db,
        model_name=model_name,
        route_id=route_id,
    )


# ==========================================================
# Available Forecasting Models
# ==========================================================

@router.get(
    "/models",
    status_code=status.HTTP_200_OK,
)
def available_models(
    current_user: User = Depends(get_current_active_user),
):

    return {
        "available_models": forecast_service.available_models()
    }