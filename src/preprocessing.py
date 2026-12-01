from pathlib import Path
import pandas as pd

# Locate the project root directory
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# Define our symptom features
SYMPTOM_FEATURES = [
    "fever",
    "cough",
    "sore_throat",
    "runny_nose",
    "sneezing",
    "headache",
    "fatigue",
    "body_aches",
    "nausea",
    "diarrhea",
    "itchy_eyes",
    "light_sensitivity",
]

# Define our target column
TARGET_COLUMN = "condition"


def load_dataset():
    """Load the symptom dataset from the data directory."""

    dataset_path = PROJECT_ROOT / "data" / "symptom_dataset.csv"

    if not dataset_path.exists():
        raise FileNotFoundError(
            f"Dataset not found: {dataset_path}"
        )

    return pd.read_csv(dataset_path)


def prepare_features_target(df):
    """Validate dataset and separate features (X) from target (y)."""

    required_columns = SYMPTOM_FEATURES + [TARGET_COLUMN]

    # Check required columns
    missing_columns = [
        column for column in required_columns
        if column not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {missing_columns}"
        )

    # Select symptom columns as features
    X = df[SYMPTOM_FEATURES].copy()

    # Select condition column as target
    y = df[TARGET_COLUMN].copy()

    # Validate missing values
    if X.isnull().any().any() or y.isnull().any():
        raise ValueError("Dataset contains missing values.")

    # Validate binary symptom values
    if not X.isin([0, 1]).all().all():
        raise ValueError("Symptom features must contain only 0 or 1.")

    return X, y