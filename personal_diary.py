import datetime
import json
import os

FILE_NAME = "events.json"

# Sample events (you can edit this list directly)
events = [
    {"title": "Mom's Birthday", "date": "2025-08-08"},
    {"title": "Anniversary", "date": "2025-08-20"},
    {"title": "Friend's Wedding", "date": "2025-08-25"}
]

# Save events to file if not exists
if not os.path.exists(FILE_NAME):
    with open(FILE_NAME, "w") as f:
        json.dump(events, f, indent=4)

# Load events
with open(FILE_NAME, "r") as f:
    events = json.load(f)

# Get today's date
today = datetime.date.today().strftime("%Y-%m-%d")

# Check for matches
special_today = [e for e in events if e["date"] == today]

if special_today:
    print("🎉 Special events today!")
    for e in special_today:
        print(f"- {e['title']} (Today!)")
else:
    print("No special events today.")
