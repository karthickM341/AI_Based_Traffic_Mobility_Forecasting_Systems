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


class Simulation(Base):
    """
    Stores traffic simulation results.
    """

    __tablename__ = "simulations"

    # ==========================================================
    # Primary Key
    # ==========================================================
    id = Column(Integer, primary_key=True, index=True)

    # ==========================================================
    # Related Traffic Data
    # ==========================================================
    traffic_id = Column(
        Integer,
        ForeignKey("traffic_data.id"),
        nullable=False,
        index=True,
    )

    # ==========================================================
    # Simulation Scenario
    # ==========================================================
    scenario = Column(
        String(50),
        nullable=False,
    )
    # road_closure
    # heavy_rain
    # festival
    # accident
    # increased_vehicle_load

    route_id = Column(
        String(50),
        nullable=False,
    )

    # ==========================================================
    # Simulation Results
    # ==========================================================
    estimated_congestion = Column(
        Float,
        nullable=False,
    )

    estimated_delay_minutes = Column(
        Float,
        nullable=False,
    )

    estimated_travel_time = Column(
        Float,
        nullable=False,
    )

    traffic_volume_change = Column(
        Float,
        nullable=True,
    )
    # Percentage increase/decrease

    average_speed = Column(
        Float,
        nullable=True,
    )

    recommendation = Column(
        Text,
        nullable=True,
    )

    # ==========================================================
    # Simulation Metadata
    # ==========================================================
    simulation_time = Column(
        DateTime,
        nullable=False,
    )

    status = Column(
        String(20),
        default="Completed",
    )
    # Pending
    # Running
    # Completed
    # Failed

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
        backref="simulations",
    )

    # ==========================================================
    # String Representation
    # ==========================================================
    def __repr__(self):
        return (
            f"<Simulation("
            f"id={self.id}, "
            f"scenario='{self.scenario}', "
            f"route_id='{self.route_id}')>"
        )