import pandas as pd
import json
import sys

def transform_jobs(input_file, output_file="jobs_clean.csv"):
    with open(input_file, encoding="utf-8") as f:
        data = json.load(f)

    df = pd.DataFrame(data)

    df = df[
        [
            "id",
            "title",
            "company_name",
            "candidate_required_location",
            "job_type",
            "publication_date",
            "tags"
        ]
    ]

    df.drop_duplicates(subset="id", inplace=True)

    df["publication_date"] = pd.to_datetime(df["publication_date"])
    df["is_remote"] = df["candidate_required_location"].str.contains(
        "Remote", case=False, na=False
    )

    df["main_technology"] = df["tags"].apply(
        lambda x: x[0] if isinstance(x, list) and len(x) > 0 else "Unknown"
    )

    df.to_csv(output_file, index=False)
    print(f"Transformed data saved to {output_file}")

if __name__ == "__main__":
    input_file = sys.argv[1]
    transform_jobs(input_file)
