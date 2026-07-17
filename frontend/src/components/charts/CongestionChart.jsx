import React from "react";
import {
    AreaChart,
    Area,
    XAxis,
    YAxis,
    CartesianGrid,
    Tooltip,
    ResponsiveContainer,
} from "recharts";

const CongestionChart = ({ data }) => {

    return (

        <div className="card">

            <h3 className="card-title">

                Traffic Congestion Trend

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

                    <YAxis
                        domain={[0, 100]}
                    />

                    <Tooltip />

                    <Area
                        type="monotone"
                        dataKey="congestion"
                        stroke="#d32f2f"
                        fill="#f8b4b4"
                    />

                </AreaChart>

            </ResponsiveContainer>

        </div>

    );

};

export default CongestionChart;