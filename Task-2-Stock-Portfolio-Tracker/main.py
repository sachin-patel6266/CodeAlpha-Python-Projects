"""
CodeAlpha - Stock Portfolio Tracker

A command-line application to calculate stock investments
using predefined stock prices.
"""

from decimal import Decimal, InvalidOperation

from stocks import STOCKS, display_stocks
from portfolio import Portfolio


def get_quantity():
    """Get a valid positive integer quantity from the user."""

    while True:
        value = input("Enter quantity: ").strip()

        try:
            quantity = int(value)

            if quantity <= 0:
                print("Quantity must be greater than zero.")
                continue

            return quantity

        except ValueError:
            print("Invalid input! Enter a whole number.")


def get_symbol():
    """Get a valid stock symbol."""

    while True:
        symbol = input("Enter stock symbol: ").strip().upper()

        if not symbol:
            print("Stock symbol cannot be empty.")
            continue

        if symbol not in STOCKS:
            print("Stock not available. Please choose from the list.")
            continue

        return symbol


def add_stock_to_portfolio(portfolio):
    """Add a stock to the user's portfolio."""

    display_stocks()

    symbol = get_symbol()
    quantity = get_quantity()

    portfolio.add_stock(symbol, quantity)

    stock = STOCKS[symbol]
    investment = stock["price"] * quantity

    print("\nStock added successfully!")
    print(f"Company: {stock['name']}")
    print(f"Quantity: {quantity}")
    print(f"Price per share: ${stock['price']:.2f}")
    print(f"Investment value: ${investment:.2f}")


def export_portfolio(portfolio):
    """Save portfolio information to CSV."""

    try:
        file_path = portfolio.export_csv()

        print("\nPortfolio exported successfully!")
        print(f"File location: {file_path}")

    except ValueError as error:
        print(f"\nExport failed: {error}")

    except OSError as error:
        print(f"\nFile error: {error}")


def main():
    """Run the Stock Portfolio Tracker."""

    portfolio = Portfolio()

    while True:

        print("\n======================================")
        print("       STOCK PORTFOLIO TRACKER")
        print("======================================")
        print("1. View Available Stocks")
        print("2. Add Stock to Portfolio")
        print("3. View Portfolio")
        print("4. Calculate Total Investment")
        print("5. Export Portfolio to CSV")
        print("6. Exit")
        print("======================================")

        choice = input("Enter your choice (1-6): ").strip()

        if choice == "1":
            display_stocks()

        elif choice == "2":
            add_stock_to_portfolio(portfolio)

        elif choice == "3":
            portfolio.display_portfolio()

        elif choice == "4":
            total = portfolio.calculate_total_investment()
            print(f"\nTotal Investment: ${total:.2f}")

        elif choice == "5":
            export_portfolio(portfolio)

        elif choice == "6":
            print("\nThank you for using Stock Portfolio Tracker!")
            break

        else:
            print("\nInvalid choice! Please enter a number from 1 to 6.")


if __name__ == "__main__":
    main()