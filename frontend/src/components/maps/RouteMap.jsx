import React from "react";
import {
    MapContainer,
    TileLayer,
    Marker,
    Popup,
    Polyline,
} from "react-leaflet";
import "leaflet/dist/leaflet.css";

const RouteMap = ({
    start,
    end,
    routePoints = [],
}) => {

    const path = routePoints.length > 0
        ? routePoints
        : [start, end];

    const center = start || [11.0168, 76.9558];

    return (

        <div className="card">

            <h3 className="card-title">

                Route Map

            </h3>

            <MapContainer
                center={center}
                zoom={13}
                style={{
                    height: "450px",
                    width: "100%",
                    borderRadius: "10px",
                }}
            >

                <TileLayer
                    url="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png"
                    attribution="&copy; OpenStreetMap contributors"
                />

                {

                    start &&

                    <Marker position={start}>

                        <Popup>

                            Route Start

                        </Popup>

                    </Marker>

                }

                {

                    end &&

                    <Marker position={end}>

                        <Popup>

                            Route Destination

                        </Popup>

                    </Marker>

                }

                {

                    path.length >= 2 &&

                    <Polyline
                        positions={path}
                        color="#1976d2"
                        weight={5}
                    />

                }

            </MapContainer>

        </div>

    );

};

export default RouteMap;