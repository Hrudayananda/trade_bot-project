"""
orders.py

This file contains the actual logic for building and sending orders
to Binance Futures Testnet. It logs every request and response, and
turns any errors from Binance or the network into simple exceptions
that the CLI layer can catch and display nicely.
"""

from binance.exceptions import BinanceAPIException, BinanceRequestException
from requests.exceptions import RequestException


def build_order_summary(symbol, side, order_type, quantity, price=None, stop_price=None):
    """
    Builds a small dictionary that describes the order the user wants
    to place. Used both for logging and for printing to the console.
    """
    summary = {
        "symbol": symbol,
        "side": side,
        "type": order_type,
        "quantity": quantity,
    }
    if price is not None:
        summary["price"] = price
    if stop_price is not None:
        summary["stop_price"] = stop_price

    return summary


def place_order(client, logger, symbol, side, order_type, quantity, price=None, stop_price=None):
    """
    Sends the order to Binance Futures Testnet and returns the response
    from Binance as a dictionary.

    Raises RuntimeError with a friendly message if something goes wrong.
    """

    order_summary = build_order_summary(symbol, side, order_type, quantity, price, stop_price)
    logger.info(f"Sending order request: {order_summary}")

    try:
        if order_type == "MARKET":
            response = client.futures_create_order(
                symbol=symbol,
                side=side,
                type="MARKET",
                quantity=quantity,
            )

        elif order_type == "LIMIT":
            response = client.futures_create_order(
                symbol=symbol,
                side=side,
                type="LIMIT",
                timeInForce="GTC",  # Good Till Cancelled - a standard choice for limit orders
                quantity=quantity,
                price=price,
            )

        elif order_type == "STOP_MARKET":
            response = client.futures_create_order(
                symbol=symbol,
                side=side,
                type="STOP_MARKET",
                quantity=quantity,
                stopPrice=stop_price,
            )

        else:
            # This should never happen because validators.py already checks this,
            # but it's kept here as a safety net.
            raise RuntimeError(f"Unsupported order type: {order_type}")

        logger.info(f"Order response received: {response}")
        return response

    except (BinanceAPIException, BinanceRequestException) as error:
        logger.error(f"Binance API error while placing order: {error}")
        raise RuntimeError(f"Binance rejected the order: {error}")

    except RequestException as error:
        logger.error(f"Network error while placing order: {error}")
        raise RuntimeError(f"Could not reach Binance servers: {error}")

    except Exception as error:
        # Catch-all for anything unexpected so the app doesn't crash
        # without at least logging what happened.
        logger.error(f"Unexpected error while placing order: {error}")
        raise RuntimeError(f"Something unexpected went wrong: {error}")
