sales =[2500, 4800,5200,3100,6900,2900,4400]
total =0
count=0
best_day=0
highest_sale = sales[0]

for i in range(len(sales)):
    total +=sales[i]

    if sales[i]> 4000 :
        count +=1
    if sales[i]> highest_sale:
        highest_sale=sales[i]
        best_day=i+1
average = total/len(sales)
print("Total sales for the week is Rs", total)
print("Number of days with sales above Rs 4,000:", count)
print("Best day of the week was day", best_day, "with sales of Rs", highest_sale)
print("Average daily sales for the week is Rs", average)