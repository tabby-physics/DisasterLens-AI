
from agents.data_agent import DataCollectionAgent
from agents.risk_agent import RiskAssessmentAgent
from agents.response_agent import EmergencyResponseAgent
from agents.report_agent import ReportGenerationAgent


# Initialize all four agents.
data_agent = DataCollectionAgent()
risk_agent = RiskAssessmentAgent()
response_agent = EmergencyResponseAgent()
report_agent = ReportGenerationAgent()


print("\nDISASTERLENS AI: FOUR-AGENT WORKFLOW")


# AGENT 1: Data Collection
validated_data = data_agent.validate_data(
    location="Lahore, Pakistan",
    rainfall=0.0,
    river_condition="Rising",
    weather_condition="Rainy",
    data_source="Open-Meteo Forecast API"
)

if not validated_data["valid"]:
    raise ValueError(validated_data["errors"])

print("\nAgent 1 completed: Data validated.")


# AGENT 2: Risk Assessment
assessment = risk_agent.analyze(validated_data)

if not assessment["success"]:
    raise ValueError(assessment["errors"])

print("Agent 2 completed: Risk assessed.")


# AGENT 3: Emergency Response
response = response_agent.generate_response(assessment)

if not response["success"]:
    raise ValueError(response["errors"])

print("Agent 3 completed: Recommendations generated.")


# AGENT 4: Report Generation
result = report_agent.generate_report(
    assessment,
    response
)

if result["success"]:

    report = result["report"]

    print("\nAGENT 4: REPORT GENERATION")

    print("\nREPORT TITLE:")
    print(report["report_title"])

    print("\nLOCATION:")
    print(report["location"])

    print("\nRISK SCORE:")
    print(report["risk_assessment"]["risk_score"], "/100")

    print("\nRISK LEVEL:")
    print(report["risk_assessment"]["risk_level"])

    print("\nPRIORITY ACTIONS:")

    for action in report["emergency_preparedness"]["priority_actions"]:
        print("-", action)

    print("\nPREPAREDNESS RECOMMENDATIONS:")

    for item in report["emergency_preparedness"]["recommendations"]:
        print("-", item)

    print("\nIMPORTANT NOTICE:")
    print(report["important_notice"])

    print("\nALL FOUR AGENTS COMPLETED SUCCESSFULLY!")

else:
    print("Report generation failed:", result["error"])
