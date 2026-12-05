
import pandas as pd

# Load raw hospital data
file_path = "data/raw/hospital_encounters.csv"
df = pd.read_csv(file_path)

print("\n--- DATASET OVERVIEW ---")
print("Rows and columns:", df.shape)

print("\n--- COLUMN INFORMATION ---")
df.info()

print("\n--- MISSING VALUES ---")
print(df.isnull().sum())

print("\n--- DUPLICATE RECORDS ---")
print(df.duplicated().sum())

print("\n--- NUMERICAL SUMMARY ---")
print(df.describe())
