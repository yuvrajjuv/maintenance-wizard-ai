import streamlit as st
import plotly.graph_objects as go
import pandas as pd
from io import BytesIO

from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet

from agents.incident_analyzer import analyze_incident
from agents.root_cause_agent import find_root_cause
from agents.risk_agent import predict_failure
from rag.retriever import get_sop

from agents.similar_case_agent import get_similar_cases
from agents.rul_agent import predict_rul
from agents.priority_agent import get_priority
from agents.alert_agent import generate_alert

st.set_page_config(
    page_title="Maintenance Wizard AI",
    page_icon="🔧",
    layout="wide"
)

st.title("🔧 Maintenance Wizard AI")
st.markdown("### AI-Powered Predictive Maintenance Assistant")
st.caption("Powered by Multi-Agent AI + RAG + Predictive Analytics")

query = st.text_area(
    "Describe the equipment issue",
    height=150
)

if st.button("Analyze"):

    result = analyze_incident(query)

    root_result = find_root_cause(
        result["issue"]
    )

    prediction = predict_failure(
        result["issue"]
    )

    sop = get_sop(
        result["issue"]
    )

    similar_cases = get_similar_cases(
        result["issue"]
    )

    probability = prediction["probability"]

    probability_num = int(
        probability.replace("%", "")
    )

    alert = generate_alert(
        probability_num
    )

    rul = predict_rul(
        prediction["probability"]
    )

    priority = get_priority(
        prediction["probability"]
    )

    st.markdown("---")

    st.subheader("🚨 Smart Alert System")

    st.info(alert)

    health_score = 100 - probability_num

    if health_score >= 70:
        status = "Healthy ✅"
    elif health_score >= 40:
        status = "Warning ⚠️"
    else:
        status = "Critical 🔴"

    col1, col2, col3, col4, col5, col6 = st.columns(6)

    with col1:
        st.metric("Issue", result["issue"])

    with col2:
        st.metric("Risk Level", result["risk"])

    with col3:
        st.metric("Failure Probability", probability)

    with col4:
        st.metric("Severity", prediction["severity"])

    with col5:
        st.metric("RUL", rul)

    with col6:
        st.metric("Priority", priority)

    st.markdown("---")

    st.subheader("🏥 Equipment Health")
    
    colA, colB = st.columns(2)

    with colA:
        st.metric("Health Score", f"{health_score}/100")

    with colB:
        st.metric("Status", status)

    st.markdown("---")

    st.subheader("📊 Failure Prediction Gauge")

    fig = go.Figure(
        go.Indicator(
            mode="gauge+number",
            value=probability_num,
            title={"text": "Failure Probability (%)"},
            gauge={
                "axis": {"range": [0, 100]}
            }
        )
    )

    st.plotly_chart(fig, use_container_width=True)

    st.markdown("---")

    st.subheader("🔍 Root Cause Analysis")
    st.success(f"Root Cause: {root_result['root_cause']}")
    st.warning(f"Recommended Action: {root_result['action']}")

    st.markdown("---")

    st.subheader("📋 Relevant SOP")
    st.text(sop)

    st.markdown("---")

    st.subheader("📚 Similar Historical Cases")
    st.dataframe(similar_cases, use_container_width=True)

    st.markdown("---")

    st.subheader("📜 Maintenance History")
    
    try:
        history_df = pd.read_csv("data/maintenance_history/history.csv")
        st.dataframe(history_df, use_container_width=True)
    except FileNotFoundError:
        st.info("No maintenance history file found.")

    st.markdown("---")

    pdf_buffer = BytesIO()
    doc = SimpleDocTemplate(pdf_buffer)
    styles = getSampleStyleSheet()

    content = [
        Paragraph("Maintenance Wizard AI Report", styles["Title"]),
        Spacer(1, 12),
        Paragraph(f"Issue: {result['issue']}", styles["Normal"]),
        Paragraph(f"Risk Level: {result['risk']}", styles["Normal"]),
        Paragraph(f"Failure Probability: {probability}", styles["Normal"]),
        Paragraph(f"Severity: {prediction['severity']}", styles["Normal"]),
        Paragraph(f"RUL: {rul}", styles["Normal"]),
        Paragraph(f"Priority: {priority}", styles["Normal"]),
        Paragraph(f"Root Cause: {root_result['root_cause']}", styles["Normal"]),
        Paragraph(f"Recommended Action: {root_result['action']}", styles["Normal"])
    ]

    doc.build(content)
    pdf_buffer.seek(0)

    st.download_button(
        label="📄 Download Maintenance Report",
        data=pdf_buffer,
        file_name="maintenance_report.pdf",
        mime="application/pdf"
    )