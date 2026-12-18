
class EmergencyResponseAgent:
    """
    Agent 3:
    Generates preparedness recommendations
    based on the flood-risk assessment.
    """

    def __init__(self):
        self.agent_name = "Emergency Response Agent"

    def generate_response(self, assessment):

        if not assessment.get("success", False):
            return {
                "agent": self.agent_name,
                "success": False,
                "errors": ["Risk assessment was unsuccessful."]
            }

        risk_level = assessment["risk_level"].lower()

        river_condition = next(
            (
                factor for factor in assessment["contributing_factors"]
                if "river level" in factor.lower()
            ),
            ""
        )

        recommendations = []
        priority_actions = []

        # LOW RISK
        if risk_level == "low":

            recommendations.extend([
                "Continue monitoring local weather conditions.",
                "Keep emergency contact information accessible.",
                "Review basic household emergency supplies."
            ])

            priority_actions.append(
                "Maintain routine preparedness and monitoring."
            )

        # MODERATE RISK
        elif risk_level == "moderate":

            recommendations.extend([
                "Monitor official weather and flood advisories.",
                "Prepare an emergency kit with essential supplies.",
                "Identify nearby safe locations and evacuation routes.",
                "Keep important documents protected."
            ])

            priority_actions.append(
                "Increase preparedness and monitor official updates."
            )

        # HIGH RISK
        elif risk_level == "high":

            recommendations.extend([
                "Follow updates from official disaster-management authorities.",
                "Prepare essential medicines, food, water and documents.",
                "Avoid unnecessary travel through flood-prone areas.",
                "Identify safe evacuation routes.",
                "Keep mobile phones charged and emergency contacts available."
            ])

            priority_actions.append(
                "Review evacuation arrangements and follow official instructions."
            )

        # VERY HIGH RISK
        else:

            recommendations.extend([
                "Follow instructions issued by local emergency authorities.",
                "Move to an officially designated safe location if instructed.",
                "Avoid floodwater and flooded roads.",
                "Keep emergency supplies and essential medicines ready.",
                "Assist vulnerable household members where safe to do so."
            ])

            priority_actions.append(
                "Prioritize personal safety and official emergency instructions."
            )

        # Add river-specific advice.
        if river_condition:

            recommendations.append(
                "The river level is reported as rising. "
                "Monitor official river-level updates."
            )

        return {
            "agent": self.agent_name,
            "success": True,
            "location": assessment["location"],
            "risk_score": assessment["risk_score"],
            "risk_level": assessment["risk_level"],
            "priority_actions": priority_actions,
            "recommendations": recommendations
        }
