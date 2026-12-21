
from pathlib import Path
import csv

# Project root
ROOT = Path(__file__).resolve().parent

data_folder = ROOT / "data"
reports_folder = ROOT / "reports"

reports_folder.mkdir(parents=True, exist_ok=True)

summary = []

# Find every CSV file
for path in data_folder.glob("*.csv"):

    with open(path, "r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)

        rows = []
        total_revenue = 0

        for row in reader:
            try:
                qty = int(row["qty"])
                price = float(row["price"])

                total_revenue += qty * price
                rows.append(row)

            except (ValueError, TypeError, KeyError):
                print("Invalid row:", row)

        summary.append({
            "file": path.name,
            "rows": len(rows),
            "total_revenue": round(total_revenue, 2)
        })

# Write summary CSV
output_path = reports_folder / "summary.csv"

with open(output_path, "w", encoding="utf-8", newline="") as file:
    fieldnames = ["file", "rows", "total_revenue"]

    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(summary)

print("Folder report created successfully!")

for item in summary:
    print(item)
