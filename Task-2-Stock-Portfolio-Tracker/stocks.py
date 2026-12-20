"""
Stock Portfolio Tracker
Predefined stock database.
"""

from decimal import Decimal

STOCKS = {
    "AAPL": {
        "name": "Apple Inc.",
        "price": Decimal("180.00")
    },
    "TSLA": {
        "name": "Tesla Inc.",
        "price": Decimal("250.00")
    },
    "GOOGL": {
        "name": "Alphabet Inc.",
        "price": Decimal("175.00")
    },
    "MSFT": {
        "name": "Microsoft Corporation",
        "price": Decimal("420.00")
    },
    "AMZN": {
        "name": "Amazon.com Inc.",
        "price": Decimal("190.00")
    },
    "NVDA": {
        "name": "NVIDIA Corporation",
        "price": Decimal("130.00")
    }
}


def display_stocks():
    """Display all available stocks."""

    print("\n========== AVAILABLE STOCKS ==========")
    print(f"{'Symbol':<10}{'Company':<30}{'Price ($)':>12}")
    print("-" * 52)

    for symbol, details in STOCKS.items():
        print(
            f"{symbol:<10}"
            f"{details['name']:<30}"
            f"{details['price']:>12.2f}"
        )

    print("-" * 52)


def get_stock(symbol):
    """Return stock information if available."""

    return STOCKS.get(symbol.upper())