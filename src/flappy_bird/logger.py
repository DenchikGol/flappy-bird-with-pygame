"""Module for configuring the logging system for the Flappy Bird game."""

import logging
from logging.handlers import RotatingFileHandler
from pathlib import Path


def setup_logger() -> None:
    """Configure the logging system for the Flappy Bird game.

    This function sets up a logger that outputs log messages to both a rotating
    file and the console. It ensures that duplicate handlers are not added if
    the logger is already configured. The log files are stored in a 'logs'
    directory, and each file is limited to 5 MB with a backup count of 3. The
    log format includes a timestamp, log level, logger name, and the message.
    Additionally, the logging level for the 'pygame' logger is set to WARNING
    to suppress less severe messages.
    """
    if logging.getLogger().hasHandlers():
        return

    log_dir = "logs"
    Path(log_dir).mkdir(exist_ok=True)

    file_handler = RotatingFileHandler(
        f"{log_dir}/flappy-bird.log",
        maxBytes=5 * 1024 * 1024,  # 5 MB
        backupCount=3,
        encoding="utf-8",
    )
    file_handler.setFormatter(
        logging.Formatter("%(asctime)s [%(levelname)s] %(name)s: %(message)s"),
    )

    stream_handler = logging.StreamHandler()
    stream_handler.setFormatter(
        logging.Formatter("%(asctime)s [%(levelname)s] %(name)s: %(message)s"),
    )

    logging.basicConfig(
        level=logging.INFO,
        handlers=[file_handler, stream_handler],
    )

    logging.getLogger("pygame").setLevel(logging.WARNING)
