# Job Market Data Pipeline

This project implements an ETL pipeline that collects job market data from a public API,
processes and cleans the data using Python, and loads it into a PostgreSQL database for analysis.

## Tech Stack
- Python
- Pandas
- PostgreSQL
- SQLAlchemy

## Pipeline Steps
1. Extract data from public job API
2. Transform and clean the data
3. Load data into PostgreSQL
4. Analyze data using SQL

## How to Run
```bash
python extract/extract_jobs.py
python transform/transform_jobs.py raw_jobs_YYYYMMDD_HHMMSS.json
python load/load_to_db.py
