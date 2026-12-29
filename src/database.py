import sqlite3
import pandas as pd
import os

from src.config import get_db_path


def create_connection():
    db_path = get_db_path()
    os.makedirs(os.path.dirname(db_path), exist_ok=True)
    return sqlite3.connect(db_path)

def create_table():
    conn = create_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS patients (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            Name TEXT,
            Age INTEGER,
            Gender TEXT,
            BloodType TEXT,
            MedicalCondition TEXT,
            DateOfAdmission TEXT,
            Doctor TEXT,
            Hospital TEXT,
            InsuranceProvider TEXT,
            BillingAmount REAL,
            RoomNumber TEXT,
            AdmissionType TEXT,
            DischargeDate TEXT,
            Medication TEXT,
            TestResults TEXT
        )
    """)
    
    conn.commit()
    conn.close()
    print("Table created successfully.")

def load_csv_to_db(csv_path):
    conn = create_connection()
    df = pd.read_csv(csv_path)

    # Remove spaces to match SQL queries
    df.columns = [c.replace(" ", "") for c in df.columns]

    df.to_sql("patients", conn, if_exists="append", index=False)
    conn.close()
    print("Data loaded into database!")
