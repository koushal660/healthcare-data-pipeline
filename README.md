# Healthcare Data Pipeline

## Project Overview

A Python-based ETL pipeline that simulates healthcare encounter data ingestion, data quality validation, transformation, and database loading.

The project uses synthetic hospital encounter records to demonstrate core Data Engineering concepts, including data cleaning, SQL validation, source-to-target reconciliation, pipeline orchestration, and logging.

## Architecture

```text
Synthetic Healthcare Data
          |
          v
     Data Ingestion
          |
          v
     Data Inspection
          |
          v
      Data Cleaning
       /        \
      v          v
  Valid Data   Rejected Data
      |
      v
  SQLite Database
      |
      v
  SQL Validation
      |
      v
 Reconciliation Report
```

## Technology Stack

- Python
- Pandas
- NumPy
- SQLite
- SQL
- Git

## Project Structure

```text
healthcare-data-pipeline/
├── data/
│   ├── raw/
│   ├── processed/
│   └── rejected/
├── src/
│   ├── generate_data.py
│   ├── inspect_data.py
│   ├── clean_data.py
│   ├── load_to_database.py
│   ├── validate_database.py
│   └── run_pipeline.py
├── sql/
├── tests/
├── logs/
├── docs/
├── .gitignore
└── README.md
```

## Pipeline Workflow

1. Generate 500 synthetic healthcare encounter records.
2. Inspect the dataset for missing values and data quality issues.
3. Clean records and separate invalid records into a rejected dataset.
4. Load validated records into an SQLite database.
5. Execute SQL checks to identify duplicate encounter IDs and missing required fields.
6. Perform source-to-target reconciliation.
7. Record pipeline execution details using Python logging.

## Data Quality Results

| Metric | Result |
|---|---:|
| Source records | 500 |
| Valid records | 497 |
| Rejected records | 3 |
| Duplicate encounter IDs | 0 |
| Missing required fields in database | 0 |
| Reconciliation | Passed |

**Reconciliation:** 500 = 497 + 3

## How to Run

Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd healthcare-data-pipeline
```

Create and activate a virtual environment:

```bash
python3 -m venv venv
source venv/bin/activate
```

Install dependencies:

```bash
pip install pandas numpy
```

Run the complete pipeline:

```bash
python src/run_pipeline.py
```

Run tests:

```bash
python -m unittest discover -s tests -v
```

## Key Data Engineering Concepts Demonstrated

- ETL pipeline development
- Data ingestion and transformation
- Data quality checks
- Handling rejected records
- SQL-based validation
- Source-to-target reconciliation
- Pipeline orchestration
- Logging and error handling
- Automated testing

## Disclaimer

This project uses entirely synthetic healthcare data. It does not contain real patient information and is intended for educational and portfolio demonstration purposes.
