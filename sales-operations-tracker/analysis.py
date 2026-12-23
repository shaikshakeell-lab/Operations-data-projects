import csv
from collections import Counter
from pathlib import Path

rows = list(csv.DictReader(open(Path(__file__).with_name("data.csv"), encoding="utf-8")))
print("Total rows:", len(rows))
for field in ['stage', 'country', 'source']:
    print("\nBy", field)
    for name, count in Counter(r[field] for r in rows).most_common():
        print(f"  {name}: {count}")

print("\nTotal pipeline EUR:", sum(int(r["value_eur"]) for r in rows))
