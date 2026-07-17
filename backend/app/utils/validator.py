import os
from datetime import datetime


class Validator:

    # =====================================================
    # Validate Uploaded File
    # =====================================================

    @staticmethod
    def validate_file(filename: str):

        allowed_extensions = [
            ".csv",
            ".xlsx",
            ".xls",
        ]

        extension = os.path.splitext(filename)[1].lower()

        if extension not in allowed_extensions:

            raise ValueError(
                "Only CSV and Excel files are allowed."
            )

        return True

    # =====================================================
    # Validate Forecast Model
    # =====================================================

    @staticmethod
    def validate_model(model_name: str):

        allowed_models = [

            "prophet",

            "arima",

            "regression",

            "lstm",

        ]

        if model_name.lower() not in allowed_models:

            raise ValueError(
                f"Supported models: {', '.join(allowed_models)}"
            )

        return True

    # =====================================================
    # Validate Route ID
    # =====================================================

    @staticmethod
    def validate_route(route_id: str):

        if not route_id:

            raise ValueError(
                "Route ID is required."
            )

        if len(route_id.strip()) < 2:

            raise ValueError(
                "Invalid Route ID."
            )

        return True

    # =====================================================
    # Validate Timestamp
    # =====================================================

    @staticmethod
    def validate_timestamp(timestamp):

        if isinstance(timestamp, datetime):

            return True

        try:

            datetime.fromisoformat(
                str(timestamp)
            )

            return True

        except Exception:

            raise ValueError(
                "Invalid timestamp format."
            )

    # =====================================================
    # Validate Vehicle Count
    # =====================================================

    @staticmethod
    def validate_vehicle_count(count):

        if count < 0:

            raise ValueError(
                "Vehicle count cannot be negative."
            )

        return True

    # =====================================================
    # Validate Speed
    # =====================================================

    @staticmethod
    def validate_speed(speed):

        if speed < 0:

            raise ValueError(
                "Speed cannot be negative."
            )

        return True

    # =====================================================
    # Validate Congestion Level
    # =====================================================

    @staticmethod
    def validate_congestion(level):

        if level < 0 or level > 1:

            raise ValueError(
                "Congestion level must be between 0 and 1."
            )

        return True

    # =====================================================
    # Validate Forecast Type
    # =====================================================

    @staticmethod
    def validate_forecast_type(forecast_type):

        allowed = [

            "hourly",

            "daily",

            "peak_hour",

        ]

        if forecast_type not in allowed:

            raise ValueError(
                f"Allowed forecast types: {', '.join(allowed)}"
            )

        return True

    # =====================================================
    # Validate Scenario
    # =====================================================

    @staticmethod
    def validate_simulation(scenario):

        allowed = [

            "road_closure",

            "heavy_rain",

            "festival",

            "accident",

            "increased_vehicle_load",

        ]

        if scenario not in allowed:

            raise ValueError(
                f"Invalid scenario. Allowed: {', '.join(allowed)}"
            )

        return True

    # =====================================================
    # Validate Traffic Record
    # =====================================================

    @staticmethod
    def validate_record(data: dict):

        Validator.validate_route(
            data["route_id"]
        )

        Validator.validate_vehicle_count(
            data["vehicle_count"]
        )

        Validator.validate_speed(
            data["average_speed"]
        )

        Validator.validate_congestion(
            data["congestion_level"]
        )

        Validator.validate_timestamp(
            data["timestamp"]
        )

        return True