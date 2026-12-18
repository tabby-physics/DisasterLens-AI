import json
import html
from datetime import datetime

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st
import streamlit.components.v1 as components

from agents.workflow import DisasterLensWorkflow
from services.weather_service import search_location, get_weather
from utils.pdf_generator import generate_assessment_pdf


# =========================================================
# 1. PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="DisasterLens AI | Intelligence Centre",
    page_icon="🌊",
    layout="wide",
    initial_sidebar_state="expanded"
)


# =========================================================
# 2. CLEAN PROFESSIONAL LIGHT THEME
# =========================================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Source+Sans+3:wght@400;500;600;700&display=swap');

:root {
    --page: #f4f6f5;
    --surface: #ffffff;
    --surface-soft: #edf2f1;
    --ink: #243746;
    --muted: #657783;
    --line: #dce4e2;
    --teal: #28766f;
    --teal-dark: #1f5e59;
    --amber: #b7791f;
    --red: #b54747;
}

.stApp,
[data-testid="stAppViewContainer"] {
    background: var(--page) !important;
    color: var(--ink);
    font-family: 'Source Sans 3', Arial, sans-serif;
}

[data-testid="stHeader"],
[data-testid="stToolbar"],
[data-testid="stDecoration"] {
    background: var(--page) !important;
}

[data-testid="stHeader"] {
    border-bottom: 1px solid var(--line);
}

[data-testid="stSidebar"] {
    background: #ffffff !important;
    border-right: 1px solid var(--line);
}

[data-testid="stSidebar"] * {
    color: var(--ink);
}

[data-testid="stSidebar"] [data-testid="stAlert"] {
    background: #edf5f2 !important;
    border: 1px solid #c9dfd8 !important;
    border-radius: 8px;
}

[data-testid="stSidebar"] [data-testid="stAlert"] p,
[data-testid="stSidebar"] [data-testid="stAlert"] div {
    color: var(--teal-dark) !important;
}

.block-container {
    max-width: 1480px;
    padding-top: 1.8rem;
    padding-bottom: 2.8rem;
}

h1, h2, h3, h4 {
    color: var(--ink) !important;
    font-weight: 650;
    letter-spacing: -0.25px;
}

p, label, li {
    color: var(--muted);
}

[data-testid="stMetric"] {
    background: var(--surface);
    border: 1px solid var(--line);
    border-radius: 9px;
    padding: 16px 18px;
    min-width: 0;
    box-shadow: 0 1px 2px rgba(25, 45, 55, 0.035);
}

[data-testid="stMetricLabel"] {
    color: var(--muted) !important;
    font-size: 13px !important;
}

[data-testid="stMetricValue"] {
    color: var(--teal-dark) !important;
    font-weight: 700;
    font-size: clamp(20px, 2vw, 29px) !important;
    white-space: normal !important;
    overflow-wrap: anywhere !important;
}

.stButton > button,
.stFormSubmitButton > button {
    background: var(--teal);
    color: #ffffff !important;
    border: 1px solid var(--teal);
    border-radius: 7px;
    font-weight: 600;
    min-height: 42px;
    box-shadow: none;
}

.stButton > button:hover,
.stFormSubmitButton > button:hover {
    background: var(--teal-dark);
    border-color: var(--teal-dark);
    color: #ffffff !important;
}

.stDownloadButton > button {
    background: #ffffff;
    color: var(--teal-dark) !important;
    border: 1px solid #b9cfca;
    border-radius: 7px;
    font-weight: 600;
}

.stTextInput input,
.stNumberInput input,
.stSelectbox div[data-baseweb="select"] {
    background: #ffffff;
    color: var(--ink);
    border-color: #cbd6d3;
    border-radius: 6px;
}

div[data-testid="stForm"] {
    background: #ffffff;
    border: 1px solid var(--line);
    padding: 22px;
    border-radius: 9px;
}

hr {
    border-color: var(--line);
}

.dl-hero {
    background: #ffffff;
    border: 1px solid var(--line);
    border-left: 5px solid var(--teal);
    padding: 25px 29px;
    border-radius: 9px;
    margin-bottom: 23px;
    box-shadow: 0 1px 3px rgba(25, 45, 55, 0.035);
}

.dl-hero h1 {
    font-size: 32px;
    margin-bottom: 5px;
    color: var(--ink) !important;
}

.dl-hero p {
    color: var(--muted);
    font-size: 15px;
    margin-bottom: 0;
}

.dl-tag {
    display: inline-block;
    padding: 4px 9px;
    background: #edf5f2;
    border: 1px solid #d1e3de;
    color: var(--teal-dark);
    border-radius: 4px;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 0.6px;
    margin-bottom: 10px;
}

.dl-panel {
    background: #ffffff;
    border: 1px solid var(--line);
    border-radius: 9px;
    padding: 18px;
    margin-bottom: 13px;
    box-shadow: 0 1px 2px rgba(25, 45, 55, 0.025);
}

.dl-panel h3 {
    color: var(--teal-dark) !important;
    font-size: 17px;
}

.dl-muted {
    color: var(--muted);
    font-size: 13px;
}

.dl-green {
    color: var(--teal-dark);
    font-weight: 700;
}

.dl-footer {
    color: var(--muted);
    font-size: 12px;
    text-align: center;
    padding: 20px;
    line-height: 1.7;
}

.agent-node {
    background: #ffffff;
    border: 1px solid var(--line);
    border-top: 3px solid var(--teal);
    border-radius: 8px;
    padding: 16px 10px;
    text-align: center;
    min-height: 125px;
}

.agent-node .agent-number {
    font-size: 23px;
    color: var(--teal-dark);
    font-weight: 700;
}

.agent-node .agent-title {
    font-size: 12px;
    color: var(--ink);
    font-weight: 700;
}

.agent-node .agent-status {
    color: var(--teal-dark);
    font-size: 11px;
    margin-top: 7px;
}

.rain-scale {
    display: flex;
    height: 10px;
    width: 100%;
    border-radius: 20px;
    overflow: hidden;
    margin-top: 10px;
}

.rain-scale div:nth-child(1) {
    background: #70a99a;
    width: 25%;
}

