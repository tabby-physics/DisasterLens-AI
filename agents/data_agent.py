
from datetime import datetime


class DataCollectionAgent:
    """
    Agent 1:
    Validates and prepares environmental data
    before flood-risk assessment.
    """

    def __init__(self):
        self.agent_name = "Data Collection Agent"

    def validate_data(
        self,
        location,
        rainfall,
        river_condition,
        weather_condition,
        data_source="Manual"
    ):

        errors = []
        warnings = []

        # Validate location
        if not isinstance(location, str) or not location.strip():
            errors.append("Location is missing.")

        # Validate rainfall
        try:
            rainfall = float(rainfall)

            if rainfall < 0:
                errors.append("Rainfall cannot be negative.")

            elif rainfall > 2000:
                errors.append(
                    "Rainfall exceeds the accepted input range."
                )

        except (TypeError, ValueError):
            rainfall = None
            errors.append("Rainfall must be a valid number.")

        # Validate river condition
        valid_river_conditions = [
            "Stable",
            "Rising",
            "Critical",
            "Unknown"
        ]

        if river_condition not in valid_river_conditions:
            errors.append("Invalid river condition.")

        # Validate weather condition
        valid_weather_conditions = [
            "Clear",
            "Rainy",
            "Heavy Rain",
            "Storm"
        ]

        if weather_condition not in valid_weather_conditions:
            errors.append("Invalid weather condition.")

        # Validate data source
        valid_sources = [
            "Manual",
            "Open-Meteo Forecast API"
        ]

        if data_source not in valid_sources:
            errors.append("Unrecognized data source.")

        # Identify data limitations
        if river_condition == "Unknown":
            warnings.append(
                "River condition is unknown; "
                "river-related assessment may be limited."
            )

        if data_source == "Open-Meteo Forecast API":
            warnings.append(
                "Rainfall data is model-based, not a direct "
                "rain-gauge observation."
            )

        return {
            "agent": self.agent_name,
            "valid": len(errors) == 0,
            "location": location.strip()
                if isinstance(location, str) else "",
            "rainfall_mm": rainfall,
            "river_condition": river_condition,
            "weather_condition": weather_condition,
            "data_source": data_source,
            "errors": errors,
            "warnings": warnings,
            "validated_at": datetime.now().astimezone().isoformat()
        }
