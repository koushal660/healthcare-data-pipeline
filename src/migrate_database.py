
import sqlite3
from pathlib import Path

# Project directory
BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "data" / "hospital.db"


def migrate_database():

    connection = sqlite3.connect(DB_PATH)

    try:
        cursor = connection.cursor()

        # Start a database transaction
        cursor.execute("BEGIN")

        # Rename the existing table
        cursor.execute("""
            ALTER TABLE hospital_encounters
            RENAME TO hospital_encounters_old
        """)

        # Create the new table with a primary key
        cursor.execute("""
            CREATE TABLE hospital_encounters (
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

        # Copy existing records into the new table
        cursor.execute("""
            INSERT INTO hospital_encounters
            SELECT * FROM hospital_encounters_old
        """)

        # Remove the old table
        cursor.execute("""
            DROP TABLE hospital_encounters_old
        """)

        # Verify record count
        cursor.execute("SELECT COUNT(*) FROM hospital_encounters")
        record_count = cursor.fetchone()[0]

        connection.commit()

        print("Database migration completed successfully!")
        print("Records preserved:", record_count)

    except Exception:
        connection.rollback()
        print("Migration failed. Changes rolled back.")
        raise

    finally:
        connection.close()


if __name__ == "__main__":
    migrate_database()
