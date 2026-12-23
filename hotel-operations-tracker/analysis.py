import csv
from collections import Counter
from pathlib import Path

rows = list(csv.DictReader(open(Path(__file__).with_name("data.csv"), encoding="utf-8")))
print("Total rows:", len(rows))

for field in ["status", "department", "request_type", "room_type"]:
    print("\nBy", field)
    for name, count in Counter(r[field] for r in rows).most_common():
        print(f"  {name}: {count}")

nights = [int(r["nights"]) for r in rows]
print("\nTotal nights:", sum(nights))
print("Average nights:", round(sum(nights) / len(nights), 1))
