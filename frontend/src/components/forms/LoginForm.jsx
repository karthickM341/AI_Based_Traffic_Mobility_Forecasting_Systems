import React, { useState } from "react";
import {
    FaEnvelope,
    FaLock,
    FaSignInAlt,
} from "react-icons/fa";

const LoginForm = ({ onSubmit }) => {

    const [formData, setFormData] = useState({
        email: "",
        password: "",
    });

    const [loading, setLoading] = useState(false);

    const handleChange = (event) => {

        const { name, value } = event.target;

        setFormData((previous) => ({
            ...previous,
            [name]: value,
        }));

    };

    const handleSubmit = async (event) => {

        event.preventDefault();

        if (!formData.email || !formData.password) {

            alert("Please enter email and password.");

            return;

        }

        try {

            setLoading(true);

            if (onSubmit) {

                await onSubmit(formData);

            }

        }

        finally {

            setLoading(false);

        }

    };

    return (

        <form onSubmit={handleSubmit}>

            <label>Email</label>

            <div
                style={{
                    position: "relative",
                    marginBottom: "20px",
                }}
            >

                <FaEnvelope
                    style={{
                        position: "absolute",
                        left: "15px",
                        top: "15px",
                        color: "#1976d2",
                    }}
                />

                <input
                    type="email"
                    name="email"
                    placeholder="Enter email"
                    value={formData.email}
                    onChange={handleChange}
                    style={{
                        paddingLeft: "45px",
                    }}
                />

            </div>

            <label>Password</label>

            <div
                style={{
                    position: "relative",
                    marginBottom: "25px",
                }}
            >

                <FaLock
                    style={{
                        position: "absolute",
                        left: "15px",
                        top: "15px",
                        color: "#1976d2",
                    }}
                />

                <input
                    type="password"
                    name="password"
                    placeholder="Enter password"
                    value={formData.password}
                    onChange={handleChange}
                    style={{
                        paddingLeft: "45px",
                    }}
                />

            </div>

            <button
                className="primary-btn"
                type="submit"
                style={{
                    width: "100%",
                }}
            >

                {

                    loading ?

                    "Signing In..."

                    :

                    <>

                        <FaSignInAlt />

                        {" "}Login

                    </>

                }

            </button>

        </form>

    );

};

export default LoginForm;