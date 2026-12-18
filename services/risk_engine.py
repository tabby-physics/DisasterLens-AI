
from math import isfinite


def assess_flood_risk(
    rainfall,
    river_condition,
    weather_condition
):
    """
    Demonstration flood-risk scoring engine.

    Maximum score: 100

    Rainfall: 0-40
    River condition: 0-40
    Weather condition: 0-20

    This is an illustrative decision-support index.
    It is NOT an official flood forecast or probability.
    """

    # ======================================
    # INPUT VALIDATION
    # ======================================

    if rainfall is None:
        raise ValueError("Rainfall information is missing.")

    try:
        rainfall = float(rainfall)
    except (TypeError, ValueError):
        raise ValueError("Rainfall must be a valid number.")

    if not isfinite(rainfall) or rainfall < 0:
        raise ValueError(
            "Rainfall must be a finite non-negative number."
        )

    river_condition = str(
        river_condition or "Unknown"
    ).strip().title()

    weather_condition = str(
        weather_condition or "Unknown"
    ).strip().title()

    valid_river_conditions = [
        "Stable",
        "Rising",
        "Critical",
        "Unknown"
    ]

    valid_weather_conditions = [
        "Clear",
        "Rainy",
        "Heavy Rain",
        "Storm",
        "Unknown"
    ]

    if river_condition not in valid_river_conditions:
        raise ValueError(
            f"Invalid river condition: {river_condition}"
        )

    if weather_condition not in valid_weather_conditions:
        raise ValueError(
            f"Invalid weather condition: {weather_condition}"
        )

    # ======================================
    # INITIALIZE ASSESSMENT
    # ======================================

    score = 0

    contributing_factors = []
    data_quality_notes = []

    # ======================================
    # 1. RAINFALL ASSESSMENT (40 POINTS)
    # ======================================

    if rainfall <= 10:

        rainfall_score = 0
        rainfall_message = "Low rainfall indicator."

    elif rainfall <= 30:

        rainfall_score = 10
        rainfall_message = "Moderate rainfall indicator."

    elif rainfall <= 60:

        rainfall_score = 20
        rainfall_message = "Elevated rainfall indicator."

    elif rainfall <= 100:

        rainfall_score = 30
        rainfall_message = "High rainfall indicator."

    else:

        rainfall_score = 40
        rainfall_message = "Very high rainfall indicator."

    score += rainfall_score

    contributing_factors.append(
        rainfall_message
    )

    # ======================================
    # 2. RIVER CONDITION (40 POINTS)
    # ======================================

    river_scores = {
        "Stable": 0,
        "Rising": 25,
        "Critical": 40,
        "Unknown": 0
    }

    river_score = river_scores[river_condition]

    score += river_score

    if river_condition == "Rising":

        contributing_factors.append(
            "River or water level reported as rising."
        )

    elif river_condition == "Critical":

        contributing_factors.append(
            "River or water level reported as critical."
        )

    elif river_condition == "Stable":

        contributing_factors.append(
            "River condition reported as stable."
        )

    else:

        data_quality_notes.append(
            "River-level information is unavailable. "
            "The assessment may underestimate flood risk."
        )

    # ======================================
    # 3. WEATHER ASSESSMENT (20 POINTS)
    # ======================================

    weather_scores = {
        "Clear": 0,
        "Rainy": 5,
        "Heavy Rain": 15,
        "Storm": 20,
        "Unknown": 0
    }

    weather_score = weather_scores[weather_condition]

    score += weather_score

    if weather_condition != "Unknown":

        contributing_factors.append(
            f"Weather condition: {weather_condition}."
        )

    else:

        data_quality_notes.append(
            "Weather condition is unknown. "
            "Additional weather information is required."
        )

    # ======================================
    # 4. FINAL SCORE
    # ======================================

    score = min(max(score, 0), 100)

    # ======================================
    # 5. RISK CLASSIFICATION
    # ======================================

    if score < 25:

        risk_level = "Low"

    elif score < 50:

        risk_level = "Moderate"

    elif score < 75:

        risk_level = "High"

    else:

        risk_level = "Very High"

    # ======================================
    # 6. DATA CONFIDENCE
    # ======================================

    if len(data_quality_notes) == 0:

        data_confidence = "Higher"

    elif len(data_quality_notes) == 1:

        data_confidence = "Limited"

    else:

        data_confidence = "Low"

    # ======================================
    # 7. PREPAREDNESS RECOMMENDATIONS
    # ======================================

    recommendations = {

        "Low": [
            "Continue monitoring local weather conditions.",
            "Keep emergency contact information available.",
            "Follow updates from official authorities."
        ],

        "Moderate": [
            "Monitor rainfall and river-level changes.",
            "Check drainage around homes and buildings.",
            "Review family emergency communication plans.",
            "Keep essential emergency supplies accessible."
        ],

        "High": [
            "Monitor official flood advisories frequently.",
            "Prepare essential supplies and important documents.",
            "Identify safe routes and nearby shelters.",
            "Avoid unnecessary travel through flooded areas.",
            "Check on vulnerable family members and neighbours."
        ],

        "Very High": [
            "Immediately check official emergency instructions.",
            "Prepare to move to safer ground if authorities advise evacuation.",
            "Keep essential medicines and documents ready.",
            "Never walk or drive through floodwater.",
            "Follow local emergency-management instructions."
        ]
    }

    # ======================================
    # 8. RETURN STRUCTURED RESULTS
    # ======================================

    return {

        "score": score,

        "risk_level": risk_level,

        "rainfall_score": rainfall_score,

        "river_score": river_score,

        "weather_score": weather_score,

        "contributing_factors": contributing_factors,

        "recommendations": recommendations[risk_level],

        "data_confidence": data_confidence,

        "data_quality_notes": data_quality_notes,

        "assessment_scope": (
            "Illustrative flood-risk decision-support index. "
            "Not an official flood forecast or probability."
        )

    }
