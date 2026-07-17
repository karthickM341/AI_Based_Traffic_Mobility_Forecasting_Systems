from copy import deepcopy
from datetime import datetime


class TrafficSimulationEngine:
    """
    Traffic Scenario Simulation Engine
    """

    # ==========================================================
    # Execute Simulation
    # ==========================================================

    @classmethod
    def simulate(
        cls,
        traffic_data: dict,
        scenario: str,
        parameters: dict | None = None,
    ):

        if parameters is None:
            parameters = {}

        simulated = deepcopy(traffic_data)

        scenario = scenario.lower()

        if scenario == "road_closure":
            simulated = cls.road_closure(
                simulated,
                parameters,
            )

        elif scenario == "heavy_rain":
            simulated = cls.heavy_rain(
                simulated,
                parameters,
            )

        elif scenario == "festival":
            simulated = cls.festival(
                simulated,
                parameters,
            )

        elif scenario == "accident":
            simulated = cls.accident(
                simulated,
                parameters,
            )

        elif scenario == "increased_vehicle_load":
            simulated = cls.vehicle_load(
                simulated,
                parameters,
            )

        recommendation = cls.generate_recommendation(
            simulated
        )

        return {

            "generated_at": datetime.utcnow(),

            "scenario": scenario,

            "estimated_congestion":
                round(
                    simulated["congestion_level"],
                    2,
                ),

            "estimated_delay_minutes":
                round(
                    simulated["delay_minutes"],
                    2,
                ),

            "estimated_travel_time":
                round(
                    simulated["travel_time"],
                    2,
                ),

            "predicted_average_speed":
                round(
                    simulated["average_speed"],
                    2,
                ),

            "traffic_volume_change":
                round(
                    simulated["traffic_change"],
                    2,
                ),

            "recommendation":
                recommendation,
        }

    # ==========================================================
    # Road Closure
    # ==========================================================

    @staticmethod
    def road_closure(
        traffic,
        params,
    ):

        closed_lanes = params.get(
            "closed_lanes",
            1,
        )

        traffic["average_speed"] *= 0.70

        traffic["travel_time"] *= 1.40

        traffic["delay_minutes"] += 18 * closed_lanes

        traffic["congestion_level"] = min(
            1.0,
            traffic["congestion_level"] + 0.25,
        )

        traffic["traffic_change"] += 20

        return traffic

    # ==========================================================
    # Heavy Rain
    # ==========================================================

    @staticmethod
    def heavy_rain(
        traffic,
        params,
    ):

        rainfall = params.get(
            "rainfall_mm",
            30,
        )

        factor = min(
            rainfall / 100,
            0.40,
        )

        traffic["average_speed"] *= (
            1 - factor
        )

        traffic["travel_time"] *= (
            1 + factor
        )

        traffic["delay_minutes"] += (
            factor * 40
        )

        traffic["congestion_level"] = min(
            1.0,
            traffic["congestion_level"] + factor,
        )

        traffic["traffic_change"] += (
            factor * 100
        )

        return traffic

    # ==========================================================
    # Festival
    # ==========================================================

    @staticmethod
    def festival(
        traffic,
        params,
    ):

        increase = params.get(
            "vehicle_increase_percentage",
            30,
        )

        traffic["vehicle_count"] *= (
            1 + increase / 100
        )

        traffic["travel_time"] *= 1.35

        traffic["delay_minutes"] += 20

        traffic["average_speed"] *= 0.80

        traffic["congestion_level"] = min(
            1.0,
            traffic["congestion_level"] + 0.30,
        )

        traffic["traffic_change"] += increase

        return traffic

    # ==========================================================
    # Accident
    # ==========================================================

    @staticmethod
    def accident(
        traffic,
        params,
    ):

        severity = params.get(
            "severity",
            "medium",
        ).lower()

        multiplier = {
            "low": 1.15,
            "medium": 1.35,
            "high": 1.60,
        }.get(severity, 1.35)

        traffic["travel_time"] *= multiplier

        traffic["average_speed"] *= (
            2 - multiplier
        )

        traffic["delay_minutes"] += (
            multiplier * 18
        )

        traffic["congestion_level"] = min(
            1.0,
            traffic["congestion_level"] + 0.20,
        )

        traffic["traffic_change"] += 15

        return traffic

    # ==========================================================
    # Increased Vehicle Load
    # ==========================================================

    @staticmethod
    def vehicle_load(
        traffic,
        params,
    ):

        increase = params.get(
            "vehicle_increase_percentage",
            20,
        )

        traffic["vehicle_count"] *= (
            1 + increase / 100
        )

        traffic["travel_time"] *= (
            1 + increase / 200
        )

        traffic["average_speed"] *= (
            1 - increase / 300
        )

        traffic["delay_minutes"] += (
            increase / 2
        )

        traffic["congestion_level"] = min(
            1.0,
            traffic["congestion_level"] + (
                increase / 100
            ),
        )

        traffic["traffic_change"] += increase

        return traffic

    # ==========================================================
    # Recommendation
    # ==========================================================

    @staticmethod
    def generate_recommendation(
        traffic,
    ):

        congestion = traffic[
            "congestion_level"
        ]

        if congestion >= 0.90:
            return (
                "Avoid this route and use an alternate route immediately."
            )

        if congestion >= 0.70:
            return (
                "Delay travel if possible or use the recommended alternate route."
            )

        if congestion >= 0.50:
            return (
                "Moderate congestion expected. Travel outside peak hours."
            )

        return (
            "Traffic conditions are acceptable."
        )