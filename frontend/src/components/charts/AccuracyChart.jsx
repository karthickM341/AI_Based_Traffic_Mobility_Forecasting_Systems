import React from "react";
import {
    LineChart,
    Line,
    XAxis,
    YAxis,
    CartesianGrid,
    Tooltip,
    ResponsiveContainer,
} from "recharts";

const AccuracyChart = ({ data }) => {

    return (

        <div className="card">

            <h3 className="card-title">

                Forecast Accuracy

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
                        dataKey="month"
                    />

                    <YAxis
                        domain={[80, 100]}
                    />

                    <Tooltip />

                    <Line
                        type="monotone"
                        dataKey="accuracy"
                        stroke="#1976d2"
                        strokeWidth={3}
                    />

                </LineChart>

            </ResponsiveContainer>

        </div>

    );

};

export default AccuracyChart;