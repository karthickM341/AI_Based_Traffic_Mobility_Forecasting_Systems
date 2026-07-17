import React, { useEffect, useState } from "react";
import {
    FaUpload,
    FaSearch,
    FaSyncAlt,
    FaTrash,
} from "react-icons/fa";
import axios from "axios";
import TrafficChart from "../components/charts/TrafficChart";
import UploadForm from "../components/forms/UploadForm";

const Traffic = () => {

    const [trafficData, setTrafficData] = useState([]);

    const [search, setSearch] = useState("");

    const [selectedFile, setSelectedFile] = useState(null);

    useEffect(() => {

        loadTrafficData();

    }, []);

    // ==========================================
    // Load Traffic Records
    // ==========================================

    const loadTrafficData = async () => {

        try {

            

            setTrafficData([

                {
                    id: 1,
                    route_id: "R001",
                    timestamp: "2026-07-15 08:00",
                    vehicle_count: 520,
                    average_speed: 48,
                    congestion_level: "Medium",
                },

                {
                    id: 2,
                    route_id: "R002",
                    timestamp: "2026-07-15 09:00",
                    vehicle_count: 760,
                    average_speed: 31,
                    congestion_level: "High",
                },

                {
                    id: 3,
                    route_id: "R003",
                    timestamp: "2026-07-15 10:00",
                    vehicle_count: 280,
                    average_speed: 67,
                    congestion_level: "Low",
                },

            ]);

        }

        catch (error) {

            console.log(error);

        }

    };

    // ==========================================
    // File Selection
    // ==========================================

    const handleFileChange = (event) => {

        setSelectedFile(event.target.files[0]);

    };

    // ==========================================
    // Upload Dataset
    // ==========================================

    const handleUpload = async () => {

        if (!selectedFile) {

            alert("Please select a dataset.");

            return;

        }

        try {

            /*
                POST /api/traffic/upload
            */

            alert("Dataset uploaded successfully.");

            loadTrafficData();

        }

        catch (error) {

            console.log(error);

        }

    };

    // ==========================================
    // Delete Record
    // ==========================================

    const deleteRecord = (id) => {

        if (window.confirm("Delete this record?")) {

            alert("Delete API will be connected.");

        }

    };

    // ==========================================
    // Search Filter
    // ==========================================

    const filteredData = trafficData.filter((item) =>

        item.route_id
            .toLowerCase()
            .includes(search.toLowerCase())

    );

    return (

        <div>

            {/* Header */}

            <div className="page-header">

                <div>

                    <h1 className="page-title">

                        Traffic Data

                    </h1>

                    <p className="page-subtitle">

                        Upload and manage traffic datasets.

                    </p>

                </div>

            </div>

            {/* Upload */}

            <div className="card">

                <h3 className="card-title">

                    Upload Traffic Dataset

                </h3>

                <input
                    type="file"
                    accept=".csv,.xlsx,.xls"
                    onChange={handleFileChange}
                />

                <br />

                <button
                    className="primary-btn"
                    onClick={handleUpload}
                >

                    <FaUpload />

                    {" "}Upload Dataset

                </button>

            </div>

            <br />

            {/* Search */}

            <div
                style={{
                    display: "flex",
                    gap: "10px",
                    marginBottom: "20px",
                }}
            >

                <input
                    type="text"
                    placeholder="Search Route ID..."
                    value={search}
                    onChange={(e) =>
                        setSearch(e.target.value)
                    }
                />

                <button
                    className="secondary-btn"
                    onClick={loadTrafficData}
                >

                    <FaSyncAlt />

                </button>

            </div>

            {/* Table */}

            <div className="card">

                <h3 className="card-title">

                    Traffic Records

                </h3>

                <table>

                    <thead>

                        <tr>

                            <th>Route</th>

                            <th>Timestamp</th>

                            <th>Vehicles</th>

                            <th>Speed</th>

                            <th>Congestion</th>

                            <th>Action</th>

                        </tr>

                    </thead>

                    <tbody>

                        {

                            filteredData.length === 0 ?

                                (

                                    <tr>

                                        <td
                                            colSpan="6"
                                            style={{
                                                textAlign: "center",
                                            }}
                                        >

                                            No records found.

                                        </td>

                                    </tr>

                                )

                                :

                                (

                                    filteredData.map((row) => (

                                        <tr key={row.id}>

                                            <td>

                                                {row.route_id}

                                            </td>

                                            <td>

                                                {row.timestamp}

                                            </td>

                                            <td>

                                                {row.vehicle_count}

                                            </td>

                                            <td>

                                                {row.average_speed} km/h

                                            </td>

                                            <td>

                                                {row.congestion_level}

                                            </td>

                                            <td>

                                                <button
                                                    onClick={() =>
                                                        deleteRecord(row.id)
                                                    }
                                                    style={{
                                                        background: "transparent",
                                                    }}
                                                >

                                                    <FaTrash
                                                        color="red"
                                                    />

                                                </button>

                                            </td>

                                        </tr>

                                    ))

                                )

                        }

                    </tbody>

                </table>

            </div>

        </div>

    );

};

export default Traffic;