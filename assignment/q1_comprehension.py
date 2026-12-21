
prices = [80, 150, 220, 95, 400]
marks = [45, 82, 67, 91, 38]
names = [" ram", "SITA ", "hari", ""]
words = ["momo", "tea", "momo", "chiya", "tea"]
emails = ["Sita@Gmail.com", "", "ram@ktm.np", "bad-email"]

# 1. Prices above Rs 100 with 13% VAT
vat_prices = [round(p * 1.13, 2) for p in prices if p > 100]
print("VAT prices:", vat_prices)

# 2. Pass or Fail for every mark
results = ["Pass" if m >= 40 else "Fail" for m in marks]
print("Results:", results)

# 3. Clean names and remove blanks
clean_names = [n.strip().title() for n in names if n.strip()]
print("Clean names:", clean_names)

# 4. Dictionary of names and their lengths
name_lengths = {n: len(n) for n in clean_names}
print("Name lengths:", name_lengths)

# 5. Unique words and check marks
unique_words = set(words)
print("Unique words:", unique_words)

all_above_35 = all(m >= 35 for m in marks)
print("All marks at least 35:", all_above_35)

# Bonus: Valid-looking emails, lowercase, longest first
valid_emails = sorted(
    [e.lower() for e in emails if "@" in e],
    key=len,
    reverse=True
)
print("Valid emails:", valid_emails)
