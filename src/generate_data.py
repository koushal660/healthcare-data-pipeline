
import pandas as pd
import numpy as np
from pathlib import Path

# Reproducible synthetic data
np.random.seed(42)

departments = [
    "Cardiology",
    "Neurology",
    "Orthopedics",
    "Emergency",
    "General Medicine"
]

diagnoses = [
    "Hypertension",
    "Diabetes",
    "Fracture",
    "Migraine",
    "Cardiac Disease"
]

insurance = ["Aetna", "Cigna", "UnitedHealth", "Medicare"]

n = 500

data = pd.DataFrame({
    "patient_id": [
        f"P{i:04d}" for i in range(1, n + 1)
    ],
    "encounter_id": [
        f"E{i:04d}" for i in range(1, n + 1)
    ],
    "age": np.random.randint(18, 90, n),
    "department": np.random.choice(departments, n),
    "diagnosis": np.random.choice(diagnoses, n),
    "treatment_cost": np.random.uniform(500, 15000, n).round(2),
    "length_of_stay": np.random.randint(1, 15, n),
    "insurance_provider": np.random.choice(insurance, n),
    "discharge_status": np.random.choice(
        ["Recovered", "Under Observation", "Transferred"],
        n
    )
})

# Introduce a few data-quality issues for practice
data.loc[5, "age"] = np.nan
data.loc[12, "treatment_cost"] = np.nan
data.loc[20, "department"] = np.nan

# Save raw dataset
output_path = Path("data/raw/hospital_encounters.csv")
output_path.parent.mkdir(parents=True, exist_ok=True)

data.to_csv(output_path, index=False)

print("Hospital dataset generated successfully!")
print("Dataset shape:", data.shape)
print("Saved to:", output_path)
print(data.head())
