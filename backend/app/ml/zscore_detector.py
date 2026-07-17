import pandas as pd
import numpy as np


class ZScoreDetector:
    """
    Z-Score Based Traffic Anomaly Detector
    """

    def __init__(self, threshold=3.0):

        self.threshold = threshold

        self.mean = None

        self.std = None

    # =====================================================
    # Train Detector
    # =====================================================

    def train(
        self,
        dataframe: pd.DataFrame,
    ):

        self.mean = dataframe["vehicle_count"].mean()

        self.std = dataframe["vehicle_count"].std()

        return {
            "status": "success",
            "mean": round(self.mean, 2),
            "std": round(self.std, 2),
            "threshold": self.threshold,
        }

    # =====================================================
    # Detect Anomalies
    # =====================================================

    def detect(
        self,
        dataframe: pd.DataFrame,
    ):

        if self.mean is None or self.std is None:
            self.train(dataframe)

        dataframe = dataframe.copy()

        dataframe["z_score"] = (
            dataframe["vehicle_count"] - self.mean
        ) / self.std

        dataframe["is_anomaly"] = (
            dataframe["z_score"].abs() > self.threshold
        )

        dataframe["anomaly_type"] = dataframe["z_score"].apply(
            lambda value: (
                "Traffic Spike"
                if value > self.threshold
                else (
                    "Low Traffic"
                    if value < -self.threshold
                    else "Normal"
                )
            )
        )

        return dataframe

    # =====================================================
    # Summary
    # =====================================================

    def summary(
        self,
        dataframe: pd.DataFrame,
    ):

        detected = self.detect(dataframe)

        anomalies = detected[
            detected["is_anomaly"]
        ]

        return {

            "total_records": len(detected),

            "total_anomalies": len(anomalies),

            "traffic_spikes": len(
                anomalies[
                    anomalies["anomaly_type"] == "Traffic Spike"
                ]
            ),

            "low_traffic": len(
                anomalies[
                    anomalies["anomaly_type"] == "Low Traffic"
                ]
            ),

            "normal_records": len(detected) - len(anomalies),

        }