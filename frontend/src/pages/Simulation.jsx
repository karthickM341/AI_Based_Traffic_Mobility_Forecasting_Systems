import React, { useState } from "react";
import {
    FaPlay,
    FaRoad,
    FaCloudRain,
    FaCarCrash,
    FaUsers,
    FaCalendarAlt,
} from "react-icons/fa";
import axios from "axios";

const Simulation = () => {

    const [scenario, setScenario] = useState("road_closure");

    const [routeId, setRouteId] = useState("");

    const [loading, setLoading] = useState(false);

    const [result, setResult] = useState(null);

    // ==========================================
    // Run Simulation
    // ==========================================

    const runSimulation = async () => {

        if (!routeId.trim()) {

            alert("Please enter a Route ID.");

            return;

        }

        try {

            setLoading(true);

            const token = localStorage.getItem("access_token");

            const response = await axios.post(
                "http://127.0.0.1:8000/api/simulation/run",
                {
                    scenario: scenario,
                    route_id: routeId,
                },
                {
                    headers: {
                        Authorization: `Bearer ${token}`,
                    },
                }
            );


            setResult({

                scenario: scenario,

                congestion: "High",

                delay: "18 Minutes",

                travelTime: "42 Minutes",

                recommendation:
                    "Redirect traffic through Route C to reduce congestion.",

            });

        }

        catch (error) {

            console.error(error);
            
            alert("Simulation failed.");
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

                        Scenario Simulation

                    </h1>

                    <p className="page-subtitle">

                        Simulate real-world traffic scenarios and analyze their impact.

                    </p>

                </div>

            </div>

            {/* Configuration */}

            <div className="card">

                <h3 className="card-title">

                    Simulation Settings

                </h3>

                <div className="grid-2">

                    <div>

                        <label>

                            Simulation Scenario

                        </label>

                        <select
                            value={scenario}
                            onChange={(e) =>
                                setScenario(e.target.value)
                            }
                        >

                            <option value="road_closure">

                                Road Closure

                            </option>

                            <option value="heavy_rain">

                                Heavy Rain

                            </option>

                            <option value="festival">

                                Festival Event

                            </option>

                            <option value="accident">

                                Accident

                            </option>

                            <option value="increased_vehicle_load">

                                Increased Vehicle Load

                            </option>

                        </select>

                    </div>

                    <div>

                        <label>

                            Route ID

                        </label>

                        <input
                            type="text"
                            placeholder="Example : R001"
                            value={routeId}
                            onChange={(e) =>
                                setRouteId(e.target.value)
                            }
                        />

                    </div>

                </div>

                <br />

                <button
                    className="primary-btn"
                    onClick={runSimulation}
                >

                    <FaPlay />

                    {" "}Run Simulation

                </button>

            </div>

            <br />

            {/* Scenario Cards */}

            <div className="grid-4">

                <div className="kpi-card">

                    <FaRoad
                        size={35}
                        color="#1976d2"
                    />

                    <h4 className="kpi-title">

                        Road Closure

                    </h4>

                </div>

                <div className="kpi-card">

                    <FaCloudRain
                        size={35}
                        color="#42a5f5"
                    />

                    <h4 className="kpi-title">

                        Heavy Rain

                    </h4>

                </div>

                <div className="kpi-card">

                    <FaCalendarAlt
                        size={35}
                        color="#ff9800"
                    />

                    <h4 className="kpi-title">

                        Festival

                    </h4>

                </div>

                <div className="kpi-card">

                    <FaCarCrash
                        size={35}
                        color="#d32f2f"
                    />

                    <h4 className="kpi-title">

                        Accident

                    </h4>

                </div>

            </div>

            <br />

            {/* Result */}

            <div className="card">

                <h3 className="card-title">

                    Simulation Result

                </h3>

                {

                    loading ?

                    (

                        <div className="loader"></div>

                    )

                    :

                    result ?

                    (

                        <table>

                            <tbody>

                                <tr>

                                    <td>

                                        Scenario

                                    </td>

                                    <td>

                                        {result.scenario}

                                    </td>

                                </tr>

                                <tr>

                                    <td>

                                        Estimated Congestion

                                    </td>

                                    <td className="danger">

                                        {result.congestion}

                                    </td>

                                </tr>

                                <tr>

                                    <td>

                                        Estimated Delay

                                    </td>

                                    <td>

                                        {result.delay}

                                    </td>

                                </tr>

                                <tr>

                                    <td>

                                        Estimated Travel Time

                                    </td>

                                    <td>

                                        {result.travelTime}

                                    </td>

                                </tr>

                                <tr>

                                    <td>

                                        AI Recommendation

                                    </td>

                                    <td className="success">

                                        {result.recommendation}

                                    </td>

                                </tr>

                            </tbody>

                        </table>

                    )

                    :

                    (

                        <p>

                            Run a simulation to view the estimated traffic impact.

                        </p>

                    )

                }

            </div>

        </div>

    );

};

export default Simulation;