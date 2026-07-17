import numpy as np
import pandas as pd


class FeatureEngineering:
    """
    Feature Engineering Pipeline
    """

    # ==========================================================
    # Complete Feature Engineering Pipeline
    # ==========================================================

    @classmethod
    def engineer_features(cls, dataframe):

        dataframe = cls.extract_datetime_features(dataframe)

        dataframe = cls.create_peak_hour_feature(dataframe)

        dataframe = cls.create_weekend_feature(dataframe)

        dataframe = cls.create_lag_features(dataframe)

        dataframe = cls.create_rolling_features(dataframe)

        dataframe = cls.create_cyclic_features(dataframe)

        dataframe = cls.encode_weather(dataframe)

        dataframe = dataframe.fillna(0)

        return dataframe

    # ==========================================================
    # Datetime Features
    # ==========================================================

    @staticmethod
    def extract_datetime_features(dataframe):

        dataframe["hour"] = dataframe["timestamp"].dt.hour

        dataframe["day"] = dataframe["timestamp"].dt.day

        dataframe["day_of_week"] = dataframe["timestamp"].dt.dayofweek

        dataframe["month"] = dataframe["timestamp"].dt.month

        dataframe["year"] = dataframe["timestamp"].dt.year

        dataframe["week_of_year"] = (
            dataframe["timestamp"]
            .dt.isocalendar()
            .week
            .astype(int)
        )

        return dataframe

    # ==========================================================
    # Peak Hour Feature
    # ==========================================================

    @staticmethod
    def create_peak_hour_feature(dataframe):

        dataframe["is_peak_hour"] = dataframe["hour"].apply(
            lambda hour: 1 if (
                7 <= hour <= 10
                or
                16 <= hour <= 20
            ) else 0
        )

        return dataframe

    # ==========================================================
    # Weekend Feature
    # ==========================================================

    @staticmethod
    def create_weekend_feature(dataframe):

        dataframe["is_weekend"] = dataframe[
            "day_of_week"
        ].apply(
            lambda day: 1 if day >= 5 else 0
        )

        return dataframe

    # ==========================================================
    # Lag Features
    # ==========================================================

    @staticmethod
    def create_lag_features(dataframe):

        dataframe["vehicle_count_lag_1"] = (
            dataframe["vehicle_count"].shift(1)
        )

        dataframe["vehicle_count_lag_3"] = (
            dataframe["vehicle_count"].shift(3)
        )

        dataframe["vehicle_count_lag_6"] = (
            dataframe["vehicle_count"].shift(6)
        )

        dataframe["vehicle_count_lag_12"] = (
            dataframe["vehicle_count"].shift(12)
        )

        dataframe["vehicle_count_lag_24"] = (
            dataframe["vehicle_count"].shift(24)
        )

        return dataframe

    # ==========================================================
    # Rolling Statistics
    # ==========================================================

    @staticmethod
    def create_rolling_features(dataframe):

        dataframe["rolling_mean_3"] = (
            dataframe["vehicle_count"]
            .rolling(3)
            .mean()
        )

        dataframe["rolling_mean_6"] = (
            dataframe["vehicle_count"]
            .rolling(6)
            .mean()
        )

        dataframe["rolling_mean_12"] = (
            dataframe["vehicle_count"]
            .rolling(12)
            .mean()
        )

        dataframe["rolling_std_6"] = (
            dataframe["vehicle_count"]
            .rolling(6)
            .std()
        )

        return dataframe

    # ==========================================================
    # Cyclic Time Features
    # ==========================================================

    @staticmethod
    def create_cyclic_features(dataframe):

        dataframe["hour_sin"] = np.sin(
            2 * np.pi * dataframe["hour"] / 24
        )

        dataframe["hour_cos"] = np.cos(
            2 * np.pi * dataframe["hour"] / 24
        )

        dataframe["day_sin"] = np.sin(
            2 * np.pi * dataframe["day_of_week"] / 7
        )

        dataframe["day_cos"] = np.cos(
            2 * np.pi * dataframe["day_of_week"] / 7
        )

        return dataframe

    # ==========================================================
    # Weather Encoding
    # ==========================================================

    @staticmethod
    def encode_weather(dataframe):

        if "weather" not in dataframe.columns:
            return dataframe

        weather_mapping = {
            "Sunny": 0,
            "Cloudy": 1,
            "Rain": 2,
            "Storm": 3,
            "Fog": 4,
            "Snow": 5,
            "Unknown": -1,
        }

        dataframe["weather_encoded"] = (
            dataframe["weather"]
            .map(weather_mapping)
            .fillna(-1)
        )

        return dataframe

    # ==========================================================
    # Feature Selection
    # ==========================================================

    @staticmethod
    def get_training_features():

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