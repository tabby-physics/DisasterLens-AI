
from agents.data_agent import DataCollectionAgent
from agents.risk_agent import RiskAssessmentAgent
from agents.response_agent import EmergencyResponseAgent
from agents.report_agent import ReportGenerationAgent


class DisasterLensWorkflow:
    """
    Coordinates all four DisasterLens AI agents.

    Agent 1: Data Collection and Validation
    Agent 2: Flood Risk Assessment
    Agent 3: Emergency Response
    Agent 4: Report Generation
    """

    def __init__(self):

        self.data_agent = DataCollectionAgent()
        self.risk_agent = RiskAssessmentAgent()
        self.response_agent = EmergencyResponseAgent()
        self.report_agent = ReportGenerationAgent()

    def run(
        self,
        location,
        rainfall,
        river_condition,
        weather_condition,
        data_source="Manual"
    ):

        workflow_log = []

        # --------------------------------------
        # AGENT 1: DATA VALIDATION
        # --------------------------------------

        try:

            validated_data = self.data_agent.validate_data(
                location=location,
                rainfall=rainfall,
                river_condition=river_condition,
                weather_condition=weather_condition,
                data_source=data_source
            )

            workflow_log.append(
                "Agent 1: Data validation completed."
            )

            if not validated_data.get("valid", False):

                return {
                    "success": False,
                    "failed_agent": "Data Collection Agent",
                    "errors": validated_data.get("errors", []),
                    "workflow_log": workflow_log
                }

        except Exception as error:

            return {
                "success": False,
                "failed_agent": "Data Collection Agent",
                "errors": [str(error)],
                "workflow_log": workflow_log
            }

        # --------------------------------------
        # AGENT 2: RISK ASSESSMENT
        # --------------------------------------

        try:

            assessment = self.risk_agent.analyze(
                validated_data
            )

            if not assessment.get("success", False):

                return {
                    "success": False,
                    "failed_agent": "Risk Assessment Agent",
                    "errors": assessment.get("errors", []),
                    "workflow_log": workflow_log
                }

            workflow_log.append(
                "Agent 2: Flood risk assessment completed."
            )

        except Exception as error:

            return {
                "success": False,
                "failed_agent": "Risk Assessment Agent",
                "errors": [str(error)],
                "workflow_log": workflow_log
            }

        # --------------------------------------
        # AGENT 3: EMERGENCY RESPONSE
        # --------------------------------------

        try:

            response = self.response_agent.generate_response(
                assessment
            )

            if not response.get("success", False):

                return {
                    "success": False,
                    "failed_agent": "Emergency Response Agent",
                    "errors": response.get("errors", []),
                    "workflow_log": workflow_log
                }

            workflow_log.append(
                "Agent 3: Emergency response generated."
            )

        except Exception as error:

            return {
                "success": False,
                "failed_agent": "Emergency Response Agent",
                "errors": [str(error)],
                "workflow_log": workflow_log
            }

        # --------------------------------------
        # AGENT 4: REPORT GENERATION
        # --------------------------------------

        try:

            report_result = self.report_agent.generate_report(
                assessment=assessment,
                response=response
            )

            if not report_result.get("success", False):

                return {
                    "success": False,
                    "failed_agent": "Report Generation Agent",
                    "errors": [
                        report_result.get(
                            "error",
                            "Report generation failed."
                        )
                    ],
                    "workflow_log": workflow_log
                }

            workflow_log.append(
                "Agent 4: Assessment report generated."
            )

        except Exception as error:

            return {
                "success": False,
                "failed_agent": "Report Generation Agent",
                "errors": [str(error)],
                "workflow_log": workflow_log
            }

        # --------------------------------------
        # COMPLETE WORKFLOW OUTPUT
        # --------------------------------------

        return {
            "success": True,
            "location": location,
            "validated_data": validated_data,
            "assessment": assessment,
            "emergency_response": response,
            "report_result": report_result,
            "workflow_log": workflow_log
        }
