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

# Count by category
counts = {}
for row in rows:
    name = row["category"]
    counts[name] = counts.get(name, 0) + 1
print("By category:", counts)

# Average days to close a ticket
total_days = 0
for row in rows:
    total_days = total_days + int(row["resolution_days"])
print("Average days:", total_days / len(rows))
