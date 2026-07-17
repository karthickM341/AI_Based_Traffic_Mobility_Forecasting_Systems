// ======================================================
// API
// ======================================================

export const API_BASE_URL = "http://127.0.0.1:8000/api";

// ======================================================
// Authentication
// ======================================================

export const TOKEN_KEY = "access_token";

export const TOKEN_TYPE = "Bearer";

// ======================================================
// User Roles
// ======================================================

export const USER_ROLES = {

    ADMIN: "Admin",

    ANALYST: "Analyst",

    USER: "User",

};

// ======================================================
// Forecast Models
// ======================================================

export const FORECAST_MODELS = [

    "Prophet",

    "ARIMA",

    "Regression",

    "LSTM",

];

// ======================================================
// Forecast Types
// ======================================================

export const FORECAST_TYPES = [

    "Hourly",

    "Daily",

    "Peak Hour",

];

// ======================================================
// Congestion Levels
// ======================================================

export const CONGESTION_LEVELS = [

    "Low",

    "Medium",

    "High",

];

// ======================================================
// Simulation Scenarios
// ======================================================

export const SIMULATION_SCENARIOS = [

    "Road Closure",

    "Heavy Rain",

    "Festival",

    "Accident",

    "Increased Vehicle Load",

];

// ======================================================
// Report Types
// ======================================================

export const REPORT_TYPES = [

    "Traffic",

    "Forecast",

    "Analytics",

    "Anomaly",

];

// ======================================================
// Application
// ======================================================

export const APP_NAME =
    "AI Traffic Forecasting Platform";

export const APP_VERSION =
    "1.0.0";

// ======================================================
// Pagination
// ======================================================

export const PAGE_SIZE = 10;