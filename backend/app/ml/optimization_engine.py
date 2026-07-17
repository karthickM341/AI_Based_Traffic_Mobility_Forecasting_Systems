from datetime import datetime


class MobilityOptimizationEngine:
    """
    AI Mobility Optimization Engine
    """

    # ==========================================================
    # Alternative Route Recommendation
    # ==========================================================

    @staticmethod
    def recommend_routes(routes):

        recommendations = []

        sorted_routes = sorted(
            routes,
            key=lambda route: (
                route["congestion_level"],
                route["estimated_travel_time"],
            ),
        )

        for route in sorted_routes:

            score = MobilityOptimizationEngine.calculate_score(
                route
            )

            recommendations.append({

                "route_id": route["route_id"],

                "route_name": route["route_name"],

                "estimated_distance_km": route["distance"],

                "estimated_travel_time_min": route[
                    "estimated_travel_time"
                ],

                "congestion_level": route[
                    "congestion_level"
                ],

                "average_speed": route[
                    "average_speed"
                ],

                "recommendation_score": round(
                    score,
                    2,
                ),
            })

        return recommendations

    # ==========================================================
    # Best Travel Time
    # ==========================================================

    @staticmethod
    def best_travel_time(forecast):

        lowest = min(
            forecast,
            key=lambda item: item["congestion_level"]
        )

        return {

            "recommended_departure":
                lowest["prediction_time"],

            "estimated_time_saved_min":
                lowest.get(
                    "time_saved",
                    15,
                ),

            "congestion_level":
                lowest["congestion_level"],
        }

    # ==========================================================
    # Load Balancing
    # ==========================================================

    @staticmethod
    def load_balancing(routes):

        busiest = max(
            routes,
            key=lambda x: x["vehicle_count"],
        )

        least_busy = min(
            routes,
            key=lambda x: x["vehicle_count"],
        )

        reduction = (
            busiest["vehicle_count"]
            - least_busy["vehicle_count"]
        )

        return {

            "current_route":
                busiest["route_id"],

            "suggested_route":
                least_busy["route_id"],

            "expected_congestion_reduction":
                round(
                    reduction / max(
                        busiest["vehicle_count"],
                        1,
                    ) * 100,
                    2,
                ),

            "expected_delay_reduction":
                round(
                    reduction / 10,
                    2,
                ),
        }

    # ==========================================================
    # AI Recommendation
    # ==========================================================

    @staticmethod
    def ai_recommendation(
        forecast,
        best_time,
        best_route,
    ):

        congestion = best_route[
            "congestion_level"
        ]

        if congestion < 0.30:

            advice = (
                f"Use {best_route['route_name']} "
                f"at {best_time['recommended_departure']} "
                f"for optimal travel."
            )

        elif congestion < 0.60:

            advice = (
                f"Moderate traffic expected. "
                f"Travel after "
                f"{best_time['recommended_departure']}."
            )

        else:

            advice = (
                "Heavy congestion predicted. "
                "Choose an alternate route."
            )

        return {

            "recommendation": advice,

            "expected_travel_time_min":
                best_route[
                    "estimated_travel_time_min"
                ],

            "estimated_time_saved_min":
                best_time[
                    "estimated_time_saved_min"
                ],

            "confidence_score": 0.94,
        }

    # ==========================================================
    # Recommendation Score
    # ==========================================================

    @staticmethod
    def calculate_score(route):

        congestion_score = (
            1 - route["congestion_level"]
        ) * 50

        speed_score = (
            route["average_speed"] / 120
        ) * 30

        travel_score = (
            1 / max(
                route["estimated_travel_time"],
                1,
            )
        ) * 20

        return (
            congestion_score
            + speed_score
            + travel_score
        )

    # ==========================================================
    # Optimization Summary
    # ==========================================================

    @staticmethod
    def optimize(routes, forecast):

        recommendations = (
            MobilityOptimizationEngine
            .recommend_routes(routes)
        )

        best_route = recommendations[0]

        best_time = (
            MobilityOptimizationEngine
            .best_travel_time(forecast)
        )

        balancing = (
            MobilityOptimizationEngine
            .load_balancing(routes)
        )

        ai = (
            MobilityOptimizationEngine
            .ai_recommendation(
                forecast,
                best_time,
                best_route,
            )
        )

        return {

            "generated_at":
                datetime.utcnow(),

            "alternative_routes":
                recommendations,

            "best_travel_time":
                best_time,

            "load_balancing":
                balancing,

            "ai_recommendation":
                ai,
        }