
import csv
from pathlib import Path


def load_sales(path):

    path = Path(path)

    if not path.exists():
        raise FileNotFoundError(
            f"File not found: {path}"
        )

    clean_rows = []
    skipped_count = 0

    with open(path, "r", encoding="utf-8", newline="") as file:

        reader = csv.DictReader(file)

        if not reader.fieldnames:
            raise ValueError("The file is empty.")

        required = ["item", "qty", "price"]

        for column in required:
            if column not in reader.fieldnames:
                raise ValueError(
                    f"Missing required column: {column}"
                )

        if not any(reader):
            raise ValueError("The file has no data rows.")

        # Reopen file to read all rows
        file.seek(0)
        reader = csv.DictReader(file)

        for row_number, row in enumerate(reader, start=2):
            try:
                qty = int(row["qty"])
                price = float(row["price"])

                clean_rows.append({
                    "item": row["item"],
                    "qty": qty,
                    "price": price
                })

            except (ValueError, TypeError):
                skipped_count += 1
                column_value = row.get("qty", "")
                print(
                    f"Row {row_number}: qty "
                    f"'{column_value}' is not a number"
                )

    return clean_rows, skipped_count


# Test program
try:
    rows, skipped = load_sales("data/jan.csv")

    print("Clean rows:", rows)
    print("Skipped rows:", skipped)

except (FileNotFoundError, ValueError) as error:
    print("Error:", error)
