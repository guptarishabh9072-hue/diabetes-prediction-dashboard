"""Prediction helpers, health insights, and risk analysis."""

from typing import List, Tuple

import pandas as pd

from config import FEATURE_COLUMNS

# Clinical reference ranges for UI hints (approximate adult norms)
FEATURE_RANGES = {
    "Pregnancies": (0, 17, "count"),
    "Glucose": (70, 140, "mg/dL"),
    "BloodPressure": (60, 90, "mm Hg"),
    "SkinThickness": (10, 50, "mm"),
    "Insulin": (16, 166, "mu U/ml"),
    "BMI": (18.5, 30.0, "kg/m^2"),
    "DiabetesPedigreeFunction": (0.0, 1.5, "score"),
    "Age": (21, 81, "years"),
}

FEATURE_LABELS = {
    "Pregnancies": "Pregnancies",
    "Glucose": "Glucose Level",
    "BloodPressure": "Blood Pressure",
    "SkinThickness": "Skin Thickness",
    "Insulin": "Insulin Level",
    "BMI": "Body Mass Index",
    "DiabetesPedigreeFunction": "Diabetes Pedigree",
    "Age": "Age",
}

# Preset patient profiles for quick testing
PATIENT_PRESETS = {
    "Healthy Adult": {
        "Pregnancies": 1, "Glucose": 85, "BloodPressure": 70,
        "SkinThickness": 25, "Insulin": 80, "BMI": 22.0,
        "DiabetesPedigreeFunction": 0.25, "Age": 30,
    },
    "At-Risk Profile": {
        "Pregnancies": 3, "Glucose": 155, "BloodPressure": 88,
        "SkinThickness": 35, "Insulin": 200, "BMI": 35.0,
        "DiabetesPedigreeFunction": 0.65, "Age": 50,
    },
    "High Glucose Case": {
        "Pregnancies": 2, "Glucose": 180, "BloodPressure": 75,
        "SkinThickness": 30, "Insulin": 150, "BMI": 28.0,
        "DiabetesPedigreeFunction": 0.45, "Age": 45,
    },
    "Dataset Median": None,  # filled dynamically
}


def get_bmi_category(bmi: float) -> Tuple[str, str]:
    """Return BMI category label and color key."""
    if bmi < 18.5:
        return "Underweight", "mod"
    if bmi < 25:
        return "Normal", "low"
    if bmi < 30:
        return "Overweight", "mod"
    return "Obese", "high"


def get_risk_level(risk_pct: float) -> Tuple[str, str, str]:
    """Return risk label, CSS pill class, and advice tier."""
    if risk_pct >= 70:
        return "High Risk", "dm-pill-high", "high"
    if risk_pct >= 40:
        return "Moderate Risk", "dm-pill-mod", "moderate"
    return "Low Risk", "dm-pill-low", "low"


def run_prediction(model, scaler, metrics, input_data: pd.DataFrame):
    """Run model prediction and return label, probabilities."""
    uses_scaling = metrics.get("uses_scaling", True)

    if uses_scaling:
        X = scaler.transform(input_data)
    else:
        X = input_data

    prediction = int(model.predict(X)[0])
    probability = model.predict_proba(X)[0]
    return prediction, probability


def compute_feature_contributions(model, input_data: pd.DataFrame, df_stats: pd.DataFrame):
    """
    Estimate per-feature risk contribution using importance * normalized deviation.
    Works best with tree models that expose feature_importances_.
    """
    if not hasattr(model, "feature_importances_"):
        return pd.DataFrame()

    importances = pd.Series(model.feature_importances_, index=FEATURE_COLUMNS)
    stds = df_stats[FEATURE_COLUMNS].std().replace(0, 1)
    medians = df_stats[FEATURE_COLUMNS].median()
    deviation = ((input_data.iloc[0] - medians) / stds).abs()
    contribution = (importances * deviation).sort_values(ascending=False)

    result = pd.DataFrame({
        "Feature": [FEATURE_LABELS.get(c, c) for c in contribution.index],
        "Contribution": contribution.values,
        "Value": [input_data.iloc[0][c] for c in contribution.index],
        "Dataset Median": [medians[c] for c in contribution.index],
    })
    return result


def compare_to_population(input_data: pd.DataFrame, df_stats: pd.DataFrame) -> pd.DataFrame:
    """Compare patient values against dataset mean and median."""
    rows = []
    for col in FEATURE_COLUMNS:
        val = input_data.iloc[0][col]
        mean = df_stats[col].mean()
        median = df_stats[col].median()
        diff_pct = ((val - median) / median * 100) if median else 0
        rows.append({
            "Feature": FEATURE_LABELS.get(col, col),
            "Your Value": round(float(val), 2),
            "Population Median": round(float(median), 2),
            "Population Mean": round(float(mean), 2),
            "vs Median (%)": round(diff_pct, 1),
        })
    return pd.DataFrame(rows)


def generate_health_tips(input_data: pd.DataFrame, risk_pct: float) -> List[str]:
    """Generate personalized health recommendations based on inputs."""
    tips = []
    row = input_data.iloc[0]

    if row["Glucose"] >= 140:
        tips.append("Your glucose level is elevated. Reduce refined sugar intake and monitor blood sugar regularly.")
    elif row["Glucose"] >= 100:
        tips.append("Glucose is in the pre-diabetic range. Consider a low-glycemic diet and regular exercise.")

    bmi = row["BMI"]
    if bmi >= 30:
        tips.append("BMI indicates obesity. A structured weight-loss plan can significantly reduce diabetes risk.")
    elif bmi >= 25:
        tips.append("BMI is in the overweight range. Even 5–7% weight loss can improve insulin sensitivity.")

    if row["BloodPressure"] >= 90:
        tips.append("Blood pressure is high. Reduce sodium intake and manage stress alongside diabetes prevention.")

    if row["Age"] >= 45:
        tips.append("Diabetes risk increases with age. Schedule regular HbA1c screenings every 1–2 years.")

    if row["DiabetesPedigreeFunction"] >= 0.5:
        tips.append("Family history suggests genetic predisposition. Early screening and lifestyle changes are key.")

    if row["Insulin"] >= 200:
        tips.append("Elevated insulin may indicate insulin resistance. Focus on whole foods and physical activity.")

    if risk_pct >= 70:
        tips.append("High predicted risk — please consult a healthcare professional for clinical evaluation.")
    elif risk_pct >= 40:
        tips.append("Moderate risk detected. Maintain an active lifestyle and track health metrics monthly.")

    if not tips:
        tips.append("Your profile looks healthy. Continue balanced nutrition, regular exercise, and annual checkups.")

    return tips


def inputs_to_dataframe(values: dict) -> pd.DataFrame:
    """Convert a values dict to a single-row feature DataFrame."""
    return pd.DataFrame([[values[c] for c in FEATURE_COLUMNS]], columns=FEATURE_COLUMNS)
