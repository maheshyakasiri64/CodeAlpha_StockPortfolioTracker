import csv


STOCK_PRICES = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "AMZN": 185,
    "MSFT": 420,
}


def show_available_stocks():
    print("Available stocks:")
    for stock, price in STOCK_PRICES.items():
        print(f"{stock}: ${price}")
    print()


def get_quantity(stock_name):
    while True:
        quantity_input = input(f"Enter quantity for {stock_name}: ").strip()

        if quantity_input.isdigit() and int(quantity_input) > 0:
            return int(quantity_input)

        print("Please enter a valid positive number.")


def add_stock_to_portfolio(portfolio):
    stock_name = input("Enter stock symbol: ").upper().strip()

    if stock_name not in STOCK_PRICES:
        print("Stock not found. Please choose from the available stocks.\n")
        return

    quantity = get_quantity(stock_name)
    price = STOCK_PRICES[stock_name]
    total_value = quantity * price

    portfolio.append({
        "stock": stock_name,
        "quantity": quantity,
        "price": price,
        "total": total_value,
    })

    print(f"{stock_name} added successfully.\n")


def display_portfolio(portfolio):
    if not portfolio:
        print("No stocks added to the portfolio.")
        return 0

    print("\nStock Portfolio Summary")
    print("-" * 50)
    print(f"{'Stock':<10}{'Quantity':<12}{'Price':<10}{'Total'}")
    print("-" * 50)

    total_investment = 0

    for item in portfolio:
        print(
            f"{item['stock']:<10}"
            f"{item['quantity']:<12}"
            f"${item['price']:<9}"
            f"${item['total']}"
        )
        total_investment += item["total"]

    print("-" * 50)
    print(f"Total Investment Value: ${total_investment}\n")

    return total_investment


def save_to_csv(portfolio, total_investment):
    file_name = "portfolio_report.csv"

    with open(file_name, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Stock", "Quantity", "Price", "Total"])

        for item in portfolio:
            writer.writerow([
                item["stock"],
                item["quantity"],
                item["price"],
                item["total"],
            ])

        writer.writerow([])
        writer.writerow(["Total Investment", "", "", total_investment])

    print(f"Portfolio report saved as {file_name}")


def run_stock_tracker():
    portfolio = []

    print("Welcome to the Stock Portfolio Tracker!\n")
    show_available_stocks()

    while True:
        add_stock_to_portfolio(portfolio)

        choice = input("Do you want to add another stock? (yes/no): ").lower().strip()
        if choice != "yes":
            break

    total_investment = display_portfolio(portfolio)

    if portfolio:
        save_choice = input("Do you want to save the report as CSV? (yes/no): ")
        if save_choice.lower().strip() == "yes":
            save_to_csv(portfolio, total_investment)


if __name__ == "__main__":
    run_stock_tracker()
