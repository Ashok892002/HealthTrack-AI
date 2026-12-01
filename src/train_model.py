from pathlib import Path

import joblib
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import StratifiedKFold, cross_val_predict
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

from preprocessing import (
    load_dataset,
    prepare_features_target,
    SYMPTOM_FEATURES,
)


# Project paths
PROJECT_ROOT = Path(__file__).resolve().parent.parent
MODEL_PATH = PROJECT_ROOT / "models" / "symptom_model.pkl"


def create_model():
    """Create a Random Forest classification model."""

    model = RandomForestClassifier(
        n_estimators=200,
        random_state=42,
        class_weight="balanced",
    )

    return model


def evaluate_model(X, y, model):
    """Evaluate the model using stratified 5-fold cross-validation."""

    cv = StratifiedKFold(
        n_splits=5,
        shuffle=True,
        random_state=42,
    )

    # Generate predictions on held-out folds
    predictions = cross_val_predict(
        model,
        X,
        y,
        cv=cv,
    )

    accuracy = accuracy_score(y, predictions)

    print("\n--- CROSS-VALIDATION EVALUATION ---")
    print(f"Cross-validation accuracy: {accuracy:.2f}")

    print("\n--- CLASSIFICATION REPORT ---")
    print(
        classification_report(
            y,
            predictions,
            zero_division=0,
        )
    )

    print("\n--- CONFUSION MATRIX ---")
    print(confusion_matrix(y, predictions))

    print(
        "\nNote: These results use a tiny synthetic dataset. "
        "They are software-development metrics, not evidence "
        "of medical accuracy."
    )


def train_and_save_model():
    """Train the model and save it for application use."""

    print("Loading dataset...")

    df = load_dataset()
    X, y = prepare_features_target(df)

    print(f"Dataset size: {X.shape[0]} rows")
    print(f"Feature count: {X.shape[1]}")
    print(f"Classes: {y.nunique()}")

    # Evaluate using cross-validation
    model = create_model()
    evaluate_model(X, y, model)

    # Train final model using the complete dataset
    print("\nTraining final model on the full dataset...")

    model.fit(X, y)

    # Save model and required feature information together
    model_bundle = {
        "model": model,
        "features": SYMPTOM_FEATURES,
        "classes": model.classes_.tolist(),
    }

    MODEL_PATH.parent.mkdir(parents=True, exist_ok=True)

    joblib.dump(model_bundle, MODEL_PATH)

    print(f"\nModel saved successfully: {MODEL_PATH}")
    print("Training completed!")


if __name__ == "__main__":
    train_and_save_model()