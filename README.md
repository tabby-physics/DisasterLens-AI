# 🌊 DisasterLens AI
### A Multi-Agent Intelligence System for Flood Risk Assessment and Emergency Preparedness

<p align="center">
  <strong>Turning environmental data into actionable disaster preparedness insights.</strong>
</p>

<p align="center">
  <a href="https://disasterlens-ai.streamlit.app/">
    <img src="https://img.shields.io/badge/Live%20Application-Open%20DisasterLens%20AI-28766f?style=for-the-badge" alt="Live Application">
  </a>
  <a href="https://github.com/tabby-physics/DisasterLens-AI">
    <img src="https://img.shields.io/badge/GitHub-Repository-181717?style=for-the-badge&logo=github" alt="GitHub Repository">
  </a>
</p>

---

## 🚀 Live Application

**Try DisasterLens AI here:**

### https://disasterlens-ai.streamlit.app/

DisasterLens AI is a Streamlit-based prototype developed to support flood-risk assessment and emergency preparedness in Pakistan. It combines weather information, environmental indicators, a rule-based risk assessment engine, and a sequential four-agent workflow to generate structured assessments and preparedness recommendations.

## 📸 Application Preview

![DisasterLens AI Dashboard](assets/dashboard-overview.webp)

*DisasterLens AI dashboard overview.*

## 🎯 Project Objectives

- Support preliminary flood-risk assessment using environmental indicators.
- Retrieve weather information for selected locations.
- Organize environmental data through a structured multi-agent workflow.
- Generate risk classifications and emergency preparedness recommendations.
- Provide downloadable assessment reports for decision support.

## ✨ Key Features

### 1. Interactive Intelligence Dashboard
- Overview of the application and its workflow.
- System status and navigation.
- Visual presentation of assessment information.

### 2. Flood Risk Assessment
- Rainfall-based assessment.
- River and water-level condition inputs.
- Weather-condition evaluation.
- Illustrative flood-risk score and category.

### 3. Weather Data Monitoring
- Location search and geocoding.
- Current weather information.
- Hourly precipitation and temperature data.
- Open-Meteo Forecast API integration.

### 4. Four-Agent Intelligence Workflow
- Sequential coordination of four Python agents.
- Structured information exchange.
- Validation, assessment, response generation, and reporting.

### 5. Automated Reporting
- Structured assessment reports.
- PDF report generation.
- JSON report downloads.

## 🤖 Multi-Agent Architecture

DisasterLens AI consists of four coordinated Python agents.

| Agent | Responsibility |
|---|---|
| Agent 1: Data Collection | Validates and prepares environmental information. |
| Agent 2: Risk Assessment | Calculates the illustrative flood-risk index. |
| Agent 3: Emergency Response | Generates preparedness actions and recommendations. |
| Agent 4: Report Generation | Produces structured assessment reports. |

### Workflow

```text
Environmental Data
       |
       ▼
Agent 1: Data Collection
       |
       ▼
Agent 2: Risk Assessment
       |
       ▼
Agent 3: Emergency Response
       |
       ▼
Agent 4: Report Generation
       |
       ▼
PDF / JSON Assessment Report
```

**Implementation note:** The current implementation uses sequential Python-agent orchestration and structured data exchange. It is not yet an autonomous LLM-based multi-agent reasoning system.

## 📊 Illustrative Flood-Risk Assessment Model

The demonstration scoring engine calculates a maximum score of 100 points.

| Indicator | Maximum Score |
|---|---:|
| Rainfall | 40 |
| River Condition | 40 |
| Weather Condition | 20 |
| **Total** | **100** |

### Risk Classification

| Risk Score | Risk Level |
|---|---|
| 0–24 | Low |
| 25–49 | Moderate |
| 50–74 | High |
| 75–100 | Very High |

The score is an illustrative decision-support index. It is not a calibrated flood probability or an officially validated forecasting methodology.

## 🛠️ Technology Stack

- **Programming Language:** Python
- **Dashboard:** Streamlit
- **Data Processing:** Pandas, NumPy
- **Visualization:** Plotly
- **Weather Integration:** Open-Meteo API
- **HTTP Requests:** Requests
- **Report Generation:** ReportLab
- **Mapping:** Folium and Streamlit-Folium

