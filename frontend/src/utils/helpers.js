// ======================================================
// Format Date
// ======================================================

export const formatDate = (date) => {

    return new Date(date).toLocaleDateString();

};

// ======================================================
// Format Date & Time
// ======================================================

export const formatDateTime = (date) => {

    return new Date(date).toLocaleString();

};

// ======================================================
// Capitalize First Letter
// ======================================================

export const capitalize = (text) => {

    if (!text) {

        return "";

    }

    return text.charAt(0).toUpperCase() + text.slice(1);

};

// ======================================================
// Format Number
// ======================================================

export const formatNumber = (number) => {

    return Number(number).toLocaleString();

};

// ======================================================
// Format Percentage
// ======================================================

export const formatPercentage = (value) => {

    return `${Number(value).toFixed(2)}%`;

};

// ======================================================
// Get Congestion Color
// ======================================================

export const getCongestionColor = (level) => {

    switch (level) {

        case "High":

            return "#d32f2f";

        case "Medium":

            return "#ff9800";

        case "Low":

            return "#2e7d32";

        default:

            return "#1976d2";

    }

};

// ======================================================
// Get Status Class
// ======================================================

export const getStatusClass = (status) => {

    switch (status) {

        case "Completed":

        case "Active":

        case "Success":

            return "success";

        case "Pending":

        case "Medium":

            return "warning";

        case "Failed":

        case "High":

        case "Error":

            return "danger";

        default:

            return "";

    }

};

// ======================================================
// Download JSON File
// ======================================================

export const downloadJSON = (data, filename) => {

    const blob = new Blob(

        [JSON.stringify(data, null, 2)],

        {

            type: "application/json",

        }

    );

    const url = URL.createObjectURL(blob);

    const link = document.createElement("a");

    link.href = url;

    link.download = filename;

    link.click();

    URL.revokeObjectURL(url);

};

// ======================================================
// Download CSV File
// ======================================================

export const downloadCSV = (content, filename) => {

    const blob = new Blob(

        [content],

        {

            type: "text/csv;charset=utf-8;",

        }

    );

    const url = URL.createObjectURL(blob);

    const link = document.createElement("a");

    link.href = url;

    link.download = filename;

    link.click();

    URL.revokeObjectURL(url);

};