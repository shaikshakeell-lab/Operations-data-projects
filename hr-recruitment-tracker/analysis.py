# This file reads data.csv and counts rows.
import csv
import os

# Find data.csv in the same folder as this file
folder = os.path.dirname(__file__)
file = open(os.path.join(folder, "data.csv"))

rows = list(csv.DictReader(file))
print("Total rows:", len(rows))

# Count by stage
counts = {}
for row in rows:
    name = row["stage"]
    counts[name] = counts.get(name, 0) + 1
print("By stage:", counts)

# Count by source
counts = {}
for row in rows:
    name = row["source"]
    counts[name] = counts.get(name, 0) + 1
print("By source:", counts)