.rain-scale div:nth-child(2) {
    background: #d5bd69;
    width: 25%;
}

.rain-scale div:nth-child(3) {
    background: #d99a59;
    width: 25%;
}

.rain-scale div:nth-child(4) {
    background: #bd6262;
    width: 25%;
}

.stAlert {
    border-radius: 7px;
}

[data-testid="stExpander"] {
    background: #ffffff;
    border: 1px solid var(--line);
    border-radius: 8px;
}

[data-testid="stCaptionContainer"] {
    color: var(--muted);
}

</style>
""", unsafe_allow_html=True)


# =========================================================
# 3. SESSION STATE
# =========================================================

DEFAULTS = {
    "weather_data": None,
    "weather_location": None,
    "workflow_result": None
}

for key, value in DEFAULTS.items():
    if key not in st.session_state:
        st.session_state[key] = value


# =========================================================
# 4. COMMON FUNCTIONS
# =========================================================

def hero(title, subtitle, tag="DISASTER INTELLIGENCE CENTRE"):

    st.markdown(
        f"""
        <div class="dl-hero">
            <span class="dl-tag">{tag}</span>
            <h1>{title}</h1>
            <p>{subtitle}</p>
        </div>
        """,
        unsafe_allow_html=True
    )


def weather_description(code):

    if code is None:
        return "Clear"

    if code in [0, 1, 2, 3, 45, 48]:
        return "Clear"

    if code in [51, 53, 55, 56, 57, 61, 63, 66, 80, 81]:
        return "Rainy"

    if code in [65, 67, 82]:
        return "Heavy Rain"

    if code in [95, 96, 99]:
        return "Storm"

    return "Clear"


def readable_report(report):

    if isinstance(report, (dict, list)):
        return json.dumps(
            report,
            indent=4,
            ensure_ascii=False,
            default=str
        )

    return str(report) if report is not None else ""


# =========================================================
# 5. PDF REPORT PREPARATION
# =========================================================

def build_pdf_report(report_result, workflow_result):

    report = report_result.get("report")
    pdf_report = report.copy() if isinstance(report, dict) else {}

    assessment = workflow_result.get("assessment", {})
    response = workflow_result.get("emergency_response", {})
    validated = workflow_result.get("validated_data", {})

    pdf_report.setdefault(
        "report_title",
        "DisasterLens AI - Flood Risk Assessment"
    )

    pdf_report.setdefault("generated_by", "DisasterLens AI")

    pdf_report.setdefault(
        "generated_at",
        datetime.now().astimezone().strftime("%d %B %Y, %I:%M %p")
    )

    pdf_report.setdefault(
        "location",
        workflow_result.get("location", "Not provided")
    )

    pdf_report.setdefault(
        "data_source",
        validated.get("data_source", "Not specified")
    )

    if not isinstance(pdf_report.get("risk_assessment"), dict):
        pdf_report["risk_assessment"] = {}

    risk = pdf_report["risk_assessment"]

    risk.setdefault("risk_score", assessment.get("risk_score", "N/A"))
    risk.setdefault("risk_level", assessment.get("risk_level", "Unknown"))
    risk.setdefault("rainfall_contribution", assessment.get("rainfall_score", 0))
    risk.setdefault("river_contribution", assessment.get("river_score", 0))
    risk.setdefault("weather_contribution", assessment.get("weather_score", 0))
    risk.setdefault("contributing_factors", assessment.get("contributing_factors", []))

    if not isinstance(pdf_report.get("emergency_preparedness"), dict):
        pdf_report["emergency_preparedness"] = {}

    preparedness = pdf_report["emergency_preparedness"]

    preparedness.setdefault(
        "priority_actions",
        response.get("priority_actions", [])
    )

    preparedness.setdefault(
        "recommendations",
        response.get("recommendations", [])
    )

    pdf_report.setdefault(
        "important_notice",
        report_result.get(
            "important_notice",
            "This report is an illustrative decision-support "
            "assessment, not an official flood forecast or "
            "emergency warning. Follow official authorities."
        )
    )

    return pdf_report


def display_downloads(report_result, workflow_result, prefix):

    if not isinstance(report_result, dict):
        st.warning("Report information is unavailable.")
        return

    report = report_result.get("report")
    report_text = readable_report(report)

    if not report_text:
        st.warning("Report content is unavailable.")
        return

    st.subheader("Assessment Report")

    with st.expander("View structured report"):
        st.code(
            report_text,
            language="json" if isinstance(report, (dict, list)) else "text"
        )

    st.download_button(
        "⬇ Download JSON Report",
        data=report_text,
        file_name="DisasterLens_Assessment_Report.json",
        mime="application/json",
        use_container_width=True,
        key=f"{prefix}_json"
    )

    try:

        pdf_report = build_pdf_report(report_result, workflow_result)
        pdf_bytes = generate_assessment_pdf(pdf_report)

        st.download_button(
            "📄 Download Professional PDF Report",
            data=pdf_bytes,
            file_name="DisasterLens_Flood_Assessment_Report.pdf",
            mime="application/pdf",
            use_container_width=True,
            key=f"{prefix}_pdf"
        )

    except Exception as error:
        st.error(f"PDF generation failed: {error}")


# =========================================================
# 6. FLOOD RISK GAUGE
# =========================================================

def create_risk_gauge(score, level):

    if level == "Low":
        gauge_color = "#28766f"
    elif level == "Moderate":
        gauge_color = "#c49a36"
    elif level == "High":
        gauge_color = "#d17c36"
    else:
        gauge_color = "#b54747"

    fig = go.Figure(
        go.Indicator(
            mode="gauge+number",
            value=score,
            number={
                "suffix": "/100",
                "font": {"size": 38, "color": "#243746"}
            },
            title={
                "text": f"FLOOD RISK INDEX<br><b>{level.upper()}</b>",
                "font": {"size": 17, "color": "#526674"}
            },
            gauge={
                "axis": {
                    "range": [0, 100],
                    "tickwidth": 1,
                    "tickcolor": "#71869a"
                },
                "bar": {
                    "color": gauge_color,
                    "thickness": 0.25
                },
                "bgcolor": "#edf2f1",
                "borderwidth": 0,
                "steps": [
                    {"range": [0, 25], "color": "#dcece6"},
                    {"range": [25, 50], "color": "#f2ebd5"},
                    {"range": [50, 75], "color": "#f3e2d3"},
                    {"range": [75, 100], "color": "#efdada"}
                ]
            }
        )
    )

    fig.update_layout(
        paper_bgcolor="#ffffff",
        plot_bgcolor="#ffffff",
        font_color="#243746",
        height=300,
        margin=dict(l=25, r=25, t=65, b=20)
    )

    return fig


# =========================================================
# 7. REAL INTERACTIVE GIS MAP
# =========================================================

def display_pakistan_map(location_data, workflow_result=None):

    st.subheader("🗺️ Interactive GIS Monitoring Map")

    if not location_data:

        st.info(
            "Fetch weather data from Data Monitoring to display "
            "the selected location on the map."
        )
        return

    latitude = location_data.get("latitude")
    longitude = location_data.get("longitude")

    if latitude is None or longitude is None:

        st.warning("Valid location coordinates are unavailable.")
        return

    try:
        latitude = float(latitude)
        longitude = float(longitude)
    except (TypeError, ValueError):

        st.warning("Location coordinates are invalid.")
        return

    if not (-90 <= latitude <= 90 and -180 <= longitude <= 180):

        st.warning("Location coordinates are outside valid geographic ranges.")
        return

    location_name = str(
        location_data.get("name", "Selected location")
    )

    country = str(
        location_data.get("country", "Pakistan")
    )

    risk_level = "No assessment yet"
    risk_score = None

    if workflow_result and workflow_result.get("success", False):

        assessment = workflow_result.get("assessment", {})

        if (
            workflow_result.get("location", "").casefold()
            == location_name.casefold()
        ):
            risk_level = assessment.get("risk_level", "Unknown")
            risk_score = assessment.get("risk_score")

    risk_colors = {
        "Low": "#28766f",
        "Moderate": "#c49a36",
        "High": "#d17c36",
        "Very High": "#b54747",
        "Unknown": "#338bd3"
    }

    marker_color = risk_colors.get(risk_level, "#338bd3")

    safe_name = html.escape(location_name)
    safe_country = html.escape(country)
    safe_risk = html.escape(str(risk_level))

    score_text = (
        f"{risk_score}/100"
        if risk_score is not None
        else "Not available"
    )

    popup_html = f"""
        <div style="font-family:Arial,sans-serif;min-width:190px;">
            <h3 style="margin:0 0 8px;color:#16364b;">
                {safe_name}
            </h3>
            <p style="margin:4px 0;color:#334b5c;">
                {safe_country}
            </p>
            <hr>
            <p style="margin:4px 0;">
                <b>Risk category:</b> {safe_risk}
            </p>
            <p style="margin:4px 0;">
                <b>Illustrative score:</b> {score_text}
            </p>
            <p style="margin:4px 0;font-size:11px;color:#63788a;">
                Coordinates: {latitude:.5f}, {longitude:.5f}
            </p>
        </div>
    """

    js_latitude = json.dumps(latitude)
    js_longitude = json.dumps(longitude)
    js_location = json.dumps(location_name)
    js_popup = json.dumps(popup_html)
    js_marker_color = json.dumps(marker_color)

    map_html = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="utf-8">

        <meta name="viewport"
              content="width=device-width, initial-scale=1.0">

        <link
            rel="stylesheet"
            href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css"
        >

        <script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js">
        </script>

        <style>

            html, body {{
                height: 100%;
                width: 100%;
                margin: 0;
                padding: 0;
                font-family: Arial, sans-serif;
                background: #edf2f5;
            }}

            #map {{
                height: 510px;
                width: 100%;
                border-radius: 10px;
                overflow: hidden;
            }}

            .leaflet-popup-content-wrapper {{
                border-radius: 8px;
            }}

            .leaflet-control-layers {{
                border-radius: 8px !important;
                padding: 7px !important;
                font-size: 13px;
            }}

            .leaflet-control-layers label,
            .leaflet-control-layers span {{
                color: #243746 !important;
            }}

            .leaflet-container {{
                background: #e7edf0;
            }}

        </style>
    </head>

    <body>

        <div id="map"></div>

        <script>

            const latitude = {js_latitude};
            const longitude = {js_longitude};
            const locationName = {js_location};
            const popupContent = {js_popup};
            const markerColor = {js_marker_color};

            const map = L.map("map", {{
                zoomControl: true,
                scrollWheelZoom: true
            }}).setView(
                [latitude, longitude],
                8
            );

            const streetLayer = L.tileLayer(
                "https://{{s}}.tile.openstreetmap.org/{{z}}/{{x}}/{{y}}.png",
                {{
                    maxZoom: 19,
                    attribution:
                    '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a>'
                }}
            );

            const satelliteLayer = L.tileLayer(
                "https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{{z}}/{{y}}/{{x}}",
                {{
                    maxZoom: 19,
                    attribution: 'Tiles &copy; Esri'
                }}
            );

            const terrainLayer = L.tileLayer(
                "https://{{s}}.tile.opentopomap.org/{{z}}/{{x}}/{{y}}.png",
                {{
                    maxZoom: 17,
                    attribution:
                    'Map data: &copy; OpenStreetMap contributors, SRTM | Map style: &copy; OpenTopoMap'
                }}
            );

            streetLayer.addTo(map);

            const baseMaps = {{
                "Street Map": streetLayer,
                "Satellite Imagery": satelliteLayer,
                "Terrain Map": terrainLayer
            }};

            L.control.layers(
                baseMaps,
                null,
                {{
                    collapsed: false,
                    position: "topright"
                }}
            ).addTo(map);

            const marker = L.circleMarker(
                [latitude, longitude],
                {{
                    radius: 10,
                    color: "#ffffff",
                    weight: 3,
                    fillColor: markerColor,
                    fillOpacity: 1
                }}
            ).addTo(map);

            marker.bindPopup(popupContent).openPopup();

            marker.bindTooltip(
                locationName,
                {{
                    permanent: true,
                    direction: "top",
                    offset: [0, -10]
                }}
            );

            L.control.scale({{
                imperial: false,
                metric: true
            }}).addTo(map);

        </script>

    </body>
    </html>
    """

    components.html(
        map_html,
        height=525,
        scrolling=False
    )

    st.caption(
        "Street, satellite and terrain layers are provided by their "
        "respective map providers. The marker shows the selected "
        "monitoring location, not a verified flood boundary."
    )


