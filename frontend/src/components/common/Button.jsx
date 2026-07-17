import React from "react";

const Button = ({
    children,
    type = "button",
    variant = "primary",
    onClick,
    disabled = false,
    style = {},
}) => {

    const className =
        variant === "secondary"
            ? "secondary-btn"
            : "primary-btn";

    return (

        <button
            type={type}
            className={className}
            onClick={onClick}
            disabled={disabled}
            style={style}
        >

            {children}

        </button>

    );

};

export default Button;