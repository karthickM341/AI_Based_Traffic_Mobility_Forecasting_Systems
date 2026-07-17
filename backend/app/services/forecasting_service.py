from sqlalchemy.orm import Session
from fastapi import HTTPException

from app.models.traffic import TrafficData
from app.ml.preprocessing import DataPreprocessor
from app.ml.feature_engineering import FeatureEngineering
from app.ml.prophet_model import ProphetForecastModel
from app.ml.arima_model import ARIMAForecastModel
from app.ml.regression_model import RegressionForecastModel
#from app.ml.lstm_model import LSTMForecastModel


class ForecastingService:

    def __init__(self):
        self.models = {
            "prophet": ProphetForecastModel(),
            "arima": ARIMAForecastModel(),
            "regression": RegressionForecastModel(),
            #"lstm": LSTMForecastModel(),
        }

    # ==========================================
    # Load Traffic Dataset
    # ==========================================

    def load_dataset(self, db: Session, route_id: str = None):

        query = db.query(TrafficData)

        if route_id:
            query = query.filter(TrafficData.route_id == route_id)

        traffic = query.order_by(TrafficData.timestamp).all()

        if not traffic:
            raise HTTPException(
                status_code=404,
                detail="Traffic data not found."
            )

        data = []

        for row in traffic:
            data.append({
                "timestamp": row.timestamp,
                "route_id": row.route_id,
                "location": row.location,
                "vehicle_count": row.vehicle_count,
                "average_speed": row.average_speed,
                "congestion_level": row.congestion_level,
                "weather": row.weather,
            })

        import pandas as pd
        return pd.DataFrame(data)

    # ==========================================
    # Preprocess Dataset
    # ==========================================

    def prepare_dataset(self, dataframe):

        dataframe = DataPreprocessor.preprocess(dataframe)

        dataframe = FeatureEngineering.engineer_features(
            dataframe
        )

        return dataframe

    # ==========================================
    # Train Model
    # ==========================================

    def train_model(
        self,
        db: Session,
        model_name: str,
        route_id: str = None,
    ):

        dataframe = self.load_dataset(
            db,
            route_id,
        )

        dataframe = self.prepare_dataset(
            dataframe
        )

        model = self.models.get(
            model_name.lower()
        )

        if not model:
            raise HTTPException(
                status_code=400,
                detail="Invalid model name."
            )

        return model.train(dataframe)

    # ==========================================
    # Forecast
    # ==========================================

    def forecast(
        self,
        db: Session,
        model_name: str,
        route_id: str = None,
        forecast_type: str = "hourly",
    ):

        dataframe = self.load_dataset(
            db,
            route_id,
        )

        dataframe = self.prepare_dataset(
            dataframe
        )

        model = self.models.get(
            model_name.lower()
        )

        if not model:
            raise HTTPException(
                status_code=400,
                detail="Invalid model."
            )

        if model_name.lower() == "regression":
            return model.predict(dataframe)

        if forecast_type == "hourly":
            return model.next_24_hours()

        elif forecast_type == "daily":
            return model.next_7_days()

        elif forecast_type == "peak_hour":
            return model.peak_hour_forecast()

        else:
            return model.forecast()

    # ==========================================
    # Route Forecast
    # ==========================================

    def route_forecast(
        self,
        db: Session,
        model_name: str,
        route_id: str,
    ):

        return self.forecast(
            db=db,
            model_name=model_name,
            route_id=route_id,
            forecast_type="hourly",
        )

    # ==========================================
    # Peak Hour Forecast
    # ==========================================

    def peak_hour_forecast(
        self,
        db: Session,
        model_name: str,
        route_id: str = None,
    ):

        return self.forecast(
            db=db,
            model_name=model_name,
            route_id=route_id,
            forecast_type="peak_hour",
        )

    # ==========================================
    # Daily Forecast
    # ==========================================

    def daily_forecast(
        self,
        db: Session,
        model_name: str,
        route_id: str = None,
    ):

        return self.forecast(
            db=db,
            model_name=model_name,
            route_id=route_id,
            forecast_type="daily",
        )

    # ==========================================
    # Available Models
    # ==========================================

    def available_models(self):

        return list(self.models.keys())