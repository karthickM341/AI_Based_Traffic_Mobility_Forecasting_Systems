import React, { useState } from "react";
import {
    FaPlay,
    FaBrain,
    FaChartLine,
    FaSyncAlt,
} from "react-icons/fa";
import axios from "axios";
import AccuracyChart from "../components/charts/AccuracyChart";
import ForecastCard from "../components/cards/ForecastCard";
import Kpi from "../components/cards/Kpi";
const Forecasting = () => {

    const [model, setModel] = useState("prophet");

    const [forecastType, setForecastType] = useState("hourly");

    const [routeId, setRouteId] = useState("");

    const [loading, setLoading] = useState(false);

    const [forecastResult, setForecastResult] = useState([]);

    // ==========================================
    // Train Model
    // ==========================================

    const trainModel = async () => {

        try {

            setLoading(true);

            /*
                POST /api/forecast/train

                axios.post(...)
            */

            alert(model.toUpperCase() + " model trained successfully.");

        }

        catch (error) {

            console.log(error);

        }

        finally {

            setLoading(false);

        }

    };

    // ==========================================
    // Generate Forecast
    // ==========================================

    const generateForecast = async () => {

        try {

            setLoading(true);

            /*
                POST /api/forecast/generate

                axios.post(...)
            */

            // Temporary Data

            setForecastResult([

                {
                    timestamp: "2026-07-16 08:00",
                    predicted_volume: 520,
                    congestion: "Medium",
                },

                {
                    timestamp: "2026-07-16 09:00",
                    predicted_volume: 735,
                    congestion: "High",
                },

                {
                    timestamp: "2026-07-16 10:00",
                    predicted_volume: 610,
                    congestion: "Medium",
                },

                {
                    timestamp: "2026-07-16 11:00",
                    predicted_volume: 420,
                    congestion: "Low",
                },

            ]);

        }

        catch (error) {

            console.log(error);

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

                        Traffic Forecasting

                    </h1>

                    <p className="page-subtitle">

                        Train forecasting models and generate future traffic predictions.

                    </p>

                </div>

            </div>

            {/* Forecast Configuration */}

            <div className="card">

                <h3 className="card-title">

                    Forecast Settings

                </h3>

                <div className="grid-3">

                    <div>

                        <label>

                            Forecast Model

                        </label>

                        <select
                            value={model}
                            onChange={(e) =>
                                setModel(e.target.value)
                            }
                        >

                            <option value="prophet">

                                Prophet

                            </option>

                            <option value="arima">

                                ARIMA

                            </option>

                            <option value="regression">

                                Regression

                            </option>

                            <option value="lstm">

                                LSTM

                            </option>

                        </select>

                    </div>

                    <div>

                        <label>

                            Forecast Type

                        </label>

                        <select
                            value={forecastType}
                            onChange={(e) =>
                                setForecastType(e.target.value)
                            }
                        >

                            <option value="hourly">

                                Next 24 Hours

                            </option>

                            <option value="daily">

                                Next 7 Days

                            </option>

                            <option value="peak_hour">

                                Peak Hour

                            </option>

                        </select>

                    </div>

                    <div>

                        <label>

                            Route ID

                        </label>

                        <input
                            type="text"
                            placeholder="Example: R001"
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
                    onClick={trainModel}
                >

                    <FaBrain />

                    {" "}Train Model

                </button>

                {" "}

                <button
                    className="primary-btn"
                    onClick={generateForecast}
                >

                    <FaChartLine />

                    {" "}Generate Forecast

                </button>

                {" "}

                <button
                    className="secondary-btn"
                    onClick={() =>
                        setForecastResult([])
                    }
                >

                    <FaSyncAlt />

                    {" "}Reset

                </button>

            </div>

            <br />

            {/* Forecast Results */}

            <div className="card">

                <h3 className="card-title">

                    Forecast Results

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

                                    <th>Timestamp</th>

                                    <th>Predicted Traffic</th>

                                    <th>Congestion</th>

                                </tr>

                            </thead>

                            <tbody>

                                {

                                    forecastResult.length === 0 ?

                                    (

                                        <tr>

                                            <td
                                                colSpan="3"
                                                style={{
                                                    textAlign:"center"
                                                }}
                                            >

                                                No forecast generated.

                                            </td>

                                        </tr>

                                    )

                                    :

                                    (

                                        forecastResult.map((item,index)=>(

                                            <tr key={index}>

                                                <td>

                                                    {item.timestamp}

                                                </td>

                                                <td>

                                                    {item.predicted_volume}

                                                </td>

                                                <td>

                                                    {item.congestion}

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

export default Forecasting;