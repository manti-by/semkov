import logging


logger = logging.getLogger(__name__)


def send_message(title: str, text: str) -> None:
    return logger.info(f"Sending message: {title} - {text}")
