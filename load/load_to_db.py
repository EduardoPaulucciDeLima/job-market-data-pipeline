import pandas as pd
from sqlalchemy import create_engine

DB_USER = "postgres"
DB_PASSWORD = "postgres"
DB_HOST = "localhost"
DB_PORT = "5432"
DB_NAME = "jobs_db"

def load_data(csv_file):
    engine = create_engine(
        f"postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
    )

    df = pd.read_csv(csv_file)

    df.rename(
        columns={
            "id": "job_id",
            "company_name": "company",
            "candidate_required_location": "location",
        },
        inplace=True,
    )

    df.to_sql("jobs", engine, if_exists="append", index=False)

    print("Data successfully loaded into PostgreSQL")

if __name__ == "__main__":
    load_data("jobs_clean.csv")
