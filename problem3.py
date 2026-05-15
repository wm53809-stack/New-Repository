# Problem 3 - Sales Forecast

def compute_forecast(month, sales):

    month = month.lower()

    if month in ["jan", "feb", "mar"]:
        percent = 0.10
    elif month in ["apr", "may", "jun"]:
        percent = 0.15
    elif month in ["jul", "aug", "sep"]:
        percent = 0.20
    else:
        percent = 0.25

    forecast_sales = sales * (1 + percent)

    return forecast_sales


while True:
    signal = input("Do you want to continue? (Yes or No): ")

    if signal.lower() == "no":
        break

    last_name = input("Enter last name: ")
    month = input("Enter month: ")
    sales = float(input("Enter sales amount: "))

    next_month_sales = compute_forecast(month, sales)

    print("Last Name:", last_name)
    print("Forecast Sales:", round(next_month_sales, 2))