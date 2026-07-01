"""
client.py

Small wrapper around the python-binance Client so the rest of the
app doesn't need to worry about how we connect to Binance.
This is the only file that should talk directly to the python-binance
library's connection setup.
"""

from binance.client import Client

from config import BINANCE_API_KEY, BINANCE_API_SECRET


def get_futures_testnet_client():
    """
    Creates and returns a python-binance Client that points to the
    Binance Futures Testnet instead of the real Binance exchange.
    """
    client = Client(BINANCE_API_KEY, BINANCE_API_SECRET)

    # This tells the python-binance library to send futures requests
    # to the testnet URL instead of the live trading URL.
    client.FUTURES_URL = "https://testnet.binancefuture.com/fapi"

    return client
