import React from "react";

const Kpi = ({
    icon,
    title,
    value,
    color = "#1976d2",
}) => {

    return (

        <div className="kpi-card">

            <div
                style={{
                    marginBottom: "15px",
                }}
            >

                {React.cloneElement(icon, {
                    size: 35,
                    color: color,
                })}

            </div>

            <h4 className="kpi-title">

                {title}

            </h4>

            <h2 className="kpi-value">

                {value}

            </h2>

        </div>

    );

};

export default Kpi;