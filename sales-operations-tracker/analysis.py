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

# Count by country
counts = {}
for row in rows:
    name = row["country"]
    counts[name] = counts.get(name, 0) + 1
print("By country:", counts)

# Total value of all leads
total_value = 0
for row in rows:
    total_value = total_value + int(row["value_eur"])
print("Total value EUR:", total_value)
