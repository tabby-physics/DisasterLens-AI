
from agents.data_agent import DataCollectionAgent
from agents.risk_agent import RiskAssessmentAgent


# Initialize both agents.
data_agent = DataCollectionAgent()
risk_agent = RiskAssessmentAgent()


# Sample environmental information.
print("\nSTARTING MULTI-AGENT TEST")

validated_data = data_agent.validate_data(
    location="Lahore, Pakistan",
    rainfall=0.0,
    river_condition="Rising",
    weather_condition="Rainy",
    data_source="Open-Meteo Forecast API"
)


# Pass Agent 1 output to Agent 2.
print("\nAGENT 1: DATA COLLECTION")

print("Validation:", validated_data["valid"])

print("\nAGENT 2: RISK ASSESSMENT")

assessment = risk_agent.analyze(validated_data)


# Display results.
if assessment["success"]:

    print("Agent:", assessment["agent"])

    print("Location:", assessment["location"])

    print("Risk Score:", assessment["risk_score"], "/100")

    print("Risk Level:", assessment["risk_level"])

    print("\nRISK BREAKDOWN")

    print("Rainfall:", assessment["rainfall_score"])

    print("River:", assessment["river_score"])

    print("Weather:", assessment["weather_score"])

    print("\nCONTRIBUTING FACTORS")

    for factor in assessment["contributing_factors"]:
        print("-", factor)

    print("\nMULTI-AGENT TEST COMPLETED SUCCESSFULLY!")

else:

    print("Assessment failed:", assessment["errors"])
