import streamlit as st
from user_input import collect_assessment
from diagnosis_engine import assess
from recommendation_engine import get_recommendation
from database import save_assessment

st.set_page_config(page_title="AI Healthcare Diagnosis Assistant", page_icon="🩺", layout="wide")

st.title("🩺 AI-Powered Healthcare Diagnosis Assistant")
st.caption("Educational decision-support prototype. It does not provide a medical diagnosis.")

with st.form("assessment_form"):
    st.subheader("Patient Information")
    c1, c2, c3 = st.columns(3)
    with c1:
        age = st.number_input("Age", min_value=1, max_value=120, value=25)
    with c2:
        sex = st.selectbox("Sex", ["Female", "Male", "Other / Prefer not to say"])
    with c3:
        duration = st.number_input("Symptoms duration (days)", min_value=0, max_value=365, value=2)

    st.subheader("Symptoms")
    symptoms = st.multiselect(
        "Select all symptoms that apply",
        [
            "fever", "cough", "sore throat", "fatigue", "body ache",
            "headache", "runny nose", "shortness of breath",
            "chest pain", "nausea", "vomiting", "diarrhea",
            "abdominal pain", "dizziness", "rash"
        ]
    )

    severity = st.select_slider("Overall symptom severity", options=["Mild", "Moderate", "Severe"])
    history = st.multiselect(
        "Relevant history / risk factors",
        ["diabetes", "hypertension", "asthma", "heart disease", "pregnancy", "immunocompromised"]
    )

    submitted = st.form_submit_button("Assess Symptoms", type="primary")

if submitted:
    if not symptoms:
        st.error("Please select at least one symptom.")
        st.stop()

    data = collect_assessment(age, sex, duration, symptoms, severity, history)
    result = assess(data)
    recommendation = get_recommendation(data, result)

    st.divider()
    st.subheader("Preliminary Assessment")

    if recommendation["urgent"]:
        st.error("⚠️ URGENT: Some symptoms may require prompt professional evaluation.")
    else:
        st.info(f"Suggested urgency: **{recommendation['level']}**")

    st.write("### Possible symptom patterns")
    for item in result["possible_conditions"]:
        st.write(f"- **{item['condition']}** — pattern match: {item['score']}%")

    st.write("### Recommended next step")
    st.write(recommendation["message"])

    if recommendation["red_flags"]:
        st.write("### Red-flag symptoms detected")
        for flag in recommendation["red_flags"]:
            st.write(f"- {flag}")

    st.warning(
        "This tool is a prototype for educational/project purposes. "
        "A qualified healthcare professional should make medical decisions."
    )

    save_assessment(data, result, recommendation)
