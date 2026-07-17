import React from "react";

const Loader = ({
    text = "Loading...",
}) => {

    return (

        <div
            style={{
                display: "flex",
                flexDirection: "column",
                alignItems: "center",
                justifyContent: "center",
                padding: "40px",
            }}
        >

            <div className="loader"></div>

            <p
                style={{
                    marginTop: "15px",
                    color: "#666",
                    fontWeight: "500",
                }}
            >

                {text}

            </p>

        </div>

    );

};

export default Loader;