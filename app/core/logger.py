"""
Logger configuration for JobPilot AI.
"""

from pathlib import Path
import logging
import sys

# Create logs directory if it doesn't exist
LOG_DIR = Path("logs")
LOG_DIR.mkdir(exist_ok=True)

LOG_FILE = LOG_DIR / "jobpilot.log"

# Create logger
logger = logging.getLogger("JobPilotAI")
logger.setLevel(logging.INFO)

# Prevent duplicate handlers if this module is imported multiple times
if not logger.handlers:
    # File handler
    file_handler = logging.FileHandler(LOG_FILE, encoding="utf-8")

    # Console handler
    console_handler = logging.StreamHandler(sys.stdout)

    # Common format
    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)-8s | %(message)s"
    )

    file_handler.setFormatter(formatter)
    console_handler.setFormatter(formatter)

    logger.addHandler(file_handler)
    logger.addHandler(console_handler)