# EV vs Gas — Postgres ETL + Analysis

This project generates a dataset, loads it into **PostgreSQL**, and includes SQL queries plus a Tableau workbook for analysis of EV vs Gas key features.

## Contents
- `generate_data.py` — generates `generated_data.csv`
- `schema.sql` — table definitions
- `load.py` — loads CSV into Postgres (reads connection details from env vars)
- `phase2_queries.sql` — analysis queries
- `Bonus_task.twbx` — Tableau workbook
- `Phase2report.pdf` — report
- `video1354710205.mp4` — demo video

## Setup
1. Create a virtualenv (optional) and install deps:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   ```

2. Configure Postgres connection:
   ```bash
   cp .env.example .env
   # edit .env with your values
   ```
   Export variables:
   ```bash
   export $(grep -v '^#' .env | xargs)
   ```

3. Generate data:
   ```bash
   python generate_data.py
   ```

4. Create tables + load data:
   ```bash
   python load.py
   ```

## Notes
- If you prefer keeping large CSVs out of GitHub, uncomment the `*.csv` line in `.gitignore`.
