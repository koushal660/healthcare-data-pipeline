
import pandas as pd
from pathlib import Path

# 1. Read raw data
input_path = "data/raw/hospital_encounters.csv"
df = pd.read_csv(input_path)

print("Records received:", len(df))

# 2. Identify data-quality issues
required_columns = [
    "patient_id",
    "encounter_id",
    "age",
    "department",
    "diagnosis",
    "treatment_cost",
    "length_of_stay",
    "insurance_provider",
    "discharge_status"
]

# Missing required fields
missing_mask = df[required_columns].isnull().any(axis=1)

# Duplicate encounter IDs
duplicate_mask = df["encounter_id"].duplicated(keep="first")

# Invalid numerical values
invalid_age_mask = ~df["age"].between(0, 120)
invalid_cost_mask = df["treatment_cost"] <= 0
invalid_stay_mask = df["length_of_stay"] <= 0

# 3. Combine validation rules
rejected_mask = (
    missing_mask
    | duplicate_mask
    | invalid_age_mask
    | invalid_cost_mask
    | invalid_stay_mask
)

# 4. Separate valid and rejected records
valid_data = df.loc[~rejected_mask].copy()
rejected_data = df.loc[rejected_mask].copy()

# 5. Add rejection reasons
def get_rejection_reason(row):
    reasons = []

    if row[required_columns].isnull().any():
        reasons.append("Missing required field")

    if row["encounter_id"] in df.loc[
        duplicate_mask, "encounter_id"
    ].values:
        reasons.append("Duplicate encounter ID")

    if pd.notna(row["age"]) and not 0 <= row["age"] <= 120:
        reasons.append("Invalid age")

    if pd.notna(row["treatment_cost"]) and row["treatment_cost"] <= 0:
        reasons.append("Invalid treatment cost")

    if row["length_of_stay"] <= 0:
        reasons.append("Invalid length of stay")

    return "; ".join(reasons)

rejected_data["rejection_reason"] = rejected_data.apply(
    get_rejection_reason, axis=1
)

# 6. Save outputs
Path("data/processed").mkdir(parents=True, exist_ok=True)
Path("data/rejected").mkdir(parents=True, exist_ok=True)

valid_data.to_csv(
    "data/processed/clean_hospital_data.csv",
    index=False
)

rejected_data.to_csv(
    "data/rejected/rejected_hospital_data.csv",
    index=False
)

# 7. Print summary
print("\n--- DATA QUALITY REPORT ---")
print("Total records:", len(df))
print("Valid records:", len(valid_data))
print("Rejected records:", len(rejected_data))

print("\nRejection reasons:")
print(rejected_data["rejection_reason"].value_counts())

print("\nData cleaning completed!")
