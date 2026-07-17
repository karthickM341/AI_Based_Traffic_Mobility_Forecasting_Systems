import React, { useEffect, useState } from "react";
import {
    FaTrafficLight,
    FaExclamationTriangle,
    FaRoute,
    FaSyncAlt,
} from "react-icons/fa";
import axios from "axios";
import AnomalyChart from "../components/charts/AnomalyChart";

const Congestion = () => {

    const [summary, setSummary] = useState({

        totalRoutes: 0,
        averageCongestion: 0,
        highCongestionRoutes: 0,
        mediumCongestionRoutes: 0,
        lowCongestionRoutes: 0,

    });

    const [alerts, setAlerts] = useState([]);

    const [highRoutes, setHighRoutes] = useState([]);

    const [loading, setLoading] = useState(false);

    useEffect(() => {

        loadCongestionData();

    }, []);

    // ==========================================
    // Load Congestion Data
    // ==========================================

    const loadCongestionData = async () => {

        try {

            setLoading(true);


            const token = localStorage.getItem("access_token");

            const response = await axios.get(
                "http://127.0.0.1:8000/api/congestion/summary",
                {
                    headers: {
                        Authorization: `Bearer ${token}`,
                    },
                }
            );

            setSummary(response.data);

            setAlerts([

                {
                    id: 1,
                    route: "R001",
                    message: "High congestion expected between 8 AM - 10 AM",
                },

                {
                    id: 2,
                    route: "R007",
                    message: "Traffic volume expected to increase by 35%",
                },

            ]);

            setHighRoutes([

                {
                    route: "R001",
                    location: "Downtown",
                    congestion: "High",
                    speed: "28 km/h",
                },

                {
                    route: "R007",
                    location: "City Center",
                    congestion: "High",
                    speed: "25 km/h",
                },

                {
                    route: "R014",
                    location: "Airport Road",
                    congestion: "High",
                    speed: "30 km/h",
                },

            ]);

        }

        catch (error) {

            console.error(error);

            alert("Unable to load congestion data.");
        }

        finally {

            setLoading(false);

        }

    };

    return (

        <div>

            {/* Header */}

            <div className="page-header">

                <div>

                    <h1 className="page-title">

                        Congestion Prediction

                    </h1>

                    <p className="page-subtitle">

                        Monitor traffic congestion and AI-generated alerts.

                    </p>

                </div>

                <button
                    className="secondary-btn"
                    onClick={loadCongestionData}
                >

                    <FaSyncAlt />

                    {" "}Refresh

                </button>

            </div>

            {/* KPI Cards */}

            <div className="grid-4">

                <div className="kpi-card">

                    <FaRoute
                        size={35}
                        color="#1976d2"
                    />

                    <h4 className="kpi-title">

                        Total Routes

                    </h4>

                    <h2 className="kpi-value">

                        {summary.totalRoutes}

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

                        {summary.averageCongestion}%

                    </h2>

                </div>

                <div className="kpi-card">

                    <FaExclamationTriangle
                        size={35}
                        color="#f57c00"
                    />

                    <h4 className="kpi-title">

                        High Risk Routes

                    </h4>

                    <h2 className="kpi-value">

                        {summary.highCongestionRoutes}

                    </h2>

                </div>

                <div className="kpi-card">

                    <FaTrafficLight
                        size={35}
                        color="#2e7d32"
                    />

                    <h4 className="kpi-title">

                        Low Congestion

                    </h4>

                    <h2 className="kpi-value">

                        {summary.lowCongestionRoutes}

                    </h2>

                </div>

            </div>

            <br />

            {/* Alerts */}

            <div className="card">

                <h3 className="card-title">

                    Traffic Alerts

                </h3>

                {

                    alerts.length === 0 ?

                        (

                            <p>No alerts available.</p>

                        )

                        :

                        (

                            alerts.map((alert) => (

                                <div
                                    key={alert.id}
                                    style={{
                                        padding: "12px",
                                        marginBottom: "12px",
                                        borderLeft: "5px solid #f57c00",
                                        background: "#fff8e1",
                                        borderRadius: "6px",
                                    }}
                                >

                                    <strong>

                                        {alert.route}

                                    </strong>

                                    <br />

                                    {alert.message}

                                </div>

                            ))

                        )

                }

            </div>

            <br />

            {/* High Congestion Routes */}

            <div className="card">

                <h3 className="card-title">

                    High Congestion Routes

                </h3>

                {

                    loading ?

                    (

                        <div className="loader"></div>

                    )

                    :

                    (

                        <table>

                            <thead>

                                <tr>

                                    <th>Route</th>

                                    <th>Location</th>

                                    <th>Congestion</th>

                                    <th>Average Speed</th>

                                </tr>

                            </thead>

                            <tbody>

                                {

                                    highRoutes.map((route,index)=>(

                                        <tr key={index}>

                                            <td>

                                                {route.route}

                                            </td>

                                            <td>

                                                {route.location}

                                            </td>

                                            <td className="danger">

                                                {route.congestion}

                                            </td>

                                            <td>

                                                {route.speed}

                                            </td>

                                        </tr>

                                    ))

                                }

                            </tbody>

                        </table>

                    )

                }

            </div>

        </div>

    );

};

export default Congestion;