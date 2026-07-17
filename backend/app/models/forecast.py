from sqlalchemy import (
    Column,
    Integer,
    String,
    Float,
    DateTime,
    ForeignKey,
)
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.core.database import Base


class Forecast(Base):
    """
    Forecast Model
    Stores AI-generated traffic forecasts.
    """

    __tablename__ = "forecasts"

    # ==========================================================
    # Primary Key
    # ==========================================================
    id = Column(Integer, primary_key=True, index=True)

    # ==========================================================
    # Reference to Traffic Route
    # ==========================================================
    traffic_id = Column(
        Integer,
        ForeignKey("traffic_data.id"),
        nullable=False
    )

    # ==========================================================
    # Forecast Information
    # ==========================================================
    forecast_type = Column(
        String(30),
        nullable=False
    )
    # hourly
    # daily
    # route
    # peak_hour

    prediction_time = Column(
        DateTime,
        nullable=False,
        index=True
    )

    predicted_vehicle_count = Column(
        Integer,
        nullable=False
    )

    predicted_average_speed = Column(
        Float,
        nullable=False
    )

    predicted_congestion_level = Column(
        Float,
        nullable=False
    )

    confidence_score = Column(
        Float,
        nullable=True
    )

    # ==========================================================
    # Model Information
    # ==========================================================
    model_used = Column(
        String(50),
        nullable=False
    )
    # Prophet
    # ARIMA
    # LSTM
    # Regression

    # ==========================================================
    # Forecast Status
    # ==========================================================
    status = Column(
        String(20),
        default="completed"
    )
    # pending
    # training
    # completed
    # failed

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
    # Relationships
    # ==========================================================
    traffic = relationship(
        "TrafficData",
        backref="forecasts"
    )

    # ==========================================================
    # String Representation
    # ==========================================================
    def __repr__(self):
        return (
            f"<Forecast("
            f"id={self.id}, "
            f"type='{self.forecast_type}', "
            f"model='{self.model_used}')>"
        )