# =========================================================
# 8. RAINFALL INTENSITY VISUALIZATION
# =========================================================

def display_rainfall_intensity(weather_data):

    st.subheader("🌧️ Rainfall Intensity Monitor")

    if not weather_data:

        st.info("Fetch weather data to display rainfall information.")
        return

    rainfall = weather_data.get(
        "previous_24h_precipitation_mm"
    )

    rainfall_status = weather_data.get("rainfall_status")

    if rainfall is None:

        st.warning("Previous 24-hour rainfall value is unavailable.")
        return

    if rainfall_status == "incomplete":

        st.warning(
            "The returned rainfall time series is incomplete. "
            "Treat the displayed total as provisional."
        )

    try:
        rainfall = max(0.0, float(rainfall))
    except (TypeError, ValueError):

        st.warning("Rainfall value is not valid.")
        return

    if rainfall == 0:
        category = "No precipitation in returned data"
        colour = "#28766f"

    elif rainfall < 10:
        category = "Low modelled rainfall"
        colour = "#70a99a"

    elif rainfall < 30:
        category = "Moderate modelled rainfall"
        colour = "#c49a36"

    elif rainfall < 60:
        category = "Elevated modelled rainfall"
        colour = "#d17c36"

    else:
        category = "High modelled rainfall"
        colour = "#b54747"

    bar_width = min(rainfall, 100)

    st.markdown(
        f"""
        <div class="dl-panel">
            <span class="dl-muted">PREVIOUS 24-HOUR PRECIPITATION</span>
            <h2 style="color:{colour}!important;font-size:32px;">
                {rainfall:.1f} mm
            </h2>
            <p style="color:{colour};font-weight:700;">
                {category}
            </p>
            <div style="
                width:100%;
                background:#e7edeb;
                height:12px;
                border-radius:20px;
                overflow:hidden;
            ">
                <div style="
                    width:{bar_width}%;
                    background:{colour};
                    height:12px;
                    border-radius:20px;
                "></div>
            </div>
            <div class="rain-scale">
                <div></div><div></div><div></div><div></div>
            </div>
            <p class="dl-muted">
                Visual scale: 0–100 mm. Colours are illustrative,
                not official warning thresholds.
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )


# =========================================================
# 9. ENVIRONMENTAL CHARTS
# =========================================================

def create_environmental_charts(
    weather_data,
    chart_prefix="environmental"
):

    hourly = weather_data.get("hourly", {})

    times = hourly.get("time", [])
    temperatures = hourly.get("temperature", [])
    precipitation = hourly.get("precipitation", [])

    if not times:

        st.info("No hourly environmental data is available.")
        return

    if not (
        len(times) == len(temperatures)
        and len(times) == len(precipitation)
    ):

        st.warning("Hourly data series have different lengths.")
        return

    chart_data = pd.DataFrame({
        "Time": pd.to_datetime(times, errors="coerce"),
        "Temperature": pd.to_numeric(
            pd.Series(temperatures), errors="coerce"
        ),
        "Precipitation": pd.to_numeric(
            pd.Series(precipitation), errors="coerce"
        )
    })

    chart_data = chart_data.dropna(subset=["Time"])

    if chart_data.empty:

        st.warning("No valid hourly data is available.")
        return

    col1, col2 = st.columns(2)

    # -----------------------------------------------------
    # TEMPERATURE GRAPH
    # -----------------------------------------------------

    with col1:

        temp_data = chart_data.dropna(
            subset=["Temperature"]
        )

        if temp_data.empty:

            st.warning("Temperature data is unavailable.")

        else:

            fig_temp = px.line(
                temp_data,
                x="Time",
                y="Temperature",
                markers=True,
                title="TEMPERATURE TREND",
                color_discrete_sequence=["#28766f"]
            )

            fig_temp.update_traces(
                line=dict(width=2.5),
                marker=dict(
                    size=7,
                    color="#28766f",
                    line=dict(width=1, color="#ffffff")
                ),
                hovertemplate=(
                    "<b>Time:</b> %{x}<br>"
                    "<b>Temperature:</b> %{y:.1f} °C"
                    "<extra></extra>"
                )
            )

            fig_temp.update_layout(
                paper_bgcolor="#ffffff",
                plot_bgcolor="#ffffff",
                font=dict(
                    family="Arial",
                    color="#243746",
                    size=12
                ),
                title=dict(
                    text="TEMPERATURE TREND",
                    font=dict(
                        size=17,
                        color="#243746"
                    ),
                    x=0.02
                ),
                height=370,
                margin=dict(l=25, r=25, t=60, b=50),
                hoverlabel=dict(
                    bgcolor="#ffffff",
                    font_color="#243746"
                ),
                xaxis=dict(
                    title="Time",
                    tickfont=dict(color="#526674", size=11),
                    gridcolor="#e8eeec",
                    linecolor="#cbd6d3",
                    showline=True,
                    zeroline=False
                ),
                yaxis=dict(
                    title="Temperature (°C)",
                    tickfont=dict(color="#526674", size=11),
                    gridcolor="#e8eeec",
                    linecolor="#cbd6d3",
                    showline=True,
                    zeroline=False
                )
            )

            st.plotly_chart(
                fig_temp,
                use_container_width=True,
                key=f"{chart_prefix}_temperature"
            )

    # -----------------------------------------------------
    # RAINFALL GRAPH
    # -----------------------------------------------------

    with col2:

        rain_data = chart_data.dropna(
            subset=["Precipitation"]
        )

        if rain_data.empty:

            st.warning("Hourly rainfall data is unavailable.")

        else:

            maximum_rainfall = float(
                rain_data["Precipitation"].max()
            )

            fig_rain = px.bar(
                rain_data,
                x="Time",
                y="Precipitation",
                title="HOURLY RAINFALL",
                color_discrete_sequence=["#6b9eaa"]
            )

            fig_rain.update_traces(
                marker_line_width=0,
                hovertemplate=(
                    "<b>Time:</b> %{x}<br>"
                    "<b>Rainfall:</b> %{y:.2f} mm"
                    "<extra></extra>"
                )
            )

            if maximum_rainfall <= 0:

                fig_rain.update_yaxes(
                    range=[0, 1]
                )

                fig_rain.add_annotation(
                    x=0.5,
                    y=0.75,
                    xref="paper",
                    yref="paper",
                    text=(
                        "No precipitation recorded<br>"
                        "in the returned hourly data"
                    ),
                    showarrow=False,
                    font=dict(
                        color="#526674",
                        size=14
                    ),
                    bgcolor="#edf5f2",
                    bordercolor="#c9dfd8",
                    borderwidth=1,
                    borderpad=10
                )

            else:

                fig_rain.update_yaxes(
                    rangemode="tozero"
                )

            fig_rain.update_layout(
                paper_bgcolor="#ffffff",
                plot_bgcolor="#ffffff",
                font=dict(
                    family="Arial",
                    color="#243746",
                    size=12
                ),
                title=dict(
                    text="HOURLY RAINFALL",
                    font=dict(
                        size=17,
                        color="#243746"
                    ),
                    x=0.02
                ),
                height=370,
                margin=dict(l=25, r=25, t=60, b=50),
                hoverlabel=dict(
                    bgcolor="#ffffff",
                    font_color="#243746"
                ),
                xaxis=dict(
                    title="Time",
                    tickfont=dict(color="#526674", size=11),
                    gridcolor="#e8eeec",
                    linecolor="#cbd6d3",
                    showline=True,
                    zeroline=False
                ),
                yaxis=dict(
                    title="Precipitation (mm)",
                    tickfont=dict(color="#526674", size=11),
                    gridcolor="#e8eeec",
                    linecolor="#cbd6d3",
                    showline=True,
                    zeroline=False
                )
            )

            st.plotly_chart(
                fig_rain,
                use_container_width=True,
                key=f"{chart_prefix}_rainfall"
            )


# =========================================================
# 10. RISK CONTRIBUTION GRAPH
# =========================================================

def display_risk_contributions(
    assessment,
    chart_key="risk_contributions"
):

    st.subheader("📊 Flood Risk Contribution Analysis")

    rainfall = assessment.get("rainfall_score", 0)
    river = assessment.get("river_score", 0)
    weather = assessment.get("weather_score", 0)

    data = pd.DataFrame({
        "Indicator": [
            "Rainfall",
            "River Condition",
            "Weather"
        ],
        "Contribution": [
            rainfall,
            river,
            weather
        ]
    })

    fig = px.bar(
        data,
        x="Indicator",
        y="Contribution",
        text="Contribution",
        color="Indicator",
        color_discrete_sequence=[
            "#28766f",
            "#6b9eaa",
            "#c49a36"
        ],
        title="CONTRIBUTION TO ILLUSTRATIVE RISK INDEX"
    )

    fig.update_traces(
        textposition="outside",
        marker_line_width=0
    )

    fig.update_layout(
        paper_bgcolor="#ffffff",
        plot_bgcolor="#ffffff",
        font=dict(
            color="#243746",
            family="Arial"
        ),
        title_font_color="#243746",
        height=330,
        margin=dict(l=15, r=15, t=55, b=20),
        xaxis=dict(
            tickfont=dict(color="#526674"),
            title_font_color="#526674",
            gridcolor="#e8eeec"
        ),
        yaxis=dict(
            tickfont=dict(color="#526674"),
            title_font_color="#526674",
            gridcolor="#e8eeec"
        ),
        showlegend=False
    )

    st.plotly_chart(
        fig,
        use_container_width=True,
        key=chart_key
    )


# =========================================================
# 11. FOUR-AGENT VISUAL PIPELINE
# =========================================================

def display_agent_pipeline(workflow_result=None):

    st.subheader("Four-Agent Intelligence Pipeline")

    completed = bool(
        workflow_result
        and workflow_result.get("success", False)
    )

    agent_info = [
        ("01", "DATA COLLECTION", "Environmental validation"),
        ("02", "RISK ASSESSMENT", "Risk index calculation"),
        ("03", "EMERGENCY RESPONSE", "Preparedness actions"),
        ("04", "REPORT GENERATION", "Assessment report")
    ]

    cols = st.columns(4)

    for col, (number, title, description) in zip(cols, agent_info):

        status = "Completed" if completed else "Ready"

        with col:

            st.markdown(
                f"""
                <div class="agent-node">
                    <div class="agent-number">{number}</div>
                    <div class="agent-title">{title}</div>
                    <div class="dl-muted">{description}</div>
                    <div class="agent-status">● {status}</div>
                </div>
                """,
                unsafe_allow_html=True
            )

    st.markdown(
        """
        <p style="
            text-align:center;
            color:#28766f;
            font-size:13px;
            margin-top:10px;
        ">
        DATA COLLECTION → RISK ASSESSMENT →
        EMERGENCY RESPONSE → REPORT GENERATION
        </p>
        """,
        unsafe_allow_html=True
    )


# =========================================================
# 12. WORKFLOW RESULT DISPLAY
# =========================================================

def display_workflow_result(
    result,
    chart_prefix="assessment_result"
):

    st.divider()
    st.header("🌊 Flood Risk Intelligence Results")

    if not result or not result.get("success", False):

        st.error(
            "Workflow failed at: "
            + (result or {}).get("failed_agent", "Unknown agent")
        )

        for error in (result or {}).get("errors", []):
            st.write("•", error)

        return

    assessment = result.get("assessment", {})
    response = result.get("emergency_response", {})
    report_result = result.get("report_result", {})

    score = assessment.get("risk_score", 0)
    level = assessment.get("risk_level", "Unknown")

    st.markdown(
        f"""
        <div class="dl-panel">
            <span class="dl-muted">ASSESSMENT LOCATION</span>
            <h3>📍 {html.escape(str(result.get("location", "Unknown")))}</h3>
            <span class="dl-green">● Assessment completed</span>
        </div>
        """,
        unsafe_allow_html=True
    )

    col1, col2 = st.columns(2)

    with col1:

        st.plotly_chart(
            create_risk_gauge(score, level),
            use_container_width=True,
            key=f"{chart_prefix}_risk_gauge"
        )

    with col2:

        st.markdown("### Risk Indicator Breakdown")

        st.metric(
            "🌧️ Rainfall Contribution",
            assessment.get("rainfall_score", 0)
        )

        st.metric(
            "🌊 River Contribution",
            assessment.get("river_score", 0)
        )

        st.metric(
            "⛈️ Weather Contribution",
            assessment.get("weather_score", 0)
        )

        st.metric("🤖 Completed Agents", "4 / 4")

    st.info(
        "The flood-risk score is an illustrative decision-support index. "
        "It is not an official flood forecast or probability."
    )

    display_risk_contributions(
        assessment,
        chart_key=f"{chart_prefix}_risk_contributions"
    )

    st.subheader("⚠️ Contributing Factors")

    factors = assessment.get("contributing_factors", [])

    if factors:

        for factor in factors:

            st.markdown(
                f"""
                <div class="dl-panel">
                    <span class="dl-green">●</span>
                    {html.escape(str(factor))}
                </div>
                """,
                unsafe_allow_html=True
            )

    else:
        st.info("No contributing factors were returned.")

    st.subheader("🛡️ Emergency Preparedness")

    actions = response.get("priority_actions", [])

    if actions:

        for index, action in enumerate(actions, start=1):

            st.markdown(
                f"""
                <div class="dl-panel">
                    <span class="dl-green">ACTION {index}</span>
                    <p>{html.escape(str(action))}</p>
                </div>
                """,
                unsafe_allow_html=True
            )

    else:
        st.info("No priority actions were returned.")

    recommendations = response.get("recommendations", [])

    if recommendations:

        st.markdown("### Additional Recommendations")

        for item in recommendations:
            st.write("•", item)

    display_agent_pipeline(result)

    with st.expander("View detailed execution log"):

        for item in result.get("workflow_log", []):
            st.success(item)

    st.divider()

    st.subheader("📄 Assessment Report")

    display_downloads(
        report_result,
        result,
        f"{chart_prefix}_report"
    )

    st.caption(
        report_result.get(
            "important_notice",
            "For preparedness support only. Follow official authorities."
        )
    )


# =========================================================
# 13. SIDEBAR
# =========================================================

st.sidebar.markdown(
    """
    <div style="padding:10px 0 22px 0;">
        <div style="font-size:25px;font-weight:700;color:#1f5e59;">
            🌊 DisasterLens
        </div>
        <div style="font-size:12px;color:#657783;">
            ENVIRONMENTAL INTELLIGENCE
        </div>
    </div>
    """,
    unsafe_allow_html=True
)

page = st.sidebar.radio(
    "NAVIGATION",
    [
        "Overview",
        "Risk Assessment",
        "Data Monitoring",
        "AI Agents",
        "Reports"
    ]
)

st.sidebar.divider()
st.sidebar.markdown("### SYSTEM STATUS")
st.sidebar.success("● Application running")

st.sidebar.caption(
    "Flood Preparedness Prototype | Pakistan"
)

st.sidebar.caption(
    "Data: Open-Meteo and manual inputs"
)


# =========================================================
# 14. OVERVIEW PAGE
# =========================================================

if page == "Overview":

    hero(
        "DisasterLens AI",
        "Multi-Agent Intelligence for Flood Risk Assessment "
        "and Emergency Preparedness.",
        "ENVIRONMENTAL INTELLIGENCE PLATFORM"
    )

    st.markdown("### SYSTEM OVERVIEW")

    weather_data = st.session_state.weather_data
    location_data = st.session_state.weather_location
    workflow_result = st.session_state.workflow_result

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("AI AGENTS", "04")
    col2.metric("PRIMARY HAZARD", "Flood")

    col3.metric(
        "WEATHER DATA",
        "Online" if weather_data else "Pending"
    )

    col4.metric(
        "ASSESSMENT",
        "Available"
        if workflow_result and workflow_result.get("success")
        else "Pending"
    )

    st.divider()

    display_agent_pipeline(workflow_result)

    st.divider()

    st.header("🌍 Pakistan Environmental Monitoring Centre")

    if weather_data and location_data:

        current = weather_data.get("current", {})

        st.markdown(
            f"**Selected monitoring location:** "
            f"{html.escape(str(location_data.get('name', 'Unknown')))}, "
            f"{html.escape(str(location_data.get('country', 'Unknown')))}"
        )

        col1, col2, col3, col4 = st.columns(4)

        col1.metric(
            "🌡️ Temperature",
            f"{current.get('temperature_2m', 'N/A')} °C"
        )

        col2.metric(
            "💧 Humidity",
            f"{current.get('relative_humidity_2m', 'N/A')}%"
        )

        col3.metric(
            "🌬️ Wind Speed",
            f"{current.get('wind_speed_10m', 'N/A')} km/h"
        )

        col4.metric(
            "🌧️ Current Precipitation",
            f"{current.get('precipitation', 'N/A')} mm"
        )

        map_col, rain_col = st.columns([1.35, 1])

        with map_col:

            display_pakistan_map(
                location_data,
                workflow_result
            )

        with rain_col:

            display_rainfall_intensity(weather_data)

        st.divider()

        st.header("📈 Environmental Trend Analysis")

        create_environmental_charts(
            weather_data,
            chart_prefix="overview_environmental"
        )

        st.caption(
            "Weather information is sourced from Open-Meteo. "
            "Values are model-based and should not be treated as "
            "direct local gauge measurements."
        )

    else:

        st.info(
            "Environmental data has not been loaded yet. "
            "Open Data Monitoring, select a city and fetch its weather "
            "information to activate the map and monitoring graphics."
        )

        st.markdown(
            """
            <div class="dl-panel">
                <h3>Monitoring Centre Waiting for Data</h3>
                <p class="dl-muted">
                    Once a location is selected, this control room will
                    display its coordinates, environmental indicators,
                    rainfall visualization and monitoring map.
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )

    if workflow_result and workflow_result.get("success", False):

        st.divider()

        st.header("📊 Latest Flood Risk Assessment")

        assessment = workflow_result.get("assessment", {})

        score = assessment.get("risk_score", 0)
        level = assessment.get("risk_level", "Unknown")

        col1, col2 = st.columns([1, 1])

        with col1:

            st.plotly_chart(
                create_risk_gauge(score, level),
                use_container_width=True,
                key="overview_latest_risk_gauge"
            )

        with col2:

            display_risk_contributions(
                assessment,
                chart_key="overview_latest_risk_contributions"
            )

        st.caption(
            "The risk index is illustrative and is not an official "
            "flood forecast or probability."
        )

        with st.expander("View complete assessment and recommendations"):

            display_workflow_result(
                workflow_result,
                chart_prefix="overview_expanded"
            )


