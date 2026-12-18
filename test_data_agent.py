
from agents.data_agent import DataCollectionAgent


agent = DataCollectionAgent()

result = agent.validate_data(
    location="Lahore, Pakistan",
    rainfall=0.0,
    river_condition="Rising",
    weather_condition="Rainy",
    data_source="Open-Meteo Forecast API"
)

print("\nDATA COLLECTION AGENT TEST")
print("---------------------------")

print("Agent:", result["agent"])
print("Validation:", result["valid"])
print("Location:", result["location"])
print("Rainfall:", result["rainfall_mm"], "mm")
print("River Condition:", result["river_condition"])
print("Weather Condition:", result["weather_condition"])

print("\nWarnings:")

for warning in result["warnings"]:
    print("-", warning)

print("\nErrors:")

for error in result["errors"]:
    print("-", error)

print("\nData Agent test completed!")
