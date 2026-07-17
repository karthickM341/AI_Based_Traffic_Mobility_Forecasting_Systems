import React, { useEffect, useState } from "react";
import {
    FaRoute,
    FaClock,
    FaRoad,
    FaSyncAlt,
    FaRobot,
} from "react-icons/fa";
import axios from "axios";

const Optimization = () => {

    const [recommendations, setRecommendations] = useState([]);

    const [loading, setLoading] = useState(false);

    useEffect(() => {

        loadRecommendations();

    }, []);

    // ==========================================
    // Load Recommendations
    // ==========================================

    const loadRecommendations = async () => {

        try {

            setLoading(true);

            const token = localStorage.getItem("access_token");

            const response = await axios.get(
                "http://127.0.0.1:8000/api/optimization/recommendation",
                {
                    headers: {
                        Authorization: `Bearer ${token}`,
                    },
                }
            );

            setRecommendations([

                {
                    id: 1,
                    route: "R001",
                    type: "Alternative Route",
                    recommendation: "Use Route C to reduce congestion.",
                    time_saved: "15 Minutes",
                    reduction: "28%",
                },

                {
                    id: 2,
                    route: "R005",
                    type: "Best Travel Time",
                    recommendation: "Travel after 10:00 PM.",
                    time_saved: "22 Minutes",
                    reduction: "35%",
                },

                {
                    id: 3,
                    route: "R010",
                    type: "Load Balancing",
                    recommendation: "Redirect vehicles to Route B.",
                    time_saved: "12 Minutes",
                    reduction: "20%",
                },

            ]);

        }

        catch (error) {

            console.error(error);

            alert("Unable to load optimization recommendations.");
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

                        Mobility Optimization

                    </h1>

                    <p className="page-subtitle">

                        AI-generated travel recommendations and route optimization.

                    </p>

                </div>

                <button
                    className="secondary-btn"
                    onClick={loadRecommendations}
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

                        Alternative Routes

                    </h4>

                    <h2 className="kpi-value">

                        18

                    </h2>

                </div>

                <div className="kpi-card">

                    <FaClock
                        size={35}
                        color="#2e7d32"
                    />

                    <h4 className="kpi-title">

                        Avg Time Saved

                    </h4>

                    <h2 className="kpi-value">

                        18 Min

                    </h2>

                </div>

                <div className="kpi-card">

                    <FaRoad
                        size={35}
                        color="#f57c00"
                    />

                    <h4 className="kpi-title">

                        Load Balanced Routes

                    </h4>

                    <h2 className="kpi-value">

                        12

                    </h2>

                </div>

                <div className="kpi-card">

                    <FaRobot
                        size={35}
                        color="#7b1fa2"
                    />

                    <h4 className="kpi-title">

                        AI Recommendations

                    </h4>

                    <h2 className="kpi-value">

                        {recommendations.length}

                    </h2>

                </div>

            </div>

            <br />

            {/* Recommendations Table */}

            <div className="card">

                <h3 className="card-title">

                    AI Mobility Recommendations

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

                                    <th>Recommendation Type</th>

                                    <th>Recommendation</th>

                                    <th>Time Saved</th>

                                    <th>Congestion Reduction</th>

                                </tr>

                            </thead>

                            <tbody>

                                {

                                    recommendations.length === 0 ?

                                    (

                                        <tr>

                                            <td
                                                colSpan="5"
                                                style={{
                                                    textAlign: "center",
                                                }}
                                            >

                                                No recommendations available.

                                            </td>

                                        </tr>

                                    )

                                    :

                                    (

                                        recommendations.map((item) => (

                                            <tr key={item.id}>

                                                <td>

                                                    {item.route}

                                                </td>

                                                <td>

                                                    {item.type}

                                                </td>

                                                <td>

                                                    {item.recommendation}

                                                </td>

                                                <td className="success">

                                                    {item.time_saved}

                                                </td>

                                                <td className="info">

                                                    {item.reduction}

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

export default Optimization;