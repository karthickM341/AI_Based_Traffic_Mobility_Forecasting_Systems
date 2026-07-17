from datetime import datetime

from sqlalchemy import (
    Column,
    Integer,
    String,
    DateTime,
    Text,
    Float,
)

from app.core.database import Base


class Report(Base):
    __tablename__ = "reports"

    id = Column(
        Integer,
        primary_key=True,
        index=True,
    )

    report_name = Column(
        String(150),
        nullable=False,
    )

    report_type = Column(
        String(50),
        nullable=False,
        index=True,
    )

    generated_by = Column(
        String(100),
        nullable=False,
    )

    file_name = Column(
        String(255),
        nullable=True,
    )

    file_path = Column(
        String(500),
        nullable=True,
    )

    total_records = Column(
        Integer,
        default=0,
    )

    accuracy = Column(
        Float,
        default=0.0,
    )

    description = Column(
        Text,
        nullable=True,
    )

    status = Column(
        String(30),
        default="Completed",
    )

    created_at = Column(
        DateTime,
        default=datetime.utcnow,
    )

    updated_at = Column(
        DateTime,
        default=datetime.utcnow,
        onupdate=datetime.utcnow,
    )