# This file reads data.csv and counts rows.
import csv
import os

# Find data.csv in the same folder as this file
folder = os.path.dirname(__file__)
file = open(os.path.join(folder, "data.csv"))

rows = list(csv.DictReader(file))
print("Total rows:", len(rows))

# Count by status
counts = {}
for row in rows:
    name = row["status"]
    counts[name] = counts.get(name, 0) + 1
print("By status:", counts)

# Count by department
counts = {}
for row in rows:
    name = row["department"]
    counts[name] = counts.get(name, 0) + 1
print("By department:", counts)
