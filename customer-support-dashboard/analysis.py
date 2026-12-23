import csv
from collections import Counter
from pathlib import Path

rows = list(csv.DictReader(open(Path(__file__).with_name("data.csv"), encoding="utf-8")))
print("Total rows:", len(rows))
for field in ['status', 'category', 'priority']:
    print("\nBy", field)
    for name, count in Counter(r[field] for r in rows).most_common():
        print(f"  {name}: {count}")

days=[int(r["resolution_days"]) for r in rows]
print("\nAverage resolution days:", round(sum(days)/len(days),1))
