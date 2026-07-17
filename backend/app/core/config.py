from pydantic_settings import BaseSettings
from pydantic import ConfigDict


class Settings(BaseSettings):
    """
    Application Configuration
    """

    # ==========================================================
    # Application Settings
    # ==========================================================
    APP_NAME: str = "AI Traffic Forecasting Platform"
    APP_VERSION: str = "1.0.0"
    DEBUG: bool = True

    # ==========================================================
    # API Settings
    # ==========================================================
    API_PREFIX: str = "/api"

    # ==========================================================
    # Database
    # ==========================================================
    DATABASE_URL: str = (
        "mysql+pymysql://root:admin123@localhost/traffic_db"
    )

    # Example for SQLite
    # DATABASE_URL: str = "sqlite:///./traffic.db"

    # ==========================================================
    # JWT Authentication
    # ==========================================================
    SECRET_KEY: str = "your_super_secret_key"

    ALGORITHM: str = "HS256"

    ACCESS_TOKEN_EXPIRE_MINUTES: int = 1440

    # ==========================================================
    # File Upload
    # ==========================================================
    UPLOAD_FOLDER: str = "app/uploads"

    MAX_FILE_SIZE: int = 20 * 1024 * 1024  # 20 MB

    ALLOWED_FILE_TYPES: list[str] = [
        ".csv",
        ".xlsx",
        ".xls"
    ]

    # ==========================================================
    # Trained Models
    # ==========================================================
    MODEL_FOLDER: str = "app/trained_models"

    # ==========================================================
    # Reports
    # ==========================================================
    REPORT_FOLDER: str = "app/reports"

    # ==========================================================
    # Forecast Settings
    # ==========================================================
    DEFAULT_FORECAST_HOURS: int = 24

    DEFAULT_FORECAST_DAYS: int = 7

    PEAK_START_HOUR: int = 8

    PEAK_END_HOUR: int = 10

    # ==========================================================
    # Congestion Thresholds
    # ==========================================================
    LOW_CONGESTION: float = 0.30

    MEDIUM_CONGESTION: float = 0.60

    HIGH_CONGESTION: float = 0.80

    # ==========================================================
    # Machine Learning
    # ==========================================================
    TRAIN_TEST_SPLIT: float = 0.20

    RANDOM_STATE: int = 42

    CONTAMINATION: float = 0.05

    # ==========================================================
    # Logging
    # ==========================================================
    LOG_LEVEL: str = "INFO"

    # ==========================================================
    # CORS
    # ==========================================================
    ALLOWED_ORIGINS: list[str] = [
        "http://localhost:3000",
        "http://127.0.0.1:3000"
    ]

    # Load values from .env if present
    model_config = ConfigDict(
        env_file=".env",
        case_sensitive=True
    )


settings = Settings()