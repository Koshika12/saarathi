square=[n *n for n in range (1,11)]

name=["ram","","sita"]
upper = [n.upper()for n in name if n]

price =[300,400,500,650,900]
discounted=[p*0.10 for p in price if p > 500]

items =["tea","momo","lassi"]
length = {i:len(i) for i in items}

print(square)
print(upper)
print(discounted)
print(length)