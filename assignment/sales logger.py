
days = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"]
sales = [2500, 3800, 4500, 3200, 5600, 6100, 4000]


def save_day(day, amount, path="week.txt"):
    with open(path, "a", encoding="utf-8") as f:
        f.write(f"{day},{amount}\n")


def load_week(path="week.txt"):
    with open(path, encoding="utf-8") as f:
        return [(d, int(a)) for d, a in
                (line.strip().split(",") for line in f if line.strip())]


for d, s in zip(days, sales):
    save_day(d, s)

week = load_week()

print(max(week, key=lambda p: p[1]), sum(a for _, a in week))