# =========================================================
# 15. RISK ASSESSMENT PAGE
# =========================================================

elif page == "Risk Assessment":

    hero(
        "Flood Risk Assessment",
        "Evaluate environmental indicators and execute the "
        "four-agent intelligence workflow.",
        "RISK ANALYSIS MODULE"
    )

    with st.form("risk_assessment_form"):

        st.subheader("📍 Assessment Information")

        location = st.text_input(
            "Location",
            value="Lahore, Pakistan"
        )

        rainfall_source = st.selectbox(
            "Rainfall Data Source",
            [
                "Manual rainfall entry",
                "Latest Open-Meteo data"
            ]
        )

        manual_rainfall = st.number_input(
            "Rainfall in last 24 hours (mm)",
            min_value=0.0,
            max_value=2000.0,
            value=25.0,
            step=1.0
        )

        river_condition = st.selectbox(
            "River / Water Level Condition",
            [
                "Stable",
                "Rising",
                "Critical",
                "Unknown"
            ]
        )

        manual_weather = st.selectbox(
            "Weather Condition",
            [
                "Clear",
                "Rainy",
                "Heavy Rain",
                "Storm"
            ]
        )

        submit = st.form_submit_button(
            "🚀 RUN FLOOD RISK ASSESSMENT",
            use_container_width=True
        )

    if submit:

        if not location.strip():

            st.error("Please enter a location.")
            st.stop()

        rainfall = manual_rainfall
        weather_condition = manual_weather
        source_label = "Manual"

        if rainfall_source == "Latest Open-Meteo data":

            weather_data = st.session_state.weather_data
            saved_location = st.session_state.weather_location

            if not weather_data or not saved_location:

                st.error(
                    "No weather data is saved. Visit Data Monitoring, "
                    "fetch weather for this location, and try again."
                )
                st.stop()

            if saved_location["name"].casefold() not in location.casefold():

                st.error(
                    "The saved weather data does not match the assessment "
                    "location. Fetch weather for the selected location first."
                )
                st.stop()

            rainfall = weather_data.get(
                "previous_24h_precipitation_mm"
            )

            rainfall_status = weather_data.get("rainfall_status")

            if rainfall is None:

                st.error(
                    "Reliable rainfall data is unavailable. "
                    "Please use manual rainfall entry or fetch weather data again."
                )
                st.stop()

            if rainfall_status == "incomplete":

                st.error(
                    "The 24-hour rainfall data is incomplete. "
                    "Please use manual rainfall entry for this assessment."
                )
                st.stop()

            try:
                rainfall = float(rainfall)
            except (TypeError, ValueError):

                st.error(
                    "The returned rainfall value is invalid. "
                    "Please use manual rainfall entry."
                )
                st.stop()

            if rainfall < 0:

                st.error("Rainfall cannot be negative.")
                st.stop()

            weather_code = weather_data.get(
                "current", {}
            ).get("weather_code")

            weather_condition = weather_description(weather_code)

            source_label = "Open-Meteo Forecast API"

            hours_available = weather_data.get(
                "previous_24h_hours_available",
                0
            )

            if hours_available < 24:

                st.warning(
                    f"Only {hours_available} hourly precipitation values "
                    "were available. Interpret the total with caution."
                )

        workflow = DisasterLensWorkflow()

        with st.spinner(
            "🤖 Four agents are processing your assessment..."
        ):

            try:

                result = workflow.run(
                    location=location.strip(),
                    rainfall=rainfall,
                    river_condition=river_condition,
                    weather_condition=weather_condition,
                    data_source=source_label
                )

                st.session_state.workflow_result = result

            except Exception as error:

                st.error(f"Workflow execution failed: {error}")
                st.stop()

        if result.get("success", False):

            st.success("All four agents completed successfully!")

        display_workflow_result(
            result,
            chart_prefix="risk_assessment_page"
        )

    elif st.session_state.workflow_result:

        st.info("Displaying your latest assessment.")

        display_workflow_result(
            st.session_state.workflow_result,
            chart_prefix="risk_assessment_previous"
        )