## 📁 Project Structure

```text
DisasterLens-AI/
│
├── agents/
│   ├── __init__.py
│   ├── data_agent.py
│   ├── risk_agent.py
│   ├── response_agent.py
│   ├── report_agent.py
│   └── workflow.py
│
├── services/
│   ├── __init__.py
│   ├── risk_engine.py
│   └── weather_service.py
│
├── utils/
│   ├── __init__.py
│   └── pdf_generator.py
│
├── tests/
│   ├── test_workflow.py
│   ├── test_data_agent.py
│   ├── test_risk_agent.py
│   ├── test_response_agent.py
│   ├── test_report_agent.py
│   └── test_weather.py
│
├── assets/
│   └── dashboard-overview.webp
│
├── app.py
├── requirements.txt
├── .gitignore
└── README.md
```

## 💻 Installation and Local Setup

### Step 1: Clone the repository

```bash
git clone https://github.com/tabby-physics/DisasterLens-AI.git
cd DisasterLens-AI
```

### Step 2: Create a virtual environment

**Windows:**

```bash
python -m venv .venv
.venv\Scripts\activate
```

**Linux / macOS:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### Step 3: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Run the application

```bash
streamlit run app.py
```

The application will be available locally at:

`http://localhost:8501`

## 🧪 Testing

The project includes individual test scripts for the agents and workflow.

Run the tests from the project root:

```bash
python tests/test_workflow.py
python tests/test_data_agent.py
python tests/test_risk_agent.py
python tests/test_response_agent.py
python tests/test_report_agent.py
python tests/test_weather.py
```

The weather-service test requires an internet connection.

## 🌐 Deployment

DisasterLens AI is deployed using **Streamlit Community Cloud**.

- **Hosting:** Streamlit Community Cloud
- **Repository:** https://github.com/tabby-physics/DisasterLens-AI
- **Application:** https://disasterlens-ai.streamlit.app/

## 🌍 Data Sources

- [Open-Meteo Weather API](https://open-meteo.com/)
- [Open-Meteo Geocoding API](https://open-meteo.com/en/docs/geocoding-api)

Weather information is model-based and should not be treated as direct local rain-gauge observations. River conditions are supplied as user inputs in the current prototype.

## ⚠️ Important Disclaimer

DisasterLens AI is an experimental flood-risk decision-support prototype developed for demonstration and educational purposes.

- Its risk-scoring model is illustrative and has not been officially validated.
- It does not provide official flood forecasts or emergency warnings.
- Weather-model data may differ from actual local observations.
- River conditions are not independently verified through live river-gauge monitoring.

Users must follow official instructions and advisories issued by relevant meteorological and disaster-management authorities.

## 🔮 Future Development

- Integration of verified real-time river-level monitoring.
- Historical flood-event data integration.
- Improved risk-model validation and calibration.
- Expanded geographical coverage across Pakistan.
- Multilingual emergency preparedness recommendations.
- Enhanced data quality and confidence assessment.
- Further development of intelligent agent capabilities.

## 🤝 Contributions and Feedback

Suggestions, bug reports, and improvements are welcome.

If you find an issue or have an idea to improve DisasterLens AI, please share your feedback through the GitHub repository.

## 📌 Project Information

| Detail | Information |
|---|---|
| Project Name | DisasterLens AI |
| Domain | Disaster Risk Assessment |
| Focus Area | Flood Risk and Emergency Preparedness |
| Country Focus | Pakistan |
| Application | Streamlit Web Application |
| Architecture | Four-Agent Sequential Python Workflow |
| Project Status | Hackathon Prototype |

---

<p align="center">
  <strong>DisasterLens AI</strong><br>
  Building smarter approaches to disaster risk assessment and emergency preparedness.
</p>

<p align="center">
  <a href="https://disasterlens-ai.streamlit.app/">Launch Application</a> ·
  <a href="https://github.com/tabby-physics/DisasterLens-AI">View GitHub Repository</a>
</p>

**Project:** DisasterLens AI  
**Focus:** Flood-risk assessment and emergency preparedness  
**Status:** Prototype / hackathon project
