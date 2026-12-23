import csv
from collections import defaultdict
from pathlib import Path

rows = list(csv.DictReader(open(Path(__file__).with_name("data.csv"), encoding="utf-8")))
groups = defaultdict(list)
for row in rows:
    groups[row["dimension"]].append((row["category"], int(row["count"])))

for name, items in groups.items():
    print(name.title())
    for category, count in sorted(items, key=lambda x: -x[1]):
        print(f"  {category}: {count}")
    print("  Total:", sum(c for _, c in items))
