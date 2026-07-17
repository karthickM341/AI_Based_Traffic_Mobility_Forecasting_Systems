import React, { useEffect, useState } from "react";
import {
    FaBell,
    FaUserCircle,
    FaClock,
    FaSignOutAlt,
} from "react-icons/fa";
import { useNavigate } from "react-router-dom";


const Navbar = () => {

    const navigate = useNavigate();

    const [currentTime, setCurrentTime] = useState(
        new Date()
    );

    useEffect(() => {

        const timer = setInterval(() => {

            setCurrentTime(new Date());

        }, 1000);

        return () => clearInterval(timer);

    }, []);

    const handleLogout = () => {

        localStorage.removeItem("access_token");

        navigate("/");
    };

    return (

        <header className="navbar">

            {/* Left Section */}

            <div className="navbar-left">

                <h2 className="navbar-title">
                    AI Traffic Forecasting & Mobility Optimization Platform
                </h2>

            </div>

            {/* Right Section */}

            <div className="navbar-right">

                {/* Date & Time */}

                <div className="navbar-time">

                    <FaClock />

                    <span>

                        {currentTime.toLocaleDateString()} {" | "}
                        {currentTime.toLocaleTimeString()}

                    </span>

                </div>

                {/* Notification */}

                <button
                    className="icon-button"
                    title="Notifications"
                >
                    <FaBell />
                </button>

                {/* User */}

                <div className="navbar-user">

                    <FaUserCircle className="user-icon" />

                    <div className="user-info">

                        <span className="user-name">
                            Karthick M
                        </span>

                        <small>
                            System Admin
                        </small>

                    </div>

                </div>

                {/* Logout */}

                <button
                    className="logout-button"
                    onClick={handleLogout}
                    title="Logout"
                >
                    <FaSignOutAlt />
                </button>

            </div>

        </header>

    );

};

export default Navbar;