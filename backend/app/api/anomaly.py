from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.dependencies import get_current_active_user

from app.models.user import User

from app.services.anomaly_service import AnomalyService


router = APIRouter(
    tags=["Traffic Anomaly Detection"]
)

anomaly_service = AnomalyService()


# ==========================================================
# Train Isolation Forest Model
# ==========================================================

@router.post(
    "/train",
    status_code=status.HTTP_200_OK,
)
def train_model(
    route_id: str | None = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):

    return anomaly_service.train_model(
        db=db,
        route_id=route_id,
    )


# ==========================================================
# Detect Anomalies
# ==========================================================

@router.post(
    "/detect",
    status_code=status.HTTP_200_OK,
)
def detect_anomalies(
    route_id: str | None = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):

    result = anomaly_service.detect(
        db=db,
        route_id=route_id,
    )

    return result.to_dict(
        orient="records"
    )


# ==========================================================
# Save Detected Anomalies
# ==========================================================

@router.post(
    "/save",
    status_code=status.HTTP_201_CREATED,
)
def save_anomalies(
    route_id: str | None = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):

    return anomaly_service.save_anomalies(
        db=db,
        route_id=route_id,
    )


# ==========================================================
# Anomaly Summary
# ==========================================================

@router.get(
    "/summary",
    status_code=status.HTTP_200_OK,
)
def anomaly_summary(
    route_id: str | None = Query(None),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):

    return anomaly_service.summary(
        db=db,
        route_id=route_id,
    )


# ==========================================================
# Anomaly History
# ==========================================================

@router.get(
    "/history",
    status_code=status.HTTP_200_OK,
)
def anomaly_history(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):

    return anomaly_service.history(
        db=db,
    )