
from services.weather_service import (
    search_location,
    get_weather
)

try:
    print("Searching for Lahore...")

    location = search_location("Lahore")

    print("\nLOCATION INFORMATION")
    print(location)

    print("\nFetching weather information...")

    weather = get_weather(
        location["latitude"],
        location["longitude"]
    )

    print("\nCURRENT WEATHER")
    print(weather["current"])

    print("\nRECENT PRECIPITATION")
    print(
        weather["recent_precipitation_total_mm"],
        "mm"
    )

    print("\nPREVIOUS 24-HOUR PRECIPITATION")
    print(
        weather["previous_24h_precipitation_mm"],
        "mm"
    )

    print("\nAVAILABLE HOURLY VALUES")
    print(
        weather["previous_24h_hours_available"],
        "hours"
    )

    print("\nDATA SOURCE")
    print(weather["data_source"])

    print("\nTIMEZONE")
    print(weather["timezone"])

    print("\nRETRIEVED AT")
    print(weather["retrieved_at"])

    print("\nWeather service test completed!")

except Exception as error:
    print("TEST FAILED:", error)
