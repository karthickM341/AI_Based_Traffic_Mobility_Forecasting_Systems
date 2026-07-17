import numpy as np

from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score,
)


class Metrics:

    # =====================================================
    # Mean Absolute Error
    # =====================================================

    @staticmethod
    def mae(
        actual,
        predicted,
    ):

        return round(

            mean_absolute_error(
                actual,
                predicted,
            ),

            3,

        )

    # =====================================================
    # Mean Squared Error
    # =====================================================

    @staticmethod
    def mse(
        actual,
        predicted,
    ):

        return round(

            mean_squared_error(
                actual,
                predicted,
            ),

            3,

        )

    # =====================================================
    # Root Mean Squared Error
    # =====================================================

    @staticmethod
    def rmse(
        actual,
        predicted,
    ):

        mse = mean_squared_error(
            actual,
            predicted,
        )

        return round(
            np.sqrt(mse),
            3,
        )

    # =====================================================
    # Mean Absolute Percentage Error
    # =====================================================

    @staticmethod
    def mape(
        actual,
        predicted,
    ):

        actual = np.array(actual)
        predicted = np.array(predicted)

        mask = actual != 0

        if mask.sum() == 0:
            return 0

        value = np.mean(

            np.abs(

                (
                    actual[mask]
                    - predicted[mask]
                )

                / actual[mask]

            )

        ) * 100

        return round(
            value,
            2,
        )

    # =====================================================
    # R² Score
    # =====================================================

    @staticmethod
    def r2(
        actual,
        predicted,
    ):

        return round(

            r2_score(
                actual,
                predicted,
            ),

            3,

        )

    # =====================================================
    # Forecast Accuracy
    # =====================================================

    @staticmethod
    def accuracy(
        actual,
        predicted,
    ):

        mape = Metrics.mape(
            actual,
            predicted,
        )

        return round(
            max(0, 100 - mape),
            2,
        )

    # =====================================================
    # All Metrics
    # =====================================================

    @staticmethod
    def evaluate(
        actual,
        predicted,
    ):

        return {

            "MAE": Metrics.mae(
                actual,
                predicted,
            ),

            "MSE": Metrics.mse(
                actual,
                predicted,
            ),

            "RMSE": Metrics.rmse(
                actual,
                predicted,
            ),

            "MAPE": Metrics.mape(
                actual,
                predicted,
            ),

            "R2": Metrics.r2(
                actual,
                predicted,
            ),

            "Accuracy": Metrics.accuracy(
                actual,
                predicted,
            ),

        }