import os
import joblib
import numpy as np

from tensorflow.keras.models import Sequential, load_model
from tensorflow.keras.layers import (
    LSTM,
    Dense,
    Dropout,
)
from tensorflow.keras.callbacks import EarlyStopping
from sklearn.preprocessing import MinMaxScaler
from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score,
)


class LSTMForecastModel:
    """
    LSTM Traffic Forecasting Model
    """

    MODEL_NAME = "lstm_model.keras"

    SCALER_NAME = "lstm_scaler.pkl"

    # ==========================================================
    # Initialize
    # ==========================================================

    def __init__(
        self,
        model_directory="app/trained_models",
        sequence_length=24,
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

        self.scaler_path = os.path.join(
            self.model_directory,
            self.SCALER_NAME,
        )

        self.sequence_length = sequence_length

        self.scaler = MinMaxScaler()

        self.model = None

    # ==========================================================
    # Prepare Sequence Data
    # ==========================================================

    def prepare_dataset(
        self,
        dataframe,
    ):

        values = dataframe[
            "vehicle_count"
        ].values.reshape(-1, 1)

        scaled = self.scaler.fit_transform(
            values
        )

        X = []
        y = []

        for i in range(
            self.sequence_length,
            len(scaled),
        ):

            X.append(
                scaled[
                    i-self.sequence_length:i
                ]
            )

            y.append(
                scaled[i]
            )

        X = np.array(X)

        y = np.array(y)

        return X, y

    # ==========================================================
    # Build Model
    # ==========================================================

    def build_model(self):

        model = Sequential()

        model.add(

            LSTM(

                64,

                return_sequences=True,

                input_shape=(
                    self.sequence_length,
                    1,
                ),
            )

        )

        model.add(
            Dropout(0.2)
        )

        model.add(

            LSTM(
                32,
            )

        )

        model.add(
            Dropout(0.2)
        )

        model.add(
            Dense(16)
        )

        model.add(
            Dense(1)
        )

        model.compile(

            optimizer="adam",

            loss="mse",

            metrics=["mae"],

        )

        self.model = model

    # ==========================================================
    # Train
    # ==========================================================

    def train(
        self,
        dataframe,
        epochs=30,
        batch_size=32,
    ):

        X, y = self.prepare_dataset(
            dataframe
        )

        self.build_model()

        callback = EarlyStopping(

            monitor="loss",

            patience=5,

            restore_best_weights=True,

        )

        self.model.fit(

            X,

            y,

            epochs=epochs,

            batch_size=batch_size,

            callbacks=[callback],

            verbose=1,

        )

        self.save_model()

        return {

            "status": "success",

            "message": "LSTM model trained successfully."

        }

    # ==========================================================
    # Predict
    # ==========================================================

    def predict(
        self,
        dataframe,
    ):

        self.load_model()

        X, _ = self.prepare_dataset(
            dataframe
        )

        predictions = self.model.predict(
            X,
            verbose=0,
        )

        predictions = self.scaler.inverse_transform(
            predictions
        )

        return predictions.flatten()

    # ==========================================================
    # Next 24 Hours
    # ==========================================================

    def next_24_hours(
        self,
        dataframe,
    ):

        predictions = self.predict(
            dataframe
        )

        return predictions[-24:]

    # ==========================================================
    # Next 7 Days
    # ==========================================================

    def next_7_days(
        self,
        dataframe,
    ):

        predictions = self.predict(
            dataframe
        )

        return predictions[-168:]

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
            np.abs(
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
    # Save Model
    # ==========================================================

    def save_model(self):

        self.model.save(
            self.model_path
        )

        joblib.dump(
            self.scaler,
            self.scaler_path,
        )

    # ==========================================================
    # Load Model
    # ==========================================================

    def load_model(self):

        if self.model is None:

            self.model = load_model(
                self.model_path
            )

        self.scaler = joblib.load(
            self.scaler_path
        )

        return self.model