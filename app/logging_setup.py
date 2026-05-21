import logging
import os
from pathlib import Path

from pythonjsonlogger import jsonlogger


def configure_logging(app):
    """Configure structured JSON logging for stdout and optional file output."""
    log_level = str(app.config.get("LOG_LEVEL") or os.getenv("LOG_LEVEL", "INFO")).upper()
    formatter = jsonlogger.JsonFormatter("%(asctime)s %(levelname)s %(name)s %(message)s")

    stream_handler = logging.StreamHandler()
    stream_handler.setFormatter(formatter)

    handlers = [stream_handler]

    log_to_file = app.config.get("LOG_TO_FILE")
    if log_to_file is None:
        log_to_file = os.getenv("LOG_TO_FILE", "true").lower() == "true"

    if log_to_file:
        log_path = app.config.get("APP_LOG_FILE") or os.getenv(
            "APP_LOG_FILE",
            "logs/app.log",
        )
        try:
            Path(log_path).parent.mkdir(parents=True, exist_ok=True)
            file_handler = logging.FileHandler(log_path)
            file_handler.setFormatter(formatter)
            handlers.append(file_handler)
        except OSError:
            logging.getLogger(__name__).warning(
                "File logging disabled: unable to create %s",
                log_path,
            )

    root_logger = logging.getLogger()
    root_logger.handlers = handlers
    root_logger.setLevel(log_level)

    app.logger.handlers = handlers
    app.logger.setLevel(log_level)
