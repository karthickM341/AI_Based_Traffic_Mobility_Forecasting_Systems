import pandas as pd
import numpy as np


class DataPreprocessor:
    """
    Data preprocessing pipeline for
    AI Traffic Forecasting Platform.
    """

    REQUIRED_COLUMNS = [
        "timestamp",
        "route_id",
        "location",
        "vehicle_count",
        "average_speed",
        "congestion_level",
    ]

    # ==========================================================
    # Complete Pipeline
    # ==========================================================

    @classmethod
    def preprocess(cls, dataframe: pd.DataFrame):

        dataframe = cls.validate_columns(dataframe)

        dataframe = cls.remove_duplicates(dataframe)

        dataframe = cls.handle_missing_values(dataframe)

        dataframe = cls.convert_datatypes(dataframe)

        dataframe = cls.sort_by_timestamp(dataframe)

        dataframe = cls.reset_index(dataframe)

        return dataframe

    # ==========================================================
    # Validate Required Columns
    # ==========================================================

    @classmethod
    def validate_columns(cls, dataframe):

        missing = []

        for column in cls.REQUIRED_COLUMNS:

            if column not in dataframe.columns:
                missing.append(column)

        if missing:
            raise ValueError(
                f"Missing columns: {missing}"
            )

        return dataframe

    # ==========================================================
    # Remove Duplicate Rows
    # ==========================================================

    @staticmethod
    def remove_duplicates(dataframe):

        return dataframe.drop_duplicates()

    # ==========================================================
    # Handle Missing Values
    # ==========================================================

    @staticmethod
    def handle_missing_values(dataframe):

        dataframe["vehicle_count"] = dataframe[
            "vehicle_count"
        ].fillna(
            dataframe["vehicle_count"].median()
        )

        dataframe["average_speed"] = dataframe[
            "average_speed"
        ].fillna(
            dataframe["average_speed"].mean()
        )

        dataframe["congestion_level"] = dataframe[
            "congestion_level"
        ].fillna(
            dataframe["congestion_level"].mean()
        )

        dataframe["weather"] = dataframe.get(
            "weather",
            "Unknown"
        )

        dataframe["remarks"] = dataframe.get(
            "remarks",
            ""
        )

        dataframe = dataframe.dropna(
            subset=[
                "timestamp",
                "route_id",
                "location",
            ]
        )

        return dataframe

    # ==========================================================
    # Convert Data Types
    # ==========================================================

    @staticmethod
    def convert_datatypes(dataframe):

        dataframe["timestamp"] = pd.to_datetime(
            dataframe["timestamp"]
        )

        dataframe["vehicle_count"] = dataframe[
            "vehicle_count"
        ].astype(int)

        dataframe["average_speed"] = dataframe[
            "average_speed"
        ].astype(float)

        dataframe["congestion_level"] = dataframe[
            "congestion_level"
        ].astype(float)

        return dataframe

    # ==========================================================
    # Sort Dataset
    # ==========================================================

    @staticmethod
    def sort_by_timestamp(dataframe):

        dataframe = dataframe.sort_values(
            by="timestamp"
        )

        return dataframe

    # ==========================================================
    # Reset Index
    # ==========================================================

    @staticmethod
    def reset_index(dataframe):

        dataframe = dataframe.reset_index(
            drop=True
        )

        return dataframe

    # ==========================================================
    # Filter Route
    # ==========================================================

    @staticmethod
    def filter_route(
        dataframe,
        route_id,
    ):

        return dataframe[
            dataframe["route_id"] == route_id
        ]

    # ==========================================================
    # Train Test Split
    # ==========================================================

    @staticmethod
    def split_dataset(
        dataframe,
        train_ratio=0.8,
    ):

        split_index = int(
            len(dataframe) * train_ratio
        )

        train = dataframe.iloc[:split_index]

        test = dataframe.iloc[split_index:]

        return train, test

    # ==========================================================
    # Prophet Dataset
    # ==========================================================

    @staticmethod
    def prophet_dataset(dataframe):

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
    # Regression Dataset
    # ==========================================================

    @staticmethod
    def regression_dataset(dataframe):

        features = dataframe[
            [
                "average_speed",
                "congestion_level",
            ]
        ]

        target = dataframe[
            "vehicle_count"
        ]

        return features, target

    # ==========================================================
    # LSTM Dataset
    # ==========================================================

    @staticmethod
    def lstm_dataset(dataframe):

        return np.array(
            dataframe["vehicle_count"]
        )