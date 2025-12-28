"""Конфигурация логирования для бота."""

import logging
import sys

from app.config import get_settings

settings = get_settings()


def setup_logging() -> None:
    log_level = getattr(logging, settings.log_level)

    logging.basicConfig(
        format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
        stream=sys.stdout,
        level=log_level,
    )


def get_logger(name: str) -> logging.Logger:
    return logging.getLogger(name)
