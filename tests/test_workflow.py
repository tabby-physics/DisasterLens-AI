
from agents.workflow import DisasterLensWorkflow


def main():

    workflow = DisasterLensWorkflow()

    print("\nSTARTING DISASTERLENS AI WORKFLOW")

    result = workflow.run(
        location="Lahore, Pakistan",
        rainfall=45,
        river_condition="Rising",
        weather_condition="Rainy",
        data_source="Manual"
    )

    if result.get("success", False):

        print("\nALL FOUR AGENTS COMPLETED SUCCESSFULLY!")

        print("\nWORKFLOW LOG")

        for item in result["workflow_log"]:
            print("[SUCCESS]", item)

        assessment = result["assessment"]

        print("\nFLOOD RISK ASSESSMENT")
        print("Location:", assessment["location"])
        print("Risk Score:", assessment["risk_score"], "/100")
        print("Risk Level:", assessment["risk_level"])

        print("\nCONTRIBUTING FACTORS")

        for factor in assessment["contributing_factors"]:
            print("-", factor)

        response = result["emergency_response"]

        print("\nEMERGENCY RESPONSE")

        for action in response["priority_actions"]:
            print("-", action)

        print("\nGENERATED REPORT")

        print(result["report_result"]["report"])

        print("\nDISASTERLENS AI WORKFLOW COMPLETED!")

    else:

        print("\nWORKFLOW FAILED")

        print("Failed Agent:", result.get("failed_agent"))

        for error in result.get("errors", []):
            print("-", error)

        print("\nWORKFLOW LOG")

        for item in result.get("workflow_log", []):
            print("-", item)


if __name__ == "__main__":
    main()
