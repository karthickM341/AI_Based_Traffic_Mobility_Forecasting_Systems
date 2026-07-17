from sqlalchemy import (
    Column,
    Integer,
    String,
    Float,
    DateTime,
    ForeignKey,
    Text,
)
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.core.database import Base


class Anomaly(Base):
    """
    Stores detected traffic anomalies.
    """

    __tablename__ = "anomalies"

    # ==========================================================
    # Primary Key
    # ==========================================================
    id = Column(Integer, primary_key=True, index=True)

    # ==========================================================
    # Related Traffic Record
    # ==========================================================
    traffic_id = Column(
        Integer,
        ForeignKey("traffic_data.id"),
        nullable=False,
        index=True,
    )

    # ==========================================================
    # Anomaly Information
    # ==========================================================
    anomaly_type = Column(
        String(50),
        nullable=False,
    )
    # traffic_spike
    # low_traffic
    # sensor_failure
    # event_surge
    # abnormal_speed

    severity = Column(
        String(20),
        nullable=False,
        default="Medium",
    )
    # Low
    # Medium
    # High
    # Critical

    anomaly_score = Column(
        Float,
        nullable=True,
    )

    detection_method = Column(
        String(50),
        nullable=False,
    )
    # Isolation Forest
    # Z-Score
    # Statistical Threshold

    description = Column(
        Text,
        nullable=True,
    )

    detected_at = Column(
        DateTime,
        nullable=False,
    )

    status = Column(
        String(20),
        default="Open",
    )
    # Open
    # Investigating
    # Resolved

    # ==========================================================
    # Audit Fields
    # ==========================================================
    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
    )

    updated_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
    )

    # ==========================================================
    # Relationships
    # ==========================================================
    traffic = relationship(
        "TrafficData",
        backref="anomalies",
    )

    # ==========================================================
    # String Representation
    # ==========================================================
    def __repr__(self):
        return (
            f"<Anomaly("
            f"id={self.id}, "
            f"type='{self.anomaly_type}', "
            f"severity='{self.severity}')>"
        )