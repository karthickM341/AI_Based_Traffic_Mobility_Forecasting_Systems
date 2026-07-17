import React, { useEffect, useState } from "react";
import {
    FaFileAlt,
    FaDownload,
    FaTrash,
    FaSyncAlt,
    FaChartBar,
} from "react-icons/fa";
import axios from "axios";

const Reports = () => {

    const [reports, setReports] = useState([]);

    const [loading, setLoading] = useState(false);

    useEffect(() => {

        loadReports();

    }, []);

    // ==========================================
    // Load Reports
    // ==========================================

    const loadReports = async () => {

        try {

            setLoading(true);

            
            const token = localStorage.getItem("access_token");

            const response = await axios.get(
                "http://127.0.0.1:8000/api/reports/history",
                {
                    headers: {
                        Authorization: `Bearer ${token}`,
                    },
                }
            );

            setReports([

                {
                    id: 1,
                    report_name: "Daily Traffic Report",
                    report_type: "Traffic",
                    generated_by: "Admin",
                    status: "Completed",
                    created_at: "2026-07-15",
                },

                {
                    id: 2,
                    report_name: "Forecast Report",
                    report_type: "Forecast",
                    generated_by: "Admin",
                    status: "Completed",
                    created_at: "2026-07-14",
                },

                {
                    id: 3,
                    report_name: "Anomaly Report",
                    report_type: "Anomaly",
                    generated_by: "System",
                    status: "Completed",
                    created_at: "2026-07-13",
                },

            ]);

        }

        catch (error) {

            console.error(error);

            alert("Unable to load reports.");
        }

        finally {

            setLoading(false);

        }

    };

    // ==========================================
    // Download Report
    // ==========================================

    const downloadReport = (id) => {

        /*
            GET

            /api/reports/{id}
        */

        alert("Download Report ID : " + id);

    };

    // ==========================================
    // Delete Report
    // ==========================================

    const deleteReport = (id) => {

        if (window.confirm("Delete this report?")) {

            /*
                DELETE

                /api/reports/{id}
            */

            const deleteReport = async (id) => {

                if (!window.confirm("Delete this report?")) {

                    return;

                }

            try {

                const token = localStorage.getItem("access_token");

                await axios.delete(
                    `http://127.0.0.1:8000/api/reports/${id}`,
                    {
                        headers: {
                            Authorization: `Bearer ${token}`,
                        },
                    }
                );

                loadReports();

            }

        catch (error) {

            console.error(error);

        }

    };

        }

    };

    return (

        <div>

            {/* Header */}

            <div className="page-header">

                <div>

                    <h1 className="page-title">

                        Reports

                    </h1>

                    <p className="page-subtitle">

                        View, download and manage generated reports.

                    </p>

                </div>

                <button
                    className="secondary-btn"
                    onClick={loadReports}
                >

                    <FaSyncAlt />

                    {" "}Refresh

                </button>

            </div>

            {/* KPI */}

            <div className="grid-4">

                <div className="kpi-card">

                    <FaFileAlt
                        size={35}
                        color="#1976d2"
                    />

                    <h4 className="kpi-title">

                        Total Reports

                    </h4>

                    <h2 className="kpi-value">

                        {reports.length}

                    </h2>

                </div>

                <div className="kpi-card">

                    <FaChartBar
                        size={35}
                        color="#2e7d32"
                    />

                    <h4 className="kpi-title">

                        Forecast Reports

                    </h4>

                    <h2 className="kpi-value">

                        8

                    </h2>

                </div>

                <div className="kpi-card">

                    <FaChartBar
                        size={35}
                        color="#ff9800"
                    />

                    <h4 className="kpi-title">

                        Analytics Reports

                    </h4>

                    <h2 className="kpi-value">

                        5

                    </h2>

                </div>

                <div className="kpi-card">

                    <FaChartBar
                        size={35}
                        color="#d32f2f"
                    />

                    <h4 className="kpi-title">

                        Anomaly Reports

                    </h4>

                    <h2 className="kpi-value">

                        3

                    </h2>

                </div>

            </div>

            <br />

            {/* Reports Table */}

            <div className="card">

                <h3 className="card-title">

                    Report History

                </h3>

                {

                    loading ?

                    (

                        <div className="loader"></div>

                    )

                    :

                    (

                        <table>

                            <thead>

                                <tr>

                                    <th>Name</th>

                                    <th>Type</th>

                                    <th>Generated By</th>

                                    <th>Status</th>

                                    <th>Date</th>

                                    <th>Actions</th>

                                </tr>

                            </thead>

                            <tbody>

                                {

                                    reports.length === 0 ?

                                    (

                                        <tr>

                                            <td
                                                colSpan="6"
                                                style={{
                                                    textAlign: "center",
                                                }}
                                            >

                                                No reports found.

                                            </td>

                                        </tr>

                                    )

                                    :

                                    (

                                        reports.map((report) => (

                                            <tr key={report.id}>

                                                <td>

                                                    {report.report_name}

                                                </td>

                                                <td>

                                                    {report.report_type}

                                                </td>

                                                <td>

                                                    {report.generated_by}

                                                </td>

                                                <td className="success">

                                                    {report.status}

                                                </td>

                                                <td>

                                                    {report.created_at}

                                                </td>

                                                <td>

                                                    <button
                                                        className="secondary-btn"
                                                        onClick={() =>
                                                            downloadReport(report.id)
                                                        }
                                                        style={{
                                                            marginRight: "8px",
                                                        }}
                                                    >

                                                        <FaDownload />

                                                    </button>

                                                    <button
                                                        className="secondary-btn"
                                                        onClick={() =>
                                                            deleteReport(report.id)
                                                        }
                                                    >

                                                        <FaTrash />

                                                    </button>

                                                </td>

                                            </tr>

                                        ))

                                    )

                                }

                            </tbody>

                        </table>

                    )

                }

            </div>

        </div>

    );

};

export default Reports;