import React, { useState } from "react";
import {
    FaUpload,
    FaFileCsv,
} from "react-icons/fa";

const UploadForm = ({
    title = "Upload Dataset",
    accept = ".csv,.xlsx,.xls",
    buttonText = "Upload",
    onUpload,
}) => {

    const [selectedFile, setSelectedFile] = useState(null);

    const handleFileChange = (event) => {

        setSelectedFile(event.target.files[0]);

    };

    const handleSubmit = async () => {

        if (!selectedFile) {

            alert("Please select a file.");

            return;

        }

        if (onUpload) {

            await onUpload(selectedFile);

        }

        setSelectedFile(null);

    };

    return (

        <div className="card">

            <h3 className="card-title">

                {title}

            </h3>

            <div
                style={{
                    display: "flex",
                    alignItems: "center",
                    gap: "10px",
                    marginBottom: "20px",
                }}
            >

                <FaFileCsv
                    size={25}
                    color="#1976d2"
                />

                <input
                    type="file"
                    accept={accept}
                    onChange={handleFileChange}
                />

            </div>

            {

                selectedFile &&

                <p
                    style={{
                        color: "#555",
                        marginBottom: "15px",
                    }}
                >

                    Selected File:

                    <strong>

                        {" "}

                        {selectedFile.name}

                    </strong>

                </p>

            }

            <button
                className="primary-btn"
                onClick={handleSubmit}
            >

                <FaUpload />

                {" "}

                {buttonText}

            </button>

        </div>

    );

};

export default UploadForm;