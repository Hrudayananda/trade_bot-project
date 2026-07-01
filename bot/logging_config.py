"""
logging_config.py

Sets up logging for the whole application.
All logs (requests, responses, errors) are written to logs/trading_bot.log
and also printed to the console so it's easy to follow what's happening.
"""

import logging
import os

LOG_FOLDER = "logs"
LOG_FILE = os.path.join(LOG_FOLDER, "trading_bot.log")


def setup_logger():
    """
    Creates and returns a logger object that writes to both
    a log file and the console.
    """

    # Make sure the logs folder exists before we try to write to it
    if not os.path.exists(LOG_FOLDER):
        os.makedirs(LOG_FOLDER)

    logger = logging.getLogger("trading_bot")
    logger.setLevel(logging.DEBUG)

    # Avoid adding duplicate handlers if setup_logger() gets called more than once
    if logger.handlers:
        return logger

    log_format = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S"
    )

    # Writes every log message to a file
    file_handler = logging.FileHandler(LOG_FILE)
    file_handler.setLevel(logging.DEBUG)
    file_handler.setFormatter(log_format)

    # Also prints INFO and above messages to the console
    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.INFO)
    console_handler.setFormatter(log_format)

    logger.addHandler(file_handler)
    logger.addHandler(console_handler)

    return logger
