"""
config.py

Loads configuration values (API keys, base URL) from the .env file.
Keeping this in one place makes it easy to change settings without
touching the rest of the code.
"""

import os
from dotenv import load_dotenv

# Load variables from the .env file into the environment
load_dotenv()

BINANCE_API_KEY = os.getenv("BINANCE_API_KEY")
BINANCE_API_SECRET = os.getenv("BINANCE_API_SECRET")

# Binance Futures Testnet base URL (must not change to real trading URL)
BINANCE_TESTNET_BASE_URL = "https://testnet.binancefuture.com"

# Simple check so the app fails early with a clear message
if not BINANCE_API_KEY or not BINANCE_API_SECRET:
    raise ValueError(
        "BINANCE_API_KEY or BINANCE_API_SECRET is missing. "
        "Please create a .env file (see .env.example) and add your testnet keys."
    )
