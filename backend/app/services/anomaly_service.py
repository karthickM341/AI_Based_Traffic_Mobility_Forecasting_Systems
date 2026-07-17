import pandas as pd
from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.models.traffic import TrafficData
from app.models.anomaly import Anomaly

from app.ml.preprocessing import DataPreprocessor
from app.ml.feature_engineering import FeatureEngineering
from app.ml.isolation_forest import IsolationForestDetector


class AnomalyService:

    def __init__(self):

        self.detector = IsolationForestDetector()

    # =====================================================
    # Load Dataset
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
            TrafficData.timestamp
        ).all()

        if not rows:
            raise HTTPException(
                status_code=404,
                detail="Traffic data not found."
            )

        dataframe = pd.DataFrame([
            {
                "id": row.id,
                "route_id": row.route_id,
                "location": row.location,
                "timestamp": row.timestamp,
                "vehicle_count": row.vehicle_count,
                "average_speed": row.average_speed,
                "congestion_level": row.congestion_level,
                "weather": row.weather,
            }
            for row in rows
        ])

        return dataframe

    # =====================================================
    # Prepare Dataset
    # =====================================================

    def prepare_dataset(
        self,
        dataframe,
    ):

        dataframe = DataPreprocessor.preprocess(
            dataframe
        )

        dataframe = FeatureEngineering.engineer_features(
            dataframe
        )

        return dataframe

    # =====================================================
    # Train Model
    # =====================================================

    def train_model(
        self,
        db: Session,
        route_id: str = None,
    ):

        dataframe = self.load_dataset(
            db,
            route_id,
        )

        dataframe = self.prepare_dataset(
            dataframe
        )

        return self.detector.train(
            dataframe
        )

    # =====================================================
    # Detect Anomalies
    # =====================================================

    def detect(
        self,
        db: Session,
        route_id: str = None,
    ):

        dataframe = self.load_dataset(
            db,
            route_id,
        )

        dataframe = self.prepare_dataset(
            dataframe
        )

        return self.detector.detect(
            dataframe
        )

    # =====================================================
    # Only Anomalies
    # =====================================================

    def anomalies(
        self,
        db: Session,
        route_id: str = None,
    ):

        dataframe = self.detect(
            db,
            route_id,
        )

        return dataframe[
            dataframe["is_anomaly"]
        ]

    # =====================================================
    # Summary
    # =====================================================

    def summary(
        self,
        db: Session,
        route_id: str = None,
    ):

        dataframe = self.load_dataset(
            db,
            route_id,
        )

        dataframe = self.prepare_dataset(
            dataframe
        )

        return self.detector.summary(
            dataframe
        )

    # =====================================================
    # Save Anomalies
    # =====================================================

    def save_anomalies(
        self,
        db: Session,
        route_id: str = None,
    ):

        anomalies = self.anomalies(
            db,
            route_id,
        )

        saved = 0

        for _, row in anomalies.iterrows():

            anomaly = Anomaly(

                traffic_id=int(row["id"]),

                anomaly_type=row["anomaly_type"],

                severity=row["severity"],

                anomaly_score=float(
                    row["anomaly_score"]
                ),

                detection_method="Isolation Forest",

                description=(
                    f"{row['anomaly_type']} detected."
                ),

                detected_at=row["timestamp"],

                status="Open",
            )

            db.add(anomaly)

            saved += 1

        db.commit()

        return {

            "saved_records": saved,

            "message": "Anomalies saved successfully."

        }

    # =====================================================
    # History
    # =====================================================

    def history(
        self,
        db: Session,
    ):

        return db.query(
            Anomaly
        ).order_by(
            Anomaly.detected_at.desc()
        ).all()