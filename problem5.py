# Problem 5 - Discount Function

def compute_discount(price, discount_rate):

    discount_amount = price * discount_rate
    discounted_price = price - discount_amount

    return discount_amount, discounted_price


qty = float(input("Enter quantity: "))
price = float(input("Enter price: "))
discount_rate = float(input("Enter discount rate (example 0.10): "))

discount_amount, discounted_price = compute_discount(price, discount_rate)

print("Quantity:", qty)
print("Price:", price)
print("Discount Amount:", round(discount_amount, 2))
print("Discounted Price:", round(discounted_price, 2))