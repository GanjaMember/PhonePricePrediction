import logging


def configure_logging() -> None:
    # TODO: add logging format configuration
    pass


def get_logger(name: str) -> logging.Logger:
    configure_logging()
    return logging.getLogger(name)
