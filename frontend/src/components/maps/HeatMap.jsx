import React from "react";
import {
    MapContainer,
    TileLayer,
    CircleMarker,
    Popup,
} from "react-leaflet";
import "leaflet/dist/leaflet.css";

const HeatMap = ({ data }) => {

    const getColor = (level) => {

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

    return (

        <div className="card">

            <h3 className="card-title">

                Traffic Heat Map

            </h3>

            <MapContainer
                center={[11.0168, 76.9558]}
                zoom={12}
                style={{
                    height: "450px",
                    width: "100%",
                    borderRadius: "10px",
                }}
            >

                <TileLayer
                    url="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png"
                />

                {

                    data.map((item) => (

                        <CircleMarker
                            key={item.id}
                            center={[
                                item.latitude,
                                item.longitude,
                            ]}
                            radius={12}
                            fillColor={getColor(item.congestion)}
                            color={getColor(item.congestion)}
                            fillOpacity={0.7}
                        >

                            <Popup>

                                <strong>

                                    {item.route}

                                </strong>

                                <br />

                                Vehicles:
                                {" "}
                                {item.vehicles}

                                <br />

                                Congestion:
                                {" "}
                                {item.congestion}

                            </Popup>

                        </CircleMarker>

                    ))

                }

            </MapContainer>

        </div>

    );

};

export default HeatMap;