import React from "react";
import { NavLink, useNavigate } from "react-router-dom";

import {
    FaTachometerAlt,
    FaRoad,
    FaChartLine,
    FaTrafficLight,
    FaRoute,
    FaExclamationTriangle,
    FaFlask,
    FaFileAlt,
    FaSignOutAlt,
} from "react-icons/fa"

import {
    FaChartBar,
    FaCog,
} from "react-icons/fa";

const Sidebar = () => {

    const navigate = useNavigate();

    const handleLogout = () => {

        localStorage.removeItem("access_token");

        navigate("/");
    };

    return (

        <aside className="sidebar">

            {/* Logo */}

            <div className="sidebar-logo">

                <h2>Traffic AI</h2>

            </div>

            {/* Navigation */}

            <nav className="sidebar-menu">

                <NavLink
                    to="/dashboard"
                    className={({ isActive }) =>
                        isActive ? "menu-item active" : "menu-item"
                    }
                >
                    <FaTachometerAlt />
                    <span>Dashboard</span>
                </NavLink>

                <NavLink
                    to="/traffic"
                    className={({ isActive }) =>
                        isActive ? "menu-item active" : "menu-item"
                    }
                >
                    <FaRoad />
                    <span>Traffic</span>
                </NavLink>

                <NavLink
                    to="/forecasting"
                    className={({ isActive }) =>
                        isActive ? "menu-item active" : "menu-item"
                    }
                >
                    <FaChartLine />
                    <span>Forecasting</span>
                </NavLink>

                <NavLink
                    to="/congestion"
                    className={({ isActive }) =>
                        isActive ? "menu-item active" : "menu-item"
                    }
                >
                    <FaTrafficLight />
                    <span>Congestion</span>
                </NavLink>

                <NavLink
                    to="/optimization"
                    className={({ isActive }) =>
                        isActive ? "menu-item active" : "menu-item"
                    }
                >
                    <FaRoute />
                    <span>Optimization</span>
                </NavLink>

                <NavLink
                    to="/anomaly"
                    className={({ isActive }) =>
                        isActive ? "menu-item active" : "menu-item"
                    }
                >
                    <FaExclamationTriangle />
                    <span>Anomaly</span>
                </NavLink>

                <NavLink
                    to="/simulation"
                    className={({ isActive }) =>
                        isActive ? "menu-item active" : "menu-item"
                    }
                >
                    <FaFlask />
                    <span>Simulation</span>
                </NavLink>

                <NavLink
                    to="/analytics"
                    className={({ isActive }) =>
                        isActive ? "menu-item active" : "menu-item"
                    }
                >
                    <FaChartBar />
                    <span>Analytics</span>
                </NavLink>

                <NavLink
                    to="/settings"
                    className={({ isActive }) =>
                        isActive ? "menu-item active" : "menu-item"
                    }
                >
                    <FaCog />
                    <span>Settings</span>
                </NavLink>

                <NavLink
                    to="/reports"
                    className={({ isActive }) =>
                        isActive ? "menu-item active" : "menu-item"
                    }
                >
                    <FaFileAlt />
                    <span>Reports</span>
                </NavLink>

            </nav>

            {/* Logout */}

            <div className="sidebar-footer">

                <button
                    className="logout-btn"
                    onClick={handleLogout}
                >
                    <FaSignOutAlt />
                    <span>Logout</span>
                </button>

            </div>

        </aside>

    );

};

export default Sidebar;