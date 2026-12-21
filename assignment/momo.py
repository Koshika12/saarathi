
momo_plates = 180
no_of_plates = 4

subtotal = momo_plates * no_of_plates

if subtotal >= 700:
    discount = subtotal * 0.1
    price_after_discount = subtotal - discount
    vat = price_after_discount * 0.13
    final_price = price_after_discount + vat

    print(f"Final bill including VAT is Rs {final_price:.2f}.")

else:
    vat = subtotal * 0.13
    final_price = subtotal + vat

    print(f"No discount applied. Final bill is Rs {final_price:.2f}.")
