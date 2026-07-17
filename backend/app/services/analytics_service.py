from sqlalchemy import func
from sqlalchemy.orm import Session

from app.models.traffic import TrafficData
from app.models.forecast import Forecast
from app.models.anomaly import Anomaly


class AnalyticsService:

    # =====================================================
    # Dashboard Summary
    # =====================================================

    def dashboard_summary(
        self,
        db: Session,
    ):

        total_routes = db.query(
            TrafficData.route_id
        ).distinct().count()

        total_records = db.query(
            TrafficData
        ).count()

        total_forecasts = db.query(
            Forecast
        ).count()

        total_anomalies = db.query(
            Anomaly
        ).count()

        average_speed = db.query(
            func.avg(
                TrafficData.average_speed
            )
        ).scalar() or 0

        average_congestion = db.query(
            func.avg(
                TrafficData.congestion_level
            )
        ).scalar() or 0

        return {

            "total_routes": total_routes,

            "total_records": total_records,

            "total_forecasts": total_forecasts,

            "total_anomalies": total_anomalies,

            "average_speed": round(
                average_speed,
                2,
            ),

            "average_congestion": round(
                average_congestion,
                2,
            ),
        }

    # =====================================================
    # Traffic Trends
    # =====================================================

    def traffic_trends(
        self,
        db: Session,
        limit: int = 100,
    ):

        records = (
            db.query(TrafficData)
            .order_by(
                TrafficData.timestamp.desc()
            )
            .limit(limit)
            .all()
        )

        return [

            {

                "timestamp": row.timestamp,

                "route_id": row.route_id,

                "vehicle_count": row.vehicle_count,

                "average_speed": row.average_speed,

                "congestion_level": row.congestion_level,

            }

            for row in records

        ]

    # =====================================================
    # Forecast Accuracy
    # =====================================================

    def forecast_accuracy(
        self,
        db: Session,
    ):

        forecasts = db.query(
            Forecast
        ).all()

        if not forecasts:

            return {
                "accuracy": 0,
                "confidence": 0,
            }

        confidence = sum(
            f.confidence_score
            for f in forecasts
        ) / len(forecasts)

        return {

            "accuracy": round(
                confidence * 100,
                2,
            ),

            "confidence": round(
                confidence,
                2,
            ),
        }

    # =====================================================
    # Route Comparison
    # =====================================================

    def route_comparison(
        self,
        db: Session,
    ):

        routes = (
            db.query(TrafficData)
            .all()
        )

        result = []

        for row in routes:

            result.append({

                "route_id": row.route_id,

                "location": row.location,

                "vehicle_count": row.vehicle_count,

                "average_speed": row.average_speed,

                "congestion_level": row.congestion_level,

            })

        return result

    # =====================================================
    # Congestion Summary
    # =====================================================

    def congestion_summary(
        self,
        db: Session,
    ):

        records = db.query(
            TrafficData
        ).all()

        low = 0
        medium = 0
        high = 0

        for row in records:

            if row.congestion_level < 0.30:
                low += 1

            elif row.congestion_level < 0.70:
                medium += 1

            else:
                high += 1

        return {

            "low": low,

            "medium": medium,

            "high": high,
        }

    # =====================================================
    # Anomaly Summary
    # =====================================================

    def anomaly_summary(
        self,
        db: Session,
    ):

        anomalies = db.query(
            Anomaly
        ).all()

        return {

            "total_anomalies": len(
                anomalies
            ),

            "critical": len(
                [
                    a for a in anomalies
                    if a.severity == "Critical"
                ]
            ),

            "high": len(
                [
                    a for a in anomalies
                    if a.severity == "High"
                ]
            ),

            "medium": len(
                [
                    a for a in anomalies
                    if a.severity == "Medium"
                ]
            ),

            "low": len(
                [
                    a for a in anomalies
                    if a.severity == "Low"
                ]
            ),
        }

    # =====================================================
    # Complete Dashboard
    # =====================================================

    def dashboard(self, db: Session):

        summary = self.dashboard_summary(db)

        return {
            "totalRoutes": summary["total_routes"],
            "totalForecasts": summary["total_forecasts"],
            "totalAnomalies": summary["total_anomalies"],
            "averageCongestion": summary["average_congestion"],

            "trafficTrends": self.traffic_trends(db),
            "forecastAccuracy": self.forecast_accuracy(db),
            "routeComparison": self.route_comparison(db),
            "congestion": self.congestion_summary(db),
            "anomalies": self.anomaly_summary(db),
    }