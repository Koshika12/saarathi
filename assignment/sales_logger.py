
import csv
from pathlib import Path

file_path = Path("sales_log.txt")

# Create header only if file does not exist or is empty
if not file_path.exists() or file_path.stat().st_size == 0:
    with open(file_path, "w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["date", "item", "amount"])

# Append sales
sales = [
    ["2026-12-01", "Momo", 300],
    ["2026-12-02", "चिया", 150],
    ["2026-12-03", "मोमो", 450],
    ["2026-12-04", "Tea", 100],
    ["2026-12-05", "Coffee", 200]
]

with open(file_path, "a", encoding="utf-8", newline="") as file:
    writer = csv.writer(file)
    writer.writerows(sales)

# Read file
with open(file_path, "r", encoding="utf-8", newline="") as file:
    reader = csv.DictReader(file)
    rows = list(reader)

amounts = [float(row["amount"]) for row in rows]

total = sum(amounts)
top_three = sorted(rows, key=lambda x: float(x["amount"]), reverse=True)[:3]

print("Number of sales:", len(rows))
print("Total amount: Rs.", total)
print("Top 3 sales:")

for sale in top_three:
    print(sale["item"], "Rs.", sale["amount"])
