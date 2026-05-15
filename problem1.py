# Problem 1 - Quantity and Price Function

def compute_total(qty, price):
    total = qty * price

    # 10% discount if over 10,000
    if total > 10000:
        total = total * 0.90

    return total


grand_total = 0

while True:
    signal = input("Enter Y to continue or N to stop: ")

    if signal.upper() == "N":
        break

    qty = float(input("Enter quantity: "))
    price = float(input("Enter unit price: "))

    ext_price = compute_total(qty, price)

    print("Quantity:", qty)
    print("Price:", price)
    print("Extended Price:", round(ext_price, 2))

    grand_total += ext_price

print("Total Extended Price:", round(grand_total, 2))