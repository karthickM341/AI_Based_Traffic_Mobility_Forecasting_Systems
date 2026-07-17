import React from "react";
import { Outlet } from "react-router-dom";

import Navbar from "./Navbar";
import Sidebar from "./Sidebar";

import "../../styles/global.css";

const MainLayout = () => {
    return (
        <div className="layout">

            {/* Sidebar */}
            <Sidebar />

            {/* Main Content */}
            <div className="main-content">

                {/* Navbar */}
                <Navbar />

                {/* Page Content */}
                <main className="page-content">
                    <Outlet />
                </main>

            </div>

        </div>
    );
};

export default MainLayout;