from apscheduler.schedulers.background import BackgroundScheduler

from app.services.forecasting_service import ForecastingService
from app.services.anomaly_service import AnomalyService


class SchedulerManager:

    def __init__(self):

        self.scheduler = BackgroundScheduler()

        self.forecasting_service = ForecastingService()

        self.anomaly_service = AnomalyService()

    # =====================================================
    # Daily Model Retraining
    # =====================================================

    def retrain_models(self):

        print("Running scheduled model retraining...")

        # Call forecasting service here
        # Example:
        # self.forecasting_service.train_model(...)

    # =====================================================
    # Hourly Forecast Generation
    # =====================================================

    def generate_forecasts(self):

        print("Generating hourly traffic forecasts...")

        # Call forecasting service here

    # =====================================================
    # Anomaly Detection
    # =====================================================

    def detect_anomalies(self):

        print("Running anomaly detection...")

        # Call anomaly service here

    # =====================================================
    # Start Scheduler
    # =====================================================

    def start(self):

        # Every day at 2 AM
        self.scheduler.add_job(

            self.retrain_models,

            trigger="cron",

            hour=2,

            minute=0,

        )

        # Every hour
        self.scheduler.add_job(

            self.generate_forecasts,

            trigger="interval",

            hours=1,

        )

        # Every 30 minutes
        self.scheduler.add_job(

            self.detect_anomalies,

            trigger="interval",

            minutes=30,

        )

        self.scheduler.start()

        print("Scheduler started successfully.")

    # =====================================================
    # Stop Scheduler
    # =====================================================

    def stop(self):

        self.scheduler.shutdown()

        print("Scheduler stopped.")