from fastapi import (
    APIRouter,
    Depends,
    UploadFile,
    File,
    HTTPException,
    status,
)
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.dependencies import get_current_active_user
from app.models.user import User
from app.models.traffic import TrafficData
from app.schemas.traffic import (
    TrafficResponse,
    DatasetUploadResponse,
    MessageResponse,
)
from app.services.upload_service import UploadService


router = APIRouter()


# ==========================================================
# Upload Traffic Dataset
# ==========================================================

@router.post(
    "/upload",
    response_model=DatasetUploadResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Upload Traffic Dataset",
)
def upload_dataset(
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):
    """
    Upload a CSV or Excel traffic dataset.

    Supported formats

    - CSV
    - XLSX
    - XLS
    """

    return UploadService.upload_dataset(
        file=file,
        db=db,
    )


# ==========================================================
# Get All Traffic Records
# ==========================================================

@router.get(
    "/",
    response_model=list[TrafficResponse],
    summary="Get All Traffic Records",
)
def get_all_traffic(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):

    records = (
        db.query(TrafficData)
        .order_by(TrafficData.timestamp.desc())
        .all()
    )

    return records


# ==========================================================
# Get Traffic Record By ID
# ==========================================================

@router.get(
    "/{traffic_id}",
    response_model=TrafficResponse,
    summary="Get Traffic Record",
)
def get_traffic(
    traffic_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):

    traffic = (
        db.query(TrafficData)
        .filter(TrafficData.id == traffic_id)
        .first()
    )

    if not traffic:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Traffic record not found."
        )

    return traffic


# ==========================================================
# Delete Traffic Record
# ==========================================================

@router.delete(
    "/{traffic_id}",
    response_model=MessageResponse,
    summary="Delete Traffic Record",
)
def delete_traffic(
    traffic_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user),
):

    traffic = (
        db.query(TrafficData)
        .filter(TrafficData.id == traffic_id)
        .first()
    )

    if not traffic:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Traffic record not found."
        )

    db.delete(traffic)

    db.commit()

    return {
        "message": "Traffic record deleted successfully."
    }