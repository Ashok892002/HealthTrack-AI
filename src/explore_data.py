from pathlib import Path
import pandas as pd

# Locate the project directory
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# Load the dataset
dataset_path = PROJECT_ROOT / "data" / "symptom_dataset.csv"
df = pd.read_csv(dataset_path)

# 1. Display dataset
print("\n--- DATASET PREVIEW ---")
print(df.head())

# 2. Dataset shape
print("\n--- DATASET SHAPE ---")
print(f"Rows: {df.shape[0]}")
print(f"Columns: {df.shape[1]}")

# 3. Column names
print("\n--- COLUMN NAMES ---")
print(df.columns.tolist())

# 4. Data types
print("\n--- DATA TYPES ---")
print(df.dtypes)

# 5. Missing values
print("\n--- MISSING VALUES ---")
print(df.isnull().sum())

# 6. Condition distribution
print("\n--- CONDITION DISTRIBUTION ---")
print(df["condition"].value_counts())

# 7. Dataset information
print("\n--- DATASET INFO ---")
df.info()