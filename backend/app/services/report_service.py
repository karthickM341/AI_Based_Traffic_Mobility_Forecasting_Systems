from datetime import datetime

from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.models.report import Report

from app.services.analytics_service import AnalyticsService
from app.services.forecasting_service import ForecastingService
from app.services.anomaly_service import AnomalyService


class ReportService:

    def __init__(self):

        self.analytics_service = AnalyticsService()

        self.forecasting_service = ForecastingService()

        self.anomaly_service = AnomalyService()

    # =====================================================
    # Dashboard Report
    # =====================================================

    def dashboard_report(
        self,
        db: Session,
    ):

        dashboard = self.analytics_service.dashboard(db)

        return {
            "generated_at": datetime.utcnow(),
            "report_type": "Dashboard",
            "data": dashboard,
        }

    # =====================================================
    # Forecast Report
    # =====================================================

    def forecast_report(
        self,
        db: Session,
        model_name: str = "prophet",
    ):

        forecast = self.forecasting_service.forecast(
            db=db,
            model_name=model_name,
            forecast_type="daily",
        )

        return {
            "generated_at": datetime.utcnow(),
            "model": model_name,
            "report_type": "Forecast",
            "forecast": forecast,
        }

    # =====================================================
    # Anomaly Report
    # =====================================================

    def anomaly_report(
        self,
        db: Session,
    ):

        return {
            "generated_at": datetime.utcnow(),
            "report_type": "Anomaly",
            "summary": self.anomaly_service.summary(db),
            "history": self.anomaly_service.history(db),
        }

    # =====================================================
    # Save Report
    # =====================================================

    def save_report(
        self,
        db: Session,
        report_name: str,
        report_type: str,
        generated_by: str,
        total_records: int = 0,
        accuracy: float = 0.0,
        description: str = "",
        file_name: str = None,
        file_path: str = None,
    ):

        report = Report(

            report_name=report_name,

            report_type=report_type,

            generated_by=generated_by,

            file_name=file_name,

            file_path=file_path,

            total_records=total_records,

            accuracy=accuracy,

            description=description,

            status="Completed",
        )

        db.add(report)

        db.commit()

        db.refresh(report)

        return report

    # =====================================================
    # Report History
    # =====================================================

    def report_history(
        self,
        db: Session,
    ):

        return (

            db.query(Report)

            .order_by(
                Report.created_at.desc()
            )

            .all()

        )

    # =====================================================
    # Report By ID
    # =====================================================

    def get_report(
        self,
        db: Session,
        report_id: int,
    ):

        report = (

            db.query(Report)

            .filter(
                Report.id == report_id
            )

            .first()

        )

        if not report:

            raise HTTPException(

                status_code=404,

                detail="Report not found."

            )

        return report

    # =====================================================
    # Delete Report
    # =====================================================

    def delete_report(
        self,
        db: Session,
        report_id: int,
    ):

        report = self.get_report(
            db,
            report_id,
        )

        db.delete(report)

        db.commit()

        return {
            "message": "Report deleted successfully."
        }