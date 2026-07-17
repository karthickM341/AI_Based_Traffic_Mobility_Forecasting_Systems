import os
import joblib
import pandas as pd

from prophet import Prophet
from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
)


class ProphetForecastModel:
    """
    Facebook Prophet Forecasting Model
    """

    MODEL_NAME = "prophet_model.pkl"

    # ==========================================================
    # Initialize
    # ==========================================================

    def __init__(self, model_directory="app/trained_models"):

        self.model_directory = model_directory

        os.makedirs(
            self.model_directory,
            exist_ok=True,
        )

        self.model_path = os.path.join(
            self.model_directory,
            self.MODEL_NAME,
        )

        self.model = None

    # ==========================================================
    # Prepare Dataset
    # ==========================================================

    @staticmethod
    def prepare_dataset(dataframe):

        prophet_df = dataframe[
            [
                "timestamp",
                "vehicle_count",
            ]
        ].copy()

        prophet_df.columns = [
            "ds",
            "y",
        ]

        return prophet_df

    # ==========================================================
    # Train Model
    # ==========================================================

    def train(self, dataframe):

        train_df = self.prepare_dataset(
            dataframe
        )

        self.model = Prophet(

            yearly_seasonality=True,

            weekly_seasonality=True,

            daily_seasonality=True,

            changepoint_prior_scale=0.05,
        )

        self.model.fit(train_df)

        self.save_model()

        return {
            "status": "success",
            "message": "Prophet model trained successfully."
        }

    # ==========================================================
    # Forecast
    # ==========================================================

    def forecast(
        self,
        periods=24,
        frequency="H",
    ):

        self.load_model()

        future = self.model.make_future_dataframe(

            periods=periods,

            freq=frequency,
        )

        forecast = self.model.predict(
            future
        )

        return forecast[
            [
                "ds",
                "yhat",
                "yhat_lower",
                "yhat_upper",
            ]
        ]

    # ==========================================================
    # Next 24 Hours
    # ==========================================================

    def next_24_hours(self):

        return self.forecast(
            periods=24,
            frequency="H",
        )

    # ==========================================================
    # Next 7 Days
    # ==========================================================

    def next_7_days(self):

        return self.forecast(
            periods=7,
            frequency="D",
        )

    # ==========================================================
    # Peak Hour Forecast
    # ==========================================================

    def peak_hour_forecast(self):

        forecast = self.forecast(
            periods=24,
            frequency="H",
        )

        forecast["hour"] = forecast[
            "ds"
        ].dt.hour

        peak = forecast[
            (
                (forecast["hour"] >= 7)
                &
                (forecast["hour"] <= 10)
            )
            |
            (
                (forecast["hour"] >= 16)
                &
                (forecast["hour"] <= 20)
            )
        ]

        return peak

    # ==========================================================
    # Model Evaluation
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

            "Accuracy": round(
                accuracy,
                2,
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

        if self.model is None:

            self.model = joblib.load(
                self.model_path
            )

        return self.model