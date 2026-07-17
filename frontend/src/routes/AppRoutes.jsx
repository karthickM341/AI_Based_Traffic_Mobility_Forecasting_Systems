import React from "react";
import { Routes, Route, Navigate } from "react-router-dom";

import MainLayout from "../components/layout/MainLayout";

// Pages
import Login from "../pages/Login";
import Dashboard from "../pages/Dashboard";
import Traffic from "../pages/Traffic";
import Forecasting from "../pages/Forecasting";
import Congestion from "../pages/Congestion";
import Optimization from "../pages/Optimization";
import Anomaly from "../pages/Anomaly";
import Simulation from "../pages/Simulation";
import Reports from "../pages/Reports";
import Analytics from "../pages/Analytics";
import Settings from "../pages/Settings";
const AppRoutes = () => {
    return (
        <Routes>

            {/* Login */}
            <Route
                path="/"
                element={<Navigate to="/login" replace />}
            />

             <Route
                path="/login"
                element={<Login />}
            />
               
            {/* Main Layout */}
            <Route
                path="/"
                element={<MainLayout />}
            >
                <Route
                    path="dashboard"
                    element={<Dashboard />}
                />

                <Route
                    path="traffic"
                    element={<Traffic />}
                />

                <Route
                    path="forecasting"
                    element={<Forecasting />}
                />

                <Route
                    path="congestion"
                    element={<Congestion />}
                />

                <Route
                    path="optimization"
                    element={<Optimization />}
                />

                <Route
                    path="anomaly"
                    element={<Anomaly />}
                />

                <Route
                    path="simulation"
                    element={<Simulation />}
                />

                <Route 
                    path="analytics" 
                    element={<Analytics />} 
                />

                <Route 
                    path="settings" 
                    element={<Settings />} 
                />
                
                <Route
                    path="reports"
                    element={<Reports />}
                />
            </Route>

            {/* Redirect */}
            <Route
                path="/home"
                element={<Navigate to="/dashboard" replace />}
            />

        </Routes>
    );
};

export default AppRoutes;