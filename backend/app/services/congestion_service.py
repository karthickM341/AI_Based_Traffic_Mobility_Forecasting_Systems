from sqlalchemy.orm import Session
from fastapi import HTTPException
from sqlalchemy import func

from app.models.traffic import TrafficData
from app.services.forecasting_service import ForecastingService


class CongestionService:

    def __init__(self):
        self.forecasting_service = ForecastingService()

    # =====================================================
    # Predict Congestion
    # =====================================================

    def predict_congestion(
        self,
        db: Session,
        model_name: str = "prophet",
        route_id: str = None,
    ):

        return self.forecasting_service.forecast(
            db=db,
            model_name=model_name,
            route_id=route_id,
            forecast_type="hourly",
        )

    # =====================================================
    # Congestion Alerts
    # =====================================================

    def congestion_alerts(
        self,
        db: Session,
    ):

        routes = db.query(TrafficData).all()

        alerts = []

        for route in routes:

            if route.congestion_level >= 0.80:

                alerts.append({

                    "route_id": route.route_id,

                    "location": route.location,

                    "alert": "High congestion expected.",

                    "level": "High",

                    "congestion_level": route.congestion_level,

                })

            elif route.congestion_level >= 0.60:

                alerts.append({

                    "route_id": route.route_id,

                    "location": route.location,

                    "alert": "Moderate congestion.",

                    "level": "Medium",

                    "congestion_level": route.congestion_level,

                })

        return alerts

    # =====================================================
    # Congestion Summary
    # =====================================================

    def congestion_summary(
        self,
        db: Session,
    ):

        total_routes = db.query(
            TrafficData.route_id
        ).distinct().count()

        avg_congestion = db.query(
            func.avg(
                TrafficData.congestion_level
            )
        ).scalar() or 0

        high = db.query(TrafficData).filter(
            TrafficData.congestion_level >= 0.80
        ).count()

        medium = db.query(TrafficData).filter(
            TrafficData.congestion_level.between(
                0.50,
                0.79,
            )
        ).count()

        low = db.query(TrafficData).filter(
            TrafficData.congestion_level < 0.50
        ).count()

        return {

            "total_routes": total_routes,

            "average_congestion": round(
                avg_congestion,
                2,
            ),

            "high_congestion_routes": high,

            "medium_congestion_routes": medium,

            "low_congestion_routes": low,

        }

    # =====================================================
    # High Congestion Routes
    # =====================================================

    def high_congestion_routes(
        self,
        db: Session,
    ):

        routes = (

            db.query(TrafficData)

            .filter(
                TrafficData.congestion_level >= 0.80
            )

            .all()

        )

        return [

            {

                "route_id": route.route_id,

                "location": route.location,

                "vehicle_count": route.vehicle_count,

                "average_speed": route.average_speed,

                "congestion_level": route.congestion_level,

            }

            for route in routes

        ]