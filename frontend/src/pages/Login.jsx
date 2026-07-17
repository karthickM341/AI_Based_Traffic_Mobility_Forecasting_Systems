import React, { useState } from "react";
import { useNavigate } from "react-router-dom";
import { FaEnvelope, FaLock, FaSignInAlt } from "react-icons/fa";
import axios from "axios";

const Login = () => {

    const navigate = useNavigate();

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

            /*
                Backend API Integration

                POST /api/auth/login

                axios.post(...)
            */

            // Temporary Login

            const response = await axios.post(
                "http://127.0.0.1:8000/api/auth/login",
                {
                    email: formData.email,
                    password: formData.password,
                }
            );

            localStorage.setItem(
                "access_token",
                response.data.access_token
                );

            alert("Login Successful");

            navigate("/dashboard");

        } catch (error) {

            if (error.response) {

                alert(error.response.data.detail);

            } else {

                alert("Unable to connect to server.");

            }

            console.error(error);

        } finally {

            setLoading(false);

        }

    };

    return (

        <div className="login-container">

            <div className="login-card">

                <h1 className="login-title">
                    AI Traffic Forecasting
                </h1>

                <p
                    style={{
                        textAlign: "center",
                        marginBottom: "25px",
                        color: "#666",
                    }}
                >
                    Mobility Optimization Platform
                </p>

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
                                top: "15px",
                                left: "15px",
                                color: "#1976d2",
                            }}
                        />

                        <input
                            type="email"
                            name="email"
                            placeholder="Enter email"
                            value={formData.email}
                            onChange={handleChange}
                            style={{ paddingLeft: "45px" }}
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
                                top: "15px",
                                left: "15px",
                                color: "#1976d2",
                            }}
                        />

                        <input
                            type="password"
                            name="password"
                            placeholder="Enter password"
                            value={formData.password}
                            onChange={handleChange}
                            style={{ paddingLeft: "45px" }}
                        />

                    </div>

                    <button
                        className="primary-btn"
                        type="submit"
                        style={{
                            width: "100%",
                        }}
                    >

                        {loading ? (
                            "Signing In..."
                        ) : (
                            <>
                                <FaSignInAlt
                                    style={{
                                        marginRight: "10px",
                                    }}
                                />
                                Login
                            </>
                        )}

                    </button>

                </form>

            </div>

        </div>

    );

};

export default Login;