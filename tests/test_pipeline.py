
import unittest
import pandas as pd
from pathlib import Path


class TestHealthcarePipeline(unittest.TestCase):

    def setUp(self):
        self.raw_path = Path("data/raw/hospital_encounters.csv")
        self.clean_path = Path("data/processed/clean_hospital_data.csv")
        self.rejected_path = Path("data/rejected/rejected_hospital_data.csv")

    def test_output_files_exist(self):
        self.assertTrue(self.raw_path.exists())
        self.assertTrue(self.clean_path.exists())
        self.assertTrue(self.rejected_path.exists())

    def test_record_counts(self):
        raw = pd.read_csv(self.raw_path)
        clean = pd.read_csv(self.clean_path)
        rejected = pd.read_csv(self.rejected_path)

        self.assertEqual(len(raw), 500)
        self.assertEqual(len(clean) + len(rejected), len(raw))

    def test_clean_data_has_no_missing_values(self):
        clean = pd.read_csv(self.clean_path)

        self.assertEqual(clean.isnull().sum().sum(), 0)

    def test_rejected_data_has_reasons(self):
        rejected = pd.read_csv(self.rejected_path)

        self.assertIn("rejection_reason", rejected.columns)
        self.assertTrue(rejected["rejection_reason"].notnull().all())

    def test_encounter_ids_are_unique(self):
        clean = pd.read_csv(self.clean_path)

        self.assertFalse(clean["encounter_id"].duplicated().any())


if __name__ == "__main__":
    unittest.main()
