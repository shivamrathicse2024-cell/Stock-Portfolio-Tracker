import csv

stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 420,
    "AMZN": 190,
    "META": 500
}

portfolio = {}


def add_stock():
    stock = input("Enter Stock Symbol: ").upper()

    if stock not in stock_prices:
        print("Stock not available!")
        return

    try:
        qty = int(input("Enter Quantity: "))

        if qty <= 0:
            print("Quantity must be greater than 0")
            return

    except ValueError:
        print("Invalid Quantity")
        return

    if stock in portfolio:
        portfolio[stock] += qty
    else:
        portfolio[stock] = qty

    print("Stock Added Successfully!")


def view_portfolio():

    if not portfolio:
        print("Portfolio is Empty")
        return

    total = 0

    print("\n----- PORTFOLIO -----")

    for stock, qty in portfolio.items():

        price = stock_prices[stock]
        investment = price * qty

        total += investment

        print(
            f"{stock} | Qty: {qty} | "
            f"Price: ${price} | "
            f"Value: ${investment}"
        )

    print(f"\nTotal Investment: ${total}")


def save_txt():

    total = 0

    with open("portfolio_report.txt", "w") as file:

        file.write("STOCK PORTFOLIO REPORT\n\n")

        for stock, qty in portfolio.items():

            price = stock_prices[stock]
            investment = price * qty

            total += investment

            file.write(
                f"{stock} | Qty: {qty} | "
                f"Price: ${price} | "
                f"Value: ${investment}\n"
            )

        file.write(f"\nTotal Investment = ${total}")

    print("TXT Report Saved")


def save_csv():

    with open(
        "portfolio_report.csv",
        "w",
        newline=""
    ) as file:

        writer = csv.writer(file)

        writer.writerow(
            ["Stock", "Quantity", "Price", "Investment"]
        )

        for stock, qty in portfolio.items():

            writer.writerow([
                stock,
                qty,
                stock_prices[stock],
                qty * stock_prices[stock]
            ])

    print("CSV Report Saved")


while True:

    print("\n===== STOCK PORTFOLIO TRACKER =====")
    print("1. Add Stock")
    print("2. View Portfolio")
    print("3. Save TXT Report")
    print("4. Save CSV Report")
    print("5. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        add_stock()

    elif choice == "2":
        view_portfolio()

    elif choice == "3":
        save_txt()

    elif choice == "4":
        save_csv()

    elif choice == "5":
        print("Thank You!")
        break

    else:
        print("Invalid Choice")
