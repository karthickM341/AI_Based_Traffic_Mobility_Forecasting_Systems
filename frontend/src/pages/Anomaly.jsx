import React, { useEffect, useState } from "react";
import {
    FaExclamationTriangle,
    FaBug,
    FaChartLine,
    FaSyncAlt,
} from "react-icons/fa";
import axios from "axios";
import AnomalyChart from "../components/charts/AnomalyChart";
const Anomaly = () => {

    const [summary, setSummary] = useState({

        totalAnomalies: 0,
        trafficSpikes: 0,
        sensorAnomalies: 0,
        eventSurges: 0,

    });

    const [anomalies, setAnomalies] = useState([]);

    const [loading, setLoading] = useState(false);

    useEffect(() => {

        loadAnomalies();

    }, []);

    // ==========================================
    // Load Anomaly Data
    // ==========================================

    const loadAnomalies = async () => {

        try {

            setLoading(true);
            

        const token = localStorage.getItem("access_token");

        const response = await axios.get(
            "http://127.0.0.1:8000/api/anomaly/history",
            {
                headers: {
                    Authorization: `Bearer ${token}`,
                },
            }
        );

            setSummary({

                totalAnomalies: 12,
                trafficSpikes: 5,
                sensorAnomalies: 3,
                eventSurges: 4,

            });

            setAnomalies([

                {
                    id: 1,
                    route: "R001",
                    type: "Traffic Spike",
                    severity: "High",
                    timestamp: "2026-07-15 08:30",
                },

                {
                    id: 2,
                    route: "R008",
                    type: "Sensor Failure",
                    severity: "Medium",
                    timestamp: "2026-07-15 09:15",
                },

                {
                    id: 3,
                    route: "R015",
                    type: "Festival Traffic Surge",
                    severity: "High",
                    timestamp: "2026-07-15 10:00",
                },

                {
                    id: 4,
                    route: "R006",
                    type: "Unexpected Low Traffic",
                    severity: "Low",
                    timestamp: "2026-07-15 11:00",
                },

            ]);

        }

        catch (error) {

            console.error(error);

            alert("Unable to load anomaly data.");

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

                        Traffic Anomaly Detection

                    </h1>

                    <p className="page-subtitle">

                        Detect unusual traffic patterns and monitor anomalies.

                    </p>

                </div>

                <button
                    className="secondary-btn"
                    onClick={loadAnomalies}
                >

                    <FaSyncAlt />

                    {" "}Refresh

                </button>

            </div>

            {/* KPI Cards */}

            <div className="grid-4">

                <div className="kpi-card">

                    <FaExclamationTriangle
                        size={35}
                        color="#d32f2f"
                    />

                    <h4 className="kpi-title">

                        Total Anomalies

                    </h4>

                    <h2 className="kpi-value">

                        {summary.totalAnomalies}

                    </h2>

                </div>

                <div className="kpi-card">

                    <FaChartLine
                        size={35}
                        color="#1976d2"
                    />

                    <h4 className="kpi-title">

                        Traffic Spikes

                    </h4>

                    <h2 className="kpi-value">

                        {summary.trafficSpikes}

                    </h2>

                </div>

                <div className="kpi-card">

                    <FaBug
                        size={35}
                        color="#f57c00"
                    />

                    <h4 className="kpi-title">

                        Sensor Issues

                    </h4>

                    <h2 className="kpi-value">

                        {summary.sensorAnomalies}

                    </h2>

                </div>

                <div className="kpi-card">

                    <FaChartLine
                        size={35}
                        color="#2e7d32"
                    />

                    <h4 className="kpi-title">

                        Event Surges

                    </h4>

                    <h2 className="kpi-value">

                        {summary.eventSurges}

                    </h2>

                </div>

            </div>

            <br />

            {/* Table */}

            <div className="card">

                <h3 className="card-title">

                    Detected Anomalies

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

                                    <th>Anomaly Type</th>

                                    <th>Severity</th>

                                    <th>Detected Time</th>

                                </tr>

                            </thead>

                            <tbody>

                                {

                                    anomalies.length === 0 ?

                                    (

                                        <tr>

                                            <td
                                                colSpan="4"
                                                style={{
                                                    textAlign: "center",
                                                }}
                                            >

                                                No anomalies detected.

                                            </td>

                                        </tr>

                                    )

                                    :

                                    (

                                        anomalies.map((item) => (

                                            <tr key={item.id}>

                                                <td>

                                                    {item.route}

                                                </td>

                                                <td>

                                                    {item.type}

                                                </td>

                                                <td
                                                    className={
                                                        item.severity === "High"
                                                            ? "danger"
                                                            : item.severity === "Medium"
                                                            ? "warning"
                                                            : "success"
                                                    }
                                                >

                                                    {item.severity}

                                                </td>

                                                <td>

                                                    {item.timestamp}

                                                </td>

                                            </tr>

                                        ))

                                    )

                                }

                            </tbody>

                        </table>

                    )

                }

            </div>

        </div>

    );

};

export default Anomaly;