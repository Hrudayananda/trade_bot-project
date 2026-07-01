"""
validators.py

Simple functions to check that the user's CLI input makes sense
before we try to send it to Binance. Each function raises a
ValueError with a friendly message if something is wrong.
"""

VALID_SIDES = ["BUY", "SELL"]
VALID_ORDER_TYPES = ["MARKET", "LIMIT", "STOP_MARKET"]


def validate_symbol(symbol):
    """Checks that the symbol looks like a proper trading pair, e.g. BTCUSDT."""
    if not symbol:
        raise ValueError("Symbol cannot be empty.")

    symbol = symbol.upper()

    if not symbol.isalnum():
        raise ValueError("Symbol should only contain letters and numbers, e.g. BTCUSDT.")

    if len(symbol) < 5:
        raise ValueError("Symbol looks too short. Example of a valid symbol: BTCUSDT.")

    return symbol


def validate_side(side):
    """Checks that side is either BUY or SELL."""
    side = side.upper()
    if side not in VALID_SIDES:
        raise ValueError(f"Side must be one of {VALID_SIDES}, got '{side}'.")
    return side


def validate_order_type(order_type):
    """Checks that order type is one of the types we support."""
    order_type = order_type.upper()
    if order_type not in VALID_ORDER_TYPES:
        raise ValueError(f"Order type must be one of {VALID_ORDER_TYPES}, got '{order_type}'.")
    return order_type


def validate_quantity(quantity):
    """Checks that quantity is a positive number."""
    try:
        quantity = float(quantity)
    except (TypeError, ValueError):
        raise ValueError("Quantity must be a number, e.g. 0.001")

    if quantity <= 0:
        raise ValueError("Quantity must be greater than 0.")

    return quantity


def validate_price(price, order_type):
    """
    LIMIT orders need a price. MARKET orders don't.
    Returns None if price is not needed.
    """
    if order_type == "LIMIT":
        if price is None:
            raise ValueError("Price is required for LIMIT orders.")
        try:
            price = float(price)
        except (TypeError, ValueError):
            raise ValueError("Price must be a number, e.g. 65000")

        if price <= 0:
            raise ValueError("Price must be greater than 0.")

        return price

    # For MARKET orders we just ignore whatever price was passed in
    return None


def validate_stop_price(stop_price, order_type):
    """STOP_MARKET orders need a stop price."""
    if order_type == "STOP_MARKET":
        if stop_price is None:
            raise ValueError("--stop-price is required for STOP_MARKET orders.")
        try:
            stop_price = float(stop_price)
        except (TypeError, ValueError):
            raise ValueError("Stop price must be a number, e.g. 64000")

        if stop_price <= 0:
            raise ValueError("Stop price must be greater than 0.")

        return stop_price

    return None