# =========================================================
# 16. DATA MONITORING PAGE
# =========================================================

elif page == "Data Monitoring":

    hero(
        "Environmental Monitoring",
        "Monitor weather conditions, rainfall trends, temperature "
        "and atmospheric indicators.",
        "LIVE WEATHER DATA MODULE"
    )

    city = st.text_input(
        "Enter monitoring location",
        value="Lahore",
        placeholder="Lahore, Islamabad, Karachi"
    )

    if st.button(
        "🌐 FETCH ENVIRONMENTAL DATA",
        type="primary",
        use_container_width=True
    ):

        if not city.strip():

            st.error("Please enter a city.")

        else:

            try:

                with st.spinner("Connecting to Open-Meteo..."):

                    location_data = search_location(city.strip())

                    weather_data = get_weather(
                        location_data["latitude"],
                        location_data["longitude"]
                    )

                st.session_state.weather_data = weather_data
                st.session_state.weather_location = location_data

                st.success(
                    f"Environmental information retrieved for "
                    f"{location_data['name']}!"
                )

            except Exception as error:

                st.error(
                    "Unable to retrieve weather data. "
                    f"Details: {error}"
                )

    weather_data = st.session_state.weather_data
    location_data = st.session_state.weather_location

    if weather_data and location_data:

        current = weather_data.get("current", {})

        st.divider()

        st.markdown(
            f"### 📍 {html.escape(str(location_data['name']))}, "
            f"{html.escape(str(location_data['country']))}"
        )

        st.caption(
            f"Coordinates: {location_data['latitude']}, "
            f"{location_data['longitude']}"
        )

        st.subheader("Environmental Conditions")

        col1, col2, col3, col4 = st.columns(4)

        col1.metric(
            "🌡️ Temperature",
            f"{current.get('temperature_2m', 'N/A')} °C"
        )

        col2.metric(
            "💧 Humidity",
            f"{current.get('relative_humidity_2m', 'N/A')}%"
        )

        col3.metric(
            "🌬️ Wind Speed",
            f"{current.get('wind_speed_10m', 'N/A')} km/h"
        )

        col4.metric(
            "🌧️ Precipitation",
            f"{current.get('precipitation', 'N/A')} mm"
        )

        st.divider()

        display_rainfall_intensity(weather_data)

        st.divider()

        st.subheader("📊 Environmental Trend Analysis")

        create_environmental_charts(
            weather_data,
            chart_prefix="monitoring_environmental"
        )

        st.divider()

        display_pakistan_map(
            location_data,
            st.session_state.workflow_result
        )

        st.subheader("📍 Location Information")

        col1, col2 = st.columns(2)

        with col1:

            st.markdown(
                f"""
                <div class="dl-panel">
                    <h3>Geographical Coordinates</h3>
                    <p>Latitude:
                    <span class="dl-green">{location_data['latitude']}</span></p>
                    <p>Longitude:
                    <span class="dl-green">{location_data['longitude']}</span></p>
                </div>
                """,
                unsafe_allow_html=True
            )

        with col2:

            st.markdown(
                f"""
                <div class="dl-panel">
                    <h3>Data Information</h3>
                    <p>Timezone: {html.escape(str(weather_data.get('timezone', 'Unknown')))}</p>
                    <p>Source: {html.escape(str(weather_data.get('data_source', 'Unknown')))}</p>
                </div>
                """,
                unsafe_allow_html=True
            )

        st.caption(
            "Retrieved at: "
            + str(weather_data.get("retrieved_at", "Unknown"))
        )

        st.warning(
            "Open-Meteo values are model-based estimates, not direct "
            "local rain-gauge measurements. They are not official "
            "rainfall observations or flood warnings. River-level "
            "data is not provided by this integration."
        )

    else:

        st.info(
            "No environmental data is available yet. "
            "Enter a city and fetch weather information."
        )


