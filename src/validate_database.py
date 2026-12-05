
import pandas as pd
import sqlite3
from pathlib import Path

# Locate the project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Locate the database
DB_PATH = BASE_DIR / "data" / "hospital.db"

# Connect to the database
connection = sqlite3.connect(DB_PATH)

cursor = connection.cursor()

cursor.execute("""
    SELECT COUNT(*)
    FROM hospital_encounters;
""")

total_records = cursor.fetchone()[0]

cursor.execute("""
    SELECT COUNT(*)
    FROM (
        SELECT encounter_id
        FROM hospital_encounters
        GROUP BY encounter_id
        HAVING COUNT(*) > 1
    );
""")

duplicate_records = cursor.fetchone()[0]

cursor.execute("""
    SELECT COUNT(*)
    FROM hospital_encounters
    WHERE patient_id IS NULL
       OR encounter_id IS NULL
       OR age IS NULL
       OR department IS NULL
       OR diagnosis IS NULL
       OR treatment_cost IS NULL;
""")

missing_records = cursor.fetchone()[0]

print(f"Records with missing required fields: {missing_records}")
print(f"Duplicate encounter IDs: {duplicate_records}")
print(f"Total records in database: {total_records}")

# Source-to-target reconciliation
raw_path = BASE_DIR / "data" / "raw" / "hospital_encounters.csv"
rejected_path = BASE_DIR / "data" / "rejected" / "rejected_hospital_data.csv"

source_count = len(pd.read_csv(raw_path))
rejected_count = len(pd.read_csv(rejected_path))

valid_count = total_records

print("\n--- Source-to-Target Reconciliation ---")
print(f"Source records: {source_count}")
print(f"Valid records: {valid_count}")
print(f"Rejected records: {rejected_count}")

if source_count == valid_count + rejected_count:
    print("Reconciliation: PASSED")
else:
    print("Reconciliation: FAILED")
    connection.close()
    raise SystemExit("Pipeline stopped: Record count mismatch!")

connection.close()
