# Problem 2 - Batting Average

def batting_average(hits, at_bats):
    if at_bats == 0:
        return 0

    return hits / at_bats


count = 0

while True:
    signal = input("Enter Y to continue or N to stop: ")

    if signal.upper() == "N":
        break

    last_name = input("Enter player's last name: ")
    hits = int(input("Enter hits: "))
    at_bats = int(input("Enter at bats: "))

    average = batting_average(hits, at_bats)

    print("Player:", last_name)
    print("Batting Average:", round(average, 3))

    count += 1

print("Number of players entered:", count)