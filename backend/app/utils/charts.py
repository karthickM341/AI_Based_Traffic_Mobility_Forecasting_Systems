from collections import defaultdict


class ChartUtils:

    # =====================================================
    # Historical vs Forecast Chart
    # =====================================================

    @staticmethod
    def historical_vs_forecast(
        historical,
        forecast,
    ):

        return {

            "historical": historical,

            "forecast": forecast,

        }

    # =====================================================
    # Congestion Chart
    # =====================================================

    @staticmethod
    def congestion_chart(
        traffic_data,
    ):

        result = []

        for row in traffic_data:

            result.append({

                "route": row["route_id"],

                "congestion": row["congestion_level"],

                "speed": row["average_speed"],

            })

        return result

    # =====================================================
    # Route Comparison Chart
    # =====================================================

    @staticmethod
    def route_comparison(
        traffic_data,
    ):

        routes = []

        for row in traffic_data:

            routes.append({

                "route": row["route_id"],

                "vehicle_count": row["vehicle_count"],

                "average_speed": row["average_speed"],

            })

        return routes

    # =====================================================
    # Peak Hour Chart
    # =====================================================

    @staticmethod
    def peak_hour_chart(
        traffic_data,
    ):

        hourly = defaultdict(int)

        for row in traffic_data:

            hour = row["timestamp"].hour

            hourly[hour] += row["vehicle_count"]

        return [

            {

                "hour": hour,

                "vehicle_count": hourly[hour],

            }

            for hour in sorted(hourly)

        ]

    # =====================================================
    # Forecast Accuracy Chart
    # =====================================================

    @staticmethod
    def forecast_accuracy(
        accuracy,
    ):

        return [

            {

                "name": "Accuracy",

                "value": accuracy,

            },

            {

                "name": "Error",

                "value": 100 - accuracy,

            },

        ]

    # =====================================================
    # Anomaly Chart
    # =====================================================

    @staticmethod
    def anomaly_chart(
        anomalies,
    ):

        return [

            {

                "timestamp": row["timestamp"],

                "vehicle_count": row["vehicle_count"],

                "anomaly": row["is_anomaly"],

            }

            for row in anomalies

        ]

    # =====================================================
    # Dashboard KPI Cards
    # =====================================================

    @staticmethod
    def dashboard_cards(
        summary,
    ):

        return [

            {

                "title": "Total Routes",

                "value": summary["total_routes"],

            },

            {

                "title": "Traffic Records",

                "value": summary["total_records"],

            },

            {

                "title": "Forecasts",

                "value": summary["total_forecasts"],

            },

            {

                "title": "Anomalies",

                "value": summary["total_anomalies"],

            },

        ]