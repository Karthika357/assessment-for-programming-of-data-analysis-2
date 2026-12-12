import streamlit as st
import pandas as pd
from pathlib import Path


# Locate the project root folder
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# Dataset location
DATA_FILE = PROJECT_ROOT / "hypertension_dataset_5000.csv"

@st.cache_data
def load_dataset(file_bytes=None):

    if file_bytes is not None:

        from io import BytesIO

        df = pd.read_csv(BytesIO(file_bytes))

    elif DATA_FILE.exists():

        df = pd.read_csv(DATA_FILE)

    else:

        raise FileNotFoundError(
            f"Dataset not found at: {DATA_FILE}"
        )

    # Remove unnecessary whitespace
    for col in df.select_dtypes(
        include=["object", "string"]
    ).columns:

        df[col] = df[col].astype("string").str.strip()

    return df


def validate_dataset(df):

    required_columns = [
        "Age",
        "Gender",
        "Hypertension"
    ]

    missing = [
        col for col in required_columns
        if col not in df.columns
    ]

    if missing:

        raise ValueError(
            "Missing required columns: "
            + ", ".join(missing)
        )

    if df.empty:

        raise ValueError("The dataset is empty.")

    if df["Hypertension"].isna().any():

        raise ValueError(
            "Some hypertension target labels are missing."
        )

    return True
