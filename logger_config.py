import logging
from logging.handlers import RotatingFileHandler
from config import LOG_FILE
def get_logger(name="ai_chat_cli"):
    LOG_FILE.parent.mkdir(parents=True,exist_ok=True)\
    logger=logging.getLogger(name)
    logger.setLevel(logging.INFO)
    if logger.handlers:
        return logger
    formatter=logging.Formatter(
        fmt="%(asctime)s [%(levelname)s] %(name)s - %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S"

    )
    file_handler=RotatingFileHandler(
        LOG_FILE,
        maxBytes=1024*1024,
        backupCount=3,
        encoding="utf-8"

    )

    file_handler.setLevel(logging.INFO)
    file_handler.setFormatter(formatter)
    logger.addHandler(file_handler)
    return logger