# Problem 4 - Automobile Pricing

def compute_price(msrp, make, model, electric):

    if electric.upper() == "Y":
        discount = 0.30
    elif make.lower() == "honda" and model.lower() == "accord":
        discount = 0.10
    elif make.lower() == "toyota" and model.lower() == "rav4":
        discount = 0.15
    else:
        discount = 0.05

    discount_amount = msrp * discount
    new_price = msrp - discount_amount

    tax = new_price * 0.07

    final_price = new_price + tax

    return final_price


total_msrp = 0
total_sales = 0

while True:
    signal = input("Do you want to continue? (Yes or No): ")

    if signal.lower() == "no":
        break

    make = input("Enter make: ")
    model = input("Enter model: ")
    electric = input("Electric vehicle? (Y/N): ")
    msrp = float(input("Enter MSRP: "))

    sale_price = compute_price(msrp, make, model, electric)

    print("Make:", make)
    print("Model:", model)
    print("Final Price:", round(sale_price, 2))

    total_msrp += msrp
    total_sales += sale_price

print("Total MSRP:", round(total_msrp, 2))
print("Total Sales Price:", round(total_sales, 2))