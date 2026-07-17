import uuid
from datetime import datetime


class Helper:

    # =====================================================
    # Generate UUID
    # =====================================================

    @staticmethod
    def generate_id():

        return str(uuid.uuid4())

    # =====================================================
    # Current UTC Time
    # =====================================================

    @staticmethod
    def current_time():

        return datetime.utcnow()

    # =====================================================
    # Standard API Response
    # =====================================================

    @staticmethod
    def success_response(
        message,
        data=None,
    ):

        return {

            "success": True,

            "message": message,

            "data": data,

        }

    @staticmethod
    def error_response(
        message,
    ):

        return {

            "success": False,

            "message": message,

        }

    # =====================================================
    # Calculate Accuracy
    # =====================================================

    @staticmethod
    def calculate_accuracy(
        actual,
        predicted,
    ):

        if actual == 0:
            return 0

        error = abs(actual - predicted)

        accuracy = (
            1 - (error / actual)
        ) * 100

        return round(
            max(0, accuracy),
            2,
        )

    # =====================================================
    # Calculate Percentage Change
    # =====================================================

    @staticmethod
    def percentage_change(
        old,
        new,
    ):

        if old == 0:
            return 0

        return round(
            ((new - old) / old) * 100,
            2,
        )

    # =====================================================
    # Congestion Level
    # =====================================================

    @staticmethod
    def congestion_status(
        congestion_level,
    ):

        if congestion_level < 0.30:
            return "Low"

        elif congestion_level < 0.70:
            return "Medium"

        return "High"

    # =====================================================
    # Peak Hour Check
    # =====================================================

    @staticmethod
    def is_peak_hour(
        hour,
    ):

        return hour in [
            7,
            8,
            9,
            17,
            18,
            19,
        ]

    # =====================================================
    # Round Float
    # =====================================================

    @staticmethod
    def round_value(
        value,
        digits=2,
    ):

        return round(
            float(value),
            digits,
        )