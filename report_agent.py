
from datetime import datetime


class ReportGenerationAgent:
    """
    Agent 4:
    Combines the outputs of previous agents
    into a structured disaster assessment report.
    """

    def __init__(self):
        self.agent_name = "Report Generation Agent"

    def generate_report(self, assessment, response):

        if not assessment.get("success", False):
            return {
                "success": False,
                "error": "Risk assessment is unavailable."
            }

        if not response.get("success", False):
            return {
                "success": False,
                "error": "Emergency response information is unavailable."
            }

        report = {
            "report_title": "DisasterLens AI - Flood Risk Assessment",
            "generated_by": self.agent_name,
            "generated_at": datetime.now().astimezone().isoformat(),

            "location": assessment["location"],

            "risk_assessment": {
                "risk_score": assessment["risk_score"],
                "risk_level": assessment["risk_level"],
                "rainfall_contribution": assessment["rainfall_score"],
                "river_contribution": assessment["river_score"],
                "weather_contribution": assessment["weather_score"],
                "contributing_factors": assessment["contributing_factors"]
            },

            "emergency_preparedness": {
                "priority_actions": response["priority_actions"],
                "recommendations": response["recommendations"]
            },

            "data_source": assessment.get(
                "data_source", "Not specified"
            ),

            "important_notice": (
                "This report is a decision-support prototype. "
                "It is not an official flood forecast or emergency warning. "
                "Follow instructions from relevant authorities."
            )
        }

        return {
            "success": True,
            "report": report
        }
