
from agents.data_agent import DataCollectionAgent
from agents.risk_agent import RiskAssessmentAgent
from agents.response_agent import EmergencyResponseAgent


# Initialize all three agents.
data_agent = DataCollectionAgent()
risk_agent = RiskAssessmentAgent()
response_agent = EmergencyResponseAgent()


print("\nDISASTERLENS AI MULTI-AGENT TEST")


# AGENT 1: Collect and validate data.
validated_data = data_agent.validate_data(
    location="Lahore, Pakistan",
    rainfall=0.0,
    river_condition="Rising",
    weather_condition="Rainy",
    data_source="Open-Meteo Forecast API"
)

print("\nAGENT 1: DATA COLLECTION")

print("Validation:", validated_data["valid"])


# AGENT 2: Assess flood risk.
assessment = risk_agent.analyze(validated_data)

print("\nAGENT 2: RISK ASSESSMENT")

if not assessment["success"]:
    print("Risk assessment failed:", assessment["errors"])

else:

    print("Risk Score:", assessment["risk_score"])
    print("Risk Level:", assessment["risk_level"])


    # AGENT 3: Generate preparedness recommendations.
    response = response_agent.generate_response(assessment)

    print("\nAGENT 3: EMERGENCY RESPONSE")

    if response["success"]:

        print("Agent:", response["agent"])

        print("\nPRIORITY ACTIONS")

        for action in response["priority_actions"]:
            print("-", action)

        print("\nPREPAREDNESS RECOMMENDATIONS")

        for recommendation in response["recommendations"]:
            print("-", recommendation)

        print("\nTHREE-AGENT WORKFLOW COMPLETED!")

    else:
        print("Response generation failed:", response["errors"])
