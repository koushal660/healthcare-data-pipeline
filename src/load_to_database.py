
import sqlite3
import pandas as pd
from pathlib import Path

# Project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# File paths
DATA_PATH = BASE_DIR / "data" / "processed" / "clean_hospital_data.csv"
DB_PATH = BASE_DIR / "data" / "hospital.db"

# Read cleaned hospital data
data = pd.read_csv(DATA_PATH)

# Connect to SQLite database
connection = sqlite3.connect(DB_PATH)

# Load data into a SQL table
data.to_sql(
    "hospital_encounters",
    connection,
    if_exists="replace",
    index=False
)

# Verify the loaded records
cursor = connection.cursor()
cursor.execute("SELECT COUNT(*) FROM hospital_encounters")
record_count = cursor.fetchone()[0]

print("Data loaded successfully!")
print("Records in database:", record_count)

connection.close()
