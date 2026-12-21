
def clean_amount(text):
    try:
        return float(text)
    except (ValueError, TypeError):
        return None


def add_vat(amount, rate=0.13):
    return amount * (1 + rate)


def format_lakh(n):
    number = str(int(n))

    if len(number) <= 3:
        return number

    last_three = number[-3:]
    remaining = number[:-3]

    groups = []

    while len(remaining) > 2:
        groups.insert(0, remaining[-2:])
        remaining = remaining[:-2]

    if remaining:
        groups.insert(0, remaining)

    return ",".join(groups + [last_three])


# Self-tests
if __name__ == "__main__":
    assert clean_amount("100") == 100.0
    assert clean_amount("abc") is None
    assert add_vat(100) == 113.0
    assert format_lakh(1234568) == "12,34,568"

    print("All helper tests passed!")
