import pandas as pd
from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.models.traffic import TrafficData
from app.models.simulation import Simulation

from app.ml.simulation_engine import TrafficSimulationEngine


class SimulationService:

    def __init__(self):

        self.engine = TrafficSimulationEngine()

    # =====================================================
    # Load Traffic Data
    # =====================================================

    def load_dataset(
        self,
        db: Session,
        route_id: str,
    ):

        traffic = (
            db.query(TrafficData)
            .filter(TrafficData.route_id == route_id)
            .order_by(TrafficData.timestamp.desc())
            .first()
        )

        if not traffic:
            raise HTTPException(
                status_code=404,
                detail="Traffic data not found."
            )

        return {

            "traffic_id": traffic.id,

            "route_id": traffic.route_id,

            "vehicle_count": traffic.vehicle_count,

            "average_speed": traffic.average_speed,

            "travel_time": max(
                10,
                round(100 / max(traffic.average_speed, 1), 2)
            ),

            "delay_minutes": 5,

            "congestion_level": traffic.congestion_level,

            "traffic_change": 0,
        }

    # =====================================================
    # Run Simulation
    # =====================================================

    def run_simulation(
        self,
        db: Session,
        route_id: str,
        scenario: str,
        parameters: dict,
    ):

        traffic = self.load_dataset(
            db,
            route_id,
        )

        result = self.engine.simulate(
            traffic,
            scenario,
            parameters,
        )

        return result

    # =====================================================
    # Save Simulation
    # =====================================================

    def save_simulation(
        self,
        db: Session,
        route_id: str,
        scenario: str,
        parameters: dict,
    ):

        result = self.run_simulation(
            db,
            route_id,
            scenario,
            parameters,
        )

        simulation = Simulation(

            route_id=route_id,

            scenario=scenario,

            estimated_congestion=result[
                "estimated_congestion"
            ],

            estimated_delay_minutes=result[
                "estimated_delay_minutes"
            ],

            estimated_travel_time=result[
                "estimated_travel_time"
            ],

            predicted_average_speed=result[
                "predicted_average_speed"
            ],

            traffic_volume_change=result[
                "traffic_volume_change"
            ],

            recommendation=result[
                "recommendation"
            ],

            status="Completed",
        )

        db.add(simulation)

        db.commit()

        db.refresh(simulation)

        return simulation

    # =====================================================
    # Compare Scenarios
    # =====================================================

    def compare_scenarios(
        self,
        db: Session,
        route_id: str,
        scenarios: list,
    ):

        results = []

        for scenario in scenarios:

            result = self.run_simulation(
                db=db,
                route_id=route_id,
                scenario=scenario,
                parameters={},
            )

            results.append(result)

        return results

    # =====================================================
    # Simulation History
    # =====================================================

    def history(
        self,
        db: Session,
    ):

        return (
            db.query(Simulation)
            .order_by(
                Simulation.created_at.desc()
            )
            .all()
        )