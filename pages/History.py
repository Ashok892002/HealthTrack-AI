
import streamlit as st
import pandas as pd

from src.database import (
    get_prediction_history,
    clear_prediction_history,
    get_prediction_count
)

st.set_page_config(
    page_title="Prediction History | HealthTrack AI",
    page_icon="📋",
    layout="wide"
)

# Authentication check
if not st.session_state.get("logged_in", False):
    st.warning("Please login first.")
    st.stop()

user_email = st.session_state.user_email

# Page header
st.title("📋 Prediction History")

st.write(
    "View your previously saved symptom analyses."
)

st.info(
    "Your prediction history is stored locally in the SQLite database "
    "and associated with your account."
)

# Load database history
try:
    history = get_prediction_history(user_email)
    total_predictions = get_prediction_count(user_email)

except Exception as e:
    st.error("Unable to load prediction history.")
    st.exception(e)
    st.stop()

# Summary metrics
col1, col2 = st.columns(2)

with col1:
    st.metric(
        "Total Predictions",
        total_predictions
    )

with col2:
    if history:
        st.metric(
            "Latest Activity",
            history[0]["date"]
        )
    else:
        st.metric(
            "Latest Activity",
            "No activity"
        )

st.divider()

# Display history
if history:

    st.subheader("Your Previous Predictions")

    for index, record in enumerate(history):

        symptoms = record["symptoms"]
        predictions = record["predictions"]
        prediction_date = record["date"]

        with st.expander(
            f"🩺 Prediction {index + 1} | {prediction_date}",
            expanded=(index == 0)
        ):

            st.markdown("### Selected Symptoms")

            st.write(symptoms)

            st.markdown("### AI Suggestions")

            for rank, prediction in enumerate(predictions, start=1):

                condition = prediction["condition"]
                score = prediction["confidence"]

                st.markdown(
                    f"**{rank}. {condition}** — {score:.2f}% model score"
                )

                st.progress(
                    min(max(int(score), 0), 100)
                )

            st.caption(
                "These are model scores from a synthetic dataset, "
                "not medical probabilities or diagnoses."
            )

    # Export history
    st.divider()

    st.subheader("📥 Export History")

    export_records = []

    for record in history:

        for rank, prediction in enumerate(
            record["predictions"],
            start=1
        ):

            export_records.append({
                "Date": record["date"],
                "Symptoms": record["symptoms"],
                "Rank": rank,
                "Suggested Category": prediction["condition"],
                "Model Score (%)": prediction["confidence"]
            })

    export_df = pd.DataFrame(export_records)

    csv_data = export_df.to_csv(
        index=False
    ).encode("utf-8")

    st.download_button(
        label="Download Full Prediction History",
        data=csv_data,
        file_name="healthtrack_prediction_history.csv",
        mime="text/csv",
        use_container_width=True
    )

    # Clear history
    st.divider()

    st.subheader("🗑️ Clear History")

    confirm_clear = st.checkbox(
        "I understand that clearing history will permanently delete "
        "my saved predictions from this database."
    )

    if st.button(
        "Clear All Prediction History",
        disabled=not confirm_clear,
        use_container_width=True
    ):

        clear_prediction_history(user_email)

        # Also clear current session history
        st.session_state.prediction_history = []
        st.session_state.predictions = None
        st.session_state.selected_symptoms = []

        st.success("Your prediction history has been cleared.")

        st.rerun()

else:

    st.info(
        "No prediction history found. Visit the Symptom Checker "
        "to make your first prediction."
    )

    if st.button(
        "Go to Symptom Checker",
        use_container_width=True
    ):
        st.switch_page("pages/Symptom_Checker.py")

st.divider()

st.caption(
    "HealthTrack AI | History is stored locally in SQLite | "
    "Educational prototype only"
)
