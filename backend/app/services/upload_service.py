import os
import shutil
from datetime import datetime

import pandas as pd
from fastapi import HTTPException, UploadFile, status
from sqlalchemy.orm import Session

from app.core.config import settings
from app.models.traffic import TrafficData


class UploadService:

    REQUIRED_COLUMNS = [
        "timestamp",
        "route_id",
        "location",
        "vehicle_count",
        "average_speed",
        "congestion_level",
    ]

    # ==========================================================
    # Upload Dataset
    # ==========================================================

    @staticmethod
    def upload_dataset(
        file: UploadFile,
        db: Session,
    ):

        UploadService.validate_file(file)

        filepath = UploadService.save_file(file)

        dataframe = UploadService.read_dataset(filepath)

        dataframe = UploadService.validate_dataset(dataframe)

        dataframe = UploadService.preprocess_dataset(dataframe)

        uploaded_records = UploadService.save_to_database(
            dataframe,
            db,
        )

        return {
            "filename": file.filename,
            "total_records": len(dataframe),
            "uploaded_records": uploaded_records,
            "skipped_records": len(dataframe) - uploaded_records,
            "message": "Dataset uploaded successfully."
        }

    # ==========================================================
    # File Validation
    # ==========================================================

    @staticmethod
    def validate_file(file: UploadFile):

        extension = os.path.splitext(file.filename)[1].lower()

        if extension not in settings.ALLOWED_FILE_TYPES:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Unsupported file format."
            )

    # ==========================================================
    # Save Uploaded File
    # ==========================================================

    @staticmethod
    def save_file(file: UploadFile):

        os.makedirs(
            settings.UPLOAD_FOLDER,
            exist_ok=True
        )

        filepath = os.path.join(
            settings.UPLOAD_FOLDER,
            file.filename,
        )

        with open(filepath, "wb") as buffer:
            shutil.copyfileobj(
                file.file,
                buffer,
            )

        return filepath

    # ==========================================================
    # Read Dataset
    # ==========================================================

    @staticmethod
    def read_dataset(filepath):

        extension = os.path.splitext(filepath)[1]

        if extension == ".csv":
            dataframe = pd.read_csv(filepath)

        else:
            dataframe = pd.read_excel(filepath)

        return dataframe

    # ==========================================================
    # Validate Dataset
    # ==========================================================

    @staticmethod
    def validate_dataset(dataframe):

        missing_columns = [
            column
            for column in UploadService.REQUIRED_COLUMNS
            if column not in dataframe.columns
        ]

        if missing_columns:
            raise HTTPException(
                status_code=400,
                detail=f"Missing columns: {missing_columns}"
            )

        return dataframe

    # ==========================================================
    # Data Preprocessing
    # ==========================================================

    @staticmethod
    def preprocess_dataset(dataframe):

        dataframe = dataframe.drop_duplicates()

        dataframe = dataframe.dropna(
            subset=[
                "timestamp",
                "route_id",
                "vehicle_count",
            ]
        )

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

        dataframe["weather"] = dataframe.get(
            "weather",
            "Unknown"
        )

        dataframe["remarks"] = dataframe.get(
            "remarks",
            ""
        )

        return dataframe

    # ==========================================================
    # Save to Database
    # ==========================================================

    @staticmethod
    def save_to_database(
        dataframe,
        db: Session,
    ):

        count = 0

        for row in dataframe.to_dict(
            orient="records"
        ):

            traffic = TrafficData(

                route_id=row["route_id"],

                location=row["location"],

                timestamp=row["timestamp"],

                vehicle_count=row["vehicle_count"],

                average_speed=row["average_speed"],

                congestion_level=row["congestion_level"],

                weather=row.get("weather"),

                remarks=row.get("remarks"),
            )

            db.add(traffic)

            count += 1

        db.commit()

        return count