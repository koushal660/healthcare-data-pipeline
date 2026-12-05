SELECT COUNT(*) AS total_records
FROM hospital_encounters;

SELECT COUNT(*) AS duplicate_encounters
FROM (
    SELECT encounter_id
    FROM hospital_encounters
    GROUP BY encounter_id
    HAVING COUNT(*) > 1
);

SELECT COUNT(*) AS missing_required_fields
FROM hospital_encounters
WHERE patient_id IS NULL
   OR encounter_id IS NULL
   OR age IS NULL
   OR department IS NULL
   OR diagnosis IS NULL
   OR treatment_cost IS NULL;