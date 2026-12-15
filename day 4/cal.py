#plate,price,customer name,vat 13% on the subtotal plus service charge,receipt
vat=0.13
service_charge=.10
price= 100
plate= int(input("plates:"))
customer= input("customer name:")
subtotal=plate*price
total=subtotal+(subtotal*vat)+subtotal*service_charge
print("-------------------Receipt-------------------")
print(f"Customer: {customer}")
print(f"Subtotal: Rs {subtotal:,.2f}")
print(f"VAT (13%): Rs {subtotal * vat:,.2f}")
print(f"Service Charge (10%): Rs {subtotal * service_charge:,.2f}")
print(f"Total: Rs {total:,.2f}")
print("---------------------------------------------")