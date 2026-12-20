"""
Portfolio management and investment calculations.
"""

import csv
from datetime import datetime
from decimal import Decimal, InvalidOperation
from pathlib import Path

from stocks import STOCKS


class Portfolio:
    """Manage stock holdings and investment calculations."""

    def __init__(self):
        self.holdings = {}

    def add_stock(self, symbol, quantity):
        """Add stock quantity to the portfolio."""

        symbol = symbol.upper()

        if symbol not in STOCKS:
            raise ValueError("Stock symbol not found.")

        if not isinstance(quantity, int) or quantity <= 0:
            raise ValueError("Quantity must be a positive integer.")

        self.holdings[symbol] = (
            self.holdings.get(symbol, 0) + quantity
        )

    def calculate_stock_value(self, symbol):
        """Calculate investment value for one stock."""

        price = STOCKS[symbol]["price"]
        quantity = self.holdings[symbol]

        return price * quantity

    def calculate_total_investment(self):
        """Calculate total portfolio investment."""

        total = Decimal("0.00")

        for symbol in self.holdings:
            total += self.calculate_stock_value(symbol)

        return total

    def display_portfolio(self):
        """Display portfolio summary."""

        if not self.holdings:
            print("\nYour portfolio is empty.")
            return

        print("\n========== PORTFOLIO SUMMARY ==========")
        print(
            f"{'Symbol':<10}"
            f"{'Quantity':>10}"
            f"{'Price ($)':>15}"
            f"{'Value ($)':>15}"
        )
        print("-" * 50)

        for symbol, quantity in self.holdings.items():

            price = STOCKS[symbol]["price"]
            value = self.calculate_stock_value(symbol)

            print(
                f"{symbol:<10}"
                f"{quantity:>10}"
                f"{price:>15.2f}"
                f"{value:>15.2f}"
            )

        print("-" * 50)

        print(
            f"{'TOTAL INVESTMENT':<35}"
            f"{self.calculate_total_investment():>15.2f}"
        )

    def export_csv(self, output_directory="reports"):
        """Export portfolio details to a CSV file."""

        if not self.holdings:
            raise ValueError("Cannot export an empty portfolio.")

        output_path = Path(output_directory)
        output_path.mkdir(parents=True, exist_ok=True)

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

        file_path = output_path / f"portfolio_{timestamp}.csv"

        with file_path.open(
            mode="w",
            newline="",
            encoding="utf-8"
        ) as file:

            writer = csv.writer(file)

            writer.writerow([
                "Stock Symbol",
                "Company Name",
                "Quantity",
                "Price (USD)",
                "Investment Value (USD)"
            ])

            for symbol, quantity in self.holdings.items():

                price = STOCKS[symbol]["price"]
                value = self.calculate_stock_value(symbol)

                writer.writerow([
                    symbol,
                    STOCKS[symbol]["name"],
                    quantity,
                    f"{price:.2f}",
                    f"{value:.2f}"
                ])

            writer.writerow([])
            writer.writerow([
                "TOTAL INVESTMENT",
                "",
                "",
                "",
                f"{self.calculate_total_investment():.2f}"
            ])

        return file_path