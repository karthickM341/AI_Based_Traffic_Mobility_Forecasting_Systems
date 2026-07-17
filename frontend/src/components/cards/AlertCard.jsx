import React from "react";
import {
    FaExclamationTriangle,
    FaInfoCircle,
    FaCheckCircle,
} from "react-icons/fa";

const AlertCard = ({
    type = "warning",
    title,
    message,
}) => {

    const getIcon = () => {

        switch (type) {

            case "success":

                return (
                    <FaCheckCircle
                        color="#2e7d32"
                        size={28}
                    />
                );

            case "info":

                return (
                    <FaInfoCircle
                        color="#1976d2"
                        size={28}
                    />
                );

            default:

                return (
                    <FaExclamationTriangle
                        color="#f57c00"
                        size={28}
                    />
                );

        }

    };

    return (

        <div className="card">

            <div
                style={{
                    display: "flex",
                    alignItems: "center",
                    gap: "15px",
                }}
            >

                {getIcon()}

                <div>

                    <h4
                        style={{
                            marginBottom: "5px",
                        }}
                    >

                        {title}

                    </h4>

                    <p
                        style={{
                            margin: 0,
                            color: "#666",
                        }}
                    >

                        {message}

                    </p>

                </div>

            </div>

        </div>

    );

};

export default AlertCard;