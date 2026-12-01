
import streamlit as st

st.set_page_config(
    page_title="Dashboard | HealthTrack AI",
    page_icon="📊",
    layout="wide"
)

if not st.session_state.get("logged_in", False):
    st.warning("Please login from the main page first.")
    st.stop()

name = st.session_state.get("user_name", "User")

st.title(f"👋 Welcome back, {name}!")
st.write("Here's your HealthTrack AI overview.")

st.divider()

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("AI Model", "Active", "Ready")

with col2:
    st.metric("Available Conditions", "6", "Mock categories")

with col3:
    st.metric("Symptom Features", "12", "Available")

st.subheader("Quick Actions")

left, right = st.columns(2)

with left:
    st.markdown("### 🩺 Symptom Checker")
    st.write("Select symptoms and explore AI-generated suggestions.")
    if st.button("Check My Symptoms", use_container_width=True):
        st.switch_page("pages/Symptom_Checker.py")

with right:
    st.markdown("### 📋 Prediction History")
    st.write("Review your previous prediction activity.")
    if st.button("View History", use_container_width=True):
        st.switch_page("pages/History.py")

st.divider()

st.subheader("Important Health Reminder")
st.info(
    "HealthTrack AI is an educational prototype using synthetic data. "
    "Its predictions are not medical diagnoses. Consult a qualified "
    "healthcare professional for medical advice."
)
