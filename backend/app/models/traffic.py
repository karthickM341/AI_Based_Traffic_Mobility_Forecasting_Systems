from sqlalchemy import (
    Column,
    Integer,
    String,
    Float,
    DateTime,
    Text
)
from sqlalchemy.sql import func

from app.core.database import Base


class TrafficData(Base):
    """
    Historical Traffic Dataset Model
    """

    __tablename__ = "traffic_data"

    # ==========================================================
    # Primary Key
    # ==========================================================
    id = Column(Integer, primary_key=True, index=True)

    # ==========================================================
    # Traffic Information
    # ==========================================================
    route_id = Column(
        String(50),
        nullable=False,
        index=True
    )

    location = Column(
        String(100),
        nullable=False
    )

    timestamp = Column(
        DateTime,
        nullable=False,
        index=True
    )

    # ==========================================================
    # Traffic Metrics
    # ==========================================================
    vehicle_count = Column(
        Integer,
        nullable=False
    )

    average_speed = Column(
        Float,
        nullable=False
    )

    congestion_level = Column(
        Float,
        nullable=False
    )

    # Optional weather information
    weather = Column(
        String(50),
        nullable=True
    )

    # ==========================================================
    # Additional Information
    # ==========================================================
    remarks = Column(
        Text,
        nullable=True
    )

    # ==========================================================
    # Audit Fields
    # ==========================================================
    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )

    updated_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now()
    )

    # ==========================================================
    # String Representation
    # ==========================================================
    def __repr__(self):
        return (
            f"<TrafficData("
            f"id={self.id}, "
            f"route_id='{self.route_id}', "
            f"location='{self.location}', "
            f"vehicle_count={self.vehicle_count})>"
        )