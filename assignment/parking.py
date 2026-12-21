def parking_fee(hours):
    if hours == 1:
        fee = 30
    else:
        fee = 30 + (hours - 1) * 20

    if fee > 150:
        fee = 150

    return fee


# Testing using assert statements
assert parking_fee(1) == 30
assert parking_fee(2) == 50
assert parking_fee(3) == 70
assert parking_fee(8) == 150

print("All tests passed!")
