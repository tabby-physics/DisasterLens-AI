
from services.risk_engine import assess_flood_risk


class RiskAssessmentAgent:
    """
    Agent 2: Risk Assessment Agent

    Receives validated environmental information,
    calculates flood-risk indicators and returns
    structured assessment results.
    """

    def __init__(self):

        self.agent_name = "Risk Assessment Agent"

    def analyze(self, validated_data):

        # ======================================
        # 1. VALIDATE INPUT FROM AGENT 1
        # ======================================

        if not validated_data.get("valid", False):

            return {
                "agent": self.agent_name,
                "success": False,
                "errors": validated_data.get(
                    "errors",
                    ["Input validation failed."]
                )
            }

        try:

            # ======================================
            # 2. EXTRACT ENVIRONMENTAL INFORMATION
            # ======================================

            rainfall = validated_data["rainfall_mm"]

            river_condition = validated_data.get(
                "river_condition",
                "Unknown"
            )

            weather_condition = validated_data.get(
                "weather_condition",
                "Unknown"
            )

            location = validated_data.get(
                "location",
                "Unknown location"
            )

            data_source = validated_data.get(
                "data_source",
                "Unknown"
            )

            # ======================================
            # 3. EXECUTE RISK ENGINE
            # ======================================

            result = assess_flood_risk(

                rainfall=rainfall,

                river_condition=river_condition,

                weather_condition=weather_condition

            )

            # ======================================
            # 4. COMBINE DATA QUALITY NOTES
            # ======================================

            data_quality_notes = list(
                result["data_quality_notes"]
            )

            validation_warnings = validated_data.get(
                "warnings",
                []
            )

            data_quality_notes.extend(
                validation_warnings
            )

            # ======================================
            # 5. RETURN STRUCTURED ASSESSMENT
            # ======================================

            return {

                "agent": self.agent_name,

                "success": True,

                "location": location,

                "data_source": data_source,

                "risk_score": result["score"],

                "risk_level": result["risk_level"],

                "rainfall_score": result["rainfall_score"],

                "river_score": result["river_score"],

                "weather_score": result["weather_score"],

                "contributing_factors": (
                    result["contributing_factors"]
                ),

                "recommendations": (
                    result["recommendations"]
                ),

                "data_confidence": (
                    result["data_confidence"]
                ),

                "data_quality_notes": (
                    data_quality_notes
                ),

                "assessment_scope": (
                    result["assessment_scope"]
                )

            }

        except (ValueError, KeyError, TypeError) as error:

            return {

                "agent": self.agent_name,

                "success": False,

                "errors": [str(error)]

            }