# =========================================================
# 17. AI AGENTS PAGE
# =========================================================

elif page == "AI Agents":

    hero(
        "Multi-Agent Intelligence System",
        "Four specialized agents coordinate environmental data "
        "validation, risk assessment, emergency response and reporting.",
        "AGENT ORCHESTRATION MODULE"
    )

    display_agent_pipeline(
        st.session_state.workflow_result
    )

    st.divider()

    agent_info = [
        (
            "01",
            "DATA COLLECTION AGENT",
            "Validates location, rainfall, river condition, "
            "weather and data source.",
            "📡"
        ),
        (
            "02",
            "RISK ASSESSMENT AGENT",
            "Calculates rainfall, river and weather contributions "
            "using the demonstration risk engine.",
            "📊"
        ),
        (
            "03",
            "EMERGENCY RESPONSE AGENT",
            "Generates preparedness actions based on the "
            "assessed risk category.",
            "🛡️"
        ),
        (
            "04",
            "REPORT GENERATION AGENT",
            "Compiles assessment and response information "
            "into a structured report.",
            "📄"
        )
    ]

    for number, title, description, emoji in agent_info:

        st.markdown(
            f"""
            <div class="dl-panel">
                <div style="display:flex;align-items:center;gap:18px;">
                    <div style="font-size:34px;">{emoji}</div>
                    <div>
                        <span class="dl-green">AGENT {number}</span>
                        <h3>{title}</h3>
                        <p class="dl-muted">{description}</p>
                    </div>
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

    if st.session_state.workflow_result:

        st.divider()
        st.subheader("Latest Agent Execution")

        for item in st.session_state.workflow_result.get(
            "workflow_log", []
        ):
            st.success(item)

    else:

        st.info(
            "Run a flood-risk assessment to view the execution log."
        )

    st.warning(
        "Current implementation uses sequential Python agents "
        "with structured data exchange. LLM-based reasoning has "
        "not yet been integrated."
    )


# =========================================================
# 18. REPORTS PAGE
# =========================================================

elif page == "Reports":

    hero(
        "Assessment Reports",
        "Access structured flood-risk assessments and "
        "download professional PDF and JSON reports.",
        "REPORTING AND DOCUMENTATION"
    )

    result = st.session_state.workflow_result

    if result and result.get("success", False):

        report_result = result.get("report_result", {})

        st.success("Assessment report available.")

        assessment = result.get("assessment", {})

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Assessment Location",
            result.get("location", "Unknown")
        )

        col2.metric(
            "Risk Score",
            f"{assessment.get('risk_score', 'N/A')}/100"
        )

        col3.metric(
            "Risk Category",
            assessment.get("risk_level", "Unknown")
        )

        st.divider()

        display_downloads(
            report_result,
            result,
            "reports_page"
        )

        st.divider()

        with st.expander("View complete assessment details"):

            display_workflow_result(
                result,
                chart_prefix="reports_details"
            )

    else:

        st.info(
            "No completed assessment is available. "
            "Please run a flood-risk assessment first."
        )


# =========================================================
# 19. FOOTER
# =========================================================

st.markdown(
    """
    <div class="dl-footer">
        <strong>DisasterLens AI</strong><br>
        Multi-Agent Intelligence for Disaster Risk Assessment
        and Emergency Preparedness<br><br>
        This prototype is intended for decision support and
        preparedness demonstration only. It does not provide
        official flood forecasts, verified river-level readings,
        or emergency warnings. Always follow instructions from
        relevant government disaster management authorities.
    </div>
    """,
    unsafe_allow_html=True
)