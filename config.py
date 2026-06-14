"""
Project configuration — paths and constants used across all steps.
"""

from pathlib import Path

# Base project folder (where this file lives)
BASE_DIR = Path(__file__).resolve().parent

# Data file
DATA_PATH = BASE_DIR / "diabetes.csv"

# Output folders
MODELS_DIR = BASE_DIR / "models"
OUTPUTS_DIR = BASE_DIR / "outputs"
PLOTS_DIR = OUTPUTS_DIR / "plots"

# Saved model and scaler filenames
MODEL_PATH = MODELS_DIR / "diabetes_model.pkl"
SCALER_PATH = MODELS_DIR / "scaler.pkl"
METRICS_PATH = MODELS_DIR / "model_metrics.json"

# Columns where 0 means missing in the Pima dataset
ZERO_AS_MISSING_COLS = [
    "Glucose",
    "BloodPressure",
    "SkinThickness",
    "Insulin",
    "BMI",
]

# Feature columns (everything except target)
FEATURE_COLUMNS = [
    "Pregnancies",
    "Glucose",
    "BloodPressure",
    "SkinThickness",
    "Insulin",
    "BMI",
    "DiabetesPedigreeFunction",
    "Age",
]

TARGET_COLUMN = "Outcome"

# Train/test split settings
TEST_SIZE = 0.2
RANDOM_STATE = 42
