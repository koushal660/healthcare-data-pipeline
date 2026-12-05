
import sqlite3
import pandas as pd
from pathlib import Path

# Project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# File paths
DATA_PATH = BASE_DIR / "data" / "processed" / "clean_hospital_data.csv"
DB_PATH = BASE_DIR / "data" / "hospital.db"


def load_data():

    # Read cleaned hospital data
    data = pd.read_csv(DATA_PATH)

    # Connect to SQLite database
    connection = sqlite3.connect(DB_PATH)

    try:
        cursor = connection.cursor()

        # Create table if it does not exist
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS hospital_encounters (
                patient_id TEXT,
                encounter_id TEXT PRIMARY KEY,
                age REAL,
                department TEXT,
                diagnosis TEXT,
                treatment_cost REAL,
                length_of_stay INTEGER,
                insurance_provider TEXT,
                discharge_status TEXT
            )
        """)

        # Count records before loading
        cursor.execute("SELECT COUNT(*) FROM hospital_encounters")
        records_before = cursor.fetchone()[0]

        # Prepare records for SQLite
        records = [
            tuple(
                None if pd.isna(value)
                else value.item() if hasattr(value, "item")
                else value
                for value in row
            )
            for row in data.itertuples(index=False, name=None)
        ]

        # Insert new records and ignore existing encounter IDs
        cursor.executemany("""
            INSERT OR IGNORE INTO hospital_encounters
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, records)

        # Count records after loading
        cursor.execute("SELECT COUNT(*) FROM hospital_encounters")
        records_after = cursor.fetchone()[0]

        inserted_records = records_after - records_before
        skipped_records = len(records) - inserted_records

        connection.commit()

        print("Data loading completed successfully!")
        print("Records received:", len(records))
        print("New records inserted:", inserted_records)
        print("Existing records skipped:", skipped_records)
        print("Total records in database:", records_after)

    except Exception:
        connection.rollback()
        print("Database loading failed. Transaction rolled back.")
        raise

    finally:
        connection.close()


if __name__ == "__main__":
    load_data()
