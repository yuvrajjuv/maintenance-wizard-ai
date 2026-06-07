# 🔧 Maintenance Wizard AI

AI-powered predictive maintenance assistant built using Multi-Agent AI, Retrieval-Augmented Generation (RAG), predictive analytics, and Streamlit.

## 🚀 Live Demo

https://maintenance-wizard-ai.streamlit.app/

## 📌 Overview

Maintenance Wizard AI helps maintenance teams identify equipment issues, predict failures, retrieve relevant SOPs, analyze root causes, estimate Remaining Useful Life (RUL), prioritize maintenance actions, and generate maintenance reports.

The system combines multiple AI agents with RAG-based knowledge retrieval to provide intelligent maintenance recommendations.

---

## ✨ Features

### 🔍 Incident Analysis Agent
Analyzes maintenance issues and classifies equipment problems.

### 🧠 Root Cause Analysis Agent
Identifies probable root causes and recommended corrective actions.

### 📈 Failure Prediction Agent
Predicts equipment failure probability and severity.

### 📚 RAG-Based SOP Retrieval
Retrieves relevant maintenance SOPs from the knowledge base.

### 📖 Similar Historical Cases Agent
Finds similar maintenance incidents from historical records.

### ⏳ Remaining Useful Life (RUL) Prediction
Estimates equipment lifespan before likely failure.

### 🚨 Smart Alert System
Generates intelligent maintenance alerts based on risk level.

### 🎯 Maintenance Priority Agent
Assigns maintenance priority levels (P1, P2, P3).

### 📊 Equipment Health Dashboard
Displays equipment health score and operational status.

### 📄 PDF Report Generation
Generates downloadable maintenance reports automatically.

---

## 🏗️ System Architecture

User Input
↓
Incident Analyzer Agent
↓
Root Cause Agent
↓
Failure Prediction Agent
↓
RAG Knowledge Retrieval
↓
Historical Case Retrieval
↓
RUL Prediction Agent
↓
Priority Agent
↓
Alert Generation Agent
↓
Dashboard + PDF Report

---

## 🛠️ Tech Stack

- Python
- Streamlit
- Pandas
- Plotly
- ReportLab
- Multi-Agent AI
- Retrieval-Augmented Generation (RAG)

---

## 📂 Project Structure

```text
maintenance-wizard-ai/
│
├── agents/
│   ├── incident_analyzer.py
│   ├── root_cause_agent.py
│   ├── risk_agent.py
│   ├── similar_case_agent.py
│   ├── rul_agent.py
│   ├── priority_agent.py
│   └── alert_agent.py
│
├── rag/
│   ├── ingest.py
│   └── retriever.py
│
├── data/
│   ├── manuals/
│   ├── sop/
│   └── maintenance_history/
│
├── app.py
├── requirements.txt
└── README.md
```

---

## 📊 Sample Output

- Failure Probability Prediction
- Equipment Health Score
- Root Cause Analysis
- Maintenance Priority
- Smart Alerts
- SOP Recommendations
- Similar Historical Cases
- PDF Maintenance Report

---

## 🚀 Installation

```bash
git clone https://github.com/yuvrajjuv/maintenance-wizard-ai.git

cd maintenance-wizard-ai

pip install -r requirements.txt

streamlit run app.py
```

---

## 🎯 Use Cases

- Manufacturing Plants
- Steel Industry
- Pumps & Compressors
- Motors & Fans
- Industrial Equipment Monitoring
- Predictive Maintenance Systems

---

## 🌐 Live Application

https://maintenance-wizard-ai.streamlit.app/

---

## 👨‍💻 Author

Yuvraj Malviya
