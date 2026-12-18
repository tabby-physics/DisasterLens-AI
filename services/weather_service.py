
import requests
from datetime import datetime, timedelta
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry


GEOCODING_URL = "https://geocoding-api.open-meteo.com/v1/search"
WEATHER_URL = "https://api.open-meteo.com/v1/forecast"


def create_session():
    session = requests.Session()

    retry_strategy = Retry(
        total=3,
        connect=3,
        read=3,
        status=3,
        backoff_factor=1,
        status_forcelist=[429, 500, 502, 503, 504],
        allowed_methods=["GET"],
        respect_retry_after_header=True
    )

    adapter = HTTPAdapter(max_retries=retry_strategy)
    session.mount("https://", adapter)
    session.mount("http://", adapter)

    return session


session = create_session()


def search_location(city_name):
    """Find a location and return geographic coordinates."""

    if not city_name or not city_name.strip():
        raise ValueError("Please provide a valid city name.")

    params = {
        "name": city_name.strip(),
        "count": 10,
        "language": "en",
        "format": "json"
    }

    try:
        response = session.get(
            GEOCODING_URL,
            params=params,
            timeout=(10, 25)
        )
        response.raise_for_status()

        locations = response.json().get("results", [])

        if not locations:
            raise ValueError(
                f"No matching location found for '{city_name}'."
            )

        pakistan_results = [
            item for item in locations
            if item.get("country_code") == "PK"
        ]

        selected = pakistan_results[0] if pakistan_results else locations[0]

        return {
            "name": selected["name"],
            "country": selected.get("country", ""),
            "latitude": selected["latitude"],
            "longitude": selected["longitude"],
            "timezone": selected.get("timezone", "Unknown")
        }

    except requests.RequestException as error:
        raise ConnectionError(
            f"Location service connection failed: {error}"
        ) from error


def get_weather(latitude, longitude):
    """
    Retrieve current weather and hourly environmental data.

    Rainfall coverage is calculated from the returned hourly
    timestamps. Missing values are not treated as zero rainfall.
    """

    params = {
        "latitude": latitude,
        "longitude": longitude,
        "current": (
            "temperature_2m,"
            "relative_humidity_2m,"
            "precipitation,"
            "rain,"
            "weather_code,"
            "wind_speed_10m"
        ),
        "hourly": (
            "precipitation,"
            "temperature_2m"
        ),
        "past_days": 1,
        "forecast_days": 1,
        "timezone": "auto"
    }

    try:
        response = session.get(
            WEATHER_URL,
            params=params,
            timeout=(10, 40)
        )
        response.raise_for_status()

        data = response.json()

        current = data.get("current")
        hourly = data.get("hourly", {})

        if not current or not current.get("time"):
            raise ValueError(
                "Current weather information is unavailable."
            )

        times = hourly.get("time", [])
        precipitation = hourly.get("precipitation", [])
        temperatures = hourly.get("temperature_2m", [])

        if not times:
            raise ValueError(
                "Hourly weather information is unavailable."
            )

        if not (
            len(times) == len(precipitation)
            and len(times) == len(temperatures)
        ):
            raise ValueError(
                "Hourly weather series have inconsistent lengths."
            )

        current_time = datetime.fromisoformat(current["time"])
        window_start = current_time - timedelta(hours=24)

        previous_values = []
        valid_hour_count = 0
        missing_hour_count = 0

        for timestamp, value in zip(times, precipitation):
            hour_time = datetime.fromisoformat(timestamp)

            if window_start < hour_time <= current_time:
                if value is None:
                    missing_hour_count += 1
                else:
                    previous_values.append(float(value))
                    valid_hour_count += 1

        expected_hours = 24

        if valid_hour_count == 0:
            rainfall_total = None
            rainfall_status = "unavailable"
            rainfall_quality = "No valid hourly rainfall values returned."

        else:
            rainfall_total = round(sum(previous_values), 2)

            if valid_hour_count < expected_hours:
                rainfall_status = "incomplete"
                rainfall_quality = (
                    f"Partial coverage: {valid_hour_count}/24 "
                    "hourly values available."
                )

            elif rainfall_total == 0:
                rainfall_status = "zero"
                rainfall_quality = (
                    "24 valid hourly values available. "
                    "No precipitation recorded in this model dataset."
                )

            else:
                rainfall_status = "positive"
                rainfall_quality = (
                    "24 valid hourly values available."
                )

        return {
            "current": current,

            "hourly": {
                "time": times,
                "precipitation": precipitation,
                "temperature": temperatures
            },

            "recent_precipitation_total_mm": rainfall_total,
            "previous_24h_precipitation_mm": rainfall_total,

            "previous_24h_hours_available": valid_hour_count,
            "previous_24h_hours_missing": missing_hour_count,
            "previous_24h_hours_expected": expected_hours,

            "rainfall_status": rainfall_status,
            "rainfall_quality": rainfall_quality,

            "timezone": data.get("timezone", "Unknown"),
            "retrieved_at": datetime.now().astimezone().isoformat(),

            "data_source": "Open-Meteo Forecast API",
            "model_timezone": data.get("timezone", "Unknown")
        }

    except requests.RequestException as error:
        raise ConnectionError(
            f"Weather service connection failed: {error}"
        ) from error
