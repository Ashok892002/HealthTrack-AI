
import streamlit as st
import pandas as pd

from src.predict import predict_conditions
from src.database import save_prediction

st.set_page_config(
    page_title="Symptom Checker | HealthTrack AI",
    page_icon="🩺",
    layout="wide"
)

# Authentication check
if not st.session_state.get("logged_in", False):
    st.warning("Please login first.")
    st.stop()

# Initialize session state
if "prediction_history" not in st.session_state:
    st.session_state.prediction_history = []

if "predictions" not in st.session_state:
    st.session_state.predictions = None

if "selected_symptoms" not in st.session_state:
    st.session_state.selected_symptoms = []

# Symptom labels
SYMPTOM_LABELS = {
    "fever": "Fever",
    "cough": "Cough",
    "sore_throat": "Sore Throat",
    "runny_nose": "Runny Nose",
    "sneezing": "Sneezing",
    "headache": "Headache",
    "fatigue": "Fatigue",
    "body_aches": "Body Aches",
    "nausea": "Nausea",
    "diarrhea": "Diarrhea",
    "itchy_eyes": "Itchy Eyes",
    "light_sensitivity": "Light Sensitivity"
}

# Page header
st.title("🩺 AI Symptom Checker")

st.write(
    "Select the symptoms you are currently experiencing."
)

st.info(
    "This educational prototype uses synthetic data. "
    "Results are not medical diagnoses or validated medical advice."
)

# Symptom selection form
with st.form("symptom_form"):

    st.subheader("Select Your Symptoms")

    selected_symptoms = []

    columns = st.columns(3)

    for index, (key, label) in enumerate(SYMPTOM_LABELS.items()):

        with columns[index % 3]:

            if st.checkbox(label, key=f"symptom_{key}"):
                selected_symptoms.append(key)

    submitted = st.form_submit_button(
        "🔍 Analyze My Symptoms",
        use_container_width=True
    )

# Prediction processing
if submitted:

    if not selected_symptoms:

        st.session_state.predictions = None
        st.session_state.selected_symptoms = []

        st.error("Please enter at least one symptom")

    else:

        try:

            predictions = predict_conditions(
                selected_symptoms,
                top_n=3
            )

            if not predictions or len(predictions) < 3:
                raise RuntimeError("Prediction unavailable")

            # Save current prediction
            st.session_state.predictions = predictions
            st.session_state.selected_symptoms = selected_symptoms

            # Save prediction to SQLite
            save_prediction(
                st.session_state.user_email,
                selected_symptoms,
                predictions
            )

            # Save prediction to session history
            history_record = {
                "symptoms": ", ".join(selected_symptoms),
                "predictions": predictions.copy(),
                "date": pd.Timestamp.now().strftime(
                    "%d-%m-%Y %I:%M %p"
                )
            }

            st.session_state.prediction_history.append(
                history_record
            )

            st.success("Prediction completed successfully!")

        except Exception:

            st.session_state.predictions = None
            st.session_state.selected_symptoms = []

            st.error(
                "Unable to predict conditions at this time"
            )

# Display prediction results
if st.session_state.predictions:

    st.divider()

    st.subheader("📊 AI Prediction Results")

    predictions = st.session_state.predictions

    result_columns = st.columns(3)

    for index, prediction in enumerate(predictions):

        with result_columns[index]:

            confidence = prediction["confidence"]

            st.metric(
                label=f"Suggestion {index + 1}",
                value=prediction["condition"],
                delta=f"{confidence:.2f}% model score",
                delta_color="off"
            )

            st.progress(
                min(max(int(confidence), 0), 100)
            )

    # Detailed results
    st.subheader("Detailed Results")

    results_df = pd.DataFrame(predictions)

    results_df.columns = [
        "Suggested Category",
        "Model Score (%)"
    ]

    st.dataframe(
        results_df,
        use_container_width=True,
        hide_index=True
    )

    # Selected symptoms
    symptoms_text = ", ".join(
        st.session_state.selected_symptoms
    )

    st.write(
        "**Selected symptoms:**",
        symptoms_text
    )

    # Download report
    download_df = results_df.copy()

    download_df.insert(
        0,
        "Selected Symptoms",
        symptoms_text
    )

    csv_data = download_df.to_csv(
        index=False
    ).encode("utf-8")

    st.download_button(
        label="📥 Download Prediction Report",
        data=csv_data,
        file_name="healthtrack_ai_results.csv",
        mime="text/csv"
    )

st.divider()

st.caption(
    "HealthTrack AI | Educational prototype | "
    "Always consult a qualified healthcare professional."
)
