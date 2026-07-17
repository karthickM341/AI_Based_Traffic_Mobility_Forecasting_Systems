from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base
from sqlalchemy.orm import sessionmaker

from app.core.config import settings


# ==========================================
# Database Engine
# ==========================================

# SQLite requires an additional argument
if settings.DATABASE_URL.startswith("sqlite"):
    engine = create_engine(
        settings.DATABASE_URL,
        connect_args={"check_same_thread": False},
        echo=settings.DEBUG,
    )
else:
    engine = create_engine(
        settings.DATABASE_URL,
        echo=settings.DEBUG,
        pool_pre_ping=True,
    )


# ==========================================
# Session Factory
# ==========================================

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine,
)


# ==========================================
# Base Class for Models
# ==========================================

Base = declarative_base()


# ==========================================
# Database Dependency
# ==========================================

def get_db():
    """
    Database session dependency.

    Usage:
        db: Session = Depends(get_db)
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# ==========================================
# Create All Tables
# ==========================================

def create_tables():
    """
    Create all database tables.
    """
    Base.metadata.create_all(bind=engine)