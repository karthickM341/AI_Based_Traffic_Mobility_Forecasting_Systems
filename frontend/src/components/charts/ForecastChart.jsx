import React from "react";
import {
    LineChart,
    Line,
    XAxis,
    YAxis,
    CartesianGrid,
    Tooltip,
    ResponsiveContainer,
    Legend,
} from "recharts";

const ForecastChart = ({ data }) => {

    return (

        <div className="card">

            <h3 className="card-title">

                Traffic Forecast

            </h3>

            <ResponsiveContainer
                width="100%"
                height={320}
            >

                <LineChart
                    data={data}
                >

                    <CartesianGrid strokeDasharray="3 3" />

                    <XAxis
                        dataKey="time"
                    />

                    <YAxis />

                    <Tooltip />

                    <Legend />

                    <Line
                        type="monotone"
                        dataKey="actual"
                        stroke="#1976d2"
                        strokeWidth={3}
                        name="Actual Traffic"
                    />

                    <Line
                        type="monotone"
                        dataKey="predicted"
                        stroke="#2e7d32"
                        strokeWidth={3}
                        strokeDasharray="5 5"
                        name="Predicted Traffic"
                    />

                </LineChart>

            </ResponsiveContainer>

        </div>

    );

};

export default ForecastChart;