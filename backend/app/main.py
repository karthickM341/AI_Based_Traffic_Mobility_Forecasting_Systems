from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.database import create_tables
import app.models.user
import app.models.traffic
import app.models.forecast
import app.models.anomaly
import app.models.simulation
import app.models.report
import app.models.recommendation

# API Routers
from app.api import (
    auth,
    traffic,
    forecasting,
    congestion,
    optimization,
    anomaly,
    simulation,
    analytics,
    reports,
)


app = FastAPI(
    title="AI Traffic Forecasting & Mobility Optimization Platform",
    description="AI-powered platform for traffic forecasting, congestion prediction, anomaly detection, mobility optimization, and scenario simulation.",
    version="3.0.0",
)

# -----------------------------
# CORS Configuration
# -----------------------------
origins = [
    "http://localhost:5173",
    "http://127.0.0.1:5173",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# -----------------------------
# Include API Routers
# -----------------------------
app.include_router(auth.router, prefix="/api/auth", tags=["Authentication"])
app.include_router(traffic.router, prefix="/api/traffic", tags=["Traffic Data"])
app.include_router(forecasting.router, prefix="/api/forecast", tags=["Forecasting"])
app.include_router(congestion.router, prefix="/api/congestion", tags=["Congestion"])
app.include_router(optimization.router, prefix="/api/optimization", tags=["Mobility Optimization"])
app.include_router(anomaly.router, prefix="/api/anomaly", tags=["Anomaly Detection"])
app.include_router(simulation.router, prefix="/api/simulation", tags=["Simulation"])
app.include_router(analytics.router,prefix="/api/analytics", tags=["Analytics"])
app.include_router(reports.router, prefix="/api/reports", tags=["Reports"])

# -----------------------------
# Create Database Tables
# -----------------------------
create_tables()

# -----------------------------
# Root Endpoint
# -----------------------------
@app.get("/", tags=["Home"])
def root():
    return {
        "message": "Welcome to AI Traffic Forecasting Platform",
        "version": "1.0.0",
        "status": "Running"
    }


# -----------------------------
# Health Check
# -----------------------------
@app.get("/health", tags=["Health"])
def health_check():
    return {
        "status": "Healthy",
        "service": "Traffic Forecasting API"
    }