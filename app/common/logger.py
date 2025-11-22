"""
Logger Utility Module
---------------------

This module provides a standardized logging setup for the application.
It ensures that logs are written to a date-specific file within a `logs/` directory.

Features:
- Automatically creates the `logs/` directory if it doesn't exist.
- Creates log files with current date in the format: log_YYYY-MM-DD.log
- Logs are formatted with timestamp, log level, and message.
- Supports INFO level and above by default.
- Can be extended to add console logging or different log levels (DEBUG, WARNING, etc.)

Usage:
    from logger import get_logger

    logger = get_logger(__name__)
    logger.info("Informational message")
    logger.error("Error message")

Future Scope:
-------------
- Add console handler for simultaneous logging to console and file.
- Allow dynamic log levels via environment variable or config file.
- Add log rotation (e.g., using RotatingFileHandler or TimedRotatingFileHandler).
- Integrate with external logging platforms (e.g., ELK, Sentry, Datadog).
- Improve formatting with colors or JSON for structured logging.

This utility promotes better debugging, monitoring, and long-term maintenance of the application.
"""


import logging
import os
from datetime import datetime

LOGS_DIR = "logs"
os.makedirs(LOGS_DIR,exist_ok=True)

LOG_FILE = os.path.join(LOGS_DIR, f"log_{datetime.now().strftime('%Y-%m-%d')}.log")

logging.basicConfig(
    filename=LOG_FILE,
    format='%(asctime)s - %(levelname)s - %(message)s',
    level=logging.INFO
)

def get_logger(name):
    logger = logging.getLogger(name)
    logger.setLevel(logging.INFO)
    return logger