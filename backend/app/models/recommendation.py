from datetime import datetime

from sqlalchemy import (
    Column,
    Integer,
    String,
    Float,
    DateTime,
    Text,
)

from app.core.database import Base


class Recommendation(Base):
    __tablename__ = "recommendations"

    id = Column(
        Integer,
        primary_key=True,
        index=True,
    )

    route_id = Column(
        String(50),
        nullable=False,
        index=True,
    )

    recommendation_type = Column(
        String(100),
        nullable=False,
    )

    title = Column(
        String(200),
        nullable=False,
    )

    description = Column(
        Text,
        nullable=False,
    )

    estimated_time_saved = Column(
        Float,
        default=0.0,
    )

    congestion_reduction = Column(
        Float,
        default=0.0,
    )

    confidence_score = Column(
        Float,
        default=0.0,
    )

    status = Column(
        String(30),
        default="Active",
    )

    created_at = Column(
        DateTime,
        default=datetime.utcnow,
    )

    updated_at = Column(
        DateTime,
        default=datetime.utcnow,
        onupdate=datetime.utcnow,
    )