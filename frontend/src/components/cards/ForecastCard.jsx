import React from "react";
import {
    FaChartLine,
    FaArrowUp,
    FaArrowDown,
} from "react-icons/fa";

const ForecastCard = ({
    title,
    predictedValue,
    forecastType,
    trend,
}) => {

    return (

        <div className="card">

            <div
                style={{
                    display: "flex",
                    justifyContent: "space-between",
                    alignItems: "center",
                }}
            >

                <div>

                    <h4
                        style={{
                            marginBottom: "8px",
                        }}
                    >
                        {title}
                    </h4>

                    <h2
                        style={{
                            color: "#1976d2",
                            marginBottom: "8px",
                        }}
                    >
                        {predictedValue}
                    </h2>

                    <p
                        style={{
                            color: "#666",
                            margin: 0,
                        }}
                    >
                        {forecastType}
                    </p>

                </div>

                <div>

                    <FaChartLine
                        size={35}
                        color="#1976d2"
                    />

                </div>

            </div>

            <hr />

            <div
                style={{
                    display: "flex",
                    alignItems: "center",
                    gap: "8px",
                }}
            >

                {

                    trend === "up"

                    ?

                    <FaArrowUp color="green" />

                    :

                    <FaArrowDown color="red" />

                }

                <span>

                    {trend === "up"
                        ? "Traffic Increasing"
                        : "Traffic Decreasing"}

                </span>

            </div>

        </div>

    );

};

export default ForecastCard;