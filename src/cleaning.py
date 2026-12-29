import sqlite3

import pandas as pd

from src.config import get_db_path


def create_connection():
    return sqlite3.connect(get_db_path())

def load_data_from_db():
    conn = create_connection()
    df = pd.read_sql_query("SELECT * FROM patients", conn)
    conn.close()
    if "id" in df.columns:
        df["id"] = df["id"].astype(int)
    return df

def clean_data(df: pd.DataFrame, for_summary=False) -> pd.DataFrame:
    """
    Clean the dataset:
    - Strips strings, normalizes case
    - Converts numeric columns
    - Parses dates
    - Optional: sanitizes numeric columns for summary analysis
    """
    # Strip strings and normalize
    str_cols = ["Name", "Gender", "BloodType", "MedicalCondition", 
                "Doctor", "Hospital", "InsuranceProvider", 
                "AdmissionType", "Medication", "TestResults"]
    for col in str_cols:
        if col in df.columns:
            df[col] = df[col].astype(str).str.strip().str.title()

    # Handle numeric values
    if "Age" in df.columns:
        df["Age"] = pd.to_numeric(df["Age"], errors='coerce').fillna(0).astype(int)
        if for_summary:
            df = df[df["Age"] >= 0]  # ensure positive ages

    if "BillingAmount" in df.columns:
        df["BillingAmount"] = pd.to_numeric(df["BillingAmount"], errors='coerce').fillna(0.0).astype(float)
        if for_summary:
            df = df[df["BillingAmount"] >= 0.0]  # remove negative billing for summaries

    # Dates
    for col in ["DateOfAdmission", "DischargeDate"]:
        if col in df.columns:
            df[col] = pd.to_datetime(df[col], errors='coerce')

    # Room Number
    if "RoomNumber" in df.columns:
        df["RoomNumber"] = df["RoomNumber"].fillna("Unknown").astype(str)

    return df

def save_cleaned_data(df: pd.DataFrame):
    conn = create_connection()
    df.to_sql("patients", conn, if_exists="replace", index=False)
    conn.close()
    print("Cleaned data saved to database")

def save_to_db(df: pd.DataFrame):
    """Save dataframe to the correct SQLite DB."""
    conn = create_connection()
    df.to_sql("patients", conn, if_exists="replace", index=False)
    conn.close()
