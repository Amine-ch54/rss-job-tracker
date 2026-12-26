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
first_item = root.find(".//item")

for child in first_item:
    # يطبع اسم الوسم + أول 60 حرفاً من محتواه
    print(f"<{child.tag}> : {(child.text or '')[:60]}")