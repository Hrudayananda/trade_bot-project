"""
cli.py

Entry point for the trading bot. Reads order details from the command
line, validates them, sends the order to Binance Futures Testnet, and
prints out a clean summary of what happened.

Example:
    python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
"""

import argparse

from bot.client import get_futures_testnet_client
from bot.logging_config import setup_logger
from bot.orders import build_order_summary, place_order
from bot.validators import (
    validate_symbol,
    validate_side,
    validate_order_type,
    validate_quantity,
    validate_price,
    validate_stop_price,
)


def parse_arguments():
    """Defines and reads the command line arguments."""
    parser = argparse.ArgumentParser(
        description="Place MARKET, LIMIT, or STOP_MARKET orders on Binance Futures Testnet."
    )

    parser.add_argument("--symbol", required=True, help="Trading pair, e.g. BTCUSDT")
    parser.add_argument("--side", required=True, help="BUY or SELL")
    parser.add_argument("--type", required=True, dest="order_type", help="MARKET, LIMIT, or STOP_MARKET")
    parser.add_argument("--quantity", required=True, help="Order quantity, e.g. 0.001")
    parser.add_argument("--price", required=False, help="Required for LIMIT orders")
    parser.add_argument("--stop-price", required=False, dest="stop_price", help="Required for STOP_MARKET orders")

    return parser.parse_args()


def print_order_summary(summary):
    print("\n----- ORDER REQUEST SUMMARY -----")
    for key, value in summary.items():
        print(f"{key}: {value}")
    print("----------------------------------")


def print_order_response(response):
    print("\n----- ORDER RESPONSE -----")
    print(f"Order ID       : {response.get('orderId')}")
    print(f"Status         : {response.get('status')}")
    print(f"Executed Qty   : {response.get('executedQty')}")

    # avgPrice is not always present, so we handle it safely
    avg_price = response.get("avgPrice")
    if avg_price is not None:
        print(f"Average Price  : {avg_price}")

    print("---------------------------")


def main():
    logger = setup_logger()
    args = parse_arguments()

    try:
        # Step 1: validate everything before we touch the network
        symbol = validate_symbol(args.symbol)
        side = validate_side(args.side)
        order_type = validate_order_type(args.order_type)
        quantity = validate_quantity(args.quantity)
        price = validate_price(args.price, order_type)
        stop_price = validate_stop_price(args.stop_price, order_type)

    except ValueError as error:
        # Input problems are the user's fault, not Binance's, so we
        # show a friendly message and stop here without calling the API.
        print(f"\nInvalid input: {error}")
        logger.error(f"Input validation failed: {error}")
        return

    order_summary = build_order_summary(symbol, side, order_type, quantity, price, stop_price)
    print_order_summary(order_summary)

    try:
        client = get_futures_testnet_client()
        response = place_order(
            client=client,
            logger=logger,
            symbol=symbol,
            side=side,
            order_type=order_type,
            quantity=quantity,
            price=price,
            stop_price=stop_price,
        )

        print_order_response(response)
        print("\nSUCCESS: Order placed successfully.\n")

    except RuntimeError as error:
        print(f"\nFAILED: {error}\n")


if __name__ == "__main__":
    main()
