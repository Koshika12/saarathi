
orders = ["tea", "momo", "tea", "coffee", "momo", "tea"]

prices = {"tea": 30, "momo": 180, "coffee": 90}

count = {}

for item in orders:
    count[item] = count.get(item, 0) + 1

revenue = {}

for item in count:
    revenue[item] = count[item] * prices[item]

total = sum(revenue.values())

print("Item counts:", count)
print("Revenue:", revenue)
print("Total revenue:", total)

print("Most sold item:", max(count, key=count.get))
print("Highest earning item:", max(revenue, key=revenue.get))
