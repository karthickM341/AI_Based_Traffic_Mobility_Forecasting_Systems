import pandas as pd
from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.models.traffic import TrafficData
from app.ml.optimization_engine import MobilityOptimizationEngine


class OptimizationService:

    def __init__(self):
        self.engine = MobilityOptimizationEngine()

    # =====================================================
    # Load Traffic Data
    # =====================================================

    def load_dataset(
        self,
        db: Session,
        route_id: str = None,
    ):

        query = db.query(TrafficData)

        if route_id:
            query = query.filter(
                TrafficData.route_id == route_id
            )

        rows = query.order_by(
            TrafficData.timestamp.desc()
        ).all()

        if not rows:
            raise HTTPException(
                status_code=404,
                detail="Traffic data not found."
            )

        data = []

        for row in rows:

            data.append({

                "route_id": row.route_id,

                "route_name": row.location,

                "vehicle_count": row.vehicle_count,

                "average_speed": row.average_speed,

                "congestion_level": row.congestion_level,

                "estimated_travel_time": max(
                    10,
                    round(100 / max(row.average_speed, 1), 2)
                ),

                "distance": round(
                    max(row.average_speed, 10) * 0.5,
                    2,
                ),

                "prediction_time": row.timestamp,

                "time_saved": 15,

            })

        return pd.DataFrame(data)

    # =====================================================
    # Alternative Routes
    # =====================================================

    def alternative_routes(
        self,
        db: Session,
        route_id: str = None,
    ):

        dataframe = self.load_dataset(
            db,
            route_id,
        )

        routes = dataframe.to_dict(
            orient="records"
        )

        return self.engine.recommend_routes(
            routes
        )

    # =====================================================
    # Best Travel Time
    # =====================================================

    def best_travel_time(
        self,
        db: Session,
        route_id: str = None,
    ):

        dataframe = self.load_dataset(
            db,
            route_id,
        )

        forecast = dataframe.to_dict(
            orient="records"
        )

        return self.engine.best_travel_time(
            forecast
        )

    # =====================================================
    # Load Balancing
    # =====================================================

    def load_balancing(
        self,
        db: Session,
        route_id: str = None,
    ):

        dataframe = self.load_dataset(
            db,
            route_id,
        )

        routes = dataframe.to_dict(
            orient="records"
        )

        return self.engine.load_balancing(
            routes
        )

    # =====================================================
    # AI Recommendation
    # =====================================================

    def recommendation(
        self,
        db: Session,
        route_id: str = None,
    ):

        dataframe = self.load_dataset(
            db,
            route_id,
        )

        routes = dataframe.to_dict(
            orient="records"
        )

        recommended_routes = self.engine.recommend_routes(
            routes
        )

        best_route = recommended_routes[0]

        best_time = self.engine.best_travel_time(
            routes
        )

        return self.engine.ai_recommendation(
            routes,
            best_time,
            best_route,
        )

    # =====================================================
    # Complete Optimization
    # =====================================================

    def optimize(
        self,
        db: Session,
        route_id: str = None,
    ):

        dataframe = self.load_dataset(
            db,
            route_id,
        )

        routes = dataframe.to_dict(
            orient="records"
        )

        return self.engine.optimize(
            routes,
            routes,
        )