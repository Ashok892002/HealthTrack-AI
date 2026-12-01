from pathlib import Path

import joblib
import pandas as pd

from src.preprocessing import SYMPTOM_FEATURES


# Locate the saved model
PROJECT_ROOT = Path(__file__).resolve().parent.parent
MODEL_PATH = PROJECT_ROOT / "models" / "symptom_model.pkl"


def predict_conditions(selected_symptoms, top_n=3):
    """
    Predict mock condition categories based on selected symptoms.

    Parameters:
        selected_symptoms: List of symptom feature names.
        top_n: Number of top predictions to return.

    Returns:
        List of dictionaries containing condition labels and scores.
    """

    # Validate input
    if not selected_symptoms:
        raise ValueError("Please provide at least one symptom.")

    unknown_symptoms = [
        symptom for symptom in selected_symptoms
        if symptom not in SYMPTOM_FEATURES
    ]

    if unknown_symptoms:
        raise ValueError(
            f"Unknown symptoms provided: {unknown_symptoms}"
        )

    # Check model availability
    if not MODEL_PATH.exists():
        raise FileNotFoundError(
            "Trained model file was not found."
        )

    # Load the saved model bundle
    model_bundle = joblib.load(MODEL_PATH)

    model = model_bundle["model"]
    features = model_bundle["features"]

    # Convert symptoms into binary feature values
    input_data = {
        feature: int(feature in selected_symptoms)
        for feature in features
    }

    # Create a DataFrame in the correct feature order
    input_df = pd.DataFrame([input_data], columns=features)

    # Get model probability scores
    probabilities = model.predict_proba(input_df)[0]

    classes = model.classes_

    # Sort classes from highest score to lowest
    ranked_indices = probabilities.argsort()[::-1]

    results = []

    for index in ranked_indices[:top_n]:
        results.append(
            {
                "condition": str(classes[index]),
                "confidence": round(float(probabilities[index]) * 100, 2),
            }
        )

    if not results:
        raise RuntimeError("No predictions could be generated.")

    return results


if __name__ == "__main__":
    # Test prediction directly from the terminal
    test_symptoms = [
        "fever",
        "cough",
        "headache",
        "fatigue",
    ]

    predictions = predict_conditions(test_symptoms)

    print("\n--- TEST PREDICTIONS ---")

    for prediction in predictions:
        print(
            f"{prediction['condition']}: "
            f"{prediction['confidence']}%"
        )