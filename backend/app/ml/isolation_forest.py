import os
import joblib
import pandas as pd

from sklearn.ensemble import IsolationForest


class IsolationForestDetector:
    """
    Isolation Forest based Traffic Anomaly Detection
    """

    MODEL_NAME = "isolation_forest.pkl"

    # ==========================================================
    # Initialize
    # ==========================================================

    def __init__(
        self,
        model_directory="app/trained_models",
        contamination=0.02,
    ):

        self.model_directory = model_directory

        os.makedirs(
            self.model_directory,
            exist_ok=True,
        )

        self.model_path = os.path.join(
            self.model_directory,
            self.MODEL_NAME,
        )

        self.model = IsolationForest(
            contamination=contamination,
            random_state=42,
            n_estimators=200,
        )

    # ==========================================================
    # Features Used
    # ==========================================================

    @staticmethod
    def feature_columns():

        return [

            "vehicle_count",

            "average_speed",

            "congestion_level",

            "hour",

            "day_of_week",

            "is_peak_hour",

        ]

    # ==========================================================
    # Prepare Dataset
    # ==========================================================

    def prepare_dataset(
        self,
        dataframe,
    ):

        dataframe = dataframe.fillna(0)

        return dataframe[
            self.feature_columns()
        ]

    # ==========================================================
    # Train Model
    # ==========================================================

    def train(
        self,
        dataframe,
    ):

        features = self.prepare_dataset(
            dataframe
        )

        self.model.fit(features)

        self.save_model()

        return {
            "status": "success",
            "message": "Isolation Forest model trained successfully."
        }

    # ==========================================================
    # Detect Anomalies
    # ==========================================================

    def detect(
        self,
        dataframe,
    ):

        self.load_model()

        features = self.prepare_dataset(
            dataframe
        )

        dataframe = dataframe.copy()

        dataframe["prediction"] = self.model.predict(
            features
        )

        dataframe["anomaly_score"] = self.model.score_samples(
            features
        )

        dataframe["is_anomaly"] = dataframe[
            "prediction"
        ].apply(
            lambda value: value == -1
        )

        dataframe["severity"] = dataframe.apply(
            self.assign_severity,
            axis=1,
        )

        dataframe["anomaly_type"] = dataframe.apply(
            self.classify_anomaly,
            axis=1,
        )

        return dataframe

    # ==========================================================
    # Assign Severity
    # ==========================================================

    @staticmethod
    def assign_severity(row):

        score = row["anomaly_score"]

        if score < -0.30:
            return "Critical"

        if score < -0.20:
            return "High"

        if score < -0.10:
            return "Medium"

        return "Low"

    # ==========================================================
    # Classify Anomaly
    # ==========================================================

    @staticmethod
    def classify_anomaly(row):

        if row["vehicle_count"] > 1000:
            return "traffic_spike"

        if row["vehicle_count"] < 20:
            return "low_traffic"

        if row["average_speed"] < 10:
            return "abnormal_speed"

        if row["congestion_level"] > 0.90:
            return "event_surge"

        return "sensor_anomaly"

    # ==========================================================
    # Get Only Anomalies
    # ==========================================================

    def anomalies_only(
        self,
        dataframe,
    ):

        detected = self.detect(
            dataframe
        )

        return detected[
            detected["is_anomaly"]
        ]

    # ==========================================================
    # Summary
    # ==========================================================

    def summary(
        self,
        dataframe,
    ):

        anomalies = self.anomalies_only(
            dataframe
        )

        return {

            "total_anomalies": len(anomalies),

            "traffic_spikes": len(
                anomalies[
                    anomalies["anomaly_type"] == "traffic_spike"
                ]
            ),

            "low_traffic": len(
                anomalies[
                    anomalies["anomaly_type"] == "low_traffic"
                ]
            ),

            "abnormal_speed": len(
                anomalies[
                    anomalies["anomaly_type"] == "abnormal_speed"
                ]
            ),

            "event_surges": len(
                anomalies[
                    anomalies["anomaly_type"] == "event_surge"
                ]
            ),

            "sensor_anomalies": len(
                anomalies[
                    anomalies["anomaly_type"] == "sensor_anomaly"
                ]
            ),
        }

    # ==========================================================
    # Save Model
    # ==========================================================

    def save_model(self):

        joblib.dump(
            self.model,
            self.model_path,
        )

    # ==========================================================
    # Load Model
    # ==========================================================

    def load_model(self):

        self.model = joblib.load(
            self.model_path
        )

        return self.model