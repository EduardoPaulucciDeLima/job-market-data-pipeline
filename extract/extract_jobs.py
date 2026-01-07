import requests
import json
from datetime import datetime

API_URL = "https://remotive.com/api/remote-jobs"

def extract_jobs():
    response = requests.get(API_URL)
    response.raise_for_status()

    data = response.json()
    jobs = data.get("jobs", [])

    filename = f"raw_jobs_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"

    with open(filename, "w", encoding="utf-8") as f:
        json.dump(jobs, f, ensure_ascii=False, indent=2)

    print(f"{len(jobs)} jobs extracted and saved to {filename}")

if __name__ == "__main__":
    extract_jobs()
