"""
Shared data loading and cleaning functions.
Used by multiple steps and the dashboard.
"""

import pandas as pd

from config import DATA_PATH, ZERO_AS_MISSING_COLS


def load_data(filepath=None):
    """Load the diabetes CSV into a pandas DataFrame."""
    path = filepath or DATA_PATH
    return pd.read_csv(path)


def count_zero_values(df, columns=None):
    """Count how many zero values exist in each column."""
    columns = columns or ZERO_AS_MISSING_COLS
    return {col: int((df[col] == 0).sum()) for col in columns}


def clean_data(df):
    """
    Clean the Pima Indians Diabetes dataset.

    Steps:
    1. Replace invalid zeros with NaN in medical measurement columns
    2. Fill missing values with the column median
    """
    cleaned = df.copy()

    # Step 1: zeros in these columns are not medically valid — treat as missing
    for col in ZERO_AS_MISSING_COLS:
        cleaned[col] = cleaned[col].replace(0, pd.NA)

    # Step 2: impute missing values with median (robust to outliers)
    for col in ZERO_AS_MISSING_COLS:
        median_value = cleaned[col].median()
        cleaned[col] = cleaned[col].fillna(median_value)

    return cleaned


def get_feature_target_split(df):
    """Split DataFrame into features (X) and target (y)."""
    from config import FEATURE_COLUMNS, TARGET_COLUMN

    X = df[FEATURE_COLUMNS]
    y = df[TARGET_COLUMN]
    return X, y
