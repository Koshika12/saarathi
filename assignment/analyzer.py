
import csv
import sys


def load_sales(path):
    rows = []
    skipped_count = 0

    required = ["date", "branch", "item", "qty", "price"]

    with open(path, "r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)

        for column in required:
            if column not in (reader.fieldnames or []):
                raise ValueError(
                    f"Missing required column: {column}"
                )

        for row in reader:
            try:
                clean_row = {
                    "date": row["date"],
                    "branch": row["branch"],
                    "item": row["item"],
                    "qty": float(row["qty"]),
                    "price": float(row["price"])
                }

                rows.append(clean_row)

            except (ValueError, TypeError):
                skipped_count += 1
                print("Skipping invalid row:", row)

    return rows, skipped_count


def total_revenue(rows):
    return sum(
        row["qty"] * row["price"] for row in rows
    )


def revenue_by_branch(rows):
    revenue = {}

    for row in rows:
        branch = row["branch"]
        amount = row["qty"] * row["price"]

        revenue[branch] = revenue.get(branch, 0) + amount

    return revenue


def top_items(rows, n=3):
    revenue = {}

    for row in rows:
        item = row["item"]
        amount = row["qty"] * row["price"]

        revenue[item] = revenue.get(item, 0) + amount

    return sorted(
        revenue.items(),
        key=lambda x: x[1],
        reverse=True
    )[:n]


def main():

    if len(sys.argv) < 2:
        print("Usage: python analyzer.py sales.csv")
        return

    try:
        rows, skipped = load_sales(sys.argv[1])

        total = total_revenue(rows)
        branches = revenue_by_branch(rows)
        items = top_items(rows)

        print("Total revenue: Rs.", total)

        print("Revenue by branch:")
        for branch, amount in branches.items():
            print(branch, ":", amount)

        print("Top 3 items:")
        for item, amount in items:
            print(item, ":", amount)

        print("Skipped rows:", skipped)

        # Reconciliation
        branch_total = sum(branches.values())

        print("Branch total:", branch_total)
        print("Grand total:", total)
        print("Reconciled:", branch_total == total)

    except FileNotFoundError:
        print("CSV file not found:", sys.argv[1])

    except ValueError as error:
        print("Invalid CSV:", error)


if __name__ == "__main__":
    main()
