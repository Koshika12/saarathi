
from helpers import clean_amount, add_vat, format_lakh

amount = clean_amount("500")

print("Amount:", amount)
print("With VAT:", add_vat(amount))
print("Indian format:", format_lakh(1234568))
