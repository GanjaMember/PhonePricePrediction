import logging


def configure_logging() -> None:
    logging.basicConfig(level=logging.DEBUG)


def get_logger(name: str) -> logging.Logger:
    configure_logging()
    return logging.getLogger(name)
