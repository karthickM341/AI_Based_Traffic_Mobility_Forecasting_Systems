import React, { useEffect, useState } from "react";
import {
    FaRoad,
    FaChartLine,
    FaExclamationTriangle,
    FaTrafficLight,
} from "react-icons/fa";
import axios from "axios";

const Dashboard = () => {

    const [dashboardData, setDashboardData] = useState({

        totalRoutes: 0,
        totalForecasts: 0,
        totalAnomalies: 0,
        averageCongestion: 0,

    });

    useEffect(() => {

        loadDashboard();

    }, []);

    const loadDashboard = async () => {

        try {
            
            const token = localStorage.getItem("access_token");

            const response = await axios.get(
                "http://127.0.0.1:8000/api/analytics/dashboard",
                {
                    headers: {
                        Authorization: `Bearer ${token}`,
                    },
                }
            );
            setDashboardData(response.data);

        }

        catch (error) {

            console.error(error);
  
            alert("Unable to load dashboard data.");
        }

    };

    return (

        <div>

            {/* Header */}

            <div className="page-header">

                <h1 className="page-title">

                    Dashboard

                </h1>

                <p className="page-subtitle">

                    AI Traffic Forecasting & Mobility Optimization Platform

                </p>

            </div>

            {/* KPI Cards */}

            <div className="grid-4">

                <div className="kpi-card">

                    <FaRoad
                        size={35}
                        color="#1976d2"
                    />

                    <h4 className="kpi-title">

                        Total Routes

                    </h4>

                    <h2 className="kpi-value">

                        {dashboardData.totalRoutes}

                    </h2>

                </div>

                <div className="kpi-card">

                    <FaChartLine
                        size={35}
                        color="#2e7d32"
                    />

                    <h4 className="kpi-title">

                        Forecasts

                    </h4>

                    <h2 className="kpi-value">

                        {dashboardData.totalForecasts}

                    </h2>

                </div>

                <div className="kpi-card">

                    <FaExclamationTriangle
                        size={35}
                        color="#f57c00"
                    />

                    <h4 className="kpi-title">

                        Anomalies

                    </h4>

                    <h2 className="kpi-value">

                        {dashboardData.totalAnomalies}

                    </h2>

                </div>

                <div className="kpi-card">

                    <FaTrafficLight
                        size={35}
                        color="#d32f2f"
                    />

                    <h4 className="kpi-title">

                        Avg. Congestion

                    </h4>

                    <h2 className="kpi-value">

                        {dashboardData.averageCongestion}%

                    </h2>

                </div>

            </div>

            <br />

            {/* Analytics Section */}

            <div className="grid-2">

                <div className="card">

                    <h3 className="card-title">

                        Traffic Overview

                    </h3>

                    <p>

                        This section will display the
                        Historical vs Predicted Traffic
                        chart.

                    </p>

                </div>

                <div className="card">

                    <h3 className="card-title">

                        Congestion Analysis

                    </h3>

                    <p>

                        Congestion trends and peak-hour
                        analysis will be displayed here.

                    </p>

                </div>

            </div>

            <br />

            {/* Bottom Section */}

            <div className="grid-2">

                <div className="card">

                    <h3 className="card-title">

                        Recent Alerts

                    </h3>

                    <ul>

                        <li>

                            ⚠ High congestion detected
                            on Route A.

                        </li>

                        <br />

                        <li>

                            ⚠ Traffic volume expected
                            to increase tomorrow.

                        </li>

                        <br />

                        <li>

                            ⚠ One traffic anomaly
                            detected today.

                        </li>

                    </ul>

                </div>

                <div className="card">

                    <h3 className="card-title">

                        System Status

                    </h3>

                    <table>

                        <tbody>

                            <tr>

                                <td>Forecast Model</td>

                                <td className="success">

                                    Active

                                </td>

                            </tr>

                            <tr>

                                <td>Anomaly Detection</td>

                                <td className="success">

                                    Running

                                </td>

                            </tr>

                            <tr>

                                <td>Simulation Engine</td>

                                <td className="success">

                                    Ready

                                </td>

                            </tr>

                            <tr>

                                <td>Optimization Engine</td>

                                <td className="success">

                                    Active

                                </td>

                            </tr>

                        </tbody>

                    </table>

                </div>

            </div>

        </div>

    );

};

export default Dashboard;