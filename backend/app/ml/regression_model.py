import os
import joblib
import pandas as pd

from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score,
)
from sklearn.model_selection import train_test_split


class RegressionForecastModel:
    """
    Regression-based Traffic Forecasting Model
    """

    MODEL_NAME = "regression_model.pkl"

    # ==========================================================
    # Initialize
    # ==========================================================

    def __init__(
        self,
        model_directory="app/trained_models",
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

        self.model = RandomForestRegressor(
            n_estimators=100,
            random_state=42,
        )

    # ==========================================================
    # Feature Columns
    # ==========================================================

    @staticmethod
    def feature_columns():

        return [

            "hour",

            "day",

            "day_of_week",

            "month",

            "is_peak_hour",

            "is_weekend",

            "average_speed",

            "congestion_level",

            "weather_encoded",

            "vehicle_count_lag_1",

            "vehicle_count_lag_3",

            "vehicle_count_lag_6",

            "rolling_mean_3",

            "rolling_mean_6",

            "hour_sin",

            "hour_cos",

            "day_sin",

            "day_cos",

        ]

    # ==========================================================
    # Prepare Dataset
    # ==========================================================

    def prepare_dataset(self, dataframe):

        dataframe = dataframe.fillna(0)

        X = dataframe[
            self.feature_columns()
        ]

        y = dataframe[
            "vehicle_count"
        ]

        return train_test_split(
            X,
            y,
            test_size=0.2,
            random_state=42,
        )

    # ==========================================================
    # Train Model
    # ==========================================================

    def train(self, dataframe):

        (
            X_train,
            X_test,
            y_train,
            y_test,
        ) = self.prepare_dataset(
            dataframe
        )

        self.model.fit(
            X_train,
            y_train,
        )

        predictions = self.model.predict(
            X_test
        )

        metrics = self.evaluate(
            y_test,
            predictions,
        )

        self.save_model()

        return {
            "status": "success",
            "metrics": metrics,
        }

    # ==========================================================
    # Predict
    # ==========================================================

    def predict(
        self,
        dataframe,
    ):

        self.load_model()

        dataframe = dataframe.fillna(0)

        predictions = self.model.predict(
            dataframe[
                self.feature_columns()
            ]
        )

        result = dataframe.copy()

        result[
            "predicted_vehicle_count"
        ] = predictions

        return result

    # ==========================================================
    # Evaluate
    # ==========================================================

    @staticmethod
    def evaluate(
        actual,
        predicted,
    ):

        mae = mean_absolute_error(
            actual,
            predicted,
        )

        mse = mean_squared_error(
            actual,
            predicted,
        )

        rmse = mse ** 0.5

        r2 = r2_score(
            actual,
            predicted,
        )

        mape = (
            abs(
                (
                    actual
                    - predicted
                )
                / actual
            ).mean()
        ) * 100

        accuracy = 100 - mape

        return {

            "MAE": round(mae, 3),

            "MSE": round(mse, 3),

            "RMSE": round(rmse, 3),

            "MAPE": round(mape, 2),

            "R2": round(r2, 3),

            "Accuracy": round(
                accuracy,
                2,
            ),
        }

    # ==========================================================
    # Feature Importance
    # ==========================================================

    def feature_importance(self):

        self.load_model()

        importance = self.model.feature_importances_

        return dict(

            zip(

                self.feature_columns(),

                importance,

            )

        )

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