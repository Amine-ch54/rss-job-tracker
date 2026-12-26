# Remote Job Tracker (RSS)

A Python script that collects job posts from the official
We Work Remotely RSS feed and tracks new ones.

## Features
- Extracts company, title, category, region, date and link
- Exports the results to CSV
- Stores jobs in SQLite and adds only new ones

## How to run
    pip install requests
    python index.py

## Sample output
![Sample output](Screenshot.png)

## Notes
- The feed may include old posts and may not cover every job on the site.
- Data source: We Work Remotely (https://weworkremotely.com)
