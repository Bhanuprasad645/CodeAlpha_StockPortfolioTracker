#stockportfolio Tracker
stocks = {
    "AAPL": 180,
    "TSLA": 250,
    "MSFT": 400,
    "GOOGL": 170,
    "AMZN": 200
}

portfolio = {}
total = 0

print("====== Stock Portfolio Tracker ======")
print("\nAvailable Stocks:")

for stock, price in stocks.items():
    print(f"{stock} : ${price}")

while True:
    stock_name = input("\nEnter Stock Name: ").upper()

    if stock_name not in stocks:
        print("Stock not available!")
        continue

    quantity = int(input("Enter Quantity: "))

    investment = stocks[stock_name] * quantity
    total += investment

    portfolio[stock_name] = portfolio.get(stock_name, 0) + quantity

    print(f"Added! Investment = ${investment}")

    choice = input("Do you want to add another stock? (yes/no): ").lower()

    if choice == "no":
        break

print("\n====== Your Portfolio ======")

for stock, quantity in portfolio.items():
    investment = stocks[stock] * quantity
    print(f"{stock} value {quantity} = ${investment}")

print(f"\nTotal Investment Value = ${total}")

file = open("portfolio.txt", "w")

file.write("Stock Portfolio Tracker\n")
file.write("-------------------------\n")

for stock, quantity in portfolio.items():
    investment = stocks[stock] * quantity
    file.write(f"{stock} value {quantity} = ${investment}\n")

file.write(f"\nTotal Investment Value = ${total}")

file.close()

print("\nPortfolio saved successfully in portfolio.txt")