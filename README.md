# 🌊 DisasterLens AI

**A multi-agent intelligence prototype for flood-risk assessment and emergency preparedness.**

DisasterLens AI is a Streamlit-based decision-support prototype designed to help users explore flood-related environmental indicators, review an illustrative risk index, and view preparedness recommendations. It combines weather information from the Open-Meteo Forecast API with user-provided river conditions and manual inputs.

> **Important safety notice:** DisasterLens AI is an experimental decision-support prototype. Its scoring model is illustrative, not a validated flood prediction model, official forecast, probability, or emergency warning. Open-Meteo values are model-based and are not direct local rain-gauge observations. Always follow Pakistan's official meteorological and disaster-management authorities.

---

## Dashboard

![DisasterLens AI dashboard overview](assets/dashboard-overview.webp)

---

## Features

- **Overview dashboard** with system status and a four-agent workflow summary.
- **Flood-risk assessment** using rainfall, river condition, and weather condition indicators.
- **Weather data retrieval** using Open-Meteo geocoding and forecast endpoints.
- **Data monitoring** with recent and hourly weather information.
- **Four-agent sequential workflow** that validates data, assesses risk, prepares response recommendations, and generates a structured report.
- **Report generation** with downloadable PDF and JSON outputs.
- **Interactive visualizations and map components** within the Streamlit interface.

## Four-agent workflow

| Agent | Responsibility |
|---|---|
| 1. Data Collection Agent | Validates location, rainfall, river condition, weather condition, and data source. |
| 2. Risk Assessment Agent | Calculates an illustrative flood-risk index and records data-quality notes. |
| 3. Emergency Response Agent | Produces preparedness actions based on the assessed risk category. |
| 4. Report Generation Agent | Combines the assessment and response into a structured report. |

The current implementation uses sequential Python-agent orchestration and structured data exchange. It should not be described as autonomous LLM-based agent reasoning.

## Risk index

The current demonstration scoring engine assigns up to 100 points:

| Indicator | Maximum contribution |
|---|---:|
| Rainfall | 40 |
| River condition | 40 |
| Weather condition | 20 |
| **Total** | **100** |

Risk categories:
- **Low:** 0–24
- **Moderate:** 25–49
- **High:** 50–74
- **Very High:** 75–100

These thresholds and weights are illustrative prototype logic. They have not been established as an official or scientifically validated flood-warning methodology.

## Technology stack

- Python
- Streamlit
- Pandas and NumPy
- Plotly
- Requests
- Open-Meteo APIs
- ReportLab
- Folium / Streamlit-Folium (listed in project dependencies)

## Project structure

```text
DisasterLens-AI/
├── agents/
│   ├── __init__.py
│   ├── data_agent.py
│   ├── risk_agent.py
│   ├── response_agent.py
│   ├── report_agent.py
│   └── workflow.py
├── services/
│   ├── __init__.py
│   ├── risk_engine.py
│   └── weather_service.py
├── utils/
│   ├── __init__.py
│   └── pdf_generator.py
├── tests/
│   ├── test_workflow.py
│   ├── test_data_agent.py
│   ├── test_risk_agent.py
│   ├── test_response_agent.py
│   ├── test_report_agent.py
│   └── test_weather.py
├── assets/
│   └── dashboard-overview.webp
├── app.py
├── requirements.txt
└── .gitignore
```

## Run locally

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-GITHUB-USERNAME/DisasterLens-AI.git
cd DisasterLens-AI
```

Replace `YOUR-GITHUB-USERNAME` with the GitHub account that owns the repository.

### 2. Create and activate a virtual environment

**Windows (PowerShell):**

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**macOS / Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Launch the application

```bash
streamlit run app.py
```

Streamlit will display a local URL, usually `http://localhost:8501`.

## Deploy on Streamlit Community Cloud

1. Push this repository to GitHub.
2. Sign in to [Streamlit Community Cloud](https://share.streamlit.io/) using GitHub.
3. Select **Create app**.
4. Choose this repository, the `main` branch, and `app.py` as the main file.
5. Deploy and share the generated app URL.

Do not commit `.env`, API keys, passwords, tokens, or private credentials. If secrets are required in a future version, configure them through Streamlit's app secrets settings.

## Testing

The `tests/` directory contains standalone test scripts for the workflow, individual agents, and weather service. From the repository root, run for example:

```bash
python tests/test_workflow.py
python tests/test_data_agent.py
python tests/test_risk_agent.py
python tests/test_response_agent.py
python tests/test_report_agent.py
python tests/test_weather.py
```

The weather-service test requires an internet connection because it calls the Open-Meteo API. These scripts are basic execution checks, not a comprehensive automated test suite.

## Data sources and limitations

- Weather and geocoding: [Open-Meteo](https://open-meteo.com/)
- Map tiles and map services may be provided by the configured third-party map providers.
- River condition is a user-provided input in the current prototype; it is not independently verified by a live river gauge.
- Weather-model data can differ from local observations and may be incomplete.
- The risk score is a rule-based demonstration index and must not be interpreted as a calibrated probability of flooding.

## Roadmap

- Add verified, location-specific river gauge data where available.
- Improve data provenance, timestamps, and missing-data handling.
- Validate and calibrate the risk methodology against historical flood events and expert-reviewed datasets.
- Expand automated tests and deployment monitoring.
- Improve accessibility and multilingual preparedness guidance.

## Contributing

Suggestions, issue reports, and pull requests are welcome. Please include clear reproduction steps for bugs and avoid sharing credentials or sensitive personal information.

## License

No open-source license has been assigned yet. All rights remain with the project owner unless a license is added to this repository.

---

**Project:** DisasterLens AI  
**Focus:** Flood-risk assessment and emergency preparedness  
**Status:** Prototype / hackathon project
