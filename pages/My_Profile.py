
import streamlit as st

from src.database import get_prediction_count

st.set_page_config(
    page_title="My Profile | HealthTrack AI",
    page_icon="👤",
    layout="wide"
)

# Authentication check
if not st.session_state.get("logged_in", False):
    st.warning("Please login first.")
    st.stop()

# User information
user_name = st.session_state.get("user_name", "User")
user_email = st.session_state.get("user_email", "")

# Load prediction count from SQLite
try:
    total_predictions = get_prediction_count(user_email)
except Exception:
    total_predictions = 0

# Styling
st.markdown("""
<style>
.profile-card {
    background: linear-gradient(135deg, #17365d, #2563eb);
    padding: 30px;
    border-radius: 20px;
    color: white;
    margin-bottom: 20px;
}
.profile-card h2 {
    color: white !important;
}
.metric-card {
    background: white;
    padding: 20px;
    border-radius: 15px;
    border: 1px solid #e1eaf5;
}
</style>
""", unsafe_allow_html=True)

# Page header
st.title("👤 My Profile")

st.write("View your account information and activity.")

st.divider()

# Profile overview
st.markdown(
    f"""
    <div class="profile-card">
        <h2>👤 {user_name}</h2>
        <p>HealthTrack AI User</p>
        <p>Account: Active</p>
    </div>
    """,
    unsafe_allow_html=True
)

# Personal information
st.subheader("Personal Information")

col1, col2 = st.columns(2)

with col1:
    st.text_input(
        "Full Name",
        value=user_name,
        disabled=True
    )

with col2:
    st.text_input(
        "Email Address",
        value=user_email,
        disabled=True
    )

st.text_input(
    "Account Type",
    value="Demo User",
    disabled=True
)

st.divider()

# Account activity
st.subheader("📊 Account Activity")

metric_col1, metric_col2 = st.columns(2)

with metric_col1:
    st.metric(
        "Total Predictions",
        total_predictions
    )

with metric_col2:
    st.metric(
        "Account Status",
        "Active"
    )

st.caption(
    "Prediction count is retrieved from your local SQLite database."
)

st.divider()

# Account settings
st.subheader("⚙️ Account Settings")

st.info(
    "HealthTrack AI is an educational prototype. "
    "Account information and prediction history are stored locally."
)

# Logout
if st.button(
    "🚪 Logout",
    type="primary",
    use_container_width=True
):

    st.session_state.logged_in = False
    st.session_state.user_name = ""
    st.session_state.user_email = ""
    st.session_state.predictions = None
    st.session_state.selected_symptoms = []
    st.session_state.prediction_history = []

    st.success("Logged out successfully!")

    st.switch_page("app.py")

st.divider()

st.caption(
    "HealthTrack AI | My Profile | SQLite Database"
)
