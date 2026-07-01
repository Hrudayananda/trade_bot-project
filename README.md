# Trading Bot – Binance Futures Testnet (USDT-M)

A simple command-line trading bot that places MARKET, LIMIT, and
STOP_MARKET orders on the Binance Futures Testnet, using the
`python-binance` library.

This project was built as part of a Python Developer internship
assignment. It focuses on clean structure, input validation, error
handling, and logging rather than fancy features.

## Project Overview

The bot lets you place an order from the terminal by typing a single
command. It validates your input first, sends the order to Binance
Futures Testnet, and then prints out what happened (order ID, status,
executed quantity, etc.). Every request and response is also written
to a log file so you can review it later.

**Note:** This project only talks to the Binance **Testnet**
(`https://testnet.binancefuture.com`). It does not place real trades
with real money.

## Folder Structure

```
trading_bot/
│
├── bot/
│   ├── __init__.py
│   ├── client.py           # Sets up the connection to Binance Futures Testnet
│   ├── orders.py            # Builds and sends orders, handles errors
│   ├── validators.py        # Checks user input before sending it to Binance
│   ├── logging_config.py    # Sets up the logger
│
├── cli.py                   # Command line entry point (run this file)
├── config.py                 # Loads API keys from .env
├── requirements.txt
├── README.md
├── .env.example
└── logs/
    └── trading_bot.log       # Created automatically when you run the bot
```

## Setup

### 1. Create a Binance Futures Testnet account

1. Go to https://testnet.binancefuture.com
2. Log in with a GitHub account (this is how the testnet works).
3. Once logged in, you'll be given some test USDT funds automatically.

### 2. Create API Keys

1. On the testnet site, go to the **API Key** section.
2. Generate a new API Key and Secret Key.
3. Keep these safe — you'll need them in step 4 below.

### 3. Install dependencies

Make sure you have Python 3.9+ installed, then run:

```bash
pip install -r requirements.txt
```

It's recommended to use a virtual environment:

```bash
python -m venv venv
source venv/bin/activate      # on Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 4. Add your API keys

Copy `.env.example` to `.env`:

```bash
cp .env.example .env
```

Then open `.env` and paste in your testnet API key and secret:

```
BINANCE_API_KEY=your_testnet_api_key_here
BINANCE_API_SECRET=your_testnet_api_secret_here
```

The `.env` file is listed in `.gitignore`, so it will never be
committed to GitHub.

## How to Run

Run the bot from the project's root folder using `cli.py`.

### Place a MARKET order

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

### Place a LIMIT order

```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 66000
```

### Place a STOP_MARKET order (bonus feature)

```bash
python cli.py --symbol BTCUSDT --side BUY --type STOP_MARKET --quantity 0.001 --stop-price 64000
```

### Example output

```
----- ORDER REQUEST SUMMARY -----
symbol: BTCUSDT
side: BUY
type: MARKET
quantity: 0.001
----------------------------------

----- ORDER RESPONSE -----
Order ID       : 4028157012
Status         : FILLED
Executed Qty   : 0.001
Average Price  : 65210.40
---------------------------

SUCCESS: Order placed successfully.
```

If something goes wrong (bad input, insufficient margin, network
issue, etc.) the bot prints a clear `FAILED:` message instead of
crashing, and the details are saved to `logs/trading_bot.log`.

## Logging

Every time you run the bot, it logs:

- the order request that was sent
- the raw response from Binance
- any validation errors or API/network errors

Logs are written to `logs/trading_bot.log` and also shown in the
console (console only shows INFO level and above, the log file has
more detail).

## Assumptions

- The bot only supports Binance **Futures** Testnet (USDT-M), not spot trading.
- LIMIT orders use `GTC` (Good Till Cancelled) as the time-in-force, since the assignment didn't specify one.
- Only one order is placed per command — there's no batch/looping mode.
- The user is expected to already have some test USDT balance in their testnet futures wallet (this is given automatically when you sign up).
- Quantity and price precision (decimal places) follow whatever Binance testnet accepts for the chosen symbol; the bot does not round these automatically.

## Bonus Feature

In addition to MARKET and LIMIT orders, the bot also supports
**STOP_MARKET** orders using the `--stop-price` argument, as shown in
the example above.

## Screenshots

*(Add screenshots of your terminal output and Binance testnet order history here before submitting.)*

- Screenshot 1: MARKET order placed successfully
- Screenshot 2: LIMIT order placed successfully
- Screenshot 3: Order visible in Binance Testnet order history

## Tech Stack

- Python 3.x
- python-binance
- python-dotenv
- argparse (built into Python)
