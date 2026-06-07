🔧 Maintenance Wizard AI

---

🚀 Overview

Maintenance Wizard AI is an AI-powered Predictive Maintenance Assistant designed to help industries identify equipment failures before breakdowns occur.

The system uses a Multi-Agent AI Architecture combined with Retrieval-Augmented Generation (RAG) and Predictive Analytics to analyze equipment issues, determine root causes, estimate failure probability, predict Remaining Useful Life (RUL), retrieve maintenance procedures, and generate actionable maintenance recommendations.

---

🎯 Problem Statement

Industrial equipment failures can lead to:

- Unplanned downtime
- Production losses
- Increased maintenance costs
- Safety risks

Traditional maintenance approaches are reactive and often inefficient.

Maintenance Wizard AI enables proactive maintenance by identifying potential failures early and recommending corrective actions.

---

💡 Solution

The system analyzes equipment issues entered by maintenance engineers and provides:

- Incident Classification
- Risk Assessment
- Failure Probability Prediction
- Remaining Useful Life (RUL)
- Maintenance Priority Assignment
- Root Cause Analysis
- SOP Retrieval using RAG
- Similar Historical Case Retrieval
- Smart Maintenance Alerts
- PDF Report Generation

---

🏗️ System Architecture

User Input

↓

Incident Analyzer Agent

↓

Risk Prediction Agent

↓

Root Cause Agent

↓

RUL Prediction Agent

↓

Priority Agent

↓

RAG SOP Retriever

↓

Historical Case Retriever

↓

Smart Alert Generator

↓

Maintenance Report Generator

---

🤖 AI Agents Used

Incident Analyzer Agent

- Understands equipment issues
- Classifies incidents
- Determines risk category

Risk Prediction Agent

- Estimates equipment failure probability
- Assigns severity levels

Root Cause Agent

- Identifies probable root causes
- Suggests corrective actions

RUL Prediction Agent

- Predicts Remaining Useful Life
- Estimates maintenance timelines

Priority Agent

- Assigns maintenance priority
- Supports maintenance scheduling

Similar Case Agent

- Searches historical maintenance records
- Finds similar incidents

Alert Agent

- Generates intelligent maintenance alerts
- Supports proactive maintenance decisions

---

📚 Retrieval-Augmented Generation (RAG)

The project uses a lightweight RAG system to retrieve maintenance SOPs from equipment manuals.

Benefits:

- Context-aware recommendations
- SOP-based maintenance guidance
- Explainable AI outputs

---

📊 Features

✅ Incident Analysis

Analyze equipment issues entered by users.

✅ Risk Assessment

Predict failure probability and severity.

✅ Equipment Health Score

Generate equipment health status.

✅ Failure Prediction Gauge

Visual representation of failure risk.

✅ Root Cause Analysis

Identify likely causes of failures.

✅ SOP Retrieval

Retrieve maintenance procedures from manuals.

✅ Similar Historical Cases

Search maintenance history for similar incidents.

✅ Smart Alert System

Generate maintenance alerts based on risk.

✅ Maintenance History Dashboard

Display historical maintenance records.

✅ PDF Report Generation

Export complete maintenance reports.

---

🛠️ Technology Stack

Frontend

- Streamlit

Backend

- Python

Data Processing

- Pandas

Visualization

- Plotly

AI Components

- Multi-Agent Architecture
- Predictive Analytics
- Retrieval-Augmented Generation (RAG)

Reporting

- ReportLab

---

📂 Project Structure

maintenance-wizard/

├── agents/
│   ├── incident_analyzer.py
│   ├── root_cause_agent.py
│   ├── risk_agent.py
│   ├── rul_agent.py
│   ├── priority_agent.py
│   ├── similar_case_agent.py
│   └── alert_agent.py

├── rag/
│   └── retriever.py

├── data/
│   ├── maintenance_history/
│   │   └── history.csv
│   │
│   └── sop/
│       ├── fan_vibration.txt
│       ├── high_temperature.txt
│       └── pressure_drop.txt

├── app.py
├── requirements.txt
└── README.md

---

▶️ How to Run

Install Dependencies

pip install -r requirements.txt

Start Application

streamlit run app.py

Open Browser

http://localhost:8501

---

📈 Sample Output

Input

Motor temperature very high

Output

- Issue: High Temperature
- Risk Level: Medium
- Failure Probability: 78%
- Severity: High
- RUL: 15 Days
- Priority: P2 - High
- Root Cause: Cooling Failure
- Recommended Action: Cooling System Repair

---

🌟 Key Benefits

- Reduced downtime
- Lower maintenance costs
- Faster fault diagnosis
- Improved equipment reliability
- Better maintenance planning
- Explainable AI recommendations

---

🔮 Future Enhancements

- Real-time IoT sensor integration
- Machine Learning based failure prediction
- Live dashboard monitoring
- Cloud deployment
- Mobile application support
- Email and SMS alert notifications

---

👨‍💻 Developer

Yuvraj Malviya

B.Tech Graduate (2025)

Project: Maintenance Wizard AI

Developed for: TATA Steel Hackathon

---

🏆 Conclusion

Maintenance Wizard AI demonstrates how Multi-Agent AI, Predictive Analytics, and Retrieval-Augmented Generation (RAG) can be combined to build an intelligent predictive maintenance platform that helps industries reduce downtime, improve reliability, and make proactive maintenance decisions.