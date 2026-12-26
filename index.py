import csv
import sqlite3
import xml.etree.ElementTree as ET
from email.utils import parsedate_to_datetime

import requests

URL = "https://weworkremotely.com/remote-jobs.rss"

# 1. Download the RSS feed
response = requests.get(URL, headers={"User-Agent": "learning-project"}, timeout=15)
print("Status:", response.status_code)
response.raise_for_status()

# 2. Extract the jobs
root = ET.fromstring(response.content)
jobs = []

for item in root.iter("item"):
    full_title = item.findtext("title", "")
    company, separator, title = full_title.partition(": ")
    if not separator:
        company, title = "", full_title

    # Convert the date to YYYY-MM-DD
    date = item.findtext("pubDate", "")
    if date:
        date = parsedate_to_datetime(date).strftime("%Y-%m-%d")

    jobs.append({
        "company": company,
        "title": title,
        "category": item.findtext("category", ""),
        "region": item.findtext("region", ""),
        "date": date,
        "link": item.findtext("link", ""),
        "source": "We Work Remotely",
    })

if not jobs:
    raise SystemExit("No jobs found.")

# 3. Save to CSV
with open("jobs.csv", "w", newline="", encoding="utf-8-sig") as file:
    writer = csv.DictWriter(file, fieldnames=jobs[0].keys())
    writer.writeheader()
    writer.writerows(jobs)

# 4. Save to SQLite and count new jobs
database = sqlite3.connect("jobs.db")
database.execute("""
    CREATE TABLE IF NOT EXISTS jobs (
        link TEXT PRIMARY KEY,
        company TEXT,
        title TEXT,
        category TEXT,
        date TEXT
    )
""")

new_count = 0
for job in jobs:
    result = database.execute(
        "INSERT OR IGNORE INTO jobs VALUES (?, ?, ?, ?, ?)",
        (job["link"], job["company"], job["title"], job["category"], job["date"]),
    )
    new_count += result.rowcount

database.commit()
database.close()

print(f"Jobs in feed: {len(jobs)}")
print(f"New jobs added: {new_count}")
