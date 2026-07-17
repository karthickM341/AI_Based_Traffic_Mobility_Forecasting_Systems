import React, { useState } from "react";
import {
    FaUser,
    FaLock,
    FaBell,
    FaServer,
    FaSave,
    FaSignOutAlt,
} from "react-icons/fa";
import { useNavigate } from "react-router-dom";
import axios from "axios";

const Settings = () => {

    const navigate = useNavigate();

    const [profile, setProfile] = useState({

        fullName: "Administrator",
        email: "admin@trafficai.com",
        role: "System Admin",

    });

    const [password, setPassword] = useState({

        currentPassword: "",
        newPassword: "",
        confirmPassword: "",

    });

    const [notifications, setNotifications] = useState({

        congestionAlerts: true,
        anomalyAlerts: true,
        forecastReports: true,

    });

    // ==========================================
    // Profile
    // ==========================================

    const handleProfileChange = (event) => {

        const { name, value } = event.target;

        setProfile({

            ...profile,

            [name]: value,

        });

    };

    // ==========================================
    // Password
    // ==========================================

    const handlePasswordChange = (event) => {

        const { name, value } = event.target;

        setPassword({

            ...password,

            [name]: value,

        });

    };

    // ==========================================
    // Notification
    // ==========================================

    const handleNotification = (event) => {

        const { name, checked } = event.target;

        setNotifications({

            ...notifications,

            [name]: checked,

        });

    };

    // ==========================================
    // Save
    // ==========================================

    const saveSettings = async () => {

    try {

        const token = localStorage.getItem("access_token");

        await axios.put(
            "http://127.0.0.1:8000/api/auth/profile",
            {
                full_name: profile.fullName
            },
            {
                headers: {
                    Authorization: `Bearer ${token}`
                }
            }
        );

        alert("Profile updated.");

    }

    catch (error) {

        console.error(error);

    }

};

    // ==========================================
    // Logout
    // ==========================================

    const logout = () => {

        localStorage.removeItem("access_token");

        navigate("/");

    };

    return (

        <div>

            <div className="page-header">

                <div>

                    <h1 className="page-title">

                        Settings

                    </h1>

                    <p className="page-subtitle">

                        Manage profile, password and application preferences.

                    </p>

                </div>

            </div>

            {/* Profile */}

            <div className="card">

                <h3 className="card-title">

                    <FaUser /> Profile

                </h3>

                <div className="grid-2">

                    <div>

                        <label>

                            Full Name

                        </label>

                        <input
                            type="text"
                            name="fullName"
                            value={profile.fullName}
                            onChange={handleProfileChange}
                        />

                    </div>

                    <div>

                        <label>

                            Email

                        </label>

                        <input
                            type="email"
                            name="email"
                            value={profile.email}
                            onChange={handleProfileChange}
                        />

                    </div>

                </div>

                <label>

                    Role

                </label>

                <input
                    type="text"
                    value={profile.role}
                    disabled
                />

            </div>

            <br />

            {/* Password */}

            <div className="card">

                <h3 className="card-title">

                    <FaLock /> Change Password

                </h3>

                <input
                    type="password"
                    name="currentPassword"
                    placeholder="Current Password"
                    value={password.currentPassword}
                    onChange={handlePasswordChange}
                />

                <input
                    type="password"
                    name="newPassword"
                    placeholder="New Password"
                    value={password.newPassword}
                    onChange={handlePasswordChange}
                />

                <input
                    type="password"
                    name="confirmPassword"
                    placeholder="Confirm Password"
                    value={password.confirmPassword}
                    onChange={handlePasswordChange}
                />

            </div>

            <br />

            {/* Notifications */}

            <div className="card">

                <h3 className="card-title">

                    <FaBell /> Notification Preferences

                </h3>

                <label>

                    <input
                        type="checkbox"
                        name="congestionAlerts"
                        checked={notifications.congestionAlerts}
                        onChange={handleNotification}
                    />

                    Enable Congestion Alerts

                </label>

                <br />

                <br />

                <label>

                    <input
                        type="checkbox"
                        name="anomalyAlerts"
                        checked={notifications.anomalyAlerts}
                        onChange={handleNotification}
                    />

                    Enable Anomaly Alerts

                </label>

                <br />

                <br />

                <label>

                    <input
                        type="checkbox"
                        name="forecastReports"
                        checked={notifications.forecastReports}
                        onChange={handleNotification}
                    />

                    Receive Forecast Reports

                </label>

            </div>

            <br />

            {/* System */}

            <div className="card">

                <h3 className="card-title">

                    <FaServer /> System Information

                </h3>

                <table>

                    <tbody>

                        <tr>

                            <td>Application</td>

                            <td>AI Traffic Forecasting Platform</td>

                        </tr>

                        <tr>

                            <td>Version</td>

                            <td>1.0.0</td>

                        </tr>

                        <tr>

                            <td>Backend</td>

                            <td>FastAPI</td>

                        </tr>

                        <tr>

                            <td>Frontend</td>

                            <td>React</td>

                        </tr>

                        <tr>

                            <td>Database</td>

                            <td>MySQL</td>

                        </tr>

                    </tbody>

                </table>

            </div>

            <br />

            {/* Actions */}

            <div
                style={{
                    display: "flex",
                    gap: "15px",
                }}
            >

                <button
                    className="primary-btn"
                    onClick={saveSettings}
                >

                    <FaSave />

                    {" "}Save Settings

                </button>

                <button
                    className="secondary-btn"
                    onClick={logout}
                >

                    <FaSignOutAlt />

                    {" "}Logout

                </button>

            </div>

        </div>

    );

};

export default Settings;