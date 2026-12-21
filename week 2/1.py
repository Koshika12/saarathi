sales = [3600, 4200, 2800, 5100]
big = []
for s in sales:
    if s > 3500:
        big.append(s * 1.13)
print(len(big), round(big[0]))