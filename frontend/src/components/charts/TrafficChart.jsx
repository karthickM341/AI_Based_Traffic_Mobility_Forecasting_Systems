import React from "react";
import {
    AreaChart,
    Area,
    XAxis,
    YAxis,
    CartesianGrid,
    Tooltip,
    ResponsiveContainer,
    Legend,
} from "recharts";

const TrafficChart = ({ data }) => {

    return (

        <div className="card">

            <h3 className="card-title">

                Traffic Volume Trend

            </h3>

            <ResponsiveContainer
                width="100%"
                height={320}
            >

                <AreaChart
                    data={data}
                >

                    <CartesianGrid strokeDasharray="3 3" />

                    <XAxis
                        dataKey="time"
                    />

                    <YAxis />

                    <Tooltip />

                    <Legend />

                    <Area
                        type="monotone"
                        dataKey="vehicleCount"
                        stroke="#1976d2"
                        fill="#90caf9"
                        strokeWidth={3}
                        name="Vehicle Count"
                    />

                </AreaChart>

            </ResponsiveContainer>

        </div>

    );

};

export default TrafficChart;