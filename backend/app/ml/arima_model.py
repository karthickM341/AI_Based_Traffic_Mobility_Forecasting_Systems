import os
import joblib
import pandas as pd

from statsmodels.tsa.arima.model import ARIMA
from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
)


class ARIMAForecastModel:
    """
    ARIMA Forecasting Model
    """

    MODEL_NAME = "arima_model.pkl"

    # ==========================================================
    # Initialize
    # ==========================================================

    def __init__(
        self,
        model_directory="app/trained_models",
        order=(5, 1, 2),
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

        self.order = order

        self.model = None

        self.fitted_model = None

    # ==========================================================
    # Prepare Dataset
    # ==========================================================

    @staticmethod
    def prepare_dataset(dataframe):

        dataframe = dataframe.sort_values(
            "timestamp"
        )

        return dataframe["vehicle_count"]

    # ==========================================================
    # Train Model
    # ==========================================================

    def train(self, dataframe):

        series = self.prepare_dataset(
            dataframe
        )

        self.model = ARIMA(
            series,
            order=self.order,
        )

        self.fitted_model = self.model.fit()

        self.save_model()

        return {
            "status": "success",
            "message": "ARIMA model trained successfully."
        }

    # ==========================================================
    # Forecast
    # ==========================================================

    def forecast(
        self,
        periods=24,
    ):

        self.load_model()

        forecast = self.fitted_model.forecast(
            steps=periods
        )

        return pd.DataFrame({

            "prediction_step": range(
                1,
                periods + 1,
            ),

            "predicted_vehicle_count": forecast.values

        })

    # ==========================================================
    # Next 24 Hours
    # ==========================================================

    def next_24_hours(self):

        return self.forecast(
            periods=24
        )

    # ==========================================================
    # Next 7 Days
    # ==========================================================

    def next_7_days(self):

        return self.forecast(
            periods=7
        )

    # ==========================================================
    # Peak Hour Forecast
    # ==========================================================

    def peak_hour_forecast(self):

        return self.forecast(
            periods=24
        )

    # ==========================================================
    # Evaluate Model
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
            self.fitted_model,
            self.model_path,
        )

    # ==========================================================
    # Load Model
    # ==========================================================

    def load_model(self):

        if self.fitted_model is None:

            self.fitted_model = joblib.load(
                self.model_path
            )

        return self.fitted_model