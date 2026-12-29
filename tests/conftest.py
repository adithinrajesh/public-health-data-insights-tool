import pandas as pd
import pytest

from app import create_app
from src.database import create_table, load_csv_to_db

SAMPLE_ROWS = [
    # Name, Age, Gender, Blood Type, Medical Condition, Date of Admission, Doctor, Hospital,
    # Insurance Provider, Billing Amount, Room Number, Admission Type, Discharge Date,
    # Medication, Test Results
    ["alice smith", 25, "Female", "O+", "Asthma", "2023-01-05", "Dr. Adams", "General Hospital",
     "Aetna", 1200.0, 101, "Emergency", "2023-01-10", "Ibuprofen", "Normal"],
    ["bob jones", 45, "Male", "A-", "Diabetes", "2023-03-01", "Dr. Brown", "City Hospital",
     "Medicare", 3400.0, 202, "Elective", "2023-03-05", "Aspirin", "Abnormal"],
    ["carol white", 67, "Female", "B+", "Diabetes", "2022-11-20", "Dr. Adams", "General Hospital",
     "Medicare", 5600.0, 303, "Urgent", "2022-12-01", "Paracetamol", "Inconclusive"],
    ["dan green", 33, "Male", "AB+", "Hypertension", "2023-06-15", "Dr. Clark", "City Hospital",
     "Cigna", 800.0, 404, "Emergency", "2023-06-18", "Lipitor", "Normal"],
]
COLUMNS = [
    "Name", "Age", "Gender", "Blood Type", "Medical Condition", "Date of Admission", "Doctor",
    "Hospital", "Insurance Provider", "Billing Amount", "Room Number", "Admission Type",
    "Discharge Date", "Medication", "Test Results",
]


@pytest.fixture
def test_db(tmp_path, monkeypatch):
    """Point the app at a fresh SQLite database loaded with a few sample patients."""
    monkeypatch.setenv("HEALTH_DB_PATH", str(tmp_path / "test_health.db"))
    csv_path = tmp_path / "sample.csv"
    pd.DataFrame(SAMPLE_ROWS, columns=COLUMNS).to_csv(csv_path, index=False)
    create_table()
    load_csv_to_db(csv_path)
    return tmp_path / "test_health.db"


@pytest.fixture
def client(test_db):
    app = create_app()
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client
